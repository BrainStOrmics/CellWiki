# =============================================================================
# 开放获取（OA）生物医学 PDF 安全下载与源登记服务
# =============================================================================
# 将 DOI / PMID / PMCID 或检索结果中的公开 OA PDF URL 解析并安全下载至
# raw/<source_id>/<filename>.pdf，原子写入 meta.json 并登记
# data/runtime/sources/<source_id>.json。全程强制 SSRF 防护（仅 HTTPS、
# 逐跳校验重定向、拒绝环回/私网/链路本地/保留 IP）、校验 Content-Type 与
# %PDF- 魔数、流式限制单文件 < 100 MB 与有界超时。遇到 401/403 或无 OA
# 直链时绝不绕过付费墙或验证码，优雅返回元数据并引导用户手动上传 PDF。
# =============================================================================

"""SSRF-safe open-access biomedical PDF acquisition and raw source registration."""

from __future__ import annotations

import hashlib
import ipaddress
import json
import logging
import re
import socket
import time
import uuid
from collections.abc import Callable, Iterator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlsplit
import xml.etree.ElementTree as ET

import httpx

from cellwiki.domain.literature import (
    LiteratureAcquireResult,
    LiteratureCandidate,
    normalize_doi,
    normalize_pmcid,
    normalize_pmid,
    pmc_opendata_pdf_url,
)
from cellwiki.services.attachment_store import sanitize_file_name
from cellwiki.services.literature_search import (
    DEFAULT_USER_AGENT,
    PMC_OPENDATA_S3_HOST,
    LiteratureSearchService,
    merge_pdf_urls,
)
from cellwiki.services.promotion import _resolve_source_id, _slugify_source_id

logger = logging.getLogger(__name__)

MAX_PDF_BYTES = 100 * 1024 * 1024  # 100 MB strict upper bound
DEFAULT_CONNECT_TIMEOUT_SECONDS = 15.0
DEFAULT_READ_TIMEOUT_SECONDS = 60.0
DEFAULT_TOTAL_DOWNLOAD_TIMEOUT_SECONDS = 180.0
MAX_REDIRECTS = 5
STREAM_CHUNK_BYTES = 64 * 1024
PDF_MAGIC_HEADER = b"%PDF-"

_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
_BLOCKED_HOST_SUFFIXES = (".localhost", ".local", ".internal", ".localdomain")
_ALLOWED_PDF_CONTENT_TYPES = frozenset(
    {
        "",
        "application/pdf",
        "application/x-pdf",
        "application/octet-stream",
        "binary/octet-stream",
        "application/force-download",
        "application/download",
    }
)
_PAYWALL_STATUS_CODES = frozenset({401, 402, 403, 451})
_UNAVAILABLE_STATUS_CODES = frozenset({404, 410})
_REDIRECT_STATUS_CODES = frozenset({301, 302, 303, 307, 308})
_TRANSIENT_STATUS_CODES = frozenset({429, 500, 502, 503, 504})
_WORD_RE = re.compile(r"[A-Za-z0-9]+")

DnsResolver = Callable[[str, int], Sequence[str]]


class SSRFBlockedError(ValueError):
    """Raised when a download URL violates HTTPS-only or public-IP SSRF rules."""


def is_blocked_ip(ip: ipaddress.IPv4Address | ipaddress.IPv6Address) -> bool:
    """Return True if an IP address is loopback, private, link-local, reserved, or non-global."""
    if isinstance(ip, ipaddress.IPv6Address):
        if ip.ipv4_mapped is not None and is_blocked_ip(ip.ipv4_mapped):
            return True
        if ip.sixtofour is not None and is_blocked_ip(ip.sixtofour):
            return True
        if ip.teredo is not None and (
            is_blocked_ip(ip.teredo[0]) or is_blocked_ip(ip.teredo[1])
        ):
            return True

    return bool(
        ip.is_private
        or ip.is_loopback
        or ip.is_link_local
        or ip.is_reserved
        or ip.is_multicast
        or ip.is_unspecified
        or not ip.is_global
    )


