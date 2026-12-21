# Neftel et al. 2019 — Glioblastoma Cellular States, Plasticity, and Genetics

## Paper Identity & Context

Neftel, C., et al. (2019). *An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma.* **Cell** 178(4):835–849. DOI: 10.1016/j.cell.2019.06.024. IF 45.5.

This study surveys adult and pediatric glioblastoma (GBM) by full-length single-cell RNA-seq (SMART-seq2, 28 tumors: 20 adult + 8 pediatric; 7,930 QC-passed cells at ~5,730 genes/cell; 6,864 inferred malignant) and validates with droplet scRNA-seq (16,201 cells from 9 samples, 9,870 malignant) plus RNA-ISH across 10 GBM specimens. It is best known for establishing that **malignant cells within and across GBM tumors occupy a restricted repertoire of four cellular states** (NPC-like, OPC-like, AC-like, MES-like) that are **plastic, genetically permissive, and combinatorially determined** — rather than genetically hardwired subclones.

## The Four Core Malignant States — Meta-Module Architecture

The authors derive six **meta-modules** (39–50 genes each) from ≥6 tumors, with 44% of original signatures turning out to be cell-cycle-only. Four map onto the core states, two onto subprograms:

**NPC-like (neural progenitor cell-like).** Marked by **SOX4, SOX11, DCX** (stem/progenitor signature) plus **CD24** (surface, among top 4 genes). The state resolves into two subprograms: **NPC1** carries OPC-related genes (**OLIG1, TNR**), while **NPC2** carries neuronal lineage genes (**STMN1/2/4, DLX5/6-AS1**). NPC-like cells are among the most proliferative, especially in pediatric tumors, and are favored by **CDK4 amplification** (CDK4-overexpressed tumors score above other TCGA variants on the NPC axis; functional validation in NPCs confirms NPC program + increased proliferation).

**OPC-like (oligodendrocyte progenitor cell-like).** Markers **OLIG1, OMG, PLP1, PLLP, TNR, ALCAM**. Highly proliferative alongside NPC-like. Favored by **PDGFRA amplification** (PDGFRA alterations correlate with OPC-like state scores).

**AC-like (astrocyte-like).** Markers **S100B, GFAP, SLC1A3/GLAST, MLC1**, with radial-glia gene **HOPX**. Strongly associated with **EGFR amplification** — EGFR expression is >7-fold higher in AC-high vs. AC-low tumors across *all* states, and EGFR overexpression in mouse NPCs induces a GFAP+ astrocyte program with increased proliferation (functional validation). AC-like cells include a proliferating subpopulation (as do MES-like; contrast IDH-mutant/H3K27M glioma). AC-like tumors correspond to the TCGA-Classical subtype. Notably depleted in pediatric GBM, mirroring pediatric depletion of EGFR alterations.

**MES-like (mesenchymal-like).** Markers **VIM** (mesenchymal) and **CD44** (top surface marker, CD44-high). Splits into **MES1** (hypoxia-independent mesenchymal signature) and **MES2** (hypoxia-dependent: hypoxia-response genes such as **HILPDA**, ER stress **DDIT3**, glycolytic **ENO2, LDHA**). Associated with **NF1** alterations and negatively related to **Chr5q deletion** (5q encodes SMAD5, TGFBI, CSF2, IL3/4/5/13, CXCL14). MES-like abundance tracks with microglia/macrophage preponderance in TCGA-MES tumors, suggesting a non-cell-autonomous microglial contribution to sustaining the MES-like state.

| State | Core pos markers | Neg/low | Driver enrichment | TCGA mapping |
|---|---|---|---|---|
| NPC-like | SOX4, SOX11, DCX; CD24-hi; STMN1/2/4, DLX5/6-AS1 (NPC2); OLIG1, TNR (NPC1) | — | CDK4 amp | TCGA-PN |
| OPC-like | OLIG1, OMG, PLP1, PLLP, TNR, ALCAM | — | PDGFRA amp | TCGA-PN |
| AC-like | S100B, GFAP, SLC1A3, MLC1, HOPX | depleted in pediatric | EGFR amp | TCGA-CL |
| MES-like | VIM, CD44; HILPDA, DDIT3, ENO2, LDHA (MES2) | Chr5q-del negatively related | NF1 alt | TCGA-MES (+ macrophages) |

**TCGA-Neural** does not map to a malignant state at all — it reflects a preponderance of non-malignant **oligodendrocytes and neurons** (CNA-negative clusters).

## Hybrid States and Cycling

~**15% of malignant cells are hybrids**, co-expressing two distinct meta-modules. Expected-by-independence combinations dominate: **AC-like/MES-like**, **NPC-like/OPC-like**, **AC-like/OPC-like**; some combinations are rare. Cycling cells range **3–51% per tumor**, are enriched in NPC-like and OPC-like (esp. pediatric), and also appear in AC-like and MES-like. Hybrids and intermediates retain proliferative potential, so the four states are not discrete terminal identities — they are adjacent occupied regions of a continuous state space.

