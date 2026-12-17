---
id: pan_cancer_tec_signature
type: feature
feature_kind: program
title: Pan-Cancer Tumor Endothelial Cell (TEC) Signature (22 genes; 7-gene conserved core)
aliases:
  - TEC signature
  - TEC-up signature
  - pan-cancer TEC program
  - tumor endothelial cell signature
  - 22-gene TEC signature
modalities: [rna, spatial]
key_cells: [endothelial_tip_cxcr4_angiogenic, endothelial_vein_sele_proinflammatory, endothelial_artery_col1a1_activated, endothelial_vein_igfbp5_ephb4]
---

# Pan-Cancer Tumor Endothelial Cell (TEC) Signature (22 genes; 7-gene conserved core)

> A **22-gene, pan-cancer tumor-endothelial program** upregulated in tumor vs normal-tissue (NT) endothelium **across all four blood vascular compartments** (artery, capillary, vein, tip). The **7-gene conserved core** separates TEC from NEC with **AUC 0.81**; the program is dominated by **basement-membrane / laminin–collagen matrix** genes and enriched for **laminin interactions** and **blood vessel development** — i.e. the tumor endothelium is defined less by classical tip markers than by a **collagen-forming matrix program** [r1].

## Composition / Mapping

**7-gene conserved core** (tumor-vs-normal conserved across cancers) [r1]:
`COL18A1`, `LAMA4`, `LAMB1`, `MARCKSL1`, `MMP2`, `NID1`, `RAB13`

- **Discrimination performance**: AUC **0.81** for TEC vs NEC (normal endothelial cell) [r1]
- **Highest mean rank across cancers**: **`COL4A1`** — the single top-ranked gene by mean rank [r1]
- **Remaining members of the 22-gene set** (beyond the core) [r1]:
  `COL4A1`, `COL4A2`, `IGFBP7`, `SPARC`, `HTRA1`, `COL15A1`, `LAMC1`, `PLXND1`, `VWA1`
  (these 9 plus the 7 core + the remaining pan-cancer TEC-up genes defined by the compendium's cross-cancer tumor-up differential expression resolve to the 22-gene set) [r1]

**Pathway enrichment**: laminin interactions; blood-vessel development [r1].

**Conserved axis**: **heightened collagen formation is conserved in the tumor** endothelium across cancers — the signature's matrix arm is the reason it correlates with the angiogenesis axis (see [[angiogenesis_collagen_formation_coupling]]) [r1].

**Compartment coverage**: the signature is upregulated in **all 4 blood vascular compartments**, so it is a *program*, not a marker of a single vascular state; lymphatic endothelium is not part of the statement [r1].

## Cross-modal Behavior

- **RNA** (`scRNA-seq`, pan-cancer compendium; 149,854 ECs / 19 cancers / 723 T/NT samples, no prior cell sorting): the signature is derived and scored by AUCell on the integrated EC embedding — tumor-up vs NT-up in every blood vascular compartment [r1]
- **Bulk / deconvolution** (`TCGA`): the TEC signature is used for bulk deconvolution and Pearson correlation against TCGA expression signatures (e.g. T-cell / CD8 signatures, **R ≈ 0.45–0.62** for the proinflammatory vein arm) [r1]
- **Spatial** (`MERFISH`, public ROI datasets: colon, liver, melanoma, uterine; 1000×1000 ROIs): used to place the angiogenic (CXCR4⁺ tip, malignant-adjacent) vs proinflammatory (ICAM1⁺ vein, T-cell-adjacent) states in orthogonal territories [r1]
- **Orthogonal confirmation**: an independent **deep-learning–based BEC/EC composition deconvolution** confirms the direction of the E06 (proinflammatory vein) favorable-prognosis association [r1]

## Specificity & Pitfalls

- **A program, not a cell-state marker**: because the 22 genes are up in all four blood vascular compartments, the signature **cannot** be used to annotate a subset; subset calls require the compartment-specific panels (see [[endothelial_tip_cxcr4_angiogenic]], [[endothelial_vein_sele_proinflammatory]]) [r1]
- **Matrix-dominated composition**: the core is largely **basement membrane / laminin–collagen** machinery (`COL18A1`, `LAMA4`, `LAMB1`, `NID1`, `MMP2`, `COL4A1/COL4A2`, `COL15A1`, `LAMC1`, `VWA1`, `SPARC`, `HTRA1`) — bulk expression of these genes is heavily contributed by **fibroblasts, pericytes and smooth-muscle cells**, so whole-tissue up-regulation of the signature is not evidence of an endothelial-specific effect [r1]
- **`COL4A1` / `COL4A2` are not EC-exclusive**: both are basement-membrane collagens expressed by mural and stromal cells; endothelial attribution requires deconvolution or EC-level scRNA data [r1]
- **`MMP2` and `PLXND1`**: `MMP2` is a broad stromal/invasive gene and `PLXND1` is also expressed by other vessel-associated cells — do not treat these as EC-restricted [r1]
- **AUC 0.81 is a discrimination score, not a diagnostic test**: it is an internal compendium metric for tumor-vs-normal endothelium, not validated for clinical TEC scoring in bulk data [r1]
- **Derived from public scRNA-seq, no new data**: the signature inherits the compendium's residual integration bias (imbalanced sample sizes, platform variability in rare-cell capture) and the EC scarcity caveat (median EC abundance ≈ 2.8% of TME cells) [r1]
- **Lymphatic compartment excluded**: lymphatic ECs (`PROX1`/`LYVE1`, [[endothelial_lyve1_lymphatic]]) are depleted in tumor and fall outside the "4 blood vascular compartments" statement [r1]
- **Signature-level bulk correlations are associative**: TCGA correlations (R ≈ 0.45–0.62) and Cox survival (age/gender/stage-adjusted, BH-corrected) do not establish mechanism [r1]
- **Cancer-type heterogeneity**: not every member behaves monotonically across cancers — `COL4A1` is the top mean-rank gene, but per-cancer ranks vary; per-cancer signature scoring should be re-derived rather than transplanted [r1]

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- **Atlas context**: [[pan_cancer_tec_atlas_li2024]]; portal `http://pan-endo.cancer-pku.cn/`.
- **Functional partner program**: the collagen-forming arm is why this signature tracks the angiogenesis axis — [[angiogenesis_collagen_formation_coupling]].
- **Contrast program**: organ-specific EC identity programs are **retained but diminished** in tumor — [[organ_specific_ec_program_retention]]; the TEC signature is the counterpart *gain* program. Contrast = convergence-with-retention.
- **Clinical use**: the signature is used as the **bulk-level** readout of the E02/E06 balance in [[e02_e06_ratio_therapeutic_selection_axis]] (e.g. bulk RNA-seq AAT non-responders show higher E06 signature, 0.62 vs 1.1, p = 0.052; 0.56 vs 0.88, p = 0.016) [r1].
- **Therapeutic implication**: collagen-targeting as a complementary anti-angiogenic strategy follows from the conserved collagen-formation arm of this program [r1].