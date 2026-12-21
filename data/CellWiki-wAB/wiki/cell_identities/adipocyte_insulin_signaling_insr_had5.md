---
id: adipocyte_insulin_signaling_insr_had5
type: cell_identity
granularity: cell_state
title: Human White Adipocyte hAd5 — Insulin-Signaling / Sphingolipid State (INSR+ IRS1+ IRS2+; highest lipolytic:lipogenic ratio)
aliases: [hAd5, hAd-5, Ad5, Human adipocyte subpopulation 5, insulin-signaling adipocyte, INSR+ adipocyte, sphingolipid adipocyte]
cl_id: CL:0000448
parent: null
confused_with: [adipocyte_lipogenic_dgat2_had3, adipocyte_desaturating_elovl5_had4, adipocyte_white_subcutaneous_basal_had1, adipocyte_t2d_associated_agmo_had7]
core_signature:
  rna:
    pos: [INSR, IRS1, IRS2, PPARG]
    lo: [DGAT2, ELOVL5]
    neg: [AGMO, EBF2]
---

# Human White Adipocyte hAd5 — Insulin-Signaling / Sphingolipid State

> Small human white adipocyte subpopulation defined by the **insulin-signaling cascade** (`INSR`, `IRS1`, `IRS2`) plus a **sphingolipid-signaling** program, with the **highest lipolytic:lipogenic expression ratio** of the seven human adipocyte subpopulations. The only adipocyte subpopulation whose proportion **positively correlates with BMI**.

## Contexts

### Homo sapiens · Adipose tissue (SAT and VAT, flash-frozen sNuc-seq)
- **RNA** (`10x 3' v3.1 sNuc-seq`, paired SAT + VAT, 137,684 nuclei / 13 donors – 10 women, 3 men): +INSR[r1], +IRS1[r1], +IRS2[r1]; sphingolipid-signaling program[r1]; shared adipocyte backbone dominated by `PPARG` ([[white_adipocyte_subpopulation_pparg_whr_axis]])[r1]
- **Size and depot distribution**: a **small population** with **equal representation in SAT and VAT** — unlike the depot-skewed hAd1/hAd3/hAd4/hAd7 (SAT) and hAd2/hAd6 (VAT), hAd5 is the only human adipocyte subpopulation without a depot bias[r1]
- **Metabolic direction**: **highest lipolytic:lipogenic ratio** — the opposite pole from [[adipocyte_lipogenic_dgat2_had3]] (lipogenic-high/lipolytic-low)[r1]
- **BMI relation**: hAd5 **proportion is positively correlated with BMI** — the only human adipocyte subpopulation reported to increase in relative abundance with BMI in this cohort[r1]
- **Trait association (CELLECT)**: hAd5 is **OR-high for BMI-adjusted WHR** (odds/higher association with the BMI-adjusted waist-hip-ratio trait), in addition to the WHR association shared by every adipocyte subpopulation; **no** WAT cell type was associated with **BMI** in CELLECT[r1]
- **Ex vivo validation**: **hAd5-high ex vivo differentiation cultures have less lipid and smaller lipid droplets** — the mirror image of the [[adipocyte_lipogenic_dgat2_had3]] culture phenotype (more lipid, larger droplets), consistent with the lipolytic-high/lipogenic-low direction[r1]
- **Recovery modality**: mature adipocytes — including hAd5 — are **absent from the Drop-seq SVF scRNA-seq libraries** (28,465 SAT single cells / 9 women) and are recovered **only** by single-nucleus profiling ([[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]])[r1]

### Homo sapiens · Adipose tissue (obesity / BMI, bulk deconvolution)
- **METSIM bulk deconvolution** (SAT, 331 men): **total adipocyte abundance is negatively correlated with BMI** while ASPC and myeloid cells correlate positively — the compartment-level trend is **opposite** to the hAd5-subpopulation direction, and the two must be reported separately[r1]
- **No major BMI effect** on overall human cell-type proportions in this cohort; the largest obesity-linked compositional change is **hMac3 induction in VAT** ([[obesity_macrophage_expansion_depot_specific]])[r1]
- **Feeding-state caveat**: human donors were **fasted**; mice in the same study were **fed ad libitum**. Insulin-signaling transcripts are the most feeding-sensitive readout in the atlas — state-level cross-species comparison of insulin signaling inherits this divergence[r1]

## Distinguishing

