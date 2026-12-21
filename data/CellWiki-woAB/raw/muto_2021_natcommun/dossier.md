# Muto et al. 2021 (Nat Commun) — Single-Cell Transcriptional and Chromatin Accessibility Profiling Redefines Cellular Heterogeneity in the Adult Human Kidney

## Study Context & Design
- **Cohort:** 5 healthy adult human kidney cortex specimens (ages 50–62; 3 M / 2 F; preserved renal function, mean sCr 1.07 mg/dl, eGFR 64.4 ± 4.7 ml/min/1.73 m²). **Cortex only — no medulla.**
- **Modalities (paired, same donors):** 10x snRNA-seq (5′ v2, custom pre-mRNA GTF, GRCh38; **19,985 nuclei**) and 10x snATAC-seq (v1; **27,034 nuclei**, 214,890 peaks).
- **Integration:** Harmony batch correction; Seurat label transfer (97% confidence threshold) from snRNA → snATAC; Gene Activity Matrix (peaks in gene body + 2 kb upstream of TSS).
- **Analysis stack:** Signac, chromVAR (JASPAR2018), Cicero (CCAN co-accessibility), Monocle3 (pseudotime), SCTransform, DoubletFinder, Cell Ranger v3.1 / v1.2.
- **Validation:** IHC/IF (VCAM1, CD24, CD133, HNF4A, KCNJ10, PTH1R, UMOD, SLC12A1, SLC34A1, AQP1, LTL); ChIP-qPCR in cultured RPTEC (caveat: culture induces VCAM1/dedifferentiation).

## Redefined Cellular Heterogeneity (snRNA + snATAC)

### Proximal Tubule (PT) — chromatin resolves where RNA cannot
- **PT/PTC (LRP2+)** — snATAC cleanly subdivides into **PCT** (SLC5A2/SGLT2-hi, S1/S2 segment) and **PST** (SLC5A1/SGLT1-hi, S3 segment), a distinction snRNA-seq alone could **not** resolve.
- **PT_VCAM1** — VCAM1⁺ HAVCR1/KIM-1⁺ subpopulation (~2% of all nuclei; ~6% of PT epithelium; 4.19 ± 1.58% of LTL⁺ PT cells by IF). Also ↑TPM1, ↑VIM, ↑CD24, ↑CD133 (PROM1); ↓SLC5A12, ↓SLC4A4; **↓HNF4A** expression/activity; **↑RELA/REL (NF-κB) motif activity** with a RELA ChIP-qPCR–validated open region ~60 kb from the VCAM1 gene body CCAN-linked to the VCAM1 promoter. GSEA: NF-κB, MAPK, Wnt, branching morphogenesis.
  - **Disease correspondence:** expands 24 h–7 d after mouse IRI (BisqueRNA deconvolution, GSE98622), increases with age in no-surgery controls (alongside ↑leukocytes); label transfer to mouse IRI snRNA (GSE139107) maps it to the **failed-repair PT cell (FR-PTC)**; TCGA non-tumor kidney = 2.6%; significantly elevated in **advanced human diabetic nephropathy** (GSE142025) vs control/early DN.
  - Interpretation: an **injured/progenitor-like state on a continuum with PT** (Monocle3/Cicero pseudotime), *not* a fixed intratubular progenitor population.
- **PEC (parietal epithelial cell)** — VCAM1⁺ by IHC, residually present in Bowman's capsule.

### Distal Nephron & Collecting Duct
- **TAL1** (UMOD⁺ SLC12A1⁺ CLDN16⁺ KCNJ10⁺ PTH1R⁺, cortical-type) vs **TAL2** (CLDN10⁺, medullary-type); plus **ATL** (ascending thin limb).
  - Chromatin axis: **TAL1 = HNF1B motif-enriched**, **TAL2 = ESRRB motif-enriched** (orphan nuclear receptor) — resolving TAL heterogeneity hierarchically.
  - Mosaic KCNJ10 / PTH1R expression within UMOD⁺ cells confirmed by IHC (consistent with macula-densa heterogeneity). No TAL cell line available for ChIP validation (rodent mTAL lines lose mature features).
