#!/usr/bin/env python3
"""Convert downloaded JATS XML (priority 1) or raw PDF via Docling (priority 2) to CellWiki eMD."""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path.home() / "CellWiki"
EMD_ROOT = ROOT / "data" / "eMDs"
DOCLING_PY = Path.home() / "miniconda3/envs/Docling/bin/python"


def _clean_ws(text: str) -> str:
    return re.sub(r"[ \t]+", " ", text).strip()


def _elem_text(el: ET.Element) -> str:
    parts: list[str] = []
    if el.text:
        parts.append(el.text)
    for child in el:
        tag = child.tag.split("}")[-1]
        if tag in ("xref",):
            if child.text:
                parts.append(child.text)
        elif tag in ("sup", "sub", "italic", "bold", "monospace", "named-content", "ext-link"):
            parts.append(_elem_text(child))
        elif tag == "break":
            parts.append("\n")
        else:
            parts.append(_elem_text(child))
        if child.tail:
            parts.append(child.tail)
    return "".join(parts)


def _table_to_md(tbl_wrap: ET.Element) -> str:
    out: list[str] = []
    lbl = tbl_wrap.find(".//label")
    cap = tbl_wrap.find(".//caption")
    header_bits = []
    if lbl is not None:
        header_bits.append(_clean_ws(_elem_text(lbl)))
    if cap is not None:
        header_bits.append(_clean_ws(_elem_text(cap)))
    if header_bits:
        out.append("**" + ": ".join(b for b in header_bits if b) + "**\n")
    table = tbl_wrap.find(".//table")
    if table is None:
        return "\n".join(out)
    rows: list[list[str]] = []
    for tr in table.findall(".//tr"):
        cells = [_clean_ws(_elem_text(td)).replace("|", "/") for td in tr if td.tag.split("}")[-1] in ("th", "td")]
        if cells:
            rows.append(cells)
    if not rows:
        return "\n".join(out)
    ncols = max(len(r) for r in rows)
    norm = [r + [""] * (ncols - len(r)) for r in rows]
    out.append("| " + " | ".join(norm[0]) + " |")
    out.append("| " + " | ".join(["---"] * ncols) + " |")
    for r in norm[1:]:
        out.append("| " + " | ".join(r) + " |")
    return "\n".join(out)


def _render_sec(sec: ET.Element, level: int = 2) -> str:
    parts: list[str] = []
    title_el = sec.find("title")
    if title_el is not None:
        t = _clean_ws(_elem_text(title_el))
        if t:
            parts.append(f"{'#' * min(level, 4)} {t}")
    for child in sec:
        tag = child.tag.split("}")[-1]
        if tag == "title":
            continue
        elif tag == "p":
            txt = _clean_ws(_elem_text(child))
            if txt:
                parts.append(txt)
        elif tag == "sec":
            parts.append(_render_sec(child, level + 1))
        elif tag == "fig":
            lbl = child.find("label")
            cap = child.find("caption")
            ltxt = _clean_ws(_elem_text(lbl)) if lbl is not None else "Figure"
            ctxt = _clean_ws(_elem_text(cap)) if cap is not None else ""
            if ctxt:
                parts.append(f"#### {ltxt}\n\n{ctxt}")
        elif tag == "table-wrap":
            md_tbl = _table_to_md(child)
            if md_tbl:
                parts.append(md_tbl)
        elif tag == "list":
            for li in child.findall(".//list-item"):
                txt = _clean_ws(_elem_text(li))
                if txt:
                    parts.append(f"- {txt}")
    return "\n\n".join(p for p in parts if p)


