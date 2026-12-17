---
id: intestinal_paneth_cell
type: cell_identity
granularity: cell_type
title: Intestinal Paneth Cell
aliases: [Paneth cell, Crypt-base secretory cell, Paneth-1, Paneth-2, Lyz1+ Paneth cell, Mptx2+ Paneth]
cl_id: CL:0000150
parent: epithelial_cell
confused_with: [intestinal_goblet_cell, intestinal_stem_cell_lgr5, intestinal_enterocyte]
core_signature:
  rna:
    pos: [Mptx2, Lyz1, Defa, Mptx1, Klf15]
    neg: [Muc2, Fabp1, Lgr5]
  protein:
    pos: [LYZ1]
---

# Intestinal Paneth Cell

> Crypt-base, antimicrobial-secreting cell of the small intestine; two **regionally distinct subsets** (`Paneth-1` ileum-enriched, `Paneth-2` duodenum/jejunum-enriched) plus the novel mucosal pentraxin `Mptx2`.

## Contexts

### Mus musculus · Small intestine (normal)
- **RNA** (`10x 3' droplet`): `+Lyz1`, `+Defa` (α-defensin panel), `+Mptx2`, `+Mptx1`, `+Klf15`; `-Muc2`, `-Fabp1`, `-Lgr5`[r1].
- **RNA** (`SMART-Seq2`, CD24a⁺ full-length): `Mptx1` validated at FDR < 0.001; distinct α-defensin (`Defa`) panels per subset[r1].
- **Spatial** (`smFISH`): `Mptx2` co-localises with `Lyz1` at the **crypt base**; `Mptx2` shows **no regional specificity**[r1].
- **RNA** (`10x 3' droplet`, large-cell-enriched sort): two subsets resolved — **Paneth-1** markers enriched in ileum (**11/11** markers, FDR < 0.05), **Paneth-2** markers enriched in duodenum/jejunum (**7/10**, FDR < 0.05)[r1].
- **Assay note** (`FACS`): Paneth cells are under-recovered in standard dissociation but reach **13.9%** (1,449/10,396) in the large-cell-enriched SSC/FSC + CD24⁺/c-Kit⁺ sort — see [[intestinal_large_cell_enriched_epithelial_sort]][r1].

### Mus musculus · Small intestine (*Salmonella enterica* SL1344, 48 h)
- **RNA** (`10x 3' droplet`): `+Mptx2` and the Paneth antimicrobial program induced; component of the pan-epithelial `Reg3b`/`Reg3g` response (see [[salmonella_pan_epithelial_reg_antimicrobial_induction]])[r1].
- **Composition** (`Wald test on per-mouse frequencies`): Paneth cells **expand 1.1% → 2.3%** (FDR < 0.01), confirmed in a 2,029-cell large-cell-sorted set (n = 4 mice)[r1].

### Mus musculus · Small intestine (*Heligmosomoides polygyrus*, day 3 / day 10)
- **RNA**: no Paneth-specific anti-parasitic program comparable to the goblet `Retnlb`/`Wars`/`Pnlipr2` module was reported[r1].

### Homo sapiens · Small intestine and Colon (normal, 8-region atlas)
- **Taxonomy** (`10x Multiome snRNA + CODEX 54-marker`): Paneth cells are resolved as one of the 16 epithelial types, but are **small-intestine-only** — the Paneth cluster is present in duodenum / jejunum / ileum and **absent from all four colonic regions** (ascending, transverse, descending, sigmoid)[r2]. See [[hickey2023_human_intestine_singlecell_atlas]].
- **RNA** (`snRNA-seq`): `+LYZ`, `+DEFA5` (α-defensin) define the human cluster; note that the human orthologue panel is a **single `DEFA5`** readout rather than the mouse multi-gene `Defa` family used in [r1][r2].
- **Spatial** (`CODEX`, 2.7 M cells): Paneth-cell **microenvironment** computed by concentric-radius neighbourhood analysis is enriched for **neuroendocrine cells, interstitial cells of Cajal (ICC), and CD4+ / CD8+ T cells** — i.e. the Paneth niche is not purely epithelial[r2].
- **Spatial** (`CODEX`, crypt compartment): `DEFA5` signal **co-localises with CD8+ and CD4+ T cells in the crypt**, matching the concentric-radius enrichment[r2].
- **Niche** (`multicellular neighbourhoods`): the Paneth neighbourhood is **spatially linked to the Adaptive-Immune-Enriched community** at the **crypt base** near the **muscularis mucosa**; that community is **ileum > colon** in abundance[r2]. See [[hickey2023_intestine_community_zonation_hierarchy]].
- **Regional composition** (`per-region proportions`): along the small-bowel → colon axis Paneth cells go from present to **absent**, in contrast with [[intestinal_goblet_cell]] (↑ colon) and CD66+ enterocytes (↑ colon)[r2].

