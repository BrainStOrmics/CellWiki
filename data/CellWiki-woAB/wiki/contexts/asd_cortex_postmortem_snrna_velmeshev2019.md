---
id: asd_cortex_postmortem_snrna_velmeshev2019
type: context
title: ASD Postmortem Prefrontal + Anterior Cingulate Cortex snRNA-seq Cohort (Velmeshev 2019; 104,559 nuclei)
species: Homo sapiens
tissue: Cerebral cortex
uberon_id: UBERON:0000956
aliases:
  - Velmeshev 2019 ASD cortex snRNA-seq
  - ASD PFC + ACC snRNA-seq cohort
  - autism.cells.ucsc.edu
conditions: [normal, autism_spectrum_disorder, sporadic_epilepsy]
---

# ASD Postmortem Prefrontal + Anterior Cingulate Cortex snRNA-seq Cohort

> 10x Genomics droplet **snRNA-seq** atlas of **postmortem human cortex** — prefrontal cortex (PFC) and anterior cingulate cortex (ACC) — comparing **15 ASD** donors (ASD **without intellectual disability**) with **16 controls**, plus an independent **sporadic-epilepsy** comparator cohort (8 PFC + 7 age-matched controls). **104,559 nuclei**, **17 cell types**, **692 cell-type-specific DEG events / 513 unique DEGs** [r1].

## Spatial Compartments

- **Neocortical layers 2/3 and 4 (supra-/granular layers)**: the two largest ASD DEG burdens; cortico-cortical processing stream [[cortical_excitatory_l23_velmeshev_asd]], [[cortical_excitatory_l4_velmeshev_asd]] [r1]
- **Neocortical layers 5/6 (infragranular)**: split by projection target — cortico-cortical [[cortical_excitatory_l56_cc_velmeshev_asd]] vs corticofugal [[cortical_excitatory_l56_cf_velmeshev_epilepsy]] [r1]
- **GABAergic interneuron compartment (dispersed across layers)**: [[cortical_interneuron_vip_velmeshev_asd]], [[cortical_interneuron_sst_velmeshev_asd]], [[cortical_interneuron_pvalb_velmeshev_epilepsy]] [r1]
- **NRGN+ glutamatergic population**: resolved as a standalone type in this taxonomy, ISH-validated — [[nrgn_cortical_neuron_velmeshev]] [r1]
- **Glial compartment (protoplasmic astrocyte domain + microglial surveillance)**: [[protoplasmic_astrocyte_asd_activated]], [[microglia_asd_activated_velmeshev]]; **protoplasmic astrocyte density is increased in ASD, confirmed by in situ hybridization** [r1]
- **Vascular reference compartment**: endothelial cells were retained as a clustering reference, not as an ASD-affected population [r1]

## Cell Roster

### normal (control cortex, ages 4–22 yr)
- **Excitatory neuron**: [[cortical_excitatory_l23_velmeshev_asd]] (L2/3), [[cortical_excitatory_l4_velmeshev_asd]] (L4), [[cortical_excitatory_l56_cc_velmeshev_asd]] (L5/6-CC), [[cortical_excitatory_l56_cf_velmeshev_epilepsy]] (L5/6-CF), [[nrgn_cortical_neuron_velmeshev]] (NRGN+) [r1]
- **Inhibitory interneuron**: [[cortical_interneuron_vip_velmeshev_asd]] (VIP+), [[cortical_interneuron_sst_velmeshev_asd]] (SST+), [[cortical_interneuron_pvalb_velmeshev_epilepsy]] (PV+) [r1]
- **Glia**: [[protoplasmic_astrocyte_asd_activated]] (protoplasmic astrocyte, multiple subtypes), [[microglia_asd_activated_velmeshev]] [r1]

### autism_spectrum_disorder (ASD without intellectual disability; ~50% with seizure history)
- **Largest DEG burden**: [[cortical_excitatory_l23_velmeshev_asd]] — top DEG count under a downsampled, balanced analysis; top DEGs are **down-regulated**; one of the two cell types most predictive of ADI-R clinical severity (P < 0.05) [r1]
- **Second neuronal burden**: [[cortical_excitatory_l4_velmeshev_asd]] [r1]
- **Third burden / top non-neuronal, up-regulated**: [[microglia_asd_activated_velmeshev]] — activation genes + developmental transcriptional regulators [r1]
- **Up-regulated non-neuronal**: [[protoplasmic_astrocyte_asd_activated]] — developmental TF dysregulation, cell-motility up, amino acid transport dysregulation; **density increase ISH-confirmed** [r1]
- **Down-regulated neuronal, on the DEG list**: [[cortical_interneuron_vip_velmeshev_asd]] [r1]
- **Recurrently affected across patients**: [[cortical_excitatory_l23_velmeshev_asd]] and [[cortical_excitatory_l56_cc_velmeshev_asd]] — i.e. **convergence on cortico-cortical projection neurons**; the corticofugal population is **not** enriched [r1]
- **SFARI enrichment ranking**: L2/3 → L4 excitatory > VIP and SST interneurons [r1]
- **Depleted / Remodeled**: no significant compositional loss reported; the composition signal is the **astrocyte density increase** [r1]

