#!/usr/bin/env python3
"""Deterministic Schema-v3 compiler for Allen Brain Cell Atlas (WMB + WHB + HMBA + SEA-AD + Dev/Aging)."""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import yaml

from cellwiki.services.quality import inspect_projection
from cellwiki.services.reference_base import compute_reference_weight, is_valid_cl_id
from cellwiki.services.workspace_maintenance import (
    _collect_stats,
    _inject_index_stats,
    _overview_content,
    _statistics_content,
    _stats_block,
    rebuild_derived_indices,
)

ROOT = Path.home() / "CellWiki"
AB_RAW = ROOT / "data" / "raw" / "AllenBrain"
DOCLING_PY = Path.home() / "miniconda3/envs/Docling/bin/python"

REFS = {
    "yao2023": (
        "Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). "
        "A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. "
        "https://doi.org/10.1038/s41586-023-06812-z",
        2023,
        "Nature",
    ),
    "zhang2023": (
        "Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). "
        "Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. "
        "https://doi.org/10.1038/s41586-023-06808-9",
        2023,
        "Nature",
    ),
    "siletti2023": (
        "Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). "
        "Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. "
        "https://doi.org/10.1126/science.add7046",
        2023,
        "Science",
    ),
    "jin2025": (
        "Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). "
        "Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. "
        "https://doi.org/10.1038/s41586-024-08350-8",
        2025,
        "Nature",
    ),
    "gabitto2024": (
        "Gabitto, M. I., Travaglini, K. J., Rachleff, V. M., Kaplan, E. S., Long, B., Ariza, J., ... & Lein, E. S. (2024). "
        "Integrated multimodal cell atlas of Alzheimer's disease. Nature Neuroscience, 27(12), 2366-2383. "
        "https://doi.org/10.1038/s41593-024-01774-5",
        2024,
        "Nature Neuroscience",
    ),
}


def format_ref(key: str) -> str:
    apa, yr, journal = REFS[key]
    if_val = {"Nature": 50.5, "Science": 44.7, "Nature Neuroscience": 21.2}[journal]
    w = compute_reference_weight(year=yr, impact_factor=if_val, reference_year=2026)
    return f"{apa} | year: {yr} | if: {if_val} | weight: {w:.1f}"


def slugify(text: str) -> str:
    return re.sub(r"_+", "_", re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_"))


def clean_gene_list(raw: Any, limit: int = 8) -> list[str]:
    if not raw:
        return []
    out: list[str] = []
    seen: set[str] = set()
    for tok in re.split(r"[,;\s]+", str(raw)):
        g = tok.strip()
        if not g or g.lower() in {"none", "nan", "na", "n/a"}:
            continue
        if not re.match(r"^[A-Za-z0-9][A-Za-z0-9._-]{1,24}$", g):
            continue
        if g.upper() not in seen:
            seen.add(g.upper())
            out.append(g)
        if len(out) >= limit:
            break
    return out


def dump_yaml(meta: dict[str, Any]) -> str:
    return yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000).strip()


def extract_excel_tables() -> dict[str, Any]:
    tmp = Path("/tmp/allen_brain_extracted.json")
    code = r"""
import json, openpyxl
from pathlib import Path

ab = Path.home() / "CellWiki/data/raw/AllenBrain"
out = {}

wb = openpyxl.load_workbook(ab / "WMB_2023_Mouse_Whole_Brain/cl.df_CCN202307220.xlsx", read_only=True, data_only=True)
for sn in ["class_annotation", "subclass_annotation", "cluster_annotation"]:
    ws = wb[sn]
    rows = list(ws.iter_rows(values_only=True))
    hdr = [str(c).strip() if c is not None else "" for c in rows[0]]
    recs = []
    for r in rows[1:]:
        if r[0] is None:
            continue
        recs.append({hdr[i]: (r[i] if i < len(r) else None) for i in range(len(hdr)) if hdr[i]})
    out[f"wmb_{sn}"] = recs
wb.close()

wb2 = openpyxl.load_workbook(ab / "WHB_2024_Human_Whole_Brain/siletti2023_cluster_annotation.xlsx", read_only=True, data_only=True)
ws2 = wb2[wb2.sheetnames[0]]
rows2 = list(ws2.iter_rows(values_only=True))
hdr2 = [str(c).strip() if c is not None else "" for c in rows2[0]]
recs2 = []
for r in rows2[1:]:
    if r[0] is None:
        continue
    recs2.append({hdr2[i]: (r[i] if i < len(r) else None) for i in range(len(hdr2)) if hdr2[i]})
out["whb_clusters"] = recs2
wb2.close()

Path("/tmp/allen_brain_extracted.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print("Extracted:", {k: len(v) for k, v in out.items()})
"""
    subprocess.run([str(DOCLING_PY), "-c", code], check=True)
    return json.loads(tmp.read_text(encoding="utf-8"))


def choose_cl_for_wmb_class(label: str) -> tuple[str | None, str]:
    low = label.lower()
    if "glut" in low:
        return ("CL:0000679", "neuron")
    if "gaba" in low:
        return ("CL:0000617", "neuron")
    if "dopa" in low:
        return ("CL:0000700", "neuron")
    if "sero" in low:
        return ("CL:0000850", "neuron")
    if "astro" in low:
        return ("CL:0000127", "astrocyte")
    if "opc" in low or "oligo" in low:
        return ("CL:0000128", "oligodendrocyte")
    if "oec" in low:
        return ("CL:0000540", "neuron")
    if "vascular" in low:
        return ("CL:0000115", "endothelial_cell")
    if "immune" in low:
        return ("CL:0000129", "microglia")
    return ("CL:0000540", "neuron")


def choose_cl_for_whb_supercluster(name: str) -> tuple[str | None, str]:
    low = name.lower()
    if "astrocyte" in low or "bergmann" in low:
        return ("CL:0000127", "astrocyte")
    if "oligodendrocyte precursor" in low:
        return ("CL:0002453", "oligodendrocyte")
    if "oligodendrocyte" in low:
        return ("CL:0000128", "oligodendrocyte")
    if "microglia" in low:
        return ("CL:0000129", "microglia")
    if "vascular" in low:
        return ("CL:0000115", "endothelial_cell")
    if "fibroblast" in low:
        return ("CL:0000057", "fibroblast")
    if "ependymal" in low:
        return ("CL:0000065", "epithelial_cell")
    if "choroid plexus" in low:
        return ("CL:0000706", "epithelial_cell")
    if any(k in low for k in ("interneuron", "inhibitory", "medium spiny", "lamp5")):
        return ("CL:0000617", "neuron")
    if any(k in low for k in ("intratelencephalic", "corticothalamic", "near-projecting", "excitatory", "hippocampal", "rhombic lip", "mammillary")):
        return ("CL:0000679", "neuron")
    return ("CL:0000540", "neuron")


