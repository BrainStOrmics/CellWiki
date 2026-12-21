# Integrative Single-Cell Atlas of the Adult Human Brain: Transcriptional and Epigenetic Cell-Type Taxonomy (Lake et al., 2018)

## 1. Study Overview & Experimental Design

Lake et al. (2018, *Nature Biotechnology*, doi:10.1038/nbt.4038) generated the first **integrative single-nucleus multimodal atlas of the adult human brain**, pairing **snDrop-seq** (nuclear transcriptome) and **scTHS-seq** (single-cell transposome hypersensitive-site chromatin accessibility) on matched post-mortem tissue. Three regions were sampled:

| Region | Brodmann area | snDrop-seq nuclei | scTHS-seq nuclei |
|---|---|---|---|
| Visual cortex | BA17 (V1) | 19,368 | 13,232 |
| Frontal cortex | BA6/BA9/BA10 | 10,319 | 4,753 |
| Lateral cerebellar hemisphere | CBL | 5,602 | 9,921 |

Total: **36,166 snDrop-seq nuclei** (35,289 resolved; 20 experiments, 46 libraries; visual 5 donors, frontal 4, cerebellum 4) and **32,869 scTHS-seq nuclei** (3 donors, one per region; 15,786 assigned to combined cell-type profiles). snDrop-seq median: 928 UMIs / 719 genes per nucleus (~6,200 usable reads). scTHS-seq: 287,381 accessible peaks / 144 Mb; median 10,168 unique accessibility reads/cell. **379 TFs** screened via JASPAR PWMs.

**Key methodological pairing**: the transcriptional taxonomy (~35 clusters) was mapped onto epigenomic subtypes through a two-headed gradient-boosting workflow — (a) GBM models trained to predict differentially accessible chromatin sites from differentially expressed genes at each hierarchical binary split (10× CV), and (b) the reciprocal accessibility→expression model — followed by Fisher's exact tests, permutation/scFDR peak calling (SPP), censored-Poisson clustering, and 90/10 stability cross-validation (AUC). scTHS-seq alone resolves subtypes **worse** than snDrop-seq; expression-guided GBM refinement is required (e.g., to separate L4 from L5/6 excitatory neurons).

## 2. Cell-Type Taxonomy

### 2.1 Excitatory Neurons (Ex) & Cerebellar Granule Cells
- **Pan-marker**: SLC17A7+, GRM4+ (shared between cortical Ex and cerebellar granule cells).
- **14 distinct subtypes**, distinguished chiefly by cortical laminar orientation:
  - **Layer 5**: HS3ST5−PCP4+ (Ex5a) vs. HS3ST5+PCP4− (Ex5b).
  - **Layer 6**: HTR2C+PCP4+TLE4+ (Ex6a) vs. HTR2C−TLE4+ (Ex6b).
  - **Layer 3/4 (visual-cortex expansion)**: RORB+PCP4+ (Ex3b), RORB+ NEFM^hi (Ex3c), RORB+PHACTR2+EYA4+ (Ex3d).
  - **EYA4+ Ex3d is layer 4 visual-cortex-specific** — absent from frontal cortex; validated by RNAscope ISH and Allen Human Brain Atlas chromogenic ISH (CBLN2+, PCP4+, SLC17A7+EYA4+ double-positive counts across pial→white-matter tracts).
- **Epigenomic integration groupings**: ExL4 (=Ex2–4) vs. ExL5/6 (=Ex5–8); TF-activity classes ExL23 / ExL4 / ExL56.
- **Cerebellar granule cells (Gran)**: the massively oversampled cerebellar population (major driver of denominator shift in deconvolution).

### 2.2 Inhibitory Neurons (In) & Purkinje Cells
- **Pan-marker**: GAD1+ (In, Purk); Purk co-expresses GAD1/GAD2.
- **13 subtypes** defined by canonical interneuron markers (**VIP, RELN, PVALB, SST**) plus subtype-restricted genes (**THSD7B, CA8, GLCE**):
  - **In1a**: RELN+CCK+CNR1+ (layer 1).
  - **In1d**: VIP+CALB2+TAC3+ (upper layers).
  - **In6a**: PVALB+CA8+ (concentrated around layer 4) vs. **In6b**: PVALB+TAC1+ (peripheral).
  - **In7**: SST+CALB1+ (upper layer) vs. **In8**: SST+CALB1− (lower layer).
