---
id: barkley2022_pancancer_cancer_cell_states
type: context
title: Pan-Cancer Malignant-Cell Cancer Cell States & TME Interaction Atlas (Barkley 2022)
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases: [Barkley 2022 pan-cancer cancer cell states, cancer cell states atlas, cancer cell state pan-cancer context, CCSS atlas]
conditions: [pan-cancer, primary-untreated, malignant, premalignant-normal-paired]
---

# Pan-Cancer Malignant-Cell Cancer Cell States & TME Interaction Atlas

> Pan-cancer atlas of **malignant-cell transcriptional states**: **19,942 malignant cells from 62 untreated primary tumors spanning 15 cancer types**, 19 tumors across 9 cancer types freshly collected at NYU (OVCA, UCEC, BRCA, PRAD, KIRC, LIHC, COAD, PDAC, GIST) plus published PDAC/LIHC/CHCA/LUAD/HNSC/SKSC/GBM/OGD/THCA cohorts[r1]. The analytical unit is the **cancer cell state** — a **combinatorial expression of 16 consensus gene modules** — not the tumor, not the patient, and not the histology[r1]. Layered on top: **Visium ST on 10 tumors** for state–TME spatial coupling and an **orthotopic FC1242 KPC** mouse model (WT vs `Rag1⁻/⁻`) as a causal test of lymphocyte dependence of the interferon state[r1].

## Spatial Compartments

> This context carries both a **dissociated scRNA-seq layer** (state discovery) and a **spot-resolution Visium layer** (state–niche coupling, 10 tumors)[r1]. The compartments below are **spatial niches defined by the three-class spot call**, not deconvolved cell-type maps — see [[visium_spot_deconvolution_nnls_mnn_nmf_three_class]][r1].

- **Malignant-only spots** — tumor-pure domains; the interior of nests, where malignant cells are the dominant transcriptional contribution[r1].
- **Normal-only spots** — residual host parenchyma/stroma without detectable malignant signal[r1].
- **'Both' spots** (malignant + host co-presence) — **reduced endothelial cells** (incomplete vascularization), **increased neutrophils**, and increased **M1/M2 macrophage polarity** in 6 gynecological/breast samples[r1]. These spots are the operational definition of the tumor–TME interface in this atlas[r1].
- **Tumor interface / leading edge** — where the EMT state concentrates; EMT is **positively co-localized with fibroblasts and endothelial cells** and **negatively correlated with other malignant cells**, i.e. it is interface-restricted rather than diffusely intratumoral[r1] ([[cancer_cell_state_spatial_niche_coupling_visium]]).
- **Interferon-response niche** — interferon-high malignant cells sit next to **macrophages** (positive, significant in 8/10 samples) and next to **T cells** (confirmed at single-cell resolution by CODEX)[r1].
- **Geographic heterogeneity caveat** — interferon-response frequency **varies by tumor location** within the same orthotopic model, so a single-region sampling can shift state proportions purely by geography[r1].

## Cell Roster

> **Roster caveat**: the primary output of this context is a set of **gene-module programs (cancer cell states)**, not a catalog of cell types. The wikilinked entries below are the **program/state-level entities** this atlas actually defines; the host compartment is profiled but its cell types are not systematically annotated here (see [[gavish2023_3ca_pan_cancer_ith_compendium]] for a program-level pan-cancer compendium of both arms)[r1].

### Pan-cancer / malignant (programs and states)
- **Framework**: [[cancer_cell_state_module_framework]] — modules are the basic units of tumor transcriptional variability; combinatorial module expression defines cancer cell states; cells cluster by **highest-scoring module**, not by patient or cancer type[r1].
- **Process modules**: cell cycle/cycling (`TOP2A`, `PCNA`), stress response (`JUN`, `FOS`, `HSPA1B`), [[interferon_response_pan_cancer_necessary_module]] (`STAT1`, `IFIT1`, MHC-I/MHC-II, `CD274`/PD-L1), hypoxia (`VEGF`, `ADM`), oxidative phosphorylation (`ATP5H`, `LAMTOR2`), metal response (metallothioneins)[r1].
- **EMT family**: [[pemt_partial_emt_litvinukova_lamc2_vim]] (pEMT; `LAMC2`, `VIM`, collagens absent) and cEMT (`COL1A1`, `FN1`; a minority of PDAC/CHCA/LUAD/GBM samples)[r1].
- **Cell-identity modules**: [[cell_identity_modules_neurological_ac_opc_npc_like]] (AC-like `APOE`/`ALDOC`, OPC-like `OLIG1`/`OLIG2`, NPC-like `DLX1`/`DLX5`), alveolar (`AGER`, `CAV1`), basal (`KRT5`, `KRT15`), squamous (`KLK10`, `LY6D`), glandular (`CLU`, `MUC5B`), ciliated (`FOXJ1`, `PIFO`)[r1].
- **Tissue-of-origin relation**: [[tissue_of_origin_module_redeployment_vs_induction]] — pEMT and interferon are *induced* in cancer vs matched normal epithelia; squamous is *unchanged* in lung/skin but induced in PDAC; glandular is increased in SKSC[r1].
- **Spatial coupling**: [[cancer_cell_state_spatial_niche_coupling_visium]][r1].
- **State-level continuity**: states are **continuous axes, not discrete clusters**; module proportions may be stable while individual cells are plastic[r1].

