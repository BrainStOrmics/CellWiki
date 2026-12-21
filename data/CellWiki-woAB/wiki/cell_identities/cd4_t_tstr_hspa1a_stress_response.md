---
id: cd4_t_tstr_hspa1a_stress_response
type: cell_identity
granularity: cell_state
title: CD4+ T Cell Stress-Response State (TSTR; c4; HSPA1A/HSPA1B-high)
aliases: [CD4 TSTR, CD4.c4, c4, CD4 T cell stress response state, HSPA1A+ HSPA1B+ CD4 T cell, stress response CD4 T cell]
cl_id: CL:0000624
parent: cd4_t_cell
confused_with: [cd4_t_cell, cd4_treg, cd4_t_cell_tfh, cd8_t_tstr_hspa1a_stress_response]
core_signature:
  rna:
    pos: [HSPA1A, HSPA1B, HSP90AA1, CD3D, CD4]
    neg: [CD8A, CD8B]
  protein:
    pos: [CD3, CD4]
    neg: [CD8A]
---

# CD4+ T Cell Stress-Response State (TSTR; c4; HSPA1A/HSPA1B-high)

> The **CD4 counterpart** of the CD8 stress-response state: a `HSPA1A`/`HSPA1B`-high CD4+ tumour-infiltrating T cell state resolved as cluster **c4** of the 12-cluster CD4 partition of Chu et al. 2023. It **co-occurs with [[cd8_t_tstr_hspa1a_stress_response]]** and is one half of the **`high TSTR + low TFH` ICB-resistance signature**[r1].

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, 308,048 T cells / 486 samples / 324 individuals / 27 datasets / 16 cancer types + 9 normal tissues; Seurat v4 rPCA + SNN): hi:HSPA1A[r1], hi:HSPA1B[r1], +CD3D[r1], +CD4[r1], -CD8A[r1], -CD8B[r1]
- **Cluster label**: `c4` within the **12-cluster CD4 partition**; the 8 resolved CD4 states are TN (c2, c6, c7, c9, c10), TFH (c3), Th17 (c8), TCM (c0), TREG (c1), CTL (c5), **TSTR (c4)** and TISG (c11) — the identity `id` drops the cluster index and the original label is kept in `aliases`[r1]
- **Co-occurrence** (Ro/e): CD4 TSTR **strongly co-occurs with CD4 TISG and with CD8 TSTR/TISG** — i.e. the stress-response and IFN-response states of both lineages form one correlated block[r1]
- **Relation to Treg**: a **stress-response subcluster (c5)** also exists inside the 7-subcluster Treg partition (naïve-like c1 · activated c2 · Th2-like c3 · TNFRSF13B-hi c4 · **stress-response c5** · LRRC32 c6 · bridging c0) — keep the CD4-conventional TSTR (c4) and the Treg stress subcluster (c5) apart; the latter sits under [[cd4_t_treg_activated_tnfrsf4_18_9_tumor]][r1]
- **ICB cohorts** (`6 scRNA-seq cohorts`, 247 samples / 133 patients / 4 cancer types): **no single-state difference at baseline R vs NR**; the discriminating combination is **high CD4/CD8 TSTR + low CD4 TFH**, associated with poor ICB response in **RCC and melanoma** (not in urothelial cancer) — see [[tstr_state_immunotherapy_resistance_signature]][r1]
  - **RCC**: CD4 TSTR enriched in ICB-exposed tumours and enriched in non-responders[r1]
  - **BCC**: CD4 TSTR enriched in non-responders pre- and especially post-ICB; `HSPA1A/B` up in NR vs R and post vs pre (FDR < 2.2e-16)[r1]
  - **NSCLC**: CD4 TSTR greater in non-responders during treatment[r1]
  - **Breast cancer**: CD4 TSTR fractions increased **2–3×** in on-treatment tumours with limited/no clonal expansion (p = 0.015)[r1]
- **Bulk genomics** (`CPI1000+`, 1,008 patients / 562 with paired genomic + expression + ICB response): clonal TMB positively correlates with CD4 TSTR frequency (with CD8 TEX and CD8 TISG) — see [[cd8_t_tex_tmb_msi_correlation]][r1]
- **Tissue association**: TSTR-positive tumours are enriched for aggressive phenotypes (TNBC, rectal adenocarcinoma, HCC, HNSC, NSCLC in smokers)[r1]
- **Spatial** (`CosMx` NSCLC/HCC; `Visium/SRT` 6 cancer types, 33 sections): the CD4-side TSTR signal is read out through `CD3D+ HSPA1A/HSPA1B+` T cells in lymphocyte aggregates / likely tertiary lymphoid structures near the tumour bed and hypoxic domains — the spatial layer does **not** resolve CD4 vs CD8 at the protein level, so CD4 TSTR localisation is inherited from the CD3+ aggregate signal[r1]

## Distinguishing

