---
id: pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026
type: context
title: Pan-Cancer Human Monocyte/Macrophage Atlas + Spp1-KO Mouse Tumor Models (Sun 2026)
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases:
  - Sun 2026 SPP1-SOCS1 TAM atlas
  - Sun 2026 pan-cancer monocyte/macrophage atlas
  - SPP1-TRIM21-SOCS1 IFN brake cohort
  - Macro-SPP1 pan-cancer atlas Sun 2026
conditions: [pan-cancer, tumor, adjacent normal, peripheral blood, MC38, LLC1, APC-DSS, Spp1-KO]
---

# Pan-Cancer Human Monocyte/Macrophage Atlas + Spp1-KO Mouse Tumor Models (Sun 2026)

> Two-arm resource built around a single mechanistic claim: **intracellular SPP1 (iSpp1) in TAMs acts as a signal-transduction brake on IFNγ/STAT1 signaling** by sequestering the E3 ligase TRIM21 away from SOCS1[r1]. The **human arm** is a pan-cancer monocyte/macrophage compendium (12 cancer types, 15 datasets, 135 donors, n = 182,158 cells) that fixes SPP1⁺ TAM as the highest-SPP1, tumor-enriched, ICB-non-responder-associated macrophage state[r1]; the **mouse arm** is a conditional macrophage deletion (`Spp1-flox × Lyz2-Cre`) across MC38 colorectal, LLC1 lung and APC/DSS orthotopic colorectal tumor models that shows loss of macrophage Spp1 de-represses ISGs and re-wires the TME toward IFNγ⁺ CD4⁺ and GZMB⁺ CD8⁺ immunity[r1].

## Cohort Frame

### Human pan-cancer arm
- **Scale**: **n = 182,158 cells** · **12 cancer types** · **15 datasets** · **135 donors**[r1]
- **Analytic stack**: **Seurat v5.0.1** + **Harmony** integration (top 30 PCs) · KNN clustering at **resolution 0.4** · UMAP visualization · **Ro/e** tissue-preference testing against adjacent normal and PBMC · Wilcoxon DEGs (>25% cells expressing, adj p < 0.05, log2FC > 0.5) · **GSVA / AddModuleScore** program scoring[r1]
- **Taxonomy**: **8 subsets** resolved from a 6-marker axis (`CXCL10`, `SPP1`, `C1QC`, `MACRO`, `LYVE1`, `MKI67`) — 2 monocyte compartments (**Mono-CD14**, **Mono-CD16**) + 6 macrophage/monocyte-lineage states (**CXCL10⁺**, **SPP1⁺**, **C1QC⁺**, **MACRO**, **LYVE1⁺**, **MKI67⁺**)[r1]
- **Skin of the analysis**: the `MACRO` label is a *cohort-internal* pan-macrophage cluster name, not a biological cell state; do not propagate it as an identity[r1]

### Mouse tumor arm
- **Genotype**: conditional deletion **`Spp1-flox × Lyz2-Cre`** (macrophage/Myeloid-selective)[r1]
- **Models**: **MC38** (colorectal adenocarcinoma, subcutaneous and intraperitoneal) · **LLC1** (Lewis lung carcinoma) · **APC/DSS** (orthotopic, autochthonous colorectal)[r1]
- **Assay**: **10x Genomics 5′ scRNA-seq** of FACS-sorted compartments, **CellRanger v6.12 / mm10** — **17,659 CD45⁺ cells** (conditional KO), **12,298 CD45⁺ cells** (mix / reconstitution model), **15,275 CD45⁻ cells**[r1]
- **Immune atlas depth**: CD45⁺ composition resolves macrophages, monocytes, neutrophils and DCs; **5 macrophage subsets — `C1qc⁺`, `Cxcl9⁺`, `Spp1⁺`, `Isg15⁺`, `Lyve1⁺`**[r1]
- **Orthogonal arms**: flow cytometry + multiplex immunofluorescence (CD45, CD11b, Ly-6G, NK1.1, CD19, CD8α, CD4, SPP1) · Transwell T-cell migration · **clodronate-liposome** macrophage depletion · intratumoral **siRNA-LNP** (2′-O-Me / 2′-F, phosphorothioate) · **anti-PD-L1** · **NOD-SCID Mix** reconstitution (lymphocyte-dependence test) · qPCR / Western blot (Stat1, p-Stat1 S727 & Y701, Socs1, Trim21, β-actin) · co-IP + mass spectrometry with **3XFlag-tagged iSpp1** vs **sSpp1**[r1]
- **Pharmacological probes**: **Bortezomib** (proteasome) vs **Bafilomycin A1** (autophagy-lysosome) · **Stattic** (STAT3) · **SIS3** (SMAD3) · **ciforadenant** (adenosine A2A receptor antagonist)[r1]

