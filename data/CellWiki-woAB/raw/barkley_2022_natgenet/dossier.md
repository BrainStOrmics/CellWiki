# Barkley et al. 2022 (Nature Genetics) — Cancer Cell States Recur Across Tumor Types and Form Specific Interactions with the Tumor Microenvironment

## Study Design & Scope

Barkley et al. performed **pan-cancer single-cell RNA sequencing of 19,942 malignant cells from 62 untreated primary tumors spanning 15 cancer types**, supplemented by published datasets (PDAC, LIHC, CHCA, LUAD, HNSC, SKSC, GBM, OGD, THCA). Nineteen tumors across 9 cancer types (OVCA, UCEC, BRCA, PRAD, KIRC, LIHC, COAD, PDAC, GIST) were freshly collected at NYU. Malignant cells were identified via Seurat marker sets + SingleR (Human Primary Cell Atlas) + inferCNV (v1.6.0).

The central analytical operation is **non-negative matrix factorization (nsNMF, ranks 5–25, non-overlapping gene ranking)** applied **within each tumor** to malignant cells; modules were then **integrated across tumors** by gene-overlap graph clustering (Jaccard ≥ 5%, infomap community detection), yielding **16 consensus gene modules (9–297 genes each)**. Module significance was assessed by **overdispersion** against 10³ random gene sets. SCENIC regulons were matched to modules (overlap p < 10⁻³).

The key conceptual claim: **gene modules are the basic units of tumor transcriptional variability, and their combinatorial expression defines "cancer cell states"** — continuous, not discrete, and not genetically determined. Cells cluster by *highest-scoring module*, **not by patient or cancer type**.

---

## The Sixteen Consensus Modules

### Process modules (recurrently identified across cancer types)

| Module | Representative markers | Notes |
|---|---|---|
| **Cell cycle / cycling** | TOP2A, PCNA | Mutually exclusive with cilium module |
| **Stress response** | JUN, FOS, HSPA1B | Co-expresses with pEMT, IFN |
| **Interferon response** | STAT1, IFIT1, MHC-I, MHC-II (B2M, H2-D1, H2-K1 in mouse), CD274/PD-L1 | Present in all 15 cancer types |
| **Hypoxia** | VEGF, ADM | |
| **Oxidative phosphorylation** | ATP5H, LAMTOR2 | |
| **Metal response** | metallothioneins | |
| **cEMT (complete EMT)** | COL1A1, FN1 | Minority of samples (PDAC, CHCA, LUAD, GBM) |
| **pEMT (partial EMT)** | LAMC2, VIM (lacks collagens) | HNSC, SKSC, GBM; elevated across all 4 paired cancer types vs normal |

### Cell-identity modules (tissue/cell-of-origin–related)

| Module | Markers | Cancer types |
|---|---|---|
| **Alveolar** | AGER, CAV1 | LUAD |
| **Basal** | KRT5, KRT15 | |
| **Squamous** | KLK10, LY6D | |
| **Glandular** | CLU, MUC5B | |
| **Ciliated** | FOXJ1, PIFO | Endometrioid OVCA, UCEC, LUAD, GBM; also normal fallopian tube/lung |
| **Neurological (brain)** | AC-like (APOE, ALDOC); OPC-like (OLIG1, OLIG2); NPC-like (DLX1, DLX5) | GBM |

Tumor-type–specific malignant identification markers: WFDC28 (OVCA/UCEC), CLU/MGP (BRCA), LAMC2/TM4SF1 (PDAC), CEACAM5 (COAD), APOH (LIHC), TMPRSS2/CLDN4 (PRAD), CA9 (KIRC), PDGFRA/KCNK3/ANO1 (GIST).

---

## Cancer Cell States — Continuous, Combinatorial, Plastic

