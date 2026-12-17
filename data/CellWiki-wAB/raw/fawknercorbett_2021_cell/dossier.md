# Fawkner-Corbett et al. 2021 — Human Fetal Intestinal Development Atlas (Dossier)

## 1. Study Scope & Design

Fawkner-Corbett et al. (Cell, 2021) generated the first **spatiotemporal single-cell atlas of human intestinal development**, profiling **8–22 post-conceptual weeks (PCW)** across **77 intestinal samples from 17 embryos**, yielding **76,592 cells** by droplet scRNA-seq. Crucially, the study used **full-thickness intestinal tissue** (not mucosal biopsies), capturing all wall compartments — epithelium, mesenchyme, vasculature, muscle, mesothelium and immune — so that the *entire* developing gut wall could be assembled into a single reference. Spatial architecture was anchored by spatial transcriptomics (ST) on 8 tissue sections from 5 samples (12 PCW n=5; 19 PCW n=1; adult n=2), deconvolved against reference adult epithelial (Parikh 2019; Wang 2020), stromal (Kinchen 2018) and immune (Smillie 2019) datasets. An interactive portal (STAR-FINDer) accompanies the data.

Two analytical layers structure the paper: (1) **compartment/cluster taxonomy** — 9 compartments and 101 clusters; and (2) **regulatory-network inference** — 464 transcription-factor modules, of which 306 vary over time and 44 vary by location, yielding developmental regulators such as ARID3A (epithelium), TCF21 (fibroblasts), PAX4 (EECs) and FOXD1 (terminal ileum).

## 2. Compartment Architecture

Nine compartments were resolved: **epithelial, fibroblast, endothelial, pericyte, neural (ENS), muscularis, mesothelium, myofibroblast, immune**, comprising 101 clusters. Non-epithelial compartments contributed 78 clusters (16 fibroblast, 4 myofibroblast, 2 mesothelial, 12 EC, 8 pericyte, 13 neural, 12 immune, 11 muscle), confirming that mesenchyme is the dominant, most heterogeneous compartment of the fetal gut wall.

## 3. Epithelial Compartment (17,622 cells)

The epithelium spans **absorptive** (enterocytes, BEST4/OTOP2 cells), **secretory** (EECs, goblet, secretory progenitors), **undifferentiated** (proximal/distal TA) and **stem** (proximal/distal ISC) states. A central finding is **proximodistal (SI vs colon) divergence established *before* crypt formation**, marked by CCL25 (proximal) and APOE (distal). Mature absorptive/secretory cells are rare before 12 PCW, with composition adult-like thereafter.

- **Stem-like progenitors (SI, <12 PCW)** — VTN^hi, *low* LGR5, ONECUT2, GATA4 (SI-restricted, lost post-12 PCW), TF^hi. LGR5 is diffuse pre-12 PCW and only localises to crypt base later (ISH-confirmed); ISCs remain ~18–22% of epithelial cells post-19 PCW versus 3–4% in adult, with the ASCL2 module increasing over time.
- **Secretory lineage** — arises by 12 PCW; 11 secretory clusters including EEC subtypes A/M, D, enterochromaffin (I/L/N), early SI Paneth cells and NEUROG3+ progenitors. Colonic enterochromaffin cells (from 12 PCW) are wired to inhibitory motor neurons via TPH1–HTR2B.
- **BEST4/OTOP2 cells** — present from the earliest timepoints, transcriptionally distinct pre-crypt, with constant frequency independent of crypt–villus units; predicted VIP→VIPR1 interaction with inhibitory motor neurons.
- **Distal/proximal ISC programs** — distal LEFTY1 vs proximal FOXD1 early programs; LEFTY1→ACVR2B as a putative neural interaction.

## 4. Stromal, Vascular and Muscular Compartments

