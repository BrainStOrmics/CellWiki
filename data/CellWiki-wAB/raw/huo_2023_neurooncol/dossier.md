# Dossier: Huo et al. 2024 — Single-Cell Transcriptomes of Vestibular Schwannoma Heterogeneity & Microenvironment

**Reference:** Huo, Z., et al. (2024). *Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma.* Neuro-Oncology 26(3):444–457. DOI 10.1093/neuonc/noad201 (Advance Access 20 Oct 2023).

---

## 1. Study Design & Cohort Architecture

| Component | Detail |
|---|---|
| **scRNA-seq** | 10x Genomics Chromium 3′ V2/V3; NovaSeq 6000, 150 bp PE; GRCh38; CellRanger v6.1 |
| **Specimens** | 7 sporadic VS tumors (T1–T7) + 2 normal great auricular nerves (N1, N2) |
| **Cells retained** | 83,611 (median 1,808 genes/cell) → 34 clusters → **14 major cell types** |
| **Bulk validation** | RNA-seq on 44 VS + 5 normal auricular nerves |
| **Protein validation** | Multiplex IF (mIF, 4-color TSA) on 44 VS vs 5 nerves — VEGFA / HIF-1α / S100B / SOX9 / DPT |
| **External integration** | 2 published VS scRNA-seq datasets → 151,620 cells, 13 VS + 2 nerves, 7 main cell types |
| **Genomics** | Sanger sequencing of all 17 *NF2* exons; mutations in 6/7 tumors (frameshift: T3 E1, T4 E8/E12, T5 E3, T7 E10; nonsense: T2 E6, T6 E15); **T1 is *NF2*-wild-type** |
| **Pipeline** | Seurat v3.1.4 (mito >10%, UMI <500 or >5000 excluded), DoubletFinder v2.0, MNN batch correction, 5,000 HVGs, Monocle2 v2.14.0 (normal nerve = root), CellPhoneDB v2.1.4 (P<.05), ClusterProfiler |

**Clinical annotation.** Follow-up 16.8 ± 4.04 months; mean growth 3.429 ± 3.360 mm/yr; **fast growth = >2 mm/yr** (19 fast [43.2%], 25 slow [56.8%]); radiological subtype solid (SVS) vs cystic (CVS). Sample catalogue: T1 SVS/slow, T2 CVS/slow, T3 SVS/fast, T4 CVS/fast, T5 SVS/slow, T6 SVS/slow, T7 CVS/fast.

**Compositional logic.** Normal nerves are dominated by vascular cells + fibroblasts; VS are enriched in Schwann cells + immune cells; per-patient proportions vary markedly (caution on pseudoreplication).

---

## 2. The 14 Major Cell Types

Immune compartment = **48,321 cells** (macrophages, monocytes, DCs, T cells, NK cells, B cells, mast cells, neutrophils, plus proliferating macrophages and proliferating T cells). Non-immune = Schwann cells, perineurial cells, vascular endothelial cells (VEC), vascular smooth muscle (VSM), fibroblasts, lymphatic endothelial cells.

Cross-reference to KB: `schwann_cell` family already encodes the four VS Schwann subtypes (`schwann_vegfa_angiogenic`, `schwann_prx_myelinating_mature`, `schwann_serpina3_repair_like`, `schwann_tgfbi_transforming`, plus `schwann_junb_gliogenic`, `schwann_novhi_axonogenic`, `schwann_pmp2_biosynthetic`, `schwann_abca8_myelinating`), and VS-SMC is `vs_vascular_smooth_muscle`; VS stromal fibroblast is `vs_fibroblast_sc_niche_stromal`.

---

## 3. Schwann Cells — 14,222 cells, 4 Subgroups