- Module scores form **axes**; cells are scored per module and cluster by **highest-scoring module** rather than by patient or histology.
- **Modules are not mutually exclusive**: pEMT co-expresses with stress and interferon response; the *exception* is cycling vs cilium, which are mutually exclusive (distinct states).
- **Tissue-of-origin vs redeployment**: pEMT is **higher in cancer than in matched normal epithelia**; interferon response higher in LUAD and SKSC vs normal; squamous is unchanged in lung/skin (normal squamous exists) but **induced in PDAC vs normal duct** (partial squamous metaplasia — classical TFF1/CEACAM6 vs basal KRT15/LY6D); glandular unchanged in LUAD/PDAC but increased in SKSC.
- **Modules were co-opted from normal tissues** (normal fallopian tube, breast, liver), but are expressed more heterogeneously in cancer.

---

## Spatial Transcriptomics (Visium, 10 tumors)

Ten tumors profiled: OVCA NYU1/3, UCEC NYU3, BRCA NYU0/1/2, PDAC NYU1, GIST NYU1/2, LIHC NYU1. Spot deconvolution via NNLS (single-cell average profiles), MNN, and NMF; each spot was labelled **Malignant / Normal / Both**. Annotation was validated using a PDX melanoma brain-metastasis model with human-vs-mouse read separation.

**Spatial scores:**
- **Neighborhood score** = fraction of immediately adjacent spots containing a given cell type (≤1 ring, ≤7 neighbours).
- **Proximity score** = 1/(1 + distance), spot distance = 100 µm.

**'Both' spots** (malignant + host): characterized by **reduced endothelial cells** (incomplete vascularization) and **increased neutrophils**; M1/M2 macrophage polarity was increased in 6 gynecological/breast samples (anti-tumor macrophage activity adjacent to cancer cells).

**Co-localization findings:**

| Pair | Direction | Evidence |
|---|---|---|
| Interferon response ↔ macrophages | **Positive** | significant in 8/10 samples; confirmed by proximity score |
| Interferon response ↔ T cells | **Positive** | validated at single-cell resolution by **CODEX** |
| EMT ↔ fibroblasts & endothelial cells | **Positive** | EMT localized to interface / leading edge |
| EMT ↔ other malignant cells | **Negative** | interface-restricted |

---

## Mouse Model Validation — IFN Response Requires Lymphocytes

Orthotopic **FC1242** KPC-derived pancreatic tumors (Kras^G12D;Tp53^R172H;Pdx1^Cre) were implanted in wild-type C57BL/6 vs **Rag1⁻/⁻** (lacking T and B cells); 10x Chromium scRNA-seq on 4 tumors per condition.

- Modules **recapitulated** in the orthotopic model: cycling, stress, interferon, hypoxia, glandular.
- **Rag1⁻/⁻ vs WT**: cycling, stress, hypoxia, glandular frequencies comparable; **interferon response significantly lower in Rag1⁻/⁻ (p < 10⁻¹⁰, Kolmogorov–Smirnov)**.
- Within the rare IFN-expressing cells, IFN-module genes remain **coordinately up-regulated** — the response is intact, there are simply fewer cells.
- **MHC-I genes (B2m, H2-D1, H2-K1) are generally down in Rag1⁻/⁻** — an IFN-independent effect, separable from the IFN module itself.
- **Residual IFN response in lymphocyte-depleted tumors** implies an extrinsic (NK-derived IFN) or cancer-intrinsic source.
- **IFN response frequency also varies by tumor location** within the same model.
- Caveat: the design cannot separate active signaling from long-term immunoediting/selection.

---

## Methods / Caveats

- Human scRNA-seq: **inDrop**, unsorted dissociation of 4–5 mm³ pieces; QC > 500 UMIs, < 30% mito/ribo; Seurat v4.0.3.
- Malignant identification: Seurat markers + SingleR + inferCNV.
- NMF module integration: Jaccard ≥ 5% graph clustering (infomap); significance by overdispersion (10³ random gene sets).
- SCENIC regulons mapped onto modules; TFs tabulated in Supplemental Table 4.
- ST is **not single-cell resolution** — deconvolution is regression-based and 'Both' spots conflate host immune/stroma with malignant signal.
- Dissociation, ambient RNA, and spot-resolution limits apply throughout.

