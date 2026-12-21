# Hocker 2021 — Cardiac Cell-Type-Specific Gene Regulatory Programs and Disease Risk Association

**Source:** Hocker, J. D., et al. (2021). *Science Advances* 10.1126/sciadv.abf1444 · IF 11.7 · weight 9.2
**Portal:** http://catlas.org/humanheart

---

## 1. Study Design & Assay Architecture

This is a **paired single-nucleus ATAC-seq + snRNA-seq atlas of the healthy adult human heart**, resolving chamber-specific (atrial vs ventricular, LV vs RV vs LA vs RA) gene regulatory programs and linking them to cardiovascular GWAS heritability.

| Modality | Platform | Sampling | Yield | Per-nucleus QC |
|---|---|---|---|---|
| **snATAC-seq** | **sci-ATAC-seq** (combinatorial barcoding; 2000 nuclei/well × 96 wells → 20 nuclei/well into 768 wells; Tn5 60 min @37 °C; 2×80 bp PE) | 4 LV, 4 RV, 3 LA, 2 RA (4 donors, no known CVD) | **79,515 nuclei**; median 2,682 fragments/nucleus | ≥1,000 unique fragments; **TSS enrichment ≥7**; Scrublet via 2-component GMM |
| **snRNA-seq** | **10x Chromium 3′** (75k nuclei sorted → 12,000 loaded; R1 28 cycles, R2 91) | 2 LV, 2 RV, 2 LA, 1 RA | **35,936 nuclear transcriptomes**; median 2,184 UMIs / 1,286 genes | 500–4,000 genes/barcode; **mito >5% removed**; DoubletFinder |

**Critical design elements:**
- **Polyploidy handled:** 2–8n nuclei included because human cardiomyocyte nuclei are frequently polyploid — an assay-level requirement for CM recovery in the heart.
- **Two-round clustering:** SnapATAC/Nyström spectral embedding (35,000 training nuclei, 5-kbp bins, z>1.65, MNN batch correction, k-NNG k=50), Leiden modularity round-1 → **constant Potts model** (resolution-limit-free, preserves rare populations).
- **Harmony** per-donor regression; Seurat label transfer (FindTransferAnchors/TransferData; gene activity from promoter +2 kb).
- **93% annotation concordance** between snATAC and snRNA by integration.
- **Compositional variance** across donors/chambers is large — the paper's explicit rationale for single-cell over bulk ChIP.

---

## 2. Cell-Type Taxonomy (with distinguishing markers)

Twelve major snRNA clusters map onto **9 snATAC clusters**. Two snRNA identities are **not resolved by snATAC** (sparsity/conservative clustering): **endocardial cells** (submerged in the endothelial cluster) and **myofibroblasts** (submerged in smooth muscle).

| Cell type | Markers | snATAC resolution |
|---|---|---|
| **Atrial cardiomyocyte (aCM)** | NPPA, MYH6, KCNJ3, MYL7; MYH7 also expressed | resolved |
| **Ventricular cardiomyocyte (vCM)** | MYH7, HEY2, MYL2, **IRX4** (LV-biased ventricle-specific TF) | resolved |
| **Cardiac fibroblast** | DCN, LUM, TCF21 motif | resolved |
| **Endothelial cell** | VWF, EGFL7 | resolved |
| **Endocardial cell** | **NRG3, NPR3** | **unresolved** (within EC cluster) |
| **Smooth muscle cell / arterial SMC** | GJA4, TAGLN, ACTA2 | resolved |
| **Pericyte** | ACTA2/TAGLN-low relative to arterial SMC | resolved |
| **Myofibroblast** | **MYH10** | **unresolved** (within SMC cluster) |
| **Macrophage** | CD163, MS4A6A; **SPI1 exclusive** | resolved |
| **Lymphocyte** | IL7R, THEMIS | resolved |
| **Adipocyte** | ADIPOQ, CIDEA | resolved |
| **Nervous / Schwann-like** | NRXN3, GPM6B | resolved |

**Chamber-selective genes highlighted:** **KCNH2 (HERG)** expressed primarily in atrial and ventricular CM; **HAMP** — a putative cardiac gene (ion-homeostasis regulator) with an atrial-CM-higher distal DA cCRE; **IRX4** ventricle-specific/LV-biased.

