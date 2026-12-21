---
id: cd4_t_treg_activated_tnfrsf4_18_9_tumor
type: cell_identity
granularity: cell_state
title: Activated CD4+ Treg (Chu c2) — TNFRSF4/TNFRSF18/TNFRSF9 + IL1R1/IL1R2/IL21R, Tumor-Enriched
aliases:
- c2 Treg
- Treg c2
- activated Treg (Chu 2023)
- TNFRSF4+ TNFRSF18+ TNFRSF9+ Treg
- IL1R1+ Treg
- tumor-enriched activated Treg
cl_id: CL:0000815
parent: cd4_treg
confused_with:
- cd4_treg_tnfrsf9
- cd4_t_treg_tnfrsf9_activated_hivep1
- cd4_treg
- cd4_t_tstr_hspa1a_stress_response
core_signature:
  rna:
    pos:
    - FOXP3
    - IL2RA
    - TNFRSF4
    - TNFRSF18
    - TNFRSF9
    - IL1R1
    - IL21R
    lo:
    - SELL
---

# Activated CD4+ Treg (Chu c2) — TNFRSF4/TNFRSF18/TNFRSF9 + IL1R1/IL1R2/IL21R, Tumor-Enriched

> One of **7 Treg subclusters** resolved in the pan-cancer T-cell atlas of Chu et al., and the **activated, tumor-enriched** one: costimulatory **`TNFRSF4`(OX40) + `TNFRSF18`(GITR) + `TNFRSF9`(4-1BB)** layered on the Treg core, together with the **IL-1 receptor axis `IL1R1`/`IL1R2`** and **`IL21R`**[r1].

## Contexts

### Homo sapiens · Pan-cancer (primary tumor / metastasis / adjacent normal)
- **RNA** (`scRNA`, 308,048 T cells, 486 samples, 324 individuals, 27 datasets, 16 cancer types + 9 normal tissues; Seurat v4 rPCA, SNN clustering): +FOXP3[r1], +IL2RA[r1], +TNFRSF4[r1], +TNFRSF18[r1], +TNFRSF9[r1], +IL1R1[r1], +IL1R2[r1], +IL21R[r1], lo:SELL[r1]
- **Cluster label**: `c2` within the Treg compartment's **7 subclusters** (c1 naive-like; **c2 activated, TNFRSF4/18/9 + IL1R1/IL1R2/IL21R**; c3 Th2-like `GATA3`; c4 `TNFRSF13B`-high; c5 stress-response; c6 `LRRC32`; c0 bridging) — the cluster string is kept in `aliases`, the identity `id` is the biological name[r1]
- **Tissue preference — tumor-enriched**: c2 is the Treg subcluster **enriched in tumors** relative to adjacent/uninvolved normal tissue; the compartment-level claim is that Treg (and TFH) fractions rise in tumors, with `Treg` enrichment in primary tumor (U vs P FDR 4.1e-13) and metastasis (U vs M FDR 4.0e-16)[r1]
- **Co-occurrence module (Ro/e)**: Treg is one of the three positively co-occurring states of the atlas' **TEX + TREG + TFH** module, which is **negatively correlated with TN / TEFF / CD4 CTL** in primary tumors; in metastases TEX is mutually exclusive with TN/TEFF[r1]
- **Not the stress-response state**: the CD4 `TSTR` is a **separate cluster (c4)** with `HSPA1A`/`HSPA1B`-high; within the Treg subclusters there is also a distinct **c5 stress-response** subcluster — c2's anchor is the costimulatory receptor triad, not heat-shock genes[r1]
- **Immunotherapy framing**: the atlas' resistance signature is the **combination** of high CD4/CD8 TSTR with **low CD4 TFH** (predictive of poor ICB response in RCC and melanoma; not in urothelial cancer); Treg c2 membership is **not** the reported resistance axis — no single-state baseline responder-vs-non-responder difference was found[r1]
- **TFH contrast**: the TFH compartment (5 subclusters; c1 mature `PDCD1`/`TIGIT`/`TOX2`/`CXCR5`/`CD40LG`/`ICOS`/`ASCL2`) also carries `TNFRSF4`, so the shared costimulatory markers require the `FOXP3`/`CD4` lineage gate before assigning c2[r1]
- **Proliferative counterpart**: a proliferative **Treg cluster** exists in the atlas' 8 proliferative clusters (CD4⁺ c6, proliferative TREG) — so cycling Treg cells were clustered separately from the non-cycling compartment, and c2 is defined among **non-cycling** cells[r1]
- **Genomic correlates**: in the CPI1000+ cohort, clonal TMB correlates positively with CD8 TEX, CD4/CD8 TSTR and CD8 TISG; **PD-L1** correlates with TEX, TISG and TREG in urothelial cancer — Treg abundance thus co-varies with PD-L1 in that one histology[r1]
- **Cohort caveats**: limited paired scTCR-seq; no paired primary–metastatic data; Visium lacks single-cell resolution; dissociation-induced heat-shock artifact was explicitly addressed for the TSTR state only[r1]

