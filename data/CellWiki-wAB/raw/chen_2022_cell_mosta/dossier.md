# CellWiki v3 Dossier — Chen et al. 2022 (*Cell*), MOSTA / Stereo-seq Mouse Organogenesis Atlas

## 1. Platform & Assay Architecture

**Stereo-seq (Zhang/Spatiotemporal Enhanced REsolution Omics-sequencing)** is the enabling assay of this paper, and the paper is its primary methodological reference. It uses **DNA nanoball (DNB)–patterned arrays**: photolithographic grid of DNB spots at ~220 nm diameter with 500–715 nm center-to-center spacing (up to ~400 spots / 100 µm²), each bearing a CID + UMI + polyT capture oligonucleotide drawn from a random barcode pool of ~4²⁵. Ten-micron frozen sections are laid on the chip; tissue morphology is visualized by nucleic-acid dye (ssDNA) staining and transcripts are read out as spatially registered capture events.

**Binning is the central resolution variable.** DNB × DNB binning yields bin1–bin140 (bin20 ≈ 14 µm; bin50 ≈ 36 µm; bin140 ≈ 100 µm). UMI sensitivity in mouse olfactory bulb runs ~69 UMI/bin3 (2 µm) → ~1,450 UMI/bin14 (10 µm) → ~133,776 UMI/bin140 (100 µm). >10% of reads are intronic, enabling RNA velocity. The mouse **MOSTA** (*Mouse Organogenesis Spatiotemporal Transcriptomic Atlas*) arm covers **E9.5, E10.5, E11.5, E12.5, E13.5, E15.5, E16.5** in 14 sagittal sections (2 per stage), 616,125 bins, self-consistent through ~3,153 genes/bin50 (E11.5) and 10,939 UMI/bin50 (E11.5); the low point is 1,088 genes/bin50 at E12.5.

**Analytical stack**: spatially-constrained Leiden clustering (spatial kNN = 8 unioned with expression kNN = 30); SCENIC/AUCell regulon inference; Hotspot spatial-autocorrelation gene/regulon modules; SPOTlight cell-type mapping onto single-cell references; Dynamo RNA velocity; cell-cycle scoring. **A key caveat is explicit in the paper**: bin50 is multi-cell resolution, so bin-level "identities" are region/domain-level, not single-cell. Benchmark claims: comparable or superior to Seq-Scope (848 UMI/10 µm), DBiT-seq (7,386 vs 902 spots at E10.5), HDST, Slide-seqV2.

## 2. Organ-Domain Marker Map (validation layer)

Unsupervised spatial clustering of bin50 domains, cross-validated on adult brain and against ISH:
- **Heart atrium** (E10.5) Myh6⁺; **ventricle** (E10.5) Myh7⁺ Myl2⁺.
- **Limb cartilage primordium** (E15.5) Col2a1⁺; **dermis** Dcn⁺; **epidermis** Krt15⁺.
- **Spinal cord** (E16.5) marginal zone *Scng*⁺; mantle zone Snrpn⁺ / Plxna2⁻; ventricular zone Snrpn⁺ / Plxna2⁺.
- **Adrenal** medulla Dbh⁺ (E16.5), cortex Fdx1⁺, capsule Col1a2⁺.

Hotspot returns 28/28/33/30/24/23/28 spatially autocorrelated gene modules across the seven stages (E16.5 annotations include G1 muscle development, G2 neurogenesis, G4 skin development, G13 digestive, G14 ossification). **Cell-type co-localization timing** is a recurring evidence claim: hepatocytes co-enrich with erythroid/megakaryocyte/neutrophil programs **only from E11.5**, matching the onset of definitive hematopoiesis in liver; radial glia + neuroblasts co-localize from E11.5; jaw/tooth progenitors align with osteoblasts + connective-tissue progenitors after E11.5.

## 3. Brain Regionalization, Secondary Organizers, and Regulon Modules

E9.5 brain resolves into **four neuroepithelial clusters** (Pax6⁺ and/or Sox2⁺) — telencephalon, diencephalon, midbrain, hindbrain — plus a small **Nhlh1/2⁺ neuroblast-like cluster**. Regional TF codes:
- **Telencephalon**: EMX1/EMX2 (radial-glia proliferation/specification).
- **Diencephalon**: TCF7L2, BARHL2, DBX1.
- **Midbrain**: EN1/EN2. **Mid/hindbrain shared**: BARHL1, LMX3.
- **Early neuroblasts**: SOX4, NEUROD1, LHX1.