| Cluster | Key markers | GO / biology | Distribution |
|---|---|---|---|
| **Schwann_VEGFA** | VEGFA, LOX, ADIRF, IGFBP5, ZFAS1, RPS27 | peptide/amide biosynthesis, NMD, ER protein localization, translational initiation | **rare in normal nerve**; terminal pseudotime state; **fast-growing VS** (T4 ~80% of SC, T3 16%) |
| **Schwann_PRX** | PRX, NCMAP, MAG, MPZ, FGFBP2, KCNK12 | ensheathment, cell adhesion, membrane organization, SC development | mature myelinating; normal nerves N1 49%, N2 38% |
| **Schwann_SCN7A** | SCN7A, TGFBR2, NRXN1, NCAM1, XKR4, SAMHD1 | biological adhesion, Na⁺/K⁺ ion homeostasis | **pseudotime root**; abundant in both nerves and VS |
| **Schwann_CRLF1** | CRLF1, COL1A1, TGFB1, FN1, MT1X, TIMP1 | proliferation, wound healing, cytokine response | immature/non-myelinating; concentrated T1/T3/T6/T7; rare in normal nerve |

**Pseudotime trajectory (three phases, root = normal nerve):**
- **Phase 1** — SCN7A state: ITGA6, CADM2, VGLL3
- **Phase 2** — PRX + CRLF1 states: ATP1A1, NCMAP, KCNK12
- **Phase 3** — VEGFA state: ENO1, EEF1B2, PTX3, RPSA, RPL14

**Critical negative finding:** **no proliferating Schwann cells** (MKI67⁻, TOP2A⁻) were detected — arguing against direct Schwann-cell proliferation as the growth engine, and redirecting the growth mechanism to a hypoxic, translational/VEGFA-high secretory state.

---

## 4. mIF Validation of the VEGFA / HIF-1α Growth Axis

Antibodies: anti-VEGFA (ab52917), anti-S100B (ab52642, Schwann), anti-SOX9 (ab185230, endoneurial fibroblast), anti-DPT (10537-1-AP, epineurial fibroblast), anti-HIF-1α (ab51608); DAPI nuclei.

- **VEGFA⁺ fraction of S100B⁺ Schwann cells:** fast median **0.72** (Q1 0.60 – Q3 0.78) vs slow **0.38** (0.30–0.45), **P = 5.0 × 10⁻⁶** (n = 19 fast, 25 slow fields)
- **HIF-1α⁺ fraction of S100B⁺ cells:** fast median **0.22** (0.18–0.28) vs slow **0.06** (0.04–0.09), **P = 2.803 × 10⁻⁸**

Interpretation: hypoxia-associated VEGFA upregulation in Schwann cells is the strongest candidate driver of aggressive growth.

---

## 5. Macrophages — 18,396 cells, 16 clusters → 6 Subgroups

| Subgroup | Polarization proxy | Dominant context | Notes |
|---|---|---|---|
| **Macrophage_CXCL10** | M1-like (IL1A-high) | **T2 only (95%)**; CVS 50% vs SVS 10% | protein kinase activity, intracellular signal transduction, extracellular stimulus response |
| **Macrophage_CXCL3_CXCL2_CXCL8** | M1-like | **fast ~90% vs slow 10%**; CVS 50% vs SVS 15% | S100A8/A9, HMOX1, CCL20/22, CXCL2/3, PLAUR, MARCO, TNFAIP8L, BCL2A1; defense/inflammatory response, activation, migration, regulation of cell death |
| **Macrophage_PLA2G7** | M2-like | — | **pseudotime root** |
| **Macrophage_EGR2_EGR3** | M2-like | slow 50% vs fast 0% | slow-growth marker |
| **Macrophage_LYVE1** | M2-like (CD163-high) | **N1 60%, N2 70%** | homeostatic nerve-resident macrophage |
| **Macrophage_Proliferating** | M2-like | T3/T7 (fast); absent in normal nerve | MKI67, CDKN3, TOP2A |

