# Dossier: Immune Phenotypic Linkage Between Colorectal Cancer and Liver Metastasis (Liu et al., 2022, *Cancer Cell*)

## 1. Study Scope & Central Thesis

Liu et al. profile the immune landscape of treatment-naive colorectal cancer liver metastasis (CRLM) to ask a mechanistic question: **which immune phenotypes are determined by the malignant "seed" (primary colorectal tumor) versus the host-organ "soil" (liver niche)?** They coin the **PhenoAligner** framework — k-NN/PCA alignment of metastatic-tissue cells against reference tissues with permutation testing — to classify each immune cluster as:

- **M-type (malignancy-associated)**: phenotypically aligned to primary colorectal tumor (Pri.CT);
- **N-type (niche-associated)**: aligned to adjacent liver (Adj.Liv);
- **C-type (combination)**: aligned to both.

This is a *phenotypic-similarity* assignment, not lineage tracing — the authors explicitly caution that origins require TCR or genetic lineage tracing.

### Cohort & Assays
- **Discovery cohort**: 17 treatment-naive CRLM patients (6F/11M, median age 61; 15 adenocarcinoma, 2 neuroendocrine; 16 AJCC stage IV, 1 stage III), 101 matched samples across 6 anatomical sites: Pri.CT, Adj.Col, MLN, Liv.Mets, Adj.Liv, peripheral blood. **323,444 high-quality 10x CD45⁺ transcriptomes** (5′ GEX + VDJ) + **5,004 Smart-seq2 cells**.
- **Integration**: SciBet re-clustering with published non-metastatic CRC (49 samples/18 patients) and non-metastatic HCC (51 samples/16 patients) → 201 samples/51 patients, **78 immune clusters**.
- **Validation**: bulk RNA-seq (GSE14297), TCGA COAD/READ OS, GSE39583 RFS, STARTRAC-migr migration index, hypergeometric TCR-sharing tests, velocyto/scVelo RNA velocity, ROGUE purity, multicolor IHC/IF (CD68/MARCO; CD1C/CD14/CD163), FACS.

---

## 2. Compartment-Level Classification (Seed vs Soil)

| Compartment | PhenoAligner Class | Interpretation |
|---|---|---|
| CD45⁻ malignant cells (Liv.Mets) | **M** — 81% aligned to Pri.CT (r > 0.5, perm p < 0.05) | Seed-dominant |
| Mast cells | **M** | Only immune compartment linked to primary-tumor mast cells |
| NK, NKT | **N** — aligned to Adj.Liv | Liver NK abundance |
| DCs (compartment-level), γδ T | **N** | Soil-dominant |
| Monocytes/macrophages | **C** | Both tumor and liver signals |
| B cells, T cells | **Heterogeneous** at subcluster level | Subcluster-resolution linkage required |

Key methodological consequence: **compartment-wide averaging conceals the seed/soil split** — mature T and myeloid lineages must be resolved at subcluster level (e.g., Tex-LAYN = M-type while Trm-KLRB1 = N-type CD8 clusters).

---

## 3. CD8⁺ T-Cell Axis: Tex as a Seed-Driven, Shared-Clonotype Compartment

### M-type CD8 clusters
- **c11_Tex-LAYN** — CXCL13, HAVCR2, PDCD1, LAYN (matches KB `cd8_t_exhausted_layn`). Enriched in Pri.CT + Liv.Mets; PhenoAligner index ≈ 0.5–0.65 to Pri.CT (p < 0.001).
- **c13_Tex-MKI67** — MKI67, BIRC5, STMN1, CDC20 (matches `cd8_t_tex_proliferative`), enriched in primary tumors.

