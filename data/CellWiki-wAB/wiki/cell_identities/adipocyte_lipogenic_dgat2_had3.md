---
id: adipocyte_lipogenic_dgat2_had3
type: cell_identity
granularity: cell_state
title: Human White Adipocyte hAd3 — Lipogenic/Triacylglycerol-Biosynthesis State (DGAT2+ SREBF1+ PNPLA3+; highest CFD adipsin + adiponectin)
aliases: [hAd3, hAd-3, Ad3, Human adipocyte subpopulation 3, lipogenic adipocyte, DGAT2+ adipocyte, triacylglycerol-biosynthesis adipocyte]
cl_id: CL:0000448
parent: null
confused_with: [adipocyte_desaturating_elovl5_had4, adipocyte_white_subcutaneous_basal_had1, adipocyte_insulin_signaling_insr_had5]
core_signature:
  rna:
    pos: [DGAT2, SREBF1, PNPLA3, CFD, ADIPOQ, PPARG]
    lo: [ELOVL5, INSR]
    neg: [AGMO, EBF2]
---

# Human White Adipocyte hAd3 — Lipogenic / Triacylglycerol-Biosynthesis State

> Human white adipocyte subpopulation defined by the **triacylglycerol-biosynthesis** program: `DGAT2` (diacylglycerol O-acyltransferase 2), `SREBF1` (SREBP-1c), `PNPLA3` (adiponutrin), with the **highest `CFD` (adipsin / complement factor D) and adiponectin** output among the seven human adipocyte subpopulations.

## Contexts

### Homo sapiens · Adipose tissue (SAT-predominant, flash-frozen sNuc-seq)
- **RNA** (`10x 3' v3.1 sNuc-seq`, SAT + VAT, 137,684 nuclei / 13 donors – 10 women, 3 men): +DGAT2[r1], +SREBF1[r1], +PNPLA3[r1]; **highest `CFD` (adipsin)** and **highest adiponectin** among the adipocyte subpopulations[r1]
- **Cluster frame**: **hAd3** is one of **7 human adipocyte subpopulations (hAd1–hAd7)** resolved inside the whole-tissue adipocyte compartment; the subpopulation-level selective gene set of the adipocyte compartment is shared across all seven and is dominated by **`PPARG`** ([[white_adipocyte_subpopulation_pparg_whr_axis]])[r1]
- **Depot distribution**: **SAT-predominant** — hAd3 is enriched in subcutaneous rather than visceral adipose tissue (as are hAd1, hAd4, hAd7), in contrast to the VAT-biased [[adipocyte_white_visceral_basal_had2]] and [[adipocyte_thermogenic_ebf2_had6]][r1]
- **Expression axis**: **higher lipogenic / lower lipolytic** gene expression compared with the other subpopulations — the opposite pole from [[adipocyte_insulin_signaling_insr_had5]] (highest lipolytic:lipogenic ratio)[r1]
- **Functional validation (ex vivo)**: **hAd3-high ex vivo differentiation cultures accumulate more lipid and larger lipid droplets** — the lipogenic program has a measurable phenotype in the 14-day ASPC differentiation system (57 cultures)[r1]
- **`CFD`/adipsin readout**: `CFD` signal in the atlas is concentrated in hAd3 (adipsin is the complementary-pathway factor secreted by adipocytes); the mouse counterpart `Cfd` is likewise largely driven by a single mouse subpopulation (mAd3) and **decreases under HFD** ([[adipocyte_mouse_diet_subpopulations]])[r1]
- **Trait association (CELLECT)**: hAd3 is significantly associated with **BMI-adjusted WHR** like all adipocyte subpopulations, via the shared `PPARG` axis; **no** WAT cell type was associated with **BMI**[r1]

### Homo sapiens · Adipose tissue (obesity / BMI gradient)
- **No major BMI effect** is reported on human adipocyte-subpopulation proportions in this cohort; the dominant obesity-linked compositional change is **hMac3 induction in VAT** ([[obesity_macrophage_expansion_depot_specific]])[r1]
- **METSIM bulk deconvolution** (SAT, 331 men): **total adipocyte abundance is negatively correlated with BMI** while ASPC and myeloid cells correlate positively — a compartment-level readout, not hAd3-specific[r1]
- **Human fasted vs mouse fed ad libitum**: lipogenic programs are insulin/feeding-sensitive; the lipogenic-high hAd3 readout must be interpreted against the fasted human sampling[r1]

## Distinguishing

