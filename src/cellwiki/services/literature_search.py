# =============================================================================
# 外部生物医学文献聚合检索服务
# =============================================================================
# 面向免费、公开的生物医学与预印本数据源（Europe PMC、bioRxiv/medRxiv、
# Crossref，以及可选的 Unpaywall 与 Semantic Scholar）提供并行检索与单篇
# 标识解析。结果按规范化 DOI -> PMID -> 规范化标题三级去重合并；单个数据
# 源超时或报错时记录于 provider_errors 而不中断整体检索，返回有界结果集。
# =============================================================================

"""Multi-provider open-access biomedical literature search and metadata lookup."""

from __future__ import annotations

import logging
import os
import re
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import UTC, datetime, timedelta
from typing import Any, Iterator
from urllib.parse import quote, urlsplit

import httpx

from cellwiki.domain.literature import (
    LiteratureCandidate,
    LiteratureSearchResult,
    normalize_doi,
    normalize_pmcid,
    normalize_pmid,
    normalize_title,
    pmc_opendata_pdf_url,
    strip_markup,
)

logger = logging.getLogger(__name__)

DEFAULT_MAX_RESULTS = 10
MAX_RESULTS_CAP = 50
DEFAULT_TIMEOUT_SECONDS = 15.0
MAX_UNPAYWALL_LOOKUPS = 10
DEFAULT_BIORXIV_LOOKBACK_DAYS = 90
DEFAULT_USER_AGENT = "CellWiki/1.0 (biomedical literature research)"

EUROPE_PMC_SEARCH_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
BIORXIV_DETAILS_BASE_URL = "https://api.biorxiv.org/details"
CROSSREF_WORKS_URL = "https://api.crossref.org/works"
UNPAYWALL_BASE_URL = "https://api.unpaywall.org/v2"
SEMANTIC_SCHOLAR_SEARCH_URL = "https://api.semanticscholar.org/graph/v1/paper/search"
OPENALEX_WORKS_URL = "https://api.openalex.org/works"
PMC_OPENDATA_S3_HOST = "pmc-oa-opendata.s3.amazonaws.com"

_INTERSTITIAL_PDF_HOSTS = frozenset(
    {
        "pmc.ncbi.nlm.nih.gov",
        "www.ncbi.nlm.nih.gov",
        "www.biorxiv.org",
        "www.medrxiv.org",
        "journals.plos.org",
        "www.frontiersin.org",
        "www.mdpi.com",
        "onlinelibrary.wiley.com",
        "academic.oup.com",
        "www.sciencedirect.com",
        "www.cell.com",
        "www.tandfonline.com",
        "journals.sagepub.com",
    }
)

_QUERY_TOKEN_RE = re.compile(r"[A-Za-z0-9]{2,}")
_DOI_IN_TEXT_RE = re.compile(r"10\.\d{4,9}/[^\s\"'<>]+", re.IGNORECASE)


def _safe_int(value: Any) -> int | None:
    if value is None or isinstance(value, bool):
        return None
    try:
        parsed = int(str(value).strip()[:4])
        if 1800 <= parsed <= 2100:
            return parsed
    except (ValueError, TypeError):
        return None
    return None


def _is_https_url(url: str | None) -> bool:
    return bool(url and url.strip().lower().startswith("https://"))


def _clean_url(url: Any) -> str | None:
    if not isinstance(url, str):
        return None
    cleaned = url.strip()
    if not cleaned:
        return None
    lowered = cleaned.lower()
    if lowered.startswith("https://") or lowered.startswith("http://"):
        return cleaned
    return None


def pdf_url_priority(url: str) -> int:
    """Rank OA PDF URLs by programmatic reliability (lower is preferred).

    0: Official open-data buckets & direct HTTPS PDF endpoints (e.g. NCBI PMC AWS S3,
       Springer/Nature/arXiv/Zenodo, or generic direct HTTPS PDF links).
    1: Publisher/web hosts that often serve WAF challenges or HTML interstitials.
    2: Legacy Europe PMC web render endpoints (?pdf=render / ptpmcrender.fcgi) behind WAF.
    3: Non-HTTPS URLs (lowest priority).
    """
    cleaned = (url or "").strip()
    if not _is_https_url(cleaned):
        return 3
    parsed = urlsplit(cleaned)
    host = (parsed.hostname or "").lower()
    path_lower = (parsed.path or "").lower()
    query_lower = (parsed.query or "").lower()
    if host == PMC_OPENDATA_S3_HOST:
        return 0
    if host in {"europepmc.org", "www.europepmc.org"} and (
        "ptpmcrender.fcgi" in path_lower or "pdf=render" in query_lower
    ):
        return 2
    if host in _INTERSTITIAL_PDF_HOSTS:
        return 1
    return 0


def merge_pdf_urls(*groups: Sequence[str | None]) -> tuple[str | None, list[str]]:
    """Deduplicate and stably prioritize candidate OA PDF URLs into (primary, alternates)."""
    deduped: list[str] = []
    seen: set[str] = set()
    for group in groups:
        for raw in group:
            cleaned = _clean_url(raw)
            if cleaned and cleaned not in seen:
                seen.add(cleaned)
                deduped.append(cleaned)
    if not deduped:
        return None, []
    ordered = sorted(deduped, key=pdf_url_priority)
    return ordered[0], ordered[1:]


