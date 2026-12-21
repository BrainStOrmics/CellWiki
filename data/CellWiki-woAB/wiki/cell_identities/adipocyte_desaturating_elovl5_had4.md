---
id: adipocyte_desaturating_elovl5_had4
type: cell_identity
granularity: cell_state
title: Human White Adipocyte hAd4 — Fatty-Acid-Desaturation State (ELOVL5+ FADS3+; GRIA4+ PGAP1+ IHC-validated)
aliases: [hAd4, hAd-4, Ad4, Human adipocyte subpopulation 4, fatty-acid desaturation adipocyte, ELOVL5+ adipocyte, GRIA4+ adipocyte]
cl_id: CL:0000448
parent: null
confused_with: [adipocyte_lipogenic_dgat2_had3, adipocyte_white_subcutaneous_basal_had1, adipocyte_insulin_signaling_insr_had5]
core_signature:
  rna:
    pos: [ELOVL5, FADS3, GRIA4, PGAP1, PPARG]
    lo: [DGAT2, EBF2, AGMO]
    neg: [EBF2]
---

# Human White Adipocyte hAd4 — Fatty-Acid-Desaturation State

> Human white adipocyte subpopulation defined by **fatty-acid desaturation / elongation**: `ELOVL5` (elongase 5) + `FADS3` (fatty-acid desaturase), with `GRIA4` and `PGAP1` as **IHC/IF-validated** proxy markers. The only human adipocyte subpopulation with an **explicit protein-level validation** of its identity.

## Contexts

### Homo sapiens · Adipose tissue (SAT, healthy, flash-frozen sNuc-seq)
- **RNA** (`10x 3' v3.1 sNuc-seq`, SAT + VAT, 137,684 nuclei / 13 donors – 10 women, 3 men): +ELOVL5[r1], +FADS3[r1], +GRIA4[r1], +PGAP1[r1]; shared adipocyte backbone dominated by `PPARG` ([[white_adipocyte_subpopulation_pparg_whr_axis]])[r1]
- **Protein / in situ validation**: **IHC (immunohistochemistry) for `GRIA4` and `PGAP1`** confirms that hAd4 is a genuine adipocyte subpopulation, not a clustering artifact — in the atlas's normal validation pipeline for human adipocyte subpopulations[r1]
- **Depot distribution**: **SAT-predominant** (with hAd1, hAd3, hAd7), in contrast to the VAT-biased [[adipocyte_white_visceral_basal_had2]] and [[adipocyte_thermogenic_ebf2_had6]][r1]
- **BMI direction**: hAd4 is **increased with BMI in SAT**, while the subpopulation shows a **negative trend with BMI** in the cohort-level analysis — the two readouts are distinct (subpopulation proportion vs. association trend) and are reported as such[r1]
- **Ex vivo differentiation**: hAd4 is **overrepresented in subcutaneous ex vivo differentiation cultures** — the subcutaneous outpopulation partner of [[adipocyte_white_subcutaneous_basal_had1]] (57 ASPC cultures, 14 days)[r1]
- **LDL signal**: selective genes of hAd4 (and, more strongly, [[adipocyte_white_subcutaneous_basal_had1]]) are **positively correlated with LDL**, giving a **near-significant** LDL heritability enrichment in CELLECT[r1]
- **Trait association (CELLECT)**: hAd4 is significantly associated with **BMI-adjusted WHR** like all human adipocyte subpopulations; **no** WAT cell type was associated with **BMI**[r1]
- **Recovery modality**: mature adipocytes — including hAd4 — are **absent from the Drop-seq SVF scRNA-seq libraries** (28,465 SAT single cells / 9 women) and are recovered **only** by single-nucleus profiling ([[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]])[r1]

### Homo sapiens · Adipose tissue (obesity / BMI)
- **No major BMI effect** on human cell-type proportions overall in this cohort; the dominant obesity-linked compositional change in human WAT is **hMac3 induction in VAT** ([[obesity_macrophage_expansion_depot_specific]])[r1]
- **METSIM bulk deconvolution** (SAT, 331 men): total adipocyte abundance is **negatively correlated with BMI**, while ASPC and myeloid cells correlate positively — a compartment-level readout, not hAd4-specific[r1]

## Distinguishing