### Clonal linkage evidence
- **TCR sharing of c11/Tex-LAYN between Pri.CT and Liv.Mets**: 42 of 172 Pri.CT clonotypes shared with 149 Liv.Mets clonotypes; hypergeometric **p = 9.66 × 10⁻¹⁸**; replicated in Smart-seq2.
- **STARTRAC-migr**: low mobility for Tex overall, but the Pri.CT↔Liv.Mets pairwise index is markedly higher than all other tissue pairs (Kruskal-Wallis p = 1.42 × 10⁻¹⁵) — interpreted as **a shared precursor rather than ongoing migration**.
- **Peripheral precursor hypothesis**: Tex clonotypes are detectable in blood **Temra** cells; RNA velocity shows blood Temra ↔ Tem (bidirectional; perm p = 0.018/0.037) and Tem (GZMK, `cd8_t_precursor_exhausted_texp` / `cd8_t_tem_ifng` analog) → Tex-LAYN is **irreversible**. Candidate TFs: **BHLHE40, NKX3-1** for Tem→Tex arm; **TBX21, KLF3** for Tem→Temra arm.

### N-type CD8 clusters (liver niche)
- **c04_Temra-CX3CR1|RGS1** (matches `cd8_t_temra_cx3cr1`), **c09_Trm-XCL1**, **c10_Trm-KLRB1** (KLRB1⁺ Trm, a hallmark of HCC tumor/Adj.Liv), **c14_MAIT-SLC4A10** (SLC4A10, KLRB1, RORC, RORA).
- **c07_CD8_IEL-CD160** (CD160, KIR2DL4, TMIGD2, ITGAE) is **C-type**, enriched in Adj.Col/Pri.CT (gut-like, consistent with KB `cd8_fabp5_crtam_nerve_enriched_t_cell`-adjacent IEL biology but distinct).

---

## 4. CD4⁺ T-Cell Axis: Two Treg Programs With Divergent Origins

### M-type CD4 clusters
- **c23_CD4_Th17-IL23R** — IL23R, RORC, IL17A, CTSH, CAPG, ITGAE; enriched Pri.CT.
- **c24_CD4_Th1-CXCL13** — CXCL13, PDCD1, ICOS, TIGIT (matches `cd4_t_th1_cxcl13`). TCR-sharing between Pri.CT and Liv.Mets p = 2.5 × 10⁻⁹.
- **c26_CD4_Treg-IL10** — FOXP3, IL10, IL23R, IL1R1, BATF, PDCD1; **gut-resident signature**, abundant in Adj.Col/Pri.CT, **rare in Liv.Mets/Adj.Liv**. TCR clonotypes **mutually exclusive** between tumors (P14 clonotypes unique to Pri.CT) → proposed recruitment/induction by separate gut-like niche programs.
- **c27_CD4_Treg-CTLA4** — FOXP3, CTLA4, CCR8, LAYN, TIGIT; activated. **Massive TCR sharing** across Pri.CT and Liv.Mets: 188 unique Pri.CT, **252 shared**, 316 unique Liv.Mets; **p = 5.32 × 10⁻⁷⁵**. The **only** CD4 cluster whose STARTRAC-migr Pri.CT↔Liv.Mets index exceeds tumor↔non-tumor pairs. RNA velocity: **c25_Treg-FOXP3 (blood-like) → c27_Treg-CTLA4 (p < 0.001)** — blood Treg-FOXP3 as the shared peripheral precursor.

### N-type CD4 clusters
- c18_CD4_Temra-GNLY|RGS1, c29_CD4_MKI67 — linked to Adj.Liv/tissue references (p < 0.001), i.e., liver-niche associations.

### Therapeutic implication
Treg-IL10 and Treg-CTLA4 are **higher in Pri.CT of CRLM patients vs non-metastatic CRC** (one-tailed Wilcoxon p < 0.05) — CRLM primaries harbor a more immunosuppressive niche, and the two Treg states differ in origin (gut-like induction vs shared-clonotype expansion from a peripheral precursor).

---

## 5. Myeloid Compartment: Three M-type TAM States and the DC3 Axis