- **vs [[adipocyte_desaturating_elovl5_had4]]**: the closest neighbour on the lipid-metabolism axis — hAd4 is the **fatty-acid desaturation** state (`ELOVL5`, `FADS3`, IHC-validated `GRIA4`/`PGAP1`), hAd3 the **triacylglycerol synthesis** state (`DGAT2`, `SREBF1`, `PNPLA3`). Both are SAT-predominant and both are visible in ex vivo subcutaneous cultures — separate them on `DGAT2/SREBF1/PNPLA3` vs `ELOVL5/FADS3/GRIA4/PGAP1`[r1].
- **vs [[adipocyte_insulin_signaling_insr_had5]]**: hAd5 is `INSR`/`IRS1`/`IRS2+` with the **highest lipolytic:lipogenic ratio** and a proportion that **rises with BMI**; hAd3 is lipogenic-high/lipolytic-low and does not rise with BMI[r1].
- **vs [[adipocyte_white_subcutaneous_basal_had1]] / [[adipocyte_white_visceral_basal_had2]]**: the "basal" states are marker-poor and lipogenic-low; hAd3 is defined by its lipogenic program[r1].
- **vs [[adipocyte_t2d_associated_agmo_had7]]**: hAd7 is `AGMO`/`TMEM195+`, ~1% of adipocytes, and the strongest T2D-associated adipocyte — do not read `AGMO+` in a lipogenic cluster as hAd7[r1].
- **vs [[adipocyte_thermogenic_ebf2_had6]]**: hAd6 is `EBF2`/`ESRRG`/`PPARGC1A+` and almost exclusively VAT; hAd3 is SAT-predominant and lipogenic[r1].
- **vs mouse mAd subpopulations ([[adipocyte_mouse_diet_subpopulations]])**: the mouse subpopulation with the **highest lipogenic gene expression is mAd5**, not mAd3 — and mouse mAd subpopulations are **diet**-structured (chow-associated mAd1–3 vs HFD-associated mAd4–6) with **poor ortholog mapping** onto human adipocyte subpopulations ([[cross_species_wat_mapping_concordance_divergence]])[r1]. Do **not** equate `hAd3` with `mAd3` on shared `CFD`/`Cfd` alone.
- **vs ASPC ([[adipose_progenitor_pdgfra_alhg1a3_as1]])**: `PDGFRA+` progenitors differentiate into hAd3 in ex vivo cultures — the progenitor is not an adipocyte state; keep `PDGFRA`/`Pdgfra` as the lineage gate.

## Annotation Pitfalls

- **`ADIPOQ` is pan-adipocyte**: adiponectin is highest in hAd3 but is expressed by the whole adipocyte compartment — `ADIPOQ+` alone cannot assign hAd3. Use `DGAT2`/`SREBF1`/`PNPLA3` plus the lipogenic-high/lipolytic-low program direction[r1].
- **`CFD` is subpopulation-enriched but not exclusive**: adipsin is highest in hAd3 (and in mouse largely driven by mAd3); `CFD` is a shared adipocyte secretome gene and its **drop under HFD is a mouse observation** — do not transfer it to human obesity[r1].
- **Lipogenic markers are feeding-state sensitive**: human donors were **fasted**; `SREBF1`-driven lipogenic transcripts respond to insulin/feeding, so cross-species or cross-cohort comparisons of "lipogenic-high" are confounded by the feeding protocol[r1].
- **sNuc-seq only**: mature adipocytes are absent from the Drop-seq SVF scRNA-seq libraries (collagenase dissociation), so no hAd3 estimate exists from whole-cell scRNA-seq ([[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]])[r1].
- **Nuclear readout**: secreted (`ADIPOQ`, `CFD`) and lipid-droplet transcripts are depleted in nuclear libraries — absence is not negativity[r1].
- **Ex vivo culture is an assay, not a proportion**: "hAd3-high cultures accumulate more lipid/larger droplets" is a **LipocyteProfiler** readout from 57 ASPC differentiation cultures, not a statement about in vivo hAd3 abundance[r1].
- **<50-cell subclusters were discarded**; the ex vivo and bulk deconvolution arms (METSIM 331 men) use different denominators — never mix them[r1].
- **No WAT cell type was associated with BMI** in CELLECT — hAd3's WHR association is a heritability/association readout, not causal[r1].

## References

- [r1] Emont, M. P., et al. (2022). A single-cell atlas of human and mouse white adipose tissue. Nature. 10.1038/s41586-022-04518-2 | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **Cluster label removal**: `hAd3` retained in `aliases`; page `id` in cross-paper canonical form[r1].
- **Granularity**: `cell_state` — a metabolic state within the white adipocyte type; `cl_id: CL:0000448` shared across hAd1–hAd7[r1].
- **`parent: null`**: sibling of the other adipocyte states; no lineage hierarchy is defined among hAd1–hAd7 by this atlas[r1].
- **Companion pages (same atlas)**: [[adipocyte_white_subcutaneous_basal_had1]], [[adipocyte_white_visceral_basal_had2]], [[adipocyte_desaturating_elovl5_had4]], [[adipocyte_insulin_signaling_insr_had5]], [[adipocyte_thermogenic_ebf2_had6]], [[adipocyte_t2d_associated_agmo_had7]], [[adipocyte_mouse_diet_subpopulations]], [[beige_adipocyte_mad1c_prdm16_ucp1]], [[adipose_progenitor_pdgfra_alhg1a3_as1]].
- **Context page**: [[emont2022_human_mouse_wat_single_cell_atlas]].
- **Related features**: [[white_adipocyte_subpopulation_pparg_whr_axis]] (shared PPARG/WHR/HOMA-IR axis), [[adipocyte_angiogenic_jag1_vegfc_notch3_kdr_axis]] (obesity-induced adipocyte→endothelial ligand–receptor pairs), [[obesity_macrophage_expansion_depot_specific]].
- **Open question**: whether the hAd3 lipogenic state is the main source of the **`ADIPOQ`/`CFD` systemic signal** attributed to adipose tissue in metabolic GWAS, and whether it is depleted in the fasted-to-fed transition in humans (untested here, since all donors were fasted).