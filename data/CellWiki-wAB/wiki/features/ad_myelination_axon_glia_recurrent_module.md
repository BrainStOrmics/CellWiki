---
id: ad_myelination_axon_glia_recurrent_module
type: feature
feature_kind: program
title: AD Recurrent Myelination / Axon-Glia Module (LINGO1, ERBB2IP, CNTNAP2, NEGR1, BEX1, NTNG1)
aliases:
  - AD myelination module
  - Axon-glia recurrent module (AD)
  - LINGO1 myelination module
  - AD recurrent myelination theme
modalities: [rna, spatial]
key_cells:
  - cortical_excitatory_neuron_ad_snrna_mathys
  - oligodendrocyte_ad_stress_oli0_cryab_qdpr
  - cortical_excitatory_neuron_ad_rich_ex4_lingo1
  - oligodendrocyte_progenitor_ad_opc1_mathys
---

# AD Recurrent Myelination / Axon-Glia Module

> The **dominant recurrent functional theme** in Mathys 2019: a set of axon–myelin genes whose perturbation **recurs across cell types** rather than being cell-type-private. The authors read this recurrence as a **shared regulatory response to maintain myelin integrity** across neurons and oligodendroglia — and hence as the more translational axis, because it is a *homogeneous* (multi-cell-type) response rather than a private one [r1].

## Composition / Mapping

- **`LINGO1`** — a **negative regulator of axonal survival, myelination and oligodendrocyte differentiation**; upregulated in **both excitatory neurons and oligodendrocytes**. This dual up-regulation is the archetypal cross-cell-type convergence and the paper's nominated therapeutic handle [r1]
- **`ERBB2IP`** — remyelination[r1]
- **`CNTNAP2`** — axon–myelin adhesion (contactin-associated protein-like 2)[r1]
- **`NEGR1`** — myelin-stimulated axonal outgrowth[r1]
- **`BEX1`** — axon regeneration[r1]
- **`NTNG1`** — neurite outgrowth (netrin-G1); **DOWN-regulated in `SLC17A7+` excitatory neurons**, confirmed by **RNA in situ hybridization (RNAscope)**[r1]
- **Related adhesion/outgrowth genes reported in the same theme**: `NRXN1` alongside `CNTNAP2`/`NEGR1`, perturbing axo-myelin adhesion and outgrowth [r1]
- **Carrier subsets**: `LINGO1` is a defining marker of the AD-enriched excitatory subset [[cortical_excitatory_neuron_ad_rich_ex4_lingo1]] (`LINGO1+ RASGEF1B+ SLC26A3+`), which correlates with amyloid, Braak, CERAD, NIA-Reagan and cognitive decline; the oligodendrocyte arm is carried by the AD-enriched [[oligodendrocyte_ad_stress_oli0_cryab_qdpr]] and by the broader oligodendrocyte lineage ([[oligodendrocyte]], [[oligodendrocyte_progenitor_ad_opc1_mathys]]) [r1]
- **Not a phase-restricted program**: unlike the late shared proteostasis module ([[ad_early_late_pathology_transcriptional_two_phase]]), this theme is defined by **cross-cell-type recurrence**, not by a pathology stage [r1]

## Cross-modal Behavior

- **RNA (`10x Chromium 3' v2 snRNA-seq`, postmortem BA10)**: the module is an snRNA observation; `LINGO1` up in Ex and Oli, `NTNG1` down in `SLC17A7+` neurons [r1]
- **Spatial (`RNAscope` in situ)**: `NTNG1` down-regulation in `SLC17A7+` neurons is **in situ-confirmed** — one of the study's few module-level spatial validations [r1]
- **RNA (`bulk ROSMAP`, n = 484)**: gene-level replication for candidates, but bulk cannot resolve the **cross-cell-type** structure (the point of the module is that the same gene changes in two lineages) [r1]
- **Orthogonal gene-level checks**: sorted NeuN+ RT-qPCR (5 of 6 candidate genes confirmed) and IHC for unrelated module members `CRYAB`/`QDPR` in AD white matter [r1]
- **Protein level not established**: `LINGO1` protein abundance in human AD cortex is **not** measured in this study — the convergence claim is transcript-level [r1]

## Specificity & Pitfalls

- **Recurrence is the claim, not cell-type specificity**: this module *breaks* the study's otherwise ~95% cell-type-specificity rule — treat it as the exception and do not use it as a cell-type marker panel [r1].
- **`LINGO1` is not an AD-exclusive or subset-exclusive marker**: it is up in two lineages; its presence cannot be used to assign excitatory vs oligodendroglial identity [r1].
- **Directional heterogeneity**: the module is defined by *direction per gene*, not a uniformly up program — `LINGO1`/`ERBB2IP`/`CNTNAP2`/`NEGR1`/`BEX1` are framed as up while `NTNG1` is **down**; do not summarize the module as "myelination genes upregulated" [r1].
- **Inference of intercellular coordination is not a mechanism**: "shared regulatory response" is inferred from recurrence across cell types in the same donors — no ligand–receptor, perturbation or cell-type-specific knockout evidence is presented [r1].
- **State vs abundance confound**: the Ex-arm carrier `Ex4` may be a new state or an expanded surviving population — see [[cell_state_vs_subtype_abundance_confound]] [r1].
- **Therapeutic nomination caveat**: the argument that homogeneous-response genes like `LINGO1` are more translational is an *interpretation*, explicitly a candidate rationale, not a tested result [r1].
- **`LINGO1` biology is direction-ambiguous**: as a negative regulator of axonal survival/myelin/oligodendrocyte differentiation, its **up**-regulation in AD is consistent with both a maladaptive block on repair and a compensatory brake — unresolved [r1].
- **Nuclear readout**: `LINGO1`/`NTNG1` quantification comes from nuclei; absence in a single nucleus is weak evidence (see [[snrna_10x_3p_v2_postmortem_pfc]]) [r1].
- **Subtype proportion caveat for OPC arm**: `Opc1` in the same lineage carries a neuronal/necrotic-death signature, not a myelination signature — do not conflate the oligodendrocyte-arm myelination program with the OPC-arm death-response signature [r1].

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- 主 context 页：[[mathys2019_ad_pfc_snrna_rosmap]]。
- **Why this page exists as a `feature` rather than per-gene pages**: the entity of interest is the **multi-gene, multi-cell-type program**, not any single gene — `LINGO1` in isolation is a plain marker and would not warrant its own page [r1].
- **Functional annotation source caveat**: the per-gene functions above (`LINGO1` negative regulator; `ERBB2IP` remyelination; `CNTNAP2` axon–myelin adhesion; `NEGR1` myelin-stimulated outgrowth; `BEX1` axon regeneration; `NTNG1` neurite outgrowth) are **prior-literature annotations cited by the paper**, not assays performed in this study [r1].
- **Niche-level reading**: the module is the basis for the claim of extensive neuron–glia interaction in AD cortex — a *myelin-integrity maintenance response* — and it links the myelin program back to synaptic maintenance via `NTNG1` in `SLC17A7+` neurons [r1].
- **Comparison point**: this is the one theme where the same gene changes in the same direction in two lineages; contrast with the APOE opposite-direction case (up in microglia, down in astrocytes) documented in [[cell_state_vs_subtype_abundance_confound]] [r1].
- 待补：per-gene effect sizes; the complete gene list of the module beyond the six featured genes; `LINGO1` protein-level (IHC/ELISA) confirmation in human AD; cell-type-resolved re-analysis in an independent AD snRNA cohort to test whether the cross-lineage recurrence replicates.