- **Mesenchymal / lamina propria fibroblasts (24,081 cells; largest compartment)** — 16 clusters organised by the Kinchen S1–S4 nomenclature with temporal, locational and cycling subdivisions. **S1** = bulk submucosal structural cells (H&E-validated). **S2** = peri-cryptal telocytes (F3, NPY, FOXL1); three S2 clusters express TGF-β superfamily (BMP2/4/5) and non-canonical WNT (WNT5A/5B) plus DLL1–NOTCH2 and NRG1; **885 DEGs between terminal ileum and colon S2** (colon POSTN, TI PDGFRA) show locational identity precedes villus/crypt formation; F3 hillocks rise with villi (IHC at 11/15/20 PCW). **S3** = the major in-utero primitive population (HAND1, WNT4, DLK1 + C7/CCDC80), proliferative-enriched, ST-adjacent to vasculature and clustering around large vessels in adult — interpreted as **vasculature-niche cells**; trajectory branch point is immature S3 → S3 vs S1/2/4, governed by NR2F1. **S4** = two clusters (CCL19, CCL21, CXCL13) rising with development, absent pre-12 PCW, SI-specific, the *sole* intestinal source of RANKL/TNFSF11, and interacting with ILC3 via VCAM1–ITGB7, IL7–IL7R and CCL19/CCL21–CCR7.
- **Myofibroblasts** — mature myofibroblasts appear at **16 PCW** (marker RSPO2); progenitors form a gradient spectrum from fibroblasts and pericytes, occupying adjacent/overlapping layers to transitional stromal cells by 19 PCW.
- **Endothelial cells & pericytes** — venous, arterial and lymphatic ECs; small→large vessel transition over time governed by HEY1 and SOX13. Pericyte subtypes include angiogenesis drivers (PRRX1, THBS4, ANGPT2) with ANGPT2–TIE1 EC–pericyte cross-talk (IHC-confirmed). Pericytes lag behind ECs developmentally: early cycling progenitors share features with fibroblasts and primitive ACTA2+ cells, suggesting a **fibroblast→pericyte transition** followed by a WNT6+ pericyte proliferation–differentiation wave.
- **ENS & muscularis** — neuronal and glial progenitors are present at the earliest timepoint (5 glial + 7 neuron clusters); granule-patterned myenteric plexuses with RET confirmed by ST. Eleven iSMC clusters with PLPP2+ smooth-muscle progenitors → ACTA2+ differentiated cells, PDGFRA+ interstitial cells and interstitial cells of Cajal. Inner and outer muscle (IM, OM) are both present by 10 PCW, with colonic muscularis lagging proximally and differentiated MM/OM/IM largely after 12 PCW. TFs: KLF7 (muscle), TWIST2 (interstitial/OM), FOXF2 (IM-specific).
- **Mesothelium** — pre-myofibroblast WNT2B source; RSPO3 (mesothelium/muscularis → LGR5 ISCs) is high before 12 PCW and declines with depth, forming a **"moving gradient"** delivered sequentially by different cell types.

## 5. Immune Compartment (2,199 cells)

Six lineages — macrophage, monocyte, dendritic, eosinophil, adaptive, ILC — more prevalent in SI (3–8%) than colon (1–2.5%) and rare before the end of the first trimester. Myeloid cells dominate <10 PCW; at **12 PCW** there is influx of naive CD4+/CD8+ T cells, NK, ILC1 and ILC3. **ILC3 cells (IL7RA+ ID2+) are LTi-like** and reach up to 30% of immune cells in late samples, forming the lymphoid-tissue-organiser niche with S4 fibroblasts. A colonic-specific glial population is the **sole developmental source of GFRA3**, expanding at 15 PCW as lymphoid-associated glia. In adult ST, submucosal lymphoid follicles co-localise S4 + B/T/myeloid with CCR7/CCL19.

## 6. Morphogen Gradients & Spatial Patterning