---

## 3. The cCRE Atlas

- **287,415 consensus cCREs** (union MACS2 peaks, blacklist-filtered) across 9 clusters = **4.7% of the human genome**.
- **67%** overlap prior genome-wide cCRE annotation; captures **98.6% / 95.4%** of two prior bulk heart enhancer sets.
- **75% of cCREs are ≥2 kbp from annotated promoters** → overwhelmingly distal/regulatory.
- **19,447 cell-type-specific cCREs** (edgeR LRT, FC>1.2, FDR<0.01, BH).
- GREAT-GO: fibroblast-specific K1 → collagen fibril organization; ventricular-CM-specific K2 → myofibril organization.
- Coaccessibility **Cicero** (±250 kbp, 15,000 subsampled cells, >0.1 threshold); median linked distance **88.7 kbp**.
- 7,081 1:1 promoter–peak pairs for accessibility–expression correlation.

### Transcription-factor programs
- **231 cell-type-dependent TF motif signatures** (chromVAR, 870 motifs, Bonferroni P<1e-11; HOMER).
- **Cardiomyocyte:** MEF2A/B, NKX2.5, THR-β.
- **Cardiac fibroblast:** TCF21.
- **Macrophage:** SPI1/PU.1 (expression exclusive to macrophages).
- **GATA combinatorial codon-like usage:** endothelial = GATA2; fibroblast = GATA6; CM = GATA4+GATA6; **endocardial = GATA2+GATA4+GATA6** — similar motif enrichment, distinct per-type gene expression.

---

## 4. Chamber-Specific Regulatory Divergence

| Contrast | DA cCREs | Notes |
|---|---|---|
| Pooled atria vs ventricles | **16,451** (majority in CM) | ~88% distal |
| RA vs RV | **11,159** | |
| LA vs LV | **12,962** | |
| LA vs RA | **2,687** | **primarily cardiac fibroblasts** |
| **RV vs LV** | **101 only** | striking ventricle symmetry |

**DA thresholds:** edgeR GLM with **sex covariate**, |log2FC|>1, FDR<0.05; ≥50 nuclei/dataset and ≥300 nuclei/condition across CM, fibroblast, EC, SMC, macrophage.

- **Atrial-CM-higher DA cCREs** → **PITX2** (atrial development), **SCN5A**, **HAMP**.
- **Ventricular-CM-higher DA cCREs** → trabecula formation / ventricular muscle cell differentiation; multiple linked to **MYL2** promoter.
- **LA-higher fibroblast DA cCREs** → **FN1** (activated fibroblast state), **MMP2**, **FBLN2** — consistent with higher ECM content of LA fibroblasts (vs RA: heart development/growth/tube development).
- **Chamber TF motifs:** atrial CM = **TBX5** (strong in both RA/LA), GATA4, TGIF1; ventricular CM = **NFAT, ERRG, HAND1/2**, **NFAT5** top in LV, **TBX20** strongly RV; RA fibroblast = **FOX** motifs; LA fibroblast = **CUX1** homeobox.

---

## 5. Heart Failure (DCM) Enhancer Remodeling

Bulk H3K27ac ChIP from 18 idiopathic DCM vs 18 healthy LV donors, candidate enhancers defined as peaks ≥1 kb from TSS in ≥2 donors → 4,406 **increased** and 3,101 **decreased** enhancers in failing LV, intersected with the single-cell atlas.

- **45% of increased-activity enhancers accessible primarily in cardiac fibroblasts** (K2–4up) → ECM organization / connective tissue development; coaccessible with **LUM, DCN** promoters.
- **67% of decreased-activity enhancers accessible primarily in cardiomyocytes** (K1–3down) → heart contraction, cation transport; coaccessible with **IRX4** promoter.
- Increased-activity motifs → **AP4** (bHLH, fibroblast), **TEAD3**, **MYF6** (CM K1up).
- Decreased-activity motifs → **glucocorticoid response element** (nuclear receptor, CM), **CEBPA** (bZIP, fibroblast K4down).
- **Explicit caveat:** cell-type bias may partly reflect altered composition in failing hearts rather than pure enhancer remodeling.