## Distinguishing

- **vs [[intestinal_goblet_cell]]**: goblet are `+Muc2`, `+Klf4`, `+Retnlb`, `-Lyz1`, `-Defa`[r1].
- **vs [[intestinal_stem_cell_lgr5]]**: both are crypt-base; ISCs are `Lgr5`-hi, `Ascl2+`, `Olfm4+` and `-Lyz1`, `-Defa`[r1].
- **vs [[intestinal_enterocyte]]**: enterocytes are villus-localized, `+Alpi`, `+Fabp1`, `+Krt20`.
- **Subset discrimination**: `Paneth-1` vs `Paneth-2` requires **region-aware** comparison (ileum vs duodenum/jejunum) — do not call subsets without regional metadata.
- **vs human colonic "Paneth-like" claims**: in the human 8-region atlas Paneth cells are **small-intestine-restricted** (`DEFA5+` cluster absent from colon)[r2]; a colon sample annotated as Paneth should be treated as a mis-call or a `MUC2+`/`REG4+` deep-crypt secretory cell, and re-checked against [[intestinal_goblet_cell]][r2].
- **Species caveat for marker reuse**: mouse `Defa` panels[r1] and human `DEFA5`[r2] are **not interchangeable gene sets**; mouse-specific pentraxins (`Mptx1`/`Mptx2`)[r1] have no established human counterpart in this atlas.
- **Niche vs intrinsic identity**: the Paneth–T-cell/neuroendocrine/ICC proximity is a **spatial association** (concentric-radius enrichment on CODEX)[r2], not evidence of a Paneth-intrinsic immune program.

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Hervieu, A., Denefel, K., Avraham-Davidi, I., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46
- [r2] Hickey, J. W., Becker, W. R., Nevins, S. A., Ginsburg, A., Newman, J. E., Greene, C. S., ... & Neumann, E. K. (2023). Organization of the human intestine at single-cell resolution. Nature, 619(7970), 572-584. 10.1038/s41586-023-05915-x | year: 2023 | if: 50.5 | weight: 49

## Notes

- **Recovery bias is the dominant caveat**: 3.6% in standard dissociation vs **13.9%** (1,449/10,396) in the large-cell-enriched sort — Paneth proportion claims must state which protocol produced them ([[intestinal_large_cell_enriched_epithelial_sort]]).
- **Novel marker**: `Mptx2` (mucosal pentraxin) smFISH-validated at the crypt base co-localising with `Lyz1`; `Mptx1` supported by full-length data (FDR < 0.001). Both are **not** region-specific, unlike the subset marker panels.
- Paneth-1/Paneth-2 enrichment counts (11/11 ileum; 7/10 duodenum/jejunum; FDR < 0.05) come from the regional arm with **n = 2 mice per segment** — treat as provisional.
- The Paneth expansion under *Salmonella* (1.1% → 2.3%) is the **opposite direction** from stem attrition (20.7% → 6.4%) in the same experiment.
- **Human vs mouse marker asymmetry** [r2]: the human atlas reads out Paneth cells with `LYZ` + `DEFA5` only, whereas [r1] used a multi-gene mouse `Defa` panel plus `Mptx1`/`Mptx2`. Do **not** transfer the `Paneth-1`/`Paneth-2` subset scheme to human data — the human paper resolved a single Paneth type among its 16 epithelial types.
- **Paneth absence in colon is a real biological claim in [r2], not a detection failure**: the cluster is absent across all 8 regions' epithelial annotations, while neighbouring rare SI types (CD57+ enterocytes in duodenum) are still detected. CODEX's 54-marker panel limits rare-cell resolution, so a very rare colonic Paneth-like population below CODEX sensitivity cannot be formally excluded — flag this caveat when citing.
- **Niche evidence tier** [r2]: Paneth–(neuroendocrine / ICC / CD4+ / CD8+ T) enrichment comes from **CODEX concentric-radius neighbourhood statistics** plus `DEFA5` co-localisation; it is associative and **not** validated by spatial-transcriptomic L–R colocalisation (Molecular Cartography in that paper validated 9/58 L–R pairs, none Paneth-anchored).
- **Adaptive-Immune-Enriched community** [r2]: ileum > colon abundance, crypt-base, muscularis-mucosa-adjacent, and linked to the Paneth neighbourhood — see [[hickey2023_intestine_community_zonation_hierarchy]]; Paneth neighbourhoods thus anchor the crypt-base end of the lumen-ward zonation hierarchy.
- **Sampling caveat** [r2]: typically **one sample per region per donor** (n = 9 donors), and almost all small-intestine Paneth estimates derive from a small number of donors — do not treat regional Paneth frequency differences as robust population estimates.