# Gavish et al. 2023 — Hallmarks of Transcriptional Intratumour Heterogeneity Across a Thousand Tumours

## Study & Compendium Architecture

Gavish et al. (Nature 2023) assembled the **3CA** (Cancer Cell heterogeneity Compendium from single-cell Analyses) — a pan-cancer curation of **77 studies, 1,456 tumour samples (1,163 after quality control), 24 cancer types, 2,591,545 cells**. Two analytical arms sit on top of this compendium:

1. **Malignant-cell arm** — 686,690 high-quality malignant cells called by **expression-inferred CNAs** (Tirosh 2016a); 67% of carcinoma samples retain non-malignant epithelial cells, so epithelial identity alone cannot separate malignant from normal. Borderline-CNA cells were excluded as probable doublets/low-quality rather than assigned.
2. **T-cell arm** — 195,881 T cells from 34 studies across 20 cancer types, with 1,199,312 non-malignant cells across 7 common + 31 other cell types providing context.

**Deliberate methodological choice: no cross-study integration for the ITH analysis.** Instead, NMF (K = 4–9) was run *within each tumour* on malignant cells, yielding **5,547 robust NMF programs** (top-50 genes each). Cross-tumour comparability was then recovered post hoc by **Jaccard clustering of programs → 41 meta-programs (MPs) in 11 families**. This design avoids batch-effect confounding at the cost of cross-study integration, and it grounds the central definition: **an MP is a coordinated gene set upregulated in a subpopulation of a given tumour — i.e. a relative cellular state superimposed on a tumour-specific baseline.**

Analogously, T-cell programs (1,454 robust NMF programs) collapsed into **16 T-cell meta-programs (MPTs)**.

## The 41 Meta-Programs and the 11 Hallmarks of Transcriptional ITH

MPs group into **11 families (hallmarks)**: cell cycle (G2/M MP1, G1/S MP2; HMG-box-enriched MP3; chromatin-regulator MP4), stress/hypoxia (MP5–7), EMT/mesenchymal (MP12–16 incl. **MP14 hybrid mesenchymal+epithelial EMT** and **MP15 glioma-specific mesenchymal**; EMT-III as the general member), proteasomal degradation (MP8), EpiSen (MP19), MYC-targets (MP20), respiration (MP21), interferon/MHC-II, protein maturation, translation initiation, UPR, cilia, secreted, unassigned, metal-response/glutathione, lineage programs (PDAC-classical, skin-pigmentation, astrocyte, NPC/OPC, oligodendrocyte, alveolar, glioma NPC, hemato-related, Ig, RBC, platelet).

**Coverage**: MPs explain **66% of robust NMF programs**; **54% of malignant cells** are enriched for ≥1 MP; **59% of Louvain clusters** are enriched for ≥1 MP.

**Frequency classes** — 7 "general" MPs (G1/S, G2/M, stress, hypoxia, interferon, EMT-III, MYC-targets), 21 "shared" (3–12 cancer types), and **13 context-specific** (1–2 cancer types: glioma, melanoma, hematologic, squamous [HNSCC/skin], renal, lung adenocarcinoma). The two most abundant hallmarks are **cell cycle and stress**. Notably, **hypoxia, MYC-targets, respiration, cilia and secreted programs are absent in cancer cell lines**, while protein regulation programs are line-enriched — a direct caveat on cell-line-based ITH inference.

## Malignant–Immune Coupling at the Tumour Level

Tumour-level MP and MPT scores were correlated per study and averaged. Six pairs reach significance (FDR < 0.05): four are **same-process pairs** (cell cycle, stress, respiration, MYC-targets — malignant and T cells independently transcribing the same functional module). Two are cross-process: **MP8 proteasomal degradation ↔ MPT1 cytotoxicity (positive)** and **MP8 ↔ MPT6 dysfunction/exhaustion (negative in individual studies, not pan-study)**. The proposed interpretation — proteasome-lowered MHC-I antigen presentation blunting T-cell activation and exhaustion — is explicitly a hypothesis, not a demonstrated mechanism.

## Key Marker & State Details

