---
id: nk_nfkbia_inflammatory
type: cell_identity
granularity: cell_state
title: NFKBIA+ Inflammatory NK Cell (c4-NFKBIA; Highest Inflammatory Score, CCL3/CCL4/CCL4L2-high)
aliases: [c4-NFKBIA, NFKBIA+ NK, inflammatory NK, CCL3+ CCL4+ NK, NK-c4-NFKBIA]
cl_id: CL:0000623
parent: nk_cd56dim_cd16hi_cytotoxic
confused_with: [nk_cd56dim_cd16hi_cytotoxic, nk_nr4a3_adjacent_cytotoxic, nk_crem_xcl1_cdc1_recruiter, cd8_t_isg15]
core_signature:
  rna:
    pos: [NFKBIA, CCL3, CCL4, CCL4L2, FCGR3A, NCAM1]
    lo: [GZMK, IL7R]
    neg: [CD3D, CD3E, CD3G]
---

# NFKBIA+ Inflammatory NK Cell (c4-NFKBIA; Highest Inflammatory Score, CCL3/CCL4/CCL4L2-high)

> The **inflammatory** state of the CD56^dim CD16^hi cytotoxic NK compartment: `NFKBIA`-anchored with the **highest inflammatory signature score** of all NK subsets in the pan-cancer atlas, driven by `CCL3`/`CCL4`/`CCL4L2` chemokine output[r1].

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent non-tumor / blood)
- **RNA** (`10x 5' v3 scRNA`, 160,011 NK cells, 716 patients, 24 cancer types, 1,223 samples + 60 healthy donors; BBKNN-integrated, two-round Leiden): +NFKBIA[r1], +CCL3[r1], +CCL4[r1], +CCL4L2[r1], +FCGR3A[r1], +NCAM1[r1], lo:GZMK[r1], lo:IL7R[r1], -CD3D[r1], -CD3E[r1], -CD3G[r1]
- **Cluster label**: `c4-NFKBIA`, one of the nine subsets of the **CD56^dim CD16^hi (FCGR3A^hi)** compartment ([[nk_cd56dim_cd16hi_cytotoxic]]); `GZMK` is exclusive to the [[nk_cd56bright_cd16low]] compartment[r1]
- **Inflammatory score**: carries the **highest inflammatory signature score** among NK subsets (AUCell scoring), on a `CCL3`/`CCL4`/`CCL4L2`-high chemokine profile[r1]
- **Cancer-type gradient**: its frequency **declines from HNSCC/thyroid toward esophageal/nasopharyngeal** carcinoma — the same gradient as [[nk_nr4a3_adjacent_cytotoxic|c7-NR4A3]][r1]
- **Tumor-type composition framing**: the atlas reports that NK compensation differs by cancer type (CD56^bright CD16^lo-rich: nasopharyngeal, basal cell carcinoma; CD56^dim CD16^hi-rich: renal, lung; no clear skew: colorectal, HCC), and that both organ context and malignancy contribute to composition[r1]
- **Myeloid interaction potential**: the CD56^dim CD16^hi compartment is the strongest CellPhoneDB interaction partner of myeloid cells (all myeloid subsets except mast cells), exceeding T cells, with LAMP3⁺ DCs (mregDC) the top interactors (see [[lamp3_dc_il15_nectin2_nk_support_axis]])[r1]
- **Not the cDC1-recruiting state**: `XCL1`/`XCL2` (cDC1 recruitment) are features of the CD56^bright compartment, including [[nk_crem_xcl1_cdc1_recruiter|c5-CREM]]; the inflammatory axis here is `CCL3`/`CCL4`/`CCL4L2`[r1]
- **Cohort**: [[pan_cancer_nk_atlas_tang2023]] (portal: pan-nk.cancer-pku.cn)[r1]

## Distinguishing