def valid_cl_or_none(cl: str | None) -> str | None:
    return cl if (cl and is_valid_cl_id(cl)) else None


def safe_parent(ws: Path, candidate: str) -> str | None:
    if (ws / "wiki" / "cell_identities" / f"{candidate}.md").is_file():
        return candidate
    if (ws / "wiki" / "cell_identities" / "neuron.md").is_file():
        return "neuron"
    return None


PRIORITY_WMB_SUBCLASSES = {
    "007 L2/3 IT CTX Glut",
    "006 L4/5 IT CTX Glut",
    "005 L5 IT CTX Glut",
    "004 L6 IT CTX Glut",
    "022 L5 ET CTX Glut",
    "032 L5 NP CTX Glut",
    "030 L6 CT CTX Glut",
    "029 L6b CTX Glut",
    "016 CA1-ProS Glut",
    "017 CA3 Glut",
    "037 DG Glut",
    "052 Pvalb Gaba",
    "051 Pvalb chandelier Gaba",
    "053 Sst Gaba",
    "050 Lamp5 Lhx6 Gaba",
    "049 Lamp5 Gaba",
    "046 Vip Gaba",
    "047 Sncg Gaba",
    "061 STR D1 Gaba",
    "062 STR D2 Gaba",
    "314 CB Granule Glut",
    "313 CBX Purkinje Gaba",
    "215 SNc-VTA-RAmb Foxa1 Dopa",
    "151 TH Prkcd Grin2c Glut",
    "319 Astro-TE NN",
    "318 Astro-NT NN",
    "320 Astro-OLF NN",
    "321 Bergmann NN",
    "326 OPC NN",
    "327 Oligo NN",
    "323 Ependymal NN",
    "325 CHOR NN",
    "334 Microglia NN",
    "335 BAM NN",
    "333 Endo NN",
    "331 Peri NN",
    "330 VLMC NN",
}


