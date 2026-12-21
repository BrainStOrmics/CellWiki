# Dossier: Cells of the Adult Human Heart — Litviňuková et al. 2020 (Nature)

## Study Design & Dataset Architecture

Litviňuková et al. profiled **14 adult human hearts** (transplant donors/rejected donor hearts) across **6 anatomical regions** — left atrium (LA), right atrium (RA), left ventricular free wall (LV), right ventricular free wall (RV), left ventricular apex, and interventricular septum — generating a **487,106 cell+nucleus** reference atlas at 10x Chromium 3' resolution:

| Library | N | Purpose |
|---|---|---|
| Whole-tissue nuclei (snRNA-seq) | 363,213 | Unbiased survey; only route to capture large cardiomyocytes |
| Whole-tissue cells (scRNA-seq) | 45,870 | Enrichment of endothelial / immune populations |
| CD45⁺-enriched cells | 78,023 | Deep immune compartment (21 states) |

The **complementary cell/nucleus design is the central methodological point**: cardiomyocytes were excluded from droplet scRNA-seq (size ≥40 µm), forcing snRNA-seq for the parenchymal majority, while ECs and leukocytes are under-recovered in nuclear libraries. This is the same modality-stratified recovery axis already cataloged for liver (`snrna_vs_scrna_cell_recovery_modality_stratification`) now extended to cardiac tissue.

**11 major cell types:** atrial CM, ventricular CM, fibroblast, endothelial cell, pericyte, smooth muscle cell, myeloid, lymphoid, adipocyte, mesothelial, neuronal.

### Regional Composition (nuclei-based)
- **Atria:** 30.1% CM · 24.3% FB · 17.1% mural (PC+SMC) · 12.2% EC · 10.4% immune
- **Ventricles:** 49.2% vCM · 21.2% mural · 15.5% FB · 7.8% EC · 5.3% immune
- vCM–FB fractions are **negatively correlated**; pericytes–SMC positively correlated.
- **Sex difference:** female ventricles contain 56±9% vCM vs 47±11% male (P=0.03); the vCM–FB trade-off is stronger in females (r=−0.8 vs r=−0.4).

### Validation Stack
Multiplex smFISH (FFPE RNAscope v2; FF RNAscope v1) for 40+ markers across three donors, Visium spatial transcriptomics for co-occurrence of ligand–receptor pairs, logistic-regression cross-tissue classification against **skeletal muscle** and **kidney** comparators (accuracy 68.6%, lymphoid most concordant), and MAGMA GWAS cell-type enrichment.

---

## Cardiomyocytes

### Pan-cardiomyocyte program
Sarcomere (`TTN`, `MYBPC3`, `TNNT2`) + Ca²⁺-handling (`RYR2`, `PLN`, `SLC8A1`).

### Ventricular Cardiomyocytes (vCM1–5)
Pan-ventricular identity: `MYH7`, `MYL2`, TFs `IRX3/IRX5/IRX6`, `HEY2`, `MASP1`, `PRDM16`, `PCDH7`, `SMYD2`.

| Cluster | Signature | Note |
|---|---|---|
| **vCM1** | 63.9% LV vs 36.7% RV | LV-enriched reference state |
| **vCM2** | `PRELID2^hi` (smFISH), `MYH6` highest, `CDH13` | 39.9% RV vs 9.1% LV |
| **vCM3** | `MYH9`, `NEXN`, `CNN1`; stress `ANKRD1`, `FHL1`, `XIRP1/2` | SMC-like / retinoic-acid-responsive; shares profile with aCM3 |
| **vCM4** | Mitochondrial `NDUFB11`, `NDUFA4`, `COX7C`, `COX5B`; `CRYAB^hi`; `PLN^hi` | High-workload oxidative state |
| **vCM5** (~1%) | `DLC1`, `EBF2`, neuronal `SOX5`/`EBF1`, `KCNAB1` | Putative conduction/electrophysiology role |

