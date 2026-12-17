#!/usr/bin/env python3
"""Hybrid Synonym Clustering, LLM Semantic Adjudication, and Lossless Merge Audit for CellWiki v3."""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import time
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

from cellwiki.services.emd_ingest import HttpAnthropicTransport, resolve_anthropic_config
from cellwiki.services.quality import inspect_projection
from cellwiki.services.workspace_maintenance import (
    _collect_stats,
    _inject_index_stats,
    _overview_content,
    _statistics_content,
    _stats_block,
    rebuild_derived_indices,
)

_REF_LINE_RE = re.compile(r"^\s*-\s*\[(r\d+)\]\s+(.+)$")
_INLINE_REF_RE = re.compile(r"\[(r\d+(?:\s*,\s*r\d+)*)\]")
_SPLIT_MODALITY_RE = re.compile(r"(chromatin|atac|snrna|scrna|spatial|visium|merfish|multiome|cluster\d+)", re.I)

# Stopwords for slug token comparison (avoid grouping unrelated cells sharing generic terms)
_SLUG_STOP = {"cell", "cells", "state", "subtype", "cluster", "like", "human", "mouse", "adult", "fetal", "positive", "pos", "neg", "high", "low", "hi", "lo"}


def split_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    meta = yaml.safe_load(text[4:end]) or {}
    return (meta if isinstance(meta, dict) else {}), text[end + 5 :]


def dump_frontmatter(meta: dict[str, Any]) -> str:
    # Compact, clean YAML matching CellWiki v3 style
    return yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000).strip()


def extract_pos_markers(meta: dict[str, Any]) -> set[str]:
    cs = meta.get("core_signature") or {}
    pos: set[str] = set()
    if isinstance(cs, dict):
        for grp in cs.values():
            if isinstance(grp, dict) and isinstance(grp.get("pos"), list):
                pos.update(str(g).strip().upper() for g in grp["pos"] if str(g).strip())
    return pos


def extract_species_tissues(body: str) -> set[str]:
    found: set[str] = set()
    for m in re.finditer(r"^###\s+([^\n]+)$", body, re.M):
        hdr = m.group(1).strip()
        if "·" in hdr:
            parts = [p.strip().lower() for p in hdr.split("·", 1)]
            tissue = re.sub(r"\s*\([^)]*\)\s*", "", parts[1]).strip()
            found.add(f"{parts[0]}:{tissue}")
    return found


def load_pages(ws: Path, page_dir: str) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    d = ws / "wiki" / page_dir
    if not d.is_dir():
        return out
    for p in sorted(d.glob("*.md")):
        txt = p.read_text(encoding="utf-8")
        meta, body = split_frontmatter(txt)
        pid = str(meta.get("id") or p.stem)
        refs = parse_refs(body)
        out[pid] = {
            "id": pid,
            "path": p,
            "rel": str(p.relative_to(ws)),
            "meta": meta,
            "body": body,
            "title": str(meta.get("title") or pid),
            "granularity": str(meta.get("granularity") or ""),
            "cl_id": str(meta.get("cl_id") or ""),
            "parent": str(meta.get("parent") or ""),
            "aliases": [str(a) for a in (meta.get("aliases") or [])],
            "pos": extract_pos_markers(meta),
            "contexts": extract_species_tissues(body),
            "refs": refs,
            "ref_count": len(refs),
            "bytes": len(txt),
        }
    return out


def parse_refs(body: str) -> dict[str, str]:
    refs: dict[str, str] = {}
    in_ref = False
    for line in body.splitlines():
        if line.startswith("## "):
            in_ref = line.strip().lower() == "## references"
            continue
        if in_ref:
            m = _REF_LINE_RE.match(line)
            if m:
                refs[m.group(1)] = m.group(2).strip()
    return refs


def slug_tokens(pid: str) -> set[str]:
    toks = [t for t in re.findall(r"[a-z0-9]+", pid.lower()) if t not in _SLUG_STOP and len(t) > 1]
    return set(toks)


