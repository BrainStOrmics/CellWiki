"""Unit tests for external biomedical OA literature search and acquisition services."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import httpx
import pytest
from pydantic import ValidationError

from cellwiki.domain.literature import (
    LiteratureAcquireResult,
    LiteratureCandidate,
    LiteratureSearchResult,
    normalize_doi,
    normalize_pmcid,
    normalize_pmid,
    normalize_title,
)
from cellwiki.services.literature_acquire import (
    MAX_PDF_BYTES,
    LiteratureAcquireService,
    SSRFBlockedError,
    validate_download_url,
)
from cellwiki.services.literature_search import (
    LiteratureSearchService,
    deduplicate_candidates,
)

SAMPLE_PDF_BYTES = b"%PDF-1.7\n1 0 obj\n<< /Type /Catalog >>\nendobj\n%%EOF\n"
SAMPLE_PDF_SHA256 = hashlib.sha256(SAMPLE_PDF_BYTES).hexdigest()


def _public_dns(_host: str, _port: int) -> list[str]:
    return ["193.62.193.80"]


# ---------------------------------------------------------------------------
# Domain contract & normalizer tests
# ---------------------------------------------------------------------------


def test_identifier_normalizers_and_strict_contracts() -> None:
    assert normalize_doi("https://doi.org/10.1038/S41586-024-0001.") == "10.1038/s41586-024-0001"
    assert normalize_doi("DOI: 10.1101/2024.01.02.573901") == "10.1101/2024.01.02.573901"
    assert normalize_doi("not-a-doi") is None

    assert normalize_pmid("PMID: 38123456") == "38123456"
    assert normalize_pmid(38123456) == "38123456"
    assert normalize_pmid("abc") is None

    assert normalize_pmcid("pmc10987654") == "PMC10987654"
    assert normalize_pmcid("PMCID: 10987654") == "PMC10987654"
    assert normalize_pmcid("invalid") is None

    assert normalize_title("<i>Single-Cell</i> Atlas: Glioma!") == "single cell atlas glioma"

    cand = LiteratureCandidate(title="Glioma Atlas", doi="10.1038/test")
    assert cand.to_payload()["title"] == "Glioma Atlas"
    with pytest.raises(ValidationError):
        LiteratureCandidate(title="Glioma Atlas", unexpected_field="nope")  # type: ignore[call-arg]

    res = LiteratureAcquireResult(status="paywall_or_unavailable", doi="10.1038/test")
    assert res.to_payload()["status"] == "paywall_or_unavailable"
    with pytest.raises(ValidationError):
        LiteratureAcquireResult(status="unknown")  # type: ignore[arg-type]


# ---------------------------------------------------------------------------
# Search aggregation, deduplication & resilience tests
# ---------------------------------------------------------------------------


def test_deduplicate_candidates_by_doi_pmid_and_title() -> None:
    candidates = [
        LiteratureCandidate(
            title="Single-cell transcriptomics of human glioblastoma.",
            authors=["Alice Zhang"],
            year=2024,
            doi="https://doi.org/10.1038/S41586-024-11111",
            pmid="38100001",
            abstract="Short abstract.",
            source_providers=["europe_pmc"],
        ),
        LiteratureCandidate(
            title="Single-cell transcriptomics of human glioblastoma",
            authors=["Alice Zhang", "Bob Li"],
            journal="Nature",
            doi="10.1038/s41586-024-11111",
            abstract="Much longer and richer abstract describing marker genes.",
            source_providers=["crossref"],
        ),
        LiteratureCandidate(
            title="Single cell transcriptomics of human glioblastoma",
            pmid="PMID:38100001",
            pmcid="PMC10999999",
            is_open_access=True,
            pdf_url="https://europepmc.org/backend/ptpmcrender.fcgi?accid=PMC10999999&blobtype=pdf",
            source_providers=["semantic_scholar"],
        ),
        LiteratureCandidate(
            title="<i>Single-Cell</i> Transcriptomics of Human Glioblastoma!",
            source_providers=["biorxiv"],
            landing_url="https://www.biorxiv.org/content/10.1101/2024.01.01.111111v1",
        ),
        LiteratureCandidate(
            title="Distinct microglia states in brain development",
            year=2023,
            doi="10.1016/j.cell.2023.01.001",
            source_providers=["crossref"],
        ),
    ]

    merged = deduplicate_candidates(candidates)
    assert len(merged) == 2

    first = merged[0]
    assert first.doi == "10.1038/s41586-024-11111"
    assert first.pmid == "38100001"
    assert first.pmcid == "PMC10999999"
    assert first.journal == "Nature"
    assert first.authors == ["Alice Zhang", "Bob Li"]
    assert "richer abstract" in (first.abstract or "")
    assert first.is_open_access is True
    assert first.pdf_url is not None and first.pdf_url.startswith("https://")
    assert first.source_providers == ["europe_pmc", "crossref", "semantic_scholar", "biorxiv"]


def test_multi_source_search_with_unpaywall_and_semantic_scholar(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("SEMANTIC_SCHOLAR_API_KEY", "test-s2-secret-key")
    seen_s2_key: list[str | None] = []
    seen_unpaywall_emails: list[str | None] = []

    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        if "ebi.ac.uk/europepmc" in url:
            return httpx.Response(
                200,
                json={
                    "resultList": {
                        "result": [
                            {
                                "title": "Glioma single-cell atlas.",
                                "pubYear": "2024",
                                "doi": "10.1038/s41586-024-00001",
                                "pmid": "38123456",
                                "journalInfo": {"journal": {"title": "Nature"}},
                                "authorList": {"author": [{"fullName": "Jane Doe"}]},
                                "abstractText": "<p>Comprehensive single-cell glioma map.</p>",
                                "isOpenAccess": "N",
                            }
                        ]
                    }
                },
            )
        if "api.biorxiv.org" in url:
            return httpx.Response(
                200,
                json={
                    "collection": [
                        {
                            "doi": "10.1101/2024.05.01.591000",
                            "title": "Preprint glioma spatial atlas",
                            "authors": "Chen, W.; Lin, Y.",
                            "date": "2024-05-02",
                            "version": "2",
                            "server": "biorxiv",
                            "abstract": "Spatial transcriptomics of glioma.",
                            "category": "cancer biology",
                        },
                        {
                            "doi": "10.1101/2024.05.01.591999",
                            "title": "Unrelated botany observation",
                            "authors": "Plant, A.",
                            "date": "2024-05-02",
                            "version": "1",
                            "server": "biorxiv",
                            "abstract": "Photosynthesis in alpine moss.",
                            "category": "plant biology",
                        },
                    ]
                },
            )
        if "api.crossref.org" in url:
            return httpx.Response(
                200,
                json={
                    "message": {
                        "items": [
                            {
                                "title": ["Glioma single-cell atlas"],
                                "DOI": "10.1038/S41586-024-00001",
                                "author": [
                                    {"given": "Jane", "family": "Doe"},
                                    {"given": "John", "family": "Smith"},
                                ],
                                "container-title": ["Nature"],
                                "published-print": {"date-parts": [[2024, 6]]},
                                "URL": "https://doi.org/10.1038/s41586-024-00001",
                            }
                        ]
                    }
                },
            )
        if "api.semanticscholar.org" in url:
            seen_s2_key.append(request.headers.get("x-api-key"))
            return httpx.Response(
                200,
                json={
                    "data": [
                        {
                            "title": "Glioma single-cell atlas",
                            "year": 2024,
                            "venue": "Nature",
                            "authors": [{"name": "Jane Doe"}],
                            "externalIds": {"DOI": "10.1038/s41586-024-00001", "PubMed": "38123456"},
                            "isOpenAccess": False,
                            "url": "https://www.semanticscholar.org/paper/abc",
                        }
                    ]
                },
            )
        if "api.unpaywall.org" in url:
            seen_unpaywall_emails.append(request.url.params.get("email"))
            return httpx.Response(
                200,
                json={
                    "doi": "10.1038/s41586-024-00001",
                    "is_oa": True,
                    "title": "Glioma single-cell atlas",
                    "best_oa_location": {
                        "url_for_pdf": "https://europepmc.org/articles/pmc123/pdf/main.pdf",
                        "url_for_landing_page": "https://europepmc.org/articles/pmc123",
                    },
                },
            )
        raise AssertionError(f"Unexpected request URL: {url}")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    service = LiteratureSearchService(
        unpaywall_email="researcher@example.org",
        client=client,
    )
    result = service.search("glioma atlas", max_results=5, open_access_only=True)

    assert isinstance(result, LiteratureSearchResult)
    assert result.provider_errors == {}
    assert set(result.providers_queried) == {
        "europe_pmc",
        "biorxiv",
        "crossref",
        "semantic_scholar",
        "unpaywall",
    }
    assert seen_s2_key == ["test-s2-secret-key"]
    assert seen_unpaywall_emails == ["researcher@example.org"]

    # Unrelated botany paper filtered out; duplicate glioma paper merged across 4 providers
    assert result.total_found == 2
    by_doi = {cand.doi: cand for cand in result.candidates}
    assert "10.1038/s41586-024-00001" in by_doi
    merged = by_doi["10.1038/s41586-024-00001"]
    assert merged.pdf_url == "https://europepmc.org/articles/pmc123/pdf/main.pdf"
    assert merged.is_open_access is True
    assert merged.authors == ["Jane Doe", "John Smith"]
    assert set(merged.source_providers) == {
        "europe_pmc",
        "crossref",
        "semantic_scholar",
        "unpaywall",
    }

    preprint = by_doi["10.1101/2024.05.01.591000"]
    assert preprint.pdf_url == "https://www.biorxiv.org/content/10.1101/2024.05.01.591000v2.full.pdf"
    assert preprint.source_providers == ["biorxiv"]


def test_partial_provider_failure_resilience(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("SEMANTIC_SCHOLAR_API_KEY", raising=False)

    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        if "ebi.ac.uk/europepmc" in url:
            raise httpx.ReadTimeout("Europe PMC timed out")
        if "api.crossref.org" in url:
            return httpx.Response(503, text="Service Unavailable")
        if "api.biorxiv.org" in url:
            return httpx.Response(
                200,
                json={
                    "collection": [
                        {
                            "doi": "10.1101/2024.09.10.612345",
                            "title": "Microglia states in glioblastoma",
                            "authors": "Wang, X.",
                            "date": "2024-09-12",
                            "version": "1",
                            "server": "biorxiv",
                            "abstract": "Single-cell profiling of microglia.",
                        }
                    ]
                },
            )
        raise AssertionError(f"Unexpected URL: {url}")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    service = LiteratureSearchService(client=client)
    result = service.search("microglia glioblastoma", max_results=5)

    assert "europe_pmc" in result.provider_errors
    assert "crossref" in result.provider_errors
    assert "biorxiv" not in result.provider_errors
    assert "semantic_scholar" not in result.providers_queried
    assert "unpaywall" not in result.providers_queried
    assert len(result.candidates) == 1
    assert result.candidates[0].doi == "10.1101/2024.09.10.612345"


# ---------------------------------------------------------------------------
# SSRF blocking tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "blocked_url",
    [
        "http://europepmc.org/paper.pdf",
        "file:///etc/passwd",
        "file://C:/Windows/System32/drivers/etc/hosts",
        "ftp://example.org/paper.pdf",
        "https://127.0.0.1/paper.pdf",
        "https://[::1]/paper.pdf",
        "https://169.254.169.254/latest/meta-data/",
        "https://10.0.0.5/internal.pdf",
        "https://172.16.0.10/internal.pdf",
        "https://192.168.1.1/router.pdf",
        "https://localhost/paper.pdf",
        "https://user:pass@europepmc.org/paper.pdf",
    ],
)
def test_ssrf_guard_blocks_unsafe_urls(blocked_url: str, tmp_path: Path) -> None:
    with pytest.raises(SSRFBlockedError):
        validate_download_url(blocked_url, dns_resolver=_public_dns)

    called = False

    def fail_if_called(request: httpx.Request) -> httpx.Response:
        nonlocal called
        called = True
        return httpx.Response(200, content=SAMPLE_PDF_BYTES)

    client = httpx.Client(transport=httpx.MockTransport(fail_if_called))
    acquirer = LiteratureAcquireService(client=client, dns_resolver=_public_dns)
    result = acquirer.acquire(tmp_path, blocked_url)

    assert result.status == "error"
    assert "SSRF" in result.message
    assert called is False


@pytest.mark.parametrize(
    "resolved_ips",
    [
        ["127.0.0.1"],
        ["169.254.169.254"],
        ["10.20.30.40"],
        ["192.168.0.1"],
        ["::1"],
        ["::ffff:127.0.0.1"],
        ["193.62.193.80", "172.16.1.2"],  # mixed public + private must still block
    ],
)
def test_ssrf_guard_blocks_private_dns_resolution(
    resolved_ips: list[str],
    tmp_path: Path,
) -> None:
    def evil_dns(_host: str, _port: int) -> list[str]:
        return resolved_ips

    with pytest.raises(SSRFBlockedError):
        validate_download_url("https://rebind.example.org/paper.pdf", dns_resolver=evil_dns)

    called = False

    def fail_if_called(request: httpx.Request) -> httpx.Response:
        nonlocal called
        called = True
        return httpx.Response(200, content=SAMPLE_PDF_BYTES)

    client = httpx.Client(transport=httpx.MockTransport(fail_if_called))
    acquirer = LiteratureAcquireService(client=client, dns_resolver=evil_dns)
    result = acquirer.acquire(tmp_path, "https://rebind.example.org/paper.pdf")

    assert result.status == "error"
    assert "SSRF" in result.message
    assert called is False


def test_ssrf_guard_blocks_redirect_to_metadata_or_http(tmp_path: Path) -> None:
    requested_urls: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requested_urls.append(str(request.url))
        if str(request.url) == "https://public.example.org/redirect-metadata":
            return httpx.Response(
                302,
                headers={"Location": "https://169.254.169.254/latest/meta-data/"},
            )
        if str(request.url) == "https://public.example.org/redirect-http":
            return httpx.Response(
                302,
                headers={"Location": "http://public.example.org/downgraded.pdf"},
            )
        raise AssertionError(f"Blocked redirect target must never be requested: {request.url}")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    acquirer = LiteratureAcquireService(client=client, dns_resolver=_public_dns)

    res_meta = acquirer.acquire(tmp_path, "https://public.example.org/redirect-metadata")
    assert res_meta.status == "error"
    assert "SSRF" in res_meta.message

    res_http = acquirer.acquire(tmp_path, "https://public.example.org/redirect-http")
    assert res_http.status == "error"
    assert "SSRF" in res_http.message

    assert requested_urls == [
        "https://public.example.org/redirect-metadata",
        "https://public.example.org/redirect-http",
    ]


# ---------------------------------------------------------------------------
# Size cap, non-PDF magic & paywall fallback tests
# ---------------------------------------------------------------------------


def test_rejects_over_100mb_declared_and_streamed(tmp_path: Path) -> None:
    class OversizedPdfStream(httpx.SyncByteStream):
        def __iter__(self) -> Iterator[bytes]:
            yield b"%PDF-1.7\n" + (b"0" * (1024 * 1024 - 9))
            for _ in range(105):
                yield b"0" * (1024 * 1024)

    def handler(request: httpx.Request) -> httpx.Response:
        if "declared-huge" in str(request.url):
            return httpx.Response(
                200,
                headers={
                    "Content-Type": "application/pdf",
                    "Content-Length": str(MAX_PDF_BYTES + 1),
                },
                content=SAMPLE_PDF_BYTES,
            )
        return httpx.Response(
            200,
            headers={"Content-Type": "application/pdf"},
            stream=OversizedPdfStream(),
        )

    client = httpx.Client(transport=httpx.MockTransport(handler))
    acquirer = LiteratureAcquireService(client=client, dns_resolver=_public_dns)

    res_declared = acquirer.acquire(tmp_path, "https://cdn.example.org/declared-huge.pdf")
    assert res_declared.status == "error"
    assert "exceeds" in res_declared.message

    res_streamed = acquirer.acquire(tmp_path, "https://cdn.example.org/streamed-huge.pdf")
    assert res_streamed.status == "error"
    assert "exceeds" in res_streamed.message

    # No leftover files or folders created under raw/
    raw_dir = tmp_path / "raw"
    if raw_dir.exists():
        assert list(raw_dir.iterdir()) == []


def test_rejects_non_pdf_magic_and_html_content_type(tmp_path: Path) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if "spoofed-pdf" in str(request.url):
            return httpx.Response(
                200,
                headers={"Content-Type": "application/pdf"},
                content=b"<html><body>Not actually a PDF</body></html>",
            )
        return httpx.Response(
            200,
            headers={"Content-Type": "text/html; charset=utf-8"},
            content=b"<html><body>Publisher landing page</body></html>",
        )

    client = httpx.Client(transport=httpx.MockTransport(handler))
    acquirer = LiteratureAcquireService(client=client, dns_resolver=_public_dns)

    res_spoof = acquirer.acquire(tmp_path, "https://cdn.example.org/spoofed-pdf.pdf")
    assert res_spoof.status == "error"
    assert "%PDF-" in res_spoof.message

    res_html = acquirer.acquire(tmp_path, "https://cdn.example.org/landing.html")
    assert res_html.status == "error"
    assert "Content-Type" in res_html.message

    raw_dir = tmp_path / "raw"
    if raw_dir.exists():
        assert list(raw_dir.iterdir()) == []


def test_paywall_403_and_no_oa_graceful_fallback(tmp_path: Path) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        if "publisher.example.org" in url:
            return httpx.Response(403, text="Forbidden: institutional subscription required")
        if "ebi.ac.uk/europepmc" in url:
            return httpx.Response(
                200,
                json={
                    "resultList": {
                        "result": [
                            {
                                "title": "Paywalled Nature Paper",
                                "pubYear": "2024",
                                "doi": "10.1038/s41586-024-99999",
                                "abstractText": "Important restricted findings.",
                                "isOpenAccess": "N",
                            }
                        ]
                    }
                },
            )
        if "api.crossref.org" in url:
            return httpx.Response(404)
        raise AssertionError(f"Unexpected URL: {url}")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    search_svc = LiteratureSearchService(client=client)
    acquirer = LiteratureAcquireService(
        search_service=search_svc,
        client=client,
        dns_resolver=_public_dns,
    )

    candidate_403 = LiteratureCandidate(
        title="Subscription Paper",
        doi="10.1038/s41586-024-88888",
        abstract="Abstract preserved on 403 fallback.",
        pdf_url="https://publisher.example.org/restricted.pdf",
        landing_url="https://doi.org/10.1038/s41586-024-88888",
    )
    res_403 = acquirer.acquire(tmp_path, candidate=candidate_403)
    assert res_403.status == "paywall_or_unavailable"
    assert res_403.doi == "10.1038/s41586-024-88888"
    assert res_403.abstract == "Abstract preserved on 403 fallback."
    assert res_403.landing_url == "https://doi.org/10.1038/s41586-024-88888"
    assert "403" in res_403.message
    assert "manually" in res_403.message.lower()

    res_no_oa = acquirer.acquire(tmp_path, "10.1038/s41586-024-99999")
    assert res_no_oa.status == "paywall_or_unavailable"
    assert res_no_oa.doi == "10.1038/s41586-024-99999"
    assert res_no_oa.abstract == "Important restricted findings."
    assert res_no_oa.landing_url == "https://doi.org/10.1038/s41586-024-99999"
    assert "manually" in res_no_oa.message.lower()


# ---------------------------------------------------------------------------
# End-to-end successful OA acquisition + meta.json + source registry tests
# ---------------------------------------------------------------------------


def test_successful_oa_download_creates_pdf_meta_and_source_registry(tmp_path: Path) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        if "ebi.ac.uk/europepmc" in url:
            return httpx.Response(
                200,
                json={
                    "resultList": {
                        "result": [
                            {
                                "title": "Single-Cell Glioma Microenvironment Atlas",
                                "pubYear": "2024",
                                "doi": "10.1038/s41586-024-00777",
                                "pmid": "38999777",
                                "pmcid": "PMC11223344",
                                "journalInfo": {"journal": {"title": "Nature"}},
                                "authorList": {
                                    "author": [
                                        {"fullName": "Lin Zhang"},
                                        {"fullName": "Mei Chen"},
                                    ]
                                },
                                "abstractText": "Detailed single-cell atlas of glioma.",
                                "isOpenAccess": "Y",
                                "fullTextUrlList": {
                                    "fullTextUrl": [
                                        {
                                            "documentStyle": "pdf",
                                            "availabilityCode": "OA",
                                            "url": "https://europepmc.org/redirect/pmc11223344.pdf",
                                        }
                                    ]
                                },
                            }
                        ]
                    }
                },
            )
        if "api.crossref.org" in url:
            return httpx.Response(404)
        if url == "https://europepmc.org/redirect/pmc11223344.pdf":
            return httpx.Response(
                302,
                headers={"Location": "https://cdn.europepmc.org/files/pmc11223344.pdf"},
            )
        if url == "https://cdn.europepmc.org/files/pmc11223344.pdf":
            return httpx.Response(
                200,
                headers={"Content-Type": "application/octet-stream"},
                content=SAMPLE_PDF_BYTES,
            )
        raise AssertionError(f"Unexpected URL: {url}")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    search_svc = LiteratureSearchService(client=client)
    acquirer = LiteratureAcquireService(
        search_service=search_svc,
        client=client,
        dns_resolver=_public_dns,
    )

    result = acquirer.acquire(tmp_path, "https://doi.org/10.1038/s41586-024-00777")
    assert result.status == "downloaded"
    assert result.source_id is not None
    assert result.source_id.startswith("zhang_2024")
    assert result.raw_path == f"raw/{result.source_id}"
    assert result.pdf_path is not None and result.pdf_path.endswith(".pdf")
    assert result.meta_path == f"raw/{result.source_id}/meta.json"
    assert result.doi == "10.1038/s41586-024-00777"
    assert result.abstract == "Detailed single-cell atlas of glioma."
    assert result.sha256 == SAMPLE_PDF_SHA256

    pdf_file = tmp_path / result.pdf_path
    assert pdf_file.is_file()
    assert pdf_file.read_bytes() == SAMPLE_PDF_BYTES

    meta_file = tmp_path / result.meta_path
    assert meta_file.is_file()
    meta: dict[str, Any] = json.loads(meta_file.read_text(encoding="utf-8"))
    assert meta["source_id"] == result.source_id
    assert meta["doi"] == "10.1038/s41586-024-00777"
    assert meta["pmid"] == "38999777"
    assert meta["pmcid"] == "PMC11223344"
    assert meta["source_pdf_sha256"] == SAMPLE_PDF_SHA256
    assert meta["download_url"] == "https://cdn.europepmc.org/files/pmc11223344.pdf"
    assert meta["converter"] == "none"
    assert meta["acquired_at"]

    registry_file = tmp_path / "data" / "runtime" / "sources" / f"{result.source_id}.json"
    assert registry_file.is_file()
    record: dict[str, Any] = json.loads(registry_file.read_text(encoding="utf-8"))
    assert record["source_id"] == result.source_id
    assert record["source_type"] == "paper"
    assert record["stored_path"] == str(pdf_file.resolve())
    assert record["content_hash"] == f"sha256:{SAMPLE_PDF_SHA256}"
    assert record["status"] == "registered"
    assert record["metadata"]["doi"] == "10.1038/s41586-024-00777"
    assert record["metadata"]["converter"] == "none"

    # Re-acquiring with the same requested slug deduplicates to <slug>_2 cleanly
    second = acquirer.acquire(
        tmp_path,
        "10.1038/s41586-024-00777",
        source_id=result.source_id,
    )
    assert second.status == "downloaded"
    assert second.source_id == f"{result.source_id}_2"

    # Ensure zero staging/temp files remain
    leftovers = [
        p for p in (tmp_path / "raw").rglob("*") if p.name.endswith((".staging", ".tmp"))
    ]
    assert leftovers == []


def test_europe_pmc_oa_prioritizes_ncbi_pmc_opendata_over_pdf_render(tmp_path: Path) -> None:
    requested_urls: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        requested_urls.append(url)
        if "ebi.ac.uk/europepmc" in url:
            return httpx.Response(
                200,
                json={
                    "resultList": {
                        "result": [
                            {
                                "title": "Frontiers Single-Cell OA Paper",
                                "pubYear": "2026",
                                "doi": "10.3389/fimmu.2026.1979359",
                                "pmcid": "PMC13754813",
                                "isOpenAccess": "Y",
                                "fullTextUrlList": {
                                    "fullTextUrl": [
                                        {
                                            "documentStyle": "pdf",
                                            "availabilityCode": "OA",
                                            "url": "https://europepmc.org/articles/PMC13754813?pdf=render",
                                        }
                                    ]
                                },
                            }
                        ]
                    }
                },
            )
        if "api.crossref.org" in url:
            return httpx.Response(404)
        if url == "https://pmc-oa-opendata.s3.amazonaws.com/PMC13754813.1/PMC13754813.1.pdf":
            return httpx.Response(
                200,
                headers={"Content-Type": "binary/octet-stream"},
                content=SAMPLE_PDF_BYTES,
            )
        if "europepmc.org/articles/PMC13754813?pdf=render" in url:
            return httpx.Response(403, text="Cloudflare blocked")
        raise AssertionError(f"Unexpected URL: {url}")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    search_svc = LiteratureSearchService(client=client)
    acquirer = LiteratureAcquireService(
        search_service=search_svc,
        client=client,
        dns_resolver=_public_dns,
    )

    result = acquirer.acquire(tmp_path, "10.3389/fimmu.2026.1979359")
    assert result.status == "downloaded"
    assert result.sha256 == SAMPLE_PDF_SHA256
    assert "https://pmc-oa-opendata.s3.amazonaws.com/PMC13754813.1/PMC13754813.1.pdf" in requested_urls
    # Never even had to hit the WAF-fronted ?pdf=render URL
    assert not any("pdf=render" in u for u in requested_urls)


def test_multi_url_fallback_on_403_and_html_interstitial_plus_openalex(tmp_path: Path) -> None:
    requested_urls: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        requested_urls.append(url)
        if url == "https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/test":
            return httpx.Response(403, text="WAF 403")
        if url == "https://pmc.ncbi.nlm.nih.gov/articles/PMC55555/pdf/test.pdf":
            return httpx.Response(
                200,
                headers={"Content-Type": "text/html; charset=utf-8"},
                content=b"<!doctype html><html><body>JS interstitial</body></html>",
            )
        if "api.openalex.org/works/" in url:
            return httpx.Response(
                200,
                json={
                    "ids": {"pmc": "https://pmc.ncbi.nlm.nih.gov/articles/PMC55555"},
                    "open_access": {"is_oa": True},
                    "best_oa_location": {
                        "is_oa": True,
                        "pdf_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC55555/pdf/test.pdf",
                    },
                    "locations": [],
                },
            )
        if url == "https://pmc-oa-opendata.s3.amazonaws.com/PMC55555.1/PMC55555.1.pdf":
            return httpx.Response(
                200,
                headers={"Content-Type": "application/pdf"},
                content=SAMPLE_PDF_BYTES,
            )
        raise AssertionError(f"Unexpected URL: {url}")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    search_svc = LiteratureSearchService(client=client)
    acquirer = LiteratureAcquireService(
        search_service=search_svc,
        client=client,
        dns_resolver=_public_dns,
        enable_openalex_fallback=True,
    )

    candidate = LiteratureCandidate(
        title="Wiley OA Paper",
        doi="10.1002/test",
        is_open_access=True,
        pdf_url="https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/test",
        alternate_pdf_urls=["https://pmc.ncbi.nlm.nih.gov/articles/PMC55555/pdf/test.pdf"],
    )
    result = acquirer.acquire(tmp_path, candidate=candidate)
    assert result.status == "downloaded"
    assert result.sha256 == SAMPLE_PDF_SHA256
    assert "https://pmc-oa-opendata.s3.amazonaws.com/PMC55555.1/PMC55555.1.pdf" in requested_urls


def test_pmc_s3_prefix_listing_discovers_v2_when_v1_missing(tmp_path: Path) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        if url == "https://pmc-oa-opendata.s3.amazonaws.com/PMC77777.1/PMC77777.1.pdf":
            return httpx.Response(404)
        if "pmc-oa-opendata.s3.amazonaws.com/" in url and "list-type=2" in url:
            return httpx.Response(
                200,
                headers={"Content-Type": "application/xml"},
                text=(
                    '<?xml version="1.0" encoding="UTF-8"?>'
                    '<ListBucketResult xmlns="http://s3.amazonaws.com/doc/2006-03-01/">'
                    "<Contents><Key>PMC77777.2/PMC77777.2.pdf</Key></Contents>"
                    "</ListBucketResult>"
                ),
            )
        if url == "https://pmc-oa-opendata.s3.amazonaws.com/PMC77777.2/PMC77777.2.pdf":
            return httpx.Response(
                200,
                headers={"Content-Type": "application/pdf"},
                content=SAMPLE_PDF_BYTES,
            )
        if "ptpmcrender.fcgi" in url:
            return httpx.Response(403)
        raise AssertionError(f"Unexpected URL: {url}")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    acquirer = LiteratureAcquireService(
        client=client,
        dns_resolver=_public_dns,
        enable_pmc_s3_listing=True,
    )
    candidate = LiteratureCandidate(
        title="Versioned PMC Paper",
        pmcid="PMC77777",
        is_open_access=True,
    )
    result = acquirer.acquire(tmp_path, candidate=candidate)
    assert result.status == "downloaded"
    assert result.sha256 == SAMPLE_PDF_SHA256


def test_lookup_openalex_oa_extracts_pmcid_from_pmc_pdf_url() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        if "api.openalex.org/works/" in url:
            return httpx.Response(
                200,
                json={
                    "ids": {"doi": "https://doi.org/10.1038/s41698-025-01028-y"},
                    "open_access": {
                        "is_oa": True,
                        "oa_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC12238636/pdf/",
                    },
                    "best_oa_location": {
                        "is_oa": True,
                        "pdf_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC12238636/pdf/",
                        "landing_page_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC12238636/",
                    },
                    "locations": [],
                },
            )
        raise AssertionError(f"Unexpected URL: {url}")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    search_svc = LiteratureSearchService(client=client)
    pmcid, ordered = search_svc.lookup_openalex_oa(client, "10.1038/s41698-025-01028-y")
    assert pmcid == "PMC12238636"
    assert ordered[0] == "https://pmc-oa-opendata.s3.amazonaws.com/PMC12238636.1/PMC12238636.1.pdf"


def test_acquire_total_download_timeout_triggers_fallback(tmp_path: Path) -> None:
    import time

    class SlowPdfStream(httpx.SyncByteStream):
        def __iter__(self) -> Iterator[bytes]:
            yield b"%PDF-1.7\n"
            time.sleep(0.08)
            yield b"slow chunk that exceeds deadline\n"

    requested_urls: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        requested_urls.append(url)
        if url == "https://slow-publisher.example.org/paper.pdf":
            return httpx.Response(
                200,
                headers={"Content-Type": "application/pdf"},
                stream=SlowPdfStream(),
            )
        if url == "https://pmc-oa-opendata.s3.amazonaws.com/PMC99999.1/PMC99999.1.pdf":
            return httpx.Response(
                200,
                headers={"Content-Type": "application/pdf"},
                content=SAMPLE_PDF_BYTES,
            )
        raise AssertionError(f"Unexpected URL: {url}")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    acquirer = LiteratureAcquireService(
        client=client,
        dns_resolver=_public_dns,
        total_download_timeout_seconds=0.04,
        enable_openalex_fallback=False,
    )
    candidate = LiteratureCandidate(
        title="Slow CDN Fallback Paper",
        is_open_access=True,
        pdf_url="https://slow-publisher.example.org/paper.pdf",
        alternate_pdf_urls=[
            "https://pmc-oa-opendata.s3.amazonaws.com/PMC99999.1/PMC99999.1.pdf"
        ],
    )
    result = acquirer.acquire(tmp_path, candidate=candidate)
    assert result.status == "downloaded"
    assert result.sha256 == SAMPLE_PDF_SHA256
    assert "https://pmc-oa-opendata.s3.amazonaws.com/PMC99999.1/PMC99999.1.pdf" in requested_urls
