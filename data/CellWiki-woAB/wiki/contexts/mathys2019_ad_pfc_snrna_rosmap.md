---
id: mathys2019_ad_pfc_snrna_rosmap
type: context
title: Alzheimer's Disease Prefrontal Cortex snRNA-seq Cohort (Mathys 2019; 48 ROSMAP individuals, 80,660 nuclei, 10x 3' v2)
species: Homo sapiens
tissue: Prefrontal cortex
uberon_id: UBERON:0000451
aliases:
  - Mathys 2019 AD PFC snRNA-seq
  - ROSMAP BA10 snRNA-seq cohort
  - Single-cell transcriptomic analysis of Alzheimer's disease (Nature 2019)
conditions: [normal, alzheimer_disease, early_pathology, late_pathology]
---

# Alzheimer's Disease Prefrontal Cortex snRNA-seq Cohort (Mathys 2019)

> Postmortem **Brodmann area 10 / prefrontal cortex** droplet **snRNA-seq** atlas of **48 ROSMAP individuals** (Religious Orders Study / Memory and Aging Project), split **24 AD-pathology vs 24 no-pathology**, sex-balanced (12F/12M) and age-matched (~86–87 y). **80,660 nuclei** obtained; **70,634 nuclei** retained after QC and doublet removal; resolved into **~6 major cell types and 40 subpopulations** (13 Ex, 12 In, 4 Ast, 5 Oli, 3 Opc, 4 Mic, plus End and Per). Cohort page for all Mathys 2019 entities [r1].

## Spatial Compartments

- **Cortical grey matter — excitatory compartment**: [[cortical_excitatory_neuron_ad_snrna_mathys]] (13 subpopulations, dominated by `NRGN+`/`SLC17A7+` neurons); AD-enriched subset [[cortical_excitatory_neuron_ad_rich_ex4_lingo1]] [r1]
- **Cortical grey matter — inhibitory compartment**: [[cortical_interneuron_ad_snrna_mathys]] (`GAD1+`; 12 subpopulations), dispersed across layers rather than laminarly organized in this cohort's annotation [r1]
- **Grey/white matter astroglial domain**: [[astrocyte]] with the AD-enriched reactive subset [[astrocyte_ad_reactive_ast1_clu_glul]] [r1]
- **White matter — myelin compartment**: [[oligodendrocyte]] with the AD-enriched stress subset [[oligodendrocyte_ad_stress_oli0_cryab_qdpr]]; immature/tapering lineage compartment [[oligodendrocyte_progenitor_ad_opc1_mathys]] [r1]
- **Parenchymal immune niche**: [[microglia]] with the AD-enriched MHC-II-high subset [[microglia_ad_associated_mic1_apoe_c1qb]] [r1]
- **Vascular compartment (major-type reference only)**: [[endothelial_neuron_vascular_ad_pfc]] and pericyte (`ITI+`) were retained as major-type anchors; no AD-affected vascular subpopulation is claimed [r1]
- **Recurrent axon–myelin interface** (spanning Ex–Oli, not a distinct anatomical layer): [[ad_myelination_axon_glia_recurrent_module]] [r1]

## Cell Roster

### normal (no-pathology; 24 individuals, pathology-free at autopsy)
- **Excitatory neuron**: [[cortical_excitatory_neuron_ad_snrna_mathys]] (13 subpopulations); male-enriched no-pathology subsets `Ex6` [r1]
- **Inhibitory neuron**: [[cortical_interneuron_ad_snrna_mathys]] (12 subpopulations); male-enriched no-pathology subset `In2` [r1]
- **Astrocyte**: [[astrocyte]] (4 subpopulations); male-enriched no-pathology subset `Ast0` [r1]
- **Oligodendrocyte**: [[oligodendrocyte]] (5 subpopulations); male-enriched no-pathology subset `Oli1` [r1]
- **OPC**: [[oligodendrocyte_progenitor_ad_opc1_mathys]] (3 subpopulations in total)
- **Microglia**: [[microglia]] (4 subpopulations)
- **Vascular**: [[endothelial_neuron_vascular_ad_pfc]], pericyte (`ITI+`) [r1]