---

## 6. Disease-Variant Heritability Enrichment (cell-type-stratified LDSC)

| Trait | Enriched cell type | Z | FDR |
|---|---|---|---|
| **Atrial fibrillation** | atrial CM | 5.61 | 1.9×10⁻⁶ |
| **Atrial fibrillation** | ventricular CM | 6.80 | 2.8×10⁻⁹ |
| **Varicose vein** | endothelial | 4.36 | 3.9×10⁻⁴ |
| **Coronary artery disease** | cardiac fibroblast | 3.29 | 1.7×10⁻² |

- These signals were **not significant in pseudo-bulk heart** chromatin — i.e., cell-type stratifying is what reveals them.
- **No enrichment of heart failure variants** in any cardiac cell type (power-limited — too few HF loci).
- Varicose-vein enrichment replicated in **noncardiac endothelial** cells; other traits not enriched in noncardiac tissues or human lung.
- **Bayesian fine mapping** over 111 AF loci → 6,014 credible variants → 216 PPA>0.1 → **38 AF variants with PPA>10%** in cardiomyocyte cCREs, including known **HCN4** and **SCN10A/SCN5A** loci.

---

## 7. Mechanistic Validation — KCNH2 Intronic Enhancer & AF

A cCRE in the **second intron of KCNH2**, coaccessible with the KCNH2 promoter, harbors **rs7789146** and **rs7789585** with **combined PPA = 28%**.

- H3K27ac at this cCRE rises during **hPSC-cardiomyocyte differentiation**, matching KCNH2 expression (validated functional enhancer).
- Overlaps VISTA element **hs2192**, which drives LacZ in **mouse embryonic heart**.
- **Luciferase (D15 hPSC-CM):** risk allele **G/G → significantly weaker enhancer activity** vs non-risk A/A (P<0.001).
- **CRISPR-Cas9 deletion** of the cCRE → dose-dependent ↓KCNH2 (het and hom clones, D25 hPSC-CMs; RT-qPCR normalized to TBP).
- **Patch clamp (current clamp, 1 Hz, 35 °C):** cCRE-deleted hPSC-CMs show **significantly prolonged APD90** — a KCNH2 loss-of-function / LQT-like repolarization phenotype, mechanistically linking this AF variant to atrial repolarization abnormality.
- **hPSC line:** H9-hTnnTZ-pGZ-D2; Wnt-modulated monolayer (CHIR99021 d0–1, IWP2 d3–5; beating ~d7–8; Miltenyi PSC-CM isolation); pGL4.23 luc2/minP + TK:Renilla.

---

## 8. Limitations (as stated)

- Chamber-specific detection power limited by sample number/nuclei input.
- Bulk H3K27ac HF data cannot separate enhancer remodeling from compositional shifts.
- snATAC under-resolves **endocardial cells** and **myofibroblasts**.
- HF GWAS loci too few for heritability enrichment.
- Motif P-values in figures uncorrected for multiple testing (hypergeometric).
- No sample-size pre-determination, randomization, or blinding; annotation post hoc.
- No enrichment of HF variants; cell-type bias in HF enhancers is a composition confounder.

---

## 9. KB Mapping Notes

