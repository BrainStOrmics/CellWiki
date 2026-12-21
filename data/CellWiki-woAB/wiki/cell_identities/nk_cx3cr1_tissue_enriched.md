---
id: nk_cx3cr1_tissue_enriched
type: cell_identity
granularity: cell_state
title: CX3CR1+ CD56dim CD16hi NK Cell (c2-CX3CR1; Pancreatic/Breast/Melanoma-Enriched)
aliases: [c2-CX3CR1, CX3CR1+ NK, CX3CR1+ CD56dim NK, tissue-enriched CX3CR1 NK, NK-c2-CX3CR1]
cl_id: CL:0000623
parent: nk_cd56dim_cd16hi_cytotoxic
confused_with: [nk_cd56dim_cd16hi_cytotoxic, nk_nr4a3_adjacent_cytotoxic, cd8_t_temra_cx3cr1, nk_klrc2_adaptive_mhc2]
core_signature:
  rna:
    pos: [CX3CR1, FCGR3A, NCAM1, KLRF1, NKG7, PRF1]
    lo: [IL7R, GZMK]
    neg: [CD3D, CD3E, CD3G]
---

# CX3CR1+ CD56dim CD16hi NK Cell (c2-CX3CR1; Pancreatic/Breast/Melanoma-Enriched)

> A **tumor-type-biased** subset of the CD56^dim CD16^hi cytotoxic NK compartment: `CX3CR1`-high on a `FCGR3A`-high NK backbone, preferentially abundant in **pancreatic, breast and melanoma** tumors in the pan-cancer NK atlas[r1].

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent non-tumor / blood)
- **RNA** (`10x 5' v3 scRNA`, 160,011 NK cells, 716 patients, 24 cancer types, 1,223 samples + 60 healthy donors; BBKNN-integrated, two-round Leiden): +CX3CR1[r1], +FCGR3A[r1], +NCAM1[r1], +KLRF1[r1], +NKG7[r1], +PRF1[r1], lo:IL7R[r1], lo:GZMK[r1], -CD3D[r1], -CD3E[r1], -CD3G[r1]
- **Cluster label**: `c2-CX3CR1`, one of the nine subsets of the **CD56^dim CD16^hi (FCGR3A^hi)** compartment ([[nk_cd56dim_cd16hi_cytotoxic]]); `GZMK` is exclusive to the [[nk_cd56bright_cd16low]] compartment, and mature subsets of this compartment express the KIR family, `FCGR3A` and `B3GAT1` (CD57)[r1]
- **Tumor-type bias**: enriched in **pancreatic, breast and melanoma** tumors (Ro/e tissue-preference ratio on subset proportions)[r1]
- **Compartment biology**: the CD56^dim CD16^hi compartment is the cytolytic, `PRF1`/`GZMB`/`GZMA`/`GZMH`-dominated NK arm and carries the highest predicted interaction potential with myeloid cells by CellPhoneDB[r1]
- **Developmental framing**: the atlas resolves a maturation axis — `KIT^hi IL7R^hi` precursors (c4-IL-7R, c2-IL-7R-RGS1^lo) → `CD160` gain → `KIR`/`FCGR3A`/`CD57` acquisition — so `CX3CR1`+ cells sit on the mature end rather than the precursor end[r1]
- **Not the adjacent-tissue state**: the adjacent-non-tumor-enriched, highest-cytotoxicity subset is [[nk_nr4a3_adjacent_cytotoxic|c7-NR4A3]]; the cancer-type-clustering subset (UCEC/BCC/ESCA) is the CD56^bright [[nk_crem_xcl1_cdc1_recruiter|c5-CREM]][r1]
- **Cohort**: [[pan_cancer_nk_atlas_tang2023]] (portal: pan-nk.cancer-pku.cn)[r1]

## Distinguishing