## Distinguishing

- **vs [[cd4_t_treg_tnfrsf9]] (CRC `CD4_C12-CTLA4` tumor Treg)**: both are tumor-enriched `FOXP3⁺TNFRSF9⁺` Tregs, but the CRC record is anchored on `CTLA4`/`TIGIT` plus **private-clonotype in-situ expansion** (88% private clonotypes), whereas Chu c2 is anchored on the **`TNFRSF4`/`TNFRSF18`/`TNFRSF9` triad + `IL1R1`/`IL1R2`/`IL21R`**, with no clonality claim — different cohorts, different definitional anchors[r1].
- **vs [[cd4_t_treg_tnfrsf9_activated_hivep1]] (Zheng `CD4.c20`)**: the Zheng state is anchored on the **`HIVEP1` late-activation regulon** plus `TNFRSF9`/`TNFRSF4`/`IL15RA`/`VDR`/`IL21R`, and is the terminus of a `TNFRSF9-` → `ISG+` → `TNFRSF9+` trajectory. Chu c2 shares `TNFRSF9`/`TNFRSF4`/`IL21R` but adds the **`IL1R1`/`IL1R2` receptor axis** and `TNFRSF18`(GITR); no transcriptional-regulon evidence is reported for c2[r1].
- **vs [[cd4_treg]] (lineage)**: parent gate is `FOXP3`/`IL2RA`/`CTLA4`/`TIGIT`/`IKZF2`; c2 adds the activated costimulatory program and is tumor-enriched[r1].
- **vs [[cd4_t_tstr_hspa1a_stress_response]] (CD4 TSTR c4)**: the stress-response state is `HSPA1A`/`HSPA1B`-high and co-occurs with CD8 TSTR; c2 is `HSPA1A/B`-low by definition and carries the TNFRSF triad instead. Note the Treg compartment has its **own** c5 stress-response subcluster, which is also not c2[r1].
- **vs the other Treg subclusters**: c1 naive-like (resting), c3 Th2-like (`GATA3`), c4 `TNFRSF13B`-high, c5 stress-response, c6 `LRRC32`, c0 bridging — the discriminator for c2 is the joint `TNFRSF4/18/9 + IL1R1/IL1R2/IL21R` panel[r1].
- **vs TFH (CD4 compartment)**: TFH subclusters share `TNFRSF4` and `ICOS` but are defined by `BCL6`/`CXCR5`/`CXCL13`/`PDCD1` progression and are `FOXP3`-negative; classify the lineage first[r1].
- **vs CD8 TEX**: `TNFRSF9`(4-1BB) is also a CD8 exhaustion/activation marker; a `TNFRSF9⁺` gate without `CD4`/`FOXP3` pulls in terminal Tex[r1].

