---
id: saendo2_immunomodulatory_ackr1_scar
type: cell_identity
granularity: cell_state
title: Scar-Associated Endothelial Cell, Immunomodulatory Type — CD34+ PLVAP+ ACKR1+ (SAEndo(2); Endo(7), Cirrhosis-Expanded)
aliases: [SAEndo(2), SAEndo2, Endo(7), Scar-associated endothelial cell 2, Immunomodulatory scar-associated endothelial cell, CD34+ PLVAP+ ACKR1+ scar EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [saendo1_profibrogenic_plvap_vwa1_scar, endothelial_ackr1_hev_like, lssec_clec4g_lyve1, mavec_cd34_aqp1]
core_signature:
  rna:
    pos: [ACKR1, CD34, PLVAP, PECAM1]
    lo: [CLEC4M]
    neg: [VWA1, PTPRC]
  protein:
    pos: [CD31, CD34, ACKR1]
---

# Scar-Associated Endothelial Cell, Immunomodulatory Type — CD34+ PLVAP+ ACKR1+ (SAEndo(2); Endo(7), Cirrhosis-Expanded)

> Cirrhosis-expanded, **scar-restricted** endothelium gating `CD34+ PLVAP+ ACKR1+`[r1]. `ACKR1` (DARC) is the most discriminatory marker of this state and mechanistically drives **leucocyte recruitment**; it is the immunomodulatory pole of the two-type scar endothelium resolved in human cirrhosis[r1].

## Contexts

### Homo sapiens · Liver (Cirrhosis / scar-restricted)
- **RNA** (`10x 3' v2 scRNA, CD45− NPC fraction`): +CD34[r1], +PLVAP[r1], +ACKR1[r1], +PECAM1[r1], lo:CLEC4M[r1], -VWA1[r1], -PTPRC[r1]
- **Cluster**: `Endo(7)` in the 21-cluster/10-lineage liver-resident atlas (66,135 cells, 10 livers); annotated **SAEndo(2)**[r1]
- **Abundance**: **expanded in cirrhosis** relative to healthy liver and confined to the scar/fibrotic niche rather than the parenchymal nodules[r1]
- **Marker selection logic**: classical EC markers (`PECAM1`, `CDH5`) are **not discriminative** across endothelial subpopulations in this tissue; the authors split the EC compartment on `CD34, CLEC4M, PLVAP, VWA1, ACKR1, JAG1`[r1]
- **Program**: carries the **immunomodulatory metagene (signature B)**[r1]
- **Protein**: +CD31 (`PECAM1`) pan-endothelial anchor[r1], +CD34[r1], +ACKR1/DARC[r1]
- **Functional validation (flow-based adhesion)**: primary cirrhotic ECs show **↑ PLVAP, ↑ CD34, ↑ ACKR1** and **enhanced leucocyte transmigration**; the transmigration increase is **attenuated by ACKR1 knockdown**[r1]
- **NOTCH-axis substrate**: cirrhotic primary ECs also **↑ JAG1**, feeding the `JAG1/JAG2/DLL4 → NOTCH3` signal onto `PDGFRA+` [[sames_scar_associated_mesenchymal_pdgfra]] — see [[fibrotic_neck_saendo_jag_notch3_axis_dbz]][r1]
- **Spatial co-localisation**: sits in the **ternary scar core** together with [[samphi_scar_associated_macrophage_trem2_cd9]] and [[sames_scar_associated_mesenchymal_pdgfra]] within collagen-positive septae (smFISH/RNAscope + multiplex IF) — see [[fibrotic_niche_three_cell_scar_core]][r1]

### Homo sapiens · Liver (Healthy / control)
- **RNA** (`10x 3' v2 scRNA, CD45− NPC fraction`): the dominant healthy sinusoidal endothelium is the **CD34− CLEC4M+** LSEC pole, which is **reduced** in cirrhotic liver[r1]; the `CD34+ PLVAP+ ACKR1+` SAEndo(2) state is a cirrhosis-associated expansion rather than a homeostatic sinusoidal constituent[r1]
- **Comparator**: homeostatic sinusoidal endothelium is curated as [[lssec_clec4g_lyve1]] (`CLEC4G+ LYVE1+ FCN3+`, `CD34lo`)[r2]

## Distinguishing

- **vs [[saendo1_profibrogenic_plvap_vwa1_scar]]**: both are `CD34+ PLVAP+` scar ECs; SAEndo(1)/`Endo(6)` is discriminated by **VWA1** plus the pro-fibrogenic metagene signature A (`PDGFD, PDGFB, LOX, LOXL2`), whereas SAEndo(2)/`Endo(7)` is discriminated by **ACKR1** plus the immunomodulatory signature B[r1]. Use the `VWA1 ↔ ACKR1` pair, not `CD34`/`PLVAP` (shared).
- **vs [[endothelial_ackr1_hev_like]]**: that page describes an **ACKR1-driven post-capillary venule / HEV-like recruitment state in rectal tumour after total neoadjuvant therapy**, defined with `SELP/SELE/IL33/MADCAM1` and `-CHST4`, with ACKR1+ EC frequency correlating with IFNγ+CD8+ Tem. Here the cirrhosis scar EC state is defined by `CD34+ PLVAP+` in **liver**, with `SELP/SELE/MADCAM1` not reported as the discriminating panel. **`ACKR1+` is shared, the tissue/disease/co-marker panel is not** — do not merge the two.
- **vs [[lssec_clec4g_lyve1]] / [[mavec_cd34_aqp1]]**: LSEC are `CLEC4G+ LYVE1+ FCN3+ CD34lo` (this study's `Endo(1)` = `CD34− CLEC4M+`); MaVEC are `CD34+ PECAM1hi AQP1+ -CLEC4G` and are the HCC tumour-endothelium pole. The scar EC here is cirrhotic-liver specific and comes with neither the sinusoidal `CLEC4G/FCN3` program nor the `AQP1` large-vessel program[r1,r2].
- **vs [[samphi_scar_associated_macrophage_trem2_cd9]]**: macrophage-side scar identity is `+CD163 +TREM2 +CD9`, CD45+; SAEndo(2) is in the **CD45−** sorted NPC fraction and `-PTPRC`[r1].

## Annotation Pitfalls

- **`ACKR1` is also `DARC`** — the flow-adhesion/antibody readouts use DARC; a `DARC+` protein label and `ACKR1+` RNA label are the same marker, not two genes[r1].
- **`CD34`/`PLVAP` are scar-EC family markers, not type markers**: they are shared by SAEndo(1) and SAEndo(2) and are induced in cirrhosis. Gating on `CD34+ PLVAP+` alone will **not** separate the pro-fibrogenic from the immunomodulatory scar EC[r1].
- **Size-factor / dissociation caveat**: the atlas required **<3 h** from patient to droplet encapsulation and used pronase/collagenase B dissociation precisely because longer dissociation shifts endothelial stress programs; `PLVAP` and stress-module reads are sensitive to this (see [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]])[r1].
- **Fraction ≠ tissue abundance**: the atlas sorted CD45+ and CD45− fractions separately and sequenced a parallel PBMC reference; per-liver proportions within the sorted fractions are not directly convertible to whole-tissue abundance, and contaminating blood clusters (1 and 13, excluded by CXCR4-high tissue-residency filter) show that blood endothelium/leucocyte carry-over is a real hazard[r1].
- **Scar-restricted is a topographical claim, not a lineage claim**: SAEndo(2) is absent from the parenchymal nodules; a scar-lined histology is the corroborating evidence (smFISH/multiplex IF), not a separate lineage[r1].

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., ... & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. 10.1038/s41586-019-1631-3 | year: 2019 | if: 50.5 | weight: 47
- [r2] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- Child state of [[endothelial_cell]] (`parent: endothelial_cell`); sibling of [[saendo1_profibrogenic_plvap_vwa1_scar]].
- Source atlas: [[human_cirrhotic_liver_cd45_npc_ramachandran2019]]; assay workflow: [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]].
- Mechanism pages: [[fibrotic_neck_saendo_jag_notch3_axis_dbz]] (JAG1 → NOTCH3 on SAMes), [[fibrotic_niche_three_cell_scar_core]] (ternary scar co-localisation).
- **Cross-reference caution (logged)**: the `ACKR1+` recruitment motif is claimed independently in a rectal-cancer TNT setting on [[endothelial_ackr1_hev_like]]. Both statements are retained; the co-marker panels differ (`SELP/SELE/IL33/MADCAM1` vs `CD34/PLVAP`). See `contradictions.md`.
- **Open question**: whether SAEndo(1) and SAEndo(2) are two stable scar EC states or a single continuously activating scar endothelium resolved by a `VWA1 ↔ ACKR1` gradient; the paper reports discrete clusters (`Endo(6)`/`Endo(7)`) without a pseudotime result for the EC compartment[r1].