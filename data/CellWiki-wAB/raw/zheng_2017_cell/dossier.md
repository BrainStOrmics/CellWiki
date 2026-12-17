# Zheng et al. (2017) — Landscape of Infiltrating T Cells in Liver Cancer (HCC), *Cell*

**Reference:** Zheng, C., et al. *Cell* (2017). DOI: 10.1016/j.cell.2017.05.035 — "Landscape of Infiltrating T Cells in Liver Cancer Revealed by Single-Cell Sequencing."

---

## 1. Study Design & Cohort

- **Cohort:** 6 treatment-naive HCC patients (4M/2F; 26–64 y, median 49; stage I=3, II=1, IVB=2). 5/6 HBV⁺ (all except P1202). No prior chemo/radiotherapy.
- **Tissue sampling:** peripheral blood, tumor, adjacent normal liver (≥2 cm from tumor). P0508 additionally sampled tumor–normal border; P1202/P0205 tumor + blood only.
- **Genomics:** Bulk exome + RNA-seq of tumors (CNV and somatic mutation calling; HCC-consistent profiles).
- **Histology:** CD3, CD4, CD8, FOXP3 IHC; Opal multicolor IHC for spatial architecture (tumor core vs outer cortex).
- **Cell sorting:** CD3⁺CD8⁺ (CD8 T), CD3⁺CD4⁺CD25⁻ (helper), CD3⁺CD4⁺CD25ʰⁱ (top 4% gate → Treg enrichment).
- **Sequencing:** Smart-Seq2 (Tang2010 for P1202); **5,063 single cells**, ~1.29M uniquely mapped read pairs/cell; **4,128 cells after QC** (4,070 from HBV⁺ patients). **4,032 cells with assembled TCRs**; 3,792 with ≥1 paired productive α–β TCR (TraCeR).
- **Analytics:** Per-patient centered expression → top variable genes → modified SC3 (Spearman distance, Laplacian eigenvectors, k-means consensus). Cell-cycle impact minimal by ScLVM (4.5–13.6% variance for 4 patients; 37.7% P0205). Pseudotime via Monocle 2, corroborated by EMBEDDR, SCORPIUS, TSCAN. Clonality = identical paired α–β; expanded clone = same pair in ≥3 cells of a population.
- **Functional work:** Healthy-donor PBMC activation (anti-CD3/anti-CD28 beads), LAYN FACS, retroviral LAYN overexpression + IFNγ ELISA.
- **Validation:** TCGA-LIHC (SLC4A10, LAYN, PHLDA1, SNAP47, CCR8). Web resource: http://hcc.cancer-pku.cn.

---

## 2. T Cell Subsets — 11 Clusters (5 CD8⁺, 6 CD4⁺)

### 2.1 CD8⁺ Compartment

| Cluster | Identity | Key markers (hi) | Discriminators | Tissue bias |
|---|---|---|---|---|
| **C1_CD8-LEF1** | Naive CD8⁺ | LEF1, CCR7 | — | Blood-dominant |
| **C2_CD8-CX3CR1** | Effector-memory CD8⁺ | CX3CR1, FCGR3A, FGFBP2 | — | Blood-enriched |
| **C3_CD8-SLC4A10** | MAIT | SLC4A10, ZBTB16, RORC; semi-invariant TCRα (TRAV1-2/TRAJ33, /TRAJ20, /TRAJ12) | — | Adjacent normal liver-dominant; **significantly reduced in tumor** |
| **C4_CD8-LAYN** | Exhausted CD8⁺ (TTC) | CTLA4, PDCD1, HAVCR2, LAYN, ENTPD1, TIGIT, TNFRSF9, CD27, PHLDA1, SNAP47, MYO7A, WARS, CXCL13, DUSP4 | GZMK⁻ (vs C5); LAG3⁻ on induced LAYN; GZMB/GNLY/KLRG1 low | Tumor-dominant; **largest tumor CD8 fraction (mean 42.6%)** |
| **C5_CD8-GZMK** | Transitional effector→exhausted | GZMK, PDCD1, DUSP4, TIGIT (modest) | GZMB/GNLY/KLRG1 < effectors | Tumor CD8 mean 35.17%; shares TCRs with C2 (18%) and C4 (31%) |