Temporal cascade: DBX1/BARHL2 decline after E12.5; thalamic maturation RORA/TFAP2B appear E15.5; LEF1/SHOX2 rise to E16.5; pallial VZ gains EOMES, LHX2, E2F family (E12.5+); pallial **marginal zone** gains CUX2, BCL6 (E13.5+, rising); subpallium DLX1/2/5/6 (GABAergic interneuron production).

**Tissue-level regulon modules at E9.5 (23 modules, 410 regulons)** recover organ identity as top regulons: **GATA4** heart (R1), **GATA1** blood (R2), **SOX2** brain (R4), **DLX6** branchial arch (R10), **FOXA2** notochord (R11), **HNF4A** liver (R18). Spatially autocorrelated regulon counts: 481 / 553 / 554 / 500 / 380 / 467 / 480 across the seven stages.

**Secondary organizer morphogen centers** are mapped as distinct niches with their own regulon programs:
- **Roof plate**: Wnt1, Wnt3a, Wnt9a, Rspo1/2/3; **OTX2** regulon.
- **Floor plate**: **Shh** (weakly also at ZLI); FOXA1/2/3 regulons.
- **Anterior neural ridge (ANR)**, **ZLI**, **isthmus (ISO)**: Fgf8, Fgf15; ISO adds EN1/EN2 regulons at both E9.5 and E12.5; ZLI switches DMBX1/PAX6 (E9.5) → PRDM16/MAFF (E12.5).
- Ligand families across organizer modules: SHH, Wnt, BMP, FGF, RSPO.

## 4. Telencephalon Cytodiversification at E15.5 (bin20 = 14 µm)

Pallium partitioned into dorsal (DPall), medial (MPall, hippocampal allocortex) and ventral (VPall) pallium; DPall laminar zones VZ → SVZ → IZ → cortical plate (CP) → marginal zone (MarZ). Subpallium: DLX5⁺ Gad2⁺ interneurons; central subpallium (CSPall) and paraseptal (PaSe). Ganglionic eminence markers: **striatum/LGE** Bcl11b, Foxp1, Foxp2, Isl1, Ebf1; **MGE/POA** Nkx2.1, Lhx6, Lhx8.

**SPOTlight mapping** onto a neocortical scRNA reference assigns VZ/SVZ = radial glia + intermediate progenitors; IZ = immature neurons; **CThPN** occupies inner CP adjacent to immature neurons; **SCPN** predominantly outer CP; **UL.CPN** enriched in the rostral CP cluster; **DL.CPN** distributed evenly. **Dynamo RNA velocity** resolves two flows: radial VZ/SVZ → CP → MZ, and tangential MGE → SVZ/IZ neocortex. Migration pseudotime regulators split neatly by path: tangential interneuron migration **Epha3/Epha4/Epha5**; radial migration **Sox2, Pax6** early and **Satb2** for projection-neuron maturation. Temporal emergence: interneurons enter CP at E13.5 and expand at E15.5/E16.5; CPN early (E12.5) then concentrate at IZ; SCPN at E12.5 then upper CP; CThPN appears later and settles in inner CP.

A **rostral→caudal cortical-plate gradient** is quantified via graded axonogenesis/neuron-projection genes and an **Nrg3** morphogen gradient.

## 5. Skeletal Lineage Regulons

Early condensation uses **SOX5/SOX9** (sclerotome mesenchyme E9.5–E11.5), passing through cartilage primordium (E12.5–E13.5) to chondrocyte (E15.5–E16.5). Chondrocyte→osteoblast maturation is driven by **SP7 and XBP1**, with an ECM switch **Col9a3 → Col22a1**.

## 6. Developmental Disease Gene Projection

The **DDD** disease list (1,987 disorders / 1,940 genes) was filtered to **729 expressed genes** (depth-normalized >1) and projected across brain, bone, muscle, heart, liver, lung, and blood. Representative findings: **Wnt5a** (Robinow syndrome) at craniofacial region, genital ridge, brain floor plate and neocortex, from early stages; **NKX2-1** (brain-lung-thyroid syndrome) in hippocampus, subpallium and lung; **Lmod3** (nemaline myopathy) restricted to skeletal muscle. An **autism gene panel (161 MSigDB genes)** is ~1/3 CNS-enriched (mostly brain, region-restricted or whole-timeline) with a large non-neural group (heart, liver, muscle, bone, lung): **Otx2** maps to midbrain/subthalamus/pallium in a stage-dependent way, **Tbr1** to pallial marginal zone, and **Dmpk** to muscle rather than brain — a direct demonstration that autism risk can act non-neurally.