## Genetic Subclones Are Not State-Determining

Copy-number-inferred subcloning (100 genes per chromosomal region; chr7 gain + chr10 loss characterize most adult tumors but are absent in pediatric) identified **37 CNA-defined subclones across 12 tumors** (2–5 subclones/tumor). Critically, **every subclone contains cells in multiple states**. Same-state cell pairs occur at 51% frequency within the same subclone versus 46% across different subclones — essentially baseline. Only 8/37 subclones show state bias (63% same-state), and subclones differ by a median of only **20 DE genes**, mostly within their own CNA loci and uncorrelated with meta-modules. The conclusion: **intra-tumoral state diversity is largely not genetically determined** — genetics biases the *distribution* of states (via CDK4/PDGFRA/EGFR/NF1), while individual cells within any clone occupy all four states.

## Plasticity — PDX, Barcoding, and Functional Validation

Three independent lines of evidence establish plasticity:

1. **PDX state convergence.** Sorting CD24-high (NPC-like), CD44-high (MES-like), and CD45-neg (mostly AC-like) fractions from MGH143 (EGFRvIII) and injecting each individually still produced tumors recapitulating the *original patient's* state distribution — meaning sorted single-state populations transition to all others.
2. **Heritable barcoding in mouse models.** GFAP-cre + H-Ras/shP53 hippocampal lentiviral tumors displayed 3 of 4 human states; **39% of shared heritable barcodes** were found in cells of different states, directly demonstrating in vivo state transitions.
3. **Human primary culture barcoding** (MGH143, MGG23) orthotopic xenografts found shared barcodes across states and single barcodes present in **all four states** — one cell can generate the full repertoire.

The authors propose a **steady-state model**: genotype-dependent transition rates among NPC, OPC, AC, and MES states govern the equilibrium distribution measured in bulk TCGA subtypes. Functional perturbations track this framework — CDK4 overexpression pushes toward NPC-like with increased NPC proliferation; EGFR overexpression pushes toward AC-like (GFAP+) with increased astrocyte proliferation.

## Non-Malignant Compartments and Sampling Design

Most libraries were CD45-negative-sorted; CD45-positive profiling was limited. Non-malignant clusters, identified by absence of CNAs, comprise **macrophages, T-cells, and oligodendrocytes**. Malignant cells vary more between patients than non-malignant cells — an important inter-patient heterogeneity contrast. The bulk TCGA-MES–macrophage association is the origin of the hypothesis that myeloid cells help sustain the MES-like program.

## Explicit Caveats

- scRNA-seq captures only a partial transcriptome.
- **Point-mutation detection in single cells is infeasible**; only large CNAs (subclonal resolution) can be scored, limiting genetic resolution.
- CNA-based subclone inference cannot resolve fine clonal architecture.
- PDX/xenograft observations may partly reflect the mouse brain microenvironment — though recapitulated state distributions argue the mapping is robust.

---

## Entity Manifest

