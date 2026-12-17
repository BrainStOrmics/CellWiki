# Dossier: Andrews et al. (2022) — Paired Single-Cell, Single-Nucleus, and Spatial RNA-Seq of the Human Liver (Cholangiocyte and Mesenchymal Heterogeneity)

## 1. Study Design and Data Architecture

Andrews et al. (2022, *Hepatology Communications*) generated a **paired single-cell / single-nucleus transcriptomic atlas of neurologically normal, transplantable human donor liver** (caudate lobe), combining:

- **scRNA-seq**: 10x Chromium 3′ (v2/v3, Cell Ranger 3.01, GRCh38) → **29,432 single cells**
- **snRNA-seq**: 10x nuclei (GRCh38 + intronic sequences) → **43,863 nuclei**
- **73,295 cells/nuclei total, 4 donors**; three nuclear lysis detergents tested (Nonidet P40 [NST], Tween-20 [TST], CHAPS [CST]) — detergent had minimal impact on cluster structure.
- **Integration**: per-dataset scaling followed by **Harmony** (necessary because native scRNA and snRNA co-clustering fails).
- **Spatial validation**: **10x Visium** on healthy liver cryosection (16 µm spots, 167.4M reads) plus **Human Protein Atlas IHC** for marker validation.

### Method-comparison ground rules (cross-technology utility)

| Axis | snRNA-seq advantage | scRNA-seq advantage |
|---|---|---|
| Cell recovery | Cholangiocytes, mesenchymal cells (≥50% more); novel subtypes (small cholangiocytes, bipotent progenitor, fibroblasts, VSMCs, fibrogenic VSMC) | Immune cells; notably lymphocytes (5.2% vs 1.8%), NK, B cells (0.5% vs 0.2%) |
| Transcript detection | More genes/nucleus; genes >37 kb; more ambient RNA (SoupX-filtered) | Genes <15 kb; dissociation-sensitive inflammatory markers (LYZ, S100A8/S100A9); TCR/BCR transcripts |
| Stress artifacts | Less dissociation stress | Interzonal hepatocyte signature discordant (snRNA-up genes down in scRNA) |
| Tissue requirement | Compatible with frozen/biobanked tissue | Requires fresh tissue |

**Key inference caveat**: gene-length bias produces systematic technology-dependent detection; IZ (interzonal) hepatocytes are the most technology-discordant population, and lymphocytic/TCR/BCR resolution effectively requires scRNA-seq.

---

## 2. Hepatocyte Zonation (6 clusters)

- **Pericentral/CV zone**: CYP3A4, ADH4, GLUL, BCHE. CV1 is ~2× more frequent in snRNA-seq (17% vs 9%, P<1e−30); several CV genes are undetectable in scRNA.
- **Periportal (PP) zone**: HAL, CPS1, HMGCS1 — concordant between technologies.
- **Interzonal IZ1/IZ2**: HINT1, COX7C, APOC1, FABP1, MT2A, MT1G, NDUFB1; correlates with human microdissected interzonal layer 4 (Halpern-type lobule grid). **Most technology-discordant**: enriched in scRNA-seq (15%/9% vs 8%/3%, P<1e−15); snRNA-up genes are down in scRNA → **dissociation damage**.
- **Putative human-specific interzonal ALB+ cluster**: ALB, SERPINA1, TTR, APOA1, APOC3, HP, FTL, SAA1, STAB1, B2M, LIFR; **lacks HAL/CPS1/HMGCS1**; no mouse zonation correlation — **identity unconfirmed**, lineage assignment open.
- **Spatial**: CV, PP and IZ signatures are Visium-validated along the porto-central axis; hepatocyte pathways broadly higher in snRNA-seq.

**Conclusion**: hepatocyte zonation is reproduced in both technologies but at **unequal fidelity** — pericentral genes favor nuclei, interzonal state assignment is confounded by dissociation and gene-length bias.

---

