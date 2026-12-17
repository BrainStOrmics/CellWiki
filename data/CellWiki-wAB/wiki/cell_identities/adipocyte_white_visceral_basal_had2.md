---
id: adipocyte_white_visceral_basal_had2
type: cell_identity
granularity: cell_state
title: Human White Adipocyte hAd2 — Visceral Basal Adipocyte (~60% of VAT adipocyte nuclei; bland pathway profile)
aliases: [hAd2, hAd-2, Ad2, Human adipocyte subpopulation 2, VAT basal adipocyte, visceral basal white adipocyte, human WAT hAd2]
cl_id: CL:0000448
parent: null
confused_with: [adipocyte_white_subcutaneous_basal_had1, adipocyte_thermogenic_ebf2_had6, adipocyte_lipogenic_dgat2_had3, adipose_progenitor_pdgfra_alhg1a3_as1]
core_signature:
  rna:
    pos: [PPARG]
    lo: [DGAT2, ELOVL5, EBF2, AGMO]
    neg: [EBF2]
---

# Human White Adipocyte hAd2 — Visceral Basal Adipocyte

> **Visceral (VAT) "basal" white adipocyte** of the Emont 2022 human WAT atlas: ~**60% of VAT adipocyte nuclei**, and **almost exclusively VAT** — the visceral counterpart of [[adipocyte_white_subcutaneous_basal_had1]]. Has the **lowest subpopulation specificity** (fewest discriminating genes) of all seven human adipocyte subpopulations, with a **bland pathway profile**.

## Contexts

### Homo sapiens · Adipose tissue (VAT, healthy, flash-frozen sNuc-seq)
- **RNA** (`10x 3' v3.1 sNuc-seq`, paired SAT+VAT, 137,684 nuclei / 13 donors – 10 women, 3 men): resolved as **hAd2** within the 7 human adipocyte subpopulations; the subpopulation is defined by **depot-restricted clustering** rather than by a marker panel[r1]
- **Depot distribution**: **almost exclusively VAT** — hAd2 constitutes roughly **60% of nuclei in the visceral adipocyte compartment** and is largely absent from SAT; the SAT counterpart is [[adipocyte_white_subcutaneous_basal_had1]] (~40% of SAT adipocyte nuclei)[r1]
- **Marker poverty**: hAd2 has the **lowest subpopulation specificity** among the adipocyte subpopulations — its pathway profile is described as **bland**, i.e. it lacks the lipogenic (`DGAT2`/`SREBF1`/`PNPLA3`), desaturating (`ELOVL5`/`FADS3`), insulin-signaling (`INSR`/`IRS1`/`IRS2`), thermogenic (`EBF2`/`ESRRG`/`PPARGC1A`) or T2D-associated (`AGMO`) programs of the other states[r1]
- **Shared adipocyte backbone**: as for all adipocyte subpopulations, the shared selective-gene set is dominated by **`PPARG`** — the shared PPARG axis ([[white_adipocyte_subpopulation_pparg_whr_axis]]), **inversely** related to BMI-adjusted WHR and HOMA-IR[r1]
- **Trait association (CELLECT)**: hAd2 is significantly associated with **BMI-adjusted WHR** like every other human adipocyte subpopulation; **no** WAT cell type was associated with **BMI**[r1]
- **Ex vivo validation (57 ASPC differentiation cultures)**: **hAd2 is enriched in visceral ex vivo differentiation cultures** — visceral ASPC cultured for 14 days produce a culture enriched for hAd2 (and hAd6), while subcutaneous cultures are overrepresented for [[adipocyte_desaturating_elovl5_had4]][r1]
- **Recovery modality**: mature adipocytes — including hAd2 — are **absent from the Drop-seq SVF scRNA-seq libraries** (28,465 SAT single cells / 9 women) and recovered **only** by single-nucleus profiling ([[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]])[r1]

### Homo sapiens · Adipose tissue (VAT, obesity / BMI gradient)
- **No BMI shift reported for hAd2 itself**: the atlas reports **no major BMI effect** on human cell-type proportions overall in this cohort; the **largest obesity-linked compositional change** in human WAT is **hMac3 induction in VAT**, not a change in the hAd2 fraction ([[obesity_macrophage_expansion_depot_specific]])[r1]
- **Ex vivo culture as the functional readout**: the visceral bias of hAd2 is captured in **differentiation cultures**, not in an in vivo BMI gradient — the 14-day ASPC differentiations are the assay that makes the depot bias visible[r1]
- **Bulk deconvolution (METSIM, 331 men, SAT)**: total adipocyte abundance is **negatively correlated with BMI** while ASPC and myeloid cells correlate positively; METSIM is a **SAT-only** bulk reference, so it cannot test a VAT-restricted hAd2 proportion[r1]

## Distinguishing