def find_candidate_clusters(pages: dict[str, dict[str, Any]], page_type: str) -> list[list[str]]:
    """Build connected-component candidate synonym clusters for semantic adjudication."""
    ids = sorted(pages.keys())
    adj: dict[str, set[str]] = defaultdict(set)

    for i in range(len(ids)):
        a = pages[ids[i]]
        at = slug_tokens(a["id"])
        a_alias_low = {x.lower().replace(" ", "_") for x in a["aliases"]} | {a["title"].lower()}
        for j in range(i + 1, len(ids)):
            b = pages[ids[j]]
            bt = slug_tokens(b["id"])
            b_alias_low = {x.lower().replace(" ", "_") for x in b["aliases"]} | {b["title"].lower()}

            id_j = len(at & bt) / max(1, len(at | bt))
            alias_hit = (
                a["id"] in b_alias_low
                or b["id"] in a_alias_low
                or a["title"].lower() == b["title"].lower()
                or bool(set(x.lower() for x in a["aliases"] if len(x) >= 6) & set(x.lower() for x in b["aliases"] if len(x) >= 6))
            )

            if page_type == "cell_identities":
                same_cl = bool(a["cl_id"] and a["cl_id"] != "None" and a["cl_id"] == b["cl_id"])
                shared_pos = a["pos"] & b["pos"]
                pos_j = len(shared_pos) / max(1, len(a["pos"] | b["pos"])) if (a["pos"] and b["pos"]) else 0.0
                # Also detect split-modality duplicates (e.g., nk_cell vs nk_cell_chromatin_atac_cluster12_3)
                mod_split = bool(
                    same_cl
                    and (_SPLIT_MODALITY_RE.search(a["id"]) or _SPLIT_MODALITY_RE.search(b["id"]))
                    and (pos_j >= 0.4 or id_j >= 0.35 or a["id"] in b["id"] or b["id"] in a["id"])
                )
                # Containment of core slug with same CL (e.g., cd4_treg_tnfrsf9 vs cd4_t_treg_tnfrsf9)
                slug_contain = bool(
                    same_cl and (id_j >= 0.55 or (len(at & bt) >= 2 and (at <= bt or bt <= at)))
                )
                # High marker overlap + compatible granularity/lineage
                marker_dup = bool(pos_j >= 0.65 and len(shared_pos) >= 3 and (same_cl or id_j >= 0.35))
                if alias_hit or mod_split or slug_contain or marker_dup:
                    adj[a["id"]].add(b["id"])
                    adj[b["id"]].add(a["id"])
            else:
                # assays / features / contexts
                if alias_hit or id_j >= 0.55:
                    adj[a["id"]].add(b["id"])
                    adj[b["id"]].add(a["id"])

    # Connected components (cap huge hubs by keeping direct neighbor groups <= 10)
    visited: set[str] = set()
    clusters: list[list[str]] = []
    for nid in ids:
        if nid in visited or not adj[nid]:
            continue
        comp: list[str] = []
        stack = [nid]
        visited.add(nid)
        while stack:
            cur = stack.pop()
            comp.append(cur)
            for nb in sorted(adj[cur]):
                if nb not in visited:
                    visited.add(nb)
                    stack.append(nb)
        comp.sort()
        # If component is large (>10), split into cliques/subgroups by CL+parent or chunk of 8
        if len(comp) <= 10:
            clusters.append(comp)
        else:
            # Group by parent or high-affinity neighborhoods
            by_par: dict[str, list[str]] = defaultdict(list)
            for cid in comp:
                by_par[pages[cid].get("parent") or "_root"].append(cid)
            for grp in by_par.values():
                for k in range(0, len(grp), 8):
                    chunk = grp[k : k + 8]
                    if len(chunk) >= 2:
                        clusters.append(chunk)
    return clusters


