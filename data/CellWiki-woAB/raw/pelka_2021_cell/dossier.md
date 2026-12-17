# Pelka et al. 2021 — Spatially Organized Multicellular Immune Hubs in Human Colorectal Cancer (Cell)

## 1. Study Design, Cohort & Scale

Pelka et al. profile **371,223 high-quality single cells** (10x droplet 3′ scRNA-seq, fresh untreated primary CRC + adjacent normal colon) from **34 MMRd and 28 MMRp patients** (adjacent normal for 36; 2 patients excluded post hoc for concurrent hematologic neoplasms — C108 myelofibrosis/AML, C117 multiple myeloma). Compartment composition: **187,094 immune**, **168,672 epithelial** (malignant + non-malignant), **15,457 stromal**.

The atlas resolves **88 cell subsets** (clusters, prefix `c`) and **204 consensus-NMF gene-expression programs** (prefix `p`), partitioned into 7 major lineages: T/NK/ILC, B, plasma, mast, myeloid, stroma/endothelial, epithelial.

Two explicit caveats shape interpretation: (a) scRNA-seq **did not sample through the invasive border** (safety/purity) — imaging covered all tumor regions and supplies the missing border information; (b) **stromal cells were excluded from co-variation analysis** (insufficient cell numbers per sample), so hub definitions are anchored on epithelial/immune programs, with stromal programs (pS13) attached post hoc on shared-gene/TF evidence.

## 2. Analytical Framework

- **Consensus NMF** for program definition — programs may be shared across cell types, cell-type-specific, or continuous expression gradients within/across clusters.
- **PAGA** for cluster similarity/lineage topology (endothelial, fibroblast).
- **Pairwise program-activity correlations across patients** (MMRd and MMRp analysed separately) → graph clustering → **7 co-varying multicellular hubs (MMRd)** and **9 (MMRp)**; hub content = 22 myeloid programs, 21 T/NK/ILC programs, plus malignant EpiTd*/EpiTp* programs.
- **Spatially-indexed transcript profiling (GeoMx DSP)**: 45 ROIs/section, epithelial vs non-epithelial segmentation, in 3 tumors with high CXCL13 T-cell program activity.
- **Imaging validation** (RNA ISH for CXCL13/CD3E; IF/ISH for MMP3+COL1A1, CXCL14, RSPO3, GREM1, IL1B, CXCL1, neutrophils, CXCL10/CXCL11, IFNG, CD3E) in 9 CRC specimens (8 for luminal-margin staining).
- **External validation**: TCGA, Jorissen, Marisa (bulk), Lee et al. 2020 scRNA-seq.
- **In vitro perturbation**: CRC-derived fibroblasts + CRC malignant line (SNU-407, MMRd) stimulated with hub-3 cytokines (IL1B) — validates the chemokine induction circuit.

## 3. Immune Compartment Remodeling (Tumor vs Normal)

**37/43 immune clusters** differ in abundance (fraction of immune cells) tumor vs normal. **Tumor-depleted**: IgA plasma cells, B cells, IL7R⁺ T cells, γδ-like T cells. **Tumor-enriched**: Tregs, monocytes, macrophages, neutrophils.

Tumor-specific monocyte/macrophage programs: **pM02** (MMP12, MMP9 — inflammation amplification), **pM10** (CCL2, CCL7 — myeloid recruitment), **pM14** (VEGFA, EREG — growth), **pM06** (APOE — inflammation resolution). **MMRd-higher** myeloid programs: **pM03** (glycolysis), **pM16** (alarmins S100A8/9/12), **pM20** (monocyte/neutrophil-attracting chemokines).

## 4. T / NK / ILC Compartment

- **MMRd-enriched clusters**: CXCL13⁺ T cells, PDCD1⁺ γδ-like T cells. **MMRp-enriched**: IL17⁺ T cells.
- **MMRd-higher programs**: **pTNI18** (CXCL13, PDCD1, TOX — high in TCRαβ, moderate in TCRγδ-like); **pTNI06** (MHCII, IFNG, LAG3); **pTNI16** (cytotoxicity — shared by CD8⁺, γδ-like, PLZF⁺/ZBTB16⁺ T, NK).
- **pTNI08** (innate T-cell program; PLZF⁺ T and NK/ILC3) **reduced in both MMRd and MMRp tumors** vs normal.
- MMRd T/NK acquire cytolytic (GNLY, GZMB, PRF1) and exhaustion (PDCD1, TOX, LAG3, HAVCR2) genes.
- **CXCL13⁺ conventional CD4⁺/CD8⁺ T cells are abundant throughout MMRd tumors, outside TLS** — TLS sit at the invasive border and their CXCL13 is largely CD3E-negative reticular cells (stromal/FDC). CXCL13⁺ T cells lie in close proximity to carcinoma cells.

