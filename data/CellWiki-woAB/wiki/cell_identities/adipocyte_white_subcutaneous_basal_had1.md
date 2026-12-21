---
id: adipocyte_white_subcutaneous_basal_had1
type: cell_identity
granularity: cell_state
title: Human White Adipocyte hAd1 — Subcutaneous Basal Adipocyte (~40% of SAT adipocyte nuclei; few specific markers; LDL-associated)
aliases: [hAd1, hAd-1, Ad1, Human adipocyte subpopulation 1, SAT basal adipocyte, subcutaneous basal white adipocyte, human WAT hAd1]
cl_id: CL:0000448
parent: null
confused_with: [adipocyte_white_visceral_basal_had2, adipocyte_lipogenic_dgat2_had3, adipocyte_desaturating_elovl5_had4, adipocyte_insulin_signaling_insr_had5, adipocyte_thermogenic_ebf2_had6]
core_signature:
  rna:
    pos: [PPARG]
    lo: [DGAT2, SREBF1, PNPLA3, ELOVL5, INSR]
    neg: [AGMO, EBF2]
---

# Human White Adipocyte hAd1 — Subcutaneous Basal Adipocyte

> Subcutaneous-predominant **"basal" white adipocyte** of the Emont 2022 human WAT atlas: ~**40% of SAT adipocyte nuclei** but only a small fraction of VAT adipocyte nuclei, carrying **few subpopulation-specific marker genes** — the most poorly discriminated of the seven human adipocyte subpopulations.

## Contexts

### Homo sapiens · Adipose tissue (SAT, healthy, flash-frozen sNuc-seq)
- **RNA** (`10x 3' v3.1 sNuc-seq`, flash-frozen SAT/VAT, 137,684 nuclei / 13 donors – 10 women, 3 men): the hAd1 identity rests on **relative enrichment** rather than a defining single marker; the subpopulation is resolved as one of **7 human adipocyte subpopulations (hAd1–hAd7)** inside the whole-tissue adipocyte compartment[r1]
- **Depot distribution**: **SAT-predominant** — hAd1 accounts for roughly **40% of nuclei in the subcutaneous adipocyte compartment** and is **not** the dominant VAT adipocyte; the VAT counterpart is [[adipocyte_white_visceral_basal_had2]] (~60% of VAT adipocyte nuclei)[r1]
- **Shared adipocyte backbone**: all seven human adipocyte subpopulations share a selective-gene set dominated by **`PPARG`** — read as the shared PPARG axis of adipocyte identity ([[white_adipocyte_subpopulation_pparg_whr_axis]])[r1]
- **`PPARG` polarity**: `PPARG` is **inversely related to BMI-adjusted WHR and HOMA-IR**, and WHR-associated `PPARG` SNPs also associate with `PPARG` mRNA and HOMA-IR[r1]
- **Trait association (CELLECT, scATLAS × GWAS)**: **every** human adipocyte subpopulation including hAd1 is significantly associated with **BMI-adjusted WHR**; **no** WAT cell type — including hAd1 — was associated with **BMI**[r1]
- **LDL signal**: hAd1's selective genes are **positively correlated with LDL**, and hAd1 (lesser extent hAd4) reaches **near-significant** LDL heritability enrichment in CELLECT — the LDL side of the adipocyte genetic signal ([[adipocyte_desaturating_elovl5_had4]])[r1]
- **Expression axis**: hAd1 is a **"basal"** adipocyte — it does **not** carry the lipogenic `DGAT2`/`SREBF1`/`PNPLA3` program of [[adipocyte_lipogenic_dgat2_had3]], nor the desaturase `ELOVL5`/`FADS3` program of [[adipocyte_desaturating_elovl5_had4]], nor the insulin-signaling `INSR`/`IRS1`/`IRS2` program of [[adipocyte_insulin_signaling_insr_had5]][r1]
- **Ex vivo validation**: in **57 ASPC ex vivo differentiation cultures** hAd1 is largely outpaced by **hAd4**, which is **overrepresented in subcutaneous cultures** — hAd4 is the ex vivo outpopulation partner of hAd1 in the subcutaneous context[r1]
- **Recovery modality**: mature adipocytes are **absent from the Drop-seq SVF scRNA-seq libraries** (collagenase-dissociated, 28,465 SAT single cells / 9 women) and are recovered **only** by single-nucleus profiling ([[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]])[r1]

### Homo sapiens · Adipose tissue (SAT / VAT, bulk deconvolution — METSIM, 331 men)
- **Bulk deconvolution**: hAd1 is used as one of the reference adipocyte subpopulations in the **METSIM** SAT bulk deconvolution; total adipocyte abundance is **negatively correlated with BMI**, while ASPCs and myeloid cells correlate positively[r1]
- **Interpretation limit**: the negative BMI correlation is a **total adipocyte compartment** readout, not an hAd1-specific one — hAd1 subpopulation proportions are not shown to move with BMI in this cohort[r1]

## Distinguishing