def default_dns_resolver(hostname: str, port: int) -> list[str]:
    """Resolve a hostname to unique IP strings via the OS resolver."""
    infos = socket.getaddrinfo(hostname, port, type=socket.SOCK_STREAM)
    ips: list[str] = []
    for info in infos:
        sockaddr = info[4]
        if sockaddr:
            addr = str(sockaddr[0])
            if addr not in ips:
                ips.append(addr)
    return ips


def validate_download_url(
    url: str,
    *,
    dns_resolver: DnsResolver | None = None,
) -> str:
    """Validate that a URL is strictly HTTPS and resolves exclusively to public global IPs."""
    cleaned = (url or "").strip()
    if not cleaned:
        raise SSRFBlockedError("download URL is empty")

    parsed = urlsplit(cleaned)
    scheme = (parsed.scheme or "").lower()
    if scheme != "https":
        raise SSRFBlockedError(f"unsupported URL scheme '{scheme or 'none'}': only https:// is allowed")

    if parsed.username or parsed.password:
        raise SSRFBlockedError("credentials embedded in download URL are not allowed")

    hostname = (parsed.hostname or "").strip().lower().rstrip(".")
    if not hostname:
        raise SSRFBlockedError("download URL is missing a hostname")

    if hostname == "localhost" or hostname.endswith(_BLOCKED_HOST_SUFFIXES):
        raise SSRFBlockedError(f"blocked local hostname '{hostname}'")

    try:
        port = parsed.port or 443
    except ValueError as exc:
        raise SSRFBlockedError(f"invalid port in download URL: {exc}") from exc

    ip_literal: ipaddress.IPv4Address | ipaddress.IPv6Address | None = None
    try:
        ip_literal = ipaddress.ip_address(hostname)
    except ValueError:
        ip_literal = None

    if ip_literal is not None:
        if is_blocked_ip(ip_literal):
            raise SSRFBlockedError(f"blocked non-public IP address '{ip_literal}'")
        return cleaned

    resolver = dns_resolver or default_dns_resolver
    try:
        resolved_ips = list(resolver(hostname, port))
    except OSError as exc:
        raise SSRFBlockedError(f"DNS resolution failed for '{hostname}': {exc}") from exc

    if not resolved_ips:
        raise SSRFBlockedError(f"DNS resolution returned no addresses for '{hostname}'")

    for raw_ip in resolved_ips:
        try:
            ip_obj = ipaddress.ip_address(raw_ip)
        except ValueError as exc:
            raise SSRFBlockedError(f"invalid resolved IP '{raw_ip}' for '{hostname}'") from exc
        if is_blocked_ip(ip_obj):
            raise SSRFBlockedError(
                f"host '{hostname}' resolved to blocked non-public IP '{ip_obj}'"
            )

    return cleaned


def _normalize_content_type(raw: str | None) -> str:
    if not raw:
        return ""
    return raw.split(";", 1)[0].strip().lower()


def _is_direct_url_input(raw: str) -> bool:
    if not _SCHEME_RE.match(raw):
        return False
    lowered = raw.lower()
    if lowered.startswith(("doi:", "pmid:", "pmcid:")):
        return False
    parsed = urlsplit(raw)
    host = (parsed.hostname or "").lower()
    if parsed.scheme.lower() in {"http", "https"} and host in {"doi.org", "dx.doi.org"}:
        return False
    return True


def _derive_pdf_filename(
    *,
    candidate: LiteratureCandidate | None,
    requested_source_id: str | None,
    download_url: str,
) -> str:
    base_stem = ""
    if requested_source_id and requested_source_id.strip():
        base_stem = _slugify_source_id(requested_source_id)

    if not base_stem and candidate is not None:
        parts: list[str] = []
        if candidate.authors:
            first_author = candidate.authors[0].strip()
            author_tokens = _WORD_RE.findall(first_author)
            if author_tokens:
                parts.append(author_tokens[-1].lower())
        if candidate.year is not None:
            parts.append(str(candidate.year))
        title_tokens = [tok.lower() for tok in _WORD_RE.findall(candidate.title) if len(tok) >= 3]
        if title_tokens:
            parts.extend(title_tokens[:4])
        if parts:
            base_stem = "_".join(parts)

    if not base_stem:
        url_name = Path(urlsplit(download_url).path).name
        if url_name and url_name.lower().endswith(".pdf"):
            base_stem = Path(url_name).stem

    if not base_stem and candidate is not None:
        for fallback in (candidate.pmcid, candidate.pmid, candidate.doi):
            if fallback:
                base_stem = _slugify_source_id(fallback)
                if base_stem:
                    break

    safe = sanitize_file_name(f"{base_stem or 'paper'}.pdf")
    if not safe.lower().endswith(".pdf"):
        safe = f"{safe[:155].rstrip(' .')}.pdf"
    return safe