### Atrial Cardiomyocytes (aCM1–5)
Pan-atrial: `ALDH1A2` (retinoic acid), `ROR2` (Wnt), `SYNPR`.

- **aCM1** — basal atrial program
- **aCM2** — `HAMP^hi` (>50% RA vs 3% LA CM), `SLIT3`, `BRINP3`; strong chamber asymmetry
- **aCM3** — `CNN1^hi` (smFISH); mirrors vCM3
- **aCM4** — `NPPA^hi`, metabolic profile paralleling vCM4
- **aCM5** — mirrors vCM5

**Developmental-origin inference:** first heart field → LV (vCM1); second heart field → RV + atria, carrying the aCM2/aCM3/vCM3 signature.

---

## Vasculature — 17 Populations

### Endothelium (10; pan-EC `PECAM1`/`CDH5`/`VWF`)
- **EC1–3_cap** — 57.4% of all EC; `RGCC`, `CA4`/`CA42`
- **EC4_immune** — `CX3CL1`, `CCL2`, `IL6`, `ICAM1` (antigen-presenting / immune-recruiting capillary)
- **EC5_art** — `SEMA3G`, `EFNB2`, `DLL4` (smFISH-validated)
- **EC6_ven** — `NR2F2`, `ACKR1` (smFISH-validated) — convergent with the liver/pan-cancer ACKR1⁺ post-capillary venule program in the catalog
- **EC7_atrial** — `SMOC1`, `NPR3`; endocardium-like, atrial-enriched
- **EC8_ln** (~1%) — `PROX1`, `TBX1`, `PDPN`; cardiac lymphatic
- **EC9_FB-like**, **EC10_CM-like** — mixed-feature states

### Pericytes (4; `ABCC9`, `KCNJ8`)
- **PC1_vent** (ventricle-enriched) — `NCAM2`, `CD38`, `CSPG4`
- **PC2_atrial** (atria-enriched)
- **PC3_str** — pericyte + residual pan-EC transcripts; **RNA velocity suggests a pericyte→EC transition state** (authors flag this as controversial)
- **PC4_CM-like**

### Smooth Muscle (2; `MYH11`)
- **SMC1_basic** — `LGR6` (stem/immature), `RGS5`; putative venous-derived
- **SMC2_art** — `CNN1`, `ACTA2`, `TAGLN^hi`; arterial

### Cell–Cell Interaction Logic (CellPhoneDB + Visium support)
- **Arterial:** EC5_art ↔ SMC2_art through `NOTCH1/NOTCH4–JAG1` and `NOTCH2/NOTCH3–JAG1/JAG2/DLL4`; Visium co-occurrence confirms `JAG1`/`NOTCH2`. This is the cardiac homologue of the cataloged `fibrotic_neck_saendo_jag_notch3_axis`.
- **Venous:** EC6_ven ↔ SMC1_basic via `DLL1–NOTCH3` — an *unexpected* pairing flagged as spatially unverified in vivo.
- Capillaries share most arterial/venous interactions → a **gradual arteriovenous axis** rather than discrete states.

### Mesothelial Cells
`MSLN`, `WT1`, `BNC1^hi`; negative for EC/FB/mural programs. `BNC1⁺/CDH5⁻` cells localize to epicardium by smFISH (left atrium).

---

## Fibroblasts (7 populations; `DCN`, `GSN`, `PDGFRA`)

| Cluster | Enrichment | Signature |
|---|---|---|
| **FB1** | Ventricle | basal chamber-specific program |
| **FB2** | Atrium | basal chamber-specific program |
| **FB3** | Atria (RA > LV) | low ECM; `OSMR`, `IL6ST^hi`; OSM-pathway-enriched; `PTX3^hi` (smFISH) |
| **FB4** | Ventricles | TGFβ-responsive `POSTN`, `TNC`, `FN1`, `COL4A1`; `FAP⁺` (smFISH); depleted in RA |
| **FB5** | Ventricles/apex | ECM production/remodelling/degradation; `LINC001133^hi` (smFISH) |