### Pan-cancer / host (as spatial neighbours, not annotated types)
- **Macrophages** — read out as the dominant interferon-state neighbour; M1/M2 polarity elevated in 'Both' spots of 6 gynecological/breast samples[r1].
- **T cells** — interferon-state neighbour, validated by CODEX at single-cell resolution[r1].
- **Fibroblasts and endothelial cells** — EMT-state neighbours; endothelium is *depleted* in 'Both' spots[r1].
- **Neutrophils** — *increased* in 'Both' spots[r1].

### Homo sapiens · Pan-cancer (normal baseline)
- **Normal epithelial comparators** — 4 paired cancer-vs-normal epithelial comparisons; modules are **co-opted from normal tissue** (normal fallopian tube, breast, liver) but expressed **more heterogeneously** in cancer[r1].

### Mus musculus · Pancreas (PDAC / orthotopic KPC)
- **[[fc1242_kpc_orthotopic_pancreatic_cancer_model]]** — orthotopic FC1242 (`Kras^G12D;Tp53^R172H;Pdx1^Cre`) recapitulates the cycling, stress, interferon, hypoxia and glandular modules[r1].
- **Lymphocyte depletion (`Rag1⁻/⁻` vs WT)** — interferon-response frequency is sharply lower (`p < 10⁻¹⁰`, Kolmogorov–Smirnov) while cycling/stress/hypoxia/glandular frequencies are unchanged; see [[interferon_response_module_lymphocyte_dependence_rag1_ko]][r1].

## Annotation Pitfalls

- **Cluster by highest-scoring module, not by patient or histology.** Because cells are grouped on their **maximum module score**, a cluster here denotes a *state*, not a cell of origin and not a tumor subtype[r1]. Do not relabel these clusters as [[cell_identity]] subtypes.
- **Modules are not mutually exclusive** — pEMT co-expresses with stress and interferon response. The **only mutually exclusive pair reported is cycling vs cilium**; treat every other pair as co-expression-permissive[r1].
- **Continuous, not discrete** — states form continuous axes; a threshold on a single module score is arbitrary and does not create a lineage. Plasticity is within-tumor, and state *proportions* can be stable while individual cells change state[r1].
- **Not genetically determined** — states are not explained by clone/genotype; the same state recurs across patients and cancer types, so state ≠ clone[r1].
- **'Both' spots are not a cell type**: three-class spot assignment conflates malignant with host immune/stroma inside one 55 µm spot; spot resolution is **not single-cell** and deconvolution is **regression-based**[r1] ([[visium_spot_deconvolution_nnls_mnn_nmf_three_class]]).
- **`Rag1⁻/⁻` caveat**: an immune-depleted model cannot separate **active IFN signaling** from **long-term immunoediting/selection**; residual interferon response in lymphocyte-depleted tumors implies an **NK-derived or cancer-intrinsic** source that this design does not identify[r1].
- **MHC-I is separable from the interferon module**: `B2m`, `H2-D1`, `H2-K1` are generally reduced in `Rag1⁻/⁻` **independently** of the IFN module — do not use MHC-I genes as a readout of the IFN state in mouse models[r1].
- **Dissociation, ambient RNA and enzyme-digestion stress apply**; the human data are **inDrop**, a droplet chemistry distinct from 10x 3' ([[indrop_unsorted_pancancer_malignant_scrna_barkley2022]]).
- **Malignant calling is a composite gate** — Seurat marker sets + SingleR (Human Primary Cell Atlas) + inferCNV v1.6.0; a lineage-marker-only gate would admit non-malignant epithelium[r1].
- **'Response intact, fewer cells' is the correct reading** of the `Rag1⁻/⁻` result: within the rare IFN+ cells the IFN module genes stay coordinately up-regulated — the per-cell program is unchanged, only its prevalence drops[r1].

## References

- [r1] Barkley, D., Moncada, R., Pour, M., Baron, M., Metzl-Raz, E., Maldonado, L., ... & Yanai, I. (2022). Cancer cell states recur across tumor types and form specific interactions with the tumor microenvironment. Nature Genetics, 54(8), 1192-1201. 10.1038/s41588-022-01141-9 | year: 2022 | if: 31.7 | weight: 29.7

## Notes

- **Counts to quote verbatim**: 19,942 malignant cells · 62 untreated primary tumors · 15 cancer types · NYU fresh collection 19 tumors / 9 cancer types · 16 consensus modules (9–297 genes) · Visium on 10 tumors · orthotopic FC1242 `Rag1⁻/⁻` vs WT 4 tumors per condition[r1].
- **Pipeline**: within-tumor nsNMF (ranks 5–25) → cross-tumor integration by gene-overlap graph clustering (Jaccard ≥ 5%, infomap) → 16 consensus modules; significance by overdispersion vs 10³ random gene sets → [[within_tumor_nsnmf_consensus_module_jaccard_infomap]][r1].
- **Analytical unit caveat for reuse**: to reuse this atlas on new data you must re-derive modules with the same within-tumor nsNMF → Jaccard/infomap procedure; there is no reference embedding to project into (same structural caveat as [[within_tumour_nmf_meta_program_jaccard_clustering]])[r1].
- **Proposed model of tumorigenesis**: interferon response is present in **all 15 cancer types** and is a candidate **necessary** feature; IFNγR-null tumors fail to develop and unresponsive cells accumulate, implying hallmarks (immune evasion, angiogenesis) may be enacted by **cooperating subsets** rather than uniformly by all malignant cells[r1].
- **Functional interpretation axis** — states are best understood through **spatial/architectural niche**: neighbour signaling, O₂/nutrient diffusion and niche segregation[r1].
- **Contradiction ledger**: the reconciling of Barkley 2022's pEMT module definition with Puram 2017's p-EMT program is logged in `contradictions.md` (see [[partial_emt_program_tgfbi_lamc2_mmp10]]).