### alzheimer_disease (24 AD-pathology individuals; graded axis)
- **Expanded / emergent, AD-rich**: [[cortical_excitatory_neuron_ad_rich_ex4_lingo1]] (`LINGO1+ RASGEF1B+ SLC26A3+`; correlates with amyloid, Braak, CERAD, NIA-Reagan and cognitive decline; **female-enriched**) [r1]
- **Expanded / emergent, AD-rich**: [[astrocyte_ad_reactive_ast1_clu_glul]] (`CLU+ GLUL+`; female-enriched), [[oligodendrocyte_ad_stress_oli0_cryab_qdpr]] (`CRYAB+ QDPR+ CADM2+ NLGN1+`; female-enriched; IHC-validated), [[microglia_ad_associated_mic1_apoe_c1qb]] (`CD74+ HLA-DRB1+ C1QB+ CD14+ APOE+`; female-enriched) [r1]
- **Expanded / emergent, AD-rich**: AD-rich inhibitory subpopulation In0 (protein folding / stability markers), [[oligodendrocyte_progenitor_ad_opc1_mathys]] (markers of neuronal/necrotic death) [r1]
- **Delta — neurons repress**: excitatory neurons are **~75% DOWN**-regulated, inhibitory neurons **~95% DOWN** — a coherent loss-of-function program, already visible at low pathology burden [r1]
- **Delta — glia activate**: astrocytes, oligodendrocytes and microglia are **majority UP**-regulated [r1]
- **Delta — cumulative**: **1,031 unique DEGs** across major cell types with **~95% cell-type specificity** (see [[cell_state_vs_subtype_abundance_confound]] for what this specificity does *not* license) [r1]

### early_pathology (amyloid-burden-dominant; modest tangles / cognitive impairment)
- **Private, cell-type-specific perturbations** dominate the early stratum — see [[ad_early_late_pathology_transcriptional_two_phase]] [r1]
- **Already present at low burden**: the neuron-down / glia-up axis is detectable before the late-pathology stratum [r1]
- **Sex axis at this stratum**: female nuclei show strong amyloid-driven global neuronal downregulation (Ex median correlation −0.272; In −0.225) vs males (Ex ≈ −0.01) — see [[ad_sex_dimorphic_transcriptional_response]] [r1]

### late_pathology (high amyloid + tangles + global pathology + cognitive impairment)
- **Convergent, shared upregulated proteostasis/stress program** across cell types: `HSP90AA1`, `HSPA1A`, `HSPB1`, `CRYAB`, plus autophagy and apoptosis signatures — see [[ad_early_late_pathology_transcriptional_two_phase]] [r1]
- **Downregulated genes remain cell-type-specific even late** [r1]
- **Gene-trait modules**: microglial `M7` positively tracks pathology; neuronal `M3` negatively tracks pathology and overlaps cognition genes — see [[ad_gene_trait_module_m7_microglia_m3_neuronal]] [r1]

## Annotation Pitfalls