Separate atrial/ventricular reclustering resolves **aFB1/aFB2/aFB4 vs vFB2/vFB3/vFB4**, with chamber-specific collagen/ECM differences. Chamber markers `APOD` (ventricular, DCN⁺ colocalization confirmed) and `CFH` (not confirmed by apex smFISH).

**Macrophage–fibroblast axis:** `CD74–MIF` signalling between LYVE1⁺ MP1/2, monocyte-derived MPs, MP_AgP and **FB4**, with Visium co-expression of `FN1`/`LYVE1`/`CD74`/`MIF` in LV spots; MIF inhibition is linked to fibrosis/damage in other organs. **FB4 → CM** signalling via `FN1`/`COL4A1`/`TNC`–integrins, with chamber-specific bias. Skeletal-muscle comparator: `PRG4⁺` FB ↔ CM via `COL1A2`/`COL6A2`–α10β1 integrins, plus FB–monocyte `ICAM1–AREG` and `CXCR4–CXCL12`.

---

## Immune Compartment (21 states: 13 myeloid, 8 lymphoid)

### Macrophages (from CD45⁺-enriched libraries)
- **LYVE1⁺ MP1–2** — clathrin (`CLTC`, `CLTCL1`) + cathepsin (`CTSB`, `CTSD`, `CTSS`) genes
- **LYVE1⁺ MP3** — `HLA-DOA`, `HLA-DQA1/2`, `HLA-DQB1`; MHC-II-high resident subset
- All LYVE1⁺ MPs are **TIMD4⁻** despite resident-like markers — the authors explicitly note this diverges from the Dick et al. 2019 murine resident-macrophage signature; this is a direct cardiac parallel to the liver `kupffer_cell_timd4_marco_fibrosis_loss` / `kupffer_cell_monocyte_derived_timd4_neg` TIMD4 axis already cataloged.
- **MP_mod** (monocyte-derived) — `LYVE1⁺`, `FOLR2⁺`, `CEBPB`, `S100A8`, `CCL13`, `CCL18`
- **MP_AgP** (antigen-presenting) — `FOLR2⁻`, `LYVE1⁻`, `MERTK⁻`; `HLA-DRA/DMA/DMB/DPA1`; **`TREM2⁺`** (LAM-like, convergent with `lam_bile_duct_gpnmb_trem2_spp1` and `samphi_scar_associated_macrophage_trem2_cd9`)
- **DOCK4⁺ MP1 vs MP2** — `C1QA⁻`, `FOLR2⁻`; MP1 carries `IL4R`, `STAT3`, `ITGAM`, `DOCK1`, `HIF1A`, `RASA2`
- **Monocytes** — CD14⁺, CD16⁺, pro-inflammatory Mo_pi, `IL17RA⁺`; integrate with PBMC snRNA-seq → **likely circulating, not cardiac-resident**

### Lymphoid
CD4⁺ T_em, CD4⁺ T_cytotoxic, CD8⁺ T_em, CD8⁺ T_cytotoxic, NK, NKT, B cells, plasma cells, plus DCs within the myeloid compartment.

### Cross-Tissue Specificity (heart vs SKM vs kidney)
Lymphoid profiles are **conserved** across heart, skeletal muscle, and kidney; **myeloid profiles are not.** Cardiac-specific macrophage subsets absent from both comparators: monocyte-derived MP, LYVE1⁺ MP1, DOCK4⁺ MP1–2, MP_AgP — with LYVE1⁺ MP2–3 additionally divergent vs SKM/kidney. This is a clean example of the `organ_specific_ec_program_retention` logic applied to myeloid rather than endothelial identity.

---

## Conduction System / Neuronal Cells (3,961 cells; `NRXN1`, `NRXN3`, `KCNMB4`)

