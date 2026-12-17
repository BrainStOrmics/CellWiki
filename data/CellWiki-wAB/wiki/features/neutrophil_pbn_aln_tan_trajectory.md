---
id: neutrophil_pbn_aln_tan_trajectory
type: feature
feature_kind: program
title: Neutrophil Trajectory — Peripheral Blood (PBN) → Adjacent Liver (ALN) → Tumour-Associated (TAN)
aliases: [PBN-ALN-TAN trajectory, neutrophil tissue trajectory, 11 neutrophil states, Neu_01_Neu_11]
modalities: [rna, chromatin]
key_cells: [neutrophil_pbn_s100a12_isg15_txnip, neutrophil_aln_ell2_ptgs2, neutrophil_tan_ifit1_pdl1, neutrophil_tan_spp1, neutrophil_tan_ccl4_chemokine, neutrophil_tan_apoa2_lipid]
---

# Neutrophil Trajectory — Peripheral Blood (PBN) → Adjacent Liver (ALN) → Tumour-Associated (TAN)

> An **ordered, tissue-restricted** differentiation gradient resolved across 11 human neutrophil states: circulating PBN states → liver-adjacent ALN states → tumour-associated TAN states, with each block occupying a distinct compartment and its own transcription-factor program.

## Composition / Mapping

**11 human neutrophil states (34,307 cells)** — each state is restricted to one of three compartments[r1]:

| Compartment | States | TR program | Position |
|---|---|---|---|
| **PBN** (peripheral blood) | [[neutrophil_pbn_s100a12_isg15_txnip|Neu_02_S100A12, Neu_03_ISG15, Neu_04_TXNIP]] | **SPI1**-high | root / circulating |
| **ALN** (adjacent liver, ≥ 2 cm) | [[neutrophil_aln_ell2_ptgs2|Neu_05_ELL2, Neu_06_PTGS2]] | **NFE2L2, CREM** active | intermediate |
| **TAN** (tumour) | Neu_01_MMP8, [[neutrophil_tan_apoa2_lipid|Neu_07_APOA2]], Neu_08_CD74, [[neutrophil_tan_ifit1_pdl1|Neu_09_IFIT1]], [[neutrophil_tan_spp1|Neu_10_SPP1]], [[neutrophil_tan_ccl4_chemokine|Neu_11_CCL4]] | **MAFG, BHLHE40, HES4** further activated | terminal |

- **Direction of the gradient**: PBN states carry secretory-vesicle and anti-pathogen signatures; ALN states are liver-adjacent intermediates; TAN states acquire tumour-reprogrammed programs (IFN-response, pro-tumour chemokine, SPP1, lipid metabolism)[r1]
- **Enrichment metric**: tissue-restriction is expressed as **Ro/e** (> 1 = enriched) per compartment; a state is called compartment-specific only when Ro/e > 1 there and < 1 elsewhere[r1]
- **Trajectory support**: pseudotime/ordering on the 11 states plus matched **ATAC-seq on FACS-sorted patient PBN / ALN / TAN neutrophils** — see [[tan_tf_regulon_reprogramming]][r1]
- **Terminal triad**: the last three TAN states (Neu_09/10/11) average **86.8% of TANs** and define the TIME-ISM myeloid module ([[tan_triad_ifit1_spp1_ccl4_prognostic]])[r1]
- **Mouse conservation**: 17,780 mouse neutrophils → 12 clusters with the same ordered tissue-restricted pattern; human Neu_09/10/11 ↔ mouse mNeu_10/11/12[r1]

## Cross-modal Behavior

- **Chromatin**: the trajectory is not an inference from RNA alone — accessibility at the same states' TF motifs confirms the SPI1 → NFE2L2/CREM → MAFG/BHLHE40/HES4 hand-off on independently sorted cells from the same compartments[r1]
- **Protein / spatial**: PD-L1 protein highest in Neu_09_IFIT1; secreted CCL4 highest for Neu_11_CCL4; mIHC places PD-L1+CD66B+ neutrophils next to PD-1+CD8+ T cells; ICC harbours more neutrophils than HCC[r1]
- **In vitro induction**: co-culture of human peripheral-blood neutrophils with HepG2 / HCCLM3 / MHCC97H (vs HEK293T) upregulates pro-angiogenesis and chemokine programs and most TAN subsets (**highest for Neu_11_CCL4**) while downregulating PBN/ALN subsets — i.e. tumour cells alone can push the trajectory forward[r1]
- **Recovery requirement**: only 14 patients have matched AL and PB, so the PBN → ALN → TAN axis is supported by a subset, not the whole cohort[r1]

## Specificity & Pitfalls

- **Ordered ≠ proven lineage**: the trajectory is an ordering plus TF-regulon concordance; no in vivo fate-mapping or barcoding was performed. Treat "PBN → ALN → TAN" as a state gradient, not a demonstrated differentiation path[r1]
- **Compartment, not clone, defines the state**: tissue restriction is by Ro/e; a blood neutrophil in a tumour sample is not thereby a TAN[r1]
- **Blood-state naming is not exhaustive**: only matched blood/AL from 14 patients, so `Neu_02/03/04` and `Neu_05/06` are defined against a small reference — absence of a blood state in other cohorts is not evidence of absence[r1]
- **Two `IFIT1+` states, different compartments**: [[neutrophil_pbn_s100a12_isg15_txnip|Neu_03_ISG15]] (blood) vs [[neutrophil_tan_ifit1_pdl1|Neu_09_IFIT1]] (tumour) differ in `CD274`/PD-L1 — see the conflict note below[r1]
- **Anti-Ly6G does not empty the endpoint**: mouse mNeu_09_Apoa2 (human Neu_07_APOA2 counterpart) expands after depletion, so "TAN" as a bulk label is not uniformly depletable ([[anti_ly6g_neutrophil_depletion_mouse]])[r1]
- **Neutrophil-adapted pipeline required**: standard PBMC-grade thresholds erase these states ([[low_transcript_immune_cell_clustering_parameters]])[r1]
- **Nomenclature is paper-local**: `Neu_01..Neu_11` are this cohort's IDs; map by markers + compartment when annotating other datasets[r1]

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **Why three compartments matter**: the trajectory is the only reason this cohort can separate "tumour-reprogrammed" from "circulating interferon-stimulated" neutrophils — the single most important annotation pitfall of the dataset.
- **Known internal tension**: the paper treats `IFIT1`-high TANs and `ISG15`-high blood neutrophils as distinct states while both are interferon-stimulated; the discriminating axis is compartment + `CD274` (see `contradictions.md`).
- **Toolkit links**: [[tan_tf_regulon_reprogramming]], [[tan_triad_ifit1_spp1_ccl4_prognostic]], [[time_subtype_cellular_modules_cm1_cm5]], [[liver_cancer_time_timelaser_xue2022]].