### Macrophages (14 clusters; mostly N- or C-type)
**M-type TAMs:**
- **c53_Mph-C1QC** — C1QA/B/C, APOE, TREM2, MS4A4A, CXCL9, CXCL10 → highest **phagocytosis** score and highest CXCL9/CXCL10 (ICB-favorable);
- **c54_Mph-SPP1** — SPP1, FN1, CLEC5A, OLR1, IL1RN, MMP19, SDC2, EMP1, FBP1 → highest **angiogenesis** score;
- **c55_Mph-MKI67** — proliferative (MKI67, BIRC5, STMN1, CDC20); enriched Pri.CT.
- **RNA velocity**: **MKI67⁺ TAM → C1QC⁺ TAM** flow.

**Metastatic specificity of SPP1⁺ TAMs:** median frequency ~0.22 in CRLM liver vs ~0.13 in CRLM colon vs ~0.08 in non-metastatic CRC vs ~0.01 in HCC (p < 0.001). The SPP1⁺ TAM signature is present in non-metastatic CRC (hM13_TAM_SPP1) but largely absent in HCC macrophages, present in metastatic MLN but not non-metastatic MLN → **malignancy-driven, not liver-resident**. Confirmed by bulk (GSE14297), FACS, and IHC (CD68/MARCO co-expression in Pri.CT and Liv.Mets).

**Prognosis:** high SPP1 or SPP1⁺ TAM signature → worse OS (TCGA COAD/READ log-rank p = 0.014; GSE39583); signature maps to CMS4/CMS1, not CMS2/CMS3.

**N-type liver-resident macrophages (all aligned to Adj.Liv):**
- c48_Mph-FCN1 (S100A8/A9, THBS1, VCAN), c51_Mph-PLTP (PLTP, LYVE1, STAB1, SEPP1 — matches `macro_lyve1_resident`), c52_Mph-CXCL12 (CD5L, LIPA, SDC3, CETP).
- **C-type**: c49_Mph-NLRP3 (CCL20, PTGS2, EREG; enriched colon/MLN), c50_Mph-IL1B, c56_Mph-CD3E.

### Dendritic cells (10 clusters)
- **c38_cDC2-C1QC = DC3** (M-type): C1QA/B/C, CD68, CD163, CD14, VSIG4, MAFB, CCL3, TREM2, GPNMB, SLC40A1, PDK4 — matches the human/mouse **DC3** phenotype. PhenoAligner ~0.28 to Pri.CT (p < 0.001), ~0.7 to Adj.Liv; highest pro-inflammatory score; enriched in Pri.CT vs matched Liv.Mets and vs non-metastatic CRC (FACS-confirmed). **Prognosis**: DC3 fraction of cDC2 → worse OS (TCGA COAD/READ) and worse RFS (GSE39583).
- **c40_cDC2-TIMP1** (C-type): TIMP1, DUSP4, EREG, CREM, VEGFA, IL1R2, CCL22, CCR7, IFI30, HBEGF; highest anti-inflammatory score; most abundant in Liv.Mets (Adj.Liv ~0.8, MLN ~0.18).
- **c33_cDC-LAMP3** (C-type, Pri.CT + MLN; matches `lamp3_dendritic_cell`); c35_cDC1-CLEC9A; c34_cDC-MKI67; c42_pDC-LILRA4; c37_cDC2-CD1C and c39_cDC2-FCN1 (blood-enriched, non-inflammatory vs inflammatory).
- Cross-dataset mapping: DC3 ↔ non-metastatic CRC DC-C1-CD1C; cDC1-CLEC9A ↔ DC-C3-CLEC9A; cDC-LAMP3 ↔ DC-C4-LAMP3; cDC2-TIMP1 partial ↔ DC-C1-CD1C.
- **IHC validation** (CRLM05 Liv.Mets): CD1C⁺ CD14⁺ CD163⁻ cells (DC3-like) distinguished from CD163⁺ TAMs.

---

## 6. Methods Innovation: PhenoAligner

