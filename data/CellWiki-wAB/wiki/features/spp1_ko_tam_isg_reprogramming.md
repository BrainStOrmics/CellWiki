---
id: spp1_ko_tam_isg_reprogramming
type: feature
feature_kind: program
title: Spp1-KO TAM ISG Reprogramming
aliases:
  - Spp1-KO TAM ISG program
  - Spp1 deletion ISG de-repression
  - Cxcl9+ macrophage state dominance
  - Spp1-KO macrophage reprogramming
modalities: [rna, protein]
key_cells: [spp1_macrophage, macro_cxcl10_tumor_restricted, macro_isg15_interferon, macro_c1qc_phagocytic, macro_lyve1_resident]
---

# Spp1-KO TAM ISG Reprogramming

> Macrophage-selective `Spp1` deletion (`Spp1-flox × Lyz2-Cre`) in mouse tumors **de-represses an interferon-stimulated gene program** in TAMs — `Cxcl9`, `Cxcl10`, `Isg15`, `Nos2`, `Stat1`, `Irf1` — shifting the TAM pool out of the `Spp1⁺` state and toward the **`Cxcl9⁺` M1-like state**, with inflammatory-response, IFN-γ and IFN-α pathways enriched[r1]. This is the cell-intrinsic readout of the [[spp1_tam_socs1_ifng_stat1_brake_axis]] mechanism.

## Composition / Mapping

**Induced ISG program** (up in `Spp1`-KO TAMs): `Cxcl9`, `Cxcl10`, `Isg15`, `Nos2`, `Stat1`, `Irf1`[r1]

**Enriched pathways**: `prog:inflammatory response` · `prog:IFN-gamma response` · `prog:IFN-alpha response`[r1]

**Mouse macrophage taxonomy in these models — 5 subsets**[r1]:

| Subset | Map to KB identity | Direction in `Spp1`-KO |
|---|---|---|
| `Spp1⁺` | [[spp1_macrophage]] | **depleted by design** (the deleted population) |
| `Cxcl9⁺` | M1-like pole → [[macro_cxcl10_tumor_restricted]] | **expanded / dominant** |
| `Isg15⁺` | [[macro_isg15_interferon]] | ISG program de-repressed |
| `C1qc⁺` | [[macro_c1qc_phagocytic]] | retained |
| `Lyve1⁺` | [[macro_lyve1_resident]] | retained (resident branch) |

- **State shift, not recruitment**: the readout is a redistribution of TAMs from the `Spp1⁺` state toward `Cxcl9⁺`/ISG-high states[r1]
- **Model coverage**: consistent in **MC38** (colorectal, subcutaneous & intraperitoneal), **LLC1** (lung) and **APC/DSS** (orthotopic colorectal)[r1]
- **Non-macrophage spillover — the CD45⁻ compartment**: malignant cells, endothelial cells and CAFs also show elevated **type I / type II IFN response**, **ISG** and **MHC class I** signatures → the program propagates beyond the myeloid compartment[r1]

## Cross-modal Behavior

- **RNA** (`10x 5′ scRNA-seq`, CellRanger v6.12 / mm10; sorted CD45⁺ 17,659 cells conditional KO, 12,298 mix model, CD45⁻ 15,275 cells): hi:Cxcl9[r1], hi:Cxcl10[r1], hi:Isg15[r1], hi:Nos2[r1], hi:Stat1[r1], hi:Irf1[r1]
- **RNA** (`qPCR`, BMDM-derived TAMs ± IFN-α/β/γ): same gene set induced on `Spp1` loss[r1]
- **Protein** (`Western blot`): p-Stat1 (S727, Y701) up; Socs1 protein down — see [[spp1_tam_socs1_ifng_stat1_brake_axis]][r1]
- **Protein / in situ** (`flow cytometry` + `multiplex IF`, panel CD45, CD11b, Ly-6G, NK1.1, CD19, CD8α, CD4, SPP1): compartment-level confirmation of the myeloid shift[r1]
- **Functional** (`Transwell migration`): the `Cxcl9/Cxcl10`-high TAM secretome is chemotactic for T cells — the mechanistic basis of the feedforward loop[r1]
- **Compartment-level anchoring**: transcriptional ISG up-scoring is a **program score** (GSVA/AddModuleScore style), not a per-cell gate[r1]