- **vs [[adipocyte_white_subcutaneous_basal_had1]]**: the hard pair — both are "basal", both marker-poor, and both read as transcriptionally bland. Separation rests on **depot** (hAd2 ≈ 60% of VAT adipocyte nuclei; hAd1 ≈ 40% of SAT) and on the **ex vivo depot bias** (hAd2 enriched in visceral cultures, hAd1 partnered by hAd4 in subcutaneous cultures)[r1]. **Neither state has a single-gene gate.**
- **vs [[adipocyte_thermogenic_ebf2_had6]]**: hAd6 is the **other VAT-biased** adipocyte subpopulation, but it is marker-defined (`EBF2`/`ESRRG`/`PPARGC1A`, axon-guidance genes) and read as a thermogenic/beige-like state — do **not** merge the two VAT states; an `EBF2+` VAT adipocyte is hAd6, not hAd2[r1].
- **vs [[adipocyte_t2d_associated_agmo_had7]]**: hAd7 is `AGMO`/`TMEM195+`, ~1% of adipocytes, SAT-predominant and the strongest T2D-associated adipocyte; hAd2 is common and bland[r1].
- **vs [[adipocyte_lipogenic_dgat2_had3]]**: hAd3 is the `DGAT2`/`SREBF1`/`PNPLA3` lipogenic state with the highest `CFD` (adipsin) and adiponectin output; hAd2 is lipogenic-low[r1].
- **vs [[adipose_progenitor_pdgfra_alhg1a3_as1]] (ASPC)**: ASPCs are `PDGFRA+` stromal progenitors, not adipocytes; the visceral ASPC differentiation cultures that produce hAd2 are the **progenitor** compartment, while hAd2 is the differentiated product — do not conflate visceral ASPC enrichment with hAd2 enrichment[r1].
- **vs mouse visceral adipocytes ([[adipocyte_mouse_diet_subpopulations]])**: mouse mAd subpopulations show **little depot enrichment** and strong **diet** dependence — there is no mouse "visceral basal" counterpart; mouse adipocytes map **poorly** onto hAd1–hAd7 ([[cross_species_wat_mapping_concordance_divergence]])[r1].

## Annotation Pitfalls

- **Lowest specificity = weakest annotation**: hAd2 is the adipocyte subpopulation with the **fewest specific markers**, so its boundary against hAd1 and against the program-defined states is the least stable of the seven. Any cross-cohort re-annotation must be treated as **provisional** unless confirmed by the same depot-restricted clustering[r1].
- **Depot is not a cell-identity variable in the ontology sense**: the visceral bias of hAd2 is a **proportion** difference between depots, not a marker. Do **not** write `hAd2 = VAT adipocyte` — VAT also contains hAd6 and (rare) other states.
- **scRNA-seq SVF loses the whole compartment**: hAd2 cannot be quantified from collagenase/SVF scRNA-seq — the mature adipocyte is too large/fragile; a "0% adipocyte" scRNA-seq dataset is a technical artifact ([[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]])[r1].
- **Nuclear transcript depletion**: secreted and lipogenic transcripts read low in nuclei; absence is not negativity[r1].
- **<50-cell subclusters dropped** in the original clustering; hAd2 being a large, dominant VAT cluster means the analysis is well-powered for it **only** in the VAT-sequenced donors (paired SAT+VAT from 10 donors; SAT-only from 3 more)[r1].
- **`PPARG` is shared, not diagnostic**: `PPARG` is a pan-adipocyte-subpopulation selective gene — it cannot separate hAd2 from any other hAd state; use the subpopulation-level clustering ([[white_adipocyte_subpopulation_pparg_whr_axis]])[r1].
- **Human fasted vs mouse fed ad libitum**: state-level comparisons (e.g. insulin signaling) across species inherit this sampling difference[r1].

## References

- [r1] Emont, M. P., et al. (2022). A single-cell atlas of human and mouse white adipose tissue. Nature. 10.1038/s41586-022-04518-2 | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **Cluster label removal**: the paper's label `hAd2` is kept in `aliases`; the page `id` follows the cross-paper canonical form (`adipocyte_white_visceral_basal_had2`)[r1].
- **Granularity**: `cell_state` — a transcriptional state within the white adipocyte type; `cl_id: CL:0000448` (adipocyte) is shared by all hAd1–hAd7[r1].
- **`parent: null`**: sibling of the other human adipocyte states; the atlas does not define a lineage hierarchy among hAd1–hAd7[r1].
- **Companion pages (same atlas)**: [[adipocyte_white_subcutaneous_basal_had1]], [[adipocyte_lipogenic_dgat2_had3]], [[adipocyte_desaturating_elovl5_had4]], [[adipocyte_insulin_signaling_insr_had5]], [[adipocyte_thermogenic_ebf2_had6]], [[adipocyte_t2d_associated_agmo_had7]], [[adipocyte_mouse_diet_subpopulations]], [[beige_adipocyte_mad1c_prdm16_ucp1]], [[adipose_progenitor_pdgfra_alhg1a3_as1]].
- **Context page**: [[emont2022_human_mouse_wat_single_cell_atlas]].
- **Related features**: [[white_adipocyte_subpopulation_pparg_whr_axis]] (shared PPARG axis; WHR/HOMA-IR), [[obesity_macrophage_expansion_depot_specific]] (the dominant human VAT compositional change is hMac3, not adipocyte-subpopulation shift), [[cross_species_wat_mapping_concordance_divergence]].
- **Open questions**: (i) whether hAd2 is a genuine visceral state or the **depot-shifted projection** of the same basal state as hAd1 — the pair shares marker poverty and is separable only by depot-biased clustering; (ii) whether hAd2 proportion tracks visceral adiposity in an independent VAT cohort (the atlas cohort reports no BMI effect on proportions); (iii) whether hAd2 corresponds to a mouse visceral adipocyte state under chow.