## 3. Cholangiocyte Heterogeneity (KRT7+ SOX9+ ANXA4+; 6 subclusters Chol-1–6)

Cholangiocytes are **3.4% of nuclei vs 2.4% of cells** — nuclei-rich. Six subclusters:

1. **Chol-1 — Bipotent progenitor (predominantly nuclei: 621 vs 134)**: POU5F1, FOXO3, GATA6, RUNX2, SOX6, **ANPEP/CD133**, SOX9, FGFR3; **lacks mature cholangiocyte markers**; NOTCH2 signaling module (NOTCH2, RBPJ, MAML2/3/4); endoderm/cell-cycle pathways. Marker expression localizes to **bile ducts by Visium + IHC** — a **previously in-vitro-only progenitor state now proposed in situ**.
2. **Chol-2 & Chol-6 — Hepatic progenitors**: KRT7, SOX9, CD24, HNF4A, FOXA2, PROX1, ONECUT1/2, FGFR3, HES1, JAG1; **Chol-6** additionally expresses proliferation genes (proliferative vs non-proliferative progenitor pair).
3. **Chol-3 — Central-vein-hepatocyte-like cholangiocyte**: CYP3A4, GPC6, AOX1; bile-metabolism transporters ABCA8, ABCA6, HAO1, ABCA1, SLC27A2; HNF4A+ — a duct cell expressing hepatocyte-like metabolic machinery.
4. **Chol-4 — Mature cholangiocyte**: AQP1, KRT8/18/7, DEFB1, CD24, PIGR, ANXA4, SPP1; enriched for cell polarity, ion transport, ABC transporters; equally captured in sc and sn.
5. **Chol-5 — Small cholangiocyte (snRNA-seq-specific, 177 vs 33)**: HNF1B, ONECUT1, SOX9+, **BCL2** (distinguishes small vs large cholangiocytes, IHC-confirmed duct-restricted); stemness markers; snRNA-only markers CYP3A5, PPARGC1A, FHIT, FMO5, TDO2, SOX6; WNT/ABC/ion-transporter enrichment — **previously unappreciated human small-duct cholangiocyte state**.

**Trajectory**: Slingshot / diffusion maps show **branching from the Chol-1 bipotent progenitor toward cholangiocyte and hepatocyte fates** — an explicit human liver bipotent-progenitor bifurcation. All subclusters are present across all four donors (not a donor artifact).

**Reference mapping**: scmap-cell projection onto prior healthy liver scRNA-seq maps recovers only Chol-4 and Chol-1, i.e. the combined sc+sn map is required to resolve the intermediate subsets.

---

## 4. Mesenchymal Heterogeneity (Mes1–7; 2.5% nuclei vs 1.0% cells; 1,069 nuclei)

- **Quiescent HSCs — Mes1, Mes5 (~70% of mesenchymal nuclei)**: RBP1, LRAT, PDE3B. **Mes1** is the only cluster correlating with healthy/fibrotic mouse HSC signatures; HGF+ with neuronal pathway enrichment. **Mes5** carries antigen-presentation genes plus fat/water-soluble vitamin and lipid transport — possibly a subtly **activated HSC** state. **Mes7** (smallest) co-expresses RBP1/HGF/LRAT/DCN with lymphocyte transcripts → **probable doublet, excluded**.
- **Mes2 — Fibroblast (24% of nuclei)**: lipid processing (AOX1, PDE3D, PDE4D), complement cascade, TGFB1/TGFBR2; lacks HSC/myofibroblast markers; correlates with mouse FB signature; **periportal**.
- **Mes4 — Activated fibroblast / myofibroblast (equally captured by both methods)**: ACTA2, SPARC, TAGLN, COL1A1, TIMP1; collagen-formation/ECM/integrin + senescence + inflammatory module (IL-32, CSF1, TNFSF10, CCL2, IL6ST); **periportal**.
- **Mes3 — VSMC (less activated)**: ACTA2, MYL9, TAGLN; no collagens/HSC genes; angiogenesis/proliferation pathways; periportal.
- **Mes6 — Fibrogenic VSMC**: CNN2, MYL9, TAGLN, ACTA2, fibrogenic growth factors; contractile phenotype; periportal.