def _extract_query_tokens(query: str) -> list[str]:
    tokens = [token.lower() for token in _QUERY_TOKEN_RE.findall(query)]
    significant = [token for token in tokens if len(token) >= 3]
    return significant or tokens


def _merge_two_candidates(
    existing: LiteratureCandidate,
    incoming: LiteratureCandidate,
) -> LiteratureCandidate:
    """Merge two candidates representing the same paper, preferring richer OA data."""
    title = existing.title
    if not title or (len(incoming.title) > len(title) and not existing.title.strip()):
        title = incoming.title

    authors = existing.authors if len(existing.authors) >= len(incoming.authors) else incoming.authors
    year = existing.year if existing.year is not None else incoming.year
    journal = existing.journal or incoming.journal
    doi = existing.doi or incoming.doi
    pmid = existing.pmid or incoming.pmid
    pmcid = existing.pmcid or incoming.pmcid

    existing_abs = existing.abstract or ""
    incoming_abs = incoming.abstract or ""
    abstract = (existing_abs if len(existing_abs) >= len(incoming_abs) else incoming_abs) or None

    pdf_url, alternate_pdf_urls = merge_pdf_urls(
        [existing.pdf_url, *existing.alternate_pdf_urls],
        [incoming.pdf_url, *incoming.alternate_pdf_urls],
    )

    landing_url = existing.landing_url or incoming.landing_url
    is_open_access = existing.is_open_access or incoming.is_open_access or bool(pdf_url)

    providers: list[str] = list(existing.source_providers)
    for provider in incoming.source_providers:
        if provider not in providers:
            providers.append(provider)

    return LiteratureCandidate(
        title=title,
        authors=list(authors),
        year=year,
        journal=journal,
        doi=doi,
        pmid=pmid,
        pmcid=pmcid,
        abstract=abstract,
        is_open_access=is_open_access,
        pdf_url=pdf_url,
        alternate_pdf_urls=alternate_pdf_urls,
        source_providers=providers,
        landing_url=landing_url,
    )


def deduplicate_candidates(
    candidates: Sequence[LiteratureCandidate],
) -> list[LiteratureCandidate]:
    """Deduplicate and merge candidates by normalized DOI -> PMID -> normalized title."""
    merged: list[LiteratureCandidate] = []
    doi_index: dict[str, int] = {}
    pmid_index: dict[str, int] = {}
    title_index: dict[str, int] = {}

    for raw_candidate in candidates:
        doi = normalize_doi(raw_candidate.doi)
        pmid = normalize_pmid(raw_candidate.pmid)
        pmcid = normalize_pmcid(raw_candidate.pmcid)
        norm_title = normalize_title(raw_candidate.title)
        candidate = raw_candidate.model_copy(
            update={"doi": doi, "pmid": pmid, "pmcid": pmcid}
        )

        match_idx: int | None = None
        if doi and doi in doi_index:
            match_idx = doi_index[doi]
        elif pmid and pmid in pmid_index:
            match_idx = pmid_index[pmid]
        elif norm_title and norm_title in title_index:
            match_idx = title_index[norm_title]

        if match_idx is None:
            match_idx = len(merged)
            merged.append(candidate)
        else:
            merged[match_idx] = _merge_two_candidates(merged[match_idx], candidate)

        current = merged[match_idx]
        if current.doi:
            doi_index[current.doi] = match_idx
        if current.pmid:
            pmid_index[current.pmid] = match_idx
        current_title = normalize_title(current.title)
        if current_title:
            title_index[current_title] = match_idx

    return merged


def _relevance_score(candidate: LiteratureCandidate, query_tokens: Sequence[str]) -> tuple[int, int, int, int, int]:
    """Deterministic ranking key prioritizing OA PDF availability, cross-source support, and relevance."""
    haystack = f"{candidate.title} {candidate.abstract or ''}".lower()
    token_hits = sum(1 for token in query_tokens if token in haystack) if query_tokens else 0
    has_https_pdf = 1 if _is_https_url(candidate.pdf_url) else 0
    is_oa = 1 if candidate.is_open_access else 0
    provider_count = len(candidate.source_providers)
    year = candidate.year or 0
    return (has_https_pdf, is_oa, token_hits, provider_count, year)


def _format_provider_error(exc: Exception) -> str:
    detail = str(exc).strip().replace("\n", " ")
    if len(detail) > 200:
        detail = detail[:197] + "..."
    return f"{type(exc).__name__}: {detail}" if detail else type(exc).__name__