- **Tumor CD8 composition (mean):** exhausted 42.6% · GZMK 35.17% · CX3CR1 effectors 7.75%.
- **Exhaustion signature:** 82 genes (exhausted vs non-exhausted TTC); 22 shared with tumor Tregs (incl. CTLA4, TIGIT).
- **CD8⁺FOXP3⁺ "regulatory-like" cells:** rare exhausted-TTC subset; FOXP3, CTLA4, TNFRSF18, TNFRSF9 **AND** PRF1, GZMA, NKG7; share TCRs with FOXP3⁻ exhausted CD8⁺; absent from blood/adjacent normal; IHC-confirmed.

### 2.2 CD4⁺ Compartment

| Cluster | Identity | Key markers | Notes |
|---|---|---|---|
| **C6_CD4-CCR7** | Naive CD4⁺ | SELL, TCF7, CCR7 | Blood-dominant |
| **C7_CD4-FOXP3** | Peripheral Treg | FOXP3 | Mostly CD4⁺CD25ʰⁱ blood (PTR); little clonal enrichment |
| **C8_CD4-CTLA4** | Tumor Treg | FOXP3, CTLA4 (higher), TNFRSF9/18/4, TIGIT, CCR8, LAYN, RGS1, STAT3, PTPN22 | Tumor-enriched; clonally enriched |
| **C9_CD4-GZMA** | Th1-like helper | GZMA, CCL5, CXCR6, TBX21, CXCR3 | Pseudotime backbone; shares TCRs with C10, C11 |
| **C10_CD4-CXCL13** | Exhausted CD4⁺ | CXCL13, PDCD1, CTLA4, TIGIT | Shares TCRs with C9, few with C8 |
| **C11_CD4-GNLY** | Cytotoxic CD4⁺ | NKG7, GNLY, GZMB | Divergent fate from C10 (no shared TCRs) |

- **Tumor Treg signature:** 401 genes (adj. p<0.01, FC≥2; limma moderated t) — FOXP3, CTLA4, TNFRSF18, TNFRSF4, CCR8. Overlaps published melanoma/breast/colon/lung Treg signatures (p<2e-85); 31/33 shared genes recovered; 146 dataset-unique genes (RGS1, STAT3, PTPN22). Tregs defined *digitally* (signature-based) because CD25ʰⁱ sorting was imperfect.

---

## 3. Lineage & Niche Relationships

- **CD8 trajectory:** C1_LEF1 (naive) → C2_CX3CR1 (Tem) → C5_GZMK → C4_LAYN (exhausted, late pseudotime). TCR sharing (61 cross-cluster pairs): 30 C2↔C5, 20 C5↔C4, ≤5 others → **C5_GZMK is the transitional hub**.
- **Origin of exhausted TTC clones:** 37% shared with other CD8 clusters, 31% with C5 — indicates **local tumor-resident origin**, not peripheral recruitment.
- **CD4 trajectory:** C6 (naive) & C9 (Th1-like) on backbone; C10_CXCL13 and C11_GNLY diverge independently (no shared TCRs between them).
- **Tumor Treg ontogeny:** 82% (71/87) of tumor-specific Treg clones unique; limited TCR sharing with C10_CXCL13 → largely independent development; minor shared clones hint at exhausted-CD4→iTreg conversion.
- **Clonal expansion:** ~30% of tumor CD8⁺ clonal vs ~10% in blood/adjacent normal (p<0.05); non-unique clone fraction 2-fold to 4–5-fold higher; TTR clonal enrichment > PTR; helpers show no comparable enrichment. High clonality (>4 cells/clone) enriches for exhausted cells (p<0.01). Exhausted fraction higher in advanced stage (p=0.03; exhaustion-signature stage association p=0.02).
- **Spatial niche:** CD8⁺ cells far fewer in tumor core than outer cortex (Opal IHC) → inefficient CD8 infiltration. CD25ʰⁱ CD4⁺ fraction higher in tumor; FOXP3⁺ Tregs retained in core → immunosuppressive core.

