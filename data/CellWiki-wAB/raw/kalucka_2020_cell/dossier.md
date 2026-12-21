# CellWiki v3 Dossier — Kalucka et al. 2020: Single-Cell Transcriptome Atlas of Murine Endothelial Cells

## 1. Source & Scope

Kalucka, J., et al. (2020). *Single-Cell Transcriptome Atlas of Murine Endothelial Cells*. **Cell** 180(4):764–779. DOI 10.1016/j.cell.2020.01.015 (IF 45.5; weight 42.5).

A 10x Genomics single-tube scRNA-seq survey of **>32,000 endothelial cells (ECs)** isolated from **11 healthy adult mouse tissues** (39,182 sequenced; 32,567 retained at 83% on Pecam1/Cdh5 gating), resolving **78 EC subclusters** organized into an artery→capillary→vein pseudotime continuum plus tissue-restricted specializations. Lymphatic ECs were sorted and pooled separately from blood vascular ECs. Average depth: 86,766 reads/cell, 93% saturation, 1,308 genes/cell. Public webtool: `vibcancer.be/software-tools/ec-atlas`.

**Central organizing result:** hierarchical clustering of all 78 subclusters groups by **tissue of origin**, not by vessel type — tissue context dominates EC identity; vascular-bed markers are conserved while capillary ECs are the most plastic, tissue-adapted compartment. This directly contrasts with the CS7/embryonic atlas-style identity framing, and makes this paper the reference taxonomy for adult murine bulk-vascular EC subtypes (brain, lung, heart, liver, spleen, small intestine/colon, skeletal muscle, kidney, testis).

## 2. Isolation, QC & Lineage Hygiene

Positive selection on **Pecam1 (CD31) + Cdh5 (VE-cadherin)**; exclusion of Acta2 (SMC), Col1a1 (fibroblast), Hba-a1/Hba-a2/Hbb-bs (RBC), Pdgfrb (pericyte), Ptprc (CD45). LECs (Prox1+/Lyve1+) segregated from BECs. Clustering: Seurat graph-based (res n=1, k=10); DE by limma; markers by rank-product; GSVA against 615 MSigDB vascular gene sets; SCENIC regulons (~835 cells/tissue, RcisTarget mm9); pseudotime.

**Validation:** double immunostaining (CD105/CD31 + AQP7, ESM1, ISG15, MKI67). This is the paper's only protein-level confirmation, and it anchors three of the paper-specific novel states below (Aqp7+ gut capillary, Esm1+ choroid plexus, Isg15+ interferon-EC).

## 3. Vascular-Bed Axis (Conserved Program)

Pseudotime runs **artery → capillary → vein**. Large-conduit ECs share Vwf and Vcam1 at trajectory poles. Brain (the deepest-resolved bed) yields the canonical end-to-end series:

| Bed state | Brain markers |
|---|---|
| Arterial | Gkn3, Hey1 |
| Large artery | Fbln5, Cytl1 |
| Capillary-arterial (arteriolar) transition | Tgfb2, Glul |
| Capillary | Mfsd2a, Rgcc |
| Capillary-venous (venular) transition | Tfrc, Car4 |
| Vein | Slc38a5 |
| Large vein | Lcn2 |

Nomenclature is explicitly **"capillary-arterial" = arteriolar** and **"capillary-venous" = venular**. Conserved marker density: arteries/veins/lymphatics are marker-rich and conserved across >80% of tissues (median rank <35); capillaries are mostly tissue-specific (>65% threshold) — the mechanistic rationale for the "capillary ECs are most plastic" conclusion.

## 4. Tissue-Specific Functional Signatures (GSVA)

