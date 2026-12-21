---
id: dc3_prognostic_axis
type: feature
feature_kind: program
title: DC3 (cDC2-C1QC) Frequency as Colorectal Cancer Prognostic Axis
aliases:
  - DC3 prognostic axis
  - cDC2-C1QC prognostic axis
  - DC3 fraction of cDC2
  - DC3 survival axis
modalities: [rna, protein]
key_cells: [cdc2_c1qa_dc3, cdc2_timp1_antiinflammatory]
---

# DC3 (cDC2-C1QC) Frequency as Colorectal Cancer Prognostic Axis

> The **fraction of cDC2 cells that are [[cdc2_c1qa_dc3]] (DC3)** behaves as a colorectal-cancer prognostic axis: higher DC3 fraction predicts **worse overall survival** (TCGA COAD/READ) and **worse recurrence-free survival** (GSE39583), and DC3 is **enriched in the primary colorectal tumor** relative to matched liver metastasis and non-metastatic CRC[r1].

## Composition / Mapping

- **The axis quantity**: **DC3 fraction within the cDC2 gate** — not absolute DC3 abundance, and not total cDC2 abundance[r1]
- **Defining cell**: [[cdc2_c1qa_dc3]] = `c38_cDC2-C1QC`, the **C1Q⁺ CD14⁺ CD163⁺ cDC2-like** dendritic cell state (`C1QA/B/C`, `CD68`, `CD163`, `CD14`, `VSIG4`, `MAFB`, `CCL3`, `TREM2`, `GPNMB`, `SLC40A1`, `PDK4`)[r1]
- **Nearest neighbours in the atlas**: `c37_cDC2-CD1C` and `c39_cDC2-FCN1` (blood-enriched, cf. [[cdc2_fcn1_blood]]) and the anti-inflammatory [[cdc2_timp1_antiinflammatory]] (`c40_cDC2-TIMP1`) — the DC3-TIMP1 dichotomy is the cDC2 split of the atlas[r1]
- **Cross-dataset mapping**: DC3 ↔ non-metastatic CRC `DC-C1-CD1C`; `cDC2-TIMP1` maps only **partially** to the same cluster[r1]
- **Module placement**: DC3 is **M-type** (malignancy-associated, PhenoAligner index ≈ 0.28 to Pri.CT with p < 0.001, ≈ 0.7 to Adj.Liv) and carries the **highest pro-inflammatory score** of the DC clusters — it sits inside the seed-driven [[seed_soil_malignant_associated_immune_module]] alongside [[spp1_macrophage]] and [[cd4_treg_tnfrsf9]] [r1]

## Cross-modal Behavior

- **RNA** (`10x 5' scRNA-seq`, 323,444 CD45⁺ cells + 78-cluster integration): DC3 frequency highest in **Pri.CT**, lower in matched **Liv.Mets**, and lower still in non-metastatic CRC[r1]
- **Prognosis (bulk)**: **TCGA COAD/READ → worse OS**; **GSE39583 → worse RFS**[r1]
- **Protein / in situ**: **IHC** on CRLM05 Liv.Mets distinguished `CD1C⁺CD14⁺CD163⁻` cells (DC3-like) from `CD163⁺` TAMs; **FACS** confirmed the enrichment in Pri.CT vs Liv.Mets[r1]
- **Functional scoring**: highest pro-inflammatory score among DC states (opposite pole to anti-inflammatory [[cdc2_timp1_antiinflammatory]], which is most abundant in Liv.Mets)[r1]
- **Same-paper companion axis**: the [[spp1_tam_metastasis_specific_signature]] is the parallel macrophage-side prognostic program; both are M-type / seed-associated[r1]

## Specificity & Pitfalls

- **"DC3" is not a new lineage**: it is a **cDC2-like state** (`CL:0000990` gate) — do not annotate it as a monocyte-derived macrophage on the basis of `CD14`/`CD163`/`C1Q`[r1]
- **DC3 vs TAM confusion is the main annotation risk**: `CD14`, `CD163`, `C1Q`, `TREM2`, `GPNMB`, `SLC40A1` are shared with [[macro_c1qc_phagocytic]] / [[spp1_macrophage]]; discrimination requires the cDC2 anchor (`CD1C`, `CLEC10A`, `MAFB`, MHC-II) plus absence of the TAM program. The IHC panel deliberately contrasted `CD1C⁺CD14⁺CD163⁻` with `CD163⁺` cells for this reason[r1]
- **The prognostic variable is a ratio, not a marker**: "DC3 fraction of cDC2" inherits the dropout properties of both numerator and denominator; a bulk signature cannot be reduced to a single gene[r1]
- **Bulk survival association ≠ causation**: TCGA/GSE39583 are correlational, and DC3 is pro-inflammatory-scored — a "pro-inflammatory DC predicts poor outcome" reading contradicts the usual ICB-favorable framing and was not mechanistically tested[r1]
- **Enrichment direction is site-dependent**: DC3 is enriched in **Pri.CT vs matched Liv.Mets** — a cohort restricted to metastases would see the low end of the axis[r1]
- **Cross-cohort identity mapping is fuzzy**: DC3 ↔ non-metastatic CRC `DC-C1-CD1C`, but [[cdc2_timp1_antiinflammatory]] maps only partially to the same cluster, so a `CD1C`⁺ bulk signal mixes both states[r1]
- **Small immunohistochemistry sample**: protein validation rests on single-patient/small-sample staining (CRLM05 Liv.Mets)[r1]

## References

- [r1] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8

## Notes

- **Cell page**: [[cdc2_c1qa_dc3]]; sibling state [[cdc2_timp1_antiinflammatory]].
- **Cohort**: [[crc_liver_metastasis_multiregion_liu2022]]; classification framework [[phenoaligner]].
- **Module context**: DC3 belongs to the seed-driven M-type immune module [[seed_soil_malignant_associated_immune_module]] — with [[spp1_macrophage]], [[cd8_t_exhausted_layn]] and [[cd4_treg_tnfrsf9]]; the parallel prognostic program is [[spp1_tam_metastasis_specific_signature]].
- **Practical use**: treat DC3 fraction as a *composition* biomarker requiring cDC2-resolved annotation (subcluster level); it is invisible in compartment-level DC analyses.