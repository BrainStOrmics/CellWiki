---
id: gbm_malignant_ac_like_state
type: cell_identity
granularity: cell_state
title: Glioblastoma Malignant AC-Like State (S100B+ GFAP+ SLC1A3/GLAST+ MLC1+ HOPX+; EGFR-amplification-driven; TCGA-Classical)
aliases: [AC-like, AC, Astrocyte-like malignant state, AC-like meta-module, GBM AC-like state, astrocyte-like GBM cell]
cl_id: null
parent: null
confused_with: [gbm_malignant_mes_like_state, gbm_malignant_npc_like_state, gbm_malignant_opc_like_state, astrocyte]
core_signature:
  rna:
    pos: [S100B, GFAP, SLC1A3, MLC1, HOPX]
    neg: [CD44]
---

# Glioblastoma Malignant AC-Like State

> One of the **four cellular states** of the Neftel 2019 glioblastoma model — a malignant cell occupying the **astrocyte-like** region of the state space: `S100B+ GFAP+ SLC1A3(GLAST)+ MLC1+ HOPX+`. Its abundance is **biased by EGFR amplification** and it maps onto bulk **TCGA-Classical**; it is **markedly depleted in pediatric GBM**.

## Contexts

### Homo sapiens · Brain (glioblastoma, adult / SMART-seq2 + droplet scRNA-seq)
- **RNA** (`SMART-seq2`, 28 tumors: 20 adult + 8 pediatric; 7,930 QC-passed cells, 6,864 malignant): AC-like is one of the **six meta-modules** (39–50 genes each, derived from ≥6 tumors) that constitute the restricted malignant-state repertoire; AC-like cells are defined by the astrocyte-lineage meta-module `S100B`, `GFAP`, `SLC1A3` (GLAST), `MLC1`, and the radial-glia gene `HOPX`[r1]
- **Validation** (`droplet scRNA-seq`, 16,201 cells / 9 samples, 9,870 malignant; `RNA-ISH`, 10 GBM specimens): the four states — including AC-like — are recovered in droplet data and confirmed in situ by RNA-ISH[r1]
- **EGFR axis (dominant driver)**: **EGFR expression is >7-fold higher in AC-high versus AC-low tumors, and this holds across *all* states** — i.e. EGFR amplification raises the whole tumor's AC-like fraction rather than only the AC-like cells' own EGFR level[r1]
- **Functional validation**: **EGFR overexpression in mouse NPCs induces a GFAP+ astrocyte program together with increased proliferation** — a direct perturbation test of the EGFR → AC-like axis (see [[gbm_genetic_driver_to_cellular_state_axis]])[r1]
- **Cycling**: AC-like cells include a **proliferating subpopulation** — unlike IDH-mutant / H3K27M glioma, where cycling cells are restricted to progenitor-like states, adult GBM cycling cells also appear in AC-like (and MES-like); cycling fraction overall ranges **3–51% per tumor** (see [[gbm_cycling_state_heterogeneity]])[r1]
- **Hybrids**: AC-like is a frequent hybrid partner — **AC-like/MES-like** and **AC-like/OPC-like** co-expressing cells occur at approximately the frequency expected by independence, making ~15% of malignant cells hybrid overall (see [[gbm_state_hybrid_cells]])[r1]
- **TCGA mapping**: AC-like corresponds to the bulk **TCGA-Classical (CL)** subtype (see [[gbm_tcga_bulk_subtype_state_mapping]])[r1]

### Homo sapiens · Brain (glioblastoma, pediatric)
- **RNA** (`SMART-seq2`, 8 pediatric tumors): AC-like cells are **depleted in pediatric GBM**, mirroring the pediatric depletion of **EGFR alterations** in this cohort[r1]
- **Interpretation limit**: the pediatric depletion is a **cohort-level compositional statement** about state abundance, not evidence that pediatric malignant cells are incapable of occupying the AC-like state — pediatric tumors are dominated by NPC-like/OPC-like states[r1]

## Distinguishing

- **vs [[gbm_malignant_mes_like_state]]**: MES-like is `VIM+ CD44-high` with hypoxia/ER-stress/glycolytic subprogram (MES2: `HILPDA`, `DDIT3`, `ENO2`, `LDHA`) and is NF1-alteration-associated; AC-like is `CD44-low` and EGFR-amplification-associated. **AC-like/MES-like hybrids are common** (~independence rate), so a single cell can score positively on both meta-modules — assign the hybrid label, not one of the two (see [[gbm_state_hybrid_cells]])[r1].
- **vs [[gbm_malignant_npc_like_state]]**: NPC-like is `SOX4+ SOX11+ DCX+`, `CD24-high` (CD24 is among the top-4 surface genes of that state) and is CDK4-amplification-favored; AC-like instead carries the astrocyte/radial-glia module (`HOPX`)[r1].
- **vs [[gbm_malignant_opc_like_state]]**: OPC-like is `OLIG1+ OMG+ PLP1+ PLLP+ TNR+ ALCAM+` and PDGFRA-amplification-favored; the oligodendroglial program is absent from AC-like[r1].
- **vs non-malignant [[astrocyte]]**: both express `GFAP`/`SLC1A3`/`S100B`. The discriminator is **CNA-based malignancy calling** (chr7 gain / chr10 loss in most adult tumors), not the astrocyte marker panel itself — this is why malignant vs non-malignant clusters were separated by inferred copy-number profile rather than by marker expression (see [[smartseq2_gbm_malignant_state_profiling_neftel2019]])[r1].
- **vs bulk TCGA-Classical as a tumor label**: TCGA-CL is a **bulk mixture** readout driven by the AC-like fraction; the same tumor also contains NPC-like, OPC-like and MES-like malignant cells. A tumor scoring CL does **not** mean its malignant cells are all AC-like[r1].