## 5. Stromal / Endothelial Compartment

- Tumor vs normal stroma: **↑ endothelial cells and pericytes**; **↓ lymphatic endothelial cells** (fraction of endothelial).
- **8 tumor-specific endothelial clusters + 1 shared**; no significant MMRd vs MMRp difference; altered arterial/venous polarity plus novel **tip** and **proliferating** clusters (proliferating EC = HIF1A⁺, CSF3⁺).
- Endothelial programs: **pS10** (basement-membrane collagens, pro-angiogenic, tip-cell marker) up in all tumor-specific clusters; **pS05** (ISGs/antigen presentation) repressed.

## 6. Fibroblast / CAF Taxonomy (11 subsets; 6 tumor-predominant, 5 normal)

- **MyCAF-like (cS26–28; also tumor pericytes)**: contractile program **pS03** (ACTA2); cS26 = canonical myofibroblast with high pS03 + smooth-muscle program **pS01** (shared with SMC/pericytes).
- **iCAF-like (cS28, cS29)**: program **pS13** (MMP2, MMP3, CXCL8, CXCL1) — higher activity in MMRd; enriched around **dilated blood vessels at the colonic luminal margin** in both MMRd and MMRp (MMP3⁺/COL1A1⁺ confirmed by staining).
- **BMP-expressing telocyte-like CAF (cS27)**: PDGFRA-high equivalent, distinguished by **CXCL14**; lines epithelium in normal and tumor. **CXCL14⁺ CAF fraction reduced in MMRd** (also in MMRp patient C107, who had high T-cell activity); confirmed by imaging and external bulk cohorts. Malignant cells rarely express CXCL14 (~9.2% MMRp, ~1.5% MMRd; 1.25-fold).
- **Stem-cell niche factors RSPO3 and GREM1**: normally restricted below the crypt base/muscularis mucosae; in tumors expressed in stromal bands extending into the tumor body; **in MMRd they occupy the anatomical positions normally held by CXCL14⁺ BMP-expressing fibroblasts** — an abnormal spatial redistribution of CAF niche factors.

## 7. Malignant Compartment

Malignant cells group by patient; **43 pEpi\* programs are non-patient-specific** and classified by similarity to normal colon epithelial subtypes. Most malignant cells are **stem/TA-like**; mature enterocyte programs reduced; proliferation programs increased.

**MMRd > MMRp** (10 programs higher, 6 lower; validated in 3 external datasets):
- **pEpi34** — ISG (IFNG targets) + MHCII; **3.4-fold higher in MMRd**; includes inhibitory **IDO1** and **CD38**.
- **pEpi30** — ISG (type I IFN targets) + MHCI; 1.6-fold higher; some activity in normal epithelium.
- **pEpi06** — neutrophil/immune-attracting chemokines **CXCL1, CXCL2, CXCL3, CCL20**; 1.6-fold higher in MMRd vs MMRp; higher than normal in both.

## 8. Multicellular Hubs

### Hub 3 — Inflammatory recruitment hub (shared MMRd & MMRp; recapitulated in Lee et al. 2020)
Inflammatory malignant + monocyte programs co-vary with a neutrophil program, plus Treg and IL17 T-cell programs; stromal **pS13** (GREM1⁺/MMP3⁺ CAF) attaches on shared genes/TF predictions (NF-κB, CEBPB). Chemokine axis: concerted **CXCR1/2⁺ neutrophil attraction via CXCL1/2/3/5/6/8** from malignant cells, GREM1⁺/MMP3⁺ CAFs, monocytes, neutrophils; **IL1B stimulation of CRC fibroblasts and malignant cells upregulates these chemokines in vitro**. Localization: neutrophils + IL1B⁺/CXCL1⁺ cells at the **malignant–lumen interface**, especially at necrosis-rich sites (7/8 specimens); strong CXCL1 in non-myeloid/non-epithelial cells predicted to be MMP3⁺ CAFs; dilated vessels at the luminal surface. Interpreted as a wound-healing/granulation-tissue-like program, plausibly triggered by luminal damage (microbial ligands, dead-cell signals), with possible IL-1–induced RSPO3 in GREM1⁺ mesenchyme (mouse precedent).