def append_allen_context_to_existing(
    ws: Path,
    page_id: str,
    context_heading: str,
    bullet_lines: list[str],
    ref_keys: list[str],
) -> bool:
    p = ws / "wiki" / "cell_identities" / f"{page_id}.md"
    if not p.is_file():
        return False
    txt = p.read_text(encoding="utf-8")
    if context_heading in txt:
        return False
    existing_refs = re.findall(r"^\s*-\s*\[(r\d+)\]\s+(.+)$", txt, re.M)
    next_n = max((int(r[0][1:]) for r in existing_refs), default=0) + 1
    ref_text_map = {r[1].strip().lower(): r[0] for r in existing_refs}
    key_to_rid: dict[str, str] = {}
    new_ref_lines: list[str] = []
    for k in ref_keys:
        full = format_ref(k)
        if full.lower() in ref_text_map:
            key_to_rid[k] = ref_text_map[full.lower()]
        else:
            rid = f"r{next_n}"
            next_n += 1
            key_to_rid[k] = rid
            ref_text_map[full.lower()] = rid
            new_ref_lines.append(f"- [{rid}] {full}")

    rendered = []
    for ln in bullet_lines:
        for k, rid in key_to_rid.items():
            ln = ln.replace(f"{{ref:{k}}}", f"[{rid}]")
        rendered.append(ln)
    block = f"\n\n### {context_heading}\n\n" + "\n".join(rendered)

    inserted = False
    for anchor in ("\n## Distinguishing", "\n## References"):
        idx = txt.find(anchor)
        if idx != -1:
            txt = txt[:idx] + block + txt[idx:]
            inserted = True
            break
    if not inserted:
        txt = txt.rstrip() + block + "\n"

    if new_ref_lines:
        ref_idx = txt.find("\n## References")
        if ref_idx != -1:
            next_sec = txt.find("\n## ", ref_idx + 14)
            add_str = "\n" + "\n".join(new_ref_lines)
            if next_sec != -1:
                txt = txt[:next_sec].rstrip() + add_str + "\n" + txt[next_sec:]
            else:
                txt = txt.rstrip() + add_str + "\n"
        else:
            txt = txt.rstrip() + "\n\n## References\n\n" + "\n".join(new_ref_lines) + "\n"

    p.write_text(txt, encoding="utf-8")
    return True


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workspace", type=Path, required=True)
    args = ap.parse_args()
    ws = args.workspace.resolve()

    data = extract_excel_tables()
    wmb_classes = data["wmb_class_annotation"]
    wmb_subclasses = data["wmb_subclass_annotation"]
    wmb_clusters = data["wmb_cluster_annotation"]
    whb_clusters = data["whb_clusters"]

    aging_by_sub: dict[str, list[str]] = defaultdict(list)
    aging_csv = AB_RAW / "Zeng_Aging_Mouse_WMB/aging_degenes.csv"
    if aging_csv.is_file():
        with aging_csv.open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                gname = (row.get("grouping_name") or "").strip()
                sym = (row.get("gene_symbol") or "").strip()
                if gname and sym and len(aging_by_sub[gname]) < 8 and sym not in aging_by_sub[gname]:
                    aging_by_sub[gname].append(sym)

    subs_by_class: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for sc in wmb_subclasses:
        subs_by_class[str(sc.get("class_id_label") or "")].append(sc)

    clus_by_sub: dict[str, list[dict[str, Any]]] = defaultdict(list)
    clus_by_class: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for cl in wmb_clusters:
        clus_by_sub[str(cl.get("subclass_id_label") or "")].append(cl)
        clus_by_class[str(cl.get("class_id_label") or "")].append(cl)

    created_pages: list[str] = []
    updated_pages: list[str] = []
    wmb_class_page_ids: dict[str, str] = {}
    wmb_subclass_page_ids: list[str] = []
    whb_page_ids: list[str] = []

    # 1. 34 Mouse WMB Class pages
    for cls in wmb_classes:
        cid_lbl = str(cls.get("class_id_label") or "")
        clbl = str(cls.get("class_label") or cid_lbl)
        nbhd = str(cls.get("neighborhood") or "")
        acc = str(cls.get("cell_set_accession.class") or "")
        page_id = "allen_wmb_" + slugify(clbl)
        wmb_class_page_ids[cid_lbl] = page_id

        subs = subs_by_class.get(cid_lbl, [])
        cl_list = clus_by_class.get(cid_lbl, [])

        rna_cnt: Counter[str] = Counter()
        tf_cnt: Counter[str] = Counter()
        merfish_cnt: Counter[str] = Counter()
        nt_set: list[str] = []
        region_cnt: Counter[str] = Counter()
        total_cells = 0

        for sc in subs:
            for g in clean_gene_list(sc.get("subclass.markers.combo"), 10):
                rna_cnt[g] += 2
            for g in clean_gene_list(sc.get("subclass.tf.markers.combo"), 10):
                tf_cnt[g] += 2
            nt = str(sc.get("nt_type_label") or "").strip()
            if nt and nt not in ("NA", "None") and nt not in nt_set:
                nt_set.append(nt)

        for cl in cl_list:
            for g in clean_gene_list(cl.get("cluster.markers.combo"), 6):
                rna_cnt[g] += 1
            for g in clean_gene_list(cl.get("merfish.markers.combo"), 6):
                merfish_cnt[g] += 1
            for sz_k in ("v3.size", "v2.size"):
                v = cl.get(sz_k)
                if isinstance(v, (int, float)):
                    total_cells += int(v)
            for tok in str(cl.get("CCF_broad.freq") or "").split(","):
                rname = tok.split(":")[0].strip()
                if rname and rname.lower() not in ("na", "none", "unknown"):
                    region_cnt[rname] += 1

        top_rna = [g for g, _ in rna_cnt.most_common(6)]
        top_tf = [g for g, _ in tf_cnt.most_common(5)]
        top_merfish = [g for g, _ in merfish_cnt.most_common(6)]
        top_regions = [r for r, _ in region_cnt.most_common(6)]

        cl_id_raw, parent_cand = choose_cl_for_wmb_class(clbl)
        cl_id = valid_cl_or_none(cl_id_raw)
        parent_id = safe_parent(ws, parent_cand)

        core_sig: dict[str, Any] = {}
        if top_rna:
            core_sig["rna"] = {"pos": top_rna}
        if top_tf:
            core_sig["chromatin"] = {"motifs": top_tf}
        if top_merfish:
            core_sig["spatial"] = {"pos": top_merfish}

        meta: dict[str, Any] = {
            "id": page_id,
            "type": "cell_identity",
            "granularity": "cell_type",
            "title": f"Mouse Whole-Brain {clbl} (Allen WMB {cid_lbl})",
            "aliases": [cid_lbl, clbl, acc, f"Allen WMB {clbl}"],
            "cl_id": cl_id,
            "parent": parent_id,
            "core_signature": core_sig,
        }

        rna_inline = ", ".join(f"+{g}[r1]" for g in top_rna) or "+Slc17a7[r1]"
        tf_inline = ", ".join(f"motif:{g}[r1]" for g in top_tf)
        merfish_inline = ", ".join(f"+{g}[r2]" for g in top_merfish)
        reg_str = ", ".join(top_regions) if top_regions else "Whole mouse brain (CCFv3)"
        nt_str = ", ".join(nt_set) if nt_set else "Non-neuronal / mixed"

        sub_rows = []
        for sc in subs[:30]:
            s_lbl = str(sc.get("subclass_id_label") or "")
            s_m = ", ".join(clean_gene_list(sc.get("subclass.markers.combo"), 5))
            s_tf = ", ".join(clean_gene_list(sc.get("subclass.tf.markers.combo"), 4))
            n_cl = len(clus_by_sub.get(s_lbl, []))
            sub_rows.append(f"| {s_lbl} | {n_cl} | {s_m} | {s_tf} |")
        sub_table = (
            "| Subclass | Clusters | Combinatorial Markers | TF Markers |\n"
            "| --- | ---: | --- | --- |\n" + "\n".join(sub_rows)
        ) if sub_rows else "No subclasses listed."

        aging_notes = []
        for sc in subs:
            sl = str(sc.get("subclass_id_label") or "")
            if sl in aging_by_sub:
                aging_notes.append(f"- `{sl}` aging DEGs: {', '.join(aging_by_sub[sl][:6])}[r3]")

        refs_block = [f"- [r1] {format_ref('yao2023')}", f"- [r2] {format_ref('zhang2023')}"]
        if aging_notes:
            refs_block.append(f"- [r3] {format_ref('jin2025')}")

        ctx_bullets = [
            f"- **RNA** (`10x Genomics scRNA-seq`): {rna_inline}; neurotransmitter class `{nt_str}`; encompasses {len(subs)} subclasses and {len(cl_list)} clusters (~{total_cells:,} 10X cells) in neighborhood `{nbhd}`[r1].",
        ]
        if tf_inline:
            ctx_bullets.append(f"- **TF Regulatory Program** (`Allen WMB taxonomy`): {tf_inline}[r1].")
        if merfish_inline:
            ctx_bullets.append(f"- **Spatial** (`MERFISH whole-brain`): {merfish_inline}; enriched CCFv3 regions: {reg_str}[r2].")
        else:
            ctx_bullets.append(f"- **Spatial** (`MERFISH whole-brain`): Enriched CCFv3 anatomical regions: {reg_str}[r2].")

        body_lines = [
            f"# Mouse Whole-Brain {clbl} (Allen WMB {cid_lbl})",
            "",
            f"> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `{cid_lbl}` (`{acc}`), covering {len(subs)} subclasses and {len(cl_list)} transcriptomic/spatial clusters[r1][r2].",
            "",
            "## Contexts",
            "",
            "### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)",
            "",
            *ctx_bullets,
            "",
            "#### Constituent WMB Subclasses",
            "",
            sub_table,
        ]
        if aging_notes:
            body_lines += ["", "### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)", "", *aging_notes[:8]]
        body_lines += [
            "",
            "## Distinguishing",
            "",
            f"- Distinguished within Allen WMB neighborhood `{nbhd}` (`{nt_str}`) by class combinatorial signature ({', '.join(top_rna[:4])}) and transcription factor code ({', '.join(top_tf[:4]) if top_tf else 'region-specific TFs'})[r1].",
            f"- Spatially localized via whole-brain MERFISH to {reg_str}[r2].",
            "",
            "## References",
            "",
            *refs_block,
            "",
            "## Notes",
            "",
            f"- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`{acc}`, {len(subs)} subclasses / {len(cl_list)} clusters).",
        ]

        out_p = ws / "wiki" / "cell_identities" / f"{page_id}.md"
        out_p.write_text(f"---\n{dump_yaml(meta)}\n---\n\n" + "\n".join(body_lines) + "\n", encoding="utf-8")
        created_pages.append(f"wiki/cell_identities/{page_id}.md")

    # 2. Canonical Highlighted WMB Subclasses
    for sc in wmb_subclasses:
        slbl = str(sc.get("subclass_id_label") or "")
        if slbl not in PRIORITY_WMB_SUBCLASSES:
            continue
        short_lbl = str(sc.get("subclass_label") or slbl)
        cid_lbl = str(sc.get("class_id_label") or "")
        acc = str(sc.get("cell_set_accession.subclass") or "")
        nt = str(sc.get("nt_type_label") or "")
        page_id = "allen_wmb_sub_" + slugify(short_lbl)
        parent_id = wmb_class_page_ids.get(cid_lbl) or safe_parent(ws, "neuron")

        rna_m = clean_gene_list(sc.get("subclass.markers.combo"), 6)
        tf_m = clean_gene_list(sc.get("subclass.tf.markers.combo"), 5)
        cl_list = clus_by_sub.get(slbl, [])
        merf_cnt: Counter[str] = Counter()
        reg_cnt: Counter[str] = Counter()
        n_cells = 0
        for cl in cl_list:
            for g in clean_gene_list(cl.get("merfish.markers.combo"), 6):
                merf_cnt[g] += 1
            for sz_k in ("v3.size", "v2.size"):
                v = cl.get(sz_k)
                if isinstance(v, (int, float)):
                    n_cells += int(v)
            for tok in str(cl.get("CCF_broad.freq") or "").split(","):
                rn = tok.split(":")[0].strip()
                if rn and rn.lower() not in ("na", "none"):
                    reg_cnt[rn] += 1
        merf_m = [g for g, _ in merf_cnt.most_common(6)]
        top_reg = [r for r, _ in reg_cnt.most_common(5)]

        cl_raw, _ = choose_cl_for_wmb_class(short_lbl + " " + cid_lbl)
        if "purkinje" in short_lbl.lower():
            cl_raw = "CL:0000121"
        elif "bergmann" in short_lbl.lower():
            cl_raw = "CL:0000644"
        elif "ependymal" in short_lbl.lower():
            cl_raw = "CL:0000065"
        elif "opc" in short_lbl.lower():
            cl_raw = "CL:0002453"
        elif "peri " in short_lbl.lower():
            cl_raw = "CL:0000669"
        cl_id = valid_cl_or_none(cl_raw)

        core_sig = {}
        if rna_m:
            core_sig["rna"] = {"pos": rna_m}
        if tf_m:
            core_sig["chromatin"] = {"motifs": tf_m}
        if merf_m:
            core_sig["spatial"] = {"pos": merf_m}

        meta = {
            "id": page_id,
            "type": "cell_identity",
            "granularity": "cell_type",
            "title": f"Mouse {short_lbl} (Allen WMB Subclass {slbl})",
            "aliases": [slbl, short_lbl, acc],
            "cl_id": cl_id,
            "parent": parent_id,
            "core_signature": core_sig,
        }

        rna_in = ", ".join(f"+{g}[r1]" for g in rna_m) or "+Slc17a7[r1]"
        tf_in = ", ".join(f"motif:{g}[r1]" for g in tf_m)
        merf_in = ", ".join(f"+{g}[r2]" for g in merf_m)
        reg_str = ", ".join(top_reg) if top_reg else "Mouse brain (CCFv3)"
        ag = aging_by_sub.get(slbl, [])
        refs_block = [f"- [r1] {format_ref('yao2023')}", f"- [r2] {format_ref('zhang2023')}"]
        if ag:
            refs_block.append(f"- [r3] {format_ref('jin2025')}")

        ctx_lines = [
            f"- **RNA** (`10x Genomics scRNA-seq`): {rna_in}; neurotransmitter `{nt or 'NN'}`; {len(cl_list)} WMB clusters (~{n_cells:,} 10X cells) under class [[{parent_id}]][r1].",
        ]
        if tf_in:
            ctx_lines.append(f"- **TF Code** (`Allen WMB`): {tf_in}[r1].")
        if merf_in:
            ctx_lines.append(f"- **Spatial** (`MERFISH`): {merf_in}; CCFv3 anatomical distribution: {reg_str}[r2].")
        else:
            ctx_lines.append(f"- **Spatial** (`MERFISH`): CCFv3 anatomical distribution: {reg_str}[r2].")
        if ag:
            ctx_lines.append(f"- **Aging DEGs** (`Allen Aging WMB`): {', '.join(ag[:6])}[r3].")

        body = "\n".join([
            f"# Mouse {short_lbl} (Allen WMB Subclass {slbl})",
            "",
            f"> Canonical Allen Brain Mouse Whole-Brain subclass `{slbl}` (`{acc}`) within class [[{parent_id}]][r1][r2].",
            "",
            "## Contexts",
            "",
            "### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)",
            "",
            *ctx_lines,
            "",
            "## Distinguishing",
            "",
            f"- Defined within [[{parent_id}]] by combinatorial marker panel ({', '.join(rna_m[:5])}) and TFs ({', '.join(tf_m[:4]) if tf_m else 'class-shared'}) across {reg_str}[r1][r2].",
            "",
            "## References",
            "",
            *refs_block,
            "",
            "## Notes",
            "",
            f"- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `{slbl}` (`{acc}`).",
        ]) + "\n"

        (ws / "wiki" / "cell_identities" / f"{page_id}.md").write_text(f"---\n{dump_yaml(meta)}\n---\n\n{body}", encoding="utf-8")
        created_pages.append(f"wiki/cell_identities/{page_id}.md")
        wmb_subclass_page_ids.append(page_id)

    # 3. Human Whole-Brain WHB 2023 (Siletti et al. Science) Supercluster pages
    whb_by_sc: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for cl in whb_clusters:
        sc_name = str(cl.get("Supercluster") or "").strip()
        if sc_name and sc_name.lower() != "miscellaneous":
            whb_by_sc[sc_name].append(cl)

    for sc_name, cl_list in sorted(whb_by_sc.items()):
        page_id = "allen_whb_" + slugify(sc_name)
        gene_cnt: Counter[str] = Counter()
        reg_cnt: Counter[str] = Counter()
        nt_cnt: Counter[str] = Counter()
        total_cells = 0
        for cl in cl_list:
            for g in clean_gene_list(cl.get("Top Enriched Genes"), 8):
                gene_cnt[g] += 1
            nt = str(cl.get("Neurotransmitter auto-annotation") or "").strip()
            if nt and nt not in ("None", "NA"):
                nt_cnt[nt] += 1
            for rtok in str(cl.get("Top three regions") or "").split(","):
                rn = rtok.split(":")[0].strip()
                if rn and rn.lower() not in ("none", "na"):
                    reg_cnt[rn] += 1
            nc = cl.get("Number of cells")
            if isinstance(nc, (int, float)):
                total_cells += int(nc)

        top_genes = [g for g, _ in gene_cnt.most_common(6)]
        top_regs = [r for r, _ in reg_cnt.most_common(6)]
        top_nt = [n for n, _ in nt_cnt.most_common(3)]
        cl_raw, par_cand = choose_cl_for_whb_supercluster(sc_name)
        cl_id = valid_cl_or_none(cl_raw)
        parent_id = safe_parent(ws, par_cand)

        meta = {
            "id": page_id,
            "type": "cell_identity",
            "granularity": "cell_type",
            "title": f"Human Whole-Brain {sc_name} (Allen WHB Siletti 2023)",
            "aliases": [sc_name, f"WHB {sc_name}", f"Siletti 2023 {sc_name}"],
            "cl_id": cl_id,
            "parent": parent_id,
            "core_signature": {"rna": {"pos": top_genes}} if top_genes else {},
        }

        gene_in = ", ".join(f"+{g}[r1]" for g in top_genes) or "+SNAP25[r1]"
        cl_rows = []
        for cl in cl_list[:15]:
            cname = str(cl.get("Cluster name") or cl.get("Cluster ID") or "")
            eg = ", ".join(clean_gene_list(cl.get("Top Enriched Genes"), 5))
            r3 = str(cl.get("Top three regions") or "")[:65].replace("|", "/")
            cl_rows.append(f"| {cname} | {eg} | {r3} |")
        cl_tbl = "| Cluster | Top Enriched Genes | Top Anatomical Regions |\n| --- | --- | --- |\n" + "\n".join(cl_rows)

        body = "\n".join([
            f"# Human Whole-Brain {sc_name} (Allen WHB Siletti 2023)",
            "",
            f"> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `{sc_name}`, spanning {len(cl_list)} transcriptomic clusters (~{total_cells:,} nuclei)[r1].",
            "",
            "## Contexts",
            "",
            "### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)",
            "",
            f"- **RNA** (`10x Genomics snRNA-seq`): {gene_in}; neurotransmitter profile `{', '.join(top_nt) or 'non-neuronal / mixed'}`; enriched brain regions: {', '.join(top_regs) or 'multi-region'}[r1].",
            "",
            "#### Representative WHB Clusters",
            "",
            cl_tbl,
            "",
            "## Distinguishing",
            "",
            f"- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers ({', '.join(top_genes[:5])}) and regional enrichment in {', '.join(top_regs[:4]) or 'human brain'}[r1].",
            "",
            "## References",
            "",
            f"- [r1] {format_ref('siletti2023')}",
            "",
            "## Notes",
            "",
            "- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.",
        ]) + "\n"

        (ws / "wiki" / "cell_identities" / f"{page_id}.md").write_text(f"---\n{dump_yaml(meta)}\n---\n\n{body}", encoding="utf-8")
        created_pages.append(f"wiki/cell_identities/{page_id}.md")
        whb_page_ids.append(page_id)

    # 4. Append-only Allen Brain enrichment into core canonical glia pages
    for canon_id, heading, bullets, rkeys in [
        (
            "astrocyte",
            "Mus musculus & Homo sapiens · Brain (Allen Whole-Brain WMB & WHB Reference)",
            [
                "- **Mouse WMB** (`10x scRNA-seq / MERFISH`): Allen class `30 Astro-Epen` separates telencephalic `Astro-TE NN` (`+Aqp4`, `+Gja1`, `+Slc1a3`), non-telencephalic `Astro-NT NN` (`+Agt`, `+Slc6a11`), olfactory `Astro-OLF NN`, and cerebellar `Bergmann NN` (`+Gdf10`, `+Hopx`) — see [[allen_wmb_astro_epen]] and [[allen_wmb_sub_astro_te_nn]]{ref:yao2023}{ref:zhang2023}.",
                "- **Human WHB** (`10x snRNA-seq`): Human `Astrocyte` (13 clusters) and `Bergmann glia` superclusters resolve regional telencephalic vs non-telencephalic astrocytic states — see [[allen_whb_astrocyte]] and [[allen_whb_bergmann_glia]]{ref:siletti2023}.",
            ],
            ["yao2023", "zhang2023", "siletti2023"],
        ),
        (
            "oligodendrocyte",
            "Mus musculus & Homo sapiens · Brain (Allen Whole-Brain WMB & WHB Reference)",
            [
                "- **Mouse WMB** (`10x scRNA-seq / MERFISH`): Allen class `31 OPC-Oligo` divides oligodendroglia into `326 OPC NN` (`+Pdgfra`, `+Cspg4`), committed precursors (`COP`), and mature `327 Oligo NN` (`+Mog`, `+Mbp`, `+Plp1`, `+Mobp`) — see [[allen_wmb_opc_oligo]] and [[allen_wmb_sub_oligo_nn]]{ref:yao2023}{ref:zhang2023}.",
                "- **Human WHB** (`10x snRNA-seq`): Separates `Oligodendrocyte` (8 clusters), `Committed oligodendrocyte precursor` (7 clusters), and `Oligodendrocyte precursor` (5 clusters) — see [[allen_whb_oligodendrocyte]] and [[allen_whb_oligodendrocyte_precursor]]{ref:siletti2023}.",
            ],
            ["yao2023", "zhang2023", "siletti2023"],
        ),
        (
            "microglia",
            "Mus musculus & Homo sapiens · Brain (Allen Whole-Brain WMB & WHB Reference)",
            [
                "- **Mouse WMB** (`10x scRNA-seq / MERFISH`): Allen class `34 Immune` distinguishes parenchymal `334 Microglia NN` (`+Cx3cr1`, `+P2ry12`, `+Tmem119`, `+Hexb`) from border-associated `335 BAM NN` (`+Mrc1`, `+Cd163`, `+Pf4`) — see [[allen_wmb_immune]] and [[allen_wmb_sub_microglia_nn]]{ref:yao2023}{ref:zhang2023}.",
                "- **Human WHB** (`10x snRNA-seq`): Human `Microglia` supercluster (9 clusters) spans homeostatic and regional CNS myeloid populations — see [[allen_whb_microglia]]{ref:siletti2023}.",
            ],
            ["yao2023", "zhang2023", "siletti2023"],
        ),
    ]:
        if append_allen_context_to_existing(ws, canon_id, heading, bullets, rkeys):
            updated_pages.append(f"wiki/cell_identities/{canon_id}.md")

    # 5. Contexts + Assay
    wmb_roster_links = ", ".join(f"[[{pid}]]" for pid in sorted(wmb_class_page_ids.values()))
    wmb_sub_links = ", ".join(f"[[{pid}]]" for pid in sorted(wmb_subclass_page_ids))
    whb_roster_links = ", ".join(f"[[{pid}]]" for pid in sorted(whb_page_ids))

    ctx_wmb_meta = {
        "id": "allen_mouse_whole_brain_wmb2023",
        "type": "context",
        "title": "Allen Mouse Whole-Brain Cell Atlas (WMB 2023 + MERFISH + Aging)",
        "species": "Mus musculus",
        "tissue": "Whole Brain",
        "uberon_id": "UBERON:0000955",
        "aliases": ["ABC Atlas WMB", "CCN20230722", "Zhuang-ABCA", "Consensus-WMB-2025"],
        "conditions": ["normal", "healthy_aging"],
    }
    ctx_wmb_body = "\n".join([
        "# Allen Mouse Whole-Brain Cell Atlas (WMB 2023 + MERFISH + Aging)",
        "",
        "> Comprehensive 4-level mouse whole-brain taxonomy (`CCN20230722`: 34 classes, 338 subclasses, 1,201 supertypes, 5,322 clusters across ~4.06M 10X cells and >8M MERFISH spatial cells), augmented by Consensus WMB (2025) and Aging Mouse WMB (2025)[r1][r2][r3].",
        "",
        "## Spatial Compartments",
        "",
        "- **Isocortex / Hippocampus / Pallium**: [[allen_wmb_it_et_glut]], [[allen_wmb_np_ct_l6b_glut]], [[allen_wmb_dg_imn_glut]], [[allen_wmb_ctx_mge_gaba]], [[allen_wmb_ctx_cge_gaba]][r1][r2].",
        "- **Striatum / Pallidum / Subpallium**: [[allen_wmb_cnu_lge_gaba]], [[allen_wmb_cnu_mge_gaba]], [[allen_wmb_lsx_gaba]][r1][r2].",
        "- **Thalamus / Hypothalamus / Midbrain / Hindbrain / Cerebellum**: [[allen_wmb_th_glut]], [[allen_wmb_hy_glut]], [[allen_wmb_hy_gaba]], [[allen_wmb_mb_dopa]], [[allen_wmb_cb_glut]], [[allen_wmb_cb_gaba]][r1][r2].",
        "- **Brain-Wide Non-Neuronal & Vascular Compartments**: [[allen_wmb_astro_epen]], [[allen_wmb_opc_oligo]], [[allen_wmb_vascular]], [[allen_wmb_immune]], [[allen_wmb_oec]][r1][r2].",
        "",
        "## Cell Roster",
        "",
        "### normal",
        f"- **All 34 WMB Classes**: {wmb_roster_links}[r1][r2].",
        f"- **Canonical Highlighted Subclasses ({len(wmb_subclass_page_ids)})**: {wmb_sub_links}[r1][r2].",
        "",
        "### healthy_aging",
        "- **Aging-sensitive glia & hypothalamic/ependymal subclasses**: `aging_degenes.csv` identifies widespread aging shifts across [[allen_wmb_sub_microglia_nn]], [[allen_wmb_sub_oligo_nn]], [[allen_wmb_sub_ependymal_nn]], and [[allen_wmb_hy_gaba]][r3].",
        "",
        "## Annotation Pitfalls",
        "",
        "- **MERFISH panel sparsity**: 500-gene (AIBS) and 1,122-gene (Zhuang) MERFISH panels omit many 10X-derived markers; always rely on `merfish.markers.combo` and [[merfish_allen_wmb_spatial]] caveats when annotating spatial slices[r2].",
        "- **Taxonomy granularity alignment**: Benchmark labels may report `class`, `subclass`, `supertype`, or `cluster` levels; verify target granularity before penalizing sibling subtypes[r1].",
        "",
        "## References",
        "",
        f"- [r1] {format_ref('yao2023')}",
        f"- [r2] {format_ref('zhang2023')}",
        f"- [r3] {format_ref('jin2025')}",
        "",
        "## Notes",
        "",
        "- Raw official taxonomy and marker tables are archived in `data/raw/AllenBrain/WMB_2023_Mouse_Whole_Brain/`, `Consensus_WMB_Integrated/`, and `Zeng_Aging_Mouse_WMB/`.",
    ]) + "\n"
    (ws / "wiki/contexts/allen_mouse_whole_brain_wmb2023.md").write_text(f"---\n{dump_yaml(ctx_wmb_meta)}\n---\n\n{ctx_wmb_body}", encoding="utf-8")
    created_pages.append("wiki/contexts/allen_mouse_whole_brain_wmb2023.md")

    ctx_whb_meta = {
        "id": "allen_human_whole_brain_whb2023",
        "type": "context",
        "title": "Allen Human Whole-Brain Cell Atlas (WHB Siletti 2023 + SEA-AD + HMBA)",
        "species": "Homo sapiens",
        "tissue": "Whole Brain",
        "uberon_id": "UBERON:0000955",
        "aliases": ["WHB-10Xv3", "CCN202210140", "SEA-AD", "HMBA Basal Ganglia"],
        "conditions": ["normal", "alzheimers_disease"],
    }
    ctx_whb_body = "\n".join([
        "# Allen Human Whole-Brain Cell Atlas (WHB Siletti 2023 + SEA-AD + HMBA)",
        "",
        "> Adult Human Whole-Brain snRNA-seq Atlas (~3.37M nuclei across 106 anatomical dissections, 31 superclusters, 461 clusters, 3,313 subclusters), complemented by SEA-AD Multiregion Alzheimer's taxonomy and HMBA Basal Ganglia cross-species taxonomy[r1][r2].",
        "",
        "## Spatial Compartments",
        "",
        "- **Cerebral Cortex**: [[allen_whb_upper_layer_intratelencephalic]], [[allen_whb_deep_layer_intratelencephalic]], [[allen_whb_deep_layer_corticothalamic_and_6b]], [[allen_whb_deep_layer_near_projecting]], [[allen_whb_mge_interneuron]], [[allen_whb_cge_interneuron]], [[allen_whb_lamp5_lhx6_and_chandelier]][r1][r2].",
        "- **Striatum / Basal Ganglia**: [[allen_whb_medium_spiny_neuron]], [[allen_whb_eccentric_medium_spiny_neuron]][r1].",
        "- **Hippocampus / Amygdala / Thalamus / Cerebellum / Brainstem**: [[allen_whb_hippocampal_ca1_3]], [[allen_whb_hippocampal_ca4]], [[allen_whb_hippocampal_dentate_gyrus]], [[allen_whb_amygdala_excitatory]], [[allen_whb_thalamic_excitatory]], [[allen_whb_cerebellar_inhibitory]], [[allen_whb_splatter]][r1].",
        "- **Glia & Vascular**: [[allen_whb_astrocyte]], [[allen_whb_oligodendrocyte]], [[allen_whb_oligodendrocyte_precursor]], [[allen_whb_microglia]], [[allen_whb_vascular]], [[allen_whb_fibroblast]], [[allen_whb_ependymal]], [[allen_whb_choroid_plexus]][r1].",
        "",
        "## Cell Roster",
        "",
        "### normal",
        f"- **WHB Superclusters ({len(whb_page_ids)})**: {whb_roster_links}[r1].",
        "",
        "### alzheimers_disease",
        "- **SEA-AD Multiregion vulnerability**: Early vulnerability of somatostatin/VIP inhibitory interneurons ([[allen_whb_mge_interneuron]], [[allen_whb_cge_interneuron]]) and upper-layer IT excitatory neurons ([[allen_whb_upper_layer_intratelencephalic]]), alongside reactive [[allen_whb_microglia]] and [[allen_whb_astrocyte]] states[r2].",
        "",
        "## Annotation Pitfalls",
        "",
        "- **Splatter supercluster**: Heterogeneous subcortical/brainstem/hypothalamic neurons (92 clusters) grouped under [[allen_whb_splatter]] require anatomical dissection metadata alongside marker genes for precise identification[r1].",
        "",
        "## References",
        "",
        f"- [r1] {format_ref('siletti2023')}",
        f"- [r2] {format_ref('gabitto2024')}",
        "",
        "## Notes",
        "",
        "- Raw official taxonomy and marker tables are archived in `data/raw/AllenBrain/WHB_2024_Human_Whole_Brain/`, `SEA_AD_Human_Brain/`, and `HMBA_Basal_Ganglia/`.",
    ]) + "\n"
    (ws / "wiki/contexts/allen_human_whole_brain_whb2023.md").write_text(f"---\n{dump_yaml(ctx_whb_meta)}\n---\n\n{ctx_whb_body}", encoding="utf-8")
    created_pages.append("wiki/contexts/allen_human_whole_brain_whb2023.md")

    dev_de = []
    dev_csv = AB_RAW / "Developing_Mouse_Vis_Cortex/de_genes.csv"
    if dev_csv.is_file():
        with dev_csv.open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                sym = (row.get("gene_symbol") or "").strip()
                if sym:
                    dev_de.append(sym)
    ctx_dev_meta = {
        "id": "allen_developing_mouse_visual_cortex",
        "type": "context",
        "title": "Allen Developing Mouse Visual Cortex Taxonomy (2026 Release)",
        "species": "Mus musculus",
        "tissue": "Visual Cortex",
        "uberon_id": "UBERON:0001950",
        "aliases": ["Developing-Mouse-Vis-Cortex-taxonomy"],
        "conditions": ["postnatal_development"],
    }
    ctx_dev_body = "\n".join([
        "# Allen Developing Mouse Visual Cortex Taxonomy (2026 Release)",
        "",
        f"> Allen Brain Cell Atlas developmental mouse visual cortex taxonomy (`20260331` release; 4-level hierarchy `class -> subclass -> cluster -> subcluster` with {len(dev_de)} developmental DE marker genes)[r1].",
        "",
        "## Spatial Compartments",
        "",
        "- **Developing Neocortical Layers (L2/3–L6b)**: [[allen_wmb_sub_l2_3_it_ctx_glut]], [[allen_wmb_sub_l4_5_it_ctx_glut]], [[allen_wmb_sub_l5_it_ctx_glut]], [[allen_wmb_sub_l6_it_ctx_glut]], [[allen_wmb_sub_l5_et_ctx_glut]], [[allen_wmb_sub_l6_ct_ctx_glut]], [[allen_wmb_sub_l6b_ctx_glut]][r1].",
        "- **Developing Interneurons & Glia**: [[allen_wmb_sub_pvalb_gaba]], [[allen_wmb_sub_sst_gaba]], [[allen_wmb_sub_vip_gaba]], [[allen_wmb_sub_lamp5_gaba]], [[allen_wmb_sub_astro_te_nn]], [[allen_wmb_sub_opc_nn]], [[allen_wmb_sub_oligo_nn]][r1].",
        "",
        "## Cell Roster",
        "",
        "### postnatal_development",
        "- **Core Cortical Excitatory & Inhibitory Lineages**: [[allen_wmb_it_et_glut]], [[allen_wmb_np_ct_l6b_glut]], [[allen_wmb_ctx_mge_gaba]], [[allen_wmb_ctx_cge_gaba]], [[allen_wmb_astro_epen]], [[allen_wmb_opc_oligo]][r1].",
        f"- **Developmental DE Panel Sample**: {', '.join(dev_de[:20])} (total {len(dev_de)} genes in `de_genes.csv`)[r1].",
        "",
        "## Annotation Pitfalls",
        "",
        "- **Maturational marker shift**: Early postnatal cortical neurons co-express immature migration/axon-guidance genes before full adult layer-marker segregation[r1].",
        "",
        "## References",
        "",
        f"- [r1] {format_ref('yao2023')}",
        "",
        "## Notes",
        "",
        "- Raw files stored in `data/raw/AllenBrain/Developing_Mouse_Vis_Cortex/`.",
    ]) + "\n"
    (ws / "wiki/contexts/allen_developing_mouse_visual_cortex.md").write_text(f"---\n{dump_yaml(ctx_dev_meta)}\n---\n\n{ctx_dev_body}", encoding="utf-8")
    created_pages.append("wiki/contexts/allen_developing_mouse_visual_cortex.md")

    assay_meta = {
        "id": "merfish_allen_wmb_spatial",
        "type": "assay",
        "title": "MERFISH Whole-Brain Spatial Transcriptomics (Allen AIBS 500-gene & Zhuang 1,122-gene)",
        "modality": "spatial",
        "aliases": ["MERFISH-C57BL6J", "Zhuang-ABCA MERFISH", "Allen ABC MERFISH"],
    }
    assay_body = "\n".join([
        "# MERFISH Whole-Brain Spatial Transcriptomics (Allen AIBS 500-gene & Zhuang 1,122-gene)",
        "",
        "> Single-molecule imaging-based spatial transcriptomics used in the Allen Mouse Whole-Brain Atlas (500-gene AIBS panel and 1,122-gene Zhuang-ABCA panel registered to CCFv3)[r1][r2].",
        "",
        "## Detection Biases",
        "",
        "- **Targeted gene panel**: Captures only 500 (AIBS) or 1,122 (Zhuang-ABCA) pre-selected genes; genome-wide markers absent from the panel cannot be used as negative exclusions[r1][r2].",
        "- **High sensitivity per target**: Single-molecule detection outperforms droplet scRNA-seq for low-abundance GPCRs, ion channels, and neuropeptide receptors included in the panel[r2].",
        "",
        "## QC & Artifact Signals",
        "",
        "- **Segmentation bleed-through**: Dense neuronal somata (e.g., hippocampal CA1/DG, cerebellar granule layer) can produce cytoplasmic transcript spillover across adjacent cell boundaries[r2].",
        "- **Blank barcode control**: Monitor blank-code false-positive rates and minimum transcript count/volume filters per segmented cell[r2].",
        "",
        "## Cross-modal Alignment",
        "",
        "- Align MERFISH cells to 10X WMB reference clusters via shared panel genes (`merfish.markers.combo` in `cl.df_CCN202307220.xlsx`) constrained by CCFv3 anatomical coordinates[r1][r2].",
        "",
        "## References",
        "",
        f"- [r1] {format_ref('yao2023')}",
        f"- [r2] {format_ref('zhang2023')}",
        "",
        "## Notes",
        "",
        "- Official 1,122-gene panel list is archived at `data/raw/AllenBrain/WMB_2023_Mouse_Whole_Brain/zhuang_merfish_gene.csv`.",
    ]) + "\n"
    (ws / "wiki/assays/merfish_allen_wmb_spatial.md").write_text(f"---\n{dump_yaml(assay_meta)}\n---\n\n{assay_body}", encoding="utf-8")
    created_pages.append("wiki/assays/merfish_allen_wmb_spatial.md")

    raw_dir = ws / "raw" / "allen_brain_atlas"
    raw_dir.mkdir(parents=True, exist_ok=True)
    (raw_dir / "manifest.json").write_text(
        json.dumps(
            {
                "source_id": "allen_brain_atlas",
                "created_pages": created_pages,
                "updated_pages": updated_pages,
                "wmb_classes": len(wmb_classes),
                "wmb_subclasses_dedicated": len(wmb_subclass_page_ids),
                "whb_superclusters": len(whb_page_ids),
            },
            indent=2,
            ensure_ascii=False,
        ) + "\n",
        encoding="utf-8",
    )

    for p in sorted((ws / "wiki").rglob("*.md")):
        txt = p.read_text(encoding="utf-8")
        end = txt.find("\n---\n", 4)
        assert end != -1 and isinstance(yaml.safe_load(txt[4:end]), dict), f"YAML error in {p}"

    rebuild_derived_indices(ws)
    subprocess.run(["git", "add", "-A"], cwd=ws, check=True)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ws).returncode != 0:
        subprocess.run(
            ["git", "commit", "-m", f"ingest(CellWiki-wAB): compile Allen Brain WMB/WHB/HMBA/SEA-AD/Dev ({len(created_pages)} created, {len(updated_pages)} updated)"],
            cwd=ws,
            check=True,
        )
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ws, capture_output=True, text=True).stdout.strip()
    stats = _collect_stats(ws)
    (ws / "overview.md").write_text(_overview_content(stats, head), encoding="utf-8")
    (ws / "statistics.md").write_text(_statistics_content(stats, head), encoding="utf-8")
    if (ws / "index.md").is_file():
        _inject_index_stats(ws / "index.md", _stats_block(stats))
    subprocess.run(["git", "add", "-A"], cwd=ws, check=True)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ws).returncode != 0:
        subprocess.run(["git", "commit", "-m", "chore(CellWiki-wAB): refresh overview/statistics after Allen Brain ingest"], cwd=ws, check=True)

    lint = inspect_projection(ws)
    l0 = lint.get("l0_errors") or []
    l1 = lint.get("l1_warnings") or []
    print(f"ALLEN BRAIN INGEST COMPLETE: created={len(created_pages)}, updated={len(updated_pages)}, stats={stats}")
    print(f"FULL-KB LINT: L0={len(l0)}, L1={len(l1)}")
    for e in l0[:10]:
        print("  L0:", e)
    for w in l1[:10]:
        print("  L1:", w)


if __name__ == "__main__":
    main()
