"""Lightweight static reference lookups: Cell Ontology, journal IF, and feature synonyms."""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from datetime import UTC, datetime
from functools import lru_cache
from pathlib import Path

_REFERENCES_DIR = Path(__file__).resolve().parent.parent / "data" / "references"
_DEFAULT_ALPHA = 1.0
_DEFAULT_BETA = 0.5


def _norm(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.casefold()).strip()


def _sym_key(value: str) -> str:
    return value.strip().casefold()


@dataclass(frozen=True)
class CellOntologyTerm:
    cl_id: str
    name: str
    parents: tuple[str, ...]
    synonyms: tuple[str, ...]


def compile_cell_ontology_obo(obo_path: Path, out_tsv: Path) -> int:
    """Compile a CL `.obo` file into the compact `cell_ontology.tsv` lookup table."""
    terms: list[dict[str, object]] = []
    cur: dict[str, object] | None = None
    for line in obo_path.read_text(encoding="utf-8").splitlines():
        if line == "[Term]":
            if cur is not None:
                terms.append(cur)
            cur = {"id": "", "name": "", "parents": [], "syns": [], "obsolete": False}
        elif line.startswith("[") and line.endswith("]"):
            if cur is not None:
                terms.append(cur)
            cur = None
        elif cur is not None:
            if line.startswith("id: "):
                cur["id"] = line[4:].strip()
            elif line.startswith("name: "):
                cur["name"] = line[6:].strip()
            elif line.startswith("is_obsolete: true"):
                cur["obsolete"] = True
            elif line.startswith("is_a: "):
                raw_pid = line[6:].split("!")[0].split("{")[0].strip()
                if raw_pid.startswith("CL:"):
                    parents = cur["parents"]
                    assert isinstance(parents, list)
                    parents.append(raw_pid)
            elif line.startswith("synonym: "):
                m = re.match(r'^synonym:\s+"([^"]+)"\s+(EXACT|RELATED)\b', line)
                if m and m.group(1).strip():
                    syns = cur["syns"]
                    assert isinstance(syns, list)
                    syns.append(m.group(1).strip())
    if cur is not None:
        terms.append(cur)

    active = [
        t
        for t in terms
        if isinstance(t["id"], str) and t["id"].startswith("CL:") and not t["obsolete"]
    ]
    active.sort(key=lambda t: str(t["id"]))
    out_tsv.parent.mkdir(parents=True, exist_ok=True)
    with out_tsv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["cl_id", "name", "parents", "synonyms"])
        for t in active:
            name = str(t["name"])
            parents = list(dict.fromkeys(str(p) for p in t["parents"]))  # type: ignore[attr-defined]
            syns = [
                s
                for s in dict.fromkeys(str(x) for x in t["syns"])  # type: ignore[attr-defined]
                if s.casefold() != name.casefold()
            ]
            writer.writerow([t["id"], name, ",".join(parents), "|".join(syns)])
    load_cell_ontology.cache_clear()
    return len(active)


@lru_cache(maxsize=1)
def load_cell_ontology() -> dict[str, CellOntologyTerm]:
    path = _REFERENCES_DIR / "cell_ontology.tsv"
    if not path.is_file():
        return {}
    terms: dict[str, CellOntologyTerm] = {}
    with path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            cl_id = (row.get("cl_id") or "").strip()
            if not cl_id:
                continue
            parents = tuple(p for p in (row.get("parents") or "").split(",") if p)
            syns = tuple(s for s in (row.get("synonyms") or "").split("|") if s)
            terms[cl_id] = CellOntologyTerm(
                cl_id=cl_id,
                name=(row.get("name") or "").strip(),
                parents=parents,
                synonyms=syns,
            )
    return terms


def lookup_cl_id(cl_id: str) -> CellOntologyTerm | None:
    return load_cell_ontology().get(cl_id.strip().upper())


def is_valid_cl_id(cl_id: str) -> bool:
    return lookup_cl_id(cl_id) is not None


_MARKER_PREFIX_RE = re.compile(
    r"\b[A-Z][A-Za-z0-9\-]{1,12}(?:\^?[+\-−⁻]|high|hi|low|lo|pos|neg|bright|dim)(?=$|[\s,;/()\[\]+A-Z])"
)


def _strip_marker_noise(query: str) -> str:
    cleaned = re.sub(r"\([^)]*\)", " ", query)
    cleaned = _MARKER_PREFIX_RE.sub(" ", cleaned)
    return re.sub(r"[^a-z0-9]+", " ", cleaned.casefold()).strip()


