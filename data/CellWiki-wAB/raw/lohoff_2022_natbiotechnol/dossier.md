# Lohoff et al. 2022 — seqFISH Mouse Organogenesis Dossier

## Study Overview
**Lohoff, T., et al. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis.** *Nature Biotechnology.* DOI 10.1038/s41587-021-01006-2.

Sequential FISH (seqFISH) applied to sagittal sections of **N = 3 mouse embryos at 8–12 somite stage (ss), E8.5–E8.75**, targeting **387 genes** (351 barcoded genes over 16 hybridization rounds + 36 non-barcoded sequential smFISH genes; 17–48 probes/gene). Genes were selected as low-to-moderately expressed markers from the **E8.5 mouse gastrulation atlas** so that (a) cell identity is recoverable and (b) transcript crowding stays below single-molecule resolution limits. Total yield: **57,536 cells and 11,004,298 mRNA molecules**, with ~196 ± 19.3 transcripts and ~93.2 ± 6.6 genes detected per cell (~26.6 % of the panel), and no germ-layer detection bias (mesoderm 21.0 %, endoderm 25.9 %, ectoderm 31.6 %, extraembryonic 28.6 %).

The central claim is that **spatial coordinate information plus a modest targeted panel recovers cell-type identity at scRNA-seq-level accuracy**, and simultaneously resolves anatomical *states* invisible to dissociated atlases — most strikingly, the mixed mesenchymal mesoderm region, the midbrain–hindbrain boundary, and the gut-tube dorsal–ventral split.

## Methods & Assay Architecture
- **Cell segmentation** used oligo-conjugated antibodies against **pan-cadherin, N-cadherin, E-cadherin and β-catenin**, with acrydite tertiary probes crosslinked into the hydrogel; segmentation performed in **Ilastik**. Tissue clearing and hydrogel embedding precede 16 rounds of hybridization.
- **QC:** RNA integrity verified by colocalization of two independent **Eef2** probe sets; the first hybridization round was repeated at the end of the run.
- **Cell-type mapping:** batch-aware dimensionality reduction + **MNN correction against the E8.5 gastrulation atlas** (Pijuan-Sala 2019), followed by manual refinement using anatomy and joint clustering. Direct seqFISH-only clustering gave similar groupings, but simulation with random gene-panel subsets showed **lower cell-type recovery accuracy than scRNA-seq** — implying that marker panels should be chosen to be *larger* than an scRNA-seq-based computational estimate would suggest.
- **"10,000-plex" imputation:** expression of the nearest neighbours in the gastrulation atlas is transferred to each seqFISH cell as a **weighted average**, giving an imputed whole-transcriptome map. Median normalized performance score **0.73 (IQR 0.32–1.09)**; **9 genes were poorly imputed** (low/rare expression or replicate-variable) and must be read with caution. Sex-specific **Xist** was excluded. Imputed predictions were validated against **independent smFISH of 36 genes**.
- **HCR whole-mount validation:** E8.75 embryos, N = 2, split-initiator **V3.0 probes**, 60 pmol hairpin in 0.5 ml, 12–14 h at room temperature.