- **Brain / testis** — transmembrane transport (blood–tissue barrier); glucose (Slc2a1), AA (Slc3a2, Slc7a5), FA (Bsg)
- **Liver / spleen** — scavenging, immunoregulation; cholesteryl metabolism (spleen)
- **Colon / small intestine** — basement membrane/collagen deposition, VEGF signaling, EC migration (gut vascular barrier)
- **Heart / skeletal muscle** — membrane transport, redox homeostasis, lipid uptake/metabolism (oxidative microenvironment)
- **Lung** — immunoregulatory, MHC class II (immune surveillance); cAMP metabolism
- **Kidney** — interferon-activated signaling

Tissue-*unique* lead markers: **Pglyrp1** (brain), **Lcn2** (testis), **Tmem100** (lung). Conserved ≥2-tissue markers: **Fabp4, Aqp7, Nkx2-3**. Hierarchical pairings: brain↔testis; liver↔spleen; SI↔colon; soleus↔EDL↔heart.

**SCENIC tissue-defining regulons:** Foxq1 (brain), Hoxd9 (testis), Foxf1 (lung), Pparg (muscle), Gata4 (liver), Gata6/Nr5a1/Nfic (spleen).

**Metabolic arm:** 1,180 metabolic genes reproduce the same tissue clustering. Intra-tissue bed-specific metabolic genes: brain Alpl (arterial), Glul (capillary), Car4 (vein/capillary/IFN-EC) — with choroid plexus the exception; liver Nt5c3 (artery), Aass (capillary), Ptgs1 (vein); lung veins distinct.

## 5. Specialized & Unexpected EC Phenotypes (Novel States)

**Aqp7+ intestinal capillaries** (5.6–23.2%; subclusters **C5, SI4**): Aqp7, Tcf15, Cd36, Fabp5 glycerol/FA-uptake program; **Prox1− Pdpn−** — a lacteal-shaped metabolic capillary that is *not* lymphatic.

**Madcam1+ intestinal veins** (4.7–5.0%; **C6, SI5**): HEV-like; Madcam1, Lrg1, Ackr1, Bgn+ — the gut venous bed doubles as a lymphoid-adhesion/HEV niche, mirroring the ACKR1+ HEV-like venule identity already in the KB.

**Choroid-plexus capillaries (brain B9, 1.4%)**: Plvap, Esm1, Plpp1, Plpp3, Cd24a, Nrp1 — fenestrated, BBB-exempt, pro-angiogenic signature; a brain-bed exception to blood–tissue-barrier identity.

**Interferon-activated ECs (1.7–11.6%; B8, EDL5, H6, So6, Sp6)**: 8 shared ISG genes, ISG15+ validated — cross-tissue IFN hub (brain, heart, muscle, spleen); overlaps conceptually with KB `endothelial_interferon_antiviral_isg_state`.

**Angiogenic/tip-like ECs (2.1–11.1%; K7, H7, EDL6, So7, T6)**: shared **Apln, Col4a2, Trp53i11**; heart, muscle, kidney, testis — tissue-restricted tip-cell pools (no broad tip network in liver/spleen/colon).

**Proliferating ECs**: Li6 (liver 1.4%), Sp7 (spleen 0.6%); 22 shared genes, cyclin-dependent kinases, HMGs, MKI67+ validated — matches KB `crc_endothelial_ps10_tip_angiogenic_proliferating` proliferation motif.

## 6. Atlas as Annotation Reference

**scmap** with top-10 markers/phenotype successfully projects ECs from Tabula Muris (liver, heart, brain, kidney, hindlimb muscle, lung) and three external datasets (Vanlandewijck brain, He lung, Zhao heart); no sex bias in phenotype assignment; non-EC Tabula Muris types show >0.5 log2FC EC-enrichment of EC markers (i.e., no evidence of non-EC contamination).

## 7. Caveats

Mouse-only, 11 tissues; LECs under-profiled (though transcriptomically stable across tissues); identity assigned transcriptome-only with 4 validated immunostains; bed topography inferred in silico (no spatial validation); dissociation/FACS cell loss; "tissue over vessel" conclusion awaits spatial corroboration.

## 8. KB Integration Notes (existing vs. new)