**Caveat:** published M1/M2 annotation was done by CD163 (M2) vs IL1A (M1) proxy only, and **no significant M1/M2 proportion difference between slow- and fast-growing VS** was found — consistent with the KB `m1_m2_coexpression_caveat`. CVS macrophages adhere tightly to neurovascular structures with M1 features. Macro-identity genes here map cleanly onto KB `macro_c1qc_phagocytic` (C1QC), `macro_lyve1_resident`, and the pro-inflammatory/angiogenic TAM families (`macro_fn1_angiogenic`, `spp1_macrophage`), but the **CXCL2/3/8-high, S100A8/9-high M1-like subgroup is a distinct, VS-growth-associated state** not yet represented.

---

## 6. T Cells — 13,197 cells, 11 Subgroups

- **CD4:** 1 subgroup — CD4_CD40LG_RMRP (IL7R, LTB, TRAC)
- **CD8:** 7 subgroups — CD8_CD52, CD8_CRTAM, CD8_FABP5, CD8_GZMK_CD74, CD8_GZMK_PACS1, CD8_PTGER4, CD8_IL7R
- **γδ:** Gamma-delta T cell_ZBTB16, Gamma-delta T cell_FCER1G (TRDC, GNLY, CTSW, CD7)
- **Treg:** FOXP3, IKZF2, IL2RA, TNFRSF9/ICOS/CD28; CTLA4, TIGIT, LAYN
- **Proliferating:** MKI67, STMN1, HMGB2

Cytotoxic CD8 phenotype: **high NKG7, GZMA, GZMB, GZMK; LOW LAG3, PDCD1, HAVCR2** — i.e., a *non-exhausted* cytotoxic pool, which contrasts with the exhausted/LAYN+ programs annotated in other tumor types (KB `cd8_t_exhausted_layn`, `cd8_t_precursor_exhausted_texp`).

**Tumor-specific enrichment:** **CD8_FABP5 and CD8_CRTAM are significantly enriched in VS vs normal nerve** (both ~0% in normal nerves). No other T subgroup differs significantly (normal vs VS, or fast vs slow); **no T-cell subtype correlates with growth rate**, and PD-L1 is rarely detected on immunocytes.

---

## 7. Fibroblasts — 11,435 cells, 5 Subclusters; Nerve Compartment Erosion

- Pan-fibroblast markers: **DCN, MGP, COL1A2, APOD**
- **Endoneurial type** (SOX9, CDKN2A, OSR2-high): **Fibroblast_LAMA2 — predominant in VS**
- **Epineurial type** (DPT, SFRP2-high): **Fibroblast_C7, Fibroblast_IGFBP6, Fibroblast_CFD, Fibroblast_PRG4 — exclusively in normal nerves**

**mIF spatial proof:** DPT⁺ cells are confined to the epineurial sheath in normal nerves and barely detectable in VS; SOX9⁺ cells are detected in VS but barely in normal nerve. The normal nerve's epineurium/endoneurium architecture is therefore **spatially reorganized/destroyed in VS** — the tissue-context feature worth formalising. The LAMA2+ endoneurial fibroblast state is the local analogue of KB `vs_fibroblast_sc_niche_stromal` (DCN/LUM/CYP1B1/OGN) and the universal `fibroblast_col15a1_progenitor` lineage.

---

## 8. Vascular Cells — 8,564 cells and the Schwann–Vascular Feedforward

- **VEC markers:** VWF, PECAM1, EGFL7 — subgroups **VEC_CCL23, VEC_CXCL12, VEC_ESM1**
- **VSM markers:** TAGLN, TPM2, ACTA2 — subgroups **VSM_MYH11, VSM_CCL19, VSM_HIGDIB**
- **VS-specific clusters:** **VEC_ESM1** and **VSM_HIGDIB**; remaining clusters mainly normal nerve
- **CellPhoneDB:** Schwann–vascular interactions are **strengthened in VS**; top upregulated ligand–receptor pairs are **VEGFA – NRP1 / FLT1 / KDR**

This is a coherent angiogenic circuit: hypoxic Schwann_VEGFA → VEC FLT1/KDR/NRP1 signaling → ESM1+ tip/stalk-like endothelium and HIGD1B+ mural support. In KB terms this is a *context-specific instantiation* of `endothelial_cxcl12_perivascular` / `endothelial_ackr1_hev_like` families, with ESM1 marking a bona fide tumor-specific angiogenic EC.