class LiteratureSearchService:
    """Aggregate open-access biomedical literature search across multiple public APIs."""

    def __init__(
        self,
        *,
        unpaywall_email: str | None = None,
        semantic_scholar_api_key: str | None = None,
        semantic_scholar_api_key_env: str = "SEMANTIC_SCHOLAR_API_KEY",
        timeout_seconds: float = DEFAULT_TIMEOUT_SECONDS,
        default_max_results: int = DEFAULT_MAX_RESULTS,
        client: httpx.Client | None = None,
        user_agent: str = DEFAULT_USER_AGENT,
    ) -> None:
        self.unpaywall_email = (unpaywall_email or "").strip() or None
        self._explicit_s2_key = (semantic_scholar_api_key or "").strip() or None
        self._s2_key_env = (semantic_scholar_api_key_env or "").strip()
        self.timeout_seconds = max(1.0, float(timeout_seconds))
        self.default_max_results = max(1, min(int(default_max_results), MAX_RESULTS_CAP))
        self._injected_client = client
        self.user_agent = user_agent

    def _resolve_semantic_scholar_key(self) -> str | None:
        if self._explicit_s2_key:
            return self._explicit_s2_key
        if self._s2_key_env:
            env_val = os.environ.get(self._s2_key_env, "").strip()
            if env_val:
                return env_val
        return None

    @contextmanager
    def _http_client(self) -> Iterator[httpx.Client]:
        if self._injected_client is not None:
            yield self._injected_client
            return
        with httpx.Client(
            timeout=httpx.Timeout(self.timeout_seconds),
            headers={"User-Agent": self.user_agent},
            follow_redirects=True,
        ) as created:
            yield created

    def search(
        self,
        query: str,
        *,
        max_results: int | None = None,
        year_from: int | None = None,
        open_access_only: bool = False,
    ) -> LiteratureSearchResult:
        """Search across configured biomedical providers and return deduplicated results."""
        cleaned_query = (query or "").strip()
        if not cleaned_query:
            return LiteratureSearchResult(
                query="",
                candidates=[],
                total_found=0,
                providers_queried=[],
                provider_errors={},
            )

        limit = max(
            1,
            min(
                int(max_results) if max_results is not None else self.default_max_results,
                MAX_RESULTS_CAP,
            ),
        )
        s2_key = self._resolve_semantic_scholar_key()

        providers_queried: list[str] = ["europe_pmc", "biorxiv", "crossref"]
        if s2_key:
            providers_queried.append("semantic_scholar")

        provider_errors: dict[str, str] = {}
        raw_candidates: list[LiteratureCandidate] = []

        with self._http_client() as client:
            tasks: list[tuple[str, Any]] = [
                (
                    "europe_pmc",
                    lambda: self._search_europe_pmc(
                        client,
                        cleaned_query,
                        limit=limit,
                        year_from=year_from,
                        open_access_only=open_access_only,
                    ),
                ),
                (
                    "biorxiv",
                    lambda: self._search_biorxiv(
                        client,
                        cleaned_query,
                        limit=limit,
                        year_from=year_from,
                    ),
                ),
                (
                    "crossref",
                    lambda: self._search_crossref(
                        client,
                        cleaned_query,
                        limit=limit,
                        year_from=year_from,
                    ),
                ),
            ]
            if s2_key:
                tasks.append(
                    (
                        "semantic_scholar",
                        lambda key=s2_key: self._search_semantic_scholar(
                            client,
                            cleaned_query,
                            api_key=key,
                            limit=limit,
                            year_from=year_from,
                        ),
                    )
                )

            with ThreadPoolExecutor(max_workers=len(tasks)) as pool:
                future_map = [(name, pool.submit(fn)) for name, fn in tasks]
                for name, future in future_map:
                    try:
                        items = future.result()
                        raw_candidates.extend(items)
                    except Exception as exc:
                        provider_errors[name] = _format_provider_error(exc)
                        logger.warning("Literature provider %s failed: %s", name, provider_errors[name])

            merged = deduplicate_candidates(raw_candidates)

            if self.unpaywall_email and merged:
                providers_queried.append("unpaywall")
                merged = self._enrich_with_unpaywall(
                    client,
                    merged,
                    max_lookups=min(limit, MAX_UNPAYWALL_LOOKUPS),
                    provider_errors=provider_errors,
                )

        if year_from is not None:
            merged = [
                candidate
                for candidate in merged
                if candidate.year is not None and candidate.year >= year_from
            ]
        if open_access_only:
            merged = [
                candidate
                for candidate in merged
                if candidate.is_open_access or bool(candidate.pdf_url)
            ]

        query_tokens = _extract_query_tokens(cleaned_query)
        merged.sort(
            key=lambda item: _relevance_score(item, query_tokens),
            reverse=True,
        )

        total_found = len(merged)
        bounded = merged[:limit]
        return LiteratureSearchResult(
            query=cleaned_query,
            candidates=bounded,
            total_found=total_found,
            providers_queried=providers_queried,
            provider_errors=provider_errors,
        )

    def lookup_identifier(self, identifier: str) -> LiteratureCandidate | None:
        """Resolve a single DOI, PMID, or PMCID across providers into one merged candidate."""
        raw = (identifier or "").strip()
        if not raw:
            return None

        doi = normalize_doi(raw)
        pmcid = normalize_pmcid(raw) if raw.upper().startswith(("PMC", "PMCID:")) else None
        pmid = normalize_pmid(raw) if not doi and not pmcid else None

        collected: list[LiteratureCandidate] = []
        with self._http_client() as client:
            if doi:
                epmc_query = f'DOI:"{doi}"'
            elif pmcid:
                epmc_query = f"PMCID:{pmcid}"
            elif pmid:
                epmc_query = f"EXT_ID:{pmid} AND SRC:MED"
            else:
                return None

            try:
                collected.extend(
                    self._search_europe_pmc(
                        client,
                        epmc_query,
                        limit=3,
                        year_from=None,
                        open_access_only=False,
                    )
                )
            except Exception as exc:
                logger.debug("Europe PMC identifier lookup failed for %s: %s", raw, exc)

            resolved_doi = doi
            if not resolved_doi:
                for item in collected:
                    if item.doi:
                        resolved_doi = item.doi
                        break

            if resolved_doi:
                if resolved_doi.startswith("10.1101/"):
                    try:
                        collected.extend(self._lookup_biorxiv_doi(client, resolved_doi))
                    except Exception as exc:
                        logger.debug("bioRxiv DOI lookup failed for %s: %s", resolved_doi, exc)

                try:
                    crossref_item = self._lookup_crossref_doi(client, resolved_doi)
                    if crossref_item is not None:
                        collected.append(crossref_item)
                except Exception as exc:
                    logger.debug("Crossref DOI lookup failed for %s: %s", resolved_doi, exc)

            merged = deduplicate_candidates(collected)
            if self.unpaywall_email and resolved_doi:
                if merged:
                    merged = self._enrich_with_unpaywall(
                        client,
                        merged,
                        max_lookups=1,
                        provider_errors={},
                    )
                else:
                    try:
                        upw = self._lookup_unpaywall(client, resolved_doi)
                        if upw is not None:
                            merged = [upw]
                    except Exception as exc:
                        logger.debug("Unpaywall DOI lookup failed for %s: %s", resolved_doi, exc)

        if not merged:
            return None
        return merged[0]

    # ------------------------------------------------------------------
    # Provider adapters
    # ------------------------------------------------------------------

    def _search_europe_pmc(
        self,
        client: httpx.Client,
        query: str,
        *,
        limit: int,
        year_from: int | None,
        open_access_only: bool,
    ) -> list[LiteratureCandidate]:
        parts = [query]
        if year_from is not None:
            parts.append(f"PUB_YEAR:[{year_from} TO 2100]")
        if open_access_only:
            parts.append("OPEN_ACCESS:Y")
        params = {
            "query": " AND ".join(parts),
            "format": "json",
            "resultType": "core",
            "pageSize": str(min(max(limit * 2, 10), MAX_RESULTS_CAP)),
        }
        response = client.get(EUROPE_PMC_SEARCH_URL, params=params)
        response.raise_for_status()
        payload = response.json()
        raw_items = (payload.get("resultList") or {}).get("result", [])
        if not isinstance(raw_items, list):
            return []

        results: list[LiteratureCandidate] = []
        for item in raw_items:
            if not isinstance(item, dict):
                continue
            title = strip_markup(item.get("title"))
            if not title:
                continue
            title = title.rstrip(".")
            authors = self._parse_europe_pmc_authors(item)
            doi = normalize_doi(item.get("doi"))
            pmid = normalize_pmid(item.get("pmid"))
            pmcid = normalize_pmcid(item.get("pmcid"))
            year = _safe_int(item.get("pubYear"))
            journal = self._parse_europe_pmc_journal(item)
            abstract = strip_markup(item.get("abstractText"))
            is_oa = str(item.get("isOpenAccess", "")).strip().upper() == "Y"
            pdf_url, alternate_pdf_urls, landing_url = self._parse_europe_pmc_urls(
                item,
                doi=doi,
                pmid=pmid,
                pmcid=pmcid,
                is_oa=is_oa,
            )
            results.append(
                LiteratureCandidate(
                    title=title,
                    authors=authors,
                    year=year,
                    journal=journal,
                    doi=doi,
                    pmid=pmid,
                    pmcid=pmcid,
                    abstract=abstract,
                    is_open_access=is_oa or bool(pdf_url),
                    pdf_url=pdf_url,
                    alternate_pdf_urls=alternate_pdf_urls,
                    source_providers=["europe_pmc"],
                    landing_url=landing_url,
                )
            )
        return results

    @staticmethod
    def _parse_europe_pmc_authors(item: dict[str, Any]) -> list[str]:
        author_list = item.get("authorList", {})
        authors_raw = author_list.get("author", []) if isinstance(author_list, dict) else []
        parsed: list[str] = []
        if isinstance(authors_raw, list):
            for entry in authors_raw:
                if not isinstance(entry, dict):
                    continue
                full = str(entry.get("fullName") or "").strip()
                if not full:
                    first = str(entry.get("firstName") or "").strip()
                    last = str(entry.get("lastName") or "").strip()
                    full = f"{first} {last}".strip()
                if not full:
                    full = str(entry.get("collectiveName") or "").strip()
                if full:
                    parsed.append(full)
        if not parsed:
            author_str = str(item.get("authorString") or "").strip().rstrip(".")
            if author_str:
                parsed = [part.strip() for part in author_str.split(",") if part.strip()]
        return parsed

    @staticmethod
    def _parse_europe_pmc_journal(item: dict[str, Any]) -> str | None:
        journal_info = item.get("journalInfo")
        if isinstance(journal_info, dict):
            journal_obj = journal_info.get("journal")
            if isinstance(journal_obj, dict):
                title = str(journal_obj.get("title") or journal_obj.get("medlineAbbreviation") or "").strip()
                if title:
                    return title
        direct = str(item.get("journalTitle") or "").strip()
        return direct or None

    @staticmethod
    def _parse_europe_pmc_urls(
        item: dict[str, Any],
        *,
        doi: str | None,
        pmid: str | None,
        pmcid: str | None,
        is_oa: bool,
    ) -> tuple[str | None, list[str], str | None]:
        pdf_candidates: list[str] = []
        landing_url: str | None = None
        ft_wrapper = item.get("fullTextUrlList")
        entries = ft_wrapper.get("fullTextUrl", []) if isinstance(ft_wrapper, dict) else []
        if isinstance(entries, list):
            for entry in entries:
                if not isinstance(entry, dict):
                    continue
                url = _clean_url(entry.get("url"))
                if not url:
                    continue
                doc_style = str(entry.get("documentStyle") or "").strip().lower()
                avail_code = str(entry.get("availabilityCode") or "").strip().upper()
                avail_text = str(entry.get("availability") or "").strip().lower()
                entry_is_oa = avail_code in {"OA", "F"} or "open" in avail_text or "free" in avail_text
                if doc_style == "pdf" and (entry_is_oa or is_oa):
                    pdf_candidates.append(url)
                elif doc_style in {"html", "doi"} and landing_url is None:
                    landing_url = url

        if pmcid and is_oa:
            # Official NCBI PMC Open Access AWS Open Data direct HTTPS PDF (no WAF/bot wall).
            pdf_candidates.append(pmc_opendata_pdf_url(pmcid))
            pdf_candidates.append(
                f"https://europepmc.org/backend/ptpmcrender.fcgi?accid={pmcid}&blobtype=pdf"
            )

        pdf_url, alternate_pdf_urls = merge_pdf_urls(pdf_candidates)

        if landing_url is None:
            if doi:
                landing_url = f"https://doi.org/{doi}"
            elif pmcid:
                landing_url = f"https://europepmc.org/article/PMC/{pmcid}"
            elif pmid:
                landing_url = f"https://europepmc.org/article/MED/{pmid}"
        return pdf_url, alternate_pdf_urls, landing_url

    def _search_biorxiv(
        self,
        client: httpx.Client,
        query: str,
        *,
        limit: int,
        year_from: int | None,
    ) -> list[LiteratureCandidate]:
        doi_match = _DOI_IN_TEXT_RE.search(query)
        if doi_match:
            candidate_doi = normalize_doi(doi_match.group(0))
            if candidate_doi and candidate_doi.startswith("10.1101/"):
                return self._lookup_biorxiv_doi(client, candidate_doi)[:limit]

        end_date = datetime.now(UTC).date()
        start_date = end_date - timedelta(days=DEFAULT_BIORXIV_LOOKBACK_DAYS)
        if year_from is not None and year_from > start_date.year:
            start_date = datetime(year_from, 1, 1, tzinfo=UTC).date()

        url = f"{BIORXIV_DETAILS_BASE_URL}/biorxiv/{start_date.isoformat()}/{end_date.isoformat()}/0/json"
        response = client.get(url)
        response.raise_for_status()
        payload = response.json()
        collection = payload.get("collection", [])
        if not isinstance(collection, list):
            return []

        tokens = _extract_query_tokens(query)
        matched: list[tuple[int, LiteratureCandidate]] = []
        for item in collection:
            if not isinstance(item, dict):
                continue
            candidate = self._parse_biorxiv_item(item)
            if candidate is None:
                continue
            haystack = " ".join(
                [
                    candidate.title,
                    candidate.abstract or "",
                    " ".join(candidate.authors),
                    candidate.doi or "",
                    str(item.get("category") or ""),
                ]
            ).lower()
            hits = sum(1 for token in tokens if token in haystack)
            if tokens and hits == 0:
                continue
            matched.append((hits, candidate))

        matched.sort(key=lambda pair: (pair[0], pair[1].year or 0), reverse=True)
        return [candidate for _, candidate in matched[:limit]]

    def _lookup_biorxiv_doi(
        self,
        client: httpx.Client,
        doi: str,
    ) -> list[LiteratureCandidate]:
        encoded = quote(doi, safe="/")
        for server in ("biorxiv", "medrxiv"):
            url = f"{BIORXIV_DETAILS_BASE_URL}/{server}/{encoded}"
            response = client.get(url)
            response.raise_for_status()
            payload = response.json()
            collection = payload.get("collection", [])
            if isinstance(collection, list) and collection:
                latest = collection[-1]
                if isinstance(latest, dict):
                    parsed = self._parse_biorxiv_item(latest, default_server=server)
                    if parsed is not None:
                        return [parsed]
        return []

    @staticmethod
    def _parse_biorxiv_item(
        item: dict[str, Any],
        *,
        default_server: str = "biorxiv",
    ) -> LiteratureCandidate | None:
        title = strip_markup(item.get("title"))
        if not title:
            return None
        doi = normalize_doi(item.get("doi"))
        authors_raw = str(item.get("authors") or "").strip()
        authors = [part.strip() for part in authors_raw.split(";") if part.strip()] if authors_raw else []
        year = _safe_int(item.get("date"))
        server = str(item.get("server") or default_server).strip().lower()
        if server not in {"biorxiv", "medrxiv"}:
            server = default_server
        version = str(item.get("version") or "1").strip()
        if not version.isdigit():
            version = "1"
        pdf_url = f"https://www.{server}.org/content/{doi}v{version}.full.pdf" if doi else None
        landing_url = f"https://www.{server}.org/content/{doi}v{version}" if doi else None
        abstract = strip_markup(item.get("abstract"))
        provider_tag = "medrxiv" if server == "medrxiv" else "biorxiv"
        return LiteratureCandidate(
            title=title,
            authors=authors,
            year=year,
            journal="medRxiv" if server == "medrxiv" else "bioRxiv",
            doi=doi,
            abstract=abstract,
            is_open_access=True,
            pdf_url=pdf_url,
            source_providers=[provider_tag],
            landing_url=landing_url,
        )

    def _search_crossref(
        self,
        client: httpx.Client,
        query: str,
        *,
        limit: int,
        year_from: int | None,
    ) -> list[LiteratureCandidate]:
        params: dict[str, str] = {
            "query": query,
            "rows": str(min(max(limit, 5), MAX_RESULTS_CAP)),
        }
        if year_from is not None:
            params["filter"] = f"from-pub-date:{year_from}"
        if self.unpaywall_email:
            params["mailto"] = self.unpaywall_email

        response = client.get(CROSSREF_WORKS_URL, params=params)
        response.raise_for_status()
        payload = response.json()
        items = (payload.get("message") or {}).get("items", [])
        if not isinstance(items, list):
            return []

        results: list[LiteratureCandidate] = []
        for item in items:
            if not isinstance(item, dict):
                continue
            candidate = self._parse_crossref_item(item)
            if candidate is not None:
                results.append(candidate)
        return results

    def _lookup_crossref_doi(
        self,
        client: httpx.Client,
        doi: str,
    ) -> LiteratureCandidate | None:
        encoded = quote(doi, safe="")
        params: dict[str, str] = {}
        if self.unpaywall_email:
            params["mailto"] = self.unpaywall_email
        response = client.get(f"{CROSSREF_WORKS_URL}/{encoded}", params=params)
        if response.status_code == 404:
            return None
        response.raise_for_status()
        payload = response.json()
        message = payload.get("message")
        if not isinstance(message, dict):
            return None
        return self._parse_crossref_item(message)

    @staticmethod
    def _parse_crossref_item(item: dict[str, Any]) -> LiteratureCandidate | None:
        titles = item.get("title")
        raw_title = titles[0] if isinstance(titles, list) and titles else item.get("title")
        title = strip_markup(str(raw_title) if raw_title else None)
        if not title:
            return None

        authors: list[str] = []
        raw_authors = item.get("author", [])
        if isinstance(raw_authors, list):
            for author in raw_authors:
                if not isinstance(author, dict):
                    continue
                given = str(author.get("given") or "").strip()
                family = str(author.get("family") or "").strip()
                full = f"{given} {family}".strip() or str(author.get("name") or "").strip()
                if full:
                    authors.append(full)

        year: int | None = None
        for date_key in ("published-print", "published-online", "published", "issued", "created"):
            date_obj = item.get(date_key)
            if isinstance(date_obj, dict):
                parts = date_obj.get("date-parts")
                if isinstance(parts, list) and parts and isinstance(parts[0], list) and parts[0]:
                    year = _safe_int(parts[0][0])
                    if year is not None:
                        break

        containers = item.get("container-title")
        journal: str | None = None
        if isinstance(containers, list) and containers:
            journal = str(containers[0]).strip() or None

        doi = normalize_doi(item.get("DOI"))
        abstract = strip_markup(item.get("abstract"))
        landing_url = _clean_url(item.get("URL")) or (f"https://doi.org/{doi}" if doi else None)

        has_oa_license = False
        licenses = item.get("license", [])
        if isinstance(licenses, list):
            for lic in licenses:
                if isinstance(lic, dict):
                    lic_url = str(lic.get("URL") or "").lower()
                    if "creativecommons.org" in lic_url or "open-access" in lic_url:
                        has_oa_license = True
                        break

        pdf_candidates: list[str] = []
        links = item.get("link", [])
        if isinstance(links, list):
            for link in links:
                if not isinstance(link, dict):
                    continue
                ctype = str(link.get("content-type") or "").lower()
                link_url = _clean_url(link.get("URL"))
                if link_url and "pdf" in ctype and has_oa_license:
                    pdf_candidates.append(link_url)
        pdf_url, alternate_pdf_urls = merge_pdf_urls(pdf_candidates)

        return LiteratureCandidate(
            title=title,
            authors=authors,
            year=year,
            journal=journal,
            doi=doi,
            abstract=abstract,
            is_open_access=has_oa_license or bool(pdf_url),
            pdf_url=pdf_url,
            alternate_pdf_urls=alternate_pdf_urls,
            source_providers=["crossref"],
            landing_url=landing_url,
        )

    def _search_semantic_scholar(
        self,
        client: httpx.Client,
        query: str,
        *,
        api_key: str,
        limit: int,
        year_from: int | None,
    ) -> list[LiteratureCandidate]:
        params: dict[str, str] = {
            "query": query,
            "limit": str(min(max(limit, 1), MAX_RESULTS_CAP)),
            "fields": "title,authors,year,venue,externalIds,abstract,isOpenAccess,openAccessPdf,url",
        }
        if year_from is not None:
            params["year"] = f"{year_from}-"

        response = client.get(
            SEMANTIC_SCHOLAR_SEARCH_URL,
            params=params,
            headers={"x-api-key": api_key},
        )
        response.raise_for_status()
        payload = response.json()
        items = payload.get("data", [])
        if not isinstance(items, list):
            return []

        results: list[LiteratureCandidate] = []
        for item in items:
            if not isinstance(item, dict):
                continue
            title = strip_markup(item.get("title"))
            if not title:
                continue
            authors: list[str] = []
            raw_authors = item.get("authors", [])
            if isinstance(raw_authors, list):
                for author in raw_authors:
                    if isinstance(author, dict):
                        name = str(author.get("name") or "").strip()
                        if name:
                            authors.append(name)
            raw_ext_ids = item.get("externalIds")
            ext_ids: dict[str, Any] = raw_ext_ids if isinstance(raw_ext_ids, dict) else {}
            doi = normalize_doi(ext_ids.get("DOI"))
            pmid = normalize_pmid(ext_ids.get("PubMed"))
            pmcid = normalize_pmcid(ext_ids.get("PubMedCentral"))
            oa_pdf_obj = item.get("openAccessPdf")
            pdf_url = _clean_url(oa_pdf_obj.get("url")) if isinstance(oa_pdf_obj, dict) else None
            landing_url = _clean_url(item.get("url")) or (f"https://doi.org/{doi}" if doi else None)
            is_oa = bool(item.get("isOpenAccess")) or bool(pdf_url)

            results.append(
                LiteratureCandidate(
                    title=title,
                    authors=authors,
                    year=_safe_int(item.get("year")),
                    journal=str(item.get("venue") or "").strip() or None,
                    doi=doi,
                    pmid=pmid,
                    pmcid=pmcid,
                    abstract=strip_markup(item.get("abstract")),
                    is_open_access=is_oa,
                    pdf_url=pdf_url,
                    source_providers=["semantic_scholar"],
                    landing_url=landing_url,
                )
            )
        return results

    def _enrich_with_unpaywall(
        self,
        client: httpx.Client,
        candidates: list[LiteratureCandidate],
        *,
        max_lookups: int,
        provider_errors: dict[str, str],
    ) -> list[LiteratureCandidate]:
        enriched = list(candidates)
        lookups_done = 0
        for idx, candidate in enumerate(enriched):
            if lookups_done >= max_lookups:
                break
            if not candidate.doi or _is_https_url(candidate.pdf_url):
                continue
            lookups_done += 1
            try:
                upw = self._lookup_unpaywall(client, candidate.doi)
                if upw is not None:
                    enriched[idx] = _merge_two_candidates(candidate, upw)
            except Exception as exc:
                if "unpaywall" not in provider_errors:
                    provider_errors["unpaywall"] = _format_provider_error(exc)
                logger.warning("Unpaywall lookup failed for %s: %s", candidate.doi, exc)
        return enriched

    def _lookup_unpaywall(
        self,
        client: httpx.Client,
        doi: str,
    ) -> LiteratureCandidate | None:
        if not self.unpaywall_email:
            return None
        encoded = quote(doi, safe="")
        response = client.get(
            f"{UNPAYWALL_BASE_URL}/{encoded}",
            params={"email": self.unpaywall_email},
        )
        if response.status_code == 404:
            return None
        response.raise_for_status()
        payload = response.json()
        if not isinstance(payload, dict):
            return None

        is_oa = bool(payload.get("is_oa"))
        pdf_url: str | None = None
        landing_url: str | None = None

        best_loc = payload.get("best_oa_location")
        locations: list[dict[str, Any]] = []
        if isinstance(best_loc, dict):
            locations.append(best_loc)
        other_locs = payload.get("oa_locations")
        if isinstance(other_locs, list):
            for loc in other_locs:
                if isinstance(loc, dict) and loc is not best_loc:
                    locations.append(loc)

        pdf_candidates: list[str] = []
        for loc in locations:
            candidate_pdf = _clean_url(loc.get("url_for_pdf"))
            if candidate_pdf:
                pdf_candidates.append(candidate_pdf)
            if landing_url is None:
                landing_url = _clean_url(loc.get("url_for_landing_page")) or _clean_url(loc.get("url"))
        pdf_url, alternate_pdf_urls = merge_pdf_urls(pdf_candidates)

        if not landing_url:
            landing_url = _clean_url(payload.get("doi_url")) or f"https://doi.org/{doi}"

        title = strip_markup(payload.get("title")) or doi
        year = _safe_int(payload.get("year"))
        journal = str(payload.get("journal_name") or "").strip() or None
        authors: list[str] = []
        z_authors = payload.get("z_authors")
        if isinstance(z_authors, list):
            for author in z_authors:
                if isinstance(author, dict):
                    given = str(author.get("given") or "").strip()
                    family = str(author.get("family") or "").strip()
                    full = f"{given} {family}".strip()
                    if full:
                        authors.append(full)

        return LiteratureCandidate(
            title=title,
            authors=authors,
            year=year,
            journal=journal,
            doi=normalize_doi(payload.get("doi")) or doi,
            is_open_access=is_oa or bool(pdf_url),
            pdf_url=pdf_url,
            alternate_pdf_urls=alternate_pdf_urls,
            source_providers=["unpaywall"],
            landing_url=landing_url,
        )

    def lookup_openalex_oa(
        self,
        client: httpx.Client,
        doi: str,
    ) -> tuple[str | None, list[str]]:
        """Query the public OpenAlex API by DOI for legitimate OA PDF URLs and PMCID."""
        cleaned_doi = normalize_doi(doi)
        if not cleaned_doi:
            return None, []
        params: dict[str, str] = {}
        if self.unpaywall_email:
            params["mailto"] = self.unpaywall_email
        encoded = quote(f"https://doi.org/{cleaned_doi}", safe=":/")
        response = client.get(f"{OPENALEX_WORKS_URL}/{encoded}", params=params)
        if response.status_code == 404:
            return None, []
        response.raise_for_status()
        payload = response.json()
        if not isinstance(payload, dict):
            return None, []

        pmcid: str | None = None
        ids_obj = payload.get("ids")
        if isinstance(ids_obj, dict):
            raw_pmc = str(ids_obj.get("pmc") or "").strip()
            if raw_pmc:
                pmc_match = re.search(r"PMC\d+", raw_pmc, re.IGNORECASE)
                if pmc_match:
                    pmcid = normalize_pmcid(pmc_match.group(0))

        pdf_candidates: list[str] = []
        pmc_scan_urls: list[str] = []
        oa_obj = payload.get("open_access")
        is_oa = bool(oa_obj.get("is_oa")) if isinstance(oa_obj, dict) else False
        if isinstance(oa_obj, dict):
            oa_url = _clean_url(oa_obj.get("oa_url"))
            if oa_url:
                pmc_scan_urls.append(oa_url)
                if oa_url.lower().endswith(".pdf") or "/pdf" in oa_url.lower():
                    pdf_candidates.append(oa_url)

        for key in ("best_oa_location", "primary_location"):
            loc = payload.get(key)
            if isinstance(loc, dict) and (loc.get("is_oa") or is_oa):
                cand = _clean_url(loc.get("pdf_url"))
                landing_cand = _clean_url(loc.get("landing_page_url"))
                if landing_cand:
                    pmc_scan_urls.append(landing_cand)
                if cand:
                    pmc_scan_urls.append(cand)
                    pdf_candidates.append(cand)

        locations = payload.get("locations")
        if isinstance(locations, list):
            for loc in locations:
                if isinstance(loc, dict) and loc.get("is_oa"):
                    cand = _clean_url(loc.get("pdf_url"))
                    landing_cand = _clean_url(loc.get("landing_page_url"))
                    if landing_cand:
                        pmc_scan_urls.append(landing_cand)
                    if cand:
                        pmc_scan_urls.append(cand)
                        pdf_candidates.append(cand)

        if pmcid is None:
            pmc_hosts = {
                "pmc.ncbi.nlm.nih.gov",
                "www.ncbi.nlm.nih.gov",
                "ncbi.nlm.nih.gov",
                "europepmc.org",
                PMC_OPENDATA_S3_HOST,
            }
            for scan_url in pmc_scan_urls:
                host = (urlsplit(scan_url).hostname or "").lower()
                if host in pmc_hosts:
                    pmc_match = re.search(r"\bPMC\d+\b", scan_url, re.IGNORECASE)
                    if pmc_match:
                        pmcid = normalize_pmcid(pmc_match.group(0))
                        if pmcid:
                            break

        if pmcid and (is_oa or pdf_candidates):
            pdf_candidates.append(pmc_opendata_pdf_url(pmcid))

        primary, alternates = merge_pdf_urls(pdf_candidates)
        ordered = ([primary] if primary else []) + alternates
        return pmcid, ordered


__all__ = [
    "DEFAULT_MAX_RESULTS",
    "DEFAULT_TIMEOUT_SECONDS",
    "LiteratureSearchService",
    "MAX_RESULTS_CAP",
    "OPENALEX_WORKS_URL",
    "PMC_OPENDATA_S3_HOST",
    "deduplicate_candidates",
    "merge_pdf_urls",
    "pdf_url_priority",
]