- Existing cardiac cell_identity entries for **atrial_cardiomyocyte**, **ventricular_cardiomyocyte** (+ vCM1–vCM5 states), **cardiac_activated_fibroblast_fb4_postn**, **san_pacemaker_cell_hcn1_tbx3**, **av_node_pacemaker_cell_kcnk13**, **av_bundle_his_cell_gja5_kcnd2**, **cardiac_purkinje_fiber_cell_gja5_irx3**, **cardiac_glial_nc2_nfg_nxn_plp1**, **cardiac_epicardial_plasma_b_iga_igg**, **cardiac_mesothelial_epicardial_immune_barrier** derive largely from **Litviňuková 2020 / Kanemaru 2023**; Hocker adds a **chamber-stratified chromatin regulatory layer** rather than new cell types.
- New **cell_identity** items warranted here: the **endocardial cell (NRG3+ NPR3+)** — unresolved in snATAC, explicitly marker-defined — and the **myofibroblast (MYH10+)** mesenchymal subtype, plus a **cardiac pericyte (ACTA2/TAGLN-low vs arterial SMC)** distinction.
- New **feature** items: chamber DA cCRE landscape (16,451 atrial–ventricular; 101 RV–LV asymmetry), GATA combinatorial code, TF motif dictionary (231 signatures), cell-type-stratified LDSC GWAS enrichment framework, the **KCNH2 intronic AF enhancer (rs7789146/rs7789585)**, and the HF enhancer compositional-shift caveat.
- New **context** item: the heart snATAC/snRNA atlas itself (4 donors, 79,515 + 35,936 nuclei, catlas.org/humanheart).
- New **assay** items: sci-ATAC-seq combinatorial barcoding with polyploid-nucleus tolerance; constant-Potts-model Leiden for rare-population preservation; hPSC-CM enhancer reporter + CRISPR-RNP deletion + patch-clamp validation pipeline.