- **Developmental-origin groupings resolved epigenetically**: **InA** (medial ganglionic eminence-derived) vs. **InB** (lateral/caudal ganglionic eminence-derived). Further InA/InB subdivision was **not stably resolvable** by accessibility alone (Fig. 3: In4 vs. In1,2,3 split unstable; In1,2,3,4 vs. In6,7,8 split high-AUC).
- **Purkinje subtypes**: **Purk1 = GAD1+ SORCS3+** vs. **Purk2 = GAD1+ SORCS3−/low**, validated by GAD1/SORCS3 multiplex fluorescent RNAscope; quantified proportions reported.

### 2.3 Non-Neuronal Populations (Cortex + Cerebellum)
- **Astrocytes (Ast)**: cortical type, present in all three regions.
- **Ast_Cer (cerebellar/Bergmann glia; velate-adjacent)**: **ALDH1A1+, GRIA1+ (GluA1), SLC1A3+ (GLAST)**; enriched AMPA-receptor program; supports/modulates Purkinje synapses and laminar development. Velate astrocytes show a cortical-astrocyte-like signature.
- **Oligodendrocytes (Oli)**: mature/myelinating **PLP1, MBP, MOG**; scTHS-seq: OPC 505 vs. Oli 4,572 nuclei. **No mouse-like sub-clustering into juvenile states** in adult human.
- **OPCs**: **PDGFRA, CSPG4, SOX6, VCAN** plus committed-progenitor markers **ITPR2, NEU4**; cortical-like pair **LUZP2+CASK+**.
- **OPC_Cer (cerebellar-specific)**: **ORAOV1+LRP6+RCN2+**.
- **Microglia (Mic)**, **Endothelial (End)**, **Smooth muscle/pericytes (Per)**: Ast, End, Mic are shared across all three regions.

## 3. Adult Remyelination Trajectory (Visual Cortex)

Diffusion-map (Destiny) pseudotime orders **OPC → immature oligodendrocyte (iOli) → mature oligodendrocyte (mOli)**; the iOli signature is independent of experimental batch.

- **Glutamate-receptor program**: AMPA/kainate-family genes (GRIK/GRIN-family as reported) enriched in OPC/iOli; **NMDA-receptor genes GRIN2A, GRIN2B enriched only in iOli** — supporting the model that amino-acid/glutamate signaling (not GABA) is the operative neuronal-activity-linked glia-axon signal in human white matter.
- **Six-stage ontogeny progression**: (I) neurogenesis → (II) glutamate receptor activity → (III) synaptic transmission → (IV) ion channel activity → (V) membrane assembly → (VI) axon ensheathment.
- **Regulatory code**: OPC- and iOli-accessible sites are near-mutually exclusive; **SOX9 TF activity** at OPC-accessible sites, **TCF4 TF activity** at iOli-accessible sites (Wnt/β-catenin-linked).
- **Niche relationship**: CNS myelin/remyelination depends on neuronal activity and axon-OPC synaptic signaling; cerebellar Oli are mostly non-cerebellar-derived (minority from local progenitors).

## 4. Disease-Risk-Variant Mapping (Cell-Type-Specific Regulatory Enrichment)

GWAS SNPs (GRASP, p < 1×10⁻⁶) extended ±100 kb, merged, top-50 most significant SNPs; overlaps with scTHS-seq peaks counted vs. permuted background, yielding enrichment **Z-scores** (`Z > 1.96` significant).

