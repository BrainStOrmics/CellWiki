---
id: cd4_t_tfh_ifng_th1
type: cell_identity
granularity: cell_state
title: IFNG+ Tfh/Th1 CD4+ T Cell
aliases:
- IFNG+ TFH/TH1
- TFH/TH1
- CD4.c17
- CD4.c17-IFNG-TFH-TH1
- IFNG+ Tfh/Th1
- pre-Tfh-derived Th1-like Tfh
cl_id: CL:0000545
parent: cd4_t_cell
confused_with:
- cd4_t_cxcl13_th1_tfh_mixed
- cd4_t_treg_tnfrsf9_activated_hivep1
- cd4_t_cell
core_signature:
  rna:
    pos:
    - IFNG
    - CXCR5
    - GZMB
    - PRF1
    - RUNX3
    - TP73
    neg:
    - CCR6
  chromatin:
    motifs:
    - TP73
    - RUNX3
---

# IFNG+ Tfh/Th1 CD4+ T Cell

> The terminal CXCR5-funnel state of the pan-cancer CD4 compartment and the **only T-cell metacluster strongly correlated with tumour mutational burden**. Reached via `CXCR5+` pre-Tfh → `IL21+` Tfh → `IFNG+` Tfh/Th1, with `RUNX3` at the density peak and `TP73` earlier in pseudotime.

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, minicluster + Harmony, 397,810 T cells / 316 donors / 21 cancer types): +CXCR5[r1], +IFNG[r1], +GZMB[r1], +PRF1[r1], +RUNX3[r1], +TP73[r1], -CCR6[r1]
- **Cluster label**: `CD4.c17` within the 24-metacluster CD4 vocabulary; the identity `id` drops the cluster index and the original label is kept in `aliases`[r1]
- **Tissue preference**: **tumour-enriched (OR>1.5)** together with TNFRSF9+ Treg — the two CD4 states of the atlas with clear tumour preference[r1]
- **The Tfh funnel**: `CXCR5+` pre-Tfh → `IL21+` Tfh → **`IFNG+` Tfh/Th1**, resolved as a continuous progression. The transition **raises `IFNG`, `GZMB` and `PRF1`** (GAM, FDR<0.01) — i.e. the state acquires a cytotoxic-adjacent, type-1 effector program on a Tfh backbone[r1]
- **Regulon dynamics**: **`RUNX3` rises at the density peak** of the TFH/TH1 state while **`TP73` appears earlier in pseudotime**; the **`TP73` regulon is specific to TFH/Th1** (not shared with neighbouring CD4 states) — see [[harmony_minicluster_batch_integration]] for the SCENIC pipeline[r1]
- **Shared exhaustion module**: TFH/Th1 is one of the three metaclusters sharing an **18-TF / 325-gene module** with terminal Tex and TNFRSF9+ Treg — the shared TFs include `TOX`, `TOX2`, `RBPJ`, `PRDM1`, `VDR`, `HIVEP1`, `ZBED2`, `EZH2`, `KDM5B`, `TRPS1`, `CREM`, `IFI16`, `ZNF282` and others. See [[exhaustion_shared_module_tf_igf_niche]][r1]
- **TMB correlate (the headline result)**: TFH/TH1 frequency is the **only metacluster strongly correlated with tumour mutational burden** (**FDR<0.001, PVE>26.3%**), and this association is **validated in TCGA bulk data**. See [[tmb_bmi_fat1_tcell_composition_correlates]][r1]
- **NicheNet ligands**: `TGFB1` is the top candidate inducer of the shared Tex/TFH-Th1 program, and `IFNB1` the top ligand shared among Treg/Tex/TFH-Th1[r1]
- **Potentially tumour-reactive**: TFH/Th1 is one of the pTRT states (clonotypes shared with expanded TILs) — see [[potentially_tumor_reactive_t_cell_ptrt_definition]][r1]
- **Correlated modules**: TFH/Th1 sits inside the module of the four Tex metaclusters + IFNG+ Tfh/Th1 + TNFRSF9+ Treg, and is **negatively correlated** with ZNF683+ Trm and GZMK+ Tem[r1]
- **Immunotyping role**: CD4.c17 (IFNG+ Tfh/Th1) is a **defining component of the C3–C8 immune types** (~0.25 of the CD4 compartment), together with CD8.c10 ZNF683+CXCR6+ Trm — i.e. the `Tex^lo Trm^hi` axis that carries the favourable survival signal (pan-cancer HR 0.66). See [[t_cell_immunotype_c1_c8_tex_trm_axis]][r1]
- **`IL21+` Tfh (the funnel's middle state) is the BMI correlate**: IL21+ Tfh frequency associates with BMI (**PVE>20%**), a separate association from the TMB–TFH/Th1 axis[r1]
- **Treg ↔ conventional conversion**: TFH/Th1 shares TCRs/transitions with TNFRSF9+ Treg in **B-cell lymphoma** (together with CCR6+ Th17) and in **UCEC and PACA** (TFH only) — a cancer-restricted route back[r1]

## Distinguishing

- **vs `CXCR5+` pre-Tfh / `IL21+` Tfh**: the three form one funnel, ordered by pseudotime. `CXCR5+` pre-Tfh is the entry; `IL21+` Tfh carries the IL21/BMI association; **IFNG+ Tfh/Th1 is the terminus**, identified by `+IFNG`/`+GZMB`/`+PRF1` and by the `TP73` regulon[r1].
- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]**: the prior-cohort mixed Th1/Tfh page is `CXCL13`-anchored; `CXCL13` is not the discriminating anchor of the Zheng CD4.c17 state, whose discriminator is the IFNG/GZMB/PRF1 + RUNX3/TP73 axis. The two pages cover overlapping but not identical populations[r1].
- **vs [[cd4_t_treg_tnfrsf9_activated_hivep1]]**: they share the 18-TF module and both are tumour-enriched CD4 states, but TNFRSF9+ Treg is `FOXP3+`/`TNFRSF9+` with the HIVEP1 late-phase program and the `FAT1` association, whereas TFH/Th1 is `IFNG+`/`CXCR5+` with the `TP73` regulon and the TMB association[r1].
- **vs a `Th1` cell in the classical sense**: the state is reached through a **Tfh** intermediate (`CXCR5+` → `IL21+`) and retains CXCR5 in its label, so it is not interchangeable with a conventional `CXCR3+`/`TBX21+` Th1. The atlas's own label — `IFNG+ TFH/TH1` — deliberately keeps both names[r1].
- **vs `CCR6+` Th17 / `IL26+` Th17**: `-CCR6` separates TFH/Th1 from the type-17 arm; `CCR6+` Th17 pairs with CD8+ Tc17 in the correlated modules and is enriched in the C4 immune type (BCC, HCC)[r1].
- **vs CD8+ terminal Tex**: module sharing is not identity — gate on `CD4` before transferring Tex labels; terminal Tex is `ENTPD1+`/`TOX+`/`TIGIT+`/`CTLA4+`[r1].