## Marker Genes Validated Spatially
- **Heart tube / cardiomyocytes:** *Ttn*, *Popdc2* highest; *Hand1* and *Gata5* also mark posterior lateral plate mesoderm; imputed *Nkx2-5* localizes to heart.
- **Brain/neural:** *Six3*, *Lhx2*, *Otx2*, *Pou3f1*; *Sox2* in brain and dorsal neural tube; floor plate *Foxa2*/*Shh*; dorsal neural tube *Msx3* (highly restricted).
- **Endothelium:** *Cdh5*; endothelial cells are **interspersed throughout the embryo rather than spatially coherent**.
- **Mesoderm:** *Foxf1* outlines the gut tube, lateral plate mesoderm, and extraembryonic mesoderm of the allantois.
- **Gut endoderm:** *Foxa1*, *Cldn4* along the anterior–posterior axis; **Hox code** confirmed along A–P.
- **Imputed markers validation:** *Dlx5* (anterior surface ectoderm / first branchial arch), *Tmem54* (anterior surface ectoderm, gut tube), *Mesp1* (posterior presomitic mesoderm), *Basp1* (ubiquitous), *Utf1* (absent, germ-line only).

## Key Findings

### 1. Mixed Mesenchymal Mesoderm Resolves into 5 Spatially Distinct Clusters
The "mixed mesenchymal mesoderm" is an anatomical **state rather than a cell type** — migratory, ECM-dispersed, dominated by a strong overriding transcriptional signature. Adding spatial coordinates splits it into five positions:
- **Cluster 1** overlies the developing heart → cardiac mesoderm/pericardium, **BMP-signalling enriched**.
- **Clusters 2–3** occupy septum transversum / forming hepatic plate / proepicardium; **cluster 3 co-expresses proepicardial *Tbx18* + *Wt1*** and sits caudal to the forming heart → proepicardium; clusters 2–3 give **hepatic mesenchyme**.
- **Clusters 4–5** toward the body wall → somatic mesoderm → dermis.
- Niche logic: **BMP from the heart + FGF from septum transversum mesenchyme** instruct foregut hepatic fate.

### 2. Midbrain–Hindbrain Boundary (MHB) Resolves 7 Subclusters Across 4 Regions
Brain reclustering yields **4 major regions and 7 subclusters** (prosencephalon, mesencephalon, rhombencephalon, tegmentum). The MHB is demarcated by **Otx2** (mesencephalon/prosencephalon) against **Gbx2** (rhombencephalon), with **66 DEGs** (|LFC| > 0.2, FDR < 0.05) between Otx2+ midbrain (e.g. *Lmo1*) and Gbx2+ hindbrain (e.g. *Pax8*).
- **Diffusion components:** **DC1 = rostral–caudal axis** (extremes at the MHB, radiating outward); **DC2 = emerging dorsal–ventral axis**.
- **Spatially variable MHB regulators:** *Fgf8* highest at the MHB and anti-correlated with *Otx2*; *Fgf17*; *Wnt1* rostral of the MHB (regulates *Otx2*, required for *En1*); *En1* spans the boundary without bias.
- **Ephrin sorting:** *Ezr*, *Efna2*, *Efnb1* are spatially variable and sit on opposite sides of the MHB → sharp compartmentalization.

### 3. Gut Tube Dorsal–Ventral Fate Separation at E8.5 (Earlier Than Reported)
Joint analysis with the Nowotschin E8.75 gut scRNA-seq atlas maps thyroid, thymus, lung, liver, pancreas and small-intestine subtypes onto the gut tube; large intestine is **not captured** in the profiled sections. Distinct **splanchnic mesoderm** populations align spatially with gut endoderm, evidencing endoderm–mesoderm signalling. Two clusters previously both labelled "lung progenitor" are actually a **dorsal–ventral split**:
- **Lung 1 (ventral):** lung/trachea progenitors — *Osr1*, *Shh*, *Tbx3*, low *Smoc2*, Isl1/Isx2/Isx3; adjacent ventral splanchnic mesoderm expresses *Wnt2*/*Wnt2b* and *Bmp4*.
- **Lung 2 (dorsal):** **esophageal progenitors** — *Chrd*, *Tbx1*, *Smoc2*, *Sox2*, *Nog*.
- Differential expression (|LFC| > 0.5, FDR < 0.05) indicates dorsal–ventral fate separation **already at 8–12 ss, ~12–24 h earlier than the previously reported E9.5 timing**.

