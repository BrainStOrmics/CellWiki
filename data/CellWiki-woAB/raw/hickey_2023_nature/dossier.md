# Dossier: Hickey et al. 2023 — Organization of the Human Intestine at Single-Cell Resolution

## 1. Study Scope & Cohort
- **Context**: Healthy adult human intestine, spanning **8 anatomical regions** (duodenum, proximal jejunum, mid-jejunum, ileum; ascending, transverse, descending, sigmoid colon).
- **Donors**: n=9 (24–78 yr; 6 male, 3 female; 7 European ancestry, 2 African American). All adult; **no paediatric data**. No GI disease history.
- **Registration**: HuBMAP **Common Coordinate Framework** via surgical landmarks (5 cm / ~20 g per site).
- **Caveats**: typically one sample per region per patient; CODEX limited to 54 markers (misses rare cell types); underpowered for sex differences.

## 2. Assays
- **CODEX multiplexed imaging** (54-antibody panel, 2.7 M cells, 64 sections) — cell labels transferred across donors by **STELLAR** (geometric deep learning), validated against hand-annotated markers.
- **10x Multiome** (paired snRNA + snATAC; 6 donors) + separate snRNA/snATAC (3 donors). snRNA processed with Seurat, DoubletFinder, **DecontX** ambient correction, Harmony; snATAC with Cell Ranger ATAC + ArchR (TSS ≥5, IterativeLSI, 15,000 varFeatures).
- **Molecular Cartography** spatial transcriptomics: validated **9/58 L–R predictions (15.3%, P<0.002)**.
- **MaxFuse** CODEX + snRNA integration (92.1% matching accuracy; shared-feature cell types only).

## 3. Cell Taxonomy
- **25 CODEX-defined cell types** across compartments; snRNA-resolved **10 immune, 16 stromal, 16 epithelial**.
- **Stromal (16)**: interstitial cells of Cajal (KIT, ANO1), glia (SOX10, CDH19, PLP1), neurons (SYP, SYT1, RBFOX1), pericytes (NOTCH3, MCAM, RGS5), adipocytes (PLIN1, LPL), 3 endothelial clusters (incl. lymphatic), smooth muscle/myofibroblasts (MYH11, ACTA2, DES^high), **8 fibroblast subtypes**.
  - **Fibroblast subtypes**: S1 ADAMDEC1^high; S2 WNT5B/BMP-signalling (villus); S3 KCNN3^high; **crypt fibroblasts RSPO3^high / GREM1^high** (WNT agonist + BMP antagonist).