- **vs [[nk_cd56dim_cd16hi_cytotoxic]] (parent compartment level)**: the compartment gate is `hi:FCGR3A` + the cytolytic module; this page adds the **`CX3CR1`** anchor and a defined tumor-type enrichment profile[r1].
- **vs [[nk_nr4a3_adjacent_cytotoxic]]**: `c7-NR4A3` is `NR4A2`/`NR4A3`-high, has the highest cytotoxicity score and is **adjacent-non-tumor**-enriched; `c2-CX3CR1` is `CX3CR1`-anchored and tumor-type-biased — separate on the NR4A vs CX3CR1 axis and on the tissue-of-origin axis[r1].
- **vs [[nk_tank_dnajb1_hsp40]]**: the tumor-associated NK state is `DNAJB1`/`HSPA1A`-high with low granzyme B/perforin and high CD158a/CD158e; `c2-CX3CR1` carries the canonical cytolytic program instead[r1].
- **vs [[nk_klrc2_adaptive_mhc2]]**: the adaptive NK subset is `KLRC2`(NKG2C)-high with `LAG3`/`TIGIT` and unique MHC class II expression, and is enriched in the **blood** of colorectal and gastric cancer; `c2-CX3CR1` is a tissue-tumor-type-biased cytotoxic subset[r1].
- **vs [[nk_cd56bright_cd16low]] compartment subsets**: `GZMK` is exclusive to the CD56^bright CD16^lo compartment and `KLRC1`(NKG2A) is higher there; dim-compartment `hi:FCGR3A` plus `lo:GZMK` places this subset in the cytotoxic compartment[r1].
- **vs [[cd8_t_temra_cx3cr1]]**: `CX3CR1` is a shared effector/chemokine-receptor marker across NK cells and terminally differentiated CD8⁺ Temra; the separator is the NK gate (`-CD3D/-CD3E/-CD3G`, `+KLRF1`) versus `+CD8A` and a productive TCR[r1].

## Annotation Pitfalls

- **`CX3CR1` is not NK-specific**: it is high on cytotoxic CD8⁺ Temra and some myeloid cells; always confirm the `CD3⁻`/`NCAM1+`-or-`KLRF1+` gate before assigning this subset (see [[computational_cell_gating_scrna]])[r1].
- **Tumor-type bias is a composition statistic, not a marker**: the pancreatic/breast/melanoma enrichment is a Ro/e ratio over subset proportions across a heterogeneous cohort (24 cancer types, 1,223 samples, unbalanced per cancer type, plus 60 healthy donors); it does not mean the subset is absent elsewhere, and per-cancer-type sample size drives the confidence of each ratio[r1].
- **Organ context and malignancy both contribute**: the authors conclude that **both** the organ of origin and the malignancy shape NK composition, so a cancer-type bias cannot be read as a tumor-specific phenotype — normal tissue from the same organ is a confounder[r1].
- **BBKNN integration with `batch_key = patient`**: patient-level batch correction integrates across donors but can also flatten genuine patient-specific composition differences; cluster proportions should not be over-interpreted at the individual-patient level (see [[bbknn_batch_integration]])[r1].
- **Computational gating caveat**: the authors state that in-silico gating may exclude some NK cells and that bias across tissue or developmental states is **not assessed** — a subset defined in part by a chemokine receptor is exactly where such bias would matter[r1].
- **No protein-level validation**: the mIF/flow validation reported for the atlas targets the TaNK state (`CD56^dim CD16^hi HSP40⁺`) in liver cancer; this subset's cluster assignment is transcript-level only[r1].
- **No subset-specific survival or ICB statement**: the prognostic and ICB-response claims of the atlas are made for the TaNK state ([[tank_survival_icb_nonresponse_axis]]) and for the CD56^bright CD16^hi hypomature state; no hazard ratio is reported for `c2-CX3CR1` individually[r1].
- **Cluster labels are cohort-internal**: the identity `id` drops the `c2-` label; keep `CX3CR1` plus the CD56^dim CD16^hi backbone in the claim[r1].

## References

- [r1] Tang, F., et al. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell. 10.1016/j.cell.2023.07.034 | year: 2023 | if: 45.5 | weight: 44

## Notes

- Child state of [[nk_cd56dim_cd16hi_cytotoxic]] (itself a child of [[nk_cell]]); the tumor-type-biased `CX3CR1`+ subset of [[pan_cancer_nk_atlas_tang2023]].
- Compartment siblings: [[nk_proliferative_mki67]], [[nk_nfkbia_inflammatory]], [[nk_tank_dnajb1_hsp40]], [[nk_nr4a3_adjacent_cytotoxic]], [[nk_klrc2_adaptive_mhc2]].
- Related axes: [[rgs1_tissue_infiltrating_nk_marker]] (tissue-infiltration marker in the same atlas), [[lamp3_dc_il15_nectin2_nk_support_axis]] (myeloid-LAMP3⁺ DC support of this compartment), [[anxa1_nk_myeloid_suppression_axis]].