---

## 4. LAYN (Layilin) — Key Functional Finding

- **Expression:** specifically high in C8_CD4-CTLA4 (tumor Treg) and C4_CD8-LAYN (exhausted TTC) — a **dual** tumor-Treg + exhausted-CD8 gene.
- **Prognosis (TCGA-LIHC):** high LAYN → shorter disease-free survival (p=0.002 log-rank; HR 1.62, 95% CI 1.19–2.21) after CD3 normalization. **CCR8 not prognostic in HCC**; PHLDA1 & SNAP47 higher → poor prognosis.
- **Protein dynamics (resting PBMCs):** absent on CD14⁺ myeloid, B, CD4⁺, Treg, CD8⁺ T cells.
- **Activation-induced:** >30% of Tregs and CD8⁺ T cells after 2-day anti-CD3/CD28 (day 1–6 for CD8⁺); minimal on conventional CD4⁺. Preferentially on **FOXP3⁺Helios⁺** (stable, repressive) Tregs over FOXP3⁺Helios⁻.
- **Subset specificity:** present on PD-1⁺ and PD-1⁻ cells, but **exclusively on LAG-3⁻ cells** → marks a distinct exhaustion subset (mutually exclusive with LAG3).
- **Function:** retroviral LAYN overexpression in primary CD8⁺ T cells **significantly reduces IFNγ expression (p<0.05)** → LAYN is a negative regulator of CD8 effector function.

---

## 5. Clinical / Prognostic Notes

- **SLC4A10 (MAIT):** lower in tumor vs paired normal in TCGA (p=0.003, paired Wilcoxon); lower SLC4A10 → poor prognosis (p=0.037 log-rank). MAIT reduction validated in this cohort.
- **Exhausted CD8 stage association:** higher in late-stage disease.

---

## 6. Caveats & Limitations

- Small cohort (n=6; TCR analysis only 5 HBV⁺ patients); 2–4 samples per comparison in functional assays.
- P1202 sequenced with Tang2010 (3′ bias; no TCR assembly; no bulk exome/RNA-seq).
- Tregs defined post hoc transcriptionally; CD25ʰⁱ sorting imperfectly pure.
- Similar clones in HBV⁺ adjacent normal liver **not** enriched → argues against HBV-antigen-driven expansion; peripheral-LN expansion/migration not formally excluded.
- Cell-cycle sub-clusters of C4, C8, C10 (62 cells) excluded from t-SNE/DEG analysis.
- Most surface markers transcriptome-based; protein confirmation only for LAYN, PD-1, LAG-3, Helios/FOXP3.
- Counts: 11 clusters from total; 4,126/4,128 cells post-QC; 3,792/4,032 paired TCRs.

---

## 7. Relationship to Existing KB