- **State vs abundance is not identifiable here**: composition-based snRNA-seq cannot distinguish a genuine new cell state from differential subtype abundance/vulnerability — e.g. `Ex4` may be a new state or an expanded surviving population. See [[cell_state_vs_subtype_abundance_confound]] [r1].
- **Nuclear readout, not whole-cell**: BA10 libraries are **nuclei**, so the nuclear-vs-cellular read-composition caveat applies; differential intronic content and lower per-nucleus gene detection mean single-nucleus negatives are weak evidence (see [[snrna_10x_3p_v2_postmortem_pfc]], [[snrna_seq]]) [r1].
- **Power is abundance-dependent**: DEG counts are systematically smaller for the low-abundance glial types (fewer nuclei per donor → weaker calls). Absence of a glial DEG is not evidence of glial sparing [r1].
- **Bulk cannot recover opposite-direction changes**: bulk tissue is dominated by excitatory-neuron and oligodendrocyte signal with microglia underrepresented, and cannot resolve `APOE` being **up in microglia** but **down in astrocytes**. Any bulk-only replication of these genes must be read as net-signal [r1].
- **Cross-species microglia mapping is insufficient**: [[microglia_ad_associated_mic1_apoe_c1qb]] overlaps mouse disease-associated microglia (DAM) and aged human microglia **but is distinct from both**, carrying human AD genes (`APOE`, `C1QB`, `CD14`) a mouse-DAM reference would not capture [r1].
- **Postmortem confounders were controlled, not ignored**: gene modules built from **postmortem interval** and **age at death** were **orthogonal** to the clinically measured AD-pathology modules — a negative control supporting disease-specificity of `M7`/`M6`/`M3` [r1].
- **Sex is a composition and a direction axis, not a covariate**: female over-representation in `Ex4/Ast1/Oli0/Mic1` and male over-representation in `Ex6/In2/Ast0/Oli1` must be reported alongside directional differences (see [[ad_sex_dimorphic_transcriptional_response]]) [r1].
- **Pathology axis is graded, not binary**: the 24-vs-24 split is only the primary contrast; the early/late stratification is what separates private from shared programs. Collapsing the cohort to AD-vs-control loses the two-phase structure [r1].
- **Direction of effect is unresolved**: for any module, whether a gene is neuroprotective or pathogenic, responding or driving, is not determined by this design [r1].

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Orthogonal validation chain** (each a separate evidence tier, do not merge): (1) **RT-qPCR in FACS-sorted NeuN+ nuclei**, 5 of 6 candidate genes confirmed; (2) **bulk ROSMAP cohort, n = 484**; (3) **RNA in situ hybridization (RNAscope)** — e.g. `NTNG1` down in `SLC17A7+` neurons; (4) **immunohistochemistry** — `CRYAB` and `QDPR` in AD white matter; (5) **MRI white-matter hyperintensity, n = 505** correlated with cognition in females [r1].
- **Cohort provenance**: all 48 donors are ROSMAP participants — the same cohort that supplies the bulk n = 484 validation set, so the bulk validation is **not an independent cohort**, it is a larger sample from the same study population [r1].
- **Analytic backbone**: hg38 alignment, 200-UMI cutoff, Scanpy preprocessing, PCA → kNN → spectral Louvain clustering (see [[snrna_10x_3p_v2_postmortem_pfc]]) [r1].
- **Anchor page** for the Mathys 2019 cell-identity entities: [[cortical_excitatory_neuron_ad_snrna_mathys]], [[cortical_excitatory_neuron_ad_rich_ex4_lingo1]], [[cortical_interneuron_ad_snrna_mathys]], [[astrocyte_ad_reactive_ast1_clu_glul]], [[oligodendrocyte_ad_stress_oli0_cryab_qdpr]], [[oligodendrocyte_progenitor_ad_opc1_mathys]], [[microglia_ad_associated_mic1_apoe_c1qb]], [[endothelial_neuron_vascular_ad_pfc]].
- **Anchor page for the program/physics features**: [[ad_early_late_pathology_transcriptional_two_phase]], [[ad_myelination_axon_glia_recurrent_module]], [[ad_sex_dimorphic_transcriptional_response]], [[ad_gene_trait_module_m7_microglia_m3_neuronal]], [[cell_state_vs_subtype_abundance_confound]].
- **Cross-context lineage anchors**: [[cortical_excitatory_pseudolineage]] (excitatory), [[forebrain_gabaergic_lineage]] (inhibitory), [[astrocyte]], [[oligodendrocyte]], [[microglia]], [[endothelial_cell]].
- **Subpopulation label convention**: the paper's cluster labels (`Ex0`–`Ex12`, `In0`–`In11`, `Ast0`–`Ast3`, `Oli0`–`Oli4`, `Opc0`–`Opc2`, `Mic0`–`Mic3`) are kept in each cell-identity page's `aliases`; they are **not** used as page `id`.
- 待补：donor-level covariate table (per-sample pathology score, RIN, PMI, age at death, sex); per-subpopulation nucleus counts per donor; the full 40-subpopulation marker table; layer assignment for the Ex subpopulations (not reported in this annotation).