---
id: gd_t_cell_liver_tbx21_fcgr3a_nkg7
type: cell_identity
granularity: cell_type
title: Hepatic Unconventional γδ T Cell — TRDC+ TRGC1+ TBX21 (T-bet)+ FCGR3A (CD16)+ KLRB1+ NKG7+ GNLY+ GZMB+ PRF1+ (MacParland cluster 9)
aliases: [MacParland cluster 9, cluster 9 T cell, hepatic gamma-delta T cell, liver γδ T cell, TRDC+ TRGC1+ T cell, CD16+ gamma-delta T cell, innate-like γδ T cell]
cl_id: CL:0000798
parent: t_cell
confused_with: [gd_t_proliferating_stmn1_phosphoantigen_reactive, cd8_t_trm_like_cd69_s1pr1_neg_klrb1_mait_nested, nk_like_lymphocyte_cd16neg_cd49a_neg_eomes_gzmk_xcl1, nk_cell]
core_signature:
  rna:
    pos: [TRDC, TRGC1, TBX21, FCGR3A, KLRB1, NKG7, GNLY, GZMB, PRF1, FGFBP2]
    neg: [TRAC, MKI67]
  protein:
    pos: [CD3, CD16]
---

# Hepatic Unconventional γδ T Cell (TRDC+ TRGC1+ TBX21+ FCGR3A+)

> `CD3D+` unconventional T cell of the human liver expressing **γδ TCR chains** (`TRDC`, `TRGC1`) and combining an **NK-type cytotoxic/Fc-receptor module** (`FCGR3A (CD16)`, `NKG7`, `GNLY`, `GZMB`, `PRF1`, `KLRF1`, `KLRD1`) with the T-box transcription factor `TBX21 (T-bet)`[r1]. An **innate-like, cytolytic γδ state**, distinct from the αβ CD8 cluster ([[cd8_t_trm_like_cd69_s1pr1_neg_klrb1_mait_nested]]) and from the CD16-negative NK-like lymphocyte of the same dataset ([[nk_like_lymphocyte_cd16neg_cd49a_neg_eomes_gzmk_xcl1]])[r1].

## Contexts

### Homo sapiens · Liver (NDD grafts, total liver homogenate)
- **RNA** (`10x 3' v2 scRNA`, 5 neurologically-deceased donors, 8,444 cells, 20 clusters): +TRDC[r1], +TRGC1[r1], +TBX21[r1], +FCGR3A[r1], +KLRB1[r1], +NKG7[r1], +GNLY[r1], +GZMB[r1], +PRF1[r1], +FGFBP2[r1]
- **Extended marker set**: +KLRD1 (CD94)[r1], +KLRF1[r1], +CST7[r1], +CTSW[r1], +S100B[r1], +HOPX[r1], +SPON2[r1], +IFITM1[r1], +GZMA[r1], +CD247[r1], +CLIC3[r1], +CD7[r1], +ADGRG1[r1], +CCL5[r1], +PTGDS[r1]
- **CD3/TCR side**: +CD3D[r1], γδ chains `+TRDC +TRGC1` — i.e. a **T cell**, not an NK cell, despite the NK-type effector module[r1]
- **Innate-like cytolytic profile**: `GNLY`/`PRF1`/`NKG7`/`KLRF1`/`KLRD1`/`FGFBP2` together with the NK-type Fc receptor `FCGR3A (CD16)` and `TBX21 (T-bet)` — the definition of an innate-like cytotoxic γδ state[r1]
- **`KLRB1 (CD161)+`** — an innate-T/NK-associated C-type lectin shared with the CD8 TRM-like cluster (52% `KLRB1+` there) and with MAIT; not a separator on its own[r1]
- **Sub-clustering (partial resolution only)**: T/NK sub-clustering of clusters 2 / 8 / 9 / 18 yielded **9 populations** of conventional/unconventional T and NK-like cells (Supp Data 6, Supp Fig 19) — the dataset's surface resolution stops short of a definitive liver γδ/NK taxonomy[r1]
- **No TCR clonotyping**: 10x 3′ v2 has **no V(D)J profiling**, so γδ repertoire structure (and the δ-chain pairing implied by `TRDC`/`TRGC1`) is not resolvable here[r1]
- **Abundance caveat**: cluster sizes are **not** in-situ frequencies; the **spatial distribution of tissue-resident immune cells was NOT IHC-confirmed** in this study[r1]
- **Donor state**: neurologically-deceased-donor grafts are mildly inflamed (brain death) — relevant to the `GNLY`/`GZMB`/`IFNG`-class effector readout[r1]

## Distinguishing