| Cluster | Signature | Note |
|---|---|---|
| **NC1** (75–80%) | basal; `LGI4` | LGI4 = glia/axon myelination cue |
| **NC2**, **NC4** | `PRKG1⁺` | NC2 co-expresses FB genes; NC4 co-expresses CM genes |
| **NC3** | overlaps EC signature | possible contamination/doublet — flagged |
| **NC5** | `LGR5⁺`, `PPP2R2B⁺` (smFISH), `LSAMP`, `LPL` | Wnt/GPCR/stem; outflow-tract CM differentiation; **arrhythmogenic-region link** |
| **NC6** | `MBP`, `PRX`, `MPZ` | **Schwann-like** peripheral glia |

NC2/NC3/NC4 mixed signatures are the kind of hybrid artifact the catalog already tracks under `doublet_heterotypic_artifacts`.

---

## Adipocytes (4 subclusters; `GPAM`, `FASN`, `ADIPOQ`, `LEP^lo`)

- **ADIP1** — PPAR pathways, lipid/lipoprotein metabolism, lipolysis
- **ADIP2** — ECM `LAMA2`, `IGFBP7`, `FBN1` (fibrillin-1/asprosin); **putative fibrogenic adipocyte precursor**
- **ADIP3** — inflammatory / cytokine-responsive program

---

## Disease Relevance

### SARS-CoV-2 Entry Machinery
`ACE2^hi` in **pericytes > fibroblasts > cardiomyocytes**; vCM ≈2× atrial CM. `TMPRSS2` is **absent** in pericytes, FBs and CMs, with `CTSB`/`CTSL` low but higher in CMs — pointing to a **cathepsin-mediated, TMPRSS2-independent** entry route in cardiac vasculature. smFISH: `DCN⁺` FB and `DCN⁺KCNJ8⁺` pericytes express ACE2 in RV tissue. ACE2 correlates with `AGTR1` (RAAS coupling). This slots directly into the cataloged `lung_respiratory_virus_receptor_mapping` feature, extending the receptor map to the myocardium.

### GWAS Cell-Type Enrichment (MAGMA, FDR <10%)
| Trait | Cell type | Genes |
|---|---|---|
| Atrial fibrillation | **vCM3** | `CAV1`, `CAV2`, `PRRX1` |
| PR interval | **vCM3 + aCM5** | `SCN5A`, `CAV1`, `ARHGAP24`, `MEIS1`, `TBX5`, `TTN` |
| QRS duration | **NC2** | `PRKCA`, `CEP85L`, `SLC35F1`, `SIPA1L1`, `KLF12`, `FADS2` |
| CAD & hypertension | broad | SMC, FB, EC |

---

## Assays & Analytical Toolkit

10x 3' scRNA-seq + snRNA-seq; CD45⁺ magnetic enrichment; deep generative variational autoencoder for integration/dimension reduction; CellPhoneDB; RNA velocity (velocyto/scVelo); Visium spatial co-occurrence; multiplex smFISH (RNAscope v1/v2); MAGMA GWAS enrichment; logistic-regression cross-tissue classification.