## Spatial Compartments

> Candidate prior pools by compartment; marker tables live on the `[[cell_identity]]` pages, not here.

- **Tumor bed (Ro/e-enriched vs adjacent normal and PBMC)**: [[spp1_macrophage]], [[macro_cxcl10_tumor_restricted]], [[macro_c1qc_phagocytic]], and the `MKI67⁺` proliferating TAM pool[r1]
- **Adjacent normal tissue (resident-like pole)**: [[macro_lyve1_resident]] (LYVE1⁺ tissue-resident), the `MACRO` pan-macrophage cluster[r1]
- **Peripheral blood (monocyte reservoir)**: [[mono_cd14_vcan]] (Mono-CD14) and the `Mono-CD16` non-classical compartment, both resolved as separate compartments in the 8-subset taxonomy[r1]
- **IFN-high niche**: [[macro_isg15_interferon]] — the state whose program (ISGs) is de-repressed in the Spp1-KO mouse arm[r1]
- **Mouse TME (5 macrophage states)**: `C1qc⁺`, `Cxcl9⁺`, `Spp1⁺`, `Isg15⁺`, `Lyve1⁺` — with `Cxcl9⁺` becoming dominant after Spp1 loss[r1]

## Cell Roster

### Human pan-cancer — monocyte compartments
- [[mono_cd14_vcan]] (Mono-CD14; `CD14⁺` classical compartment)[r1]
- `Mono-CD16` (`FCGR3A⁺` non-classical compartment; not yet paged)[r1]

### Human pan-cancer — macrophage / monocyte-lineage states (6)
- [[spp1_macrophage]] (Macro-SPP1; **highest-expressed marker in TAMs across cancer types**, exceeding `Gapdh`/`Actb`)[r1]
- [[macro_cxcl10_tumor_restricted]] (CXCL10⁺ M1-like; tumor-enriched)[r1]
- [[macro_c1qc_phagocytic]] (C1QC⁺; tumor-enriched)[r1]
- [[macro_lyve1_resident]] (LYVE1⁺; resident branch)[r1]
- [[macro_isg15_interferon]] (ISG15⁺; IFN-inducible state)[r1]
- `MKI67⁺` proliferating TAM (tumor-enriched; not yet paged)[r1]
- `MACRO` pan-macrophage cluster — cohort-internal pan-marker label[r1]

### Mouse — 5 macrophage subsets (`Spp1-flox × Lyz2-Cre` tumors)
- `C1qc⁺` → [[macro_c1qc_phagocytic]][r1]
- `Cxcl9⁺` → M1-like state, **dominant after Spp1 loss** (see [[spp1_ko_tam_isg_reprogramming]])[r1]
- `Spp1⁺` → [[spp1_macrophage]] — the deleted population[r1]
- `Isg15⁺` → [[macro_isg15_interferon]][r1]
- `Lyve1⁺` → [[macro_lyve1_resident]][r1]

### Mouse — lymphoid & non-immune compartments
- `IFNγ⁺ CD4⁺` Th1-like cells (up in Spp1-KO), `GZMB⁺ CD8⁺` cells (up), Tregs (down) — see [[spp1_tam_antibody_immune_remodeling]][r1]
- **CD45⁻ compartment** (malignant cells, endothelial cells, CAFs): elevated type I/II IFN response, ISG and MHC-I signatures in Spp1-KO[r1]

### Composition Delta (Spp1-KO vs Spp1-WT)
- **Down**: Tregs; TAM / myeloid proportion[r1]
- **Up**: IFNγ⁺ CD4⁺ (Th1-like) cells; GZMB⁺ CD8⁺ cells; CD4⁺/CD8⁺ T and NK cell proportions; `Cxcl9⁺` macrophage state share; ISG program (`Cxcl9`, `Cxcl10`, `Isg15`, `Nos2`, `Stat1`, `Irf1`)[r1]
- **Isogenic therapeutic delta**: macrophage `Spp1` deletion + anti-PD-L1 → **4/7 complete regressions** (subcutaneous); intraperitoneal `Spp1`-KO BMDMs + anti-PD-L1 + IFNγ → **70% (7/10) complete regression**[r1]

## Annotation Pitfalls