def _search_cl_exact_or_tokens(target: str, limit: int) -> list[CellOntologyTerm]:
    target_tokens = set(target.split())
    scored: list[tuple[tuple[int, int, str], CellOntologyTerm]] = []
    for term in load_cell_ontology().values():
        name_norm = _norm(term.name)
        syn_norms = [_norm(s) for s in term.synonyms]
        if target == name_norm:
            scored.append(((0, len(name_norm), term.cl_id), term))
        elif target in syn_norms:
            scored.append(((1, len(name_norm), term.cl_id), term))
        else:
            candidates = [name_norm, *syn_norms]
            if any(target in c for c in candidates):
                scored.append(((2, len(name_norm), term.cl_id), term))
            else:
                best_overlap = max(
                    (len(target_tokens & set(c.split())) for c in candidates),
                    default=0,
                )
                if best_overlap > 0 and best_overlap == len(target_tokens):
                    scored.append(((3, len(name_norm), term.cl_id), term))
    scored.sort(key=lambda item: item[0])
    return [term for _, term in scored[:limit]]


def search_cl_terms(query: str, *, limit: int = 5) -> list[CellOntologyTerm]:
    """Find matching CL terms, falling back to marker-stripped core cell nouns."""
    target = _norm(query)
    if not target:
        return []
    hits = _search_cl_exact_or_tokens(target, limit)
    if hits:
        return hits
    stripped = _strip_marker_noise(query)
    if stripped and stripped != target:
        hits = _search_cl_exact_or_tokens(stripped, limit)
        if hits:
            return hits
        # Final fallback: drop non-cell descriptors and match trailing core tokens.
        toks = stripped.split()
        for start in range(1, min(len(toks), 4)):
            tail = " ".join(toks[start:])
            hits = _search_cl_exact_or_tokens(tail, limit)
            if hits:
                return hits
    return []


@lru_cache(maxsize=1)
def _load_journal_if_map() -> dict[str, float]:
    path = _REFERENCES_DIR / "journal_if.tsv"
    if not path.is_file():
        return {}
    mapping: dict[str, float] = {}
    with path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            name = (row.get("journal") or "").strip()
            raw_if = (row.get("if") or "").strip()
            if not name or not raw_if:
                continue
            value = float(raw_if)
            mapping[_norm(name)] = value
            for alias in (row.get("aliases") or "").split("|"):
                alias_norm = _norm(alias)
                if alias_norm:
                    mapping[alias_norm] = value
    return mapping


def lookup_journal_if(journal: str) -> float | None:
    """Return known impact factor for a journal name or abbreviation (0.0 for preprints)."""
    key = _norm(journal)
    if not key:
        return None
    return _load_journal_if_map().get(key)


def compute_reference_weight(
    *,
    year: int | None = None,
    impact_factor: float | None = None,
    kind: str = "paper",
    reference_year: int | None = None,
    alpha: float = _DEFAULT_ALPHA,
    beta: float = _DEFAULT_BETA,
) -> float:
    """Compute v3 reference weight from source kind, publication year, and impact factor."""
    normalized_kind = kind.strip().casefold()
    if normalized_kind == "local_file":
        return 40.0
    if normalized_kind == "web":
        return 20.0
    if impact_factor is None or impact_factor <= 0:
        return 1.0
    ref_year = reference_year if reference_year is not None else datetime.now(UTC).year
    age = max(0, ref_year - year) if year is not None else 0
    return round(max(alpha * impact_factor - beta * age, 0.0), 2)


@lru_cache(maxsize=1)
def _load_feature_synonym_maps() -> tuple[dict[str, str], dict[str, frozenset[str]]]:
    path = _REFERENCES_DIR / "feature_synonyms.tsv"
    if not path.is_file():
        return {}, {}
    canonical_of: dict[str, str] = {}
    groups: dict[str, set[str]] = {}
    with path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            canon = (row.get("canonical") or "").strip()
            if not canon:
                continue
            members = [canon, *(a.strip() for a in (row.get("aliases") or "").split("|") if a.strip())]
            keys = {_sym_key(m) for m in members}
            for k in keys:
                canonical_of.setdefault(k, canon)
                groups.setdefault(k, set()).update(keys)
    return canonical_of, {k: frozenset(v) for k, v in groups.items()}


def canonical_feature_symbol(symbol: str) -> str:
    """Map known protein/CD/TF alias to its canonical gene symbol when registered."""
    canonical_of, _ = _load_feature_synonym_maps()
    return canonical_of.get(_sym_key(symbol), symbol.strip())


def feature_synonym_group(symbol: str) -> frozenset[str]:
    """Return casefolded equivalent feature symbols (including `symbol` itself)."""
    key = _sym_key(symbol)
    if not key:
        return frozenset()
    _, groups = _load_feature_synonym_maps()
    return groups.get(key, frozenset({key}))