- **DCT1, DCT2 → CNT → PC** pseudotime axis (Monocle3): **24 enriched motifs** — TFAP2B, ZBTB33, CREB3, E2F1, plus TFAP2A/C, EGR1, ZSCAN4, STAT1, STAT3, KLF9, NR2F2, IRF1. TFAP2B motif/gene activity is a shared TAL/DCT regulatory feature.
- **ICA** (type A intercalated) and **ICB** (type B intercalated); **PC** (principal cells, AQP2⁺).

### Stromal / Interstitial / Immune (broad, cortex-resolved)
- **ENDO**, **MES** (mesangial), **PODO**, **FIB**, **LEUK** — identified but not further subclustered in this study.

## Regulatory & Chromatin Findings
- **~20% of DARs** are closely associated with DEGs; DARs concentrate in **promoters (≤3 kb from TSS)**, then intronic; ~85% overlap bulk DHS when filtered to regions open in ≥10% of nuclei.
- **Cicero CCAN** correlates poorly with expression (r² = 0.12) yet shows high overlap with GeneHancer "double elite" interactions (score-dependent, p < 2.2 × 10⁻¹⁶).
- **TF–expression coupling:** 38 TFs positively correlated (putative activators), 11 negatively (putative repressors), 403 uncorrelated.
- **Steroid receptor motif divergence:** NR3C1 (glucocorticoid R) motif activity **positively** correlates with expression; NR3C2 (mineralocorticoid R) **negatively** correlates — near-identical motifs, opposing activity.
- **PT lineage master regulator:** HNF4A (chromVAR motif activity + gene activity + expression; ChIP-qPCR validated at SLC34A1, SLC5A2 and HNF4A loci in RPTEC); LRP2 DAR at promoter/gene body.

## Allele-Specific Expression (ASE)
- **Pseudo-bulk mRNA:** 84/401 genes with ASE (BH padj < 0.05); PT-specific 17/77 (5 unique: UGT1A10, UGT1A8, UGT1A9).
- **Pre-mRNA (intronic reads):** 432/1430 ASE genes; PT-specific 62/221 (16 unique) — substantially more ASE detectable than prior bulk estimates (4.6%), attributed to sequencing depth. Estimated **20.9–30.2%** of genes carry allelic bias. Known kidney ASE genes recovered: CLCNKB, SLC12A3.