- **vs [[cd8_t_trm_like_cd69_s1pr1_neg_klrb1_mait_nested]] (cluster 2, αβ CD8 TRM-like)**: cluster 2 is `TRAC+ TRBC1/2+`, `CD8A+`, `GZMK`-dominant with `+CD69` and a residency (not cytotoxic) readout; cluster 9 is `TRDC+ TRGC1+` with `GNLY/GZMB/PRF1/FGFBP2` and `+FCGR3A`[r1]
- **vs [[nk_like_lymphocyte_cd16neg_cd49a_neg_eomes_gzmk_xcl1]] (cluster 8)**: cluster 8 is **`FCGR3A (CD16)`-negative** and **`ITGA1 (CD49a)`-negative**, `EOMES+`, `GZMK+`, `XCL1/XCL2+`, `NCR1-low`, `NCAM1-low`; this cluster is `FCGR3A+`, `TBX21+`, `GNLY+`, `PRF1+`. The reciprocal `FCGR3A`/`EOMES` vs `TBX21` polarity is the cleanest split between the two cytotoxic lymphoid clusters of this atlas[r1]
- **vs [[nk_cell]] (lineage identity)**: NK cells are `-CD3D/-CD3E/-TRAC`; this cluster is `CD3D+` with T-cell receptor chains. `NKG7`/`GNLY`/`KLRF1` positivity does **not** make it an NK cell[r1]
- **vs [[gd_t_proliferating_stmn1_phosphoantigen_reactive]] (cluster 18)**: cluster 18 is the **proliferating** γδ state — 79% G2/M, `STMN1`-highest, `MKI67+ TOP2A+ CCNB1+`, CD4-lo/CD8-lo, `TRDC+`, with a signature shared with peripheral-blood **phosphoantigen-reactive** γδ cells; this cluster 9 is non-cycling (`MKI67`-negative) and cytolytic[r1]
- **`Vδ1` vs `Vδ2` cannot be called here**: no V(D)J data; "γδ T cell" is the maximal defensible claim[r1]

## Annotation Pitfalls

- **`CD3D+` is what separates this from NK**: in droplet liver data `CD3D`/`TRAC` dropout is real; do **not** demote a `CD3D`-dropout cell carrying `TRDC`+`FCGR3A`+`GNLY` to NK without checking the cluster context[r1]
- **`TRDC`/`TRGC1` as a γδ gate requires co-checking the αβ chains**: `TRDC` transcripts can appear at low level from ambient signal in sorted-poor droplet data; the αβ clusters of this dataset are `TRAC+ TRBC1/2+` and `TRDC`-negative, which is what makes the γδ call defensible here[r1]
- **No V(D)J → no subset taxonomy**: Vδ1/Vδ2 (and thus the phosphoantigen-reactive vs tissue-associated split) cannot be assigned. Any downstream claim about γδ subsets must come from TCR-sequenced cohorts[r1]
- **`FCGR3A (CD16)` is not NK-restricted**: it is expressed by this γδ population as well as by cytotoxic NK cells; use `CD3D`/`TRDC` on top of it[r1]
- **Donor inflammation**: brain-dead donors are mildly inflamed; effector molecules (`GNLY`, `GZMB`, `IFNG`, `FGFBP2`) may be elevated by donor state[r1]
- **The 9-population sub-clustering is the paper's own resolution ceiling** — do not treat "cluster 9" as a settled liver γδ identity; the authors explicitly report the T/NK surface resolution as insufficient for a definitive taxonomy[r1]
- **No in-situ confirmation**: no IHC for γδ markers (`TRDC`, `FCGR3A`, `TBX21`) was performed in this study[r1]

## References

- [r1] MacParland, S. A., Liu, J. C., Ma, X.-Z., Innes, B. T., Bartczak, A. M., Gage, B. K., ... & McGilvray, I. D. (2018). Single cell RNA sequencing of human liver reveals distinct intrahepatic macrophage populations. Nature Communications, 9, 4383. 10.1038/s41467-018-06318-7 | year: 2018 | if: 14.7 | weight: 10.7

## Notes

- **Dataset**: 5 neurologically-deceased-donor livers (caudate lobe, segment 1), in-situ HTK flush, unsorted total liver homogenate, 10x Genomics 3′ v2 (no V(D)J); 8,444 cells / 20 clusters. Context page: [[macparland2018_human_liver_scrna_atlas]] (pending)
- **Parent**: [[t_cell]] — T-cell lineage anchor (`CL:0000798` is the γδ T cell ontology term carried in frontmatter)
- **Child state**: [[gd_t_proliferating_stmn1_phosphoantigen_reactive]] — the dividing γδ state (cluster 18) hangs off this page as its parent
- **Sibling lymphoid clusters of the same atlas**: [[cd8_t_trm_like_cd69_s1pr1_neg_klrb1_mait_nested]] (2), [[nk_like_lymphocyte_cd16neg_cd49a_neg_eomes_gzmk_xcl1]] (8), [[gd_t_proliferating_stmn1_phosphoantigen_reactive]] (18)
- **What would resolve it**: paired TCR-seq (5′ + V(D)J) to separate Vδ1/Vδ2 and phosphoantigen-reactive from tissue-associated γδ cells, plus multiplex in-situ for `TRDC`/`FCGR3A`/`TBX21` on human liver sections[r1]