## Annotation Pitfalls

- **`IFNG` dropout makes the state invisible**: `IFNG` is a low-count, bursty transcript; a naive `IFNG+` gate will miss most cells of the cluster. Use `CXCR5` + `GZMB`/`PRF1` + pseudotime/regulon evidence, or the metacluster label from the integrated atlas (§Protocol)[r1].
- **`CXCR5` is not on the surface in every cell**: `CXCR5` is downregulated on some cells of the funnel terminus, so a `CXCR5+` gate on the terminus will lose cells; the label carries "Tfh" from its developmental ancestry, not from uniformly retained CXCR5[r1].
- **The TMB correlate is a metacluster-level association, not a per-tumour rule**: PVE>26.3% with FDR<0.001 was computed on treatment-naïve composition across the pan-cancer cohort, and validated in TCGA bulk deconvolution. It does not license using TFH/Th1 fraction as a TMB surrogate in a single patient, and the effect is confounded with cancer type (which alone explains ~13% of compositional variance)[r1].
- **TMB result applies to this metacluster only**: none of the other 23 CD4 metaclusters nor the 17 CD8 metaclusters reached significance for TMB; treat "the only metacluster strongly correlated with TMB" as an empirical finding of this cohort, not a general principle[r1].
- **`TP73` ≠ `TP53`**: the specific regulon is `TP73`, a p53-family member; do not collapse it into `TP53` in annotation or figures[r1].
- **Regulon specificity is decoupled from expression**: `TP73` appears **earlier** in pseudotime while `RUNX3` peaks at the density peak — a regulon can be active before its own transcript peaks. Do not infer trajectory order from `RUNX3`/`TP73` mRNA levels alone[r1].
- **`GZMB`/`PRF1` positivity in a CD4 cell is not a lineage error**: the funnel genuinely raises these cytotoxic transcripts (FDR<0.01). A "CD4+ cytotoxic T cell" call in the absence of sequence doublet evidence should not be forced[r1].
- **Do not import the 18-TF module as a marker panel**: the module was derived by intersecting shared transcription-factor regulons among three metaclusters; it is a shared *program*, and individual genes (e.g. `TOX`, `RBPJ`) are not specific to TFH/Th1[r1].
- **`TGFB1`/`IFNB1` are inferred niche ligands, not measured sources**: NicheNet ligand–target inference over a prior interaction database; no spatial validation of ligand source is provided in this atlas[r1].
- **The three-funnel states are not separated by markers alone**: pre-Tfh, IL21+ Tfh and IFNG+ Tfh/Th1 differ mainly by a graded pseudotime progression; clustering-free gating is unstable. Report the funnel position from the atlas label where available[r1].
- **Cancer-type-restricted Treg conversion**: TCR sharing with TNFRSF9+ Treg is reported for B-cell lymphoma, UCEC and PACA only — do not generalise to a pan-cancer Treg↔Tfh switch[r1].
- **C3–C8 assignment requires both axes**: CD4.c17 is high in C3–C8 but also present at ~0.05 median in C1–C2; the immune-type call must use the paired CD8.c10 Trm axis, not CD4.c17 alone[r1].

## References

- [r1] Zheng, L., et al. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science. 10.1126/science.abe6474 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- Child state of [[cd4_t_cell]]; the **Tfh/Th1 funnel terminus** of the CD4 compartment of [[pan_cancer_t_cell_atlas_zheng2021]].
- Upstream funnel states (`CXCR5+` pre-Tfh, `IL21+` Tfh) are unresolved in this KB; `IL21+` Tfh carries the BMI association.
- Companion states of the same atlas: [[cd4_t_treg_tnfrsf9_activated_hivep1]], [[cd4_t_cxcl13_th1_tfh_mixed]], [[cd8_t_exhausted_layn]], [[cd8_t_trm_znf683]].
- Related programs: [[exhaustion_shared_module_tf_igf_niche]], [[tmb_bmi_fat1_tcell_composition_correlates]], [[t_cell_immunotype_c1_c8_tex_trm_axis]], [[potentially_tumor_reactive_t_cell_ptrt_definition]], [[cd8_exhaustion_two_path_trajectory]].
- Methodology: [[harmony_minicluster_batch_integration]].