---

## 9. Bulk + scRNA Integration: A Growth-Rate Prediction Model

Markers were drawn from **three growth-associated clusters**: **Schwann_VEGFA, Schwann_SCN7A, Macrophage_CXCL3_CXCL2_CXCL8** (selection rule: cluster >3,000 cells AND fast/slow cell-number ratio >5; **Macrophage_CXCL10 excluded as T2-driven artefact**).

Aggregated cluster marker profiles were Pearson-correlated with bulk RNA-seq from 44 VS + 5 nerves and hierarchically clustered:

| Model | Fitted curve | R² |
|---|---|---|
| **Combined (bulk + scRNA marker deconvolution)** | y = 0.572·e^(0.0586x) | **0.6674** |
| **Bulk-only** | y = 0.7381·e^(0.0473x) | **0.2049** |

Multivariate logistic regression: **VEGFA overexpression predicts faster growth**; cystic degeneration has only a slight effect. This is a *deconvolution-informed bulk biomarker* design that outperforms bulk alone — an assay-level contribution worth a KB entry.

---

## 10. Caveats & Negative Findings (register these explicitly)

1. **Isolated normal nerve is vulnerable** — differential cell survivability during dissociation may distort true proportions (relates to KB `dissociation_stress_signature`).
2. **PD-L1 is rarely detected** on immunocytes; no correlation of growth with PD-L1 or M2 proportion.
3. **No correlation between growth rate and classic macrophage markers** (CD68, CD163, GM-CSF) — contradicts prior VS reports.
4. **No T-cell subtype associated with growth rate**.
5. **No proliferating Schwann cells**; proliferation is confined to macrophages and T cells (MKI67, CDKN3, TOP2A).
6. Bulk prediction model (n = 44) **requires prospective validation**; and Macrophage_CXCL10 illustrates the risk of a single-patient-driven cluster contaminating bulk signatures.

---

## 11. Knowledge-Base Integration Map

**Reuse (update) — existing IDs with direct VS anchoring:**
`schwann_vegfa_angiogenic` (Schwann_VEGFA; LOX/ADIRF/IGFBP5; hypoxic Phase-3 state), `schwann_prx_myelinating_mature` (PRX/NCMAP/MAG), `schwann_serpina3_repair_like` / `schwann_scn7a`-equivalent actions map to the SCN7A root, `vs_vascular_smooth_muscle` (VSM_HIGDIB = HIGD1B+), `vs_fibroblast_sc_niche_stromal` (LAMA2/SOX9 endoneurial fibroblast), `macro_lyve1_resident` (Macrophage_LYVE1, normal-nerve dominant), `scrna_10x_3p`, `mihc_codex` (mIF validation), `m1_m2_coexpression_caveat` (M1/M2 proportion null result).

