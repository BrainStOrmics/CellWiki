# HNSCC Primary & Metastatic Tumor Ecosystem — Single-Cell Transcriptomic Dossier (Puram 2017)

## 1. Scope & Study Design

Puram et al. (2017) profiled **~5,902 single cells** by full-length scRNA-seq from **18 treatment-naïve head and neck squamous cell carcinoma (HNSCC)** patients (oral cavity subsite predominance), including **5 patients with matched primary tumor and lymph-node (LN) metastasis**. Ten tumors were analyzed deeply. Malignant vs non-malignant calls were made by **three concordant methods**: inferred large-scale CNV profiles (concordant with WES/SNaPshot), epithelial-origin marker expression, and global expression clustering. Final composition: **2,215 malignant cells + 3,363 non-malignant (TME) cells**.

Key design consequence: the paper's central entity is not a single cell type but a **tumor-ecosystem-level axis** — malignant-intrinsic *partial-EMT (p-EMT)* program co-localized with *activated CAFs* at the invasive leading edge, a paracrine TGFβ-driven circuit that predicts nodal metastasis better than conventional EMT or TCGA mesenchymal signatures.

---

## 2. Non-Malignant TME Compartment (8 Reproducible Clusters)

Eight main non-malignant clusters were reproducible across patients: **T cells, B/plasma cells, macrophages, dendritic cells, mast cells, endothelial cells, fibroblasts, myocytes**.

### 2.1 T-Cell Compartment (~1,000 cells → 4 subclusters)
- **Tregs** (FOXP3/CTLA4)
- **CD4+ conventional T cells**
- **CD8+ T cells**
- **Exhausted CD8+ T cells (Texhausted)** — distinguished by co-inhibitory receptor expression (**PDCD1/PD-1, CTLA4**) and exhaustion-associated genes.

The **proportion of exhausted CD8+ T cells varies dramatically between patients**, establishing intratumoral exhaustion as a patient-level variable rather than a fixed TME feature. This is the HNSCC origin of the lymphoid exhaustion state that recurs across the pan-cancer T-cell atlases.

### 2.2 Fibroblast Compartment (~1,500 cells → 3 subsets, CAFs further split)
| Subset | Defining markers | Notes |
|---|---|---|
| **Myofibroblasts** | ACTA2 (αSMA), MYLK, MYL9 | contractile |
| **CAFs** | FAP, PDPN, CTGF (CCN2) | receptors, ligands, ECM |
| **Resting fibroblasts** | depleted of both myofibroblast and CAF marker sets | quiescent |
| **CAF1 vs CAF2** | JUN, FOS (immediate-early), VIM, THY1, FGF7, TGFBR2/3, MMP11, CAV1 | intra-CAF heterogeneity |

**Fibroblast subtype diversity is the direct source of the "mesenchymal" TCGA subtype** (Section 5).

### 2.3 Site-of-Biopsy Differences
- **Myocytes are present only in primary tumors.**
- **B/plasma cells are present only in lymph-node metastases.**
- **LN fibroblasts are enriched for myofibroblasts and CAF1** (p<0.05) and express higher **IL1R1, MMP11, SPARC** — i.e., the metastatic stroma is more activated and more myofibroblastic than the primary stroma.

---

## 3. Malignant-Cell Heterogeneity — Meta-Programs (NMF)

Malignant cells cluster **by tumor of origin** (inter-tumoral differences >2,000 genes/tumor, enriched in CNV regions). Examples of tumor-specific skew: detoxification genes (**GPX2, GSTMs, CYPs, ABCC1**) in classical tumors MEEI6/MEEI20; stress genes (**JUNB, FOSL1**); immune genes (**IDO1, STAT1, TNF**).

NMF across **60 gene signatures** yielded **7 shared intra-tumoral programs**:

1. **Cell cycle — G1/S and G2/M** (cycling fraction 14–40% per tumor)
2. **Stress / immediate-early** (JUN, FOS)
3. **Hypoxia** (validated by upregulation in hypoxia culture)
4. **Epithelial differentiation program A** — EPCAM, KRT6/16/17/75, KLK5–11
5. **Epithelial differentiation program B** — SPRR1B, CLDN4 (tumor-core localized)
6. **p-EMT program (cluster 3)** — present in 7/10 tumors

---

## 4. The p-EMT (Partial EMT) Program — Core Finding

### 4.1 Marker Architecture
- **Positive markers:** ECM remodellers — MMPs (**MMP10**), laminins (**LAMC2, LAMB3**), integrins (**ITGA5**); **VIM**; **TGFBI** (top gene, a TGFβ target); **PDPN**.
- **Absent/negative:** the classical EMT transcription factors **ZEB1, ZEB2, TWIST1, TWIST2, SNAIL1**. **SNAIL2 (SNAI2)** is detected in ~70% of cells but varies *across tumors*, not *across cells within a tumor* — so SNAI2 does not explain intra-tumoral p-EMT.
- **Epithelial identity is retained** (only some epithelial markers reduced) — the program is explicitly *partial*, distinct from full mesenchymal/EMT bulk signatures.
- **Inverse correlation with the epithelial differentiation program** (p-EMT-high cells are differentiation-low).