### sporadic_epilepsy (comorbidity comparator; 8 PFC + 7 age-matched controls, 21,984 nuclei)
- **Enriched for epilepsy-comorbidity DEGs**: [[cortical_excitatory_l56_cf_velmeshev_epilepsy]] and [[cortical_interneuron_pvalb_velmeshev_epilepsy]] [r1]
- **Shared DEG fraction**: only **10%** of ASD cell-type-specific DEGs are shared overall; **20%** of L2/3 neuronal DEGs [r1]
- **ASD-specific remainder**: synaptic transmission, axon guidance, brain development [r1]

## Annotation Pitfalls

- **Nuclear dropout, not biology**: per-nucleus detection here is median **1,391 genes / 2,213 transcripts** at 86% sequencing saturation [r1]. `-GENE` at the single-nucleus level is weak evidence; require cluster-level negatives and cross-donor aggregation (see [[snrna_seq]]) [r1].
- **DEG burden is not a depth artifact**: DEG count does **not** correlate with the number of genes expressed per cell type (**r = 0.27, P = 0.3**); per-cell-type expressed-gene counts are uniform between ASD and control [r1]. Do not attribute the L2/3 > L4 > microglia ordering to differential capture.
- **Only 17% of DEGs are canonical cell-type markers**: ASD dysregulation hits predominantly **ubiquitously expressed** genes [r1]; marker-based reasoning about "which cell type is sick" is therefore a poor proxy for which cell types carry DEGs (see [[asd_cell_type_specific_degs_513]]).
- **Region must be tracked, not assumed**: PFC and ACC DEGs differ, and **layer 4 excitatory neuron representation differs between cortical regions** [r1] — an L4 cluster-level difference may be a sampling/regional effect rather than an ASD effect.
- **Seizure history is a confounder in ~50% of ASD donors** [r1]; the sporadic-epilepsy comparator exists precisely to separate primary pathogenesis from seizure activity (see [[asd_vs_sporadic_epilepsy_deg_dissociation]]).
- **Cluster identity was not batch-driven**: clusters were not driven by sample/batch, but the study does not publish a per-cell-type concordance score for all 17 types — treat cross-donor cluster matching as given, not independently audited [r1].
- **Effect sizes are smaller than bulk RNA-seq** [r1] — the same DEGs reproduce the pathways but at attenuated magnitude (see [[nuclear_cytoplasmic_asd_deg_concordance]]).
- **Small per-donor n for clinical correlation**: 15 ASD donors support the ADI-R correlation; that correlation is rank-based and per-patient, not a per-cell-type test (see [[asd_adi_r_severity_deg_correlation]]) [r1].
- **Severity genes are not the biggest DEGs**: do not read "largest fold change" as "clinically most relevant" [r1].

## References

- [r1] Velmeshev, D., Schirmer, L., Jung, D., Haeussler, M., Perez, Y., Mayer, S., ... & Kriegstein, A. R. (2019). Single-cell genomics identifies cell type-specific molecular changes in autism. Science, 364(6441), 685-689. | year: 2019 | if: 44.7 | weight: 41.2

## Notes

- **Public resource**: interactive browser at `autism.cells.ucsc.edu` (Data S1 = sample metadata, S2 = nucleus-level metadata, S3 = cluster marker genes, S4 = DEG tables, S5 = whole-exome variant calls) [r1].
- **Design**: 10x Genomics droplet snRNA-seq; 41 PFC/ACC samples (15 ASD, 16 control) plus the 29-sample epilepsy/control cohort; donors aged **4–22 years**, matched for age, sex, **RIN**, and **postmortem interval** (all comparisons P > 0.1) [r1].
- **Nucleus counts**: 104,559 total (52,556 control / 52,003 ASD) [r1].
- **Anchor page**: this context is the anchor for all Velmeshev 2019 cell-type and DEG entities in this batch — [[cortical_excitatory_l23_velmeshev_asd]], [[cortical_excitatory_l4_velmeshev_asd]], [[cortical_excitatory_l56_cc_velmeshev_asd]], [[cortical_excitatory_l56_cf_velmeshev_epilepsy]], [[cortical_interneuron_vip_velmeshev_asd]], [[cortical_interneuron_sst_velmeshev_asd]], [[cortical_interneuron_pvalb_velmeshev_epilepsy]], [[nrgn_cortical_neuron_velmeshev]], [[protoplasmic_astrocyte_asd_activated]], [[microglia_asd_activated_velmeshev]].
- **Anchor page for the DEG/analysis features**: [[asd_cell_type_specific_degs_513]], [[asd_adi_r_severity_deg_correlation]], [[asd_vs_sporadic_epilepsy_deg_dissociation]], [[asd_developmental_lineage_cascade_model]], [[nuclear_cytoplasmic_asd_deg_concordance]].
- **Inclusion restriction**: ASD donors **without intellectual disability** — conclusions do not transfer to ASD-with-ID cohorts [r1].
- **Cross-context lineage anchors**: [[cortical_excitatory_pseudolineage]] for the excitatory roster, [[forebrain_gabaergic_lineage]] for the interneuron roster, [[astrocyte]] and [[microglia]] for the glial roster, [[neuron]] for the NRGN+ population.
- 待补：donor-level covariate table (RIN/PMI/age per sample) has not been transcribed here; layer-4 regional proportions per PFC vs ACC; per-cell-type nucleus counts per donor.