def jats_xml_to_md(xml_path: Path) -> tuple[str, str]:
    """Return (markdown_text, corresponding_author_hint)."""
    root = ET.parse(xml_path).getroot()
    # Handle <pmc-articleset><article> wrapper
    art = root.find(".//article") if root.tag.split("}")[-1] != "article" else root
    if art is None:
        art = root

    title_el = art.find(".//article-title")
    title = _clean_ws(_elem_text(title_el)) if title_el is not None else xml_path.stem

    # Extract authors & corresponding author
    corresp_authors: list[str] = []
    all_authors: list[str] = []
    for contrib in art.findall(".//contrib[@contrib-type='author']"):
        given = _clean_ws(_elem_text(contrib.find(".//given-names"))) if contrib.find(".//given-names") is not None else ""
        surn = _clean_ws(_elem_text(contrib.find(".//surname"))) if contrib.find(".//surname") is not None else ""
        full = f"{given} {surn}".strip()
        if not full:
            continue
        all_authors.append(full)
        is_corr = contrib.attrib.get("corresp") == "yes"
        if not is_corr:
            for xref in contrib.findall(".//xref"):
                if xref.attrib.get("ref-type") == "corresp":
                    is_corr = True
                    break
        if is_corr:
            corresp_authors.append(full)
    # Primary corresponding author (lead/last corresponding author by CNS convention)
    corr_hint = corresp_authors[-1] if corresp_authors else (all_authors[-1] if all_authors else "")

    parts: list[str] = [f"# {title}"]
    if all_authors:
        parts.append("**Authors:** " + ", ".join(all_authors[:12]) + (" et al." if len(all_authors) > 12 else ""))
    if corresp_authors:
        parts.append("**Correspondence:** " + "; ".join(corresp_authors))

    for abs_el in art.findall(".//abstract"):
        abs_txt = _render_sec(abs_el, level=2)
        if abs_txt:
            parts.append("## Abstract\n\n" + abs_txt)

    body = art.find(".//body")
    if body is not None:
        for child in body:
            tag = child.tag.split("}")[-1]
            if tag == "sec":
                parts.append(_render_sec(child, level=2))
            elif tag == "p":
                txt = _clean_ws(_elem_text(child))
                if txt:
                    parts.append(txt)
            elif tag == "fig":
                lbl = child.find("label")
                cap = child.find("caption")
                ltxt = _clean_ws(_elem_text(lbl)) if lbl is not None else "Figure"
                ctxt = _clean_ws(_elem_text(cap)) if cap is not None else ""
                if ctxt:
                    parts.append(f"#### {ltxt}\n\n{ctxt}")
            elif tag == "table-wrap":
                md_tbl = _table_to_md(child)
                if md_tbl:
                    parts.append(md_tbl)

    # Also capture floats-group figures/tables (Nature/Cell XML often puts figs/tables in floats-group!)
    floats = art.find(".//floats-group")
    if floats is not None:
        fparts: list[str] = []
        for fig in floats.findall(".//fig"):
            lbl = fig.find("label")
            cap = fig.find("caption")
            ltxt = _clean_ws(_elem_text(lbl)) if lbl is not None else "Figure"
            ctxt = _clean_ws(_elem_text(cap)) if cap is not None else ""
            if ctxt:
                fparts.append(f"#### {ltxt}\n\n{ctxt}")
        for tw in floats.findall(".//table-wrap"):
            md_tbl = _table_to_md(tw)
            if md_tbl:
                fparts.append(md_tbl)
        if fparts:
            parts.append("## Figures and Tables\n\n" + "\n\n".join(fparts))

    return "\n\n".join(p for p in parts if p) + "\n", corr_hint


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input-json", type=Path, required=True)
    ap.add_argument("--min-chars", type=int, default=12000)
    args = ap.parse_args()

    items = json.loads(args.input_json.read_text(encoding="utf-8"))
    pdf_only: list[dict] = []
    ok_xml = 0
    for it in items:
        pid = it["paper_id"]
        out_dir = EMD_ROOT / pid
        out_md = out_dir / f"{pid}_complete.md"
        if out_md.is_file() and out_md.stat().st_size >= args.min_chars:
            it["has_emd"] = True
            it["emd_path"] = str(out_md.relative_to(ROOT))
            it["emd_source"] = it.get("emd_source") or "existing"
            continue

        xml_p = ROOT / "data" / "raw" / "web" / f"{pid}.xml"
        pdf_p = ROOT / "data" / "raw" / "pdfs" / f"{pid}.pdf"
        converted = False
        if xml_p.is_file() and xml_p.stat().st_size > 15000:
            try:
                md_txt, corr_hint = jats_xml_to_md(xml_p)
                if corr_hint and not it.get("corresponding_author"):
                    it["corresponding_author"] = corr_hint
                if len(md_txt) >= args.min_chars:
                    out_dir.mkdir(parents=True, exist_ok=True)
                    out_md.write_text(md_txt, encoding="utf-8")
                    it["has_emd"] = True
                    it["emd_path"] = str(out_md.relative_to(ROOT))
                    it["emd_source"] = "jats_xml"
                    ok_xml += 1
                    converted = True
                    print(f"[XML->eMD] {pid:30s} {len(md_txt):7d} chars | corr={corr_hint}", flush=True)
            except Exception as e:
                print(f"[XML ERR]  {pid}: {e}", flush=True)

        if not converted and pdf_p.is_file() and pdf_p.stat().st_size > 50000:
            pdf_only.append(it)

    print(f"XML->eMD converted: {ok_xml}; Remaining PDF-only for Docling: {len(pdf_only)}", flush=True)
    if pdf_only:
        # Run Docling once in a single process to avoid reloading model weights per PDF!
        pdf_jobs = [{"paper_id": it["paper_id"], "pdf": str(ROOT / "data/raw/pdfs" / f"{it['paper_id']}.pdf"), "out_md": str(EMD_ROOT / it["paper_id"] / f"{it['paper_id']}_complete.md")} for it in pdf_only]
        jobs_file = Path("/tmp/docling_jobs.json")
        jobs_file.write_text(json.dumps(pdf_jobs), encoding="utf-8")
        doc_code = r"""
import json, time
from pathlib import Path
from docling.document_converter import DocumentConverter
jobs = json.loads(Path('/tmp/docling_jobs.json').read_text())
conv = DocumentConverter()
for j in jobs:
    out = Path(j['out_md'])
    out.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    try:
        res = conv.convert(j['pdf'])
        md = res.document.export_to_markdown()
        out.write_text(md, encoding='utf-8')
        print(f"[DOCLING] {j['paper_id']:30s} {len(md):7d} chars in {time.time()-t0:.1f}s", flush=True)
    except Exception as e:
        print(f"[DOCLING ERR] {j['paper_id']}: {e}", flush=True)
"""
        subprocess.run([str(DOCLING_PY), "-c", doc_code], check=False)
        for it in pdf_only:
            out_md = EMD_ROOT / it["paper_id"] / f"{it['paper_id']}_complete.md"
            if out_md.is_file() and out_md.stat().st_size >= args.min_chars:
                it["has_emd"] = True
                it["emd_path"] = str(out_md.relative_to(ROOT))
                it["emd_source"] = "docling_pdf"
            else:
                it["has_emd"] = False

    args.input_json.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8")
    n_emd = sum(1 for x in items if x.get("has_emd"))
    print(f"FINAL eMD READY: {n_emd}/{len(items)}", flush=True)


if __name__ == "__main__":
    main()
