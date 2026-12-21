---
id: ad_early_late_pathology_transcriptional_two_phase
type: feature
feature_kind: program
title: AD Early-vs-Late Pathology Two-Phase Program (cell-type-specific early; shared HSP90AA1/HSPA1A/HSPB1/CRYAB proteostasis late)
aliases:
  - AD two-phase transcriptional program
  - Early-vs-late AD pathology program
  - AD late proteostasis collapse module
  - AD shared stress module
modalities: [rna]
key_cells:
  - cortical_excitatory_neuron_ad_snrna_mathys
  - cortical_interneuron_ad_snrna_mathys
  - astrocyte_ad_reactive_ast1_clu_glul
  - oligodendrocyte_ad_stress_oli0_cryab_qdpr
  - microglia_ad_associated_mic1_apoe_c1qb
---

# AD Early-vs-Late Pathology Two-Phase Program

> Mathys 2019's **graded pathology stratification** separates two transcriptional regimes: at **early pathology** (amyloid-burden-dominant, modest tangles / little cognitive impairment) perturbations are overwhelmingly **cell-type-private**; at **late pathology** (high amyloid + tangles + global pathology + cognitive impairment) a **convergent upregulated proteostasis/stress program** appears across cell types (`HSP90AA1`, `HSPA1A`, `HSPB1`, `CRYAB`, plus autophagy and apoptosis signatures). **Downregulated genes remain cell-type-specific at both stages** — convergence is one-directional [r1].

## Composition / Mapping

- **Phase 1 — early pathology (private)**: DEGs are cell-type-specific and already detectable at low pathology burden; the neuron-down / glia-up axis ([[cortical_excitatory_neuron_ad_snrna_mathys]] ~75% down, [[cortical_interneuron_ad_snrna_mathys]] ~95% down, glia majority up) is present in this stratum [r1]
- **Phase 2 — late pathology (convergent up)**: shared upregulated module across cell types, dominated by **chaperone / small heat-shock proteostasis** genes — `HSP90AA1`, `HSPA1A`, `HSPB1`, `CRYAB` — with accompanying **autophagy** and **apoptosis** signatures [r1]
- **Asymmetry of convergence**: **only the upregulated arm converges**; the downregulated arm stays cell-type-specific even in the late stratum [r1]
- **Carrier cells**: `CRYAB` is also a marker of the AD-enriched oligodendrocyte subset [[oligodendrocyte_ad_stress_oli0_cryab_qdpr]] (IHC-validated in AD white matter) — i.e. the late shared module is legible as a *state* marker in at least one subset [r1]
- **Module-level corroboration**: the late shared stress program is distinct from the gene-trait modules built on pathology correlation ([[ad_gene_trait_module_m7_microglia_m3_neuronal]]) — the latter are per-cell-type correlated modules, this page is a *stratification-defined* stage contrast [r1]
- **Pathology measure caveat**: the stratification uses a composite of amyloid, tangle/Braak, CERAD, NIA-Reagan and cognitive impairment; no single molecular readout defines the boundary [r1]

## Cross-modal Behavior

- **RNA (`10x Chromium 3' v2 snRNA-seq`, postmortem BA10)**: the two-phase structure is an snRNA observation — the phased contrast is built on **nuclear** transcriptomes (see [[snrna_10x_3p_v2_postmortem_pfc]]) [r1]
- **RNA (`bulk ROSMAP`, n = 484)**: bulk replication supports individual genes of the stress module, but **bulk cannot recover the phase structure** because it lacks cell-type resolution — a shared late program and a cell-type-private early program are both collapsed into one average [r1]
- **Protein / in situ**: `CRYAB` (a late-module member) is validated at protein level by **immunohistochemistry in AD white matter**, alongside `QDPR` [r1]
- **Orthogonal gene-level check**: sorted **NeuN+ RT-qPCR** and **RNAscope** were used for candidate validation (5 of 6 genes confirmed) — these validate genes, not the phase architecture [r1]

## Specificity & Pitfalls

- **Phase ≠ severity gradient**: the two-phase structure is not a monotone dose-response — the observation is a **change in the *kind* of program** (private → shared), not merely more DEGs. Do not reduce it to "more pathology, more DEGs" [r1].
- **Convergence is one-directional**: reading "late AD is a shared response" as covering *both* up- and down-regulated genes is a misreading — down-regulated genes remain cell-type-specific [r1].
- **`CRYAB`/heat-shock up is not a cell-type marker**: the late module is shared, so an `HSPA1A+`/`CRYAB+` cell cannot be assigned a lineage from the module alone; use the lineage gating on the corresponding cell-identity pages [r1].
- **State vs abundance confound**: a shared late module could in part reflect **differential subtype abundance** (expanded stress-state subsets) rather than a per-cell state transition — see [[cell_state_vs_subtype_abundance_confound]] [r1].
- **Direction of effect unresolved**: whether proteostasis upregulation is protective compensation or a readout of collapse is not determined by this design [r1].
- **Power asymmetry**: low-abundance glial types yield fewer DEGs, so the apparent absence of an early-phase glial program may be underpowered rather than absent [r1].
- **Postmortem confound controlled, not eliminated**: PMI- and age-at-death-derived modules were **orthogonal** to the AD-pathology modules (a negative control), which supports — but does not prove — the disease-specificity of the phase contrast [r1].
- **Sex interacts with the early phase**: the amyloid-driven global neuronal downregulation at low burden is far stronger in females (Ex −0.272, In −0.225) than males (Ex ≈ −0.01) — see [[ad_sex_dimorphic_transcriptional_response]] [r1].

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- 主 context 页：[[mathys2019_ad_pfc_snrna_rosmap]]。
- **Cohort design that makes this page possible**: 24 AD-pathology vs 24 no-pathology among 48 sex-balanced, age-matched ROSMAP individuals, with the pathology axis **graded** (early amyloid-dominant vs late amyloid+tangle+global+cognitive) — a binary AD-vs-control contrast could not have separated the phases [r1].
- **Module membership** (as reported): upregulated late module — `HSP90AA1`, `HSPA1A`, `HSPB1`, `CRYAB`; co-reported pathway signatures — autophagy, apoptosis [r1]. The full gene list is not transcribed here.
- **Related pages**: [[ad_myelination_axon_glia_recurrent_module]] (the other recurrent cross-cell-type theme, which is *not* phase-restricted but axon–myelin-directed); [[ad_gene_trait_module_m7_microglia_m3_neuronal]] (per-cell-type pathology-correlated modules).
- 待补：per-cell-type gene lists for each phase; the exact early/late donor assignment table; whether the late shared module is also detectable in grey-matter-only vs white-matter-only sampling; protein-level validation of `HSP90AA1`/`HSPA1A`/`HSPB1` (only `CRYAB` has IHC in this study).