def adjudicate_clusters_llm(
    pages: dict[str, dict[str, Any]],
    clusters: list[list[str]],
    page_type: str,
    transport: HttpAnthropicTransport,
) -> list[dict[str, Any]]:
    """Ask LLM adjudicator to classify each candidate cluster into strict MERGE vs KEEP_SEPARATE."""
    decisions: list[dict[str, Any]] = []
    sys_prompt = (
        "You are a senior single-cell biology ontology curator auditing a CellWiki v3 knowledge base "
        "for TRUE synonym / duplicate pages.\n"
        "For each candidate cluster, decide whether any subset of pages represent the EXACT SAME "
        "biological entity (duplicate slug naming across papers, or a single-modality chromatin/ATAC/snRNA "
        "shadow of an existing canonical cell_identity page) and SHOULD BE MERGED, versus biologically "
        "DISTINCT cell subtypes, lineages, tissues, developmental stages, or disease states that MUST STAY SEPARATE.\n\n"
        "STRICT RULES:\n"
        "1. NEVER merge distinct lineages (e.g. CD4 vs CD8, M1 vs M2, atrial vs ventricular, AV node vs SA node, "
        "different organs like breast fibroblast vs meningeal fibroblast, embryonic vs adult distinct progenitors).\n"
        "2. NEVER merge a specific validated sub-state into a broad root lineage UNLESS the sub-page is merely a "
        "paper-local / modality-only duplicate (e.g., `nk_cell_chromatin_atac_cluster12_3` -> `nk_cell`, "
        "`regulatory_t_cell_foxp3_chromatin` -> `cd4_treg`, `cd4_t_treg_tnfrsf9` + `cd4_treg_tnfrsf9` -> `cd4_treg_tnfrsf9`, "
        "`b_plasma_cell_igha_mature` + `iga_plasma_cell` -> `iga_plasma_cell`, `cd8_t_isg15` + `cd8_t_isg_interferon_stimulated_state` -> `cd8_t_isg15`).\n"
        "3. When merging, pick the cleanest, shortest, canonical snake_case `keep_id` (preferring existing seed/higher-ref pages and avoiding paper-local prefixes like `vs_` or `cluster12`).\n"
        "4. Return STRICT JSON ONLY: an array of objects, one per merge group found (or empty array `[]` if all pages in the batch should stay separate):\n"
        "[{\"cluster_idx\": 1, \"action\": \"MERGE\"|\"KEEP_SEPARATE\", \"keep_id\": \"...\", \"absorb_ids\": [\"...\"], \"reason\": \"concise biological rationale\"}]"
    )

    # Batch 8 clusters per LLM call for fast, thorough adjudication
    batch_size = 8
    for start in range(0, len(clusters), batch_size):
        batch = clusters[start : start + batch_size]
        lines = [f"Page category: `{page_type}`\n"]
        for offset, comp in enumerate(batch):
            cidx = start + offset + 1
            lines.append(f"### Candidate Cluster {cidx}")
            for pid in comp:
                pg = pages[pid]
                pos_str = ", ".join(sorted(pg["pos"])[:10])
                ctx_str = "; ".join(sorted(pg["contexts"])[:4])
                lines.append(
                    f"- id=`{pid}` | title={pg['title']} | gran={pg['granularity']} | cl={pg['cl_id']} "
                    f"| parent={pg['parent']} | refs={pg['ref_count']} | aliases={pg['aliases'][:5]} "
                    f"| pos=[{pos_str}] | contexts=[{ctx_str}]"
                )
            lines.append("")

        resp = transport.send(
            system=sys_prompt,
            messages=[{"role": "user", "content": "\n".join(lines)}],
            max_tokens=8192,
        )
        txt = "".join(b.get("text", "") for b in (resp.get("content") or []) if isinstance(b, dict) and b.get("type") == "text")
        m = re.search(r"\[.*\]", txt, re.DOTALL)
        if not m:
            print(f"  WARN no JSON array in batch {start+1}..{start+len(batch)}", flush=True)
            continue
        try:
            parsed = json.loads(m.group(0))
            if isinstance(parsed, list):
                for item in parsed:
                    if isinstance(item, dict):
                        item["page_type"] = page_type
                        decisions.append(item)
        except json.JSONDecodeError as e:
            print(f"  WARN JSON decode error in batch {start+1}: {e}", flush=True)
    return decisions


def renumber_body_refs(body: str, ref_map: dict[str, str]) -> str:
    def _repl(m: re.Match[str]) -> str:
        ids = [x.strip() for x in m.group(1).split(",")]
        mapped = [ref_map.get(x, x) for x in ids]
        # deduplicate preserving order
        seen: list[str] = []
        for x in mapped:
            if x not in seen:
                seen.append(x)
        return "[" + ", ".join(seen) + "]"
    return _INLINE_REF_RE.sub(_repl, body)


def split_sections(body: str) -> tuple[str, list[tuple[str, str]]]:
    """Split markdown body into (preamble, [(heading_line, content), ...])."""
    lines = body.splitlines()
    pre: list[str] = []
    secs: list[tuple[str, list[str]]] = []
    for ln in lines:
        if ln.startswith("## "):
            secs.append((ln.strip(), []))
        elif secs:
            secs[-1][1].append(ln)
        else:
            pre.append(ln)
    return "\n".join(pre).strip(), [(h, "\n".join(c).strip()) for h, c in secs]