- **`SPP1` is not macrophage-exclusive**: `SPP1` is also expressed by fibroblasts, epithelium and endothelium, so ambient RNA can inflate SPP1⁺ TAM calls — co-gate on `CD68`/`C1QA` (see [[ambient_rna_contamination]])[r1]
- **The mouse `Cxcl9⁺` state is not an independent lineage**: in this model it is the **M1-like activation extreme of TAMs**, and its expansion is a *state shift* of existing TAMs after Spp1 loss, not a new recruiting wave[r1]
- **scRNA-seq underrepresents granulocytes**: MDSCs and neutrophils are depleted in these droplet libraries; **`SPP1⁺` neutrophils are essentially undetectable in this model**, which conflicts with the pan-cancer TAN map where [[neutrophil_tan_spp1]] is a distinct state — do not read the mouse arm as evidence against the existence of SPP1⁺ TANs[r1]
- **`SPP1` isoform matters more than `SPP1` abundance**: the mechanism requires the **signal-sequence-excluded intracellular isoform (iSpp1)**; secreted (`sSpp1`) or recombinant protein does **not** reproduce the TRIM21 binding. Bulk `SPP1` quantification therefore cannot distinguish functional from non-functional pools (see [[spp1_tam_socs1_ifng_stat1_brake_axis]])[r1]
- **Lymphocyte-dependence**: the antitumor effect is lost in **NOD-SCID Mix** reconstituted mice but intact in C57BL/6J Mix — and SPP1 in TAMs does **not** directly affect cancer-cell proliferation (clone formation / co-culture). Any single-cell association must be read as an immune-mediated axis[r1]
- **Extracellular antibody targeting fails**: anti-SPP1 antibody approaches did not phenocopy the genetic deletion, because the function is intracellular. This is a mechanism-level, not a delivery-level, negative result[r1]
- **Cross-arm species gap**: the human arm is **observational (Ro/e, GSVA, correlation)**; the causal perturbation exists only in the mouse arm. SPP1–TRIM21–SOCS1 statements in human are inferred by orthology + conservation, not by human perturbation[r1]
- **Low-SPP1 cancer types**: TAM `SPP1` expression is low in **multiple myeloma and some lymphoid cancers** — the axis is untested there and the atlas should not be extrapolated[r1]
- **`MACRO` label is not an identity**: it is a cohort-internal pan-macrophage cluster that summarizes the shared macrophage program; it must not be created as a `cell_identity` page[r1]
- **ICB association is correlational and cross-cohort**: higher TAM `SPP1` in non-responders / progressive disease was read from CRC, BRCA and RCC datasets; there was no prospective ICB interventional arm[r1]

## References

- [r1] Sun, L., et al. (2026). An SPP1-SOCS1 pathway constrains interferon responses in tumor-associated macrophages and shapes an immunosuppressive tumor microenvironment. Immunity. 10.1016/j.immuni.2026.04.001 | year: 2026 | if: 25.5 | weight: 25.5

## Notes

- **Core mechanism page**: [[spp1_tam_socs1_ifng_stat1_brake_axis]]
- **Mouse-arm readouts**: [[spp1_ko_tam_isg_reprogramming]] (ISG de-repression, `Cxcl9⁺` shift), [[spp1_tam_antibody_immune_remodeling]] (Treg ↓, Th1/GZMB⁺ CD8⁺ ↑, 4/7 and 70% regressions)
- **Inducer page**: [[spp1_tam_a2a_adenosine_signaling]] (hypoxia, IL-10–STAT3, TGFβ–SMAD3, adenosine A2A; ciforadenant-sensitive)
- **Program page**: [[spp1_tam_metastasis_specific_signature]] (angiogenesis / hypoxia / cell–matrix adhesion / TGFβ production / negative regulation of adaptive immunity)
- **Anchor identity**: [[spp1_macrophage]] — the state the whole resource is organized around
- **Comparison contexts**: [[pan_cancer_myeloid_atlas_cheng2021]] (Cheng 2021, 15 cancer types, 138,161 cells, 10x 5′ V3, Ro/e + GSVA) — independently describes the SPP1/C1QC TAM axis; [[crc_liver_metastasis_multiregion_liu2022]] (Liu 2022, CRLM, 323,444 CD45⁺ cells) — the malignancy-driven, angiogenesis-highest SPP1⁺ TAM (`c54_Mph-SPP1`)
- **Assay note**: the mouse arm is [[scrna_10x_5p]] (sorted CD45⁺ and CD45⁻ compartments); the human integration used Harmony on top 30 PCs
- **Synthesis position**: this cohort supplies the **functional mechanism** that the earlier descriptive pan-cancer atlases lacked — SPP1⁺ TAM is not merely an angiogenesis-high, poor-prognosis marker but an active **cell-intrinsic brake on IFNγ/STAT1** that can be lifted by intracellular SPP1 targeting plus PD-L1 blockade