- **vs [[adipocyte_lipogenic_dgat2_had3]]**: the nearest metabolic neighbour — hAd3 is the **triacylglycerol-synthesis** state (`DGAT2`/`SREBF1`/`PNPLA3`, highest `CFD`/adiponectin, lipogenic-high/lipolytic-low); hAd4 is the **desaturation** state (`ELOVL5`/`FADS3`). Both are SAT-predominant and both appear in subcutaneous ex vivo cultures — split on `DGAT2/SREBF1/PNPLA3` vs `ELOVL5/FADS3/GRIA4/PGAP1`[r1].
- **vs [[adipocyte_white_subcutaneous_basal_had1]]**: hAd1 is the marker-poor SAT "basal" state and hAd4 is its **ex vivo subcutaneous outpopulation partner**; hAd4 has an actual marker panel (`ELOVL5`/`FADS3`, IHC-validated `GRIA4`/`PGAP1`), hAd1 has essentially none[r1].
- **vs [[adipocyte_insulin_signaling_insr_had5]]**: hAd5 is `INSR`/`IRS1`/`IRS2+`, has the highest lipolytic:lipogenic ratio, is **equal SAT/VAT**, and its proportion **positively correlates with BMI** — hAd4 is SAT-predominant and trends **negative** with BMI[r1].
- **vs [[adipocyte_thermogenic_ebf2_had6]] / [[adipocyte_t2d_associated_agmo_had7]]**: hAd6 (`EBF2`/`ESRRG`/`PPARGC1A`, VAT-exclusive) and hAd7 (`AGMO`/`TMEM195`, ~1%, T2D-associated) are marker-defined states with different depot structure[r1].
- **vs mouse white adipocytes ([[adipocyte_mouse_diet_subpopulations]])**: mouse mAd1–mAd6 are structured by **diet** (chow mAd1–3 vs HFD mAd4–6) and map **poorly** onto the human adipocyte subpopulations — `hAd4` has no established mouse ortholog-defined counterpart ([[cross_species_wat_mapping_concordance_divergence]])[r1].
- **`GRIA4` is a validation marker, not an identity gate**: `GRIA4` is a glutamate-receptor gene whose expression in adipocytes is unexpected; the IHC was performed to confirm the subpopulation, and `GRIA4+` should not be read as a neuronal or non-adipocyte identity[r1].

## Annotation Pitfalls

- **IHC validation ≠ marker specificity**: `GRIA4` and `PGAP1` were validated **by IHC as hAd4 markers** in this cohort; whether they are exclusive to hAd4 in other tissues/cohorts is untested. Use `ELOVL5`/`FADS3` as the primary transcriptional anchor[r1].
- **`GRIA4` misreading risk**: `GRIA4` is annotated as a glutamate ionotropic receptor in public references; its presence here is the atlas's own unexpected finding — do not infer glutamatergic signaling in adipose tissue from it.
- **BMI-direction readouts must be split**: hAd4 is **increased with BMI in SAT** *and* shows a **negative trend with BMI** in the cohort-level subpopulation analysis — report both, with their denominators, and do not collapse them to one direction[r1].
- **sNuc-seq only**: mature adipocytes are lost from the Drop-seq SVF scRNA-seq libraries — a "0 adipocyte" scRNA-seq dataset is a technical artifact ([[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]])[r1].
- **Nuclear transcript depletion**: `ADIPOQ`/`LEP` and other secreted transcripts read low in nuclei; absence is not negativity[r1].
- **The LDL signal is correlative**: LDL association comes from **CELLECT heritability on selective-gene sets** (hAd1 > hAd4, near-significant), not from a lipid measurement in these donors — do not present hAd4 as a causal LDL locus[r1].
- **<50-cell subclusters discarded** in the original clustering; ex vivo culture percentages and bulk deconvolution (METSIM) use different denominators and are not comparable[r1].
- **No WAT cell type associated with BMI** in CELLECT; hAd4's WHR association is a heritability association, not causality[r1].

## References

- [r1] Emont, M. P., et al. (2022). A single-cell atlas of human and mouse white adipose tissue. Nature. 10.1038/s41586-022-04518-2 | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **Cluster label removal**: `hAd4` retained in `aliases`; page `id` in cross-paper canonical form[r1].
- **Granularity**: `cell_state` — a metabolic state within the white adipocyte type; `cl_id: CL:0000448` shared across hAd1–hAd7[r1].
- **`parent: null`**: sibling of the other adipocyte states; the atlas defines no lineage hierarchy among hAd1–hAd7[r1].
- **Why this page matters**: hAd4 (with [[adipocyte_thermogenic_ebf2_had6]] via `EBF2` and [[adipocyte_t2d_associated_agmo_had7]] via `AGMO`) is one of the three human adipocyte subpopulations with **protein-level (IHC/IF) validation** — the strongest evidence in the atlas that the adipocyte subpopulations are not clustering artifacts[r1].
- **Companion pages (same atlas)**: [[adipocyte_white_subcutaneous_basal_had1]], [[adipocyte_white_visceral_basal_had2]], [[adipocyte_lipogenic_dgat2_had3]], [[adipocyte_insulin_signaling_insr_had5]], [[adipocyte_thermogenic_ebf2_had6]], [[adipocyte_t2d_associated_agmo_had7]], [[adipocyte_mouse_diet_subpopulations]], [[beige_adipocyte_mad1c_prdm16_ucp1]], [[adipose_progenitor_pdgfra_alhg1a3_as1]].
- **Context page**: [[emont2022_human_mouse_wat_single_cell_atlas]].
- **Related features**: [[white_adipocyte_subpopulation_pparg_whr_axis]], [[cross_species_wat_mapping_concordance_divergence]], [[adipocyte_angiogenic_jag1_vegfc_notch3_kdr_axis]].
- **Open question**: whether the hAd4 desaturase program (`ELOVL5`/`FADS3`) shifts membrane/lipid composition in a way that explains the LDL association, and whether hAd4's SAT-restricted BMI increase holds in an independent cohort with matched lipid measurements.