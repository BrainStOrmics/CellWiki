---
id: cd8_t_trm_like_cd69_s1pr1_neg_klrb1_mait_nested
type: cell_identity
granularity: cell_state
title: Putative Liver Tissue-Resident Memory CD8+ αβ T Cell — CD69+ CD8A+ GZMK+ CCL5+ IL7R+; S1PR1/CD38/IL2RA NOT Enriched, 52% KLRB1+ (MAIT Nested) (MacParland cluster 2)
aliases: [MacParland cluster 2, cluster 2 T cell, liver CD8 TRM-like T cell, hepatic CD69+ CD8 T cell, liver tissue-resident memory CD8 T cell, CD69+ GZMK+ CD8 T cell]
cl_id: CL:0000905
parent: cd8_t_trm_znf683
confused_with: [cd8_t_mait_klrb1, cd8_t_cell, gd_t_cell_liver_tbx21_fcgr3a_nkg7, nk_like_lymphocyte_cd16neg_cd49a_neg_eomes_gzmk_xcl1]
core_signature:
  rna:
    pos: [CD69, CD8A, GZMK, CCL5, IL7R, CD2, GZMA]
    lo: [S1PR1, CD38, IL2RA]
    neg: [MKI67, TRDC]
  protein:
    pos: [CD8, CD3, CD69]
---

# Putative Liver Tissue-Resident Memory CD8+ αβ T Cell (CD69+, S1PR1/CD38/IL2RA NOT enriched)

> The **predominant T-cell population** of the human liver in this atlas: `CD8A+ CD3D/E+ CD69+ GZMK+ CCL5+ IL7R+`[r1]. The residency reading rests on the **absence** of an activation/egress program — `S1PR1`, `CD38` and `IL2RA (CD25)` are **not** enriched, which argues against a "newly activated non-memory" state; `CD69` antagonises `S1PR1`, licensing retention[r1]. **52% of the cluster is `KLRB1 (CD161)+`**, indicating that **MAIT cells are nested inside** and cannot be separated without TCR clonotyping (the platform has no V(D)J)[r1].

## Contexts

### Homo sapiens · Liver (NDD grafts, total liver homogenate)
- **RNA** (`10x 3' v2 scRNA`, 5 neurologically-deceased donors, 8,444 cells, 20 clusters): +CD2[r1], +CD3D[r1], +CD3E[r1], +TRAC[r1], +TRBC1[r1], +TRBC2[r1], +CD8A[r1], +CD69[r1], +CD52[r1], +CCL5[r1], +CCL4L2[r1], +GZMK[r1], +GZMA[r1], +PYHIN1[r1], +JUNB[r1], +DUSP2[r1], +IFNG[r1], +LTB[r1], +IL32[r1], +IL7R[r1]
- **Negative polarity (the residency argument)**: `s1pr1` **not enriched**, `cd38` **not enriched**, `il2ra (cd25)` **not enriched** — the stated basis for not calling this a newly-activated non-memory T cell[r1]
- **Retention mechanism**: `+CD69` antagonises `S1PR1`, licensing tissue retention in contrast to recirculating naive/central-memory cells[r1]
- **MAIT nesting (52% `KLRB1+`)**: half the cluster is `KLRB1 (CD161)+`, so semi-invariant `TRAV1-2/TRAJ` MAIT cells are **inside** this cluster[r1]. Splitting them requires TCR clonotyping, which **10x 3′ v2 does not provide** — see [[cd8_t_mait_klrb1]][r1]
- **Sub-clustering (partial resolution only)**: T/NK sub-clustering of clusters 2 / 8 / 9 / 18 yielded **9 populations** of conventional and unconventional T and NK-like cells (Supp Data 6, Supp Fig 19) — i.e. the surface resolution of this dataset stops short of a definitive liver T/NK taxonomy[r1]
- **Activation/effector genes present**: `+IFNG`, `+GZMA`, `+CCL5`, `+CCL4L2`, `+PYHIN1`, `+DUSP2`, `+JUNB` — an effector-poised but not exhaustion-programmed profile (no `PDCD1`/`LAYN`/`CXCL13` exhaustion axis reported)[r1]
- **Abundance caveat**: cluster sizes are **not** in-situ frequencies; the **spatial distribution of tissue-resident immune cells (T, NK, B, plasma) was NOT IHC-confirmed** in this study[r1]
- **Donor state**: neurologically-deceased-donor grafts are mildly inflamed (brain death) — relevant to the `IFNG`/`GZMA`/activation-gene readout[r1]

## Distinguishing