The study catalogues **11 cell-type-specific and 13 spatially co-localising morphogen modules** across EGFR, FGF, Hedgehog, HIPPO, NOTCH, RTK, TGF-β and WNT families. Spatial module 3 (EC/pericyte/fibroblast) lies deep, while the epithelial Hedgehog module (IHH, LRP5) sits near the lumen. The WNT2B/RSPO2 myofibroblast module is diffuse at 12 PCW and localises later, while mesothelial WNT2B and RSPO3 gradients shift across depth — supporting a **spatiotemporally moving morphogen gradient** model.

## 7. Disease Gene Mapping

**749 HPO-curated disease genes** were mapped: pan-epithelial SPINT2 and distal-enterocyte DGAT1 (congenital diarrhoea); SOX10 and RET in ENS/lymphoid-associated glia (Hirschsprung's disease, AUC 0.814); HMGA2 in pre-12 PCW glial and IM progenitors (malrotation, 12q14 microdeletion); and NXN in early inhibitory motor neurons (omphalocele, Robinow syndrome).

## 8. Caveats & Technical Notes

Fetal scRNA-seq proportions differ from adult tissue (e.g., LGR5 is low pre-12 PCW); there is no individual-sample replication, randomisation, blinding or pre-specified power calculation. Multiplexing used oligonucleotide-tagged antibodies (TotalSeq + in-house tags; early-gestation samples required in-house tags), with a small fraction of multiplets/negative cells. Cycling (G2M/S) and G1 cells differ in mRNA detection and are accounted for in abundance comparisons. Trajectory inference combined Monocle and RNA velocity; TF modules were scored by AUC to map onto spatial and compartment structure.

```json entity-manifest
[
  {
    "type": "context",
    "id": "fawknercorbett2021_human_fetal_intestine_atlas",
    "action": "create",
    "title": "Human Fetal Intestinal Spatiotemporal Atlas — scRNA-seq + Spatial Transcriptomics (Fawkner-Corbett 2021; 8–22 PCW, 76,592 cells, 17 embryos, 77 samples, 101 clusters)",
    "cl_id": null,
    "parent": null,
    "notes": "Full-thickness fetal gut wall across 9 compartments (epithelial, fibroblast, endothelial, pericyte, neural, muscularis, mesothelium, myofibroblast, immune); ST on 8 sections/5 samples; deconvolution against adult Parikh/Wang/Kinchen/Smillie references; STAR-FINDer portal; 464 TF modules (306 time-varying, 44 location-varying)."
  },
  {
    "type": "cell_identity",
    "id": "fetal_intestinal_stem_progenitor_vtn_onecut2_gata4",
    "action": "create",
    "title": "Fetal Small-Intestinal Stem-Like Progenitor (<12 PCW; VTN-hi, LGR5-low, ONECUT2+ GATA4+ SI-restricted TF-hi; progresses to early enterocyte)",
    "cl_id": "CL:0002250",
    "parent": "intestinal_stem_cell_lgr5",
    "notes": "Diffuse/low LGR5 pre-12 PCW with later crypt-base localisation (ISH-confirmed); GATA4 lost post-12 PCW; ASCL2 module increases with time; ISCs remain 18–22% of epithelium post-19 PCW vs 3–4% adult."
  },
  {
    "type": "cell_identity",
    "id": "colon_best4_enterocyte_otop2_otop3_ca7",
    "action": "update",
    "title": "BEST4+ OTOP2+ OTOP3+ CA7+ Enterocyte (pH-sensing / bicarbonate-balance absorptive subset) — present from earliest fetal timepoints, crypt-villus-independent",
    "cl_id": "CL:0000584",
    "parent": "intestinal_enterocyte",
    "notes": "Existing page reused; Fawkner-Corbett 2021 adds fetal ontology: transcriptionally distinct pre-crypt, constant frequency over time, predicted VIP→VIPR1 interaction with inhibitory motor neurons."
  },
  {
    "type": "cell_identity",
    "id": "fibroblast_col15a1_progenitor",
    "action": "update",
    "title": "COL15A1+ Peri-Epithelial Fibroblast Progenitor (c03-COL15A1) — corresponds to fetal S2 peri-cryptal telocyte (F3+ NPY+ FOXL1+; BMP2/4/5 + WNT5A/5B + DLL1-NOTCH2)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Existing page reused; Fawkner-Corbett 2021 places the peri-cryptal telocyte (S2) in fetal gut, shows 885 TI-vs-colon DEGs (POSTN/DGAT1 vs PDGFRA) and F3+ hillocks rising with villi (IHC 11/15/20 PCW)."
  },
  {
    "type": "context",
    "id": "fawknercorbett2021_fetal_gut_spatial_transcriptomics",
    "action": "create",
    "title": "Fetal Gut Spatial Transcriptomics Sub-Atlas (8 sections / 5 samples; 12 PCW n=5, 19 PCW n=1, adult n=2) — deconvolved against Parikh/Wang/Kinchen/Smillie adult references",
    "cl_id": null,
    "parent": "fawknercorbett2021_human_fetal_intestine_atlas",
    "notes": "Spatial anchoring of 13 morphogen co-localisation modules, myenteric plexuses with RET, adult submucosal lymphoid follicles (S4 + B/T/myeloid; CCR7/CCL19), and F3 hillocks."
  },
  {
    "type": "cell_identity",
    "id": "fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche",
    "action": "create",
    "title": "Fetal S3 Stromal Progenitor (HAND1+ WNT4+ DLK1+ + C7/CCDC80; proliferative-enriched; vasculature-niche cells clustering around large vessels; S3→S3 vs S1/2/4 branch point, NR2F1-driven)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Major/heterogeneous in-utero stromal population; ST-adjacent to vasculature; complement components; proposed progenitor of pericyte/myofibroblast/fibroblast streams."
  },
  {
    "type": "cell_identity",
    "id": "fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut",
    "action": "create",
    "title": "Fetal Intestinal S4 Lymphoid-Associated Fibroblast (CCL19+ CCL21+ CXCL13+; POSTN+ F3+ PDGFRA+ BMP5+ signature retained; SOLE intestinal RANKL/TNFSF11 source)",
    "cl_id": "CL:0000057",
    "parent": "mlto_cxcl13_mesenchymal_lymphoid_organizer",
    "notes": "SI-restricted, absent pre-12 PCW; increasing with development; interacts with IL7RA+ ID2+ LTi-like ILC3 via VCAM1–ITGB7, IL7–IL7R and CCL19/CCL21–CCR7; co-localises with B/T/myeloid in adult submucosal lymphoid follicles."
  },
  {
    "type": "feature",
    "id": "fetal_gut_proximodistal_identity_precrypt_formation",
    "action": "create",
    "title": "Proximodistal (SI vs Colon) Identity Established Before Crypt Formation (CCL25/APOE markers; 885 DEGs in S2; distal LEFTY1 vs proximal FOXD1/F3 programs)",
    "cl_id": null,
    "parent": null,
    "notes": "Regional identity precedes villus/crypt morphogenesis; distal LEFTY1→ACVR2B putative neural interaction; colon POSTN vs TI PDGFRA; BMP3 early colonic POSTN."
  },
  {
    "type": "cell_identity",
    "id": "ens_glia_colonic_gfra3_lymphoid_associated",
    "action": "create",
    "title": "Colonic-Specific GFRA3+ Lymphoid-Associated Enteric Glial Cell (sole developmental source of GFRA3; expands at 15 PCW near lymphoid follicles)",
    "cl_id": "CL:0000255",
    "parent": "ens_glia",
    "notes": "Colonic-restricted enteric gliogenesis linked to lymphoid organogenesis; SOX10/RET-locus context (Hirschsprung's AUC 0.814); expanding at 15 PCW."
  },
  {
    "type": "cell_identity",
    "id": "muscularis_smooth_muscle_progenitor_plpp2",
    "action": "create",
    "title": "Fetal Intestinal Smooth-Muscle Progenitor (PLPP2+ → ACTA2+ differentiated; 11 iSMC clusters; IM and OM both by 10 PCW; TFs KLF7/TWIST2/FOXF2)",
    "cl_id": "CL:0000192",
    "parent": "smooth_muscle_cell",
    "notes": "Colonic muscularis lags proximal; differentiated MM/OM/IM largely after 12 PCW; FOXF2 IM-specific (mouse thin-walled colon/hypoganglionosis); includes PDGFRA+ interstitial cells and interstitial cells of Cajal."
  },
  {
    "type": "cell_identity",
    "id": "pericyte_angpt2_tie1_ec_crosstalk_fetal_gut",
    "action": "create",
    "title": "Fetal Intestinal Pericyte (PRRX1+/THBS4+/ANGPT2+ angiogenesis drivers; developmental lag behind ECs; fibroblast→pericyte transition then WNT6+ proliferation-differentiation wave; ANGPT2–TIE1 EC cross-talk)",
    "cl_id": "CL:0000669",
    "parent": "pericyte",
    "notes": "8 pericyte clusters; EC–pericyte ANGPT2–TIE1 IHC-confirmed at vessels; early cycling progenitors share features with fibroblasts and primitive ACTA2+ cells."
  },
  {
    "type": "feature",
    "id": "fetal_gut_moving_morphogen_gradient_rspo3_wnt2b",
    "action": "create",
    "title": "Moving Morphogen Gradient Model — RSPO3/WNT2B Delivered Sequentially by Mesothelium → Myofibroblast → Muscularis (11 cell-type-specific + 13 spatially co-localising modules)",
    "cl_id": null,
    "parent": null,
    "notes": "RSPO3 high before 12 PCW and declining with depth (signals LGR5 ISCs); WNT2B/RSPO2 myofibroblast module diffuse at 12 PCW then localises; epithelial Hedgehog module (IHH/LRP5) near lumen; spatial module 3 (EC/pericyte/fibroblast) deep."
  },
  {
    "type": "feature",
    "id": "fetal_gut_immune_influx_12pcw_lti_ilc3_niche",
    "action": "create",
    "title": "Fetal Gut Immune Influx at 12 PCW — Naive CD4+/CD8+ T, NK, ILC1, ILC3 (IL7RA+ ID2+ LTi-like, up to 30% of late immune cells); Myeloid enrichment <10 PCW",
    "cl_id": null,
    "parent": null,
    "notes": "2,199 immune cells, 6 lineages; SI 3–8% vs colon 1–2.5%; rare before end of first trimester; ILC3–S4 fibroblast LTi niche (VCAM1-ITGB7, IL7-IL7R, CCL19/CCL21-CCR7)."
  },
  {
    "type": "feature",
    "id": "fetal_gut_hpo_disease_gene_mapping",
    "action": "create",
    "title": "Fetal Gut HPO Disease-Gene Mapping — 749 Curated Genes (SPINT2, DGAT1 congenital diarrhoea; SOX10/RET Hirschsprung's AUC 0.814; HMGA2 malrotation; NXN omphalocele/Robinow)",
    "cl_id": null,
    "parent": null,
    "notes": "Pan-epithelial SPINT2; distal-enterocyte DGAT1; SOX10/RET in ENS and lymphoid-associated glia; HMGA2 in pre-12 PCW glial and IM progenitors (12q14 microdeletion); NXN in early inhibitory motor neurons."
  },
  {
    "type": "assay",
    "id": "scrna_10x_3p_antibody_hashtag_multiplex_fetal_gut",
    "action": "create",
    "title": "10x 3' scRNA-seq with Oligonucleotide-Tagged Antibody Multiplexing (TotalSeq + in-house hashtags; early-gestation samples required in-house tags) + Monocle/RNA-velocity trajectory",
    "cl_id": null,
    "parent": null,
    "notes": "Full-thickness fetal gut dissociation; 77 samples/17 embryos; cycling (G2M/S) vs G1 mRNA-detection difference accounted for in abundance comparisons; small multiplet/negative-cell fraction; TF-module AUC scoring for spatial/compartment mapping."
  }
]
```