**MPT6 (dysfunction/exhaustion)** — the canonical tumour T-cell state here: **PDCD1 (PD-1), TIGIT, KLRB1 (CD161), BTLA** co-inhibitory receptors; **TOX, TOX2** transcription factors; **CXCL13** secreted chemokine. It sits alongside MPT5 (glycolysis/MYC-targets), MPT7 (chromatin), MPT8 (interferon), MPT9 (MHC-II), MPT10 (heat shock), MPT11 (stress/apoptosis), MPT12 (respiration/proteasome). The four abundant MPTs (**cell cycle, cytotoxic, naïve, regulatory T cell**) account for ~76% of programs.

**Critical framing caveat**: identical functional enrichment is frequently carried by **different genes** in malignant vs T cells. **Interferon and MHC-II are coupled in malignant MPs but split across T-cell MPTs** — MP identity is process-level, not gene-level, and cannot be transferred naively across compartments. Conversely, **low-abundance MPTs are mostly shared across cancer types**, in contrast to low-abundance malignant MPs (which are context-specific) — a genuine biological asymmetry between immune and malignant ITH.

## Tissue Specificity, Lineage Programs, and Niche Relationships

- **Glioma** — lineage-related MPs among the most abundant: **4 lineage-hallmark MPs = 36% of robust NMFs**, plus glioma-specific MES (MP15), NPC, astrocyte and OPC-like programs. Malignant ITH here recapitulates neurodevelopmental cell types.
- **Lineage-related MPs are absent in some well-sampled cancers** (ovarian, breast). A lenient method recovered **Androgen Receptor (AR)** variability in a small breast-cancer fraction; low-data tumours (osteosarcoma) may simply lack detection — an explicit **detection-vs-biology caveat**.
- **Renal cancer only** — glutathione and **metal-response** MPs are variable, despite higher absolute expression elsewhere (variability ≠ expression level).
- **MP30 PDAC-classical** — classically PDAC-restricted, but also variable in **lung, colorectal, liver and HNSCC**. In LUAD it associates with **KRAS mutation (p = 0.0032)** and with **invasive mucinous adenocarcinoma histology (p = 9.7 × 10⁻¹⁰)**.
- **Variability ≠ activity**: proteasomal degradation/translation-initiation are most *variable* in prostate despite low activity; interferon variability peaks in breast; hypoxia in sarcoma/glioma; respiration in brain tumours; **MYC-targets are highest-activity yet least-variable in cell lines**.

## Differentiation, Proliferation Trade-off, and Therapeutic Implications

**Proliferation vs EpiSen**: maximum cell-cycle MP score is slightly *negatively* correlated with all other MPs, but strongest with **EpiSen (MP19, P = 9.8 × 10⁻³²)** — EpiSen occurs in **131 tumours across 9 tumour types**. Slightly positive partners are **respiration (MP21), proteasomal degradation (MP8), and MYC-targets (MP20, strongest positive, P = 1.8 × 10⁻²³)**. This places MYC as the mitogenic partner of cell-cycle and EpiSen as its antagonistic senescent pole.

**Differentiation-trajectory recapitulation**: lineage-related MPs resemble normal developmental cell types (skin pigmentation, alveolar, astrocyte, NPC/OPC, oligodendrocyte). The authors argue this implies malignant ITH reuses differentiation programs, motivating **differentiation therapy** as an orthogonal axis to killing proliferating cells.

**Modelling limits**: rare and low-abundance programs, few-gene programs, protein- and metabolite-level variation, and minority mouse/cell-line datasets are all outside the compendium's reach.

---

## Entity Manifest