## Annotation Pitfalls

- **`TNFRSF9`/`TNFRSF4` are not Treg-specific**: both are shared with the TFH compartment and with CD8 Tex/activated states in this same atlas — always gate on `CD4` + `FOXP3` (+ `IL2RA`) before calling c2[r1].
- **`IL21R` positivity does not make this a TFH**: `IL21R` is in the c2 signature but the `CXCR5`/`IL21`/`BCL6` funnel belongs to the TFH side[r1].
- **Three separate records for "activated TNFRSF9+ Treg" now coexist in the KB** (this page, [[cd4_t_treg_tnfrsf9]], [[cd4_t_treg_tnfrsf9_activated_hivep1]]): they share nominal markers but differ in cohort, in the definitional anchor (`CTLA4`+private clonotypes vs `HIVEP1` regulon vs `TNFRSF4/18/9 + IL1R1/IL1R2`), and in the tumor-preference statement. Never merge them into a single "activated Treg" gate; state the cohort (see `contradictions.md`)[r1].
- **`IL1R1`/`IL1R2` at the transcript level**: IL-1 receptor expression is graded and low-copy in droplet data; a `IL1R1-` cell inside c2 should not be demoted on that gene alone.
- **Subcluster granularity is resolution-dependent**: the 7 Treg subclusters come from sub-clustering of the Treg compartment on a shared SNN graph; c0 was explicitly described as "bridging", i.e. the boundary between c0 and c2 is a clustering-resolution artefact risk.
- **Enrichment is a composition statement, not a fold change**: the "tumor-enriched" claim for c2 is at the subcluster proportion level, and the compartment-level FDR values quoted (U vs P, U vs M) are for the **Treg compartment**, not for c2 specifically[r1].
- **`lo:SELL` here vs `+SELL` in the Zheng activated Treg**: the Zheng `CD4.c20` signature includes `SELL`, which is counter-intuitive for an activated state; do not use `SELL` polarity as a cross-cohort activation marker[r1].
- **No spatial or protein validation**: the spatial layers in this study (CosMx NSCLC/HCC, Visium 6 cancer types, RNAscope melanoma LN metastasis) resolve `CD3D` + `HSPA1A`/`HSPA1B` for **TSTR**; no in-situ or protein readout resolves `TNFRSF4`/`TNFRSF18`/`IL1R1` for c2.
- **Automatic annotation dependence**: cluster labels were assigned with TCellMap automatic alignment against reference atlases, so the c2/c1/c0 boundaries inherit the reference vocabulary.
- **Bulk deconvolution is unreliable for the Treg-adjacent heat-shock axis**: heat-shock genes are expressed by cancer cells and other lineages, which is why the TSTR signature (and by extension any bulk attempt to resolve the activated-Treg/TSTR relationship) cannot be deconvolved reliably (see [[dissociation_heat_shock_artifact_in_situ_control]])[r1].

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2

## Notes

- `cell_state` child of [[cd4_treg]]; the activated, tumor-enriched Treg subcluster of the pan-cancer atlas context [[pan_cancer_t_cell_atlas_chu2023]].
- Sits inside the atlas' **TEX + TREG + TFH co-occurrence module**, which is negatively correlated with TN/TEFF/CD4 CTL in primary tumors — see [[tex_treg_tfh_tumor_cooccurrence_module]].
- Companion CD4⁺ states of the same atlas: [[cd4_t_tstr_hspa1a_stress_response]] (c4, stress response); the CD8 counterparts [[cd8_t_tstr_hspa1a_stress_response]] (c4), [[cd8_t_isg15]] (c5), [[cd8_t_senescent_tsen_state]] (c9).
- Cross-cohort activated-Treg records retained alongside this page: [[cd4_t_treg_tnfrsf9]] (CRC/LARC/CRLM), [[cd4_t_treg_tnfrsf9_activated_hivep1]] (Zheng pan-cancer `CD4.c20`).