### 4.2 Dynamics — Transient and Metastable
In SCC9 cells in vitro, **p-EMThigh cells are more invasive and less proliferative**. High/low p-EMT states are **distinct at 4 h and 24 h but converge by day 4**, i.e., the state is transient/metastable rather than a fixed lineage.

### 4.3 Niche Localization & the CAF→Malignant Paracrine Axis
- **IHC:** p-EMT-high cells (**PDPN, LAMC2, LAMB3, MMP10, TGFBI, ITGA5**; in p63+ tumor nests) localize to the **tumor leading edge** and are absent in tumors lacking the scRNA p-EMT program.
- **p-EMT cells sit in direct apposition to FAP+/PDPN+ CAFs** at the leading edge.
- **CellPhoneDB-predicted incoming CAF→malignant ligand–receptor pairs: TGFB3–TGFBR2, FGF7–FGFR2, CXCL12–CXCR7.** CAFs carried **significantly more matching ligands** than any other TME compartment.
- **Functional validation:** TGFβ induces a p-EMT-like program in SCC9 within 4 h, increasing invasion and reducing proliferation; **TGFBI overexpression mimics it; TGFBI inactivation abrogates the TGFβ response**. **Cultured primary CAFs lose activation markers/ligands and fail to induce p-EMT** — activation state, not mere presence, is required.

### 4.4 LN Metastases
Matched LN metastases **retain p-EMT-high and p-EMT-low subpopulations**. Malignant nests show **p-EMT markers at the periphery, surrounded by CAFs** — consistent with either **collective migration or single-cell dissemination with recapitulated heterogeneity**.

---

## 5. TCGA Subtype Deconvolution & the "Mesenchymal" Reassignment

- Per-malignant-cell TCGA subtype scoring: **basal (n=7), classical (n=2), atypical (n=1)**; **no malignant cells mapped to mesenchymal**.
- The **mesenchymal TCGA subtype is instead a CAF/myofibroblast/myocyte signal** — mesenchymal tumors have **~2.7-fold more fibroblasts** than basal (p<0.0001).
- **After regression-based removal of the non-malignant contribution**, three **malignant-intrinsic subtypes** remain (malignant-basal, classical, atypical), and the former mesenchymal tumors **reclassify as malignant-basal**.
- **Malignant-basal >70% of oral-cavity TCGA tumors; 7/10 scRNA tumors.**
- **p-EMT is highest in malignant-basal**, and top PCs of malignant-basal are p-EMT (anti-correlated with epithelial differentiation).

---

## 6. Clinical Associations (Malignant-Basal TCGA)

High p-EMT score is associated with **presence and number of LN metastases, higher nodal stage, higher tumor grade, extracapsular extension, and lymphovascular invasion (p<0.05)** — but **not with primary tumor size**.

Critically, **p-EMT is a stronger predictor of nodal metastasis/local invasion than the TCGA mesenchymal signature or conventional EMT signatures** (which track CAF frequency). **CAF abundance alone is not independently predictive**; **high CAF + high p-EMT scores mark particularly high metastatic propensity** — the two axes are cooperative.

---

## 7. Caveats

1. **Only 10 tumors were deeply characterized**; the remaining patient calls are shallower.
2. **p-EMT is largely absent in classical and atypical subtypes, which nevertheless metastasize similarly** — so p-EMT cannot be the sole route to nodal spread.
3. **p-EMT may be a correlate rather than a cause** of TME-mediated invasion; the causal argument rests on SCC9 TGFβ/TGFBI perturbation and ex-vivo CAF activation loss, not on in-vivo lineage tracing.
4. **TGFBI inactivation is an in-vitro sufficiency/necessity result only.**

---

## 8. Cross-Atlas Integration Notes