## Explicit Caveats (authors' own)
1. **Capture-source bias** — CMs excluded from scRNA-seq; ECs under-represented in nuclear libraries.
2. **Surgical sampling bias** — donor hearts sampled at limited regions; valves, papillary muscle, and full conduction system incompletely sampled.
3. **Unverified spatial claims** — EC6_ven ↔ SMC2_art and the venous `DLL1–NOTCH3` pairing lack in vivo spatial confirmation.
4. **Pericyte→EC transition (PC3_str)** is RNA-velocity-based and explicitly controversial.
5. **TIMD4⁻ status** of LYVE1⁺ resident-like MPs contradicts the standard murine resident-macrophage signature.
6. Donor age/sex/ancestry ranges are narrow; NC3/EC9/EC10 hybrid clusters require artifact handling.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "litvinukova2020_adult_human_heart_cell_atlas",
    "action": "create",
    "title": "Adult Human Heart Cell Atlas — 14 Hearts, 6 Regions, 487,106 Cells/Nuclei (Litviňuková 2020)",
    "cl_id": null,
    "parent": null,
    "notes": "487,106 cells+nuclei from 14 adult hearts across LA/RA/LV/RV/apex/septum: 363,213 snRNA-seq + 45,870 scRNA-seq + 78,023 CD45+-enriched cells; 10x 3' DEG; 11 major types; validated by RNAscope smFISH and Visium; SKM and kidney comparators; MAGMA GWAS enrichment."
  },
  {
    "type": "assay",
    "id": "cd45_enrichment_cardiac_scrnaseq_workflow",
    "action": "create",
    "title": "Complementary Cell/Nucleus Library Design with CD45+ Enrichment (snRNA-seq for CM; scRNA-seq for EC/immune)",
    "cl_id": null,
    "parent": null,
    "notes": "10x Chromium 3' workflow pairing whole-tissue nuclei (unbiased, only route to large CMs) with whole-tissue cells and CD45+ magnetically enriched cells; modality-stratified recovery bias is the central design constraint (CM excluded from scRNA; EC under-recovered in nuclei)."
  },
  {
    "type": "cell_identity",
    "id": "ventricular_cardiomyocyte_vcm1_lv_enriched",
    "action": "create",
    "title": "Ventricular Cardiomyocyte vCM1 — LV-Enriched State (MYH7+ MYL2+ IRX3/5/6+ HEY2+ MASP1+ PRDM16+ PCDH7+ SMYD2+; 63.9% LV vs 36.7% RV)",
    "cl_id": null,
    "parent": "ventricular_cardiomyocyte",
    "notes": "LV-dominant ventricular cardiomyocyte state; first-heart-field origin; pan-ventricular sarcomere program TTN/MYBPC3/TNNT2 plus RYR2/PLN/SLC8A1 calcium handling."
  },
  {
    "type": "cell_identity",
    "id": "ventricular_cardiomyocyte_vcm2_rv_prelid2_myh6",
    "action": "create",
    "title": "Ventricular Cardiomyocyte vCM2 — RV-Enriched PRELID2hi MYH6-high State (CDH13+; 39.9% RV vs 9.1% LV)",
    "cl_id": null,
    "parent": "ventricular_cardiomyocyte",
    "notes": "Right-ventricle-enriched; highest MYH6 among vCM clusters; PRELID2 validated by smFISH; second-heart-field-associated chamber asymmetry."
  },
  {
    "type": "cell_identity",
    "id": "ventricular_cardiomyocyte_vcm3_smc_like_stress",
    "action": "create",
    "title": "Ventricular Cardiomyocyte vCM3 — SMC-Like / Retinoic-Acid-Responsive Stress State (MYH9+ NEXN+ CNN1+; ANKRD1+ FHL1+ XIRP1/2+ DUSP27+)",
    "cl_id": null,
    "parent": "ventricular_cardiomyocyte",
    "notes": "Shares transcriptional profile with aCM3; second-heart-field signature; FHL1 smFISH-validated; MAGMA atrial-fibrillation and PR-interval GWAS enrichment localizes here (CAV1, CAV2, PRRX1)."
  },
  {
    "type": "cell_identity",
    "id": "ventricular_cardiomyocyte_vcm4_mitochondrial_high_workload",
    "action": "create",
    "title": "Ventricular Cardiomyocyte vCM4 — Mitochondrial / High-Workload State (NDUFB11+ NDUFA4+ COX7C+ COX5B+ CRYABhi PLNhi)",
    "cl_id": null,
    "parent": "ventricular_cardiomyocyte",
    "notes": "Oxidative-phosphorylation-high, CRYAB-high chaperone state; cardiac analogue of the ventricular metabolic pole; parallels the metabolic aCM4 atrial cluster."
  },
  {
    "type": "cell_identity",
    "id": "ventricular_cardiomyocyte_vcm5_conduction_like",
    "action": "create",
    "title": "Ventricular Cardiomyocyte vCM5 — Rare Conduction/Electrophysiology-Like State (~1%; DLC1+ EBF2+ SOX5+ EBF1+ KCNAB1+)",
    "cl_id": null,
    "parent": "ventricular_cardiomyocyte",
    "notes": "Neuronal-adjacent transcriptional program (SOX5/EBF1/EBF2) with KCNAB1 potassium channel; putative conduction-system contribution; mirrors aCM5."
  },
  {
    "type": "cell_identity",
    "id": "ventricular_cardiomyocyte",
    "action": "create",
    "title": "Ventricular Cardiomyocyte (MYH7+ MYL2+ IRX3/5/6+ HEY2+ MASP1+ PRDM16+; TTN+ MYBPC3+ TNNT2+ RYR2+ PLN+ SLC8A1+)",
    "cl_id": null,
    "parent": "cardiomyocyte",
    "notes": "49.2% of ventricular nuclei; resolved into vCM1-vCM5; IRX/HEY2 ventricular patterning TFs; female ventricles contain 56+/-9% vCM vs 47+/-11% male (P=0.03)."
  },
  {
    "type": "cell_identity",
    "id": "atrial_cardiomyocyte_acm2_hamp_ra_asymmetric",
    "action": "create",
    "title": "Atrial Cardiomyocyte aCM2 — RA-Asymmetric HAMPhi State (HAMP >50% RA vs 3% LA CM; SLIT3+ ALDH1A2+ BRINP3+ GRXCR2+)",
    "cl_id": null,
    "parent": "atrial_cardiomyocyte",
    "notes": "Strongest right/left atrial asymmetry in the atlas; iron/hepcidin-axis HAMP expression; shares second-heart-field signature with aCM3 and vCM3."
  },
  {
    "type": "cell_identity",
    "id": "atrial_cardiomyocyte_acm3_cnn1_second_heart_field",
    "action": "create",
    "title": "Atrial Cardiomyocyte aCM3 — CNN1hi Second-Heart-Field State (retinoic-acid and SMC-like program; mirrors vCM3)",
    "cl_id": null,
    "parent": "atrial_cardiomyocyte",
    "notes": "CNN1 validated by smFISH; aCM2/aCM3/vCM3 trio carries the second-heart-field origin signature."
  },
  {
    "type": "cell_identity",
    "id": "atrial_cardiomyocyte_acm4_nppa_metabolic",
    "action": "create",
    "title": "Atrial Cardiomyocyte aCM4 — NPPAhi Metabolic State (mirrors ventricular vCM4 mitochondrial pole)",
    "cl_id": null,
    "parent": "atrial_cardiomyocyte",
    "notes": "Natriuretic-peptide-high with oxidative metabolism profile paralleling vCM4."
  },
  {
    "type": "cell_identity",
    "id": "atrial_cardiomyocyte",
    "action": "create",
    "title": "Atrial Cardiomyocyte (ALDH1A2+ ROR2+ SYNPR+ TTN+ MYBPC3+ TNNT2+; aCM1-acM5)",
    "cl_id": null,
    "parent": "cardiomyocyte",
    "notes": "30.1% of atrial nuclei; pan-atrial retinoic-acid (ALDH1A2) and Wnt (ROR2) signature; second-heart-field dominated; aCM5 contributes to PR-interval GWAS enrichment."
  },
  {
    "type": "cell_identity",
    "id": "cardiomyocyte",
    "action": "create",
    "title": "Cardiomyocyte (pan-CM: TTN+ MYBPC3+ TNNT2+ RYR2+ PLN+ SLC8A1+)",
    "cl_id": null,
    "parent": null,
    "notes": "Largest parenchymal compartment; recoverable only by snRNA-seq (size exclusion from droplet scRNA); parent node for atrial_cardiomyocyte and ventricular_cardiomyocyte lineages."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_capillary_rgcc_ca4_cardiac",
    "action": "create",
    "title": "Cardiac Capillary Endothelial Cell (EC1-3_cap; 57.4% of cardiac EC; RGCC+ CA4+; PECAM1+ CDH5+ VWF+)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Dominant cardiac endothelial population; shares most arterial/venous CellPhoneDB interactions implying a gradual arteriovenous axis rather than discrete EC states."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_immune_cx3cl1_ccl2_cardiac",
    "action": "create",
    "title": "Cardiac Immune-Interacting Capillary EC (EC4_immune; CX3CL1+ CCL2+ IL6+ ICAM1+; antigen-presenting)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Leukocyte-recruiting, antigen-presenting cardiac capillary state; convergent with the cataloged IFNg-endothelial feedforward antigen-presentation loop."
  },
  {
    "type": "feature",
    "id": "cardiac_arteriovenous_notch_jag_interaction_axis",
    "action": "create",
    "title": "Cardiac Arteriovenous NOTCH-JAG Interaction Axis (arterial EC5_art-JAG1 -> SMC2_art NOTCH1/2/3/4; venous EC6_ven-DLL1 -> SMC1_basic NOTCH3; unverified in vivo)",
    "cl_id": null,
    "parent": null,
    "notes": "CellPhoneDB with Visium co-occurrence support for JAG1/NOTCH2 in arterial pairs; the venous DLL1-NOTCH3 pairing is unexpected and flagged as spatially unconfirmed; capillary ECs share both programs, supporting a continuous arteriovenous gradient. Cardiac homologue of the cataloged SAEndo-to-SAMes JAG-NOTCH3 fibrotic axis."
  },
  {
    "type": "feature",
    "id": "cardiac_macrophage_cd74_mif_fibroblast_axis",
    "action": "create",
    "title": "Cardiac CD74-MIF Macrophage-to-FB4 Axis (LYVE1+ / monocyte-derived / MP_AgP -> FB4; Visium-confirmed FN1+ LYVE1+ CD74+ MIF co-expression in LV)",
    "cl_id": null,
    "parent": null,
    "notes": "Ligand-receptor interaction whose inhibition is linked to fibrosis/damage in other organs; paired with FB4 FN1/COL4A1/TNC-integrin signalling to cardiomyocytes with chamber-specific differences."
  },
  {
    "type": "feature",
    "id": "cardiac_sars_cov2_ace2_pericyte_fibroblast_tmprss2_independent_route",
    "action": "create",
    "title": "Cardiac SARS-CoV-2 Entry Route — ACE2hi Pericytes > Fibroblasts > Cardiomyocytes with TMPRSS2 Absence (cathepsin CTSB/CTSL route; ACE2-AGTR1 RAAS coupling)",
    "cl_id": null,
    "parent": null,
    "notes": "TMPRSS2 absent in pericytes, fibroblasts and CMs; CTSB/CTSL low but higher in CMs; smFISH confirms ACE2 in DCN+ fibroblasts and DCN+KCNJ8+ pericytes in RV; vCM ACE2 ~2x atrial CM; extends the cataloged lung respiratory-virus receptor map to myocardium."
  },
  {
    "type": "feature",
    "id": "cardiac_vcm_fb_abundance_anticorrelation_sex_difference",
    "action": "create",
    "title": "Cardiomyocyte-Fibroblast Abundance Anti-Correlation and Female vCM Enrichment (female ventricles 56+/-9% vCM vs male 47+/-11%, P=0.03; r=-0.8 vs -0.4)",
    "cl_id": null,
    "parent": null,
    "notes": "Nuclei-based compositional analysis across 14 hearts; pericytes-SMC fractions correlate positively; regional and sex-stratified composition framework for the atlas."
  }
]
```