```json entity-manifest
[
  {
    "type": "context",
    "id": "gavish2023_3ca_pan_cancer_ith_compendium",
    "action": "create",
    "title": "3CA — Pan-Cancer Single-Cell Transcriptional Intratumour Heterogeneity Compendium (Gavish 2023; 77 studies, 1,456 tumours, 24 cancer types, 2,591,545 cells)",
    "cl_id": null,
    "parent": null,
    "notes": "Curated malignant arm = 686,690 CNA-called malignant cells; non-malignant arm = 1,199,312 cells (7 common + 31 other types); T-cell arm = 195,881 T cells / 34 studies / 20 cancer types. Within-tumour NMF (K=4-9) instead of cross-study integration."
  },
  {
    "type": "feature",
    "id": "meta_program_relative_state_framework_3ca",
    "action": "create",
    "title": "Meta-Program (MP) Framework — Relative Cellular State Defined by Within-Tumour NMF Program Jaccard Clustering (5,547 programs -> 41 MPs -> 11 families)",
    "cl_id": null,
    "parent": null,
    "notes": "MP = coordinated gene set upregulated in a malignant subpopulation, superimposed on a tumour-specific baseline. 5,547 robust NMF programs (top-50 genes) clustered by Jaccard. 41 MPs cover 66% of programs, 54% of malignant cells, 59% of Louvain clusters."
  },
  {
    "type": "feature",
    "id": "eleven_hallmarks_transcriptional_ith_mp_families",
    "action": "create",
    "title": "11 Hallmarks of Transcriptional Intratumour Heterogeneity (MP Families; cell cycle and stress most abundant)",
    "cl_id": null,
    "parent": null,
    "notes": "Frequency classes: 7 general (G1/S, G2/M, stress, hypoxia, interferon, EMT-III, MYC-targets), 21 shared (3-12 cancer types), 13 context-specific (1-2 types). Hypoxia / MYC-targets / respiration / cilia / secreted are absent in cancer cell lines."
  },
  {
    "type": "feature",
    "id": "cell_cycle_g1s_g2m_mp1_mp2_plus_episen_antagonism",
    "action": "create",
    "title": "Cell-Cycle MPs (G2/M MP1, G1/S MP2; HMG-box MP3; chromatin-regulator MP4) — Strongest Negative Correlation with EpiSen (MP19, P=9.8e-32), Positive with MYC-Targets (MP20, P=1.8e-23)",
    "cl_id": null,
    "parent": null,
    "notes": "Proliferation antagonizes every other MP; EpiSen present in 131 tumours across 9 tumour types. Positive partners: respiration MP21, proteasomal degradation MP8, MYC-targets MP20 (strongest)."
  },
  {
    "type": "feature",
    "id": "emt_mesenchymal_mp_family_hybrid_epithelial_mesenchymal",
    "action": "create",
    "title": "EMT/Mesenchymal MP Family (MP12-16) incl. MP14 Hybrid Mesenchymal+Epithelial EMT, MP15 Glioma-Specific Mesenchymal, and General EMT-III",
    "cl_id": null,
    "parent": null,
    "notes": "Spans hybrids and lineage-restricted variants; distinct from generic EMT-III hallmark. Glioma lineage MPs = 36% of robust NMFs (4 lineage-hallmark MPs)."
  },
  {
    "type": "feature",
    "id": "t_cell_meta_program_16_mpt_taxonomy",
    "action": "create",
    "title": "16 T-Cell Meta-Programs (MPTs) from 1,454 Robust NMF T-Cell Programs; 4 Abundant = Cell Cycle / Cytotoxic / Naive / Regulatory T Cell (~76%)",
    "cl_id": null,
    "parent": null,
    "notes": "Dark-subset MPTs: MPT5 glycolysis-MYC, MPT6 dysfunction/exhaustion, MPT7 chromatin, MPT8 interferon, MPT9 MHC-II, MPT10 heat shock, MPT11 stress/apoptosis, MPT12 respiration/proteasome. Low-abundance MPTs mostly shared across cancer types (unlike malignant MPs)."
  },
  {
    "type": "feature",
    "id": "mpt6_dysfunction_exhaustion_program_pdcd1_tox_cxcl13",
    "action": "create",
    "title": "MPT6 Dysfunction/Exhaustion Program — PDCD1 (PD-1), TIGIT, KLRB1 (CD161), BTLA + TOX, TOX2 + CXCL13",
    "cl_id": null,
    "parent": null,
    "notes": "Pan-cancer T-cell dysfunction meta-program; co-inhibitory receptors, exhaustion TFs, and CXCL13 chemokine. Complement to malignant MP20*/MP8 analyses."
  },
  {
    "type": "feature",
    "id": "malignant_mp_to_tcell_mpt_coupling_same_process_and_proteasome",
    "action": "create",
    "title": "Malignant MP ↔ T-Cell MPT Tumour-Level Coupling — 4 Same-Process Pairs (cell cycle, stress, respiration, MYC-targets) + MP8 Proteasomal Degradation ↔ MPT1 Cytotoxicity (+) and MPT6 Dysfunction (-)",
    "cl_id": null,
    "parent": null,
    "notes": "Per-study Pearson, averaged, FDR<0.05. 6 significant pairs total; MP8-to-MPT6 negative is significant in individual studies only. MHC-I antigen-presentation hypothesis is explicit, not demonstrated."
  },
  {
    "type": "feature",
    "id": "functional_enrichment_gene_level_discordance_across_compartments",
    "action": "create",
    "title": "Same Functional Enrichment Carried by Different Genes Across Compartments — Interferon/MHC-II Coupled in Malignant MPs but Split Across T-Cell MPTs",
    "cl_id": null,
    "parent": null,
    "notes": "Warning against naive cross-compartment transfer of MP/MPT identity; process-level equivalence ≠ gene-level equivalence."
  },
  {
    "type": "feature",
    "id": "pdac_classical_mp30_luad_kras_ima_convergence",
    "action": "create",
    "title": "MP30 PDAC-Classical Program — Variable Beyond Pancreas (LUAD, CRC, liver, HNSCC); in LUAD associates with KRAS mutation (p=0.0032) and Invasive Mucinous Adenocarcinoma Histology (p=9.7e-10)",
    "cl_id": null,
    "parent": null,
    "notes": "Classic example of a 'lineage-restricted' MP transposed to other lineages; high transcriptional similarity to PDAC."
  },
  {
    "type": "feature",
    "id": "lineage_like_mp_malignant_differentiation_trajectory_recapitulation",
    "action": "create",
    "title": "Lineage-Related MPs Recapitulate Developmental Differentiation Trajectories (skin pigmentation, alveolar, astrocyte, NPC/OPC, oligodendrocyte) — Rationale for Differentiation Therapy",
    "cl_id": null,
    "parent": null,
    "notes": "Glioma lineage-hallmark MPs are among the most abundant. Lineage MPs are absent in ovarian and breast despite extensive data; lenient method recovered Androgen Receptor program in a small breast subset. Low-data (osteosarcoma) may reflect detection limits."
  },
  {
    "type": "feature",
    "id": "myc_target_mp20_leukemia_high_activity_low_variability",
    "action": "create",
    "title": "MYC-Targets MP20 — Highest Activity in Leukemia, Lowest Variability in Cell Lines; Strongest Positive Partner of Cell Cycle (P=1.8e-23)",
    "cl_id": null,
    "parent": null,
    "notes": "Highlight of variability-vs-activity dissociation. Parallel examples: proteasomal degradation/translation initiation most variable in prostate despite low activity; interferon variability peaks in breast; hypoxia in sarcoma/glioma; respiration in glioma/medulloblastoma."
  },
  {
    "type": "feature",
    "id": "km_global",
    "action": "create",
    "title": "Kaplan-Meier Survival Curves (Global)",
    "cl_id": null,
    "parent": null,
    "notes": "GENERATED FROM NULL PSEUDO-ENTITY — NOT FOUND IN EXTRACTED NOTES; recommend rejection/rewriting. Candidate intended concept: 'glioma lineage-hallmark MPs = 36% of robust NMF programs' or the EpiSen MP19 prevalence (131 tumours / 9 types). Do not create as-is."
  },
  {
    "type": "assay",
    "id": "within_tumour_nmf_meta_program_jaccard_clustering",
    "action": "create",
    "title": "Within-Tumour NMF (K=4-9) + Top-50-Gene Jaccard Clustering into Meta-Programs (5,547 programs -> 41 MPs)",
    "cl_id": null,
    "parent": null,
    "notes": "No cross-study integration; batch effects avoided by running NMF per tumour. Malignant and T-cell arms processed identically (1,454 T-cell programs -> 16 MPTs)."
  },
  {
    "type": "assay",
    "id": "inferred_cna_malignant_cell_classification_tirosh",
    "action": "create",
    "title": "Malignant-Cell Classification by Expression-Inferred Copy-Number Alterations (Tirosh 2016a) — Borderline-CNA Cells Excluded as Presumed Doublets / Low Quality",
    "cl_id": null,
    "parent": null,
    "notes": "67% of carcinoma samples contain non-malignant epithelial cells; epithelial marker identity alone is insufficient. Reference single-cell CNV inference applied across 77 studies."
  }
]
```