- **vs [[cd4_t_cell]] (naive / resting memory)**: TSTR keeps the CD4 backbone (`+CD3D/+CD4/-CD8A/-CD8B`) but is anchored on `hi:HSPA1A/hi:HSPA1B`; naive/memory CD4 cells carry `IL7R`/`TCF7`/`CCR7` without the heat-shock program[r1].
- **vs [[cd8_t_tstr_hspa1a_stress_response]]**: identical stress program, different lineage — separate on `+CD4/-CD8A/-CD8B` vs `+CD8A/+CD8B/-CD4`. The two states **co-occur** and are **always reported jointly** in the resistance signature (`high CD4/CD8 TSTR`)[r1].
- **vs CD4 TISG (c11)**: the IFN-stimulated CD4 state is anchored on the ISG program; TSTR is heat-shock-anchored. Both co-occur, so read both programs jointly before assigning one label[r1].
- **vs [[cd4_treg]] (and the Treg stress subcluster c5)**: TSTR is `FOXP3-`/`IL2RA`-non-anchored conventional CD4; the Treg partition has its own stress-response subcluster (c5) — do not merge a FOXP3+ stress-response cell into this page[r1].
- **vs CD4 TFH (c3)**: TFH is `ICOS+ TNFRSF4+ BCL6+ TOX+ CXCL13+ PDCD1+ CTLA4+`; TFH and TSTR sit on **opposite** sides of the resistance ratio — the predictive readout is precisely *high TSTR + low TFH*[r1].
- **vs non-T HSPA1A/HSPA1B signal (tumour, myeloid, stromal)**: the heat-shock genes are shared across lineages; gate on `CD3D`/`CD4` first, and see [[dissociation_heat_shock_artifact_in_situ_control]] for the bulk-deconvolution consequence[r1].
- **vs a dissociation-induced heat-shock artifact**: the state is corroborated in situ (RNAscope/CosMx/Visium), which is what distinguishes it from the technical artifact in [[dissociation_stress_signature]][r1].

## Annotation Pitfalls

- **`CD4` dropout is the main lineage risk**: in 10x 3' scRNA-seq `CD4` drops out frequently, so a `HSPA1A+` cell may be mis-assigned to the CD8 TSTR cluster or to a myeloid heat-shock cluster. Use `-CD8A/-CD8B` plus `+CD3D/+CD3E` to confirm the CD4 lineage rather than relying on `CD4` counts alone[r1].
- **Do not report CD4 TSTR as a standalone baseline predictor**: at baseline there was **no single-state difference** between responders and non-responders; TSTR enters only in combination with **low CD4 TFH**, and only in RCC/melanoma — not in urothelial cancer (TGF-β fibroblast mechanism dominates)[r1].
- **Blast the combination, not the state**: because TSTR and TISG co-occur as a correlated block, a `TSTR-high` tumour is usually also `TISG-high`; attributing the resistance signal specifically to TSTR requires the TFH term in the model[r1].
- **Bulk deconvolution is unreliable for TSTR**: heat-shock genes are expressed by cancer cells and other lineages, so bulk signature deconvolution of the CD4 TSTR signal is confounded (stated limitation)[r1].
- **`HSPA1A`/`HSPA1B` are near-identical paralogs**: short-read quantification cannot cleanly separate them; treat them as a single readout, and check ambient RNA from lysed HSPA-high cells[r1].
- **On-treatment increases are treatment-adjacent**: breast cancer shows a 2–3× CD4 TSTR fraction increase on treatment with limited/no clonal expansion — that is consistent with induction/recruitment rather than expansion of pre-existing clones, and dissociation-induced HSPA induction is itself treatment-adjacent[r1].
- **Spatial layer is lineage-agnostic**: CosMx/Visium read `CD3D+ HSPA1A/HSPA1B+`, which does not separate CD4 from CD8 TSTR — CD4-specific spatial claims are not directly supported[r1].
- **Limited paired scTCR-seq and no paired primary–metastatic data**: clonal relationships of CD4 TSTR are unresolved in this atlas[r1].
- **Cancer-type composition dominates**: condition cross-cancer TSTR-fraction comparisons on cancer type before attributing differences to biology[r1].

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2

## Notes

- Child state of [[cd4_t_cell]]; the CD4 counterpart of [[cd8_t_tstr_hspa1a_stress_response]] in the 12-cluster CD4 partition of [[pan_cancer_t_cell_atlas_chu2023]].
- **Downstream knowledge**: [[tstr_state_immunotherapy_resistance_signature]] (the TSTR-high / TFH-low resistance axis), [[dissociation_heat_shock_artifact_in_situ_control]] (in situ confirmation), [[cd8_t_tex_tmb_msi_correlation]] (clonal-TMB correlate).
- **CD4 partition companions**: [[cd4_t_treg_activated_tnfrsf4_18_9_tumor]] (Treg c2, activated, tumour-enriched) sits inside the same CD4 compartment; the Treg partition additionally resolves its own stress-response subcluster (c5) which is *not* this page.
- Co-occurrence block: CD4 TSTR ↔ CD4 TISG ↔ CD8 TSTR ↔ CD8 TISG; distinct from [[tex_treg_tfh_tumor_cooccurrence_module]] (TEX + TREG + TFH)[r1].
- Integration/trajectory methodology: [[seurat_v4_rpca_pancancer_t_cell_integration]].