- **vs [[cd8_t_mait_klrb1]] (MAIT)**: MAIT is the `KLRB1+` innate-like, MR1-restricted lineage nested *within* this cluster (52% of cells)[r1]. Without TCR information, `KLRB1` is **not** a separator — it is reported as a fraction, not as a gate. Do not split this cluster into a "MAIT" and a "TRM" population from this dataset's surface markers alone[r1]
- **vs [[cd8_t_cell]] / naive-central-memory**: this cluster carries `+CD69`, `+GZMK`, `+CCL5` and **lacks S1PR1 enrichment**; the naive/Tcm signature (`TCF7`, `CCR7`-dominated, `S1PR1+`) is not the readout reported here[r1]
- **vs [[cd8_t_trm_znf683]] (parent identity, tumour-lung Trm)**: that identity is built on `+ZNF683 (Hobit) +CXCR6 +ITGAE (CD103) +ITGA1` with `lo:TCF7`. **MacParland 2018 does not report `ZNF683`, `CXCR6` or `ITGAE` for cluster 2** — its residency argument is *negative* (`S1PR1/CD38/IL2RA` not enriched) plus `+CD69`[r1]. Hence the qualifier **"putative"** and **"TRM-like"**: the two residency definitions are not the same evidence type, and `ZNF683` cannot be presumed here[r1]
- **vs [[gd_t_cell_liver_tbx21_fcgr3a_nkg7]] (cluster 9, γδ T)**: cluster 9 is `TRDC+ TRGC1+` with NK-type `FCGR3A (CD16)`, `NKG7`, `GNLY`, `PRF1`, `FGFBP2`; this cluster is αβ (`TRAC+ TRBC1/2+`, `TRDC`-negative) with a `GZMK`-dominant, non-`GNLY` profile[r1]
- **vs [[nk_like_lymphocyte_cd16neg_cd49a_neg_eomes_gzmk_xcl1]] (cluster 8)**: cluster 8 is CD3-negative NK-like with `EOMES`, `XCL1/XCL2`, `NCR1-low`, `NCAM1-low`; this cluster is `CD3D/E+ TRAC+` T cell. The shared `GZMK`/`CCL5`/`NKG7`-type cytotoxic module is why the T/NK sub-clustering was needed at all[r1]
- **vs [[cd8_t_exhausted_layn]] / [[cd8_t_precursor_exhausted_texp]]**: no exhaustion program (`PDCD1`, `HAVCR2`, `LAYN`, `CXCL13`) is reported for this cluster[r1]

## Annotation Pitfalls

- **"TRM" is an inference, not a validated identity**: it rests on (i) `+CD69` and (ii) the *absence* of `S1PR1`/`CD38`/`IL2RA` enrichment. This does **not** verify residency in situ — the study performed **no IHC** for this population, and no `ZNF683`/`CXCR6`/`ITGAE` panel was reported[r1]
- **`CD69` is not a residency-specific marker**: activated tissue-infiltrating T cells can express `CD69` without being resident; require a transcription-factor/chemokine-receptor axis (as in [[cd8_t_trm_znf683]]) for a positive claim[r1]
- **MAIT contamination of any "liver CD8 TRM" marker set**: with 52% `KLRB1+`, any marker shared with MAIT will appear in a subset of this cluster; conversely, MAIT-specific markers will show partial-cluster signal. Treat marker means from this cluster as **mixtures**[r1]
- **Platform ceiling (TCR deficiency)**: 10x 3′ v2 has **no V(D)J** — MAIT-vs-αβ TRM resolution is platform-determined, not a biological claim; genome-wide 5′ + TCR-seq is the fix[r1]
- **Activation-gene readout in a brain-death donor**: `IFNG`/`GZMA`/`DUSP2`/`JUNB` positivity is compatible with donor inflammation; do not read it as a tumour/autoimmune state[r1]
- **`IL7R+` here is not naive-ness**: `IL7R (CD127)` is expressed, which in a blood-gating framework would argue for naive/central memory. In this cluster `IL7R` co-occurs with `+CD69` and `+GZMK`, i.e. the liver residency readout overrides the blood-derived `IL7R+/CCR7+` naive heuristic[r1]

## References

- [r1] MacParland, S. A., Liu, J. C., Ma, X.-Z., Innes, B. T., Bartczak, A. M., Gage, B. K., ... & McGilvray, I. D. (2018). Single cell RNA sequencing of human liver reveals distinct intrahepatic macrophage populations. Nature Communications, 9, 4383. 10.1038/s41467-018-06318-7 | year: 2018 | if: 14.7 | weight: 10.7

## Notes

- **Dataset**: 5 neurologically-deceased-donor livers (caudate lobe, segment 1), in-situ HTK flush, unsorted total liver homogenate, 10x Genomics 3′ v2 (no V(D)J); 8,444 cells / 20 clusters; QC ≥1,500 UMI, hepatocyte-tolerant ≤50% mitochondrial cutoff. Context page: [[macparland2018_human_liver_scrna_atlas]] (pending)
- **Parent**: [[cd8_t_trm_znf683]] — the tissue-resident memory CD8+ T cell identity; this page is the **liver** population as annotated by MacParland 2018, and is kept as a distinct page precisely because its residency evidence is *negative-marker-based* rather than `ZNF683`-based[r1]
- **MAIT-nesting is the defining annotation caveat**: 52% `KLRB1+`; the 9 sub-populations of clusters 2/8/9/18 (Supp Data 6, Supp Fig 19) are the paper's own acknowledgement of that ceiling[r1]
- **Sibling lymphoid clusters of the same atlas**: [[gd_t_cell_liver_tbx21_fcgr3a_nkg7]] (9), [[gd_t_proliferating_stmn1_phosphoantigen_reactive]] (18), [[nk_like_lymphocyte_cd16neg_cd49a_neg_eomes_gzmk_xcl1]] (8)
- **Cross-paper note**: the `KLRB1+` (CD161-high, IL-7R+, TCF7-high) MAIT signature of other atlases ([[cd8_t_mait_klrb1]]) is the correct node for MAIT annotation; this page should not be used as a MAIT proxy[r1]