Existing KB already covers several functionally equivalent EC pages: `tabula_muris_endothelial_cell_crossorgan_cluster`, `endothelial_artery_col1a1_activated` / `endothelial_vein_sele_proinflammatory` / `endothelial_capillary_tmem100_scavenging` (fetal prenatal-gut EC axis, distinct from Kalucka adult bulk-vascular beds), `endothelial_tip_cxcr4_angiogenic`, `endothelial_interferon_antiviral_isg_state`, `endothelial_ackr1_hev_like`, `endothelial_cytl1_arterial_remodeling` (Cytl1/Bmx/Mgp/Fbln5/Clu — matches Kalucka brain large-artery Fbln5/Cytl1), `endothelial_esm1_tumor_angiogenic` (ESM1 tip-like), `pan_cancer_tec_signature`. These should be **updated** (notes/cross-refs) rather than duplicated, since the Kalucka atlas is the canonical adult mouse cross-tissue reference for the arterial/venous/capillary/HEV-like/blood–tissue-barrier identity partition. New pages are warranted for (a) the cross-tissue adult mouse EC context, (b) organotypic EC identities absent from the KB (adult mouse brain endothelial with Pglyrp1/Foxq1, adult mouse lung Tmem100/Foxf1/MHC-II, adult mouse intestinal Aqp7+ capillary, adult mouse Madcam1+ HEV-like vein, adult mouse choroid-plexus fenestrated capillary, adult mouse liver Gata4 EC, adult mouse testis Hoxd9/Lcn2 EC, adult mouse spleen Gata6/Nr5a1/Nfic EC, adult mouse muscle Pparg EC), (c) the tissue-over-vessel organizing principle as a feature, and (d) the artery→capillary→vein pseudotime bed axis.