- **Immune (10)**: CD8+ T, CD4+ T, B (PAX5), plasma, DC, M1 macrophage, M2 macrophage, neutrophil, mast (GATA2), NK, ILC.
- **Epithelial (16)**: absorptive continuum (stem > TA2 > TA1 > immature enterocyte > enterocyte; arbitrary boundaries), goblet, tuft (POU2F3), EEC, Paneth (SI only), BEST4+ enterocytes (all 8 regions), CD66+ enterocytes (colon-enriched), CD57+ enterocytes (duodenum-only, rare), MUC6+ (Brunner's glands), MUC5B+/CELA3B/CPB1 exocrine-like (duodenum, single sample).
- **Enteroendocrine subtypes**: D (SST), I (CCK), K (GIP), Mo (MLN), S (SCT), L (GCG/PYY; **INSL5+ colon-biased**), enterochromaffin (TPH1), Un1/Un2. **INSL5 → RXFP4** on colonic enterochromaffin.
- **BEST4+ enterocyte**: BEST4, OTOP2 — pan-intestinal, pH-sensing.

## 4. Regional Composition (SB → Colon)
- Stroma: ↓EC, ↑smooth muscle (holds within muscularis externa → not sampling artifact); smooth-muscle neighbourhood is the **only** stromal neighbourhood increasing SB→colon.
- Immune: ↓CD8+ T, ↑DC, ↑B cells; plasma-cell-enriched neighbourhood expands.
- Epithelium: ↓enterocytes, ↑goblet, ↑CD66+ enterocytes, Paneth absent; CD57+ duodenum-only; goblet-cell frequency higher in colon (candidate driver: **FOX-motif accessibility, higher TF deviation scores in colon stem cells**).

## 5. Spatial Niches & Neighbourhoods
- **Same-cell density** (spatial restriction): plasma cells highest (~0.2) > CD8+ T (~0.37) > M1 macrophage (~0.39); M2 diffuse (~0.5).
- **18–20 multicellular neighbourhoods**: 8 stromal, epithelial, immune.
- **CD8+ T Cell-Enriched IEL neighbourhood**: ~30% in SB → ~3% in colon.
- **Plasma-Cell-Enriched neighbourhood**: plasma + CD4 T + DC + macrophages; lamina propria; expands in colon.
- **Follicles**: Inner Follicle (germinal-centre-like; B-cell dense; only 11/64 sections with mature follicles/Peyer's patch) vs Outer Follicle (CD4+ T cell; ubiquitous). Inner-follicle DEGs enriched for **B-cell receptor signalling, T-cell polarity, self-antigen tolerance**.
- **Paneth microenvironment**: concentric-radius enrichment of neuroendocrine, ICC, CD4/CD8 T; DEFA5+ colocalized with CD8/CD4 T in crypt.
- **Adaptive-Immune-Enriched community**: ileum > colon; crypt-base; linked to Paneth neighbourhood and muscularis mucosa.
- **Neuroendocrine-Enriched neighbourhood**: colon-specific (only resolved on per-region analysis).
- **Neutrophil-Enriched neighbourhood**: throughout, ↑colon; vasculature/innate-immune-associated.
- **Community zonation hierarchy** (lumen-ward): Smooth Muscle → Stromal → Adaptive-Immune (crypt base) → Plasma-Cell-Enriched (mid-mucosa) → Secretory Epithelial → Mature/CD66+ Epithelial. Mucosa-only context intersects Plasma-Cell, Secretory, TA-zone.

## 6. Ligand–Receptor / Interaction Predictions
- **48 L–R pairs (41 cell–cell)** enriched colon vs small bowel.
- **SEMA4D (plasma cells) → MET (TA2)** upregulated in colon; Molecular Cartography colocalization (CLQ=1.57); RAS/MAPK + plexin upregulation in colon TA2 (validated).
- 9 additional plasma-cell L–R validated colocalized in colon.
- **FN1 (myofibroblasts) → PLAUR (enterocytes)** nominated.

## 7. Regulatory TFs
- 61 TFs with expression–motif r>0.5 (48/61 reproduced in separate snRNA+snATAC cohort via CCA); 67 TFs along absorptive trajectory.
- **Stem**: ASCL2 (master), NFIX, NFIC, HNF1B, SOX9; early genes RGMB, SOX9, SMOC2, LGR5.
- **Tuft**: POU2F3 + RUNX1/2 (motif-flank accessibility ↑).
- **Goblet**: KLF4, ATOH1 (footprint confirmed), FOXA3; KLF4 also in colon enterocytes (colon-specific).
- **Enteroendocrine/EC**: RFX2, RFX3, RFX6.
- **Immune**: GATA2 (mast), PAX5 (B). **Stromal**: EBF1 (pericyte), PPARG (adipocyte), SOX10 (glia), HAND1/HOXD11/MEIS1 (ICC).
- **Late-differentiation**: HNF4 and JUN/FOS motifs enriched in late-accessible peaks.

## 8. Differentiation & Disease Heritability
- **Absorptive trajectory** (per region): stem > TA2 > TA1 > immature enterocyte > enterocyte.
- Region-specific genes: SI-differentiated MTTP, APOA4, APOC3, MME; undifferentiated colon GPX2; ileum PLB1, CUBN; differentiated colon SCNN1B, SLC26A3, CLCA4; duodenum TMPRSS15 (3 correlated regulatory peaks).
- **ETV6**: higher in colon; increases with differentiation in colon (opposite to SI); decreased in CRC; colon-specific distal + 3 intronic regulatory elements (peak corr ≥0.4).
- **LDSC heritability**: Crohn's + coeliac enriched in T-cell marker peaks; **BMI most significant in enteroendocrine cells**; control trait (dental caries) null.

## 9. Clinical/Metadata Associations
- **M1 macrophages vs BMI**: Pearson r=0.86; mucosa-restricted; overweight ~5×, obese ~8× vs normal. Caveat: subclinical disease possible.
- **Hypertension history**: ↓EC (25%→20%), ↓CD8 T (42%→25%), reduced IEL neighbourhood (suggested impairment of intraepithelial CD8 survival).
- **Donor age anomaly**: youngest (24 yr) NK/T cells clustered separately in snRNA.

## 10. Notable Caveats & Technical Points
- 3× median droplet-count rule to limit ambient RNA; DecontX; DoubletFinder.
- Doublet caveat: multi-lineage marker clusters re-clustered; persistent immune markers vs stroma → removed.
- L–R + CODEX integration performed on **initial subset (B001/B004/B005/B006)** with non-identical QC (no 3× rule, pK=0.09, scTransform not used for epithelial subclustering); not re-run on full dataset because Molecular Cartography validation followed.
- Two peak clusters without characteristic patterns excluded from trajectories.

```json entity-manifest
[
  {"type": "context", "id": "hickey2023_human_intestine_singlecell_atlas", "action": "create", "title": "Human Intestine Single-Cell Atlas (Hickey 2023; 8 regions, 9 donors, CODEX 2.7M cells + 10x multiome + Molecular Cartography)", "cl_id": null, "parent": null, "notes": "Primary context for this paper. 8 GI regions (duodenum→sigmoid), 9 adult donors, HuBMAP CCF registration; CODEX 54-antibody, 10x multiome (6 donors), separate snRNA/snATAC (3 donors), Molecular Cartography spatial validation. Per-region/per-donor composition and interactions."},
  {"type": "cell_identity", "id": "colon_best4_enterocyte_otop2_otop3_ca7", "action": "update", "title": "BEST4+ OTOP2+ OTOP3+ CA7+ Enterocyte (pH-sensing / bicarbonate-balance absorptive subset)", "cl_id": "CL:0000584", "parent": "intestinal_enterocyte", "notes": "Existing canonical BEST4+ enterocyte present in all 8 intestinal regions in Hickey 2023; marker set BEST4, OTOP2 (paper) consistent with existing KB."},
  {"type": "cell_identity", "id": "intestinal_goblet_cell", "action": "update", "title": "Intestinal Goblet Cell", "cl_id": "CL:0000160", "parent": "epithelial_cell", "notes": "Hickey 2023 adds immature goblet (KLK1, RETNLB, CLCA1) vs mature goblet (MUC2, TFF1, SYTL2); goblet-cell frequency higher in colon; FOX-motif accessibility elevated in colon stem cells as candidate driver; KLF4/ATOH1/FOXA3 motif-validated TFs."},
  {"type": "cell_identity", "id": "intestinal_enteroendocrine_cell", "action": "update", "title": "Intestinal Enteroendocrine Cell (EEC)", "cl_id": "CL:0000164", "parent": "epithelial_cell", "notes": "Hickey 2023 resolved EEC subtypes (D/SST, I/CCK, K/GIP, Mo/MLN, S/SCT, L/GCG-PYY incl. INSL5+ colon-biased, enterochromaffin TPH1, Un1/Un2); TFs RFX2/RFX3/RFX6; BMI heritability most enriched in EEC."},
  {"type": "cell_identity", "id": "intestinal_tuft_cell", "action": "update", "title": "Intestinal Tuft Cell", "cl_id": "CL:0002204", "parent": "epithelial_cell", "notes": "Hickey 2023 markers SH2D6, TRPM5, BMX, LRMP, HCK; POU2F3 TF motif (with increased flanking accessibility) + RUNX1/2; present across all 8 regions."},
  {"type": "cell_identity", "id": "intestinal_paneth_cell", "action": "update", "title": "Intestinal Paneth Cell", "cl_id": "CL:0000150", "parent": "epithelial_cell", "notes": "Small-intestine-only in Hickey 2023 (LYZ, DEFA5); concentric-radius microenvironment enriched for neuroendocrine, ICC, CD4/CD8 T; Paneth neighbourhood linked to Adaptive-Immune-Enriched community at crypt base."},
  {"type": "cell_identity", "id": "intestinal_stem_cell_lgr5", "action": "update", "title": "Intestinal Stem Cell (Lgr5+)", "cl_id": "CL:0002250", "parent": "epithelial_cell", "notes": "Hickey 2023 TFs: ASCL2 master, NFIX/NFIC, HNF1B, SOX9; early genes RGMB, SOX9, SMOC2, LGR5; FOX-motif accessibility elevated in colon vs SB stem cells."},
  {"type": "cell_identity", "id": "colon_fibroblast_rspo3_isc_niche_wnt2b", "action": "update", "title": "RSPO3+ WNT2B+ Crypt-Niche Fibroblast (ISC support via RSPO3-LGR5; immune-recruiting chemokines)", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "Hickey 2023 confirms crypt fibroblast subset RSPO3^high + GREM1^high (WNT agonist + BMP antagonist); one of 8 stromal fibroblast subtypes; S1 (ADAMDEC1-hi), S2 (WNT5B/BMP), S3 (KCNN3-hi) also resolved."},
  {"type": "feature", "id": "hickey2023_intestine_community_zonation_hierarchy", "action": "create", "title": "Intestinal Community Zonation Hierarchy (Smooth Muscle → Stromal → Adaptive-Immune → Plasma-Cell → Secretory Epithelial → Mature/CD66+ Epithelial)", "cl_id": null, "parent": null, "notes": "Hickey 2023 mucosal zonation: crypt-base Adaptive-Immune ↔ Paneth; mid-mucosa Plasma-Cell-Enriched; luminal Mature/CD66+ Epithelial. No significant Adaptive-Immune–Mature Epithelial adjacency. Mucosa-only context intersects Plasma-Cell, Secretory, TA-zone neighbourhoods."},
  {"type": "feature", "id": "hickey2023_plasma_cell_iel_neighbourhood_axis", "action": "create", "title": "Plasma-Cell-Enriched vs CD8+ IEL-Neighbourhood Axis (SB→Colon Regional Switch; ~30% → ~3% IEL)", "cl_id": null, "parent": null, "notes": "Plasma-cell-enriched neighbourhood (plasma+CD4T+DC+macrophages) expands in colon; CD8+ T-Cell-Enriched IEL neighbourhood drops from ~30% in SB to ~3% in colon. Same-cell density: plasma cells ~0.2, CD8+ T ~0.37, M1 ~0.39, M2 diffuse (~0.5)."},
  {"type": "feature", "id": "hickey2023_inner_outer_follicle_structure", "action": "create", "title": "Human Intestinal Inner Follicle (GC-like) vs Outer Follicle (CD4+ T cell) Architecture", "cl_id": null, "parent": null, "notes": "Inner Follicle = B-cell dense germinal centre-like; present only in 11/64 sections with mature lymphoid follicles/Peyer's patch. Outer Follicle = CD4+ T cell-enriched, ubiquitous across intestine. Inner-follicle DEGs enriched for B-cell receptor signalling, T-cell polarity, self-antigen tolerance. MaxFuse CODEX+snRNA integ (92.1% accuracy) used to derive these DEGs."},
  {"type": "feature", "id": "hickey2023_sema4d_met_plasma_ta2_axis", "action": "create", "title": "SEMA4D (plasma cell) → MET (TA2) Colonic Interaction (RAS/MAPK; Molecular Cartography-Validated CLQ=1.57)", "cl_id": null, "parent": null, "notes": "L–R enriched in colon vs SB; validated via Molecular Cartography colocalization; plexin upregulation in colon TA2. Part of 48 L–R / 41 cell-cell pairs enriched in colon; 9/58 validated overall (15.3%, P<0.002). Companion FN1→PLAUR (myofibroblast→enterocyte) nominated."},
  {"type": "feature", "id": "hickey2023_insl5_rxfp4_colon_enterochromaffin_axis", "action": "create", "title": "INSL5 (colon-biased L EEC) → RXFP4 (colonic enterochromaffin) Paracrine Axis", "cl_id": null, "parent": null, "notes": "INSL5+ L enteroendocrine subsets are colon-biased and signal via RXFP4 on colonic enterochromaffin (and less on I cells)."},
  {"type": "feature", "id": "hickey2023_m1_macrophage_bmi_correlation_mucosa", "action": "create", "title": "M1 Macrophage–BMI Correlation (Pearson r=0.86; Overweight ~5×, Obese ~8× vs Normal; Mucosa-Restricted)", "cl_id": null, "parent": null, "notes": "Strongest clinical-metadata association in Hickey 2023. Caveat: donors had no GI disease history — possible early subclinical disease. Also hypertension history → ↓EC (25%→20%), ↓CD8+ T (42%→25%), reduced IEL neighbourhood."},
  {"type": "feature", "id": "hickey2023_etv6_colon_differentiation_crc_risk", "action": "create", "title": "ETV6 Colon-Enriched Regulatory Gene (Opposite Differentiation Direction to SI; Decreased in CRC; Colon-Specific Distal + 3 Intronic Regulatory Elements)", "cl_id": null, "parent": null, "notes": "ETV6 increases with differentiation in colon but decreases in small intestine; reduced in colorectal cancer; genetic variation may confer CRC susceptibility. Peak-to-gene links at corr ≥0.4 (ETV6) and ≥0.55 (TMPRSS15)."},
  {"type": "assay", "id": "hickey2023_stellar_codex_cell_transfer", "action": "create", "title": "STELLAR — Geometric Deep-Learning CODEX Cell Label Transfer Across Donors (Trained on B004–B006)", "cl_id": null, "parent": null, "notes": "Used in Hickey 2023 to transfer CODEX cell-type labels across donors for 54-antibody panel (2.7M cells, 64 sections); validated vs hand-annotated marker profiles. Feeds MaxFuse CODEX+snRNA integration (92.1% match accuracy)."},
  {"type": "assay", "id": "maxfuse_codex_snrna_integration", "action": "create", "title": "MaxFuse — Cross-Modality CODEX + snRNA-seq Integration (92.1% Matching Accuracy; RNA Transfer to CODEX Cells)", "cl_id": null, "parent": null, "notes": "Hickey 2023: MaxFuse on shared-feature cell types (B, T, monocyte, macrophage, plasma, goblet, endothelial, enteroendocrine, smooth muscle, stromal); >90% matching accuracy in colon and small bowel; RNA profile transferred to CODEX cells for neighbourhood DEG analysis (FindAllMarkers, adj P<0.05, PANTHER GO)."}
]
```