PhenoAligner aligns metastatic-tissue immune cells to reference tissues (Pri.CT, Adj.Liv, MLN, blood) via k-NN/PCA in a shared subspace and tests alignment by permutation, giving each cluster an **organ-association index** and a **classification (M/N/C)**. This formalizes the "seed vs soil" question at single-cluster resolution — a conceptual analogue of organ-specific EC program retention analyses, but for immune phenotypes. **Critical caveat**: alignment scores reflect *phenotypic similarity*, not cell origin; shared TCR clonotypes or genetic lineage tracing are required for origin claims.

---

## 7. Biological Synthesis & KB Implications

1. **Seed-shaped Tex / Treg-CTLA4 / C1QC-SPP1-MKI67 TAMs / DC3** — a conserved, co-evolving malignancy-associated module (angiogenesis-high SPP1⁺ TAMs + anti-inflammatory DC3-enriched cDC2 + activated Treg-CTLA4) whose enrichment in Liv.Mets is pro-metastatic and pro-angiogenic.
2. **Soil-shaped NK/NKT/MAIT/KLRB1⁺ Trm and liver-resident macrophages** — organ-niche phenotypes retained from adjacent liver.
3. **Shared peripheral precursors** — blood Temra → Tex and blood Treg-FOXP3 → Treg-CTLA4; both lineages show the *highest trans-metastatic clonal sharing* of any CD4/CD8 clusters, implying a common circulating pool that seeds both sites.
4. **Gut-like vs blood-like Treg programs**: Treg-IL10 (gut-niche-induced, site-restricted) vs Treg-CTLA4 (shared clonotype, systemic precursor) — a therapeutically relevant distinction.
5. **Assay/feature implications**: PhenoAligner (phenotypic alignment assay/feature), Ro/e tissue-preference metric, SPP1⁺ TAM and DC3 immunohistochemical validation panels, and the DC3-cDC2/cDC2-TIMP1 dichotomy are all novel KB assets.

---

## Dossier References (primary, in-paper)
- Chen et al. 2024 (CRC neoadjuvant ICB), Zhang et al. 2018 (CRC scRNA reference), Cheng et al. 2021 (pan-cancer myeloid atlas; TAM SPP1/C1QC axis), Li et al. 2024 (pan-cancer TEC atlas; organ-specific EC retention), Gao et al. 2024 (fibroblast atlas), Gao et al. 2025 (LARC TNT cohort).