def merge_two_pages(ws: Path, page_dir: str, keep_id: str, absorb_id: str) -> dict[str, Any]:
    """Deterministically merge absorb_id into keep_id with 100% lossless [rN] preservation."""
    keep_p = ws / "wiki" / page_dir / f"{keep_id}.md"
    abs_p = ws / "wiki" / page_dir / f"{absorb_id}.md"
    if not keep_p.is_file() or not abs_p.is_file():
        return {"merged": False, "reason": "file_missing"}

    k_meta, k_body = split_frontmatter(keep_p.read_text(encoding="utf-8"))
    a_meta, a_body = split_frontmatter(abs_p.read_text(encoding="utf-8"))

    # 1. Union aliases (preserve absorbed id & title for discoverability)
    aliases = [str(x) for x in (k_meta.get("aliases") or [])]
    alias_low = {x.lower() for x in aliases}
    for cand in [absorb_id, str(a_meta.get("title") or "")] + [str(x) for x in (a_meta.get("aliases") or [])]:
        c = cand.strip()
        if c and c.lower() not in alias_low and c.lower() != keep_id.lower() and c.lower() != str(k_meta.get("title") or "").lower():
            aliases.append(c)
            alias_low.add(c.lower())
    if aliases:
        k_meta["aliases"] = aliases

    # 2. Preserve CL ID if keeper lacked one
    if not k_meta.get("cl_id") and a_meta.get("cl_id"):
        k_meta["cl_id"] = a_meta["cl_id"]

    # 3. Union confused_with / modalities / key_cells / conditions
    for list_key in ("confused_with", "modalities", "key_cells", "conditions"):
        if list_key in k_meta or list_key in a_meta:
            merged_list = [str(x) for x in (k_meta.get(list_key) or [])]
            seen_l = {x.lower() for x in merged_list}
            for x in (a_meta.get(list_key) or []):
                sx = str(x).strip()
                if sx and sx.lower() not in seen_l and sx not in (keep_id, absorb_id):
                    merged_list.append(sx)
                    seen_l.add(sx.lower())
            if merged_list:
                k_meta[list_key] = merged_list

    # 4. Union core_signature modalities & markers (keeping keeper order first, capped cleanly)
    if isinstance(k_meta.get("core_signature"), dict) or isinstance(a_meta.get("core_signature"), dict):
        k_cs = dict(k_meta.get("core_signature") or {})
        a_cs = dict(a_meta.get("core_signature") or {})
        for mod, grp in a_cs.items():
            if not isinstance(grp, dict):
                continue
            if mod not in k_cs or not isinstance(k_cs[mod], dict):
                k_cs[mod] = grp
            else:
                for pol, lst in grp.items():
                    if not isinstance(lst, list):
                        continue
                    cur = [str(x) for x in (k_cs[mod].get(pol) or [])]
                    seen_g = {x.upper() for x in cur}
                    for g in lst:
                        sg = str(g).strip()
                        if sg and sg.upper() not in seen_g:
                            cur.append(sg)
                            seen_g.add(sg.upper())
                    k_cs[mod][pol] = cur
        if k_cs:
            k_meta["core_signature"] = k_cs

    # 5. Append-only [rN] deduplication & renumbering
    k_refs = parse_refs(k_body)
    a_refs = parse_refs(a_body)
    ref_text_to_id = {v.strip().lower(): rid for rid, v in k_refs.items()}
    next_num = max((int(r[1:]) for r in k_refs), default=0) + 1
    ref_map: dict[str, str] = {}
    added_refs: list[tuple[str, str]] = []
    for old_rid in sorted(a_refs.keys(), key=lambda x: int(x[1:])):
        rtext = a_refs[old_rid].strip()
        norm = rtext.lower()
        if norm in ref_text_to_id:
            ref_map[old_rid] = ref_text_to_id[norm]
        else:
            new_rid = f"r{next_num}"
            next_num += 1
            ref_map[old_rid] = new_rid
            ref_text_to_id[norm] = new_rid
            added_refs.append((new_rid, rtext))

    # 6. Merge body sections cleanly
    k_pre, k_secs = split_sections(k_body)
    a_pre, a_secs = split_sections(a_body)
    k_sec_map: dict[str, str] = {}
    k_order: list[str] = []
    for h, c in k_secs:
        k_sec_map[h] = c
        k_order.append(h)

    for h, c in a_secs:
        if h.lower() == "## references":
            continue
        if not c.strip():
            continue
        c_renum = renumber_body_refs(c, ref_map)
        if h in k_sec_map:
            if c_renum not in k_sec_map[h]:
                k_sec_map[h] = k_sec_map[h].rstrip() + f"\n\n<!-- merged from {absorb_id} -->\n" + c_renum
        else:
            # Insert before ## References / ## Notes
            k_sec_map[h] = c_renum
            ins_idx = len(k_order)
            for idx_s, kh in enumerate(k_order):
                if kh.lower() in ("## references", "## notes"):
                    ins_idx = idx_s
                    break
            k_order.insert(ins_idx, h)

    # Append new references to ## References
    ref_h = next((h for h in k_order if h.lower() == "## references"), "## References")
    if ref_h not in k_sec_map:
        k_sec_map[ref_h] = ""
        k_order.append(ref_h)
    if added_refs:
        add_block = "\n".join(f"- [{rid}] {txt}" for rid, txt in added_refs)
        k_sec_map[ref_h] = (k_sec_map[ref_h].rstrip() + "\n" + add_block).strip()

    # Record merge provenance in ## Notes
    notes_h = next((h for h in k_order if h.lower() == "## notes"), "## Notes")
    if notes_h not in k_sec_map:
        k_sec_map[notes_h] = ""
        k_order.append(notes_h)
    prov_line = f"- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `{absorb_id}` (`{a_meta.get('title','')}`) into `{keep_id}` with lossless `[rN]` preservation."
    k_sec_map[notes_h] = (k_sec_map[notes_h].rstrip() + "\n" + prov_line).strip()

    # Reassemble keeper file & validate YAML
    fm_str = dump_frontmatter(k_meta)
    assert isinstance(yaml.safe_load(fm_str), dict), f"Invalid merged YAML for {keep_id}"
    body_parts = [k_pre] + [f"{h}\n\n{k_sec_map[h]}" for h in k_order if k_sec_map.get(h)]
    final_txt = f"---\n{fm_str}\n---\n\n" + "\n\n".join(p for p in body_parts if p).strip() + "\n"
    keep_p.write_text(final_txt, encoding="utf-8")
    abs_p.unlink()

    return {
        "merged": True,
        "keep_id": keep_id,
        "absorb_id": absorb_id,
        "refs_added": len(added_refs),
        "refs_reused": len(a_refs) - len(added_refs),
    }