## Specificity & Pitfalls

- **Granulocytes are invisible in these libraries**: scRNA-seq **underrepresents MDSCs and neutrophils**, and **`SPP1⁺` neutrophils are essentially undetectable** in this model. This does **not** contradict the pan-cancer TAN map's [[neutrophil_tan_spp1]] state — it is a detection-limit, not an absence claim[r1]
- **`Cxcl9⁺` is a state, not a new lineage**: it is the M1-like activation extreme of existing TAMs; the shift is a state transition after deletion, not a clonal expansion[r1]
- **ISG ≠ "M1"**: the induced cassette (`Cxcl9/Cxcl10/Isg15/Nos2/Stat1/Irf1`) is an IFN/ISG program; polarization labels in vivo co-express both M1 and M2 genes — see [[m1_m2_coexpression_caveat]][r1]
- **`Nos2`/`Stat1` are IFN-driven, not lineage markers**: they also appear in non-macrophage compartments (the CD45⁻ arm shows ISG/MHC-I up too)[r1]
- **The program requires lymphocytes to matter**: cancer-cell-autonomous effects were excluded (no effect of TAM SPP1 on clone formation / co-culture), and the antitumor effect is lost in **NOD-SCID Mix** mice — so ISG up-scoring alone is not the therapeutic mechanism[r1]
- **Only 5 subsets are named in the mouse arm**: do not import the human 8-subset taxonomy (which includes the cohort-internal `MACRO` cluster) into the mouse annotation; the two taxa are anchored only by marker identity[r1]
- **`Spp1` deletion is macrophage-selective (`Lyz2-Cre`) but not macrophage-exclusive**: Lyz2-Cre also recombines in some neutrophils and DC precursors, so non-macrophage `SPP1` loss is a formal possibility that the sorted 10x data cannot fully exclude[r1]
- **Cross-species naming**: mouse genes are written in mouse case (`Cxcl9`, `Isg15`, `Nos2`); the human orthologs belong on the human pages and must not be re-labelled[r1]
- **Interferon source is not established**: the ISG program is read out, but which cells supply IFN-α/β/γ in vivo was not determined by deletion of an interferon gene[r1]

## References

- [r1] Sun, L., et al. (2026). An SPP1-SOCS1 pathway constrains interferon responses in tumor-associated macrophages and shapes an immunosuppressive tumor microenvironment. Immunity. 10.1016/j.immuni.2026.04.001 | year: 2026 | if: 25.5 | weight: 25.5

## Notes

- **Cohort context**: [[pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026]]
- **Mechanism upstream**: [[spp1_tam_socs1_ifng_stat1_brake_axis]] — iSpp1 sequesters TRIM21 → SOCS1 stabilized → p-STAT1 suppressed; deletion lifts the brake
- **TME-level companion**: [[spp1_tam_antibody_immune_remodeling]] — Treg ↓, IFNγ⁺ CD4⁺ Th1-like ↑, GZMB⁺ CD8⁺ ↑, TAM/myeloid proportion ↓
- **Assay page**: [[scrna_10x_5p]] (sorted CD45⁺ and CD45⁻ mouse tumor compartments)
- **Canonical counterpart states**: [[spp1_macrophage]] (deleted), [[macro_cxcl10_tumor_restricted]] / [[macro_isg15_interferon]] (de-repressed poles), [[macro_c1qc_phagocytic]] and [[macro_lyve1_resident]] (retained)
- **Therapeutic readout**: macrophage `Spp1` deletion + anti-PD-L1 → **4/7 complete regressions** (subcutaneous); intraperitoneal `Spp1`-KO BMDMs + anti-PD-L1 + IFNγ → **70% (7/10) complete regression**[r1]