```json entity-manifest
[
  {
    "type": "context",
    "id": "neftel2019_glioblastoma_cellular_states_scrna",
    "action": "create",
    "title": "Glioblastoma Cellular States, Plasticity & Genetics — Smart-seq2 + Droplet scRNA-seq + RNA-ISH Cohort (Neftel 2019; 28 tumors, 7,930 cells)",
    "cl_id": null,
    "parent": null,
    "notes": "28 GBM (20 adult, 8 pediatric), SMART-seq2 full-length (~5,730 genes/cell, 6,864 malignant) + droplet validation (16,201 cells / 9 samples) + 10-specimen RNA-ISH. Source study for the four-state GBM meta-module model."
  },
  {
    "type": "cell_identity",
    "id": "gbm_malignant_npc_like_state",
    "action": "create",
    "title": "Glioblastoma Malignant NPC-Like State (SOX4+ SOX11+ DCX+ CD24-high; subprograms NPC1 OLIG1/TNR and NPC2 STMN1/2/4 DLX5/6-AS1; CDK4-amplification-favored)",
    "cl_id": null,
    "parent": null,
    "notes": "Core GBM meta-module state; among most proliferative states (esp. pediatric); CDK4 amplification biases toward NPC-like with functional NPC-program induction."
  },
  {
    "type": "cell_identity",
    "id": "gbm_malignant_opc_like_state",
    "action": "create",
    "title": "Glioblastoma Malignant OPC-Like State (OLIG1+ OMG+ PLP1+ PLLP+ TNR+ ALCAM+; PDGFRA-amplification-favored)",
    "cl_id": null,
    "parent": null,
    "notes": "Core GBM meta-module state; highly proliferative alongside NPC-like; co-maps with NPC-like to TCGA-PN."
  },
  {
    "type": "cell_identity",
    "id": "gbm_malignant_ac_like_state",
    "action": "create",
    "title": "Glioblastoma Malignant AC-Like State (S100B+ GFAP+ SLC1A3/GLAST+ MLC1+ HOPX+; EGFR-amplification-driven; TCGA-Classical)",
    "cl_id": null,
    "parent": null,
    "notes": "EGFR >7-fold higher in AC-high vs AC-low tumors across all states; EGFR overexpression in mouse NPCs induces GFAP+ astrocyte program; depleted in pediatric GBM."
  },
  {
    "type": "cell_identity",
    "id": "gbm_malignant_mes_like_state",
    "action": "create",
    "title": "Glioblastoma Malignant MES-Like State (VIM+ CD44-high; MES1 hypoxia-independent vs MES2 HILPDA/DDIT3/ENO2/LDHA; NF1-altered, Chr5q-del negatively related)",
    "cl_id": null,
    "parent": null,
    "notes": "Abundance tracks microglia/macrophage preponderance in TCGA-MES; proposes myeloid niche contribution to MES-like maintenance."
  },
  {
    "type": "feature",
    "id": "gbm_four_state_meta_module_repertoire",
    "action": "create",
    "title": "GBM Four-State Meta-Module Repertoire (6 meta-modules of 39–50 genes derived from ≥6 tumors; 44% of original signatures were cell-cycle-only)",
    "cl_id": null,
    "parent": null,
    "notes": "Meta-module definition framework: 4 core meta-modules (NPC, OPC, AC, MES) + 2 subprogram modules (NPC1/NPC2, MES1/MES2)."
  },
  {
    "type": "feature",
    "id": "gbm_state_hybrid_cells",
    "action": "create",
    "title": "GBM Hybrid Malignant Cells (~15% of malignant cells co-expressing two distinct meta-modules; AC/MES, NPC/OPC, AC/OPC at independence rates)",
    "cl_id": null,
    "parent": null,
    "notes": "Evidence for continuous, non-discrete state space; hybrids retain proliferative potential."
  },
  {
    "type": "feature",
    "id": "gbm_cell_state_plasticity_not_genetically_determined",
    "action": "create",
    "title": "GBM Cellular-State Plasticity — Every CNA Subclone Spans Multiple States (37 subclones/12 tumors; 51% vs 46% same-state pairs; median 20 DE genes per subclone)",
    "cl_id": null,
    "parent": null,
    "notes": "Intra-tumoral state diversity is largely non-genetic; genetics biases state distribution via CDK4/PDGFRA/EGFR/NF1. Confirmed by PDX convergence, mouse heritable barcoding (39% shared across states), human culture barcoding (one barcode in all 4 states)."
  },
  {
    "type": "feature",
    "id": "gbm_genetic_driver_to_cellular_state_axis",
    "action": "create",
    "title": "GBM Genetic Driver → Cellular State Axis (CDK4 amp → NPC-like; PDGFRA amp → OPC-like; EGFR amp → AC-like; NF1 alt → MES-like; Chr5q-del negatively related to MES)",
    "cl_id": null,
    "parent": null,
    "notes": "Functional validation: CDK4 overexpression → NPC program + proliferation; EGFR overexpression → GFAP+ astrocyte program + proliferation. Steady-state distribution model with genotype-dependent transition rates."
  },
  {
    "type": "feature",
    "id": "gbm_cycling_state_heterogeneity",
    "action": "create",
    "title": "GBM Cycling-Cell Variation Across States (3–51% cycling per tumor; enriched in NPC-like and OPC-like esp. pediatric; also AC-like and MES-like)",
    "cl_id": null,
    "parent": null,
    "notes": "Unlike IDH-mutant/H3K27M glioma, adult GBM cycling cells are not restricted to progenitor-like states."
  },
  {
    "type": "feature",
    "id": "gbm_tcga_bulk_subtype_state_mapping",
    "action": "create",
    "title": "TCGA GBM Bulk Subtype ↔ Single-Cell State Mapping (PN ↔ NPC+OPC; CL ↔ AC-like; MES ↔ MES-like + macrophages; Neural ↔ non-malignant oligodendrocytes/neurons)",
    "cl_id": null,
    "parent": null,
    "notes": "n=401 TCGA; explains why Neural subtype lacks a distinct malignant program — it reflects non-malignant cell preponderance."
  },
  {
    "type": "assay",
    "id": "smartseq2_gbm_malignant_state_profiling_neftel2019",
    "action": "create",
    "title": "GBM SMART-seq2 Full-Length scRNA-seq State Profiling Workflow (CNA inference at 100 genes/chromosome arm + cell-type marker gene-sets for malignant/non-malignant calling)",
    "cl_id": null,
    "parent": null,
    "notes": "CNA-based malignancy calling (chr7 gain / chr10 loss in most adult, absent in pediatric); paired with droplet scRNA-seq validation and 10-specimen RNA-ISH."
  },
  {
    "type": "feature",
    "id": "gbm_cna_subclone_inference_limitation",
    "action": "create",
    "title": "GBM CNA-Based Subclone Inference Limitation (point mutations undetectable in single cells; only large CNAs/arm-level events resolvable)",
    "cl_id": null,
    "parent": null,
    "notes": "Explicit caveat: limits genetic resolution; PDX/xenograft state observations may partly reflect mouse brain microenvironment."
  }
]
```