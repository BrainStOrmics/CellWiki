---
id: cancer_cell_state_module_framework
type: feature
feature_kind: program
title: Cancer Cell State Framework — Combinatorial Expression of 16 Consensus Gene Modules Defines Continuous, Not Genetically Determined, Malignant States
aliases: [cancer cell state framework, cancer cell states, CCSS framework, 16 consensus modules, module-based state framework, highest-scoring-module clustering]
modalities: [rna, spatial]
key_cells: []
---

# Cancer Cell State Framework — 16 Consensus Modules as the Units of Malignant Heterogeneity

> **Gene modules are the basic units of tumor transcriptional variability**, and their **combinatorial expression defines cancer cell states**[r1]. Derived from 19,942 malignant cells / 62 untreated primary tumors / 15 cancer types: within-tumor nsNMF (ranks 5–25) integrated by gene-overlap graph clustering yields **16 consensus modules (9–297 genes)**, which recur across tumor types and assemble into **continuous, plastic, non-genetically-determined** states[r1] ([[within_tumor_nsnmf_consensus_module_jaccard_infomap]]).

## Composition / Mapping

- **16 consensus modules**, in two families[r1]:
  - **Process modules (8)**: cell cycle/cycling (`TOP2A`, `PCNA`), stress response (`JUN`, `FOS`, `HSPA1B`), interferon response (`STAT1`, `IFIT1`, MHC-I, MHC-II, `CD274`/PD-L1), hypoxia (`VEGF`, `ADM`), oxidative phosphorylation (`ATP5H`, `LAMTOR2`), metal response (metallothioneins), [[pemt_partial_emt_litvinukova_lamc2_vim]] (pEMT; `LAMC2`, `VIM`), cEMT (`COL1A1`, `FN1`)[r1].
  - **Cell-identity modules (8)**: alveolar (`AGER`, `CAV1`), basal (`KRT5`, `KRT15`), squamous (`KLK10`, `LY6D`), glandular (`CLU`, `MUC5B`), ciliated (`FOXJ1`, `PIFO`), and [[cell_identity_modules_neurological_ac_opc_npc_like]] (AC-like `APOE`/`ALDOC`, OPC-like `OLIG1`/`OLIG2`, NPC-like `DLX1`/`DLX5`)[r1].
- **Scoring and clustering rule**: each cell is scored per module and then **clustered by its highest-scoring module** — cells therefore group **by state, not by patient, not by cancer type, and not by histology**[r1].
- **Recurrence, not tumor-specificity**: the same modules recur across the 15 cancer types; recurrence is the evidence that they are general cancer cell states rather than histology artifacts[r1].
- **Significance**: modules were retained by **overdispersion** against 10³ random gene sets; SCENIC regulons were matched to modules (overlap `p < 10⁻³`)[r1].
- **Tissue-of-origin relation**: modules are largely **co-opted from normal tissue**, but expressed **more heterogeneously** in cancer; see [[tissue_of_origin_module_redeployment_vs_induction]][r1].

## Cross-modal Behavior

- **RNA (`inDrop scRNA-seq`)** — modules are defined and scored at single-cell resolution; malignant cells are pre-gated by Seurat markers + SingleR + inferCNV ([[indrop_unsorted_pancancer_malignant_scrna_barkley2022]])[r1].
- **Spatial (`Visium ST`, 10 tumors)** — module scores are projected onto spots after three-class deconvolution, converting the framework into a **state–niche** analysis: interferon ↔ macrophage/T cell, EMT ↔ fibroblast/endothelium ([[cancer_cell_state_spatial_niche_coupling_visium]])[r1].
- **Single-cell spatial validation (`CODEX`)** — the interferon ↔ T-cell co-localization was confirmed at single-cell resolution, i.e. not an artifact of spot mixing[r1].
- **Mouse model (`10x Chromium`, orthotopic FC1242)** — the cycling, stress, interferon, hypoxia and glandular modules are **recapitulated** in a syngeneic KPC-derived model, and the interferon module is causally probed by lymphocyte depletion ([[interferon_response_module_lymphocyte_dependence_rag1_ko]])[r1].
- **Perturbation/ablation logics**: `Rag1⁻/⁻` removes lymphocytes → interferon-response *frequency* drops ([[fc1242_kpc_orthotopic_pancreatic_cancer_model]]), which is a niche-dependent shift of a state rather than a change of per-cell program[r1].

## Specificity & Pitfalls

- **Modules are NOT mutually exclusive.** pEMT co-expresses with stress and interferon response. The **single reported exception is cycling vs cilium**, which are mutually exclusive and therefore the only pair that behaves like a discrete dichotomy[r1]. Do **not** treat the 16 modules as a 16-part partition of cells.
- **States are continuous, not discrete clusters.** The "highest-scoring module" is a descriptive label for a position along continuous axes, not a cell type; single-module thresholds do not create lineages[r1].
- **States are not genetically determined.** They reflect **cellular plasticity**, not genotype/clone, so a state cannot be inferred from a mutation profile and does not define a subclone[r1].
- **Stable proportions ≠ stable cells.** State proportions can remain stable across samples/conditions while individual cells are plastic — a compositional readout must not be read as cell-level stasis[r1].
- **Do not equate a state with a tumor subtype or a histology.** Cells cluster by highest module score, so a cluster name here is not evidence for a `cell_identity` subtype (contrast with mutation/lineage-defined subtypes).
- **Module ≠ pathway database term**: modules are marker gene sets derived by within-tumor factorization and cross-tumor gene-overlap clustering — membership is a gene-set overlap statement[r1].
- **Absence of a state is ambiguous**: a module near zero can reflect sampling/geography (interferon frequency varies by tumor location[r1]) rather than tumor biology.
- **Tissue-of-origin confound**: identity modules are co-opted from normal tissue, so a "state" may be a retained normal program rather than a cancer-specific one — always compare against matched normal epithelia ([[tissue_of_origin_module_redeployment_vs_induction]])[r1].

## References

- [r1] Barkley, D., Moncada, R., Pour, M., Baron, M., Metzl-Raz, E., Maldonado, L., ... & Yanai, I. (2022). Cancer cell states recur across tumor types and form specific interactions with the tumor microenvironment. Nature Genetics, 54(8), 1192-1201. 10.1038/s41588-022-01141-9 | year: 2022 | if: 31.7 | weight: 29.7

## Notes

- **Do not confuse with the 3CA meta-program compendium**: [[meta_program_relative_state_framework_3ca]] uses the same within-tumor factorization → Jaccard clustering logic but yields **41 meta-programs in 11 families** from 1,456 tumors, and keeps programs as *relative states* rather than clustering cells by their top program[r1] (contrast [[within_tumour_nmf_meta_program_jaccard_clustering]]).
- **Related state-level concept pages**: [[interferon_response_pan_cancer_necessary_module]], [[pemt_partial_emt_litvinukova_lamc2_vim]], [[cancer_cell_state_spatial_niche_coupling_visium]].
- **Hallmark argument**: because the interferon response is present in all 15 cancer types, hallmarks such as immune evasion may be enacted by **cooperating subsets** of malignant cells rather than uniformly by every malignant cell[r1].
- **Scope limits**: no chromatin modality, no protein modality, no lineage tracing; mouse validation is a single orthotopic model (FC1242) with 4 tumors per condition[r1].
- Context: [[barkley2022_pancancer_cancer_cell_states]].