def rewrite_global_references(ws: Path, redirect_map: dict[str, str]) -> int:
    """Rewrite [[old_id]], parent: old_id, and confused_with / key_cells across entire wiki/."""
    if not redirect_map:
        return 0
    # Resolve transitive chains A -> B -> C to A -> C
    resolved: dict[str, str] = {}
    for k, v in redirect_map.items():
        cur = v
        seen = {k}
        while cur in redirect_map and cur not in seen:
            seen.add(cur)
            cur = redirect_map[cur]
        resolved[k] = cur

    updated_files = 0
    for p in sorted((ws / "wiki").rglob("*.md")):
        txt = p.read_text(encoding="utf-8")
        orig = txt
        meta, body = split_frontmatter(txt)
        meta_changed = False
        if meta:
            if meta.get("parent") in resolved:
                new_par = resolved[meta["parent"]]
                meta["parent"] = None if new_par == meta.get("id") else new_par
                meta_changed = True
            for lk in ("confused_with", "key_cells"):
                if isinstance(meta.get(lk), list):
                    new_l = []
                    seen_i = set()
                    for item in meta[lk]:
                        mapped = resolved.get(str(item), str(item))
                        if mapped != meta.get("id") and mapped not in seen_i:
                            new_l.append(mapped)
                            seen_i.add(mapped)
                    if new_l != meta[lk]:
                        meta[lk] = new_l
                        meta_changed = True
        # Rewrite [[old_id]] / [[old_id|...]] / [[old_id#...]]
        def _link_repl(m: re.Match[str]) -> str:
            target = m.group(1).strip()
            rest = m.group(2) or ""
            return f"[[{resolved.get(target, target)}{rest}]]"

        new_body = re.sub(r"\[\[([^\]|#]+)((?:#[^\]|]+)?(?:\|[^\]]+)?)\]\]", _link_repl, body)
        if meta_changed or new_body != body:
            fm_str = dump_frontmatter(meta)
            out = f"---\n{fm_str}\n---\n" + ("\n" if not new_body.startswith("\n") else "") + new_body
            if out != orig:
                p.write_text(out, encoding="utf-8")
                updated_files += 1
    return updated_files