def _atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.parent / f".{path.name}.{uuid.uuid4().hex[:8]}.tmp"
    try:
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(path)
    except Exception:
        tmp.unlink(missing_ok=True)
        raise


@dataclass(frozen=True)
class _StreamDownloadOutcome:
    kind: str  # "ok" | "paywall" | "unavailable" | "error"
    final_url: str
    sha256_hex: str | None = None
    size_bytes: int = 0
    message: str = ""
    retryable: bool = False


class LiteratureAcquireService:
    """Resolve and securely download open-access biomedical PDFs into raw/<source_id>/."""

    def __init__(
        self,
        *,
        search_service: LiteratureSearchService | None = None,
        client: httpx.Client | None = None,
        dns_resolver: DnsResolver | None = None,
        max_pdf_bytes: int = MAX_PDF_BYTES,
        connect_timeout_seconds: float = DEFAULT_CONNECT_TIMEOUT_SECONDS,
        read_timeout_seconds: float = DEFAULT_READ_TIMEOUT_SECONDS,
        total_download_timeout_seconds: float = DEFAULT_TOTAL_DOWNLOAD_TIMEOUT_SECONDS,
        max_redirects: int = MAX_REDIRECTS,
        max_retries: int = 1,
        user_agent: str = DEFAULT_USER_AGENT,
        enable_openalex_fallback: bool | None = None,
        enable_pmc_s3_listing: bool | None = None,
    ) -> None:
        self._search_service = search_service or LiteratureSearchService(client=client)
        self._injected_client = client
        self._dns_resolver = dns_resolver
        self.max_pdf_bytes = max(1024, int(max_pdf_bytes))
        self.connect_timeout_seconds = max(1.0, float(connect_timeout_seconds))
        self.read_timeout_seconds = max(1.0, float(read_timeout_seconds))
        self.total_download_timeout_seconds = max(0.01, float(total_download_timeout_seconds))
        self.max_redirects = max(0, int(max_redirects))
        self.max_retries = max(0, int(max_retries))
        self.user_agent = user_agent
        self._enable_openalex_fallback = (
            (client is None) if enable_openalex_fallback is None else bool(enable_openalex_fallback)
        )
        self._enable_pmc_s3_listing = (
            (client is None) if enable_pmc_s3_listing is None else bool(enable_pmc_s3_listing)
        )

    @contextmanager
    def _http_client(self) -> Iterator[httpx.Client]:
        if self._injected_client is not None:
            yield self._injected_client
            return
        timeout = httpx.Timeout(
            connect=self.connect_timeout_seconds,
            read=self.read_timeout_seconds,
            write=15.0,
            pool=self.connect_timeout_seconds,
        )
        with httpx.Client(
            timeout=timeout,
            headers={
                "User-Agent": self.user_agent,
                "Accept": "application/pdf, application/octet-stream;q=0.9, */*;q=0.8",
            },
            follow_redirects=False,
        ) as created:
            yield created

    def _discover_pmc_s3_pdfs(self, pmcid: str) -> list[str]:
        """List alternative versioned PDF objects under the public NCBI PMC Open Data prefix."""
        list_url = f"https://{PMC_OPENDATA_S3_HOST}/"
        try:
            validate_download_url(list_url, dns_resolver=self._dns_resolver)
        except SSRFBlockedError:
            return []
        try:
            with self._http_client() as client:
                response = client.get(
                    list_url,
                    params={"list-type": "2", "prefix": f"{pmcid}."},
                )
            if response.status_code != 200:
                return []
            root = ET.fromstring(response.text)
        except Exception as exc:
            logger.debug("PMC S3 prefix listing failed for %s: %s", pmcid, exc)
            return []

        pdf_keys: list[str] = []
        for elem in root.iter():
            if elem.tag.endswith("Key") and elem.text:
                key = elem.text.strip()
                if key.lower().endswith(".pdf") and key.upper().startswith(f"{pmcid}."):
                    pdf_keys.append(key)
        # Prefer newest version directory (e.g. PMC123.2/... before PMC123.1/...)
        pdf_keys.sort(reverse=True)
        return [f"https://{PMC_OPENDATA_S3_HOST}/{key}" for key in pdf_keys[:4]]

    def _lookup_openalex_fallback(self, doi: str) -> tuple[str | None, list[str]]:
        """Query OpenAlex via SSRF-safe HTTPS to discover alternate OA PDF URLs or PMCID."""
        try:
            with self._http_client() as client:
                return self._search_service.lookup_openalex_oa(client, doi)
        except Exception as exc:
            logger.debug("OpenAlex OA fallback lookup failed for %s: %s", doi, exc)
            return None, []

    @staticmethod
    def _is_fallback_eligible(outcome: _StreamDownloadOutcome) -> bool:
        if outcome.kind in {"paywall", "unavailable"}:
            return True
        if outcome.kind == "error":
            lowered = outcome.message.lower()
            if (
                "not a valid pdf" in lowered
                or "content-type" in lowered
                or "%pdf-" in lowered
                or "timed out" in lowered
                or "timeout" in lowered
            ):
                return True
        return False

    def acquire(
        self,
        project_root: Path,
        identifier: str | None = None,
        *,
        candidate: LiteratureCandidate | None = None,
        source_id: str | None = None,
    ) -> LiteratureAcquireResult:
        """Resolve an identifier or candidate, download its OA PDF safely, and register it."""
        root = Path(project_root).resolve()

        if source_id is not None and source_id.strip():
            try:
                _resolve_source_id(root, requested=source_id, display_name="paper.pdf")
            except ValueError as exc:
                return LiteratureAcquireResult(
                    status="error",
                    message=str(exc),
                )

        cleaned_identifier = (identifier or "").strip()
        if not cleaned_identifier and candidate is None:
            return LiteratureAcquireResult(
                status="error",
                message="Either identifier (DOI/PMID/PMCID/PDF URL) or candidate is required.",
            )

        resolved_candidate = candidate
        direct_url: str | None = None

        if cleaned_identifier:
            if _is_direct_url_input(cleaned_identifier):
                direct_url = cleaned_identifier
            elif resolved_candidate is None:
                resolved_candidate = self._search_service.lookup_identifier(cleaned_identifier)

        if resolved_candidate is not None and not resolved_candidate.pdf_url and not direct_url:
            lookup_key = (
                resolved_candidate.doi
                or resolved_candidate.pmcid
                or resolved_candidate.pmid
            )
            if lookup_key:
                refreshed = self._search_service.lookup_identifier(lookup_key)
                if refreshed is not None and refreshed.pdf_url:
                    resolved_candidate = refreshed

        doi = (
            (resolved_candidate.doi if resolved_candidate else None)
            or (normalize_doi(cleaned_identifier) if cleaned_identifier and not direct_url else None)
        )
        pmid = (
            (resolved_candidate.pmid if resolved_candidate else None)
            or (
                normalize_pmid(cleaned_identifier)
                if cleaned_identifier and not direct_url and not doi
                else None
            )
        )
        pmcid = (
            (resolved_candidate.pmcid if resolved_candidate else None)
            or (
                normalize_pmcid(cleaned_identifier)
                if cleaned_identifier.upper().startswith(("PMC", "PMCID:"))
                else None
            )
        )
        abstract = resolved_candidate.abstract if resolved_candidate else None
        landing_url = (
            (resolved_candidate.landing_url if resolved_candidate else None)
            or (f"https://doi.org/{doi}" if doi else None)
            or (f"https://europepmc.org/article/PMC/{pmcid}" if pmcid else None)
            or (f"https://europepmc.org/article/MED/{pmid}" if pmid else None)
        )

        candidate_urls: list[str]
        if direct_url:
            candidate_urls = [direct_url]
        else:
            raw_pool: list[str | None] = []
            if resolved_candidate is not None:
                raw_pool.append(resolved_candidate.pdf_url)
                raw_pool.extend(resolved_candidate.alternate_pdf_urls)
            if pmcid and (
                resolved_candidate is None
                or resolved_candidate.is_open_access
                or bool(raw_pool)
                or cleaned_identifier.upper().startswith(("PMC", "PMCID:"))
            ):
                raw_pool.append(pmc_opendata_pdf_url(pmcid))
                raw_pool.append(
                    f"https://europepmc.org/backend/ptpmcrender.fcgi?accid={pmcid}&blobtype=pdf"
                )
            primary_pdf, alternate_pdfs = merge_pdf_urls(raw_pool)
            candidate_urls = ([primary_pdf] if primary_pdf else []) + alternate_pdfs

        raw_dir = root / "raw"
        raw_dir.mkdir(parents=True, exist_ok=True)
        staging_pdf = raw_dir / f".acquire_{uuid.uuid4().hex}.pdf.staging"

        try:
            outcome: _StreamDownloadOutcome | None = None
            last_paywall: _StreamDownloadOutcome | None = None
            last_unavailable: _StreamDownloadOutcome | None = None
            last_error: _StreamDownloadOutcome | None = None
            attempted_urls: list[str] = []
            attempted_set: set[str] = set()
            s3_listed_pmcids: set[str] = set()
            openalex_queried = False
            queue: list[str] = list(candidate_urls)

            while True:
                if not queue:
                    # Fallback stage: ask free public OpenAlex API for OA repository PDFs / PMCID
                    if (
                        not direct_url
                        and doi
                        and self._enable_openalex_fallback
                        and not openalex_queried
                    ):
                        openalex_queried = True
                        oa_pmcid, oa_urls = self._lookup_openalex_fallback(doi)
                        if oa_pmcid and not pmcid:
                            pmcid = oa_pmcid
                            if landing_url is None:
                                landing_url = f"https://europepmc.org/article/PMC/{pmcid}"
                        extra_primary, extra_alts = merge_pdf_urls(oa_urls)
                        for extra_url in ([extra_primary] if extra_primary else []) + extra_alts:
                            if extra_url not in attempted_set:
                                queue.append(extra_url)
                    if not queue:
                        break

                current_pdf_url = queue.pop(0)
                if current_pdf_url in attempted_set:
                    continue
                attempted_set.add(current_pdf_url)
                attempted_urls.append(current_pdf_url)
                staging_pdf.unlink(missing_ok=True)

                attempt_outcome = self._download_with_guards(current_pdf_url, staging_pdf)
                if attempt_outcome.kind == "ok" and attempt_outcome.sha256_hex:
                    outcome = attempt_outcome
                    break

                if attempt_outcome.kind == "paywall":
                    last_paywall = attempt_outcome
                elif attempt_outcome.kind == "unavailable":
                    last_unavailable = attempt_outcome
                else:
                    last_error = attempt_outcome

                # If PMC AWS Open Data .1.pdf returned 404, check S3 prefix for .2/.3 versions.
                if (
                    not direct_url
                    and pmcid
                    and self._enable_pmc_s3_listing
                    and attempt_outcome.kind == "unavailable"
                    and pmcid not in s3_listed_pmcids
                    and (urlsplit(current_pdf_url).hostname or "").lower() == PMC_OPENDATA_S3_HOST
                ):
                    s3_listed_pmcids.add(pmcid)
                    for discovered_url in self._discover_pmc_s3_pdfs(pmcid):
                        if discovered_url not in attempted_set:
                            queue.insert(0, discovered_url)

                # For explicit direct URLs, preserve strict single-URL error semantics.
                if direct_url:
                    break
                if not self._is_fallback_eligible(attempt_outcome) and not queue:
                    # Still allow OpenAlex fallback if not yet tried, otherwise stop.
                    continue

            if outcome is None:
                staging_pdf.unlink(missing_ok=True)
                if not attempted_urls:
                    return LiteratureAcquireResult(
                        status="paywall_or_unavailable",
                        doi=doi,
                        abstract=abstract,
                        landing_url=landing_url,
                        message=(
                            "No open-access PDF URL was found for this article (it may be paywalled or "
                            "not yet deposited in an open repository). Please obtain the PDF via "
                            "legitimate access and upload it manually as an attachment."
                        ),
                    )
                if direct_url and last_error is not None and last_paywall is None and last_unavailable is None:
                    return LiteratureAcquireResult(
                        status="error",
                        doi=doi,
                        abstract=abstract,
                        landing_url=landing_url,
                        message=last_error.message or "PDF download failed.",
                    )
                if last_paywall is not None or last_unavailable is not None:
                    chosen = last_paywall or last_unavailable
                    assert chosen is not None
                    tried_note = (
                        f" (tried {len(attempted_urls)} OA endpoint(s))"
                        if len(attempted_urls) > 1
                        else ""
                    )
                    return LiteratureAcquireResult(
                        status="paywall_or_unavailable",
                        doi=doi,
                        abstract=abstract,
                        landing_url=landing_url
                        or (attempted_urls[0] if attempted_urls[0].startswith("https://") else None),
                        message=f"{chosen.message}{tried_note}",
                    )
                if last_error is not None and self._is_fallback_eligible(last_error) and not direct_url:
                    return LiteratureAcquireResult(
                        status="paywall_or_unavailable",
                        doi=doi,
                        abstract=abstract,
                        landing_url=landing_url,
                        message=(
                            f"Open-access PDF could not be retrieved directly ({last_error.message}). "
                            "Please download the PDF manually from the publisher landing page and upload it."
                        ),
                    )
                return LiteratureAcquireResult(
                    status="error",
                    doi=doi,
                    abstract=abstract,
                    landing_url=landing_url,
                    message=(last_error.message if last_error else "PDF download failed."),
                )

            safe_filename = _derive_pdf_filename(
                candidate=resolved_candidate,
                requested_source_id=source_id,
                download_url=outcome.final_url,
            )
            resolved_source_id = _resolve_source_id(
                root,
                requested=source_id,
                display_name=safe_filename,
            )
            dest_dir = raw_dir / resolved_source_id
            dest_dir.mkdir(parents=True, exist_ok=True)
            pdf_dest = dest_dir / safe_filename
            staging_pdf.replace(pdf_dest)

            acquired_at = datetime.now(UTC).isoformat()
            sha256_hex = outcome.sha256_hex
            content_hash = f"sha256:{sha256_hex}"

            meta_payload: dict[str, Any] = {
                "source_id": resolved_source_id,
                "original_name": safe_filename,
                "title": resolved_candidate.title if resolved_candidate else None,
                "authors": list(resolved_candidate.authors) if resolved_candidate else [],
                "year": resolved_candidate.year if resolved_candidate else None,
                "journal": resolved_candidate.journal if resolved_candidate else None,
                "doi": doi,
                "pmid": pmid,
                "pmcid": pmcid,
                "abstract": abstract,
                "landing_url": landing_url,
                "source_pdf_sha256": sha256_hex,
                "content_hash": content_hash,
                "download_url": outcome.final_url,
                "acquired_at": acquired_at,
                "converter": "none",
            }
            meta_dest = dest_dir / "meta.json"
            _atomic_write_json(meta_dest, meta_payload)

            source_record: dict[str, Any] = {
                "source_id": resolved_source_id,
                "source_type": "paper",
                "original_name": safe_filename,
                "stored_path": str(pdf_dest),
                "content_hash": content_hash,
                "text_hash": None,
                "status": "registered",
                "parser_name": "none",
                "metadata": {
                    "file_name": safe_filename,
                    "doi": doi,
                    "pmid": pmid,
                    "pmcid": pmcid,
                    "title": resolved_candidate.title if resolved_candidate else None,
                    "download_url": outcome.final_url,
                    "landing_url": landing_url,
                    "acquired_at": acquired_at,
                    "converter": "none",
                    "source_pdf_sha256": sha256_hex,
                },
                "created_at": acquired_at,
            }
            registry_path = root / "data" / "runtime" / "sources" / f"{resolved_source_id}.json"
            _atomic_write_json(registry_path, source_record)

            return LiteratureAcquireResult(
                status="downloaded",
                source_id=resolved_source_id,
                raw_path=f"raw/{resolved_source_id}",
                pdf_path=f"raw/{resolved_source_id}/{safe_filename}",
                meta_path=f"raw/{resolved_source_id}/meta.json",
                doi=doi,
                abstract=abstract,
                landing_url=landing_url,
                message=f"Downloaded open-access PDF to raw/{resolved_source_id}/{safe_filename}",
                sha256=sha256_hex,
            )
        except Exception as exc:
            staging_pdf.unlink(missing_ok=True)
            return LiteratureAcquireResult(
                status="error",
                doi=doi,
                abstract=abstract,
                landing_url=landing_url,
                message=f"Failed to acquire PDF: {exc}",
            )

    def _download_with_guards(
        self,
        initial_url: str,
        staging_path: Path,
    ) -> _StreamDownloadOutcome:
        try:
            validated_initial = validate_download_url(
                initial_url,
                dns_resolver=self._dns_resolver,
            )
        except SSRFBlockedError as exc:
            return _StreamDownloadOutcome(
                kind="error",
                final_url=initial_url,
                message=f"Blocked by SSRF guard: {exc}",
            )

        last_error = ""
        for attempt in range(self.max_retries + 1):
            outcome = self._download_once(validated_initial, staging_path)
            if outcome.kind != "error" or not outcome.retryable:
                return outcome
            last_error = outcome.message
            if attempt < self.max_retries:
                staging_path.unlink(missing_ok=True)
        return _StreamDownloadOutcome(
            kind="error",
            final_url=validated_initial,
            message=last_error or "Download failed after retries.",
        )

    def _download_once(
        self,
        start_url: str,
        staging_path: Path,
    ) -> _StreamDownloadOutcome:
        current_url = start_url
        with self._http_client() as client:
            for hop in range(self.max_redirects + 1):
                try:
                    current_url = validate_download_url(
                        current_url,
                        dns_resolver=self._dns_resolver,
                    )
                except SSRFBlockedError as exc:
                    return _StreamDownloadOutcome(
                        kind="error",
                        final_url=current_url,
                        message=f"Blocked by SSRF guard: {exc}",
                    )

                try:
                    with client.stream("GET", current_url, follow_redirects=False) as response:
                        status = response.status_code

                        if status in _REDIRECT_STATUS_CODES:
                            location = (response.headers.get("location") or "").strip()
                            if not location:
                                return _StreamDownloadOutcome(
                                    kind="error",
                                    final_url=current_url,
                                    message=f"Redirect HTTP {status} missing Location header.",
                                )
                            if hop >= self.max_redirects:
                                return _StreamDownloadOutcome(
                                    kind="error",
                                    final_url=current_url,
                                    message=f"Exceeded maximum redirects ({self.max_redirects}).",
                                )
                            current_url = urljoin(current_url, location)
                            continue

                        if status in _PAYWALL_STATUS_CODES:
                            return _StreamDownloadOutcome(
                                kind="paywall",
                                final_url=current_url,
                                message=(
                                    f"Access denied (HTTP {status}): this PDF appears to be behind "
                                    "a paywall or access restriction. Please obtain the PDF "
                                    "through your institutional access and upload it manually."
                                ),
                            )

                        if status in _UNAVAILABLE_STATUS_CODES:
                            return _StreamDownloadOutcome(
                                kind="unavailable",
                                final_url=current_url,
                                message=(
                                    f"Open-access PDF unavailable (HTTP {status}). Please download "
                                    "the PDF manually from the publisher landing page and upload it."
                                ),
                            )

                        if status in _TRANSIENT_STATUS_CODES:
                            return _StreamDownloadOutcome(
                                kind="error",
                                final_url=current_url,
                                message=f"Transient HTTP status {status} while downloading PDF.",
                                retryable=True,
                            )

                        if status != 200:
                            return _StreamDownloadOutcome(
                                kind="error",
                                final_url=current_url,
                                message=f"Unexpected HTTP status {status} while downloading PDF.",
                            )

                        content_type = _normalize_content_type(
                            response.headers.get("content-type")
                        )
                        if content_type and content_type not in _ALLOWED_PDF_CONTENT_TYPES:
                            return _StreamDownloadOutcome(
                                kind="error",
                                final_url=current_url,
                                message=(
                                    f"Rejected download: response is not a valid PDF "
                                    f"(Content-Type '{content_type}')."
                                ),
                            )

                        content_length_raw = response.headers.get("content-length")
                        if content_length_raw:
                            try:
                                declared_len = int(content_length_raw.strip())
                                if declared_len > self.max_pdf_bytes:
                                    return _StreamDownloadOutcome(
                                        kind="error",
                                        final_url=current_url,
                                        message=(
                                            f"Download rejected: declared size {declared_len} bytes "
                                            f"exceeds {self.max_pdf_bytes}-byte limit."
                                        ),
                                    )
                            except ValueError:
                                pass

                        return self._stream_to_staging(
                            response,
                            staging_path=staging_path,
                            final_url=current_url,
                        )
                except httpx.HTTPError as exc:
                    return _StreamDownloadOutcome(
                        kind="error",
                        final_url=current_url,
                        message=f"HTTP error during download: {exc}",
                        retryable=True,
                    )

        return _StreamDownloadOutcome(
            kind="error",
            final_url=current_url,
            message="Download failed to complete.",
        )

    def _stream_to_staging(
        self,
        response: httpx.Response,
        *,
        staging_path: Path,
        final_url: str,
    ) -> _StreamDownloadOutcome:
        digest = hashlib.sha256()
        total_bytes = 0
        header_buf = bytearray()
        magic_checked = False
        deadline = time.monotonic() + self.total_download_timeout_seconds

        with staging_path.open("wb") as handle:
            for chunk in response.iter_bytes(chunk_size=STREAM_CHUNK_BYTES):
                if time.monotonic() > deadline:
                    return _StreamDownloadOutcome(
                        kind="error",
                        final_url=final_url,
                        message=(
                            f"Download timed out after {self.total_download_timeout_seconds:.0f}s."
                        ),
                        retryable=False,
                    )
                if not chunk:
                    continue
                total_bytes += len(chunk)
                if total_bytes > self.max_pdf_bytes:
                    return _StreamDownloadOutcome(
                        kind="error",
                        final_url=final_url,
                        message=(
                            f"Download aborted: streamed size exceeds "
                            f"{self.max_pdf_bytes}-byte limit."
                        ),
                    )
                if not magic_checked:
                    header_buf.extend(chunk[: max(0, len(PDF_MAGIC_HEADER) - len(header_buf))])
                    if len(header_buf) >= len(PDF_MAGIC_HEADER):
                        if not bytes(header_buf).startswith(PDF_MAGIC_HEADER):
                            return _StreamDownloadOutcome(
                                kind="error",
                                final_url=final_url,
                                message=(
                                    "Rejected download: response is not a valid PDF "
                                    "(missing %PDF- magic header)."
                                ),
                            )
                        magic_checked = True
                digest.update(chunk)
                handle.write(chunk)

        if not magic_checked or total_bytes < len(PDF_MAGIC_HEADER):
            return _StreamDownloadOutcome(
                kind="error",
                final_url=final_url,
                message=(
                    "Rejected download: response is not a valid PDF "
                    "(empty or truncated %PDF- header)."
                ),
            )

        return _StreamDownloadOutcome(
            kind="ok",
            final_url=final_url,
            sha256_hex=digest.hexdigest(),
            size_bytes=total_bytes,
        )


__all__ = [
    "DEFAULT_CONNECT_TIMEOUT_SECONDS",
    "DEFAULT_READ_TIMEOUT_SECONDS",
    "DEFAULT_TOTAL_DOWNLOAD_TIMEOUT_SECONDS",
    "LiteratureAcquireService",
    "MAX_PDF_BYTES",
    "MAX_REDIRECTS",
    "SSRFBlockedError",
    "default_dns_resolver",
    "is_blocked_ip",
    "validate_download_url",
]
