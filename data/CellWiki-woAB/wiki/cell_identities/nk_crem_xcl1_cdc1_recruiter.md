---
id: nk_crem_xcl1_cdc1_recruiter
type: cell_identity
granularity: cell_state
title: CREM+ NK Cell Subset (c5-CREM; XCL1/XCL2-high cDC1-recruiting; abundant in UCEC/BCC/ESCA)
aliases: [c5-CREM, CREM+ NK, XCL1+ XCL2+ NK, cDC1-recruiting NK, NK-c5-CREM]
cl_id: CL:0000623
parent: nk_cd56bright_cd16low
confused_with: [nk_cd56bright_cd16low, nk_nfkbia_inflammatory, lamp3_dendritic_cell, rgs1_tissue_infiltrating_nk_marker]
core_signature:
  rna:
    pos: [CREM, XCL1, XCL2, NCAM1, GZMK, KLRF1]
    lo: [FCGR3A, FGFBP2]
    neg: [CD3D, CD3E, CD3G]
---

# CREM+ NK Cell Subset (c5-CREM; XCL1/XCL2-high cDC1-recruiting; abundant in UCEC/BCC/ESCA)

> A **CD56^bright CD16^lo** NK subset defined by `CREM` with `XCL1`/`XCL2`-high chemokine output — the NK arm that recruits cDC1 — and the subset that **defines a cancer-type cluster** (uterine corpus endometrial carcinoma, basal cell carcinoma, esophageal cancer) in the pan-cancer NK atlas[r1].

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent non-tumor / blood)
- **RNA** (`10x 5' v3 scRNA`, 160,011 NK cells, 716 patients, 24 cancer types, 1,223 samples + 60 healthy donors; BBKNN-integrated, two-round Leiden): +CREM[r1], +XCL1[r1], +XCL2[r1], +NCAM1[r1], +GZMK[r1], +KLRF1[r1], lo:FCGR3A[r1], lo:FGFBP2[r1], -CD3D[r1], -CD3E[r1], -CD3G[r1]
- **Cluster label**: `c5-CREM`, one of the five subsets of the **CD56^bright CD16^lo (NCAM1^hi FCGR3A^lo)** compartment ([[nk_cd56bright_cd16low]]) — the cytokine/immunoregulatory NK arm; **`GZMK` is exclusive to this compartment** (the `GZMA`/`GZMB`/`GZMH`/`PRF1` module dominates the dim compartment)[r1]
- **Cancer-type cluster**: uterine corpus endometrial carcinoma (UCEC), basal cell carcinoma (BCC) and esophageal cancer (ESCA) form a cluster defined by **abundant `c5-CREM` and minimal `c4-IL-7R`** (hierarchical clustering of cancer types by subset proportions)[r1]
- **cDC1 recruitment function**: `XCL1`/`XCL2` are the chemokine ligands for `XCR1` on cDC1; the CD56^bright subsets `c2-IL-7R-RGS1^lo` and `c4-IL-7R` also carry `XCL1`/`XCL2`, so the cDC1-recruiting capacity is a compartment-level feature in which this subset is the `CREM`-anchored member[r1]
- **Reduced in tumors**: `c5-CREM` shows **reduced `XCL1`/`XCL2` in tumors of most cancers**, implying attenuated cDC1 recruitment — the tumor-vs-adjacent functional shift reported for the CD56^bright cytokine arm[r1]
- **Receptor setting**: `KLRC1` (NKG2A) is higher in the CD56^bright CD16^lo compartment than in the CD56^dim CD16^hi compartment[r1]
- **IL-18 axis is not this subset's anchor**: `IL18` plus `IL18R1` co-expression (a putative autocrine IL-18 loop) is reported for the CD56^bright `c2-IL-7R-RGS1^lo` and `c4-IL-7R` subsets; NK precursors are `KIT^hi IL7R^hi` (c4-IL-7R tumor-enriched; c2-IL-7R-RGS1^lo blood-enriched)[r1]
- **Adjacent DC support axis**: LAMP3⁺ DCs (mregDC) are the strongest CellPhoneDB interactors of NK cells via predicted `IL-15`–`IL-15R` and `NECTIN2`–`TIGIT` axes, with tumor-infiltrating LAMP3⁺ DCs expressing less `IL15` than adjacent-tissue counterparts (see [[lamp3_dc_il15_nectin2_nk_support_axis]])[r1]
- **Cohort**: [[pan_cancer_nk_atlas_tang2023]] (portal: pan-nk.cancer-pku.cn)[r1]

## Distinguishing