**Cross-species anchor (FACS mouse correlation, healthy / CCl4 acute & chronic)**: Mes1 ↔ HSC; Mes2/Mes4 ↔ fibroblast; Mes3/Mes6 ↔ VSMC (**not** activated HSC) — resolving a long-standing conflation of human myofibroblast clusters with stellate cells. **Most mesenchymal DE genes reach significance only in snRNA-seq**.

---

## 5. Endothelial / LSEC Zonation

- **cVL-SEC (central-venous LSEC)**: more frequent in snRNA-seq (**7.52% vs 5.2%**); signature spatially pericentral (Visium).
- **Periportal LSEC**: 1.15% (sn) vs 1.32% (sc); **Portal endothelial cell**: 0.76% vs 0.63%; portal markers VWF, CLEC14A, ID1, SPARCL1, CTGF with **smaller fold changes in snRNA-seq**.
- **ppLSEC signature is poorly captured by Visium** — a spatial-detection limitation for periportal endothelium.

---

## 6. Hepatic Macrophage / Monocyte States

- snRNA-seq recovers **7.4% nuclei** vs **4.1% cells** — macrophages are nuclei-favored; the **non-inflammatory fraction is higher in snRNA-seq** (inflammatory 46% sn vs 59% sc).
- Shared markers: CD68, PTPRC, MARCO.
- **Inflammatory macrophage** markers (LYZ, S100A8, S100A9) are better detected in scRNA-seq; **non-inflammatory** marker genes and IFNγ/leukocyte-activation/phagocytosis/bacterial-response pathways are better in snRNA-seq → **dissociation-sensitive program**.
- **Spatial**: non-inflammatory macrophage signature maps to the **periportal** zone; inflammatory signature sits **closer to the central vein**.

---

## 7. Lymphocytes and the Immune-Resolution Limit

Lymphocytes are **scRNA-seq-enriched 3-fold** (5.2% of cells, 1,524/29,432 vs 1.8% of nuclei, 804/43,863); every lymphoid subset is higher in scRNA. B cells 0.5% vs 0.2%. Resident memory T cells are best marked by **IL7R, S100A4**. **γδ T cell and NK marker sets overlap heavily**, and **TCR/BCR transcripts are not captured in snRNA-seq** → immune fine-mapping (and clonality) requires scRNA-seq.

---

## 8. Feature-Level Synthesis

1. **Technology-stratified cell recovery is not a nuisance variable but a design axis**: parenchymal/stromal states (cholangiocyte subtypes, mesenchymal subtypes) require nuclei; immune/TCR states require whole cells; combined maps are mandatory for completeness.
2. **Hepatocyte zonation shows technology-asymmetric detection**: pericentral CV genes nuclei-favored, interzonal state sc-favored but dissociation-damaged; a human-specific ALB+ interzonal cluster awaits confirmation.
3. **Cholangiocyte lineage branching from a duct-localized bipotent progenitor (Chol-1, ANPEP/CD133+, NOTCH2-module+)** converts an in-vitro concept into an in-situ candidate niche, with IHC/Visium localization to bile ducts.
4. **Human mesenchymal taxonomy separates HSC from fibroblast from VSMC (Mes1/5 vs Mes2/4 vs Mes3/6)**, correcting prior conflation.
5. **A small-duct cholangiocyte population (Chol-5, BCL2+ HNF1B+) and a fibrogenic VSMC state (Mes6) are nuclei-only discoveries**, illustrating the diagnostic yield of snRNA-seq in low-abundance liver stroma.
6. **Zonal geography of innate immunity**: periportal non-inflammatory macrophages vs central-vein-adjacent inflammatory macrophages, mirroring the hepatocyte zonation axis.

---