## Stated Caveats
- Small n (5 donors); **cortex only** (no medulla); no diseased-tissue snATAC; peak-calling limits in rare cell types; no TAL cell line for validation; Cicero–expression discordance; RPTEC culture-induced VCAM1/dedifferentiation; VCAM1⁺ distal-tubule cells (AQP1 co-stain) judged minor, VCAM1 absent from UMOD⁺ TAL in cortex; **authors do not support a fixed intratubular progenitor population**.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "muto2021_adult_human_kidney_snrna_snatac",
    "action": "create",
    "title": "Adult Human Kidney Cortex Paired snRNA-seq + snATAC-seq Atlas (Muto 2021; 5 donors, 19,985 nuclei / 27,034 nuclei, 214,890 peaks)",
    "cl_id": null,
    "parent": null,
    "notes": "Cortex-only, healthy adults 50-62y (3M/2F); 10x snRNA 5' v2 + 10x snATAC v1; Harmony integration, Seurat label transfer (97%), Gene Activity Matrix; Signac/chromVAR/Cicero/Monocle3; paired nucleosome resolution resolves PT S1/S2 vs S3 and TAL subtypes."
  },
  {
    "type": "cell_identity",
    "id": "kidney_proximal_tubule_vcam1_kim1_injured",
    "action": "create",
    "title": "PT_VCAM1 — VCAM1+ HAVCR1(KIM-1)+ Injured/Failed-Repair Proximal Tubule State (HNF4A-low, NF-κB/RELA-active)",
    "cl_id": "CL:0000236",
    "parent": "kidney_proximal_tubule_s1_s2_s3",
    "notes": "~2% of all nuclei, ~6% of PT epithelium; VCAM1+ HAVCR1+ TPM1+ VIM+ CD24+ CD133(PROM1)+; SLC5A12/SLC4A4-low; HNF4A activity low; RELA/REL motif active with RELA ChIP-qPCR peak ~60 kb from VCAM1 body CCAN-linked to its promoter; expands post-IRI (mouse), with age, and in advanced human diabetic nephropathy; maps by label transfer to mouse failed-repair PT cell (FR-PTC). State on continuum with PT, not a fixed progenitor."
  },
  {
    "type": "cell_identity",
    "id": "kidney_proximal_tubule_pct_pst_chromatin_segments",
    "action": "create",
    "title": "Proximal Tubule Segment-Restricted States — PCT (SLC5A2/SGLT2-hi, S1/S2) vs PST (SLC5A1/SGLT1-hi, S3) resolved by snATAC",
    "cl_id": "CL:0002306",
    "parent": "kidney_proximal_tubule_s1_s2_s3",
    "notes": "snATAC-seq chromatin subdivides adult human PT into cortical (PCT) and straight (PST) segments that snRNA-seq alone could not separate; LRP2+ broad PT marker retained; demonstrates accessiblity-based segmentation of nephron."
  },
  {
    "type": "cell_identity",
    "id": "kidney_tal1_cortical_hnf1b",
    "action": "create",
    "title": "TAL1 — Cortical-Type Thick Ascending Limb Cell (UMOD+ SLC12A1+ CLDN16+ KCNJ10+ PTH1R+; HNF1B motif-enriched)",
    "cl_id": "CL:0002306",
    "parent": "kidney_loop_of_henle_slc12a1",
    "notes": "Cortical/macula-densa-associated TAL; mosaic KCNJ10/PTH1R within UMOD+ confirmed by IHC; open chromatin enriched for HNF1B motif. Distinct from medullary-type TAL2."
  },
  {
    "type": "cell_identity",
    "id": "kidney_tal2_medullary_cldn10_esrrb",
    "action": "create",
    "title": "TAL2 — Medullary-Type Thick Ascending Limb Cell (CLDN10+; ESRRB motif-enriched)",
    "cl_id": "CL:0002306",
    "parent": "kidney_loop_of_henle_slc12a1",
    "notes": "CLDN10-high medullary TAL subtype; chromatin open at ESRRB (orphan nuclear receptor) motifs, contrasting HNF1B-enriched TAL1. Note cortex-only sampling caveat — TAL2 signal inferred from cortical-adjacent sampling."
  },
  {
    "type": "cell_identity",
    "id": "kidney_ascending_thin_limb_atl",
    "action": "create",
    "title": "Ascending Thin Limb Cell (ATL) — Thin-Limb Ascending Segment of Loop of Henle",
    "cl_id": "CL:1001106",
    "parent": "kidney_tubule_epithelial_cell",
    "notes": "Resolved alongside TAL1/TAL2 in adult human kidney snRNA-seq + snATAC-seq; complements existing kidney_loop_of_henle_slc12a1 entity."
  },
  {
    "type": "cell_identity",
    "id": "kidney_dct2_connecting_tubule_cell",
    "action": "create",
    "title": "Distal Convoluted Tubule Type 2 (DCT2) and Connecting Tubule (CNT) Cells — Post-DCT1 Continuum to Principal Cell",
    "cl_id": "CL:0002305",
    "parent": "kidney_dct_slc12a3_wnk",
    "notes": "Monocle3 pseudotime places DCT1 -> DCT2 -> CNT -> PC as continuous distal-nephron differentiation; 24 enriched motifs along the axis (TFAP2B, ZBTB33, CREB3, E2F1, TFAP2A/C, EGR1, ZSCAN4, STAT1/3, KLF9, NR2F2, IRF1); TFAP2B motif/gene activity shared with TAL."
  },
  {
    "type": "cell_identity",
    "id": "kidney_parietal_epithelial_cell_bowman_vcam1",
    "action": "create",
    "title": "Parietal Epithelial Cell (PEC) of Bowman's Capsule — VCAM1+ by IHC (residual parietal epithelium)",
    "cl_id": "CL:0000653",
    "parent": "epithelial_cell",
    "notes": "Identified in adult human cortex snRNA-seq (PEC) with VCAM1 protein confirmation by IHC; capsular epithelial population, distinct from podocyte and PT; shares VCAM1 expression with PT_VCAM1 and residual AQP1+ distal-tubule VCAM1+ cells."
  },
  {
    "type": "feature",
    "id": "hnf4a_pt_lineage_master_regulator_chip_validated",
    "action": "create",
    "title": "HNF4A Proximal-Tubule Lineage Master Regulator (chromVAR motif + gene activity + expression; ChIP-qPCR at SLC34A1, SLC5A2, HNF4A)",
    "cl_id": null,
    "parent": null,
    "notes": "HNF4A activity is concordant across RNA, gene activity, and chromVAR motif accessibility in adult human PT; directly binds validated regions in RPTEC (cultured, caveat: dedifferentiation). HNF4A activity is markedly reduced in PT_VCAM1, marking the injured state."
  },
  {
    "type": "feature",
    "id": "rela_nfkb_vcam1_enhancer_ccan_pt_vcam1",
    "action": "create",
    "title": "RELA/NF-κB-Driven VCAM1 Enhancer (ChIP-qPCR peak ~60 kb from VCAM1 body, CCAN-linked to VCAM1 promoter)",
    "cl_id": null,
    "parent": null,
    "notes": "PT_VCAM1 shows high RELA/REL motif activity (chromVAR) with a Cicero CCAN (co-accessibility) linking an upstream RELA-bound open region to the VCAM1 promoter; GSEA supports NF-κB/MAPK/Wnt/branching-morphogenesis programs in this injured PT state."
  },
  {
    "type": "feature",
    "id": "pt_vcam1_disease_correspondence_failed_repair",
    "action": "create",
    "title": "PT_VCAM1 ↔ Mouse Failed-Repair PT Cell (FR-PTC) — IRI, Aging, and Advanced Diabetic Nephropathy Axis",
    "cl_id": null,
    "parent": null,
    "notes": "Expands 24h-7d post mouse IRI (BisqueRNA deconvolution); increases with age in controls; label transfer maps it to mouse FR-PTC (GSE139107); 2.6% in TCGA non-tumor kidney; significantly elevated in advanced human diabetic nephropathy (GSE142025)."
  },
  {
    "type": "feature",
    "id": "steroid_receptor_motif_activity_discordance_nr3c1_nr3c2",
    "action": "create",
    "title": "NR3C1 (Glucocorticoid R) vs NR3C2 (Mineralocorticoid R) Motif-Activity–Expression Discordance (positive vs negative coupling on near-identical motifs)",
    "cl_id": null,
    "parent": null,
    "notes": "chromVAR motif activity positively correlates with expression for NR3C1 and negatively for NR3C2, demonstrating motif-level resolution of paralog-specific steroid receptor programs in adult human kidney."
  },
  {
    "type": "feature",
    "id": "kir_ase_allele_specific_expression_kidney_snrna",
    "action": "create",
    "title": "Kidney Allele-Specific Expression (pseudo-bulk mRNA 84/401 genes; pre-mRNA 432/1430 genes) — 20.9–30.2% estimated allelic bias",
    "cl_id": null,
    "parent": null,
    "notes": "Higher ASE detection than prior bulk (4.6%) attributed to depth; PT-specific ASE genes include UGT1A8/10/A9 (mRNA-unique) and CLCNKB, SLC12A3 (known kidney ASE). Pre-mRNA (intronic reads) detects substantially more ASE than mature mRNA."
  },
  {
    "type": "assay",
    "id": "paired_snrna_snatac_label_transfer_harmony_kidney",
    "action": "create",
    "title": "Paired snRNA-seq + snATAC-seq Workflow with Harmony Integration, Seurat Label Transfer (97%), and Gene Activity Matrix (gene body + 2 kb upstream TSS)",
    "cl_id": null,
    "parent": null,
    "notes": "10x snRNA 5' v2 (custom pre-mRNA GTF, GRCh38) + 10x snATAC v1; Signac, chromVAR (JASPAR2018), Cicero, Monocle3, SCTransform, DoubletFinder; ~85% DAR-DHS overlap when filtered to ≥10% nuclei."
  },
  {
    "type": "feature",
    "id": "cicero_ccan_gex_decoupling_genehancer_overlap",
    "action": "create",
    "title": "Cicero CCAN Co-Accessibility — Poor Correlation with Gene Expression (r²=0.12) but High Overlap with GeneHancer 'Double Elite' Interactions",
    "cl_id": null,
    "parent": null,
    "notes": "Co-accessibility networks from snATAC-seq correlate weakly with DEG expression but are strongly enriched for curated regulatory interactions (score-dependent, p<2.2e-16), supporting CCAN as structural rather than quantitative regulatory annotation."
  }
]
```