- **vs [[nk_cd56bright_cd16low]] (parent compartment level)**: the compartment gate is `NCAM1^hi FCGR3A^lo` with `GZMK` dominance and higher `KLRC1`; this page adds `CREM` and the `XCL1`/`XCL2` chemokine program plus the UCEC/BCC/ESCA cluster association[r1].
- **vs the other CD56^bright subsets (`c2-IL-7R-RGS1^lo`, `c4-IL-7R`, `c3-CCL3`, `c1-GZMH`)**: these share `XCL1`/`XCL2` (c2, c4) or the CC-chemokine arm (c3-CCL3, whose `CCL3`/`CCL4` output is reduced in tumors); `c5-CREM` is separated by `CREM` and is the subset contributing to the UCEB/BCC/ESCA cancer-type cluster[r1].
- **vs [[nk_nfkbia_inflammatory]]**: the inflammatory subset is `NFKBIA`+`CCL3`/`CCL4`/`CCL4L2`-high in the **CD56^dim CD16^hi** compartment; this page is `NCAM1^hi FCGR3A^lo`, `GZMK`+, and `XCL1`/`XCL2`-based[r1].
- **vs [[nk_cd56dim_cd16hi_cytotoxic]] compartment subsets**: `hi:FCGR3A` with the `PRF1`/`GZMB` module places a cell in the cytotoxic compartment, whereas this subset is `lo:FCGR3A`, `lo:FGFBP2` with `GZMK`[r1].
- **vs [[lamp3_dendritic_cell]]**: these are NK cells producing `XCL1`/`XCL2` versus the cDC1/mregDC population that receives and answers signals; do not conflate the recruiter with the recruited DC (interaction axis: [[lamp3_dc_il15_nectin2_nk_support_axis]])[r1].
- **vs T cells / ILC1**: `GZMK` and `CREM` are shared with CD8⁺ effector-memory T cells; the separator is the NK gate (`-CD3D/-CD3E/-CD3G`, `+KLRF1`, no productive TCR)[r1].

## Annotation Pitfalls

- **`CREM` is not NK-specific**: `CREM` is an immediate-early/cAMP-responsive transcription factor expressed in activated T cells and other immune cells; this subset's call requires the NK gate (`CD3⁻` plus `NCAM1`/`KLRF1`) and the `NCAM1^hi FCGR3A^lo` backbone (see [[computational_cell_gating_scrna]])[r1].
- **`GZMK` is a shared memory-T gene**: a `GZMK+` cell may be an NK cell or a CD8⁺ effector-memory cell; resolve on the CD3/TCR complex before assigning this page[r1].
- **`FCGR3A` dropout can fake a CD56^bright call**: `FCGR3A` is a low-abundance transcript in 10x 5′ libraries; a dim-compartment cell with dropouts may look `FCGR3A`-low, so the `NCAM1`/`GZMK` polarity should corroborate the `CD16lo` assignment[r1].
- **Cancer-type clustering is composition-level**: the UCEC/BCC/ESCA cluster is a hierarchical clustering of **cancer types by their NK subset proportions**; it does not mean the subset is absent from other cancers, it is not a per-patient classifier, and cancer types with few samples contribute weakly[r1].
- **Organ context and malignancy are confounded**: the authors explicitly conclude that both organ context and malignancy contribute to NK composition — ESOPHAGEAL and endometrial cancers have distinct tissue microenvironments, so the cluster cannot be attributed to malignancy alone[r1].
- **"Reduced in tumor" is a relative shift, not a cell-state gate**: the lower `XCL1`/`XCL2` in tumors is a tumor-vs-adjacent expression comparison; using `XCL1`/`XCL2` intensity to score this subset will therefore systematically down-score tumor-derived cells[r1].
- **`XCL1`/`XCL2` are transcript-level only**: no protein-level or spatial validation of the XCL1–XCR1 axis is reported for this atlas; the cDC1-recruitment claim rests on expression and on CellPhoneDB-style interaction inference[r1].
- **Computational gating bias across tissue states is unassessed**: the authors caveat that in-silico gating may exclude some NK cells and that bias across tissue or developmental states is not evaluated — a subset defined by a chemokine and a transcription factor is a prime target for such bias[r1].
- **BBKNN integration**: `batch_key = patient` on 40 PCs followed by two-round Leiden (res 1.0 → 0.6); subset granularity is resolution-dependent (see [[bbknn_batch_integration]])[r1].
- **No subset-specific survival or ICB claim**: the prognostic (poorer OS) and ICB non-response associations belong to the TaNK state ([[tank_survival_icb_nonresponse_axis]])[r1].
- **Cluster labels are cohort-internal**: the identity `id` drops the `c5-` label; keep `CREM` plus `XCL1`/`XCL2` and the CD56^bright backbone in the claim[r1].

## References

- [r1] Tang, F., et al. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell. 10.1016/j.cell.2023.07.034 | year: 2023 | if: 45.5 | weight: 44

## Notes

- Child state of [[nk_cd56bright_cd16low]] (itself a child of [[nk_cell]]); the `CREM`-anchored, `XCL1`/`XCL2`-high cDC1-recruiting subset of [[pan_cancer_nk_atlas_tang2023]].
- Cancer-type cluster: abundant in UCEC, BCC and ESCA, with minimal `c4-IL-7R` in those cancers.
- Partner axes: [[lamp3_dc_il15_nectin2_nk_support_axis]] (LAMP3⁺ DC–NK support axis in the same atlas), [[rgs1_tissue_infiltrating_nk_marker]] (tissue-infiltration marker), [[computational_cell_gating_scrna]], [[bbknn_batch_integration]].