## Caveats and Limitations
- **Embryo 2 exhibited tail tilt**, depleting mesodermal/tail populations in that specimen.
- The section plane approximates the midline but **varies left–right**, limiting bilateral comparisons.
- The **large-intestine region was not captured**.
- **9 genes were poorly imputed**; imputed values for them (and for sex-specific Xist) must not be interpreted.
- Simulation with random subset panels indicates **lower cell-type recovery accuracy than scRNA-seq** unless marker panels are deliberately oversampled.
- Cell-type mapping depends on **integration against an external scRNA-seq reference** (MNN correction to Pijuan-Sala 2019).

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022",
    "action": "create",
    "title": "seqFISH Mouse Embryo Organogenesis Atlas (Lohoff 2022; 8–12 somite stage, E8.5–E8.75, 387-gene panel, 57,536 cells)",
    "cl_id": null,
    "parent": null,
    "notes": "Image-based spatial transcriptomics of sagittal sections from N=3 E8.5–E8.75 mouse embryos; 351 barcoded genes over 16 hybridization rounds + 36 sequential smFISH genes = 387 genes; 57,536 cells, 11,004,298 mRNA molecules; ~196 transcripts / ~93 genes per cell. Complements mouse_gastrulation_early_organogenesis_pijuansala2019 (E6.5–E8.5 scRNA) with spatial coordinates; MNN-corrected against E8.5 gastrulation atlas for cell-type mapping; '10,000-plex' nearest-neighbour imputation, median normalized performance 0.73."
  },
  {
    "type": "assay",
    "id": "seqfish_sequential_fish_hydrogel_organogenesis",
    "action": "create",
    "title": "seqFISH — Sequential Hybridization Single-Cell FISH with Hydrogel Embedding and Oligo-Antibody Cadherin Segmentation",
    "cl_id": null,
    "parent": null,
    "notes": "16 rounds of barcoded hybridization (351 genes) + 36-gene non-barcoded sequential smFISH; 17–48 probes per gene. Tissue clearing + acrydite hydrogel embedding; immunodetection with pan-cadherin / N-cadherin / E-cadherin / β-catenin oligo-antibodies (tertiary acrydite probes) for Ilastik-based cell segmentation. QC by two-probe Eef2 colocalization and repeat of round 1 at the end of the run."
  },
  {
    "type": "assay",
    "id": "spatial_mnn_atlas_reference_mapping_and_neighbor_imputation",
    "action": "create",
    "title": "Spatial-to-scRNA Atlas Mapping via Batch-Aware MNN Correction plus Nearest-Neighbor Expression Imputation ('10,000-plex' weighted map)",
    "cl_id": null,
    "parent": null,
    "notes": "seqFISH cells projected onto the E8.5 gastrulation atlas by batch-aware dimension reduction + MNN correction, manually refined with anatomy; imputed whole-transcriptome by weighted expression of nearest neighbors in the atlas (median normalized performance 0.73, IQR 0.32–1.09; 9 poorly imputed genes; Xist excluded). Random-subset simulation shows lower cell-type recovery than scRNA-seq, implying marker panels must be larger than scRNA-seq-based estimates suggest."
  },
  {
    "type": "feature",
    "id": "mixed_mesenchymal_mesoderm_five_spatial_clusters_heart_hepatic_dermal",
    "action": "create",
    "title": "Mixed Mesenchymal Mesoderm as a State Split into 5 Spatially Distinct Clusters — Cardiac (BMP), Hepatic Mesenchyme, and Proepicardial (Tbx18+ Wt1+)",
    "cl_id": null,
    "parent": null,
    "notes": "Migratory ECM-dispersed mesenchyme with an overriding transcriptional signature resolves only with spatial coordinates: cluster 1 overlies the developing heart (cardiac mesoderm/pericardium, BMP-signalling enriched); clusters 2–3 at septum transversum / forming hepatic plate, cluster 3 co-expressing proepicardial Tbx18 + Wt1 caudal to the heart; clusters 4–5 toward the body wall → somatic mesoderm → dermis. Niche logic: heart BMP + septum transversum FGF instruct foregut hepatic fate."
  },
  {
    "type": "feature",
    "id": "midbrain_hindbrain_boundary_otx2_gbx2_eph_ephrin_compartmentalization",
    "action": "create",
    "title": "Midbrain–Hindbrain Boundary Organization — Otx2 vs Gbx2 (66 DEGs), Fgf8/Fgf17/Wnt1/En1, Ezr–Efna2–Efnb1 Ephrin Sorting, Diffusion Axes DC1 (A–P) and DC2 (D–V)",
    "cl_id": null,
    "parent": null,
    "notes": "Brain reclustered into 4 major regions and 7 subclusters (prosencephalon, mesencephalon, rhombencephalon, tegmentum). Otx2 demarcates mesencephalon/prosencephalon and Gbx2 the rhombencephalon; 66 DEGs (|LFC|>0.2, FDR<0.05) between Otx2+ midbrain (Lmo1) and Gbx2+ hindbrain (Pax8). Fgf8 peaks at the MHB and anti-correlates with Otx2; Wnt1 rostral of the MHB regulates Otx2 and is required for En1; En1 spans the boundary unbiased. Ezr, Efna2 and Efnb1 are spatially variable on opposite sides of the boundary, sharpening compartmentalization. DC1 = rostral–caudal axis (extremes at the MHB), DC2 = emerging dorsal–ventral axis."
  },
  {
    "type": "feature",
    "id": "gut_tube_lung_vs_esophageal_dorsoventral_fate_split_early",
    "action": "create",
    "title": "Gut-Tube Dorsal–Ventral Fate Separation at 8–12 Somite Stage (~12–24 h Earlier Than the E9.5 Benchmark) — Ventral Lung/Trachea (Osr1+ Shh+ Tbx3+) vs Dorsal Esophageal (Chrd+ Tbx1+ Sox2+)",
    "cl_id": null,
    "parent": null,
    "notes": "Joint analysis with Nowotschin E8.75 gut scRNA-seq maps thyroid, thymus, lung, liver, pancreas and small intestine (large intestine not captured). Two clusters previously both annotated lung progenitor separate dorsoventrally: Lung 1 (ventral, Osr1/Shh/Tbx3/low Smoc2) faces ventral splanchnic mesoderm expressing Wnt2/Wnt2b and Bmp4; Lung 2 (dorsal, Chrd/Tbx1/Smoc2/Sox2/Nog) is esophageal. Differential expression |LFC|>0.5, FDR<0.05; spatially aligned splanchnic mesoderm populations evidence endoderm–mesoderm signalling."
  },
  {
    "type": "feature",
    "id": "spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases",
    "action": "create",
    "title": "Spatial Coordinates Resolve Anatomical States Within Dissociated-Atlas Cell Types (mesenchymal mesoderm, MHB, gut D–V axis) With Contact-Map Non-Randomness",
    "cl_id": null,
    "parent": null,
    "notes": "Permutation-based contact maps show cardiomyocytes and gut tube are spatially/morphologically distinct while endothelium is interspersed throughout the embryo. Coordinate-resolved clustering recovers substates (five mesenchymal mesoderm clusters, seven brain subclusters, Lung 1 vs Lung 2) that appear as single transcriptional states in the E8.5 gastrulation scRNA-seq atlas; simulation shows lower cell-type recovery from random panel subsets than scRNA-seq, implying marker panels should be deliberately oversampled."
  },
  {
    "type": "feature",
    "id": "organogenesis_seqfish_gene_panel_imputation_performance_caveat",
    "action": "create",
    "title": "Targeted-Panel Imputation Performance Caveat — Median Normalized Score 0.73 (IQR 0.32–1.09); 9 Poorly Imputed Genes; Xist Excluded",
    "cl_id": null,
    "parent": null,
    "notes": "Nearest-neighbor weighted expression transfer from the E8.5 gastrulation atlas yields a '10,000-plex' imputed map with median normalized performance score 0.73 (IQR 0.32–1.09). Nine genes are poorly imputed (low/rare expression or replicate-variable) and must be interpreted cautiously; sex-specific Xist is excluded. Imputed predictions validated against independent smFISH of 36 genes and HCR whole-mount (E8.75, N=2, split-initiator V3.0 probes, 12–14 h at RT)."
  },
  {
    "type": "feature",
    "id": "seqfish_organogenesis_sectioning_and_tail_tilt_caveats",
    "action": "create",
    "title": "Sagittal-Section Spatial Transcriptomics Caveats — Tail Tilt in Embryo 2, Variable Left–Right Plane, Missing Large Intestine",
    "cl_id": null,
    "parent": null,
    "notes": "Embryo 2 showed tail tilt producing depletion of mesodermal/tail populations; sagittal section planes approximate the midline but vary left–right; the large intestine region was not captured in the profiled sections — a sampling gap when comparing against whole-gut scRNA-seq references."
  },
  {
    "type": "feature",
    "id": "organogenesis_spatial_germ_layer_unbiased_gene_detection",
    "action": "create",
    "title": "No Germ-Layer Detection Bias in seqFISH Embryo Atlas (mesoderm 21.0%, endoderm 25.9%, ectoderm 31.6%, extraembryonic 28.6%)",
    "cl_id": null,
    "parent": null,
    "notes": "Per-cell yield 196 ± 19.3 transcripts and 93.2 ± 6.6 genes (~26.6% of the 387-gene panel) with balanced germ-layer representation; supports cross-lineage comparability of the targeted panel and argues against transcript-detection bias distorting lineage abundance estimates."
  },
  {
    "type": "cell_identity",
    "id": "mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2",
    "action": "create",
    "title": "Mouse Embryonic Heart-Tube Cardiomyocyte (Ttn+ Popdc2-highest; Hand1+ Gata5+ posterior lateral plate; imputed Nkx2-5)",
    "cl_id": "CL:0000746",
    "parent": "cardiomyocyte",
    "notes": "E8.5–E8.75 seqFISH heart-tube population, spatially and morphologically distinct from gut tube in permutation contact maps; Ttn and Popdc2 highest, Hand1/Gata5 also mark posterior lateral plate mesoderm; Nkx2-5 only recovered by imputation. Sits ventral to the cardiac-associated mesenchymal mesoderm cluster 1 (BMP-enriched)."
  },
  {
    "type": "cell_identity",
    "id": "mouse_embryo_midbrain_prosencephalon_otx2_lmo1",
    "action": "create",
    "title": "Mouse Embryo Mesencephalon / Prosencephalon Neural Identity — Otx2+ Lmo1+ (rostral to the MHB)",
    "cl_id": "CL:0000540",
    "parent": "neuron",
    "notes": "Otx2 demarcates midbrain/forebrain with Six3, Lhx2, Pou3f1; Lmo1 is an Otx2+ midbrain DEG. Anti-correlated with Fgf8 at the MHB; Wnt1 rostrally regulates Otx2. Part of the 4-region / 7-subcluster brain reclustering in the Lohoff 2022 seqFISH atlas."
  },
  {
    "type": "cell_identity",
    "id": "mouse_embryo_hindbrain_gbx2_pax8_rhombencephalon",
    "action": "create",
    "title": "Mouse Embryo Rhombencephalon Neural Identity — Gbx2+ Pax8+ (caudal to the MHB)",
    "cl_id": "CL:0000540",
    "parent": "neuron",
    "notes": "Gbx2 marks the hindbrain caudal to the midbrain–hindbrain boundary; Pax8 is a Gbx2+ hindbrain DEG (66 DEGs |LFC|>0.2, FDR<0.05 vs Otx2+ midbrain). Fgf17 and ephrin-sorting genes (Ezr, Efna2, Efnb1) carry spatial signal on the boundary's two sides; En1 spans the boundary without bias."
  },
  {
    "type": "cell_identity",
    "id": "mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis",
    "action": "create",
    "title": "Mouse Embryo Gut-Tube Endoderm (Foxa1+ Cldn4+) Along the Anterior–Posterior Axis with Confirmed Hox Code",
    "cl_id": "CL:0000226",
    "parent": "definitive_endoderm_mixl1_primitive_streak",
    "notes": "Foxa1 and Cldn4 trace the gut tube along A–P at 8–12 ss with Hox-code confirmation; spatially aligned splanchnic mesoderm populations (Foxf1+) sit adjacent, evidencing endoderm–mesoderm signalling. Subtypes mapped jointly with Nowotschin E8.75 gut scRNA-seq: thyroid, thymus, lung, liver, pancreas, small intestine; large intestine not captured."
  },
  {
    "type": "cell_identity",
    "id": "mouse_embryo_endothelial_cdh5_interspersed",
    "action": "create",
    "title": "Mouse Embryo Endothelial Cell — Cdh5+, Interspersed Throughout the Embryo (Non-Coherent Spatial Distribution)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Cdh5 marks endothelial cells that are interspersed throughout the 8–12 ss embryo rather than spatially coherent — unlike cardiomyocytes and gut tube which are distinct in permutation contact maps. Illustrates that spatial coherence itself is a cell-type property, not a general assumption for targeted-panel spatial atlases."
  }
]
```