```json entity-manifest
[
  {"type": "context", "id": "crc_liver_metastasis_multiregion_liu2022", "action": "create", "title": "Colorectal Cancer Liver Metastasis Multi-Region Immune Atlas (Liu 2022; 17 patients, 101 samples, 6 anatomical sites)", "cl_id": null, "parent": null, "notes": "Discovery cohort: 17 treatment-naive CRLM patients (15 adenocarcinoma, 2 neuroendocrine; 16 AJCC IV / 1 III), 101 matched samples from Pri.CT, Adj.Col, MLN, Liv.Mets, Adj.Liv, peripheral blood; 323,444 10x 5' GEX+VDJ CD45+ transcriptomes + 5,004 Smart-seq2 cells; integrated via SciBet with non-metastatic CRC (18 patients) and HCC (16 patients) to 51 patients / 78 immune clusters; PhenoAligner M/N/C classification, STARTRAC-migr, TCR sharing, RNA velocity, IHC/FACS validation. P0410 excluded from primary-vs-metastatic comparisons."},
  {"type": "cell_identity", "id": "cd8_t_exhausted_layn", "action": "update", "title": "Terminally Exhausted CD8+ T Cell (LAYN+/CXCL13+)", "cl_id": "CL:0002054", "parent": "cd8_t_cell", "notes": "In Liu 2022 identified as c11_Tex-LAYN: CXCL13, HAVCR2, PDCD1, LAYN; M-type (PhenoAligner index ~0.5-0.65 to Pri.CT, p<0.001); enriched in primary tumor and liver metastases; 42/172 Pri.CT clonotypes shared with 149 Liv.Mets clonotypes (hypergeometric p=9.66e-18), replicated in Smart-seq2; TCR shared compartment with blood Temra suggesting shared peripheral precursor; STARTRAC-migr Pri.CT<->Liv.Mets index exceeds all other tissue pairs (p=1.42e-15); irreversible Tem(GZMK)->Tex-LAYN trajectory (RNA velocity); TF candidates BHLHE40, NKX3-1."},
  {"type": "cell_identity", "id": "cd8_t_tex_proliferative", "action": "update", "title": "Proliferative Exhausted CD8+ T Cell (Proliferative Tex)", "cl_id": "CL:0002054", "parent": "cd8_t_exhausted_layn", "notes": "Corresponds to c13_Tex-MKI67 in Liu 2022: MKI67, BIRC5, STMN1, CDC20; M-type, enriched in primary colorectal tumors and liver metastases; proliferation coupled to malignancy-associated Tex program."},
  {"type": "cell_identity", "id": "cd8_t_temra_cx3cr1", "action": "update", "title": "CX3CR1+ Terminally Differentiated Effector Memory CD8+ T Cell (CD8-Temra-CX3CR1)", "cl_id": "CL:0000908", "parent": "cd8_t_cell", "notes": "Corresponds to c04_Temra-CX3CR1|RGS1 in Liu 2022: N-type (aligned to Adj.Liv); bidirectional RNA velocity transition with CD8 Tem (p=0.018/0.037); ALSO detected as the peripheral circulating pool sharing Tex clonotypes across primary tumor and liver metastasis — proposed source of shared precursor feeding both tumor sites."},
  {"type": "cell_identity", "id": "cd8_t_trm_klrb1_liver", "action": "create", "title": "KLRB1+ Tissue-Resident Memory CD8+ T Cell (Trm-KLRB1, Liver-Niche-Associated)", "cl_id": "CL:0000907", "parent": "cd8_t_cell", "notes": "Liu 2022 c10_Trm-KLRB1 (N-type, aligned to Adj.Liv); KLRB1+, prominent in HCC tumor and adjacent liver; alongside c09_Trm-XCL1 and c14_MAIT-SLC4A10 (SLC4A10, KLRB1, RORC, RORA). Host-organ soil phenotype distinct from seed-driven Tex. Contrast with C-type gut-like c07_CD8_IEL-CD160 (CD160, KIR2DL4, TMIGD2, ITGAE; Colon-enriched)."},
  {"type": "cell_identity", "id": "cd4_t_th1_cxcl13", "action": "update", "title": "CXCL13+ Th1-Like CD4+ T Cell", "cl_id": "CL:0000545", "parent": "cd4_t_cell", "notes": "Liu 2022 c24_CD4_Th1-CXCL13: CXCL13, PDCD1, ICOS, TIGIT; M-type, enriched in primary tumor and liver metastasis; TCR clonotype sharing between Pri.CT and Liv.Mets p=2.5e-9 (shared-clonotype, not site-restricted)."},
  {"type": "cell_identity", "id": "cd4_t_th17_il23r", "action": "create", "title": "IL23R+ Th17 CD4+ T Cell (CD4-Th17-IL23R, Primary Tumor-Enriched)", "cl_id": "CL:0000899", "parent": "cd4_t_cell", "notes": "Liu 2022 c23_CD4_Th17-IL23R: IL23R, RORC, IL17A, CTSH, CAPG, ITGAE; M-type enriched in Pri.CT; TCR clonotypes mutually exclusive with liver metastasis (non-shared), inferred to be recruited/induced by a separate gut-like niche program."},
  {"type": "cell_identity", "id": "cd4_treg_il10_gut_niche", "action": "create", "title": "IL10+ Gut-Resident Treg (CD4-Treg-IL10, Primary Tumor-Restricted)", "cl_id": "CL:0000815", "parent": "cd4_treg", "notes": "Liu 2022 c26_CD4_Treg-IL10: FOXP3, IL10, IL23R, IL1R1, BATF, PDCD1; gut-resident marker profile; abundant in Adj.Col/Pri.CT but rare in Liv.Mets/Adj.Liv; M-type but TCR clonotypes exclusive to Pri.CT (P14 unique to primary) — niche-induced rather than shared clonal expansion; higher in Pri.CT of CRLM vs non-metastatic CRC (p<0.05)."},
  {"type": "cell_identity", "id": "cd4_treg_tnfrsf9", "action": "update", "title": "Activated 4-1BB+ Regulatory T Cell (TNFRSF9+ Treg)", "cl_id": "CL:0000815", "parent": "cd4_treg", "notes": "Liu 2022 c27_CD4_Treg-CTLA4 (FOXP3, CTLA4, CCR8, LAYN, TIGIT): activated Treg state with the strongest trans-metastatic clonal sharing (188 unique Pri.CT, 252 shared, 316 unique Liv.Mets; hypergeometric p=5.32e-75); only CD4 cluster with STARTRAC-migr Pri.CT<->Liv.Mets exceeding tumor<->non-tumor pairs; RNA velocity c25_Treg-FOXP3 (blood-like) -> c27_Treg-CTLA4 (p<0.001); proposed shared peripheral precursor; enriched in CRLM pri.CT vs non-metastatic CRC."},
  {"type": "cell_identity", "id": "spp1_macrophage", "action": "update", "title": "SPP1+ Tumor-Associated Macrophage", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "Liu 2022 c54_Mph-SPP1 (SPP1, FN1, CLEC5A, OLR1, IL1RN, MMP19, SDC2, EMP1, FBP1): M-type TAM; highest angiogenesis score; dominant in Liv.Mets (median ~0.22 CRLM liver vs ~0.13 CRLM colon vs ~0.08 non-metastatic CRC vs ~0.01 HCC, p<0.001); malignancy-driven (present in non-metastatic CRC hM13_TAM_SPP1, absent in HCC macrophages; present in metastatic but not non-metastatic MLN); worse OS TCGA COAD/READ (log-rank p=0.014) and GSE39583; CMS4/CMS1-linked; IHC CD68/MARCO co-expression validation; bulk GSE14297 and FACS confirmed."},
  {"type": "cell_identity", "id": "macro_c1qc_phagocytic", "action": "update", "title": "C1QC+ Tumor-Associated Macrophage (High Phagocytosis, Low M2)", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "Liu 2022 c53_Mph-C1QC: C1QA/B/C, APOE, TREM2, MS4A4A, CXCL9, CXCL10; M-type TAM; highest phagocytosis score and highest CXCL9/CXCL10 (ICB-favorable); enriched in both primary and metastatic tumor sites; RNA velocity flow MKI67+ TAM -> C1QC+ TAM; complements SPP1+ TAM as the opposing angiogenesis-high pole of the TAM dichotomy."},
  {"type": "cell_identity", "id": "cdc2_c1qa_dc3", "action": "create", "title": "DC3 (C1QA/B/C+ CD14+ CD163+ cDC2-Like Dendritic Cell, c38_cDC2-C1QC)", "cl_id": "CL:0000990", "parent": "dendritic_cell", "notes": "Liu 2022 c38_cDC2-C1QC = DC3: C1QA/B/C, CD68, CD163, CD14, VSIG4, MAFB, CCL3, TREM2, GPNMB, SLC40A1, PDK4; M-type (PhenoAligner ~0.28 to Pri.CT p<0.001, ~0.7 to Adj.Liv); highest pro-inflammatory score; enriched in Pri.CT vs matched Liv.Mets and vs non-metastatic CRC; DC3 fraction of cDC2 associated with worse OS (TCGA COAD/READ) and worse RFS (GSE39583); IHC CD1C+CD14+CD163- cells distinguish from CD163+ TAMs; cross-dataset correlation with non-metastatic CRC DC-C1-CD1C."},
  {"type": "cell_identity", "id": "cdc2_timp1_antiinflammatory", "action": "create", "title": "TIMP1+ Anti-Inflammatory cDC2 (c40_cDC2-TIMP1, Liver Metastasis-Enriched)", "cl_id": "CL:0000990", "parent": "dendritic_cell", "notes": "Liu 2022 c40_cDC2-TIMP1: TIMP1, DUSP4, EREG, CREM, VEGFA, IL1R2, CCL22, CCR7, IFI30, HBEGF; C-type (aligned to Adj.Liv ~0.8 and MLN ~0.18); highest anti-inflammatory score; most abundant DC in Liv.Mets; partial cross-dataset mapping to non-metastatic CRC DC-C1-CD1C; pro-metastatic niche-associated cDC2 state."},
  {"type": "assay", "id": "phenoaligner", "action": "create", "title": "PhenoAligner (k-NN/PCA Phenotypic Alignment & Permutation Test for Tissue-of-Origin Classification)", "cl_id": null, "parent": null, "notes": "Liu 2022 computational framework aligning metastatic-tissue immune cells to reference tissue transcriptomes via k-NN/PCA in shared space with permutation testing; assigns each cluster M-type (malignancy/primary tumor-associated), N-type (host-niche-associated, e.g. adjacent liver), or C-type (combined). Applied to 78 immune clusters across Pri.CT, Adj.Liv, MLN, blood references. Caveat: measures phenotypic similarity, not lineage origin — origins require TCR sharing or genetic lineage tracing."},
  {"type": "feature", "id": "spp1_tam_metastasis_specific_signature", "action": "create", "title": "SPP1+ TAM Metastasis-Specific Signature (Malignancy-Driven, Angiogenesis-High, Poor-Prognosis)", "cl_id": null, "parent": null, "notes": "Liu 2022 signature genes for SPP1+ TAMs (FindAllMarkers: adj.P<0.01, logFC>1, pct.1>0.5, pct.2<0.5): SPP1, FN1, CLEC5A, OLR1, IL1RN, MMP19, SDC2, EMP1, FBP1. Highest angiogenesis score; enriched in liver metastases (~0.22 vs ~0.08 non-metastatic CRC vs ~0.01 HCC); malignancy-driven (present metastatic MLN only); worse OS TCGA COAD/READ p=0.014 and GSE39583; CMS4/CMS1 enrichment; validated by CD68/MARCO IHC and FACS."},
  {"type": "feature", "id": "dc3_prognostic_axis", "action": "create", "title": "DC3 (cDC2-C1QC) Frequency as Colorectal Cancer Prognostic Axis", "cl_id": null, "parent": null, "notes": "Liu 2022: DC3 fraction of cDC2 predicts worse OS in TCGA COAD/READ and worse RFS in GSE39583; DC3 enriched in primary CRLM tumors vs matched liver metastases and vs non-metastatic CRC; pro-inflammatory-scored, C1Q+ CD14+ CD163+ cDC2 state; ties into the seed-driven (M-type) pro-tumor immune module alongside SPP1+ TAMs and Treg-CTLA4."},
  {"type": "feature", "id": "seed_soil_malignant_associated_immune_module", "action": "create", "title": "Seed-vs-Soil Immune Linkage Module (M-Type Malignancy Module vs N-Type Liver-Niche Module)", "cl_id": null, "parent": null, "notes": "Liu 2022 compartment/subcluster classification: M-type (seed-driven) = Tex-LAYN, Tex-MKI67, Th17-IL23R, Th1-CXCL13, Treg-IL10, Treg-CTLA4, Mph-C1QC, Mph-SPP1, Mph-MKI67, DC3(cDC2-C1QC), mast cells; N-type (soil-driven) = NK, NKT, gamma-delta T, DC compartment, Temra-CX3CR1, Trm-XCL1, Trm-KLRB1, MAIT, Mph-FCN1, Mph-PLTP, Mph-CXCL12; C-type = monocytes/macrophages compartment, IEL-CD160, Mph-NLRP3, cDC2-TIMP1, cDC-LAMP3; shared peripheral precursors: blood Temra->Tex and blood Treg-FOXP3->Treg-CTLA4."}
]
```