```json entity-manifest
[
  {
    "type": "context",
    "id": "human_heart_sci_atac_snrna_hocker2021",
    "action": "create",
    "title": "Adult Human Heart Chamber-Stratified sci-ATAC-seq + snRNA-seq Atlas (Hocker 2021; 79,515 nuclei snATAC + 35,936 snRNA, 4 hearts, LV/RV/LA/RA)",
    "cl_id": null,
    "parent": null,
    "notes": "4 non-failing adult human hearts; snATAC n=4 LV/4 RV/3 LA/2 RA, snRNA n=2 LV/2 RV/2 LA/1 RA; 287,415 consensus cCREs covering 4.7% of genome; portal catlas.org/humanheart. Parentless context — distinct from litvinukova2020 (whole-heart taxonomy, no chromatin) and kanemaru2023 (spatial niches)."
  },
  {
    "type": "assay",
    "id": "sci_atac_seq_polyploid_nucleus_workflow",
    "action": "create",
    "title": "sci-ATAC-seq Combinatorial Barcoding for Human Heart Nuclei (2000 nuclei/well → 20/well into 768 wells; 2–8n polyploid nuclei retained; TSS≥7, ≥1000 fragments)",
    "cl_id": null,
    "parent": null,
    "notes": "Tn5 tagmentation 60 min @37C, 2x80 bp PE NextSeq 500; polyploid inclusion is required for human cardiomyocyte nuclear recovery. Clustering: SnapATAC/Nystrom, 5-kbp bins, MNN batch correction, Leiden -> constant Potts model. Distinct from generic scatac_seq assay."
  },
  {
    "type": "assay",
    "id": "cell_type_stratified_ldsc_gwas_enrichment",
    "action": "create",
    "title": "Cell-Type-Stratified LD Score Regression + Bayesian Fine Mapping (cCRE-level heritability enrichment; 6014 credible variants → 38 AF variants in CM cCREs)",
    "cl_id": null,
    "parent": null,
    "notes": "Reveals AF (atrial Z=5.61, ventricular Z=6.80), varicose vein (endothelial Z=4.36) and CAD (fibroblast Z=3.29) enrichment invisible in pseudo-bulk heart; no HF enrichment (locus-count limited). Related to ad_pd_gwas_non_coding_variant_tier_framework but distinct method (LDSC vs Corces tiering)."
  },
  {
    "type": "assay",
    "id": "hpsc_cardiomyocyte_enhancer_reporter_crispr_validation",
    "action": "create",
    "title": "hPSC-CM Enhancer Validation Pipeline (H9-hTnnTZ-pGZ-D2, Wnt-modulated differentiation CHIR99021/IWP2; pGL4.23 luciferase; paired CRISPR-RNP deletion; patch-clamp APD90)",
    "cl_id": null,
    "parent": null,
    "notes": "D15 CMs for reporter, D25 for CRISPR deletion; RT-qPCR normalized to TBP; current-clamp 1 Hz 35C pacing. Used to validate the KCNH2 intronic AF enhancer."
  },
  {
    "type": "cell_identity",
    "id": "cardiac_endocardial_cell_nrg3_npr3",
    "action": "create",
    "title": "Cardiac Endocardial Cell (NRG3+ NPR3+; GATA2+GATA4+GATA6 combinatorial; unresolved within snATAC endothelial cluster)",
    "cl_id": "CL:0008040",
    "parent": "endothelial_cell",
    "notes": "snRNA-seq-only resolution in Hocker 2021; marker pair NRG3/NPR3 distinguishes endocardium from VWF+/EGFL7+ vascular endothelium; unique GATA2+GATA4+GATA6 co-usage vs EC (GATA2 only)."
  },
  {
    "type": "cell_identity",
    "id": "cardiac_myofibroblast_myh10_mesenchymal",
    "action": "create",
    "title": "Cardiac Myofibroblast (MYH10+ embryonic-actin mesenchymal subtype; unresolved within snATAC smooth muscle cluster)",
    "cl_id": "CL:0000186",
    "parent": "fibroblast",
    "notes": "Distinct from cardiac_activated_fibroblast_fb4_postn (POSTN/TNC activated axis from Kanemaru) by MYH10 marker and snATAC non-resolution in Hocker 2021; composition of HF increased-activity enhancers (45% fibroblast-accessible)."
  },
  {
    "type": "cell_identity",
    "id": "cardiac_pericyte_acta2_tagln_low",
    "action": "create",
    "title": "Cardiac Pericyte (ACTA2/TAGLN-low mesenchymal cluster, separated from ACTA2-high arterial smooth muscle; GJA4 context)",
    "cl_id": "CL:0000669",
    "parent": "pericyte",
    "notes": "Discriminated from arterial SMC by preferential ACTA2/TAGLN expression pattern (Table S4 of Hocker 2021); provides the reference comparator against which 'pericyte-like' cardiac states should be judged."
  },
  {
    "type": "feature",
    "id": "chamber_da_ccre_asymmetry_atrial_ventricular",
    "action": "create",
    "title": "Chamber Differential-Accessibility cCRE Landscape (16,451 atrial-vs-ventricular; 12,962 LA/LV; 11,159 RA/RV; 2,687 LA/RA fibroblast-biased; only 101 RV-vs-LV)",
    "cl_id": null,
    "parent": null,
    "notes": "~88% distal; median Cicero-linked distance 88.7 kbp. Atrial-CM-higher cCREs link PITX2, SCN5A, HAMP; ventricular-CM-higher link MYL2; LA fibroblast DA cCREs link FN1, MMP2, FBLN2. Shows ventricle regulatory symmetry vs left-right atrial fibroblast divergence."
  },
  {
    "type": "feature",
    "id": "gata_combinatorial_code_cardiac_chambers",
    "action": "create",
    "title": "GATA Combinatorial Motif Code (EC=GATA2; fibroblast=GATA6; cardiomyocyte=GATA4+GATA6; endocardial=GATA2+GATA4+GATA6)",
    "cl_id": null,
    "parent": null,
    "notes": "Similar motif enrichment across types despite distinct per-type gene expression; a regulatory-paralog combinatorial code rather than a simple binary on/off."
  },
  {
    "type": "feature",
    "id": "cardiac_cell_type_tf_motif_dictionary_231",
    "action": "create",
    "title": "Cardiac Cell-Type TF Motif Dictionary (231 chromVAR signatures; CM=MEF2A/B, NKX2.5, THR-beta; fibroblast=TCF21; macrophage=SPI1 exclusive; atrial TBX5, ventricular NFAT/ERRG/HAND1-2/TBX20)",
    "cl_id": null,
    "parent": null,
    "notes": "chromVAR 870 motifs, Bonferroni P<1e-11, HOMER. Chamber motifs: LV=NFAT5 top, RV=TBX20 strongly enriched, RA fibroblast=FOX, LA fibroblast=CUX1. Note paper caveat: figure motif P-values uncorrected."
  },
  {
    "type": "feature",
    "id": "kcnh2_intronic_af_enhancer_rs7789146",
    "action": "create",
    "title": "KCNH2 Second-Intron AF Enhancer (rs7789146/rs7789585, combined PPA 28%; hs2192/VISTA LacZ mouse heart; risk G/G weaker luciferase; CRISPR deletion -> decreased KCNH2 + prolonged APD90)",
    "cl_id": null,
    "parent": null,
    "notes": "Mechanistic AF variant-to-function axis: coaccessible KCNH2 promoter cCRE, H3K27ac rises during hPSC-CM differentiation, conserved hs2192 element, loss-of-function repolarization phenotype in edited hPSC-CMs. The study's flagship variant validation."
  },
  {
    "type": "feature",
    "id": "dcm_hf_enhancer_remodeling_compositional_caveat",
    "action": "create",
    "title": "DCM/Failing-LV Enhancer Remodeling (4,406 increased / 3,101 decreased H3K27ac enhancers; 45% increased = fibroblast-accessible, 67% decreased = CM-accessible) + Compositional-Shift Caveat",
    "cl_id": null,
    "parent": null,
    "notes": "Increased-activity motifs AP4/TEAD3/MYF6; decreased GcRE/CEBPA. Bounding caveat: cell-type bias may reflect altered cell composition in failing hearts, not pure enhancer remodeling — a transferable analytic pitfall for bulk-against-single-cell intersection designs."
  },
  {
    "type": "feature",
    "id": "classic_potts_model_rare_population_preservation",
    "action": "create",
    "title": "Constant-Potts-Model Leiden for Resolution-Limit-Free Rare Population Recovery (round-2 clustering; preserves rare cardiac clusters over modularity Leiden)",
    "cl_id": null,
    "parent": null,
    "notes": "Two-round clustering strategy: modularity Leiden then constant Potts model. Directly addresses the resolution limit that suppresses rare populations in standard Leiden/louvain clustering of scATAC data."
  },
  {
    "type": "cell_identity",
    "id": "atrial_cardiomyocyte",
    "action": "update",
    "title": "Atrial Cardiomyocyte (NPPA+ MYH6+ KCNJ3+ MYL7+; atrial-CM-higher distal cCREs at PITX2/SCN5A/HAMP; TBX5 motif)",
    "cl_id": "CL:0000746",
    "parent": "cardiomyocyte",
    "notes": "Add Hocker 2021 chamber-regulatory layer: atrial-cardiomyocyte-higher DA cCREs (pooled atria vs ventricles 16,451), PITX2/SCN5A/HAMP coaccessibility, TBX5+GATA4+TGIF1 motifs, AF heritability enrichment (Z=5.61, FDR 1.9e-6), and KCNH2 expression/repolarization relevance."
  },
  {
    "type": "cell_identity",
    "id": "ventricular_cardiomyocyte",
    "action": "update",
    "title": "Ventricular Cardiomyocyte (MYH7+ HEY2+ MYL2+ IRX4+; ventricle-specific MYL2/IRX4 DA cCREs; NFAT/ERRG/HAND1-2 motifs; NFAT5 LV-top, TBX20 RV)",
    "cl_id": "CL:0000746",
    "parent": "cardiomyocyte",
    "notes": "Add Hocker 2021 regulatory layer: ventricular-CM-higher DA cCREs linked to MYL2 promoter and trabecula/differentiation GO; IRX4 ventricle-specific/LV-biased TF; only 101 RV-vs-LV DA cCREs (near-symmetric ventricles); AF heritability enrichment Z=6.80."
  },
  {
    "type": "assay",
    "id": "snrna_seq",
    "action": "update",
    "title": "Single-nucleus RNA-seq (snRNA-seq) — 10x Chromium 3' for human heart nuclei (35,936 nuclei; 2,184 UMIs / 1,286 genes median; mito>5% removed; Harmony donor regression)",
    "cl_id": null,
    "parent": null,
    "notes": "Adds Hocker 2021 cardiac snRNA workflow specifics: 75,000 nuclei sorted -> 12,000 loaded, R1 28 cycles / R2 91, Cell Ranger v3.0.2 GRCh38, Seurat v3.1.4, 500-4000 genes/barcode, DoubletFinder, 93% annotation concordance with paired snATAC-seq."
  }
]
```