def _is_contradictory_merge(d: dict[str, Any]) -> bool:
    if str(d.get("action", "")).upper() != "MERGE":
        return False
    reason = str(d.get("reason", "")).lower()
    if "all are biologically distinct" in reason:
        return True
    if ("must stay separate" in reason or "must remain separate" in reason) and not any(
        k in reason for k in ("duplicate", "merged", "absorb", "other entries", "stays separate", "remain separate as")
    ):
        return True
    return False

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workspace", type=Path, required=True)
    ap.add_argument("--report-dir", type=Path, required=True)
    ap.add_argument("--model", default="qwen3.8-max")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--replay-decisions", type=Path, default=None)
    args = ap.parse_args()

    ws = args.workspace.resolve()
    args.report_dir.mkdir(parents=True, exist_ok=True)
    transport = None
    if args.replay_decisions is None:
        base_url, api_key = resolve_anthropic_config()
        transport = HttpAnthropicTransport(base_url=base_url, api_key=api_key, model=args.model, timeout_s=240.0, max_retries=4)

    before_stats = _collect_stats(ws)
    all_decisions: list[dict[str, Any]] = []
    merge_results: list[dict[str, Any]] = []
    redirect_map: dict[str, str] = {}

    replay_by_type: dict[str, list[dict[str, Any]]] | None = None
    if args.replay_decisions is not None:
        raw_replay = json.loads(args.replay_decisions.read_text(encoding="utf-8"))
        replay_by_type = {}
        for item in raw_replay.get("all_decisions") or []:
            replay_by_type.setdefault(str(item.get("page_type", "")), []).append(dict(item))

    for page_type in ("cell_identities", "assays", "features", "contexts"):
        pages = load_pages(ws, page_type)
        clusters = find_candidate_clusters(pages, page_type)
        print(f"[{page_type}] {len(pages)} pages -> {len(clusters)} candidate clusters", flush=True)
        if not clusters and replay_by_type is None:
            continue
        if replay_by_type is not None:
            decs = list(replay_by_type.get(page_type, []))
        else:
            decs = adjudicate_clusters_llm(pages, clusters, page_type, transport)
        for d in decs:
            cidx = d.get("cluster_idx")
            if isinstance(cidx, int) and 1 <= cidx <= len(clusters) and not d.get("cluster_pages"):
                d["cluster_pages"] = list(clusters[cidx - 1])
            if _is_contradictory_merge(d):
                d["action"] = "KEEP_SEPARATE"
                d["keep_id"] = ""
                d["absorb_ids"] = []
                d["reason"] = f"[guard-corrected from contradictory MERGE] {d.get('reason', '')}"
        all_decisions.extend(decs)
        merges = [d for d in decs if str(d.get("action", "")).upper() == "MERGE"]
        print(f"  LLM adjudicated: {len(merges)} MERGE groups", flush=True)
        if args.dry_run:
            continue
        for d in merges:
            keep = str(d.get("keep_id") or "").strip()
            absorbs = [str(x).strip() for x in (d.get("absorb_ids") or []) if str(x).strip() and str(x).strip() != keep]
            # Resolve keep if already absorbed into an earlier keeper
            while keep in redirect_map:
                keep = redirect_map[keep]
            if keep not in pages:
                continue
            for ab in absorbs:
                if ab not in pages or ab == keep or ab in redirect_map:
                    continue
                res = merge_two_pages(ws, page_type, keep, ab)
                res["page_type"] = page_type
                res["reason"] = d.get("reason", "")
                merge_results.append(res)
                if res.get("merged"):
                    redirect_map[ab] = keep
                    print(f"    MERGED [{page_type}] {ab} -> {keep} (+{res['refs_added']} refs, {res['refs_reused']} reused)", flush=True)

    rewritten_files = 0
    if not args.dry_run and redirect_map:
        rewritten_files = rewrite_global_references(ws, redirect_map)
        print(f"Rewrote global wikilinks/parents across {rewritten_files} files", flush=True)

        # Validate every page's YAML and run full-KB lint + rebuild indices
        for p in sorted((ws / "wiki").rglob("*.md")):
            meta, _ = split_frontmatter(p.read_text(encoding="utf-8"))
            assert isinstance(meta, dict) and meta.get("id"), f"Corrupt YAML after merge: {p}"
        rebuild_derived_indices(ws)
        subprocess.run(["git", "add", "-A"], cwd=ws, check=True)
        if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ws).returncode != 0:
            subprocess.run(["git", "commit", "-m", f"chore(audit): synonym clustering & merge ({len(redirect_map)} pages consolidated)"], cwd=ws, check=True)
        head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ws, capture_output=True, text=True).stdout.strip()
        after_stats = _collect_stats(ws)
        (ws / "overview.md").write_text(_overview_content(after_stats, head), encoding="utf-8")
        (ws / "statistics.md").write_text(_statistics_content(after_stats, head), encoding="utf-8")
        if (ws / "index.md").is_file():
            _inject_index_stats(ws / "index.md", _stats_block(after_stats))
        subprocess.run(["git", "add", "-A"], cwd=ws, check=True)
        if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ws).returncode != 0:
            subprocess.run(["git", "commit", "-m", "chore(audit): refresh overview/statistics after synonym merge"], cwd=ws, check=True)
    else:
        after_stats = _collect_stats(ws)

    lint = inspect_projection(ws)
    l0 = len(lint.get("l0_errors") or [])
    l1 = len(lint.get("l1_warnings") or [])

    # Save audit artifacts (CSV + JSON + Markdown report)
    (args.report_dir / "synonym_merge_decisions.json").write_text(
        json.dumps({"before": before_stats, "after": after_stats, "merges": merge_results, "all_decisions": all_decisions, "rewritten_files": rewritten_files, "l0": l0, "l1": l1}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    with (args.report_dir / "synonym_merge_decisions.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["page_type", "action", "keep_id", "absorb_ids", "reason"])
        w.writeheader()
        for d in all_decisions:
            w.writerow({
                "page_type": d.get("page_type", ""),
                "action": d.get("action", ""),
                "keep_id": d.get("keep_id", ""),
                "absorb_ids": ";".join(d.get("absorb_ids") or []),
                "reason": d.get("reason", ""),
            })

    md_lines = [
        f"# Synonym Clustering & Merge Audit Report — `{ws.name}`",
        "",
        f"- **Timestamp**: {time.strftime('%Y-%m-%d %H:%M:%S')}",
        f"- **Adjudicator model**: `{args.model}`",
        f"- **Before**: {before_stats}",
        f"- **After**: {after_stats}",
        f"- **Consolidated pages**: {len(redirect_map)} absorbed, {rewritten_files} files had wikilinks/parents updated",
        f"- **Post-merge Full-KB Lint**: `L0={l0}`, `L1={l1}`",
        "",
        "## Executed Merges",
        "",
        "| Type | Absorbed Page | Canonical Keeper | +Refs | Reused Refs | Rationale |",
        "| --- | --- | --- | ---: | ---: | --- |",
    ]
    for r in merge_results:
        if r.get("merged"):
            md_lines.append(f"| `{r['page_type']}` | `{r['absorb_id']}` | `{r['keep_id']}` | {r['refs_added']} | {r['refs_reused']} | {str(r.get('reason','')).replace('|','/')} |")
    md_lines += ["", "## Audited & Kept Separate (Distinct Biological Entities)", "", "| Type | Pages | Rationale |", "| --- | --- | --- |"]
    for d in all_decisions:
        if str(d.get("action", "")).upper() != "MERGE":
            grp = ", ".join(d.get("cluster_pages") or list(filter(None, [d.get("keep_id", "")] + list(d.get("absorb_ids") or []))))
            md_lines.append(f"| `{d.get('page_type','')}` | `{grp}` | {str(d.get('reason','')).replace('|','/')} |")
    (args.report_dir / "synonym_merge_audit_report.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"\nAUDIT COMPLETE ({ws.name}): merged={len(redirect_map)}, rewritten={rewritten_files}, L0={l0}, L1={l1}")


if __name__ == "__main__":
    main()