## 7. Lineage / Niche Relationships (synthesis)

- Radial glia → neuroblasts, co-localizing from E11.5.
- VZ/SVZ progenitors → IZ immature neurons → CP projection neurons (radial migration).
- MGE (Nkx2.1⁺ Lhx6/8⁺) → SVZ/IZ → CP interneurons (tangential migration, Dlx5⁺/Gad2⁺).
- Sclerotome mesenchyme → cartilage primordium → chondrocyte → osteoblast (SOX5/9 → SP7/XBP1).
- Liver becomes the co-residence niche for hepatocytes + definitive erythroid/megakaryocyte/neutrophil lineages from E11.5.
- Secondary-organizer morphogen niches (RP/FP/ANR/ZLI/ISO) prefigure regional identity wherever they sit.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "mosta_mouse_organogenesis_stereoseq_chen2022",
    "action": "create",
    "title": "MOSTA — Mouse Organogenesis Spatiotemporal Transcriptomic Atlas (Stereo-seq; Chen 2022; E9.5–E16.5, 14 sagittal sections, 616,125 bin50 bins)",
    "cl_id": null,
    "parent": null,
    "notes": "Primary context page for Chen et al. 2022 Cell. 7 stages (E9.5, E10.5, E11.5, E12.5, E13.5, E15.5, E16.5), 2 sections/embryo, bin1–bin140; bin20=14 µm, bin50=36 µm, bin140=100 µm. Explicit caveats: bin50 is multicellular (domain-level not single-cell identities), only 2 sections/stage, thyroid underrepresented by sectioning, sparse gene detection at some stages."
  },
  {
    "type": "assay",
    "id": "stereoseq_dna_nanoball_spatial",
    "action": "create",
    "title": "Stereo-seq — DNA Nanoball (DNB) Patterned-Array Spatial Transcriptomics (~220 nm spots, 500–715 nm pitch, random 4^25 CID barcode pool)",
    "cl_id": null,
    "parent": null,
    "notes": "Canonical assay page for the platform introduced by Chen 2022. Up to ~400 spots/100 µm²; CID+UMI+polyT oligo; 10 µm frozen sections. Sensitivity: ~69 UMI/bin3 (2 µm), ~1,450 UMI/bin14 (10 µm), ~133,776 UMI/bin140 (100 µm); >10% intronic reads enabling RNA velocity. Benchmark: superior to Seq-Scope (848 UMI/10 µm), DBiT-seq (7,386 vs 902 spots at E10.5), HDST, Slide-seqV2. Relate to slideseqv2_spatial and visium_spatial."
  },
  {
    "type": "assay",
    "id": "spatially_constrained_leiden_stereoseq_clustering",
    "action": "create",
    "title": "Spatially-Constrained Leiden Clustering (spatial kNN=8 ∪ expression kNN=30) for Stereo-seq bins",
    "cl_id": null,
    "parent": null,
    "notes": "MOSTA segmentation/clustering method: union graph of spatial neighbors and expression neighbors before Leiden, run on bin50 (whole embryo) and bin20 (telencephalon E15.5). Paired with Hotspot spatial-autocorrelation modules, SCENIC/AUCell regulons, SPOTlight mapping, Dynamo RNA velocity, cell-cycle scoring."
  },
  {
    "type": "feature",
    "id": "stereoseq_binning_resolution_sensitivity_tradeoff",
    "action": "create",
    "title": "Stereo-seq Binning Resolution–Sensitivity Trade-off (bin1–bin140; 69 → 1,450 → 133,776 UMI per bin)",
    "cl_id": null,
    "parent": null,
    "notes": "Quantifies why bin50 (36 µm) is multicellular and why domain-level 'identities' cannot be called single-cell identities; MOSTA captured-gene/bin50 = 1,088 (E12.5 low) to 3,153 (E11.5 high), UMI/bin50 = 3,473 (E13.5) to 10,939 (E11.5)."
  },
  {
    "type": "cell_identity",
    "id": "tal_regional_telencephalon_diencephalon_midbrain_hindbrain",
    "action": "create",
    "title": "E9.5 Neuroepithelial Regional Identity Clusters — Telencephalon (Emx1/2+), Diencephalon (Tcf7l2+ Barhl2+ Dbx1+), Midbrain (En1/2+), Hindbrain (Hoxa5+ Hoxb5+)",
    "cl_id": "CL:0002320",
    "parent": "neuroepithelial_early_embryo",
    "notes": "Four Pax6+/Sox2+ neuroepithelial clusters resolved at E9.5; regional TFs are the discriminators. Mid/hindbrain shared Barhl1/Lmx3. Diencephalon loses Dbx1/Barhl2 after E12.5 with Rora/Tfap2b (thalamus) arriving E15.5; mid/hindbrain early E2f1/E2f5/Sp3, late midbrain Lef1/Dmbx1, hindbrain Hoxa5/Hoxb5. Adult-brain validation markers: hippocampus Ncdn/Neurod6, thalamus Prkcd, hypothalamus Sparc, striatum Penk; olfactory bulb Cdhr1/Pcp4/Slc17a7/Sox11/Th."
  },
  {
    "type": "cell_identity",
    "id": "secondary_organizer_morphogen_centers_shh_wnt_fgf_set",
    "action": "update",
    "title": "Secondary Organizer Morphogen Centers (Roof Plate Wnt/Rspo, Floor Plate Shh, ANR/ZLI/Iso Fgf8/Fgf15) — regulon-resolved E9.5/E12.5",
    "cl_id": "CL:0002320",
    "parent": "secondary_organizer_shh_ventral",
    "notes": "UPDATE the existing feature-level taxonomy page to add Chen 2022 regulon evidence: RP = Wnt1/Wnt3a/Wnt9a/Rspo1-3 + OTX2 regulon; FP = Shh + FOXA1/2/3 regulons (weak Shh also at ZLI); ANR/ZLI/ISO = Fgf8/Fgf15; ISO additionally EN1/EN2 regulons; ZLI shifts DMBX1/PAX6 (E9.5) → PRDM16/MAFF (E12.5). Ligand families across organizers: SHH, Wnt, BMP, FGF, RSPO."
  },
  {
    "type": "cell_identity",
    "id": "early_neuroblast_nhlh",
    "action": "update",
    "title": "Early Embryonic Neuroblast (ENbl; Nhlh1+ Nhlh2+, post-mitotic, posterior-first) — E9.5 diencephalon/hindbrain cluster",
    "cl_id": "CL:0000233",
    "parent": "neuron",
    "notes": "UPDATE existing page with Chen 2022 confirmation: a small Nhlh1/2+ neuroblast-like cluster is already present at E9.5 in diencephalon/hindbrain, supporting the posterior-first rule. Early neuroblast TFs SOX4/NEUROD1/LHX1."
  },
  {
    "type": "cell_identity",
    "id": "cortical_projection_neuron_lamina_subtype_spatial_mapping_mosta",
    "action": "create",
    "title": "Neocortical Projection-Neuron Subtype Laminar Placement at E15.5 (CThPN inner CP, SCPN outer CP, UL.CPN rostral CP, DL.CPN evenly distributed)",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_pseudolineage",
    "notes": "SPOTlight mapping onto a Di Bella et al. scRNA reference at bin20 (14 µm). Temporal rule: CPN early (E12.5) then concentrate at IZ; SCPN at E12.5 then upper CP; CThPN appears later and settles in inner CP; UL.CPN enriched in the rostral CP cluster; DL.CPN distributed evenly. Links to cortical_excitatory_l56_cf / _cc pages."
  },
  {
    "type": "feature",
    "id": "radial_vs_tangential_migration_dual_flow_dynamo",
    "action": "create",
    "title": "Dual-Flow Cortical Migration at E15.5 — Radial VZ/SVZ→CP→MZ (Sox2/Pax6 → Satb2) vs Tangential MGE→SVZ/IZ→CP (Epha3/Epha4/Epha5)",
    "cl_id": null,
    "parent": null,
    "notes": "Dynamo RNA velocity on bin20 telencephalon returns two independent flows; migration pseudotime regulators split by path. Interneurons enter CP at E13.5 and expand at E15.5/E16.5; MGE (Nkx2.1+ Lhx6/8+) → CP Dlx5+/Gad2+ interneurons."
  },
  {
    "type": "feature",
    "id": "rostral_caudal_cortical_plate_nrg3_axonogenesis_gradient",
    "action": "create",
    "title": "Rostral→Caudal Cortical-Plate Differentiation Gradient (graded axonogenesis/neuron-projection genes + Nrg3 morphogen gradient)",
    "cl_id": null,
    "parent": null,
    "notes": "Gradient TFs/genes tabulated in Table S3A of Chen 2022; conceptually distinct from PFC anterior-acceleration (see pfc_radial_glia_accelerated_maturation_pseudoage_lead) — here measured within a single stage at bin20."
  },
  {
    "type": "feature",
    "id": "tissue_regulon_modules_410_regulons_gata4_gata1_sox2_dlx6_foxa2_hnf4a",
    "action": "create",
    "title": "Tissue-Level Regulon Modules (E9.5: 23 modules, 410 regulons; GATA4 heart / GATA1 blood / SOX2 brain / DLX6 branchial arch / FOXA2 notochord / HNF4A liver)",
    "cl_id": null,
    "parent": null,
    "notes": "SCENIC/AUCell regulon modules whose top regulons recapitulate organ identities. Spatially autocorrelated regulon counts per stage: 481, 553, 554, 500, 380, 467, 480 (E9.5→E16.5)."
  },
  {
    "type": "feature",
    "id": "hotspot_spatial_autocorrelation_gene_modules_developing",
    "action": "create",
    "title": "Hotspot Spatial-Autocorrelation Gene Modules across Mouse Organogenesis (28/28/33/30/24/23/28 modules; G1 muscle, G2 neurogenesis, G4 skin, G13 digestive, G14 ossification)",
    "cl_id": null,
    "parent": null,
    "notes": "Number of spatially autocorrelated modules per stage from E9.5 to E16.5; E16.5 module annotations give organ-program labels. Complements regulon-level modules."
  },
  {
    "type": "feature",
    "id": "definitive_hematopoiesis_onset_liver_e115_colocalization",
    "action": "create",
    "title": "Definitive Hematopoiesis Onset in Liver at E11.5 — Hepatocyte + Erythroid/Megakaryocyte/Neutrophil Program Co-Enrichment Begins Only at E11.5",
    "cl_id": null,
    "parent": null,
    "notes": "Spatial co-enrichment test against a reference scRNA atlas: hepatocytes do NOT co-localize with erythroid/megakaryocyte/neutrophil programs before E11.5. Provides an independent spatial timestamp for the fetal liver hematopoietic wave (cf. yolk_sac_primitive_erythroid_wave and yolk_sac_definitive_erythroid_wave)."
  },
  {
    "type": "feature",
    "id": "skeletal_lineage_sox5_sox9_to_sp7_xbp1_ecm_col9a3_col22a1",
    "action": "create",
    "title": "Skeletal-Lineage Regulon Cascade — SOX5/SOX9 (condensation) → SP7/XBP1 (osteoblast) with ECM switch Col9a3 → Col22a1",
    "cl_id": null,
    "parent": null,
    "notes": "Sclerotome mesenchyme E9.5–E11.5 → cartilage primordium E12.5–E13.5 → chondrocyte E15.5–E16.5. Limb cartilage primordium marker Col2a1 at E15.5; jaw/tooth progenitors co-localize with osteoblasts + connective-tissue progenitors only after E11.5."
  },
  {
    "type": "feature",
    "id": "ddd_disease_gene_spatial_projection_729_genes",
    "action": "create",
    "title": "Developmental Disease Gene Spatial Projection (DDD 1,987 disorders / 1,940 genes → 729 expressed genes mapped across brain, bone, muscle, heart, liver, lung, blood)",
    "cl_id": null,
    "parent": null,
    "notes": "Examples: Wnt5a (Robinow) craniofacial/genital ridge/brain FP+neocortex from early stages; NKX2-1 (brain-lung-thyroid) hippocampus, subpallium, lung; Lmod3 (nemaline myopathy) skeletal muscle only."
  },
  {
    "type": "feature",
    "id": "autism_gene_panel_spatial_1_3_cns_non_neural_dmpk",
    "action": "create",
    "title": "Autism Gene Panel Spatial Enrichment (161 MSigDB genes; ~1/3 CNS — mostly brain, region-restricted or whole-timeline; large non-neural group incl. muscle-only Dmpk)",
    "cl_id": null,
    "parent": null,
    "notes": "Otx2 maps to midbrain/subthalamus/pallium stage-dependently; Tbr1 to pallial marginal zone; Dmpk to muscle and NOT brain — demonstrative evidence for indirect, non-neural autism mechanisms. Complements asd_sczd_gene_set_laminar_enrichment."
  }
]
```