---
id: spp1_tam_metastasis_specific_signature
type: feature
feature_kind: program
title: SPP1+ TAM Metastasis-Specific Signature (Malignancy-Driven, Angiogenesis-High, Poor-Prognosis)
aliases:
  - SPP1+ TAM signature
  - c54_Mph-SPP1 signature
  - SPP1 TAM metastasis signature
  - malignancy-driven SPP1 TAM program
modalities: [rna, protein]
key_cells: [spp1_macrophage, macro_c1qc_phagocytic]
---

# SPP1+ TAM Metastasis-Specific Signature (Malignancy-Driven, Angiogenesis-High, Poor-Prognosis)

> Nine-gene signature defining the malignancy-associated SPP1⁺ tumor-associated macrophage (`c54_Mph-SPP1`) of colorectal cancer liver metastasis: the **highest angiogenesis-scoring** macrophage state in the atlas, **enriched in liver metastasis**, present **only where malignancy is present**, and linked to **worse overall survival**[r1].

## Composition / Mapping

**Signature genes** (FindAllMarkers: adjusted P < 0.01, logFC > 1, pct.1 > 0.5, pct.2 < 0.5)[r1]:

`SPP1`, `FN1`, `CLEC5A`, `OLR1`, `IL1RN`, `MMP19`, `SDC2`, `EMP1`, `FBP1`

- **Cell state**: [[spp1_macrophage]] (`c54_Mph-SPP1`); the **opposing pole** is the phagocytosis-high [[macro_c1qc_phagocytic]] (`c53_Mph-C1QC`) — the pair constitutes the TAM dichotomy of the atlas[r1]
- **PhenoAligner class**: **M-type** (malignancy/seed-associated) — the signature is a seed-driven program, not a liver-resident one[r1]
- **Functional score**: **highest angiogenesis score** among all macrophage clusters; `C1QC`⁺ TAM instead carries the highest phagocytosis score[r1]
- **Trajectory**: RNA velocity places `c55_Mph-MKI67` → `c53_Mph-C1QC` flow in the proliferative TAM arm (SPP1⁺ TAM as the parallel angiogenesis arm)[r1]

## Cross-modal Behavior

- **RNA** (`10x 5' scRNA-seq`, 323,444 CD45⁺ cells): +SPP1[r1], +FN1[r1], +CLEC5A[r1], +OLR1[r1], +IL1RN[r1], +MMP19[r1], +SDC2[r1], +EMP1[r1], +FBP1[r1]
- **Frequency across tissues** (median of the cluster, p < 0.001)[r1]:
  - **CRLM liver metastasis ≈ 0.22**
  - CRLM primary tumor (colon) ≈ 0.13
  - non-metastatic CRC (integrated dataset, `hM13_TAM_SPP1`) ≈ 0.08
  - HCC ≈ 0.01
- **Malignancy-driven, not liver-resident** — the signature is detectable in non-metastatic CRC macrophages and in **metastatic MLN**, but **absent in non-metastatic MLN and in HCC macrophages**; the liver itself does not induce it[r1]
- **Protein / in situ**: multicolor **IHC CD68/MARCO** confirms `CD68⁺MARCO⁺` cells in both Pri.CT and Liv.Mets; validated by **FACS** and by **bulk RNA-seq** (GSE14297)[r1]
- **Spatial/prognostic projection**: bulk scoring of the signature maps onto **CMS4/CMS1** (not CMS2/CMS3)[r1]

## Specificity & Pitfalls

- **Cross-cancer confusion with angiogenesis-high TAMs**: the program is topologically similar to other angiogenesis-pole TAMs — [[macro_vcan_angiogenic]], [[macro_inhba_angiogenic]], [[macro_fn1_angiogenic]]. Use the **SPP1/FN1/MMP19** core plus the CRC context; do not treat any `FN1`⁺ angiogenesis-high macrophage as this signature[r1]
- **SPP1 is not macrophage-exclusive**: `SPP1` is expressed by fibroblasts and epithelium, so ambient RNA can score non-macrophages; co-gate on macrophage markers (`CD68`, `C1QA`) — see [[ambient_rna_contamination]] [r1]
- **The signature is a "malignancy module", not a liver-metastasis-specific marker**: its presence in non-metastatic CRC and metastatic MLN means high signature ≠ "liver metastasis present"; it tracks malignancy across sites[r1]
- **Prognosis is bulk-level and correlational**: TCGA COAD/READ **OS log-rank p = 0.014** and GSE39583 confirm worse outcome, but no causal/depletion experiment was performed[r1]
- **MATLAB-derived bulk scoring**: signature scoring of bulk cohorts depends on gene-set definition and platform (array vs RNA-seq) — CMS4/CMS1 mapping is descriptive[r1]
- **The FindAllMarkers thresholds are strict** (pct.1 > 0.5, pct.2 < 0.5): the 9-gene list is a *parsimonious* signature; `SPP1` alone is not the module[r1]
- **MARCO IHC is an ancillary marker, not a lineage gate**: MARCO also marks other macrophage states; the In Situ panel was two-channel (CD68/MARCO) without a third lineage exclusion[r1]

## References

- [r1] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8

## Notes

- **Cell page**: [[spp1_macrophage]]; opposing pole [[macro_c1qc_phagocytic]].
- **Cohort**: [[crc_liver_metastasis_multiregion_liu2022]]; the seed-driven module it belongs to is [[seed_soil_malignant_associated_immune_module]].
- **Same-paper sibling prognostic axis**: [[dc3_prognostic_axis]] — SPP1⁺ TAM (angiogenesis-high) and DC3 (pro-inflammatory-high) are the two M-type myeloid states carrying poor-prognosis associations[r1]
- **Comparison pointer**: pan-cancer myeloid atlas [[pan_cancer_myeloid_atlas_cheng2021]] independently describes the SPP1/C1QC TAM axis[r1]