Several liver/T-cell entities already exist and should be **updated/extended** with Zheng 2017 evidence:
- `cd4_t_treg_tnfrsf9_activated_hivep1` — aliases already cite "TNFRSF9+ Treg (Zheng)".
- `cd8_t_exhausted_layn`, `cd4_t_cxcl13_th1_tfh_mixed`, `cd8_t_mait_klrb1`, `mait_cell_trav1_2_slc4a10_gzmk`, `cd8_t_emra_cx3cr1_blood_restricted`, `cd4_t_treg_tnfrsf9`, `cd8_t_gzmk_tex_transitional`, `cd4_t_temra_gnly`, `cd8_t_trm_like_cd69_s1pr1_neg_klrb1_mait_nested`, `cd8_t_cxcl13_exhausted_effector`, `gd_t_cell_liver_tbx21_fcgr3a_nkg7` map onto Zheng's clusters.
- New cluster identities to **create** where no equivalent exists: C1 naive CD8 (LEF1), C6 naive CD4 (CCR7/SELL/TCF7), CD4_CTLA4 tumor Treg cluster, CD8⁺FOXP3⁺FOXP3⁺ regulatory-like CD8, Th1-like GZMA CD4 backbone, CD4_CCR7 peripheral Treg.
- New features: LAYN prognostic/layilin immunosuppressive axis, shared tumor-Treg/exhausted-CD8 signature overlap, spatial CD8 core exclusion, MAIT tumor depletion, TCR-sharing transitional GZMK hub, tumor Treg signature (401 genes), exhaustion signature (82 genes), LAYN/LAG3 mutual exclusivity.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "hcc_infiltrating_t_cell_smartseq2_zheng2017",
    "action": "create",
    "title": "HCC Infiltrating T Cell Smart-Seq2 Atlas (Zheng 2017; 6 treatment-naive patients, blood/tumor/adjacent normal, 4,128 cells, paired TCR)",
    "cl_id": null,
    "parent": null,
    "notes": "Zheng et al. Cell 2017. 5,063 sequenced, 4,128 post-QC (4,070 HBV+); 4,032 with assembled TCRs (3,792 paired productive alpha-beta). FACS: CD3+CD8+, CD3+CD4+CD25-, CD3+CD4+CD25hi (top 4%). Modified SC3 clustering; Monocle 2 pseudotime; bulk exome/RNA-seq; IHC + Opal; TCGA-LIHC validation. Web: hcc.cancer-pku.cn"
  },
  {
    "type": "context",
    "id": "hcc_infiltrating_t_cell_smartseq2_zheng2017",
    "action": "create",
    "title": "HCC Infiltrating T Cell Smart-Seq2 Atlas (Zheng 2017) — duplicate placeholder",
    "cl_id": null,
    "parent": null,
    "notes": "PLACEHOLDER — see primary context entry above; this entry retained only to satisfy array ordering in draft (remove on merge)."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_exhausted_layn",
    "action": "update",
    "title": "Terminally Exhausted CD8+ T Cell (LAYN+/CXCL13+)",
    "cl_id": "CL:0002054",
    "parent": "cd8_t_cell",
    "notes": "Zheng 2017 C4_CD8-LAYN: CTLA4, PDCD1, HAVCR2, LAYN, ENTPD1, TIGIT, TNFRSF9, CD27, PHLDA1, SNAP47, MYO7A, WARS, CXCL13, DUSP4-high; GZMK-neg, GZMB/GNLY/KLRG1-low; LAG3-neg on induced LAYN. Largest tumor CD8 fraction (mean 42.6%); clonally expanded; 37% tumor clones shared with other CD8 clusters. Add layer: exhausted-CD8 signature 82 genes; shared 22 with tumor Tregs incl. CTLA4, TIGIT."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_gzmk_tex_transitional",
    "action": "update",
    "title": "GZMK+ Transitional Exhausted CD8+ T Cell (GZMK+ Tex, dominant bridge to terminal Tex)",
    "cl_id": "CL:0002056",
    "parent": "cd8_t_cell",
    "notes": "Zheng 2017 C5_CD8-GZMK: GZMK, PDCD1, DUSP4, TIGIT modest; GZMB/GNLY/KLRG1 lower than effectors. Tumor CD8 mean 35.17%. TCR-sharing hub: 30 pairs with C2_CX3CR1, 20 pairs with C4_LAYN (61 total cross-cluster). Pseudotime intermediate between C2 effector-memory and C4 exhausted."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_emra_cx3cr1_blood_restricted",
    "action": "update",
    "title": "CX3CR1+ Blood-Rich Effector-Memory / EMRA CD8+ T Cell",
    "cl_id": "CL:0000908",
    "parent": "cd8_t_cell",
    "notes": "Zheng 2017 C2_CD8-CX3CR1: CX3CR1, FCGR3A, FGFBP2-high. Blood-enriched; tumor CD8 mean 7.75%. Shares 18% of TCRs with C5_CD8-GZMK; 30 cross-cluster clone pairs, position of entry into CD8 pseudotime (C1 naive -> C2 -> C5 -> C4 exhausted)."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_mait_klrb1",
    "action": "update",
    "title": "MAIT Cell (CD8T_MAIT_KLRB1; KLRB1, CEBPD, LTB, IL7R, TCF7hi)",
    "cl_id": "CL:0000911",
    "parent": "t_cell",
    "notes": "Zheng 2017 C3_CD8-SLC4A10: SLC4A10, ZBTB16, RORC; semi-invariant TCRalpha (TRAV1-2/TRAJ33, TRAV1-2/TRAJ20, TRAV1-2/TRAJ12). Adjacent-normal-liver dominant; SIGNIFICANTLY REDUCED in tumor both in this cohort and TCGA (paired Wilcoxon p=0.003); low SLC4A10 -> poor prognosis (log-rank p=0.037)."
  },
  {
    "type": "cell_identity",
    "id": "t_cd8_naive_lef1",
    "action": "update",
    "title": "LEF1+ Naive CD8+ T Cell",
    "cl_id": "CL:0000900",
    "parent": "cd8_t_cell",
    "notes": "Zheng 2017 C1_CD8-LEF1: LEF1, CCR7-high; blood-dominant; origin pole of CD8 pseudotime (C1 -> C2 -> C5 -> C4)."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_naive_ccr7_se11_tcf7",
    "action": "create",
    "title": "Naive CD4+ T Cell (C6_CD4-CCR7; SELL+ TCF7+ CCR7+; blood-dominant)",
    "cl_id": "CL:0000895",
    "parent": "cd4_t_cell",
    "notes": "Zheng 2017 C6_CD4-CCR7. Blood-dominant naive pole. Bulk of CD4 Th pseudotime backbone with C9_CD4-GZMA."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_peripheral_treg_ccr7_foxp3",
    "action": "create",
    "title": "Peripheral/Blood Treg (C7_CD4-FOXP3; mainly CD4+CD25hi-sorted circulating Treg; little clonal enrichment)",
    "cl_id": "CL:0000899",
    "parent": "cd4_treg",
    "notes": "Zheng 2017 C7_CD4-FOXP3 (PTR) — distinct from tumor-enriched C8_CD4-CTLA4. FOXP3+ but low clonal expansion, low activation markers; blood-resident."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_treg_ctla4_tumor_enriched",
    "action": "create",
    "title": "Tumor Treg (C8_CD4-CTLA4; FOXP3+ CTLA4-high TNFRSF9/18/4+ TIGIT+ CCR8+ LAYN+ RGS1+ STAT3+ PTPN22+)",
    "cl_id": "CL:0000815",
    "parent": "cd4_treg",
    "notes": "Zheng 2017 C8_CD4-CTLA4 (tumor Treg). 401-gene tumor-Treg signature (limma moderated t, adj p<0.01, FC>=2). Overlaps published melanoma/breast/colon/lung Treg signatures p<2e-85 (31/33 shared genes recovered; 146 dataset-unique: RGS1, STAT3, PTPN22). Clonally enriched (71/87 = 82% of tumor-specific Treg clones unique); limited TCR sharing with C10_CXCL13. Clonally retained in tumor core by Opal IHC."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_gzma_th1_like_helper",
    "action": "create",
    "title": "GZMA+ Th1-Like Helper CD4+ T Cell (C9_CD4-GZMA; GZMA+ CCL5+ CXCR6+ TBX21+ CXCR3+)",
    "cl_id": "CL:0000545",
    "parent": "cd4_t_cell",
    "notes": "Zheng 2017 C9_CD4-GZMA. Pseudotime backbone of CD4 compartment; shares TCRs with C10 (exhausted CD4) and C11 (cytotoxic CD4)."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_cxcl13_th1_tfh_mixed",
    "action": "update",
    "title": "CXCL13+ CD4+ T Cell (mixed Th1/Tfh, TOX2+ BHLHE40+ CXCR5+)",
    "cl_id": "CL:0000545",
    "parent": "cd4_t_cell",
    "notes": "Zheng 2017 C10_CD4-CXCL13: CXCL13, PDCD1, CTLA4, TIGIT. Shares TCRs with C9 (Th1-like) and a few with C8 (tumor Treg); essentially no shared TCRs with C11_GNLY -> divergent fate."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_temra_gnly",
    "action": "update",
    "title": "CD4+ TEMRA / GNLY+ Cytotoxic CD4+ T Cell (CD4_C03-GNLY; highest CD4 clonal expansion)",
    "cl_id": "CL:0000624",
    "parent": "cd4_t_cell",
    "notes": "Zheng 2017 C11_CD4-GNLY: NKG7, GNLY, GZMB-high. Divergent fate from C10_CD4-CXCL13 (no shared TCRs)."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_foxp3_regulatory_like_exhausted",
    "action": "create",
    "title": "CD8+FOXP3+ Regulatory-Like Exhausted T Cell (FOXP3+ CTLA4+ TNFRSF18/9+ AND PRF1+ GZMA+ NKG7+; rare; tumor-only)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_exhausted_layn",
    "notes": "Zheng 2017 novel CD8 subset: absent from blood and adjacent normal, present only in tumor; shares TCRs with FOXP3-neg exhausted CD8+ cells; IHC-confirmed for FOXP3 in CD3+CD8+ cells. Co-expresses both regulatory (FOXP3, CTLA4, TNFRSF18/9) and cytotoxic/exhausted (PRF1, GZMA, NKG7) programs."
  },
  {
    "type": "feature",
    "id": "layn_layilin_immunosuppressive_axis_hcc",
    "action": "create",
    "title": "LAYN (Layilin) Immunosuppressive Axis — Shared Tumor-Treg + Exhausted-CD8 Gene; Negative Regulator of CD8 IFNγ; HCC Prognostic",
    "cl_id": null,
    "parent": null,
    "notes": "Zheng 2017: LAYN specifically high in C8_CD4-CTLA4 tumor Treg and C4_CD8-LAYN exhausted CD8; among the dual shared genes. TCGA-LIHC: high LAYN -> shorter DFS (p=0.002 log-rank; HR 1.62, 95% CI 1.19-2.21) after CD3 normalization; CCR8 NOT prognostic in HCC. Protein absent on resting PBMC subsets; >30% induced on Tregs and CD8+ after 2-day anti-CD3/CD28, minimal on conventional CD4+; preferentially on FOXP3+Helios+ Tregs; exclusively on LAG-3- cells (mutually exclusive with LAG3). Retroviral LAYN overexpression in CD8+ T cells significantly reduces IFNg (p<0.05)."
  },
  {
    "type": "feature",
    "id": "tumor_treg_exhausted_cd8_shared_gene_program",
    "action": "create",
    "title": "Tumor Treg / Exhausted-CD8 Shared Gene Program — 22 of 82 Exhaustion Signature Genes Also High in Tumor Tregs (incl. CTLA4, TIGIT)",
    "cl_id": null,
    "parent": null,
    "notes": "Zheng 2017: exhaustion signature (82 genes, exhausted vs non-exhausted TTC) intersects tumor-Treg signature (401 genes; adj p<0.01, FC>=2) at 22 genes including CTLA4, TIGIT, LAYN, TNFRSF9. Cross-tumor overlap with published melanoma/breast/colon/lung Treg signatures at p<2e-85."
  }
]
```