- **vs [[adipocyte_white_visceral_basal_had2]]**: the two "basal" adipocyte states are **the most difficult pair in the atlas** — both carry few specific markers and both read as functionally bland. The discriminator is **depot** (hAd1 ≈ 40% of SAT adipocyte nuclei; hAd2 ≈ 60% of VAT adipocyte nuclei) plus the ex vivo differentiation bias (hAd2 is enriched in visceral cultures)[r1]. **Do not** call an hAd1/hAd2 identity from a single gene — the two are separated at the subpopulation level by the whole-tissue sNuc-seq clustering, not by a canonical marker.
- **vs [[adipocyte_lipogenic_dgat2_had3]]**: hAd3 carriers of `DGAT2`/`SREBF1`/`PNPLA3` and the highest `CFD` (adipsin) + adiponectin output; hAd1 is **lipogenic-low** and cannot be separated on `ADIPOQ` alone since it is a pan-adipocyte transcript[r1].
- **vs [[adipocyte_desaturating_elovl5_had4]]**: hAd4 is the `ELOVL5`/`FADS3` desaturation state, IHC-validated for `GRIA4` and `PGAP1`, and is the **subcutaneous ex vivo outpopulation partner** of hAd1[r1].
- **vs [[adipocyte_insulin_signaling_insr_had5]]**: hAd5 is the `INSR`/`IRS1`/`IRS2` state with the highest lipolytic:lipogenic ratio and a proportion that **rises with BMI** — a BMI-correlated axis hAd1 does not show[r1].
- **vs [[adipocyte_thermogenic_ebf2_had6]] / [[adipocyte_t2d_associated_agmo_had7]]**: hAd6 (`EBF2`/`ESRRG`/`PPARGC1A`) and hAd7 (`AGMO`/`TMEM195`) are both **VAT- and SAT-skewed respectively but marker-defined** subpopulations, unlike the marker-poor hAd1[r1].
- **vs mouse white adipocytes ([[adipocyte_mouse_diet_subpopulations]])**: mouse mAd1–mAd6 do **not** map onto human hAd1–hAd7 — mouse adipocyte subpopulations are **diet**-structured (chow vs HFD) with little depot enrichment, and their ortholog mapping to the human adipocyte subpopulations is poor[r1]. hAd1 has **no established mouse counterpart**; see [[cross_species_wat_mapping_concordance_divergence]].

## Annotation Pitfalls

- **"Basal" is not a marker-defined state**: hAd1 has the **fewest subpopulation-specific genes** among the human adipocyte subpopulations — it is best read as the SAT-default adipocyte cluster left over when the program-defined states (hAd3 lipogenic, hAd4 desaturating, hAd5 insulin-signaling, hAd6 thermogenic, hAd7 AGMO+) are partitioned out[r1]. Any hAd1 call must be **depot-aware** and made from the sNuc-seq clustering, not from a gene gate.
- **sNuc-seq is mandatory**: adipocytes are lost in the Drop-seq SVF scRNA-seq libraries (collagenase digestion of large, fragile mature adipocytes) — an hAd1 proportion of 0 in a scRNA-seq dataset is a **technical loss**, not biology ([[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]])[r1].
- **Nuclear readout**: `ADIPOQ`, `LEP` and other secreted/lipid-droplet transcripts are depleted in nuclear libraries; absence is not negativity[r1].
- **<50-cell subclusters were discarded** in the original clustering, so rare adipocyte states (cf. hAd7 at ~1%) are at the detection limit; hAd1 being a large cluster is not evidence of stability under other cohorts[r1].
- **The lipoprotein signal is a correlation, not causality**: the LDL association for hAd1's selective genes is a **CELLECT heritability correlation / near-significance**, and the authors report **no** WAT cell type associated with BMI at all — do not promote hAd1 to a causal LDL locus[r1].
- **Donor sampling**: human sNuc-seq is 10 women + 3 men, paired SAT+VAT from 10 donors plus SAT-only from 3 — sex and depot balance constrain any proportion claim; human samples were **fasted** while mice were fed ad libitum (state-level divergence)[r1].
- **Ambient RNA / mito% / Scrublet filtering** was applied; residual ambient adipocyte transcripts can inflate apparent adipocyte programs in neighbouring stromal clusters[r1].

## References

- [r1] Emont, M. P., et al. (2022). A single-cell atlas of human and mouse white adipose tissue. Nature. 10.1038/s41586-022-04518-2 | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **Cluster label removal**: the paper's label `hAd1` is kept in `aliases`; the page `id` follows the cross-paper canonical form (`adipocyte_white_subcutaneous_basal_had1`)[r1].
- **Granularity**: `cell_state` — hAd1 is a **transcriptional state within the white adipocyte type** (a subset of adipocyte nuclei), not a distinct lineage; `cl_id: CL:0000448` (adipocyte) is the shared ontology term for all hAd1–hAd7[r1].
- **`parent: null`**: all human white-adipocyte states are siblings under the adipocyte type rather than a nested hierarchy; the atlas does not establish a lineage relationship among hAd1–hAd7[r1].
- **Companion pages (same atlas)**: [[adipocyte_white_visceral_basal_had2]], [[adipocyte_lipogenic_dgat2_had3]], [[adipocyte_desaturating_elovl5_had4]], [[adipocyte_insulin_signaling_insr_had5]], [[adipocyte_thermogenic_ebf2_had6]], [[adipocyte_t2d_associated_agmo_had7]], [[adipocyte_mouse_diet_subpopulations]], [[beige_adipocyte_mad1c_prdm16_ucp1]], [[adipose_progenitor_pdgfra_alhg1a3_as1]].
- **Context page**: [[emont2022_human_mouse_wat_single_cell_atlas]].
- **Related features**: [[white_adipocyte_subpopulation_pparg_whr_axis]] (shared PPARG/WHR/HOMA-IR axis), [[cross_species_wat_mapping_concordance_divergence]] (adipocyte cross-species discordance), [[adipocyte_angiogenic_jag1_vegfc_notch3_kdr_axis]] (obesity-induced adipocyte–endothelial signaling).
- **Open questions**: (i) whether hAd1/hAd2 are genuinely two states or a **depot-driven projection** of one basal state (they are separated only by depot-biased clustering and ex vivo culture bias); (ii) whether hAd1's LDL-associated selective genes replicate in an independent WAT cohort with measured lipids; (iii) whether human hAd1 maps to any mouse mAd subpopulation.