- **vs [[nk_cd56dim_cd16hi_cytotoxic]] (parent compartment level)**: the compartment gate is `hi:FCGR3A` with the shared cytolytic module; this page adds `NFKBIA` with the top inflammatory score and `CCL3`/`CCL4`/`CCL4L2` chemokine output[r1].
- **vs [[nk_nr4a3_adjacent_cytotoxic]]**: both track the HNSCC/thyroid → esophageal/nasopharyngeal decline gradient, but `c7-NR4A3` is `NR4A2`/`NR4A3`-high with the highest cytotoxicity score, and is adjacent-non-tumor-enriched; this page is defined by the inflammatory/chemokine axis[r1].
- **vs [[nk_tank_dnajb1_hsp40]]**: TaNK is `DNAJB1`/`HSPA1A`-high with low granzyme B/perforin and high CD158a/CD158e; the inflammatory subset is anchored on `NFKBIA` and the CC chemokines, not the heat-shock module[r1].
- **vs [[nk_proliferative_mki67]]**: the cycling state is `MKI67`/`STMN1`-high; the inflammatory state is not defined by a cell-cycle program[r1].
- **vs [[nk_crem_xcl1_cdc1_recruiter]]**: `c5-CREM` is a CD56^bright subset with `XCL1`/`XCL2` for cDC1 recruitment and defines a cancer-type cluster (UCEC/BCC/ESCA); this page is CD56^dim and `CCL3`/`CCL4`-based[r1].
- **vs [[cd8_t_isg15]]**: `NFKBIA` is a shared NF-κB/IκBα immediate-early transcript across activated immune cells including T cells; the separator is the NK gate (`-CD3D/-CD3E/-CD3G`, `+KLRF1`)[r1].

## Annotation Pitfalls

- **`NFKBIA` is a broadly inducible immediate-early gene**: it is an NF-κB feedback transcript found in activated T cells, myeloid cells and stromal cells; `NFKBIA+` alone must never be used to assign this subset — gate on `CD3⁻` plus `NCAM1`/`KLRF1` and the CD56^dim CD16^hi backbone (see [[computational_cell_gating_scrna]])[r1].
- **`CCL3`/`CCL4` are ambient-prone**: CC chemokines are secreted and highly abundant, so a chemokine-high cluster is exactly where ambient RNA contamination mimics a distinct state; the atlas does not report an ambient-RNA correction step, and this limitation should be carried with any `CCL3`-high NK call[r1].
- **"Highest inflammatory score" is an AUCell module score**: the ranking is relative to the other NK subsets of this atlas under this signature set; it is not a cross-cohort or absolute threshold[r1].
- **Cancer-type gradient is a composition statistic**: the HNSCC/thyroid → esophageal/nasopharyngeal decline is derived from Ro/e-style subset proportions across a cohort with unequal cancer-type representation (24 cancer types, 1,223 samples); per-cancer-type sample size drives confidence, and organ context is confounded with malignancy[r1].
- **Tumor-vs-adjacent direction is not uniform**: tumor-vs-adjacent comparisons are reduced dim populations in lung/renal, reversed dominance in breast/esophageal, and mirror-symmetric in colorectal — the inflammatory subset cannot be assumed tumor-enriched or adjacent-enriched across all cancers[r1].
- **Adoptive-transfer of a `CCL3`-high CD56^bright state should be checked first**: the atlas also reports reduced `CCL3`/`CCL4` cytokine output in the tumor for the CD56^bright `c3-CCL3` subset — keep `c4-NFKBIA` (dim compartment) distinct from `c3-CCL3` (bright compartment) before making any tumor-vs-adjacent cytokine claim[r1].
- **BBKNN with `batch_key = patient`**: integration may flatten patient-level composition differences, and the two-round Leiden resolution choice (1.0 → 0.6) determines subset granularity (see [[bbknn_batch_integration]])[r1].
- **No protein-level validation of this subset**: the atlas' mIF/flow validation targets TaNK (`CD56^dim CD16^hi HSP40⁺`) in liver cancer; this subset remains transcript-level only[r1].
- **No subset-specific survival or ICB claim**: the prognostic (poorer OS) and ICB non-response associations belong to the TaNK signature ([[tank_survival_icb_nonresponse_axis]])[r1].
- **Cluster labels are cohort-internal**: the identity `id` drops the `c4-` label; keep `NFKBIA` plus the CC-chemokine module and the CD56^dim CD16^hi backbone in the claim[r1].

## References

- [r1] Tang, F., et al. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell. 10.1016/j.cell.2023.07.034 | year: 2023 | if: 45.5 | weight: 44

## Notes

- Child state of [[nk_cd56dim_cd16hi_cytotoxic]] (itself a child of [[nk_cell]]); the highest-inflammatory-score `CCL3`/`CCL4`/`CCL4L2`-high subset of [[pan_cancer_nk_atlas_tang2023]].
- Gradient partner: [[nk_nr4a3_adjacent_cytotoxic]] (same HNSCC/thyroid → esophageal/nasopharyngeal decline, different anchor).
- Compartment siblings: [[nk_cx3cr1_tissue_enriched]], [[nk_proliferative_mki67]], [[nk_tank_dnajb1_hsp40]], [[nk_klrc2_adaptive_mhc2]].
- Related axes: [[lamp3_dc_il15_nectin2_nk_support_axis]], [[anxa1_nk_myeloid_suppression_axis]], [[rgs1_tissue_infiltrating_nk_marker]].