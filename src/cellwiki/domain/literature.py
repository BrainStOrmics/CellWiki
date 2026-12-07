# =============================================================================
# 外部生物医学文献检索与获取领域合约
# =============================================================================
# 定义多源开放获取（OA）文献检索候选条目、检索聚合结果与 PDF 下载结果模型，
# 以及 DOI / PMID / PMCID / 标题规范化工具函数，供检索服务、下载服务与上层
# Agent 工具共享。所有合约继承 ContractModel（不可变、禁止额外字段）。
# =============================================================================

"""Domain contracts and identifier normalizers for biomedical literature services."""

from __future__ import annotations

import html
import re
from typing import Any, Literal

from pydantic import Field

from cellwiki.domain.contracts import ContractModel

LiteratureAcquireStatus = Literal["downloaded", "paywall_or_unavailable", "error"]

_DOI_PREFIX_RE = re.compile(
    r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)",
    re.IGNORECASE,
)
_DOI_BODY_RE = re.compile(r"^10\.\d{4,9}/\S+$")
_PMID_PREFIX_RE = re.compile(r"^pmid:\s*", re.IGNORECASE)
_PMCID_RE = re.compile(r"^(?:pmcid:\s*)?(?:pmc)?(\d+)$", re.IGNORECASE)
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_NON_ALNUM_RE = re.compile(r"[^\w\s]", re.UNICODE)
_WHITESPACE_RE = re.compile(r"\s+")


def strip_markup(raw: str | None) -> str | None:
    """Remove simple XML/HTML markup (e.g. JATS abstract tags) and collapse spaces."""
    if not raw:
        return None
    unescaped = html.unescape(raw)
    cleaned = _HTML_TAG_RE.sub(" ", unescaped)
    cleaned = _WHITESPACE_RE.sub(" ", cleaned).strip()
    return cleaned or None


def normalize_doi(raw: str | None) -> str | None:
    """Normalize a DOI string to lowercase canonical form without URL/prefix."""
    if not raw:
        return None
    text = raw.strip()
    text = _DOI_PREFIX_RE.sub("", text).strip()
    text = text.rstrip(".,;)")
    if not text:
        return None
    lowered = text.lower()
    if not _DOI_BODY_RE.fullmatch(lowered):
        return None
    return lowered


def normalize_pmid(raw: str | int | None) -> str | None:
    """Normalize a PubMed ID to a canonical digits-only string."""
    if raw is None:
        return None
    text = str(raw).strip()
    text = _PMID_PREFIX_RE.sub("", text).strip()
    if not text or not text.isdigit():
        return None
    return text


def normalize_pmcid(raw: str | None) -> str | None:
    """Normalize a PubMed Central ID to canonical 'PMC<digits>' form."""
    if not raw:
        return None
    text = raw.strip()
    match = _PMCID_RE.fullmatch(text)
    if not match:
        return None
    return f"PMC{match.group(1)}"


def normalize_title(raw: str | None) -> str:
    """Normalize an article title for case/punctuation-insensitive deduplication."""
    cleaned = strip_markup(raw)
    if not cleaned:
        return ""
    lowered = cleaned.lower()
    alnum_only = _NON_ALNUM_RE.sub(" ", lowered)
    return _WHITESPACE_RE.sub(" ", alnum_only).strip()


def pmc_opendata_pdf_url(pmcid: str, version: int = 1) -> str:
    """Return the official NCBI PMC Open Access AWS S3 HTTPS PDF URL for a PMCID."""
    normalized = normalize_pmcid(pmcid) or pmcid.strip().upper()
    return f"https://pmc-oa-opendata.s3.amazonaws.com/{normalized}.{version}/{normalized}.{version}.pdf"


class LiteratureCandidate(ContractModel):
    """One deduplicated biomedical literature candidate aggregated across providers."""

    title: str
    authors: list[str] = Field(default_factory=list)
    year: int | None = None
    journal: str | None = None
    doi: str | None = None
    pmid: str | None = None
    pmcid: str | None = None
    abstract: str | None = None
    is_open_access: bool = False
    pdf_url: str | None = None
    alternate_pdf_urls: list[str] = Field(default_factory=list)
    source_providers: list[str] = Field(default_factory=list)
    landing_url: str | None = None

    def to_payload(self) -> dict[str, Any]:
        return self.model_dump(mode="json")


class LiteratureSearchResult(ContractModel):
    """Bounded result of a multi-provider biomedical literature search."""

    query: str
    candidates: list[LiteratureCandidate] = Field(default_factory=list)
    total_found: int = Field(default=0, ge=0)
    providers_queried: list[str] = Field(default_factory=list)
    provider_errors: dict[str, str] = Field(default_factory=dict)

    def to_payload(self) -> dict[str, Any]:
        return self.model_dump(mode="json")


class LiteratureAcquireResult(ContractModel):
    """Outcome of attempting to acquire an open-access PDF for a paper."""

    status: LiteratureAcquireStatus
    source_id: str | None = None
    raw_path: str | None = None
    pdf_path: str | None = None
    meta_path: str | None = None
    doi: str | None = None
    abstract: str | None = None
    landing_url: str | None = None
    message: str = ""
    sha256: str | None = None

    def to_payload(self) -> dict[str, Any]:
        return self.model_dump(mode="json")


__all__ = [
    "LiteratureAcquireResult",
    "LiteratureAcquireStatus",
    "LiteratureCandidate",
    "LiteratureSearchResult",
    "normalize_doi",
    "normalize_pmcid",
    "normalize_pmid",
    "normalize_title",
    "pmc_opendata_pdf_url",
    "strip_markup",
]