- **vs [[adipocyte_lipogenic_dgat2_had3]]**: the two are the atlas's **lipolytic-vs-lipogenic poles** — hAd3 = `DGAT2`/`SREBF1`/`PNPLA3`, highest `CFD`/adiponectin, lipogenic-high/lipolytic-low, SAT-predominant, cultures with **more/larger** lipid droplets; hAd5 = `INSR`/`IRS1`/`IRS2`, lipolytic-high/lipogenic-low, equal SAT/VAT, cultures with **less/smaller** droplets[r1].
- **vs [[adipocyte_desaturating_elovl5_had4]]**: hAd4 is the `ELOVL5`/`FADS3` desaturation state, SAT-predominant, IHC-validated (`GRIA4`/`PGAP1`), proportion trends negative with BMI — opposite BMI direction from hAd5[r1].
- **vs [[adipocyte_white_subcutaneous_basal_had1]] / [[adipocyte_white_visceral_basal_had2]]**: the "basal" states are marker-poor and lipogenic-low; hAd5 is defined by an explicit signaling program and is the only depot-neutral adipocyte state[r1].
- **vs [[adipocyte_t2d_associated_agmo_had7]]**: hAd7 is `AGMO`/`TMEM195+`, ~1%, **SAT-predominant**, the **strongest T2D-associated** adipocyte, and its **abundance is inversely correlated with HOMA-IR**; hAd5 is insulin-signaling-high and BMI-correlated but is **not** the T2D-associated subpopulation[r1].
- **vs [[adipocyte_thermogenic_ebf2_had6]]**: hAd6 is `EBF2`/`ESRRG`/`PPARGC1A`, almost exclusively **VAT**, thermogenic/beige-like — a different axis (thermogenesis, not insulin signaling)[r1].
- **vs mouse mAd subpopulations ([[adipocyte_mouse_diet_subpopulations]])**: mouse mAd1–mAd6 show **little depot enrichment** but strong **diet** dependence; the mouse subpopulation with the **highest lipogenic genes is mAd5** — a **different index than human hAd5** (which is insulin-signaling/lipolytic-high). Numbering is NOT transferable across species ([[cross_species_wat_mapping_concordance_divergence]])[r1].
- **vs ASPC ([[adipose_progenitor_pdgfra_alhg1a3_as1]])**: `PDGFRA+` progenitors are *not* hAd5; the hAd5-high cultures are the differentiation product of ASPCs, not the progenitor state itself.

## Annotation Pitfalls

- **Numbering collision with mouse `mAd5`**: human **hAd5 = insulin-signaling / lipolytic-high**; mouse **mAd5 = highest lipogenic genes**. The two share an index and **not** a program — never transfer the label across species[r1].
- **Small population, low power**: hAd5 is described as small; the <50-cell subcluster filter was applied, and the BMI correlation of its proportion rests on the small number of donors (paired SAT+VAT, 10 donors + 3 SAT-only)[r1].
- **BMI-correlation is a proportion correlation, not a heritability result**: the BMI association of hAd5 comes from **subpopulation proportion vs BMI**, whereas the CELLECT readout is on gene sets and reports **no BMI association** for any WAT cell type — these are different tests on different denominators[r1].
- **Feeding state confound**: human fasted vs mouse fed ad libitum means the `INSR`/`IRS1`/`IRS2` program level is not comparable across species, and "insulin-signaling-high" should not be read as insulin-stimulated[r1].
- **sNuc-seq only**: no hAd5 estimate exists from the Drop-seq SVF scRNA-seq libraries ([[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]])[r1].
- **Nuclear depletion**: insulin-receptor and IRS transcripts are read from nuclei; the nuclear fraction of these transcripts may under-count relative to cytoplasmic scRNA-seq[r1].
- **Ex vivo culture readout is phenotype, not abundance**: "less lipid / smaller droplets" is a LipocyteProfiler readout of the 57 ASPC differentiation cultures, not an in vivo hAd5 measurement[r1].
- **METSIM deconvolution direction**: bulk SAT deconvolution shows adipocyte abundance **negatively** correlated with BMI — do not present this as "adipocytes decrease with BMI" in the single-cell subpopulation sense; it is the whole compartment[r1].

## References

- [r1] Emont, M. P., et al. (2022). A single-cell atlas of human and mouse white adipose tissue. Nature. 10.1038/s41586-022-04518-2 | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **Cluster label removal**: `hAd5` retained in `aliases`; page `id` in cross-paper canonical form[r1].
- **Granularity**: `cell_state` — a signaling/metabolic state within the white adipocyte type; `cl_id: CL:0000448` shared across hAd1–hAd7[r1].
- **`parent: null`**: sibling of the other adipocyte states; no lineage hierarchy among hAd1–hAd7 is defined by the atlas[r1].
- **Why this page matters**: hAd5 is the **only** human adipocyte subpopulation with a BMI-correlated proportion and an OR-high BMI-adjusted WHR — it is the strongest candidate for the "adipocyte state that tracks adiposity" claim, at the cost of being small[r1].
- **Companion pages (same atlas)**: [[adipocyte_white_subcutaneous_basal_had1]], [[adipocyte_white_visceral_basal_had2]], [[adipocyte_lipogenic_dgat2_had3]], [[adipocyte_desaturating_elovl5_had4]], [[adipocyte_thermogenic_ebf2_had6]], [[adipocyte_t2d_associated_agmo_had7]], [[adipocyte_mouse_diet_subpopulations]], [[beige_adipocyte_mad1c_prdm16_ucp1]], [[adipose_progenitor_pdgfra_alhg1a3_as1]].
- **Context page**: [[emont2022_human_mouse_wat_single_cell_atlas]].
- **Related features**: [[white_adipocyte_subpopulation_pparg_whr_axis]] (the shared PPARG/WHR/HOMA-IR axis; `PPARG` inversely related to WHR and HOMA-IR), [[adipocyte_angiogenic_jag1_vegfc_notch3_kdr_axis]], [[obesity_macrophage_expansion_depot_specific]].
- **Open questions**: (i) whether hAd5's BMI correlation reflects an expanded lipolytic state or a shift in the adipocyte fragmentation/capture; (ii) whether the sphingolipid program is causal for the insulin-resistance axis (HOMA-IR) — the atlas gives no causal test; (iii) whether hAd5 exists in mouse visceral depots given the poor cross-species adipocyte mapping.