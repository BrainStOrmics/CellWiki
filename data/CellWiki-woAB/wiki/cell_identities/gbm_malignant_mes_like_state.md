---
id: gbm_malignant_mes_like_state
type: cell_identity
granularity: cell_state
title: Glioblastoma Malignant MES-Like State (VIM+ CD44-high; MES1 hypoxia-independent vs MES2 HILPDA/DDIT3/ENO2/LDHA; NF1-altered, Chr5q-del negatively related)
aliases: [MES-like, MES, Mesenchymal-like malignant state, MES-like meta-module, GBM MES-like state, mesenchymal-like GBM cell]
cl_id: null
parent: null
confused_with: [gbm_malignant_ac_like_state, gbm_malignant_npc_like_state, gbm_malignant_opc_like_state, tumor_associated_macrophage]
core_signature:
  rna:
    pos: [VIM, CD44]
    lo: [HILPDA, DDIT3, ENO2, LDHA]
    neg: [GFAP, OLIG1]
---

# Glioblastoma Malignant MES-Like State

> One of the **four cellular states** of the Neftel 2019 glioblastoma model — a malignant cell occupying the **mesenchymal-like** region of the state space: `VIM+ CD44-high`. Splits into **MES1 (hypoxia-independent)** and **MES2 (hypoxia-dependent: `HILPDA`, `DDIT3`, `ENO2`, `LDHA`)**. Associated with **NF1 alterations**, negatively related to **Chr5q deletion**, and its abundance tracks **microglia/macrophage preponderance**.

## Contexts

### Homo sapiens · Brain (glioblastoma, adult / SMART-seq2 + droplet scRNA-seq)
- **RNA** (`SMART-seq2`, 28 tumors: 20 adult + 8 pediatric; 7,930 QC-passed cells, 6,864 malignant): MES-like is one of the **six meta-modules** (39–50 genes each, derived from ≥6 tumors); the mesenchymal meta-module is defined by `VIM` and the surface marker `CD44` (CD44 among the top surface genes of the state)[r1]
- **Validation** (`droplet scRNA-seq`, 16,201 cells / 9 samples, 9,870 malignant; `RNA-ISH`, 10 GBM specimens): MES-like cells are recovered across platforms and confirmed in situ[r1]
- **Two subprograms**: **MES1** carries a **hypoxia-independent** mesenchymal signature; **MES2** carries a **hypoxia-dependent** program — hypoxia-response genes such as `HILPDA`, ER-stress `DDIT3`, and glycolytic `ENO2`, `LDHA`. MES1/MES2 are subprogram modules of the same state, not two states[r1]
- **NF1 axis**: MES-like state scores are associated with **NF1 alterations**; conversely the state is **negatively related to Chr5q deletion** (5q encodes `SMAD5`, `TGFBI`, `CSF2`, `IL3`/`IL4`/`IL5`/`IL13`, `CXCL14`) (see [[gbm_genetic_driver_to_cellular_state_axis]])[r1]
- **Myeloid niche hypothesis**: MES-like abundance **tracks microglia/macrophage preponderance in TCGA-MES tumors** — the origin of the authors' proposal that **myeloid cells contribute non-cell-autonomously to sustaining the MES-like state** (see [[gbm_tcga_bulk_subtype_state_mapping]])[r1]
- **Cycling**: MES-like cells include a **proliferating subpopulation** — adult GBM cycling cells are **not** restricted to progenitor-like states (overall 3–51% cycling per tumor; see [[gbm_cycling_state_heterogeneity]])[r1]
- **Hybrids**: **AC-like/MES-like** is one of the hybrid combinations occurring at approximately the frequency expected by independence; hybrids are ~15% of malignant cells overall (see [[gbm_state_hybrid_cells]])[r1]
- **TCGA mapping**: MES-like plus **macrophages** underlies the bulk **TCGA-MES** subtype — i.e. TCGA-MES is not purely a malignant-cell readout (see [[gbm_tcga_bulk_subtype_state_mapping]])[r1]
- **Surface-sorting readout**: `CD44-high` sorting (with `CD24-high` for NPC-like and `CD45-negative` for mostly AC-like) was used to fractionate MGH143; each sorted fraction individually regenerated the **original patient's** state distribution after injection (see [[gbm_cell_state_plasticity_not_genetically_determined]])[r1]

### Homo sapiens · Brain (glioblastoma, pediatric)
- **RNA** (`SMART-seq2`, 8 pediatric tumors): the pediatric cohort is dominated by NPC-like and OPC-like states; MES-like is not the pediatric-dominant state, and pediatric tumors lack the adult chr7 gain / chr10 loss pattern (see [[smartseq2_gbm_malignant_state_profiling_neftel2019]])[r1]

## Distinguishing

- **vs [[gbm_malignant_ac_like_state]]**: AC-like is `S100B+ GFAP+ SLC1A3(GLAST)+ MLC1+ HOPX+` and EGFR-amplification-driven. **AC-like/MES-like hybrids are common**, so `CD44` positivity plus `GFAP` positivity in the same cell is an expected hybrid, not a contradiction; do not force a single-state call (see [[gbm_state_hybrid_cells]])[r1].
- **vs [[gbm_malignant_npc_like_state]]**: NPC-like is `SOX4+ SOX11+ DCX+` with `CD24-high` — the reciprocal surface polarity to MES-like's `CD44-high`/`CD24-low`[r1].
- **vs [[gbm_malignant_opc_like_state]]**: OPC-like is `OLIG1+ OMG+ PLP1+ PLLP+ TNR+ ALCAM+`; the oligodendroglial program is absent from MES-like[r1].
- **vs [[tumor_associated_macrophage]] / microglia**: a MES-like malignant cell is `CD44-high VIM+` but **CNA-positive**, whereas macrophages are CNA-negative and `CD45+`. In the Neftel design most libraries were **CD45-negative-sorted**, so macrophage contamination was largely excluded a priori; in bulk data, however, TCGA-MES signal **contains** macrophage signal, which is exactly why the malignant and myeloid contributions must not be conflated[r1].
- **vs hypoxia-response state**: `HILPDA`/`DDIT3`/`ENO2`/`LDHA` define the **MES2 subprogram only** — a MES-like cell scoring high on these is not thereby a "hypoxic" cell in a general sense, and MES1 cells carry a mesenchymal program without them[r1].