| Puram 2017 entity | Nearest KB anchor | Relationship |
|---|---|---|
| HNSCC CAF / pseudopodial cell | `mycaf_mmp11_tgfb_source` (CAF1-like, FAP+ MMP11+), `fibroblast`, `mycaf_sfrp2_intermediate` | HNSCC CAF1 carries IL1R1/MMP11/SPARC, matching MMP11+ myCAF programs |
| Tregs / Texhausted CD8 | `cd4_treg`, `cd8_t_exhausted_layn`, `cd8_t_terminal_tex_entpd1_tox`, `cd8_t_cxcl13_exhausted_effector` | HNSCC is an early patient-level demonstration of Tex enrichment |
| Malignant p-EMT | `melanoma_malignant_*` (AXL/NGFR, MITF) as EMT-like analog | p-EMT is a *distinct* program (no ZEB/TWIST/SNAIL); should not merge |

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "hnsc_head_and_neck_squamous_carcinoma_puram2017",
    "action": "create",
    "title": "Head and Neck Squamous Cell Carcinoma Primary + Matched Lymph-Node Metastasis Full-Length scRNA-seq Cohort (Puram 2017; 18 treatment-naïve patients, 5 primary/LN pairs, ~5,902 cells)",
    "cl_id": null,
    "parent": null,
    "notes": "21-form assay context: full-length scRNA-seq (2,215 malignant / 3,363 non-malignant cells) + WES/SNaPshot + IHC validation; malignant calls by concordant inferCNV, epithelial-origin markers, and expression clustering. 10 tumors deeply characterized."
  },
  {
    "type": "feature",
    "id": "partial_emt_program_tgfbi_lamc2_mmp10",
    "action": "create",
    "title": "p-EMT (Partial Epithelial-Mesenchymal Transition) Program — TGFBI+/LAMC2+/LAMB3+/MMP10+/ITGA5+/PDPN+/VIM+ with ZEB1/2, TWIST1/2, SNAIL1 Complex-Absent; Retains Epithelial Identity",
    "cl_id": null,
    "parent": null,
    "notes": "NMF cluster 3; present in 7/10 tumors; anti-correlated with epithelial differentiation program; transient/metastable (divergent at 4h/24h, converged by day 4 in SCC9). NOT classical EMT — SNAI2 varies between tumors, not among cells within a tumor."
  },
  {
    "type": "feature",
    "id": "caf_to_malignant_pemt_tgfb3_fgf7_cxcl12_paracrine_axis",
    "action": "create",
    "title": "CAF → Malignant p-EMT Paracrine Axis (TGFB3–TGFBR2, FGF7–FGFR2, CXCL12–CXCR7); TGFβ-TGFBI-Dependent Leading-Edge Invasion Circuit",
    "cl_id": null,
    "parent": null,
    "notes": "CAFs carry significantly more matched ligands than any other TME compartment. Functional: TGFβ induces p-EMT in SCC9 within 4h, raises invasion, lowers proliferation; TGFBI overexpression mimics, TGFBI inactivation abrogates. Cultured primary CAFs lose activation markers and fail to induce p-EMT."
  },
  {
    "type": "cell_identity",
    "id": "hnsc_caf_fap_pdpn_il1r1_mmp11_activated",
    "action": "create",
    "title": "HNSCC Activated Cancer-Associated Fibroblast — FAP+ PDPN+ CTGF(CCN2)+ with CAF1 State (JUN/FOS+ VIM+ THY1+ FGF7+ TGFBR2/3+ MMP11+ CAV1+ IL1R1+ SPARC+)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Tumor leading-edge CAF apposed to p-EMT tumor cells; lymphoma/lymph-node-enriched CAF1 and myofibroblast fraction (p<0.05), higher IL1R1/MMP11/SPARC in LN metastases. Source of the 'mesenchymal' TCGA signal."
  },
  {
    "type": "cell_identity",
    "id": "hnsc_myofibroblast_acta2_mylk_myl9",
    "action": "create",
    "title": "HNSCC Myofibroblast — ACTA2 (αSMA)+ MYLK+ MYL9+ Contractile Stromal Subset",
    "cl_id": "CL:0000186",
    "parent": "fibroblast",
    "notes": "Third HNSCC stromal subset alongside CAFs and resting fibroblasts; expanded in lymph-node metastases together with CAF1."
  },
  {
    "type": "cell_identity",
    "id": "hnsc_resting_fibroblast_marker_depleted",
    "action": "create",
    "title": "HNSCC Resting Fibroblast — Depleted of Both Myofibroblast (ACTA2/MYLK/MYL9) and CAF (FAP/PDPN/CTGF) Marker Sets",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Quiescent stromal baseline; defines the marker-negative pole against which CAF/myofibroblast activation is scored in the HNSCC TME."
  },
  {
    "type": "feature",
    "id": "tcga_mesenchymal_subtype_caf_content_reassignment",
    "action": "create",
    "title": "TCGA Mesenchymal Subtype Reassignment — Mesenchymal Score Driven by CAF/Myofibroblast/Myocyte Content (2.7-fold more fibroblasts, p<0.0001); No Malignant Cells of Mesenchymal Identity",
    "cl_id": null,
    "parent": null,
    "notes": "Per-cell TCGA scoring gave basal 7, classical 2, atypical 1, mesenchymal 0. Regression-based removal of non-malignant contribution leaves three malignant-intrinsic subtypes and reclassifies mesenchymal tumors as malignant-basal; malignant-basal >70% of oral-cavity TCGA tumors (7/10 scRNA tumors)."
  },
  {
    "type": "feature",
    "id": "pemt_score_nodal_metastasis_prognostic_axis",
    "action": "create",
    "title": "p-EMT Score as Nodal-Metastasis / Local-Invasion Prognostic Axis (LN metastasis number, nodal stage, grade, extracapsular extension, lymphovascular invasion; NOT primary tumor size)",
    "cl_id": null,
    "parent": null,
    "notes": "Outperforms TCGA mesenchymal and conventional EMT signatures (which track CAF frequency). CAF abundance alone not independently predictive; high CAF + high p-EMT = cooperative high-metastasis-propensity state. Caveat: classical/atypical subtypes metastasize without p-EMT."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_exhausted_pdcd1_ctla4_hnsc",
    "action": "create",
    "title": "HNSCC Tumor-Infiltrating Exhausted CD8+ T Cell (PDCD1/PD-1+ CTLA4+, co-inhibitory-receptor-high, exhaustion-associated gene program)",
    "cl_id": "CL:0002054",
    "parent": "cd8_t_cell",
    "notes": "One of 4 HNSCC T-cell subclusters (~1,000 T cells total: Treg, CD4 Tconv, CD8 T, exhausted CD8 T). Fraction of exhausted CD8+ T cells varies markedly between patients — patient-level exhaustion variable."
  },
  {
    "type": "cell_identity",
    "id": "hnsc_malignant_basal_subtype_pemt_high",
    "action": "create",
    "title": "HNSCC Malignant-Basal Tumor Cell (malignant-intrinsic TCGA basal-like subtype; highest p-EMT, top PCs = p-EMT anti-correlated with epithelial differentiation)",
    "cl_id": "CL:0000066",
    "parent": "epithelial_cell",
    "notes": "Predominant malignant subtype (>70% of oral-cavity TCGA tumors; 7/10 scRNA tumors). Tumor-of-origin dominates over shared programs (>2,000 inter-tumoral genes/tumor, enriched in CNV regions)."
  },
  {
    "type": "feature",
    "id": "tumor_intrinsic_seven_shared_malignant_programs_nmf",
    "action": "create",
    "title": "Seven Shared Intra-Tumoral Malignant Programs (NMF over 60 signatures) — Cell-Cycle G1/S+G2/M, Stress/IEG (JUN/FOS), Hypoxia, Epithelial Differentiation A (EPCAM/KRT6/16/17/75/KLK5-11) & B (SPRR1B/CLDN4), p-EMT",
    "cl_id": null,
    "parent": null,
    "notes": "Cycling fraction 14–40% per tumor; hypoxia program validated by hypoxia culture. Epithelial differentiation B (SPRR1B/CLDN4) localizes to tumor core, p-EMT to leading edge."
  },
  {
    "type": "feature",
    "id": "hnsc_malignant_pemt_leading_edge_iih_localization",
    "action": "create",
    "title": "p-EMT-High Malignant Cell Leading-Edge Localization (IHC: PDPN/LAMC2/LAMB3/MMP10/TGFBI/ITGA5 in p63+ nests) with Periphery-Only p-EMT Markers in LN Metastatic Nests",
    "cl_id": null,
    "parent": null,
    "notes": "Absent in tumors lacking the scRNA p-EMT program. LN metastases retain p-EMT-high/low subpopulations with p-EMT markers at nest periphery surrounded by CAFs — consistent with collective migration or single-cell seeding with recapitulated heterogeneity."
  },
  {
    "type": "feature",
    "id": "hnsc_site_of_biopsy_tme_compartment_differences",
    "action": "create",
    "title": "Primary vs Lymph-Node Metastasis TME Compartment Differences — Myocytes Primary-Only; B/Plasma Cells LN-Only; LN Stroma Enriched for Myofibroblasts + CAF1 (IL1R1/MMP11/SPARC-high)",
    "cl_id": null,
    "parent": null,
    "notes": "Fibroblast subtype composition shifts (p<0.05) between matched primary and LN sites; establishes the metastatic stroma as more activated and more myofibroblastic."
  },
  {
    "type": "assay",
    "id": "scrna_full_length_hnscc_with_infercnv_malignant_calling",
    "action": "create",
    "title": "Full-Length Plate-Based scRNA-seq with Triangulated Malignant-vs-Non-Malignant Calling (inferCNV concordant with WES + epithelial-origin markers + global expression clustering)",
    "cl_id": null,
    "parent": null,
    "notes": "Puram 2017 pipeline: full-length scRNA-seq, 5,902 retained cells (2,215 malignant / 3,363 non-malignant), WES/SNaPshot, IHC confirmation; NMF meta-signature extraction over 60 gene signatures."
  }
]
```