## Annotation Pitfalls

- **A meta-module is not a single marker**: the AC-like state is scored as a **39–50 gene meta-module**, derived from ≥6 tumors; **44% of the original signatures turned out to be cell-cycle-only** and were removed before the meta-modules were defined. Do **not** re-derive AC-like gates from a single published signature list without first removing cell-cycle genes (see [[gbm_four_state_meta_module_repertoire]])[r1].
- **State ≠ clone**: **every CNA-defined subclone contains cells in multiple states** — across 37 subclones from 12 tumors, same-state cell pairs occur at 51% within the same subclone versus 46% across different subclones (essentially baseline). AC-like identity is therefore **not genetically hardwired**; EGFR amplification biases the *distribution* of states, not the state of an individual cell (see [[gbm_cell_state_plasticity_not_genetically_determined]])[r1].
- **Plasticity**: sorted `CD45-negative` fractions (mostly AC-like) from MGH143, injected individually into mice, still produced tumors recapitulating the **original patient's** full state distribution; heritable barcoding showed **39% of shared barcodes in cells of different states**, and single barcodes appeared in **all four states**. A pure AC-like population is not a stable endpoint[r1].
- **Pediatric cohorts**: an AC-like gate tuned on adult EGFR-amplified tumors will **systematically under-call** pediatric tumors — the absence of AC-like cells there is expected given the absence of EGFR alterations[r1].
- **Bulk CL ≠ single-cell AC-like**: deconvolving bulk TCGA-CL with an "AC-like = Classical" mapping double-counts; CL is a mixture of all four states weighted toward AC-like[r1].
- **CNA resolution caveat**: subclonal architecture here rests on **large CNAs only** — point mutations are undetectable in single cells, so the "state is not clone-determined" conclusion is established at arm-level CNA resolution (see [[gbm_cna_subclone_inference_limitation]])[r1].

## References

- [r1] Neftel, C., Laffy, J., Filbin, M. G., Hara, T., Shore, M. E., Rahme, G. J., ... & Suvà, M. L. (2019). An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma. Cell, 178(4), 835-849. | year: 2019 | if: 45.5 | weight: 42

## Notes

- **Granularity**: `cell_state` — AC-like is a **transcriptional state occupied by malignant cells**, not a lineage; the same malignant clone can occupy it or any of the other three states[r1].
- **`parent: null`**: the four GBM malignant states ([[gbm_malignant_npc_like_state]], [[gbm_malignant_opc_like_state]], [[gbm_malignant_ac_like_state]], [[gbm_malignant_mes_like_state]]) are **siblings occupying adjacent regions of one continuous state space**, not a nested hierarchy — hence no parent is assigned among them[r1].
- **`cl_id: null`**: no Cell Ontology term covers a malignant glioma cell state; `CL:0000127` (astrocyte) would assert a non-malignant identity and is deliberately not used.
- **Marker polarity note**: `CD44` is listed as `neg` in `core_signature` because CD44-high is the defining surface feature of the MES-like state; CD44-low is a *relative* discriminator, not an absolute exclusion (hybrids exist).
- **Context page**: [[neftel2019_glioblastoma_cellular_states_scrna]] (28 tumors, 20 adult + 8 pediatric; SMART-seq2 + droplet + RNA-ISH).
- **Related features**: [[gbm_four_state_meta_module_repertoire]], [[gbm_genetic_driver_to_cellular_state_axis]] (EGFR amp → AC-like; functional EGFR-overexpression validation in mouse NPCs), [[gbm_tcga_bulk_subtype_state_mapping]] (CL ↔ AC-like), [[gbm_state_hybrid_cells]], [[gbm_cycling_state_heterogeneity]], [[gbm_cell_state_plasticity_not_genetically_determined]], [[gbm_cna_subclone_inference_limitation]].
- **Related assay**: [[smartseq2_gbm_malignant_state_profiling_neftel2019]] (CNA inference at 100 genes per chromosome arm; marker gene-sets for malignant vs non-malignant calling).
- **Open questions**: (i) whether the EGFR → AC-like bias is a transition-rate effect or a selective effect — the steady-state model the authors propose does not separate them; (ii) whether the pediatric depletion of AC-like cells is purely attributable to EGFR alteration frequency; (iii) how much of the AC-like `GFAP`/`SLC1A3` program is shared with the non-malignant astrocyte program (a shared-program, not shared-lineage, relationship).