```json entity-manifest
[
  {"type": "context", "id": "andrews2022_human_liver_paired_sc_sn_rna_atlas", "action": "create", "title": "Human Liver Paired scRNA-seq + snRNA-seq + Visium Atlas (Andrews 2022; 73,295 cells/nuclei, 4 neurologically normal donors, caudate lobe)", "cl_id": null, "parent": null, "notes": "Paired fresh 10x Chromium 3' scRNA-seq (29,432 cells) and snap-frozen snRNA-seq (43,863 nuclei) from transplantable donor liver; Harmony integration after per-dataset scaling; Visium (16 µm, 167.4M reads) + Human Protein Atlas IHC validation; three nuclear detergents (NP40/Tween-20/CHAPS) tested."},
  {"type": "cell_identity", "id": "cholangiocyte_epcam_krt19_high", "action": "update", "title": "Mature Cholangiocyte (KRT7+ KRT8/18+ SOX9+ AQP1+ ANXA4+ PIGR+ DEFB1+ CD24+ SPP1+) — Chol-4", "cl_id": "CL:0000068", "parent": "epithelial_cell", "notes": "Andrews 2022 Chol-4 mature large cholangiocyte; enriched cell polarity, ion transport, ABC transporters; equally captured by scRNA-seq and snRNA-seq; AQP1/KRT8/KRT18/KRT7/DEFB1/CD24/PIGR/ANXA4/SPP1 positive."},
  {"type": "cell_identity", "id": "small_cholangiocyte_hlnf1b_bcl2", "action": "create", "title": "Small Cholangiocyte (HNF1B+ ONECUT1+ SOX9+ BCL2+; snRNA-seq-specific, Chol-5)", "cl_id": "CL:0000068", "parent": "cholangiocyte_epcam_krt19_high", "notes": "SnRNA-seq-specific population (177 nuclei vs 33 cells); BCL2 separates small from large cholangiocytes, IHC-confirmed duct-restricted; stemness markers; snRNA-only markers CYP3A5, PPARGC1A, FHIT, FMO5, TDO2, SOX6; WNT/ABC/ion-transporter enrichment."},
  {"type": "cell_identity", "id": "cholangiocyte_bipotent_progenitor_anpep_notch2", "action": "create", "title": "Bipotent Liver Progenitor (ANPEP/CD133+ FGFR3+ SOX9+ POU5F1+ FOXO3+ GATA6+ RUNX2+ SOX6+, NOTCH2-module) — Chol-1", "cl_id": "CL:0000066", "parent": "epithelial_cell", "notes": "Predominantly nuclei-captured (621 vs 134); lacks mature cholangiocyte markers; NOTCH2/RBPJ/MAML2-4 enriched; Visium and IHC localize marker expression to bile ducts — proposed in-situ progenitor niche; branches to cholangiocyte and hepatocyte fates (Slingshot/diffusion); recovered only by combined sc+sn map. Distinct from EPCAM/TROP2 gradient populations (different dataset, no TROP2 framing here)."},
  {"type": "cell_identity", "id": "hepatic_progenitor_chol2_chol6_proliferative", "action": "create", "title": "Hepatic Progenitor Chol-2 (non-proliferative) and Chol-6 (proliferative): KRT7+ SOX9+ CD24+ HNF4A+ FOXA2+ PROX1+ ONECUT1/2+ FGFR3+ HES1+ JAG1+", "cl_id": "CL:0000066", "parent": "cholangiocyte_bipotent_progenitor_anpep_notch2", "notes": "Chol-2 and Chol-6 form a proliferative/non-proliferative progenitor pair; Chol-6 additionally expresses cell-cycle genes."},
  {"type": "cell_identity", "id": "cholangiocyte_cv_hepatocyte_like_cyp3a4", "action": "create", "title": "Central-Vein-Hepatocyte-Like Cholangiocyte (CYP3A4+ GPC6+ AOX1+ HNF4A+; ABCA8/ABCA6/HAO1/ABCA1/SLC27A2) — Chol-3", "cl_id": "CL:0000068", "parent": "cholangiocyte_epcam_krt19_high", "notes": "Ductal cell expressing hepatocyte-like bile-metabolism transporter machinery; HNF4A-positive."},
  {"type": "cell_identity", "id": "hepatic_stellate_cell", "action": "update", "title": "Quiescent Hepatic Stellate Cell — RBP1+ LRAT+ PDE3B+ HGF+ (Mes1/Mes5; ~70% of mesenchymal nuclei)", "cl_id": "CL:0000632", "parent": "fibroblast", "notes": "Andrews 2022 Mes1 is the only human cluster correlating with healthy and fibrotic mouse HSC signatures; neuronal pathway enrichment. Mes5 carries antigen-presentation plus fat/water-soluble vitamin and lipid transport and may represent a subtly activated HSC. Mes7 (RBP1/HGF/LRAT/DCN + lymphocyte transcripts) is a probable doublet and excluded."},
  {"type": "cell_identity", "id": "hepatic_fibroblast_mes2_aox1_tgfb1", "action": "create", "title": "Liver Fibroblast (AOX1+ PDE3D+ PDE4D+ TGFB1+ TGFBR2+, complement cascade; periportal) — Mes2", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "24% of mesenchymal nuclei; lacks HSC and myofibroblast markers; correlates with mouse liver fibroblast signature; periportal localization; distinct from HSC (Mes1/5) and VSMC (Mes3/6)."},
  {"type": "cell_identity", "id": "myofibroblast_hepatic_mes4_acta2_timp1", "action": "create", "title": "Activated Hepatic Fibroblast / Myofibroblast (ACTA2+ SPARC+ TAGLN+ COL1A1+ TIMP1+; IL-32/CSF1/TNFSF10/CCL2/IL6ST) — Mes4", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "Equally captured by scRNA-seq and snRNA-seq; collagen formation/ECM/integrin plus senescence and inflammatory modules; periportal; correlates with mouse fibroblast (not activated HSC) signature."},
  {"type": "cell_identity", "id": "smooth_muscle_cell", "action": "update", "title": "Hepatic Vascular Smooth Muscle Cell (ACTA2+ MYL9+ TAGLN+ CNN2+; periportal; Mes3 non-activated vs Mes6 fibrogenic contractile)", "cl_id": "CL:0000192", "parent": "smooth_muscle_cell", "notes": "Andrews 2022 Mes3 (less activated, angiogenesis/proliferation pathways, no collagens/HSC genes) and Mes6 (fibrogenic growth factors, contractile phenotype); both periportal; FACS mouse correlation maps Mes3/Mes6 to VSMC rather than activated HSC."},
  {"type": "cell_identity", "id": "hepatocyte", "action": "update", "title": "Hepatocyte (ALB+ PCK1+; pericentral CYP3A4/ADH4/GLUL/BCHE vs periportal HAL/CPS1/HMGCS1; interzonal HINT1/APOC1/FABP1/MT2A/MT1G/NDUFB1)", "cl_id": "CL:0000182", "parent": "epithelial_cell", "notes": "Six clusters; CV1 ~2× more frequent in snRNA-seq (17% vs 9%, P<1e-30); IZ1/IZ2 more frequent in scRNA-seq (15%/9% vs 8%/3%, P<1e-15) with snRNA-up/down discordance indicating dissociation damage; zonation signatures Visium-validated. Putative human-specific interzonal ALB+ SERPINA1+ TTR+ APOA1+ APOC3+ HP+ FTL+ SAA1+ STAB1+ B2M+ LIFR+ cluster lacks HAL/CPS1/HMGCS1 and has no mouse zonation correlate — identity unconfirmed."},
  {"type": "cell_identity", "id": "hepatic_macrophage_inflammatory_vs_noninflammatory_zonal", "action": "create", "title": "Intrahepatic Macrophage States — Inflammatory (LYZ+ S100A8+ S100A9+, central-vein-adjacent) vs Non-Inflammatory (IFNγ/phagocytosis/bacterial-response, periportal)", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "Shared markers CD68, PTPRC, MARCO; snRNA-seq 7.4% nuclei vs scRNA-seq 4.1% cells; inflammatory proportion 46% (sn) vs 59% (sc); inflammatory markers better in scRNA-seq, non-inflammatory program better in snRNA-seq (dissociation-sensitive); spatial signatures validated by Visium (periportal non-inflammatory, central-vein inflammatory)."},
  {"type": "cell_identity", "id": "cholinergic_immune_dissociation_cd45_sort_workflow", "action": "create", "title": "Resident Memory T Cell Marker Pair IL7R+ S100A4+ (best lymphoid resolution achieved by scRNA-seq; γδ T vs NK markers highly overlapping)", "cl_id": "CL:0000905", "parent": "t_cell", "notes": "Lymphocytes scRNA-seq-enriched 3-fold (5.2% cells vs 1.8% nuclei); B cells 0.5% vs 0.2%; all lymphoid subsets higher in scRNA-seq; TCR/BCR transcripts absent from snRNA-seq. Resident memory T cells best marked by IL7R and S100A4 in this atlas."},
  {"type": "assay", "id": "harmony_batch_integration_paired_sc_sn", "action": "create", "title": "Harmony Integration of Individually Scaled scRNA-seq and snRNA-seq Datasets (paired transcriptomic modality integration)", "cl_id": null, "parent": null, "notes": "Per-dataset scaling followed by Harmony required because single-cell and single-nucleus transcriptomes do not co-cluster natively; donor batch effects (especially hepatocytes) handled at integration."},
  {"type": "feature", "id": "hepatocyte_zonation_technology_discordance_interzonal", "action": "create", "title": "Hepatocyte Zonation Technology Discordance — Pericentral Nuclei-Favored vs Interzonal ScRNA-Favored/Dissociation-Damaged; Gene-Length Detection Bias (>37 kb nuclei, <15 kb cells)", "cl_id": null, "parent": null, "notes": "CV1 enriched in snRNA-seq (17% vs 9%, P<1e-30), IZ1/IZ2 enriched in scRNA-seq (15%/9% vs 8%/3%, P<1e-15); snRNA-up genes are down in scRNA indicating dissociation damage; snRNA-seq captures more ambient RNA (SoupX), fewer host-vs-mito/ribosomal UMIs, and genes >37 kb, while scRNA-seq favors genes <15 kb; hepatocyte pathway activity broadly higher in snRNA-seq."},
  {"type": "feature", "id": "cholangiocyte_bipotent_progenitor_branching_pseudotime", "action": "create", "title": "Chol-1 Bipotent Progenitor Branching Trajectory to Cholangiocyte and Hepatocyte Fates (Slingshot / diffusion maps; bile-duct-localized by Visium + IHC)", "cl_id": null, "parent": null, "notes": "NOTCH2 signaling module (NOTCH2, RBPJ, MAML2/3/4) enriched in Chol-1; ANPEP/CD133, FGFR3, POU5F1, FOXO3, GATA6, RUNX2, SOX6 positive; subclusters present across all four donors; the progenitor state was previously observed only in vitro."},
  {"type": "feature", "id": "snrna_vs_scrna_cell_recovery_modality_stratification", "action": "create", "title": "Modality-Stratified Cell Recovery — snRNA-seq Favors Cholangiocytes/Mesenchymal/Immune-Non-Inflammatory; scRNA-seq Favors Lymphocytes/NK/B and TCR/BCR", "cl_id": null, "parent": null, "notes": "snRNA-seq ≥50% more cholangiocytes and mesenchymal cells and reveals new subtypes (small cholangiocyte, bipotent progenitor, fibroblast, VSMC, fibrogenic VSMC); scRNA-seq enriches lymphocytes 3-fold and is mandatory for TCR/BCR and clonal resolution; combined map gives best overall coverage."}
]
```