### Hub 6 — MMRd-enriched immune hub (not derived in MMRp)
ISG/MHCII programs in myeloid and malignant cells (likely IFNγ-induced; IRF/STAT TFs) co-vary with the IFNG/MHCII T-cell program and the CXCL13/PDCD1 T-cell program. Chemokines **CXCL9/10/11** in myeloid, malignant and stromal ISG programs ↔ cognate **CXCR3** on activated T cells and certain DC subsets.

**GeoMx spatial validation**: ISG in malignant epithelial areas positively correlates with CXCL13 in adjacent non-epithelial areas across ROIs in all 3 tumors; non-epithelial CXCL13 associates with malignant-cell CXCR3-ligand expression in the same ROI. **Negative feedback**: the malignant ISG/MHCII program contains IDO1 and CD38, with ROI expression spatially correlated with ISG scores in high-expressing patients.

**Whole-section imaging (9 specimens)**: CXCL10/CXCL11⁺ foci are enriched for CXCL13⁺ and/or IFNG⁺ cells and CD3E⁺ T cells; CXCL10/CXCL11⁺ malignant cells lie closer to CD3E⁺/CXCL13⁺/IFNG⁺ cells than their negative counterparts (smallest distances within foci); more cells in foci in specimens with higher pTNI18 and pEpiTd19 activity. Preliminary: in high-CXCL13-program specimens (3 MMRd, 1 MMRp) CXCL10/CXCL11 localize to malignant cells; in low-activity specimens (2 MMRd, 3 MMRp) to non-epithelial cells.

**Proposed mechanism**: a **positive feedback loop** — T-cell IFNγ induces CXCR3 ligands (ISG) in malignant/myeloid/stromal cells, attracting more activated T cells. This hub sits in the **tumor center**, lacks germinal centers, and is topologically distinct from TLS (tumors are B-cell-depleted relative to normal colon).

## 9. Niche Redistribution Summary

Normal colon C1-like state: CXCL14⁺ BMP-expressing fibroblasts line epithelial cells and inhibit WNT via BMPs/FRZR (analogous to PDGFRA-high small-intestinal telocytes); RSPO3/GREM1 confined below the crypt base. Tumor: CAF spatial redistribution puts RSPO3/GREM1 into the tumor body; inflammatory CAF niche forms around dilated luminal vessels; a myeloid/neutrophil recruitment hub forms at the luminal interface; CXCR3-ligand⁺ foci organize around CXCL13⁺ activated/exhausted T cells within the tumor.