- **Alzheimer's disease → Microglia** (Z = 5.41), validated against published bulk microglia ATAC-seq (Gosselin et al.).
- **Example locus**: **BIN1** (AD-associated) — putative AD causal SNP lies within a **PU.1 (SPI1) binding footprint** in microglia chromatin.
- **Non-brain control diseases**: autoimmune traits (Crohn's disease, celiac disease, Type 1 diabetes) enriched in **Mic / End**, not neurons — establishing cell-type specificity discriminative for brain vs. systemic traits.
- **Enrichment is non-uniform across cell types** → disease-specific pathogenic cell-type predictions (AD: glial/microglial contribution vs. neuron-intrinsic).

## 5. Assays & Technical Caveats

- **snDrop-seq**: droplet 3′-polyA capture of nuclear mRNA + pre-mRNA; heating-based nuclear membrane lysis; mouse–human mixing gives low doublet rate (**2–11%**).
- **scTHS-seq**: barcoded transposomes (384 6-bp barcodes) + combinatorial indexing + Tn5 "super-mutant" Tn5059 with IVT linear amplification; better **distal-enhancer** coverage than ATAC-seq; low collision rates by species mixing.
- **Bias/caveats**: nuclear data systematically biased toward **longer genes**; neurons over-represented at the expense of Ast/End (uneven detection for low-transcription cell types) → **cell-type proportions are unreliable**; shallow per-cell coverage; scTHS-seq alone has lower subtype resolution. Critically, snRNA-vs-scRNA marker concordance benchmarks anchor the nuclear-to-cellular mapping (transposability of markers ≈ r = 0.87).
- **Resolution gaps**: mouse-observed cortical astrocyte and oligodendrocyte subpopulations **not resolved** in this adult human archival data (ambiguous causes: nuclear isolation, glial depth, tissue/region, archival effects, or true adult human limits); morphologically distinct cerebellar hemisphere cell types unresolved due to low abundance + granule-cell oversampling.
- **Validation assays**: multiplex fluorescent RNAscope (SLC17A7, EYA4, GAD1, SORCS3), chromogenic RNAscope (CBLN2, PCP4), Allen Human Brain Atlas ISH, Human Protein Atlas immunostains.

## 6. Integration Context

This dataset anchors the **archived post-mortem brain DroNc-seq/scTHS-seq modality** in the KB (existing context `archived_postmortem_brain_droncseq_habib2017`). It provides:
1. The canonical **adult human cortical excitatory laminar taxonomy** (L3/4 RORB/EYA4 vs. L5 HS3ST5/PCP4 vs. L6 HTR2C/TLE4), which is distinct from and complementary to existing lineage pages (`cortical_excitatory_pseudolineage`, `forebrain_gabaergic_lineage`).
2. **Cerebellar-specific identities** absent from the KB: granule cells, Bergmann-glia-like Ast_Cer (ALDH1A1+/GRIA1+/SLC1A3+), cerebellar OPC (ORAOV1+/LRP6+/RCN2+), and Purkinje subtype heterogeneity (SORCS3 axis).
3. A **disease-variant enrichment framework** (GWAS SNP → cell-type-specific open chromatin, PU.1/BIN1 microglial AD locus) which fills the KB's current gap for brain-disease regulatory mapping `feature` pages.
4. Human-specific corrections to mouse-derived brain glial taxonomies (absence of juvenile oligodendrocyte sub-clusters; cerebellar OPC/oligodendrocyte origin asymmetry).

```json entity-manifest
[
  {"type": "context", "id": "adult_human_brain_integrative_sn_atlas_lake2018", "action": "create", "title": "Adult Human Brain Integrative Single-Nucleus Atlas (Lake 2018; snDrop-seq + scTHS-seq; V1 BA17, frontal BA6/9/10, cerebellum)", "cl_id": null, "parent": null, "notes": "Post-mortem adult human; 36,166 snDrop-seq nuclei (35,289 resolved) + 32,869 scTHS-seq nuclei; 3 regions; 20 experiments/46 libraries; paired multimodal chromatin-accessibility integration via gradient boosting + hierarchical splits."},
  {"type": "cell_identity", "id": "cortical_excitatory_l34_rorb_eya4", "action": "create", "title": "Cortical Layer 3/4 Excitatory Neuron Subtypes (RORB+PCP4+, RORB+ NEFM-hi, RORB+PHACTR2+EYA4+; Ex3b/3c/3d)", "cl_id": "CL:0002609", "parent": "cortical_excitatory_pseudolineage", "notes": "Pan SLC17A7+/GRM4+; EYA4+ Ex3d is layer-4 visual-cortex-specific (absent frontal), validated by RNAscope/Allen ISH. Epigenomic grouping ExL4 (=Ex2-4)."},
  {"type": "cell_identity", "id": "cortical_excitatory_l5_hs3st5_pcp4", "action": "create", "title": "Cortical Layer 5 Excitatory Neuron (HS3ST5−PCP4+ Ex5a vs HS3ST5+PCP4− Ex5b)", "cl_id": "CL:0002609", "parent": "cortical_excitatory_pseudolineage", "notes": "Layer 5 SLC17A7+/GRM4+; two subtypes distinguished by HS3ST5/PCP4; part of ExL56 epigenomic class."},
  {"type": "cell_identity", "id": "cortical_excitatory_l6_htr2c_tle4", "action": "create", "title": "Cortical Layer 6 Excitatory Neuron (HTR2C+PCP4+TLE4+ Ex6a vs HTR2C−TLE4+ Ex6b)", "cl_id": "CL:0002609", "parent": "cortical_excitatory_pseudolineage", "notes": "Layer 6 SLC17A7+/GRM4+ corticothalamic-like; TLE4 axis; merged in ExL56 (Ex5-8) TF-activity class."},
  {"type": "cell_identity", "id": "cortical_interneuron_in1_reln_vip", "action": "create", "title": "Cortical Interneuron Subtypes In1 (RELN+CCK+CNR1+ In1a; VIP+CALB2+TAC3+ In1d)", "cl_id": "CL:0000118", "parent": "forebrain_gabaergic_lineage", "notes": "GAD1+; layer-1 RELN/CCK/CNR1 and upper-layer VIP/CALB2/TAC3; InA (MGE-derived) group resolved epigenetically; InA/InB subdivision depth-limited."},
  {"type": "cell_identity", "id": "cortical_interneuron_pvalb_ca8", "action": "create", "title": "Cortical PVALB+ Interneuron (CA8+ In6a layer-4-associated vs TAC1+ In6b peripheral)", "cl_id": "CL:0000118", "parent": "forebrain_gabaergic_lineage", "notes": "PAVALB-adjacent basket/chandelier-like; CA8 enrichment near layer 4 is the discriminating axis; In6-enriched chromatin validates the In1-4 vs In6-8 split."},
  {"type": "cell_identity", "id": "cortical_interneuron_sst_calb1", "action": "create", "title": "Cortical SST+ Interneuron (CALB1+ upper-layer In7 vs CALB1− lower-layer In8)", "cl_id": "CL:0000118", "parent": "forebrain_gabaergic_lineage", "notes": "GAD1+; CALB1 (calbindin) marks laminar-restricted SST interneurons; group tracks InB-adjacent chromatin state."},
  {"type": "cell_identity", "id": "cerebellar_granule_cell", "action": "create", "title": "Cerebellar Granule Cell (Gran; SLC17A7+ GRM4+; massively oversampled)", "cl_id": "CL:0000120", "parent": "neuron", "notes": "SLC17A7+/GRM4+ glutamatergic cerebellar granule; oversampling drives denominator effects in cerebellar deconvolution; part of Ex/Gran pan-marker program."},
  {"type": "cell_identity", "id": "purkinje_cell_sorcs3_subtype", "action": "create", "title": "Cerebellar Purkinje Cell Subtypes (Purk1 GAD1+SORCS3+ vs Purk2 GAD1+SORCS3−)", "cl_id": "CL:0000121", "parent": "purkinje_cell", "notes": "Two Purkinje populations resolved by SORCS3; validated by GAD1/SORCS3 multiplex RNAscope. NOTE: existing purkinje_cell page has canonical Pcp2/Calb1/Itpr1 markers — this item is the SORCS3-resolved human subtype axis; consider updating purkinje_cell or linking as human subtype."},
  {"type": "cell_identity", "id": "bergmann_glia_cerebellar_astrocyte", "action": "create", "title": "Cerebellar Specialized Astrocyte / Bergmann-Glia-Like (Ast_Cer; ALDH1A1+ GRIA1+ SLC1A3+)", "cl_id": "CL:0000127", "parent": "astrocyte", "notes": "Cerebellar-specific AMPA-receptor-enriched astrocyte; supports/modulates Purkinje synapses and laminar development; velate astrocytes show cortical-like signature (mouse-only subresolution caveat)."},
  {"type": "cell_identity", "id": "cerebellar_opc_oraov1_lrp6", "action": "create", "title": "Cerebellar-Specific OPC (OPC_Cer; ORAOV1+ LRP6+ RCN2+)", "cl_id": "CL:0002086", "parent": "oligodendrocyte", "notes": "Cerebellar OPC distinct from cortical OPC (LUZP2+CASK+); cerebellar oligodendrocytes are mostly non-cerebellar-derived."},
  {"type": "cell_identity", "id": "immature_oligodendrocyte_iOLi", "action": "create", "title": "Immature Oligodendrocyte (iOli; intermediate remyelination state, TCF4-Wnt-active)", "cl_id": "CL:0002453", "parent": "oligodendrocyte", "notes": "Diffusion-map pseudotime intermediate between OPC and mature Oli in adult human visual cortex; GRIN2A/GRIN2B-enriched (NMDA-receptor program); SOX9 at OPC, TCF4 at iOli near-mutually-exclusive accessibility."},
  {"type": "feature", "id": "adult_human_remyelination_glutamate_ontogeny", "action": "create", "title": "Adult Human Remyelination Ontogeny Program (OPC → iOli → mOli; six stages; AMPA/kainate vs NMDA shift; SOX9→TCF4)", "cl_id": null, "parent": null, "notes": "Six ordered stages: neurogenesis → glutamate receptor activity → synaptic transmission → ion channel activity → membrane assembly → axon ensheathment; supports neuronal-activity/axon-OPC synaptic signaling model of remyelination."},
  {"type": "feature", "id": "gwas_snp_celltype_chromatin_enrichment", "action": "create", "title": "GWAS SNP → Cell-Type-Specific Open-Chromatin Enrichment (100-kb windows; permutation Z-scores; AD→Microglia; BIN1/PU.1 locus)", "cl_id": null, "parent": null, "notes": "GRASP p<1e-6 SNPs, ±100 kb, top 50; overlap vs permutation background; AD→Mic Z=5.41, validated vs bulk microglia ATAC; autoimmune traits enrich Mic/End not neurons; PU.1 footprint at BIN1."},
  {"type": "assay", "id": "scths_seq", "action": "create", "title": "scTHS-seq — Single-Cell Transposome Hypersensitive-Site Sequencing (Tn5 super-mutant Tn5059 + IVT, 384-barcode combinatorial indexing)", "cl_id": null, "parent": null, "notes": "Better distal-enhancer coverage than ATAC-seq; low collision rates via mouse-human mixing; 287,381 peaks/144 Mb; lower subtype resolution than snDrop-seq without expression-guided GBM."},
  {"type": "feature", "id": "snrna_scatac_gbm_crossmodality_mapping", "action": "create", "title": "Transcriptional-To-Epigenomic Subtype Mapping via Paired Gradient-Boosting Models (DEG→DAS prediction + hierarchical Fisher splits; cross-validation AUC)", "cl_id": null, "parent": null, "notes": "Two GBMs (expr→accessibility, accessibility→expression; pretrained on visual cortex Ast/Oli; distance-to-TSS features; 10× CV) plus iterative binary splits with Fisher's exact tests, SPP permutation peak calling, censored-Poisson clustering, 90/10 stability."}
]
```