**New entries needed:** the VS disease context; the CXCL2/3/8-high M1-like growth-linked macrophage; the ESM1+ tumor-specific endothelial cell; the T2-restricted CXCL10+ macrophage; the endoneurial vs epineurial fibroblast compartment reorganization feature; the Schwann→VEC VEGFA–NRP1/FLT1/KDR feedforward feature; the *NF2*-mutation / cystic-vs-solid stratification context; and the deconvolution-informed bulk growth prediction assay.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "vestibular_schwannoma_sporadic_cohort_huo2024",
    "action": "create",
    "title": "Sporadic Vestibular Schwannoma Cohort (Huo 2024; 7 VS + 2 Normal Great Auricular Nerves, scRNA-seq + 44 VS Bulk RNA-seq)",
    "cl_id": null,
    "parent": null,
    "notes": "83,611 cells (median 1,808 genes/cell), 34 clusters, 14 major cell types; integrated with 2 published VS datasets to 151,620 cells / 13 VS + 2 nerves / 7 main types. Clinical axes: fast (>2 mm/yr, n=19, 43.2%) vs slow (n=25, 56.8%); mean growth 3.429±3.360 mm/yr; radiologic solid (SVS) vs cystic (CVS). Sample map: T1 SVS/slow, T2 CVS/slow, T3 SVS/fast, T4 CVS/fast, T5 SVS/slow, T6 SVS/slow, T7 CVS/fast. Sanger NF2 sequencing of all 17 exons: frameshift T3(E1)/T4(E8,E12)/T5(E3)/T7(E10), nonsense T2(E6)/T6(E15), T1 NF2-wild-type. Validation arms: bulk RNA-seq 44 VS + 5 nerves; 4-color TSA mIF on 44 VS vs 5 nerves. Pipeline: CellRanger v6.1, Seurat v3.1.4, DoubletFinder v2.0, MNN, 5,000 HVGs, Monocle2 v2.14.0 (normal nerve root), CellPhoneDB v2.1.4 (P<.05), ClusterProfiler."
  },
  {
    "type": "cell_identity",
    "id": "schwann_vegfa_angiogenic",
    "action": "update",
    "title": "VEGFA+ Angiogenic Schwann Cell (Tumor-Core Organizer; Schwann_VEGFA, LOX+ ADIRF+ IGFBP5+)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "VS cluster Schwann_VEGFA (of 14,222 Schwann cells across 4 subgroups). Markers VEGFA, LOX, ADIRF, IGFBP5, ZFAS1, RPS27. GO: peptide/amide biosynthetic process, nuclear-transcribed mRNA catabolic process (NMD), ER protein localization, translational initiation, RNA catabolic process. Terminal Phase-3 pseudotime state (ENO1, EEF1B2, PTX3, RPSA, RPL14); rare in normal nerve; clearly enriched in fast-growing VS (T4 ~80% of Schwann cells, T3 16%). MKI67-/TOP2A-: no proliferating Schwann cells detected, so growth is driven by a hypoxic secretory/translational state rather than cell division. mIF: VEGFA+ fraction of S100B+ Schwann cells fast median 0.72 (Q1 0.60-Q3 0.78) vs slow 0.38 (0.30-0.45), P=5.0e-6; HIF-1alpha+ fraction of S100B+ cells fast 0.22 (0.18-0.28) vs slow 0.06 (0.04-0.09), P=2.803e-8 (19 fast, 25 slow fields). Schwann-vascular L-R pairs VEGFA-NRP1/FLT1/KDR are top upregulated in VS."
  },
  {
    "type": "cell_identity",
    "id": "schwann_prx_myelinating_mature",
    "action": "update",
    "title": "PRX+ Mature/Metabolically Active Schwann Cell (NCMAP+ MAG+; Schwann_PRX subgroup)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "VS Schwann_PRX subgroup: PRX, NCMAP, MAG, MPZ, FGFBP2, KCNK12. GO: ensheathment of neurons, cell adhesion, membrane organization, Schwann cell development. Present in normal nerves (N1 49%, N2 38% of Schwann cells), a hallmark of the normal-nerve baseline versus the tumor-expanded VEGFA state. Occupies Phase-2 pseudotime (ATP1A1, NCMAP, KCNK12)."
  },
  {
    "type": "cell_identity",
    "id": "schwann_scn7a_root_state",
    "action": "create",
    "title": "SCN7A+ Na+/K+ Homeostasis Schwann Cell (Pseudotime Root State; SCN7A+ TGFBR2+ NRXN1+ NCAM1+)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "VS Schwann_SCN7A subgroup: SCN7A, TGFBR2, NRXN1, NCAM1, XKR4, SAMHD1. GO: biological adhesion, cellular Na+/K+ ion homeostasis. Abundant in BOTH normal nerves and VS; set as the ROOT of the Monocle2 pseudotime tree with normal nerve as origin. Phase 1 pseudotime markers ITGA6, CADM2, VGLL3. Presumed normal myelin-sheath-support state and the third growth-associated cluster used for bulk deconvolution modelling."
  },
  {
    "type": "cell_identity",
    "id": "schwann_crlf1_immature_nonmyelinating",
    "action": "create",
    "title": "CRLF1+ Immature Non-Myelinating Schwann Cell (Wound-Healing/Immature; CRLF1+ COL1A1+ TGFB1+ FN1+)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "VS Schwann_CRLF1 subgroup: CRLF1, COL1A1, TGFB1, FN1, MT1X, TIMP1. GO: cell population proliferation, wound healing, response to cytokine. Immature/non-myelinating state; concentrated in tumors T1, T3, T6, T7; rare in normal nerve. Occupies pseudotime Phase 2 alongside Schwann_PRX (ATP1A1, NCMAP, KCNK12). Distinct from the SERPINA3/AP-1 repair program and the TGFBI transforming program already catalogued for schwann_cell."
  },
  {
    "type": "cell_identity",
    "id": "macro_cxcl3_cxcl2_cxcl8_inflammatory",
    "action": "create",
    "title": "CXCL3+/CXCL2+/CXCL8+ M1-Like Inflammatory Macrophage (Growth-Associated; S100A8/A9+, HMOX1+)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "VS/Macrophage subgroup (part of 18,396 macrophages, 16 clusters -> 6 subgroups). M1-like by IL1A-high/CD163-low proxy. Fast-growing ~90% vs slow 10%; cystic CVS 50% vs solid SVS 15%. Markers: S100A8, S100A9, HMOX1, CCL20, CCL22, CXCL2, CXCL3, PLAUR, MARCO, TNFAIP8L, BCL2A1. GO: defense response, inflammatory response, cell activation, cell migration, regulation of cell death. One of only 3 growth-associated clusters (with Schwann_VEGFA and Schwann_SCN7A) selected for the bulk deconvolution model (cluster >3,000 cells, fast/slow ratio >5). Caveat: no significant global M1/M2 proportion difference between slow and fast VS."
  },
  {
    "type": "cell_identity",
    "id": "macro_cxcl10_tumor_restricted",
    "action": "create",
    "title": "CXCL10+ M1-Like Macrophage (Patient-Restricted, Cystic-Associated; IL1A-High)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "VS Macrophage_CXCL10 subgroup, M1-like (IL1A-high, CD163-low). 95% of cells come from a single tumor T2; enriched in CVS (50%) vs SVS (10%). GO: regulation of protein kinase activity, intracellular signal transduction, response to extracellular stimulus. Explicitly EXCLUDED from the growth prediction marker panel because its bulk-inferred association is confounded by single-patient dominance. Cystic-VS macrophages adhere tightly to neurovascular structures with M1 features."
  },
  {
    "type": "cell_identity",
    "id": "macro_pl2g7_egr2_egr3_m2_resident",
    "action": "create",
    "title": "PLA2G7+ / EGR2+EGR3+ M2-Like Nerve Macrophage (Slow-Growth-Associated, Pseudotime Root)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Two VS M2-like macrophage subgroups: Macrophage_PLA2G7 (the pseudotime TRAJECTORY ROOT of VS macrophages) and Macrophage_EGR2_EGR3, which is 50% of slow-growing and 0% of fast-growing VS macrophage cells. Together with Macrophage_LYVE1 (N1 60%, N2 70% of nerve macrophages), these constitute the CD163-high, M2-proxy homeostatic/slow-growth compartment. No correlation found between growth rate and classic macrophage markers (CD68, CD163, GM-CSF), contradicting prior VS reports."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_esm1_tumor_angiogenic",
    "action": "create",
    "title": "ESM1+ Tumor-Specific Angiogenic Endothelial Cell (Vascular_endothelial cell_ESM1)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "VS-specific VEC subgroup, alongside VEC_CCL23 and VEC_CXCL12 which are mainly normal-nerve derived. VEC core markers VWF, PECAM1, EGFL7. Counterpart VS-specific mural cluster Vascular_smooth muscle_HIGDIB (HIGD1B+) documents coordinated EC/VSMC remodeling. Mechanistic link: CellPhoneDB shows Schwann-vascular interactions strengthened in VS, top upregulated pairs VEGFA-NRP1, VEGFA-FLT1, VEGFA-KDR, i.e. Schwann-derived VEGFA signaling through endothelial FLT1/KDR/NRP1."
  },
  {
    "type": "cell_identity",
    "id": "cd8_fabp5_crtam_nerve_enriched_t_cell",
    "action": "create",
    "title": "FABP5+ / CRTAM+ CD8+ T Cell (Nerve-Enriched, Tumor-Infiltrating Subset)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "Among 11 VS T-cell subgroups (13,197 cells; 1 CD4, 7 CD8, 2 gamma-delta, 1 Treg, 1 proliferating), ONLY CD8_FABP5 and CD8_CRTAM are significantly enriched in VS versus normal nerve (both ~0% in normal nerves). Remaining CD8 subgroups: CD8_CD52, CD8_GZMK_CD74, CD8_GZMK_PACS1, CD8_PTGER4, CD8_IL7R. VS cytotoxic CD8 are NKG7/GZMA/GZMB/GZMK-high but LAG3-low, PDCD1-low, HAVCR2-low (non-exhausted phenotype); PD-L1 is rarely detected on immunocytes and no T-cell subtype correlates with growth rate."
  },
  {
    "type": "cell_identity",
    "id": "endoneurial_fibroblast_lama2_sox9",
    "action": "create",
    "title": "Endoneurial Fibroblast (LAMA2+ SOX9+ CDKN2A+ OSR2+; VS-Dominant, Nerve-Invasive Remodeling)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "VS Fibroblast_LAMA2, the endoneurial type (SOX9, CDKN2A, OSR2-high) and the predominant fibroblast in VS (11,435 fibroblasts, 5 subclusters; pan-fibroblast DCN, MGP, COL1A2, APOD). Counterpart to epineurial Fibroblast_C7 / IGFBP6 / CFD / PRG4, which are EXCLUSIVELY found in normal nerves (DPT, SFRP2-high). mIF validation: SOX9+ cells are detected in VS but barely in normal nerve, whereas DPT+ cells are confined to the epineurial sheath in normal nerve and barely detectable in VS — the normal-nerve epineurium/endoneurium spatial architecture is destroyed in VS."
  },
  {
    "type": "feature",
    "id": "schwann_vascular_vegfa_angiogenic_feedforward",
    "action": "create",
    "title": "Schwann Cell to Vascular Cell VEGFA-NRP1/FLT1/KDR Feedforward Angiogenic Axis (Hypoxia-Driven)",
    "cl_id": null,
    "parent": null,
    "notes": "CellPhoneDB v2.1.4 (P<.05) on the Huo 2024 VS dataset shows Schwann cell-vascular cell interactions strengthened in vestibular schwannoma, with VEGFA-NRP1, VEGFA-FLT1 and VEGFA-KDR the top upregulated ligand-receptor pairs. Source cell is the hypoxic Schwann_VEGFA state (HIF-1alpha+ validated by mIF: fast 0.22 vs slow 0.06 of S100B+ cells, P=2.803e-8); target endothelium is the VS-specific ESM1+ EC with HIGD1B+ VSMC support. Directly links the VEGFA+ Schwann state, the ESM1+ endothelial cell and the aggressive-growth phenotype."
  },
  {
    "type": "feature",
    "id": "nerve_compartment_spatial_reorganization_vs",
    "action": "create",
    "title": "Nerve Compartment Spatial Reorganization in Vestibular Schwannoma (Epineurial Loss, Endoneurial SOX9+ Expansion)",
    "cl_id": null,
    "parent": null,
    "notes": "Multiplex IF evidence (anti-SOX9 ab185230, anti-DPT 10537-1-AP over 44 VS vs 5 normal auricular nerves): DPT+ epineurial fibroblasts are confined to the epineurial sheath of normal nerves and barely detectable in VS; SOX9+ endoneurial fibroblasts are detected in VS but barely in normal nerve. scRNA-seq mirrors this: normal-nerve fibroblasts (Fibroblast_C7/IGFBP6/CFD/PRG4) are exclusive to normal nerve while Fibroblast_LAMA2 dominates VS. Complements the compositional finding that normal nerves are vascular/fibroblast-rich whereas VS are Schwann/immune-rich."
  },
  {
    "type": "feature",
    "id": "vs_growth_rate_bulk_deconvolution_signature",
    "action": "create",
    "title": "VS Growth-Rate Signature via scRNA-Seq Marker Deconvolution of Bulk RNA-Seq (Schwann_VEGFA / Schwann_SCN7A / Macrophage_CXCL3_CXCL2_CXCL8)",
    "cl_id": null,
    "parent": null,
    "notes": "Marker genes from 3 growth-associated clusters (selection rule: cluster >3,000 cells AND fast/slow cell-number ratio >5) were Pearson-correlated with bulk RNA-seq profiles of 44 VS + 5 normal nerves and hierarchically clustered. Combined model y = 0.572*exp(0.0586x), R2 = 0.6674 vs bulk-only y = 0.7381*exp(0.0473x), R2 = 0.2049. Multivariate logistic regression: VEGFA overexpression predicts faster growth; cystic degeneration has only a slight effect. Macrophage_CXCL10 was deliberately excluded as a single-patient (T2) driven cluster. Requires validation in larger prospective cohorts."
  },
  {
    "type": "feature",
    "id": "m1_m2_coexpression_caveat",
    "action": "update",
    "title": "In Vivo M1/M2 Signature Co-Expression & Proportion Caveat (VS Confirmation)",
    "cl_id": null,
    "parent": null,
    "notes": "Add vestibular schwannoma confirmation: M1/M2 calls in Huo 2024 rely solely on CD163 (M2 proxy) and IL1A (M1 proxy), and NO significant M1/M2 macrophage proportion difference was found between slow- and fast-growing VS. Classic macrophage markers (CD68, CD163, GM-CSF) also showed no correlation with growth rate, contradicting prior VS reports. Subgroup-level states (CXCL2/3/8-high M1-like, PLA2G7/EGR2_EGR3 M2-like) rather than a bulk M1/M2 ratio carry the growth association."
  },
  {
    "type": "assay",
    "id": "mihc_codex",
    "action": "update",
    "title": "Multiplex IHC / mIF Validation Arm (4-Color TSA; VEGFA, HIF-1alpha, S100B, SOX9, DPT)",
    "cl_id": null,
    "parent": null,
    "notes": "Add VS validation protocol: 4-color tyramide signal amplification mIF applied to 44 VS and 5 normal auricular nerves using anti-VEGFA (ab52917), anti-S100B (ab52642, Schwann), anti-SOX9 (ab185230, endoneurial fibroblast), anti-DPT (10537-1-AP, epineurial fibroblast) and anti-HIF-1alpha (ab51608) with DAPI. Quantified as marker-positive fraction of S100B+ Schwann cells across 19 fast and 25 slow imaging fields, giving significant separation for both VEGFA (P=5.0e-6) and HIF-1alpha (P=2.803e-8)."
  },
  {
    "type": "assay",
    "id": "bulk_rnaseq_cluster_marker_deconvolution",
    "action": "create",
    "title": "Bulk RNA-Seq Deconvolution Using SC-Derived Cluster Marker Correlations (Hierarchical Clustering Readout)",
    "cl_id": null,
    "parent": null,
    "notes": "Method: aggregate cluster-level marker expression profiles from scRNA-seq growth-associated clusters, compute Pearson correlations against bulk RNA-seq profiles across samples, then hierarchical-cluster the combined matrix to assign growth rate. Used on 44 VS + 5 normal nerve bulk samples; raised growth-rate prediction accuracy from R2 = 0.2049 (bulk-only) to R2 = 0.6674. Precondition: cluster selection by size (>3,000 cells) and case/control expansion ratio (>5) to avoid single-sample-driven clusters; Macrophage_CXCL10 was excluded under this rule as a T2-dominated artefact."
  }
]
```