```json entity-manifest
[
  {"type": "context", "id": "pelka2021_crc_spatial_immune_hubs_atlas", "action": "create", "title": "Human Colorectal Cancer Spatially Organized Multicellular Immune Hubs Atlas (Pelka 2021; 371,223 cells, 34 MMRd + 28 MMRp patients)", "cl_id": null, "parent": null, "notes": "Fresh untreated primary CRC + adjacent normal colon 10x scRNA-seq; 88 subsets, 204 consensus-NMF programs; GeoMx DSP 45 ROIs/section; imaging (ISH/IF) in 9 specimens; external validation TCGA/Jorissen/Marisa/Lee2020. Caveats: invasive border not sampled by scRNA-seq; stromal cells excluded from co-variation analysis; ~2-yr median follow-up."},
  {"type": "feature", "id": "crc_multicellular_hub3_inflammatory_luminal_recruitment", "action": "create", "title": "Hub 3 — Inflammatory Myeloid/Neutrophil Recruitment Hub at the Malignant–Luminal Interface (CXCL1/2/3/5/6/8 – CXCR1/2; shared MMRd & MMRp)", "cl_id": null, "parent": null, "notes": "Inflammatory malignant + monocyte programs co-varying with neutrophil program, Treg and IL17 T-cell programs; stromal pS13 (GREM1+/MMP3+ CAF) attached via NF-κB/CEBPB; IL1B stimulation of CRC fibroblasts and SNU-407 malignant cells upregulates chemokines in vitro; necrotic luminal interface in 7/8 specimens; wound-healing/granulation-tissue-like."},
  {"type": "feature", "id": "crc_multicellular_hub6_ifng_cxcr3_positive_feedback", "action": "create", "title": "Hub 6 — MMRd-Enriched IFNγ–CXCR3–CXCL9/10/11 Positive Feedback Hub (ISG/MHCII Malignant & Myeloid ↔ CXCL13/PDCD1 T Cells)", "cl_id": null, "parent": null, "notes": "GeoMx: malignant ISG correlates with adjacent non-epithelial CXCL13 across 45 ROIs in 3 tumors; IDO1+ CD38+ negative feedback inside malignant ISG program; imaging foci CXCL10/CXCL11+ enriched for CXCL13+/IFNG+/CD3E+ cells; tumor-center, germinal-center-free, distinct from TLS; weaker/reduced connectivity when projected onto MMRp."},
  {"type": "feature", "id": "malignant_pEpi34_isg_mhcii_mmrd_immune_evasion", "action": "create", "title": "Malignant Program pEpi34 — IFNG-Target ISG + MHC Class II (IDO1+ CD38+); 3.4-Fold Higher in MMRd vs MMRp", "cl_id": null, "parent": null, "notes": "IFNγ-induced via IRF/STAT TFs; carries inhibitory IDO1 and CD38; validated in 3 external bulk/scRNA cohorts; spatially correlated with ISG scores in high-expressing GeoMx ROIs."},
  {"type": "feature", "id": "malignant_epi06_cxcl1_cxcl2_cxcl3_ccl20_chemokine_program", "action": "create", "title": "Malignant Program pEpi06 — Neutrophil/Immune-Attracting Chemokines CXCL1/CXCL2/CXCL3/CCL20 (1.6× Higher in MMRd; Elevated vs Normal in Both)", "cl_id": null, "parent": null, "notes": "Cognate CXCR1/CXCR2 axis feeding Hub 3; IL1B-inducible in vitro; expressed at malignant–lumen interface at necrosis-rich sites."},
  {"type": "feature", "id": "malignant_pEpi30_typeI_ifn_isg_mhci_program", "action": "create", "title": "Malignant Program pEpi30 — Type I IFN-Target ISG + MHC Class I (1.6-Fold Higher in MMRd)", "cl_id": null, "parent": null, "notes": "Distinct from pEpi34 (IFNG/type II); some activity detectable in normal colonic epithelium."},
  {"type": "cell_identity", "id": "crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center", "action": "create", "title": "CXCL13+ Conventional CD4+/CD8+ Activated-Exhausted T Cell — Tumor-Center, Outside TLS (PDCD1+ TOX+ LAG3+ HAVCR2+; MMRd-Enriched)", "cl_id": "CL:0002054", "parent": "cd8_t_cxcl13_exhausted_effector", "notes": "Program pTNI18 (CXCL13, PDCD1, TOX) high in TCRαβ and moderate in γδ-like T cells; abundant throughout MMRd tumor parenchyma in close proximity to carcinoma cells; TLS CXCL13 is instead CD3E-negative reticular cells. Distinct from TLS-restricted CXCL13+ Tfh."},
  {"type": "cell_identity", "id": "crc_pdcd1_gamma_delta_like_t_cell_mmrd", "action": "create", "title": "PDCD1+ γδ-Like T Cell — MMRd-Enriched CRC Tumor-Infiltrating Population", "cl_id": "CL:0000798", "parent": "t_cell", "notes": "MMRd-enriched cluster; shares pTNI16 cytotoxicity program with CD8+, PLZF+/ZBTB16+ T and NK cells; expresses activation/exhaustion markers (PDCD1, TOX, LAG3, HAVCR2); γδ-like T cells are tumor-depleted as a fraction vs normal colon."},
  {"type": "cell_identity", "id": "crc_il17_t_cell_mmrp_enriched", "action": "create", "title": "IL17+ T Cell — MMRp-Enriched CRC Tumor-Infiltrating T Cell (Hub 3 Participant)", "cl_id": "CL:0000899", "parent": "cd4_t_th17_il23r", "notes": "MMRp-enriched cluster; IL17 T-cell program co-varies with inflammatory malignant, monocyte and neutrophil programs in Hub 3; partner to Treg program in the same hub."},
  {"type": "cell_identity", "id": "crc_plzf_zbtb16_innate_like_t_nk_ilc3", "action": "create", "title": "PLZF (ZBTB16)+ Innate-Like T Cell / NK / ILC3 — Program pTNI08 Reduced in Both MMRd and MMRp Tumors vs Normal Colon", "cl_id": "CL:0000794", "parent": "t_cell", "notes": "pTNI08 innate T-cell program shared by PLZF+ T and NK/ILC3 compartments; consistently reduced in tumors irrespective of MMR status; counterpart to pTNI16 cytotoxicity program."},
  {"type": "cell_identity", "id": "crc_caf_cxcl14_bmp_epithelial_lining", "action": "create", "title": "CXCL14+ BMP-Expressing Telocyte-Like CAF (cS27; PDGFRA-High Equivalent; BMPs + FRZB WNT Inhibition; Epithelium-Lining)", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "C1-like fibroblast analogy to small-intestinal PDGFRA-high telocytes; lines epithelium in normal and tumor; fraction reduced in MMRd (and in MMRp patient C107 with high T-cell activity); confirmed by imaging and external bulk cohorts; malignant cells rarely express CXCL14 (~1.5% MMRd, ~9.2% MMRp)."},
  {"type": "cell_identity", "id": "crc_caf_grem1_rspo3_niche_redistribution", "action": "create", "title": "GREM1+ RSPO3+ Niche CAF — Tumor-Redistributed Stem-Cell Niche Fibroblast (Stromal Bands Extending into Tumor Body)", "cl_id": "CL:0000057", "parent": "colon_fibroblast_rspo3_isc_niche_wnt2b", "notes": "Normally confined below crypt base/muscularis mucosae; in tumors expressed in stromal bands invading the tumor body; in MMRd these cells occupy the anatomical positions normally held by CXCL14+ BMP-expressing fibroblasts — abnormal spatial redistribution of niche factors. Possible IL-1–induced RSPO3 in GREM1+ mesenchyme (mouse precedent)."},
  {"type": "cell_identity", "id": "crc_caf_mmp3_cxcl8_icaf_luminal_vessel", "action": "create", "title": "Inflammatory CAF (cS28/cS29; iCAF-like) — Program pS13 (MMP2+ MMP3+ CXCL8+ CXCL1+), Enriched Around Dilated Vessels at the Colonic Luminal Margin", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "pS13 activity higher in MMRd; MMP3+/COL1A1+ confirmed by IF/ISH at luminal margin in both MMRd and MMRp; IL1B stimulation upregulates chemokines in vitro; included in Hub 3 on shared genes (NF-κB, CEBPB)."},
  {"type": "cell_identity", "id": "crc_caf_mycaf_acta2_contractile_cs26", "action": "create", "title": "CRC Myofibroblast / myCAF (cS26) — Program pS03 (ACTA2) + Smooth-Muscle Program pS01 Shared with Pericytes and SMCs", "cl_id": "CL:0000186", "parent": "fibroblast", "notes": "One of 11 CRC fibroblast subsets (6 tumor-predominant, 5 normal); cS26–cS28 and tumor pericytes express contractile pS03; overlap with SMC/pericyte pS01 defines the myofibroblast pole."},
  {"type": "cell_identity", "id": "crc_endothelial_pS10_tip_angiogenic_proliferating", "action": "create", "title": "CRC Tumor-Specific Endothelial Cell — Program pS10 (Basement-Membrane Collagens, Pro-Angiogenic, Tip-Cell Marker) with HIF1A+/CSF3+ Proliferating Cluster", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "8 tumor-specific endothelial clusters + 1 shared; no significant MMRd vs MMRp difference; altered arterial/venous polarity; pS10 elevated in all tumor-specific clusters while pS05 (ISG/antigen presentation) is repressed; tumor stroma fraction shows ↑ EC and pericytes, ↓ lymphatic EC."},
  {"type": "assay", "id": "geomx_dsp_segmented_roi_program_correlation", "action": "create", "title": "GeoMx Digital Spatial Profiling with Epithelial vs Non-Epithelial Segmentation — 45 ROIs/Section, ROI-Level Program-Activity Correlation", "cl_id": null, "parent": null, "notes": "Applied to 3 tumors with high CXCL13 T-cell program activity; used to show malignant-epithelial ISG vs adjacent non-epithelial CXCL13 correlation across ROIs; ROI program expression comparable to scRNA-seq; applied in high-T-cell co-variation analyses."}
]
```