```json entity-manifest
[
  {"type": "context", "id": "kalucka2020_murine_endothelial_atlas", "action": "create", "title": "Murine Endothelial Cell Single-Cell Transcriptome Atlas (Kalucka 2020; 11 tissues, >32,000 ECs, 78 subclusters)", "cl_id": null, "parent": null, "notes": "10x single-tube scRNA-seq; 39,182 sequenced / 32,567 QC-passed ECs (83%); Pecam1+Cdh5 gating, exclusion of Acta2/Col1a1/Hba/Hbb/Pdgfrb/Ptprc; LEC pooled separately; 86,766 reads/cell, 1,308 genes/cell; Seurat res=1 k=10, limma DE, rank-product markers, GSVA (615 MSigDB vascular sets), SCENIC (RcisTarget mm9), pseudotime; scmap annotation tool across Tabula Muris + Vanlandewijck/He/Zhao; CD105/CD31+Aqp7/Esm1/Isg15/Mki67 immunostaining validation; tissue group dominates over vessel type in hierarchical clustering."},
  {"type": "feature", "id": "tissue_dominant_over_vascular_bed_ec_identity", "action": "create", "title": "Tissue Context Dominance Over Vascular-Bed Type in Adult Mouse Endothelial Identity (78 subclusters group by organ, not by artery/capillary/vein)", "cl_id": null, "parent": null, "notes": "Jaccard similarity within vascular bed > across beds is true across tissues, yet hierarchical clustering of all 78 subclusters groups by tissue: brain<->testis, liver<->spleen, SI<->colon, soleus/EDL<->heart; conserved markers abundant for artery/vein/lymphatic (>80% tissues, median rank <35) but depleted for capillary (>65% tissue-specific) -> capillary ECs most plastic; 1,180 metabolic genes reproduce tissue grouping; SCENIC tissue regulons Foxq1/Foxf1/Hoxd9/Pparg/Gata4/Gata6-Nr5a1-Nfic; complements organ_specific_ec_program_retention."},
  {"type": "cell_identity", "id": "endothelial_arteriovenous_pseudotime_axis_adult_mouse", "action": "create", "title": "Adult Mouse Endothelial Artery -> Capillary -> Vein Pseudotime Axis (Vwf/Vcam1 trajectory poles; brain end-to-end marker ladder)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Pseudotime trajectory; brain markers: arterial Gkn3/Hey1, large artery Fbln5/Cytl1 (cf. endothelial_cytl1_arterial_remodeling), capillary-arterial (arteriolar) Tgfb2/Glul, capillary Mfsd2a/Rgcc, capillary-venous (venular) Tfrc/Car4, vein Slc38a5, large vein Lcn2; terminology arteriolar='capillary-arterial', venular='capillary-venous'."},
  {"type": "cell_identity", "id": "brain_endothelial_adult_mouse_pglyrp1_foxq1", "action": "create", "title": "Adult Mouse Brain Endothelial Cell (Pglyrp1-unique, Foxq1 regulon, Mfsd2a capillary / Gkn3-Hey1 arterial / Slc38a5 vein)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Tissue-unique lead marker Pglyrp1; SCENIC regulon Foxq1; transmembrane-transport barrier gene set; BBB capillary Mfsd2a/Rgcc; blood-tissue-barrier metabolic program (Slc2a1 glucose, Slc3a2/Slc7a5 AA, Bsg FA); intra-tissue bed differences Alpl (arterial), Glul (capillary), Car4 (vein/capillary/IFN-EC), choroid plexus exception; update cross-ref to tabula_muris_brain_endothelial_heterogeneous."},
  {"type": "cell_identity", "id": "brain_choroid_plexus_fenestrated_capillary", "action": "create", "title": "Choroid Plexus Fenestrated Capillary EC (brain subcluster B9; 1.4%; Plvap+ Esm1+ Plpp1/3+ Cd24a+ Nrp1+; BBB-exempt)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Novel specialized brain EC phenotype; fenestrated/vascular-leak program; IHC-validated ESM1 protein (CD105/CD31+Esm1); distinct from BBB capillary (Mfsd2a+); cross-ref endothelial_esm1_tumor_angiogenic (shared ESM1 tip-like motif) and tabula_muris_brain_endothelial_heterogeneous."},
  {"type": "cell_identity", "id": "intestinal_capillary_aqp7_cd36_fabp5", "action": "create", "title": "Aqp7+ Intestinal Capillary EC (subclusters C5/SI4; 5.6-23.2%; Aqp7+ Tcf15+ Cd36+ Fabp5+; Prox1-/Pdpn- — NOT lacteal)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Novel glycerol/FA-uptake capillary specialization of SI/colon; IHC-validated AQP7 protein; shares Aqp7 with ≥2-tissue conserved EC markers (Fabp4, Aqp7, Nkx2-3); gut vascular barrier gene set (basement membrane/collagen, VEGF signaling, EC migration); explicitly Prox1-/Pdpn- excludes lacteal identity."},
  {"type": "cell_identity", "id": "intestinal_vein_madcam1_ackr1_hev_like", "action": "create", "title": "Madcam1+ Intestinal Vein EC / HEV-like (subclusters C6/SI5; 4.7-5.0%; Madcam1+ Lrg1+ Ackr1+ Bgn+)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Mucosal HEV-like venous specialization; Madcam1/Lrg1/Ackr1 adhesion-chemokine axis; update cross-ref endothelial_ackr1_hev_like (ACKR1/SELP/SELE/IL33/MADCAM1+ HEV-like PCV) — Kalucka is the gut-specific adult mouse instance."},
  {"type": "cell_identity", "id": "endothelial_interferon_activated_isg15_cross_tissue", "action": "create", "title": "Interferon-Activated EC — Cross-Tissue IFN Hub (B8/EDL5/H6/So6/Sp6; 1.7-11.6%; 8 shared ISGs, ISG15+ IHC-validated)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Present in brain, heart, skeletal muscle, spleen; 8 common interferon-induced genes; ISG15 protein validated by double immunostaining; update/merge cross-ref endothelial_interferon_antiviral_isg_state (brain IC 10 Ifit1/2/3 state)."},
  {"type": "cell_identity", "id": "endothelial_angiogenic_tip_apln_col4a2_cross_tissue", "action": "create", "title": "Angiogenic/Tip-Like EC — Cross-Tissue Apln+ Col4a2+ Trp53i11+ (K7/H7/EDL6/So7/T6; 2.1-11.1%; heart, muscle, kidney, testis)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Shared tip-cell gene module Apln/Col4a2/Trp53i11; absent from liver/spleen/colon angiogenic dominance; update cross-ref endothelial_tip_cxcr4_angiogenic (fetal E02-tip-CXCR4) and crc_endothelial_ps10_tip_angiogenic_proliferating."},
  {"type": "cell_identity", "id": "endothelial_proliferating_mki67_li6_sp7", "action": "create", "title": "Proliferating EC (liver Li6 1.4%; spleen Sp7 0.6%; CDK/HMG program; 22 shared genes; MKI67+ IHC-validated)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Homeostatic cycling ECs; low-frequency Li6/Sp7; cyclin-dependent kinases + HMG genes; MKI67 protein validated by immunostaining."},
  {"type": "cell_identity", "id": "adult_mouse_liver_endothelial_gata4", "action": "create", "title": "Adult Mouse Liver Endothelial Cell (Gata4 regulon; scavenging + immunoregulation; bed-specific Nt5c3 artery / Aass capillary / Ptgs1 vein)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Tissue cluster pairs with spleen; GSVA scavenging/immunoregulation; SCENIC Gata4; intra-bed metabolic markers Nt5c3 (arterial), Aass (capillary), Ptgs1 (venous); distinct from LSEC identity (MacParland CLEC4G/LYVE1 framework) — update cross-ref lssec_clec4g_lyve1 and endothelial_cxcl12_perivascular as related but not identical."},
  {"type": "cell_identity", "id": "adult_mouse_lung_endothelial_tmem100_foxf1", "action": "create", "title": "Adult Mouse Lung Endothelial Cell (Tmem100-unique; Foxf1 regulon; MHC-II+ immunoregulatory; cAMP metabolism)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Tissue-unique marker Tmem100; SCENIC Foxf1; immunoregulatory/MHC-class-II immune-surveillance signature and cAMP biosynthesis; lung veins distinct metabolism; update cross-ref endothelial_capillary_tmem100_scavenging (fetal E11-capillaries-TMEM100)."},
  {"type": "cell_identity", "id": "adult_mouse_testis_endothelial_hoxd9_lcn2", "action": "create", "title": "Adult Mouse Testis Endothelial Cell (Lcn2-unique; Hoxd9 regulon; blood-testis barrier transmembrane-transport signature)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Tissue-unique marker Lcn2 (also brain large-vein marker); SCENIC Hoxd9; pairs hierarchically with brain (blood-tissue barrier transport program); part of angiogenic pool (T6)."},
  {"type": "cell_identity", "id": "adult_mouse_skeletal_muscle_endothelial_pparg", "action": "create", "title": "Adult Mouse Skeletal Muscle Endothelial Cell (Pparg regulon; redox homeostasis + membrane transport; lipid uptake)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Tissue unique marker set absent from brain/liver; SCENIC Pparg; hierarchical pairing soleus<->EDL<->heart (oxidative-microenvironment redox/lipid program); same tissue cluster contains IFN (EDL5), angiogenic (EDL6) and muscle bed subclusters."},
  {"type": "cell_identity", "id": "adult_mouse_spleen_endothelial_gata6_nfic", "action": "create", "title": "Adult Mouse Spleen Endothelial Cell (Gata6 + Nr5a1 + Nfic regulons; scavenging/cholesterol metabolism; Sp7/Sp6)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Tissue cluster pairs with liver (scavenging/immunoregulation); cholesterol-metabolism signature; SCENIC Gata6/Nr5a1/Nfic; contains Sp6 IFN-EC and Sp7 proliferating EC."}
]
```