## Annotation Pitfalls

- **CD44 alone is not a MES-like gate**: `CD44` is also expressed on non-malignant cells and marks a surface-sorting fraction, not a validated single-cell classifier; the state is scored as a **39–50 gene meta-module** (see [[gbm_four_state_meta_module_repertoire]])[r1].
- **Cell-cycle contamination of signatures**: **44% of the original signatures were cell-cycle-only** and were removed before the meta-modules were defined. A MES-like call built from an unpruned published signature list will largely reproduce proliferation, not the mesenchymal program[r1].
- **Hypoxia is a subprogram axis, not the state axis**: report MES2 (`HILPDA+`) separately; conflating MES2 with the whole MES-like state inflates apparent hypoxia dependence[r1].
- **State ≠ clone**: **every CNA-defined subclone contains cells in multiple states** (37 subclones / 12 tumors; same-state pairs 51% within-clone vs 46% between-clone; subclones differ by a median of only 20 DE genes, mostly within their own CNA loci and uncorrelated with meta-modules). NF1 alteration biases the *distribution* toward MES-like, not the state of any individual cell (see [[gbm_cell_state_plasticity_not_genetically_determined]])[r1].
- **Plasticity**: sorted `CD44-high` fractions regenerate the original state distribution in vivo; **39% of shared heritable barcodes** were found in cells of **different** states and single barcodes appeared in **all four states** — a pure MES-like population is not a terminal identity[r1].
- **Myeloid niche is a hypothesis, not a mechanism**: the TCGA-MES ↔ macrophage association is a **bulk compositional correlation**; the authors propose microglial contribution to MES-like maintenance but do not test it. Do not cite it as established[r1].
- **Chr5q deletion direction**: the MES-like relationship to 5q is **negative** (5q deletion is associated with *lower* MES-like scores) — the opposite sign to the NF1 association; do not merge the two into one "MES driver" statement[r1].
- **Genetic resolution caveat**: only large CNAs are resolvable in single cells; point mutations (e.g. fine-scale NF1 events) are undetectable, so the genetics–state assignment here is arm-level only (see [[gbm_cna_subclone_inference_limitation]])[r1].
- **Xenograft microenvironment**: PDX/orthotopic observations of state transition may partly reflect the mouse brain microenvironment, though the recapitulation of original patient state distributions argues the mapping is robust[r1].

## References

- [r1] Neftel, C., Laffy, J., Filbin, M. G., Hara, T., Shore, M. E., Rahme, G. J., ... & Suvà, M. L. (2019). An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma. Cell, 178(4), 835-849. | year: 2019 | if: 45.5 | weight: 42

## Notes

- **Granularity**: `cell_state` — MES-like is a **transcriptional state occupied by malignant cells**, not a lineage and not a transition to a non-glioma mesenchymal cell[r1].
- **`parent: null`**: the four GBM malignant states ([[gbm_malignant_npc_like_state]], [[gbm_malignant_opc_like_state]], [[gbm_malignant_ac_like_state]], [[gbm_malignant_mes_like_state]]) are **siblings on one continuous state space**, not a nested hierarchy[r1].
- **`cl_id: null`**: no Cell Ontology term covers a malignant glioma cell state.
- **`core_signature` reading**: `VIM`, `CD44` are the state-defining positives; `HILPDA`/`DDIT3`/`ENO2`/`LDHA` are listed under `lo` because they define the **MES2 subprogram only** — they are expected-low in MES1 cells, not absent from the state.
- **Context page**: [[neftel2019_glioblastoma_cellular_states_scrna]] (28 tumors, 20 adult + 8 pediatric; SMART-seq2 + droplet + RNA-ISH).
- **Related features**: [[gbm_four_state_meta_module_repertoire]], [[gbm_genetic_driver_to_cellular_state_axis]] (NF1 alt → MES-like; Chr5q-del negatively related), [[gbm_tcga_bulk_subtype_state_mapping]] (TCGA-MES ↔ MES-like + macrophages), [[gbm_state_hybrid_cells]], [[gbm_cycling_state_heterogeneity]], [[gbm_cell_state_plasticity_not_genetically_determined]], [[gbm_cna_subclone_inference_limitation]].
- **Related assay**: [[smartseq2_gbm_malignant_state_profiling_neftel2019]].
- **Open questions**: (i) is the MES1/MES2 split a **cell-intrinsic subprogram** or a **microenvironment-induced** axis (the myeloid-niche hypothesis predicts the latter); (ii) does the TCGA-MES ↔ macrophage correlation reflect causation, co-localization, or a shared hypoxic niche; (iii) is the negative Chr5q-deletion relation to MES-like scores driven by the 5q-encoded cytokine cluster (`CSF2`, `IL3`/`IL4`/`IL5`/`IL13`, `CXCL14`) or by `SMAD5`/`TGFBI`.