---

## Discussion / Interpretations

- **Gene modules are the basic units of tumor transcriptional variability**; combinatorial module expression defines cancer cell states.
- **Cancer cell states are not genetically determined** but reflect **cellular plasticity**; state *proportions* may be stable while individual cells are plastic.
- **IFN response is present across all 15 cancer types** — plausibly a necessary feature of tumorigenesis (supporting growth of unresponsive cells; IFNγR-null tumors fail to develop; unresponsive cells accumulate).
- **Cancer hallmarks may be enacted by subsets of cooperating cells** (angiogenesis, immune evasion via subsets), benefiting the tumor as a whole.
- The functional role of states is best understood through **spatial/architectural niche** — neighbour signaling, O₂/nutrient diffusion, niche segregation.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "barkley2022_pancancer_cancer_cell_states",
    "action": "create",
    "title": "Pan-Cancer Malignant-Cell Cancer Cell States & TME Interaction Atlas (Barkley 2022; 19,942 malignant cells, 62 tumors, 15 cancer types; inDrop scRNA-seq + Visium ST + KPC Rag1-/- validation)",
    "cl_id": null,
    "parent": null,
    "notes": "NYU fresh collection (19 tumors, 9 cancer types) plus published PDAC/LIHC/CHCA/LUAD/HNSC/SKSC/GBM/OGD/THCA; within-tumor nsNMF (ranks 5-25) integrated by Jaccard>=5% infomap into 16 consensus modules (9-297 genes); module significance by overdispersion vs 10^3 random gene sets; SCENIC regulon matching (p<10^-3); Visium ST on 10 tumors with NNLS/MNN/NMF spot deconvolution; PDX melanoma brain-metastasis human-vs-mouse read separation validation; orthotopic FC1242 KPC in WT vs Rag1-/-."
  },
  {
    "type": "feature",
    "id": "cancer_cell_state_module_framework",
    "action": "create",
    "title": "Cancer Cell State Framework — Combinatorial Expression of 16 Consensus Gene Modules Defines Continuous, Not Genetically Determined, Malignant States",
    "cl_id": null,
    "parent": null,
    "notes": "Gene modules are the basic units of tumor transcriptional variability; cells scored per module and clustered by highest-scoring module, NOT by patient or cancer type. Modules are not mutually exclusive (pEMT co-expresses with stress + interferon) except cycling vs cilium; states are continuous, not discrete clusters, and reflect cellular plasticity rather than genotype. State proportions may be stable while individual cells are plastic."
  },
  {
    "type": "feature",
    "id": "pemt_partial_emt_litvinukova_lamc2_vim",
    "action": "create",
    "title": "pEMT (Partial Epithelial-Mesenchymal Transition) Module — LAMC2+ VIM+ Lacking Collagens; Redeployed Higher in Cancer vs Normal Epithelia",
    "cl_id": null,
    "parent": "partial_emt_program_tgfbi_lamc2_mmp10",
    "notes": "Distinct from cEMT (COL1A1+ FN1+, minority of PDAC/CHCA/LUAD/GBM). pEMT present in HNSC, SKSC, GBM and elevated in all 4 paired cancer-vs-normal comparisons. Co-expresses with stress and interferon modules; spatially localizes to the tumor interface / leading edge; positively co-localized with fibroblasts and endothelial cells and negatively correlated with other malignant cells in Visium. NB: non-prefixed slug preferred; canonical KB page for p-EMT is partial_emt_program_tgfbi_lamc2_mmp10 — this entry captures the Barkley module definition as a candidate refinement."
  },
  {
    "type": "feature",
    "id": "interferon_response_module_lymphocyte_dependence_rag1_ko",
    "action": "create",
    "title": "Interferon Response Module Requires Lymphocytes — Significantly Reduced in Rag1-/- Orthotopic KPC Tumors (p<10^-10, KS test); Response Intact Within Fewer Cells",
    "cl_id": null,
    "parent": null,
    "notes": "Rag1-/- (no T/B cells) vs WT C57BL/6, orthotopic FC1242 (KrasG12D;Tp53R172H;Pdx1Cre), 4 tumors each, 10x Chromium. Cycling, stress, hypoxia, glandular frequencies unchanged; IFN frequency sharply lower. IFN genes remain coordinately up-regulated inside the rare IFN+ cells (response intact, fewer cells). MHC-I (B2m, H2-D1, H2-K1) reduced in Rag1-/- independent of IFN module. Residual IFN in lymphocyte-depleted tumors implies NK-derived or cancer-intrinsic source. IFN frequency also varies by tumor location. Caveat: signaling vs immunoediting/selection cannot be separated."
  },
  {
    "type": "feature",
    "id": "interferon_response_pan_cancer_necessary_module",
    "action": "create",
    "title": "Interferon Response Present in All 15 Cancer Types — Candidate Necessary Feature of Tumorigenesis (IFNgammaR-Null Tumors Fail to Develop)",
    "cl_id": null,
    "parent": null,
    "notes": "Consensus module (STAT1, IFIT1, MHC-I, MHC-II, CD274/PD-L1) recurrent across every cancer type profiled. Proposed model: IFN response may support growth of unresponsive cells; IFNγR-null tumors fail to develop and unresponsive cells accumulate. Hallmarks such as immune evasion may be enacted by cooperating subsets rather than uniformly by all malignant cells."
  },
  {
    "type": "feature",
    "id": "cancer_cell_state_spatial_niche_coupling_visium",
    "action": "create",
    "title": "Spatial Coupling of Cancer Cell States to TME Neighbours — IFN↔Macrophage/T Cell (Positive), EMT↔Fibroblast/Endothelium (Positive, Interface-Restricted), 'Both' Spots Endothelial-Low Neutrophil-High",
    "cl_id": null,
    "parent": null,
    "notes": "Visium on 10 tumors (OVCA NYU1/3, UCEC NYU3, BRCA NYU0/1/2, PDAC NYU1, GIST NYU1/2, LIHC NYU1); NNLS/MNN/NMF deconvolution into Malignant/Normal/Both spots. Neighborhood score = fraction of adjacent spots (<=1 ring, <=7 neighbours); proximity score = 1/(1+distance), 100 micrometre spot distance. IFN↔macrophage positive significant in 8/10 samples; IFN↔T cell validated at single-cell resolution by CODEX; EMT↔fibroblast and endothelium positive and EMT negatively correlated with other malignant cells (leading edge). 'Both' spots: reduced endothelial cells (incomplete vascularization), increased neutrophils, increased M1/M2 macrophage polarity in 6 gynecological/breast samples."
  },
  {
    "type": "feature",
    "id": "tissue_of_origin_module_redeployment_vs_induction",
    "action": "create",
    "title": "Tissue-of-Origin Baseline vs Cancer Redeployment (pEMT and IFN Induced; Squamous Induced in PDAC as Partial Squamous Metaplasia; Glandular Increased in SKSC)",
    "cl_id": null,
    "parent": null,
    "notes": "pEMT higher in cancer than matched normal epithelia across all 4 paired comparisons; interferon higher in LUAD and SKSC vs normal. Squamous module unchanged in lung/skin where normal squamous epithelium exists, but induced in PDAC vs normal duct (partial squamous metaplasia: classical TFF1/CEACAM6 vs basal KRT15/LY6D). Glandular unchanged in LUAD/PDAC but increased in SKSC. Ciliated module (FOXJ1, PIFO) also present in normal fallopian tube/lung and in endometrioid OVCA, UCEC, LUAD, GBM. Modules co-opted from normal tissue but expressed more heterogeneously in cancer."
  },
  {
    "type": "assay",
    "id": "within_tumor_nsnmf_consensus_module_jaccard_infomap",
    "action": "create",
    "title": "Within-Tumor nsNMF (Ranks 5-25, Non-Overlapping Gene Ranking) → Cross-Tumor Jaccard>=5% Infomap Consensus Gene Modules; Overdispersion Significance vs 10^3 Random Gene Sets",
    "cl_id": null,
    "parent": "within_tumour_nmf_meta_program_jaccard_clustering",
    "notes": "Barkley 2022 module pipeline: nsNMF applied inside each tumor on malignant cells; modules integrated across tumors by gene-overlap graph clustering (Jaccard>=5%, infomap community detection) yielding 16 consensus modules of 9-297 genes. Significance by overdispersion (-log10 p against 10^3 random genesets). SCENIC regulons matched to modules (overlap p<10^-3); TFs tabulated in Supplemental Table 4."
  },
  {
    "type": "assay",
    "id": "indrop_unsorted_pancancer_malignant_scrna_barkley2022",
    "action": "create",
    "title": "inDrop Unsorted Dissociation scRNA-seq Workflow (4-5 mm^3 Pieces, >500 UMI, <30% mito/ribo QC, Seurat v4.0.3; SingleR + inferCNV Malignant Calling)",
    "cl_id": null,
    "parent": "scrna_10x_3p",
    "notes": "Human scRNA-seq run on the inDrop platform on unsorted dissociated tumor; QC gates >500 UMIs and <30% mitochondrial/ribosomal reads; Seurat v4.0.3. Malignant cells assigned by Seurat marker sets + SingleR (Human Primary Cell Atlas) + inferCNV v1.6.0. Note: distinct from the KB's 10x 3' entries — inDrop is a separate droplet chemistry."
  },
  {
    "type": "assay",
    "id": "visium_spot_deconvolution_nnls_mnn_nmf_three_class",
    "action": "create",
    "title": "Visium Spot Deconvolution (NNLS on Single-Cell Average Profiles / MNN / NMF) into Malignant / Normal / 'Both' Spots, Validated by Human-vs-Mouse PDX Read Separation",
    "cl_id": null,
    "parent": "visium_spatial",
    "notes": "Three-class spot assignment rather than full cell-type deconvolution; 'Both' spots explicitly capture malignant + host immune/stroma co-presence. Annotation validated in a PDX melanoma brain-metastasis model by separating human (malignant) from mouse (stromal) reads. Caveat: ST is not single-cell resolution; deconvolution is regression-based."
  },
  {
    "type": "feature",
    "id": "cell_identity_modules_neurological_ac_opc_npc_like",
    "action": "create",
    "title": "Neurological Cell-Identity Modules in Malignant Cells — AC-like (APOE+ ALDOC+), OPC-like (OLIG1+ OLIG2+), NPC-like (DLX1+ DLX5+) Recapitulated as Cancer Cell States",
    "cl_id": null,
    "parent": "neftel2019_glioblastoma_cellular_states_scrna",
    "notes": "Barkley 2022 identifies the same AC-like / OPC-like / NPC-like neurological identity modules recovered in GBM, congruently with Neftel 2019's four gbm_malignant_*_state entries; here they are recovered as consensus identity modules shared across tumor types rather than as GBM-specific phenotypes. Other identity modules in the same family: alveolar (AGER, CAV1; LUAD), basal (KRT5, KRT15), squamous (KLK10, LY6D), glandular (CLU, MUC5B), ciliated (FOXJ1, PIFO)."
  },
  {
    "type": "cell_identity",
    "id": "fc1242_kpc_orthotopic_pancreatic_cancer_model",
    "action": "create",
    "title": "FC1242 KPC-Derived Orthotopic Pancreatic Cancer Model (KrasG12D;Tp53R172H;Pdx1Cre) Recapitulating Cycling, Stress, Interferon, Hypoxia and Glandular Modules",
    "cl_id": null,
    "parent": null,
    "notes": "Syngeneic KPC-derived line implanted orthotopically in C57BL/6 WT vs Rag1-/- (4 tumors each), 10x Chromium scRNA-seq. Used as the causal test of lymphocyte dependence of the interferon module; the model also shows IFN frequency varies by tumor location."
  }
]
```