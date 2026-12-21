# CellWiki Dossier — domcke_2020_science

## Human Fetal Chromatin Accessibility Atlas (DESCARTES sci-ATAC-seq3)

### 1. Resource & Experimental Design

Domcke et al. (2020) constructed the **DESCARTES human fetal cell atlas** chromatin-accessibility arm: a **3-level single-cell combinatorial-indexing ATAC-seq (sci-ATAC-seq3)** survey of midgestation human development.

- **Scale**: 59 fetal samples from **15 organs**, ~1.6M cells profiled → **790,957 high-quality cells** from 53 samples.
- **Specimen**: **23 karyotypically normal fetuses, 89–125 days estimated post-conceptual age** (midgestation); 3 processing batches; barnyard sentinel tissue (trisomy 18 cerebrum) + mouse CH12-LX spike-in for batch/doublet control.
- **Not sampled**: bone marrow, bone, gonads, skin (inaccessible).
- **Companion assay**: matched-tissue **sci-RNA-seq3** (~5M cells, ~4M high-quality) from the same tissues/samples — used as the annotation reference.
- **Master peak set**: **1.05M sites spanning 532 Mb = 17.1% of the human genome**.
- **QC**: median **6,042 unique fragments/nucleus**; 49% of fragments in master peaks; 19% within ±1 kb of a TSS; **collision rate 1–4%**.

**Key assay innovation (sci-ATAC-seq3)**: bulk Tn5 tagmentation of nuclei with uniquely loaded Nextera ends, followed by **three successive rounds of combinatorial indexing — rounds 1 and 2 by ligation to each end of the Tn5 complex, round 3 by PCR** (no barcoded Tn5). Validated against v1 (2-level) and simultaneous-ligation 2-level protocols on mixed human/mouse suspension cells using two metrics: **library complexity** (estimated unique reads/cell) and **FRiTSS** (fraction of reads within 500 bp of a Gencode TSS — specificity proxy).

**Caveats**: ~0.8M ATAC cells vs ~4M RNA cells → small clusters may be missed; 9 unannotated clusters likely doublets; cell-type labels are intentionally broad/"preliminary" (54 main annotations, 59 including low-confidence).

---

### 2. Cell-Type Annotation Strategy (RNA-anchored, NNLS matching)

Two-tier annotation:
1. Annotate cell types in matching-tissue sci-RNA-seq from marker gene expression.
2. Per-tissue **Louvain clustering of sci-ATAC** → compute **gene-level accessibility scores** (transposition events in gene body + 2 kb upstream of TSS) → match ATAC clusters to RNA clusters by **non-negative least squares (NNLS) regression**.
3. **Manual refinement** using cluster-specific accessibility landscape at marker loci.

**Worked example**: initially unannotated cluster 8 displayed specific accessibility at ***TTR*** → merged into cluster 3 (**hepatoblasts**).

Output: UMAP of **790,957 cells**, **54 main cell types** across 15 organs; 172 initial clusters → 124 annotations → 54 unique cell-type annotations (1:1 correspondence with RNA "main cell type"; 54–59 incl. low-confidence). Related cell types colocalize in the global UMAP (blood lineages; secretory epithelium; PNS/CNS neurons) — grouping by **cell type, not batch or individual**.

**Broadly distributed lineages**: stromal (9 organs), endothelial (13/15 organs; absent in shallowly profiled cerebellum and eye), lymphoid (7), myeloid (10).

**Placenta — maternal-derived cells identified by low Y-chromosome read ratio** (in male fetuses) and souporcell genotype clustering:
- **PAEP+, MECOM+ epithelial cells** → maternal endometrial epithelium;
- **IGFBP1+, DKK1+ stromal cells** → maternal decidualized stroma;
- **lymphoid and a myeloid subgroup** → maternal origin.
- An unannotated placental cluster (GATA1::TAL1 motif enriched, co-clusters with erythroblasts) → **erythroblast** — a cell type absent from the matching placental RNA data.

---

### 3. Transcription Factor Regulators of Cell-Type-Specific Accessibility

**Method**: top enriched TF motif per cell type (from cell-type-specific peaks; fold-change = log10 mean motif occurrence in that cell type's peaks vs. rest; q < 0.01), hierarchically clustered. De novo motifs derived with HOMER on the 2,000 most specific peaks/cell type against CpG-matched genomic background. **Activator vs. repressor logic**: Pearson correlation (R) between motif enrichment (chromatin) and TF expression (sci-RNA-seq, ln(CPM+1)) across **455 TFs** with both values. Most TFs correlate positively; GO-annotated repressors have lower median R than activators (outliers due to incomplete GO).

**Named TFs and their contexts**:

| TF | Cell type / context | Direction |
|---|---|---|
| **POU2F1** | CNS excitatory neurons; highest in fetal-specific migrating excitatory neurons; peaks early in excitatory pseudotime (2.2-fold change, q=2.3e-4, in closing peaks) | Positive; proposed conserved inducer/maintainer of excitatory neuron fate |
| **SPI1/PU.1** | Myeloid lineage (placenta myeloid) | Positive |
| **TWIST-1** | Stromal cells (placenta) | — |
| **FOS::JUN (AP1)** | Extravillous trophoblasts | — |
| **GATA1::TAL1** | Erythroblast progenitor + early erythroblast_3 | — |
| **NFE2 / NFE2L2** | Erythroblast_1 (late); NFE-2-like motif most accessible in erythroblast_1 at GYPA distal element | — |
| **NFYB / KLF1** | Erythroblast_2/4 (late; GATA motif accessibility absent) | — |
| **CRX** | Retinal pigment cells & photoreceptors | — |
| **MEF2B** | Cardiomyocytes, skeletal muscle | — |
| **SRF** | Endocardial cells, smooth muscle | — |
| **HNF1B** | Enriched in **13 cell types** (specialized epithelial/secretory) — exception to cell-type specificity | — |
| **GFI1B** | Repressor; expression negatively correlates with motif accessibility (erythroblast/megakaryocyte) | Negative |
| **NFATc3** | Likely repressor (high expression, motif depleted), especially developing T cells | Negative |
| **FOXO3** | Ambiguous (activator unmodified / repressor phosphorylated) | Ambiguous |
| **REST** | Represses transcription but maintains accessible binding site — **not** distinguishable from activators by this analysis | Not resolved |
| **ERG + SOX15** | **De novo** enriched motifs in endothelial-specific peaks; ERG also megakaryocyte | — |
| **CTCF** | Only significantly enriched motif in site-cluster 1 → TAD boundaries/looping anchors | — |
| **SP, KLF, NRF1, ZFX, CCAAT** | De novo; promoter cluster 11 | — |
| **Rfx / Tal-related** | Opening over excitatory neuron pseudotime (maturation) | — |
| **Paired-related homeodomain + POU** | Closing over excitatory neuron pseudotime | — |
| **NFKB1/2** | More enriched in **mouse lymphoid and adult** B/T than fetal (adult B 1.5–1.6-fold; fetal B 1.1-fold; fetal T none) | Adult-biased |

**Caveat**: motif enrichment ≠ TF binding.

---

### 4. Within-Lineage Substructure

#### Blood (152,649 cells, all organs)
Reclustering resolves **myeloid, lymphoid, erythroblasts, megakaryocytes, HSCs, macrophages, B cells, NK/ILC3, T cells, dendritic cells**.

- **Macrophages** separate by tissue-of-origin; a **phagocytic macrophage** group predominantly in spleen (also liver, adrenal).
- **Microglia not detected** as a separate cluster in cerebrum (~0.25% prevalence — missed at this sampling depth).
- **Erythroblasts**: liver (highest ratio) > spleen > adrenal (erythropoiesis sites); also liver, adrenal, heart, placenta.
- **Globin locus**: **adult β- and fetal γ-globin promoters accessible; embryonic ε-globin promoter inaccessible** — chromatin-level confirmation of the globin switch.
- **Erythroblast subclusters** (5 Louvain clusters): distinct **progenitor** cluster (GATA1::TAL1/GATA) → **erythroblast_3** (early) → **erythroblast_1** (NFE2/NFE2L2) → **erythroblast_2/4** (NFYB/KLF1, no GATA motif). Late clusters occupy similar pseudotime → subpopulations rather than strict succession.
- **GYPA distal upstream regulatory element** (malaria parasite receptor) most accessible in erythroblast_1; megakaryocytes show negligible accessibility at the homologous locus.
- **Adrenal hematopoiesis**: fetal-specific HSC/progenitor peaks accessible in fetal (not adult) bulk adrenal DNase.

#### Vascular endothelium (27,576 cells; 13/15 organs)
- No single dominant JASPAR motif → **combinatorial control**.
- **Clusters by tissue-of-origin** (marked UMAP separation); clustering used top 20,000 endothelial-specific peaks per tissue merged to **94,023 unique peaks**.
- Tissue-specific TF motifs within top endothelial peaks: **FOXF1** (lung-specific; promoter-proximal FOXA2 motif), **CLEC1B** (liver-specific; GATA motif candidate element).
- Tissue-specific enhancers corroborated by accessibility in the tissue-of-origin track → **argues against doublet / ambient free-DNA artifacts**.
- **CLEC1B locus** accessible in liver endothelial cells and the small liver megakaryocyte cluster (platelet-expressed gene) — cross-lineage consistency check.

---

### 5. Site-Level Functional Element Catalog

- **Cicero co-accessibility**: 101 cell-type/tissue maps; **159M pairs tested → 6.3M co-accessible pairs** (score ≥0.1): 1.4M promoter–distal, 4.8M distal–distal, ~94K promoter–promoter. Examples: LCR–fetal/adult β-globin co-accessibility in erythroblasts; FOXF1 promoter–distal co-accessibility in lung endothelium.
- **Heritability (stratified LDSC, UKBB 34 phenotypes)**: **45/54 cell types** enriched for ≥1 phenotype; **32/34 phenotypes** enriched. Blood traits → blood types; neurological traits → neurons; high cholesterol → **hepatoblasts + intestinal epithelium**; T2D → islet endocrine, pancreatic acinar/ductal, hepatoblasts, stomach goblet; menopause age → **adrenocortical cells**.
- **Allelic imbalance (QuASAR)**: 586 SNPs (20% FDR) in liver & brain from 2 individuals; **rs61851769** (erythroblasts; disrupts a TAL1 site; upstream of *SLC30A1*; GWAS mean corpuscular hemoglobin); **rs362649** (excitatory neurons; *RELN* intron; cerebellar vermal lobule volume). Caveats: limited donor number, power differences across cell types; one hepatoblast signal likely contaminating erythroblasts.
- **UMAP of sites**: 447,879 regions ≥400 bp → **15 clusters**:
  - **Cluster 11** = promoters (10,983 sites; 75% within 1 kb TSS; CpG-rich; conserved; housekeeping 1.9-fold enriched).
  - **Cluster 1** = **CTCF-only** (41,128 sites; overlaps looping anchors, 15% of looping CTCF peaks, > non-looping controls).
  - **Cluster 0** = narrowest sites, lowest accessibility, no clear motif → possibly rare/transient states or noise.
- **Catalog overlap**: 66% of human accelerated regions; 75% of VISTA enhancers; 23% of mouse 8-week ATAC peaks lifted, 60% overlap — enriched for neurons/myelination/promoters, depleted for immune/hematopoietic/placenta.

---

### 6. Developmental Dynamics — Excitation Neuron Pseudotime

**48,733 excitatory neurons**, 7 Louvain clusters, pseudotime trajectory: **migrating → maturing → deep-layer differentiated**.

- **3,387 pseudotime-dependent sites** (10% subsample of accessible sites; negative binomial regression, p < 0.05 Wald test); curves scaled to % of each site's maximum accessibility; rows ranked by pseudotime at half-maximal accessibility.
- Motif enrichment in dynamic sites: logistic regression (motif presence/absence → trend category), Benjamini–Hochberg q < 0.05.
- **Opening motifs**: Rfx-related, Tal-related. **Closing motifs**: paired-related homeodomain, POU factors. **POU2F1** expression peaks early in excitatory pseudotime (matching sci-RNA-seq).
- Top peaks in migrating excitatory neurons: 4 intronic neuronal genes, 4 intronic ncRNAs, 2 distal conserved (one overlapping a **negative VISTA element**).

**Cross-stage integration** (adult blood 63,883 nuclei; adult cortex 12,557 nuclei; Signac; strong batch-effects caveat): fetal blood clusters by cell type and sits closer to naive subtypes. **Fetal excitatory neuron subgroups 1 & 2 do not overlap adult cortex**; they instead match developing cortex (GW17–18) — i.e. **migrating and maturing excitatory neuron states are fetal-restricted**.

**Trait enrichment by neuronal subtype**: bipolar disorder and number of children born to males → inhibitory neuron subtype 2; educational attainment stronger in deep-layer excitatory; anorexia in maturing excitatory.

---

### 7. Summary of Novel Contributions

1. **sci-ATAC-seq3**: ligation-based 3-round combinatorial-indexing ATAC achieving ~800K high-quality nuclei at low collision (1–4%).
2. First **1.05M-peak, 15-organ fetal chromatin atlas** with matched RNA-seq for the same samples.
3. **TF activator/repressor discrimination** by motif–expression correlation across 455 TFs; RNATc3 nominated as repressor.
4. **Endothelial chromatin identity is tissue-of-origin-defined** (94,023 tissue-specific peaks; FOXF1 lung, CLEC1B liver).
5. **Maternal cell detection in placenta** via Y-read ratio / genotype clustering (PAEP+ MECOM+ endometrial epithelium; IGFBP1+ DKK1+ decidual stroma).
6. **Globin switch at chromatin level** (β/γ accessible, ε inaccessible) and GYPA distal element as erythroblast_1-specific.
7. **Cell-type-stratified heritability across 34 UKBB traits** and QuASAR allelic imbalance implicating rs61851769 (TAL1) and rs362649 (*RELN*).
8. **Site-cluster functional taxonomy**: promoter cluster 11 and CTCF-only looping-anchor cluster 1.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "domcke2020_human_fetal_chromatin_accessibility_atlas",
    "action": "create",
    "title": "Human Fetal Cell Atlas of Chromatin Accessibility — DESCARTES sci-ATAC-seq3 (Domcke 2020; 15 organs, 790,957 cells, 1.05M master peaks, 54 cell types)",
    "cl_id": null,
    "parent": null,
    "notes": "59 fetal samples, 15 organs, 23 fetuses 89-125 post-conceptual days, 3 batches; companion sci-RNA-seq3 (~5M cells); master peak set 1.05M sites = 532 Mb = 17.1% genome; median 6,042 unique fragments/cell, 49% in peaks, 19% near TSS, collision 1-4%; missing bone marrow/bone/gonads/skin; related to existing context fetal_15_tissue_reprocessed_atac_integration_zhang2021 (Zhang 2021 reprocessed fetal arm)."
  },
  {
    "type": "assay",
    "id": "sci_atac_seq3_three_level_ligation_indexing",
    "action": "create",
    "title": "sci-ATAC-seq3 — Three-Level Combinatorial-Indexing ATAC-seq (bulk Tn5 tagmentation; indexing rounds 1 & 2 by successive ligation to each Tn5 end; round 3 by PCR; no barcoded Tn5)",
    "cl_id": null,
    "parent": null,
    "notes": "Validated on human/mouse mixed suspension cell lines against v1 (2-level) and simultaneous-ligation 2-level using library complexity (estimated unique reads/cell, Picard) and FRiTSS (fraction reads within 500 bp of Gencode TSS); collision rate 1-4%; Distinguished from existing sci_atac_seq_polyploid_nucleus_workflow and sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021."
  },
  {
    "type": "assay",
    "id": "nnls_gene_activity_cluster_matching_atac_to_rna",
    "action": "create",
    "title": "NNLS Gene-Activity Cluster Correspondence (sci-ATAC Louvain clusters → gene-activity scores (gene body + 2 kb upstream TSS) → non-negative least squares match to matched-tissue sci-RNA-seq clusters) + marker-locus manual refinement",
    "cl_id": null,
    "parent": null,
    "notes": "172 initial clusters → 124 annotations → 54 unique cell-type annotations; worked example: unannotated cluster 8 showed TTR accessibility → merged into cluster 3 hepatoblasts; dependent on reference RNA dataset."
  },
  {
    "type": "assay",
    "id": "tf_motif_expression_correlation_activator_repressor_classification",
    "action": "create",
    "title": "Motif-Enrichment vs TF-Expression Pearson Correlation for Activator/Repressor Classification (455 TFs; chromVAR-style enrichment × sci-RNA-seq ln(CPM+1))",
    "cl_id": null,
    "parent": null,
    "notes": "Positive R → activating; negative → repressive (GFI1B); NFATc3 predicted repressor in developing T cells; FOXO3 ambiguous (phospho-dependent); REST NOT distinguished from activators (maintains accessible site while repressing); GO-annotated repressors show lower median R; de novo HOMER PWM on 2,000 most specific peaks per cell type, CpG-matched background; caveat: motif enrichment ≠ TF binding."
  },
  {
    "type": "feature",
    "id": "pou2f1_motif_excitatory_neuron_maturation_dynamics",
    "action": "create",
    "title": "POU2F1 Motif — Conserved Excitatory-Neuron Fate Regulator (peak expression early in excitatory pseudotime; 2.2-fold enrichment, q=2.3e-4, in pseudotime-closing peaks)",
    "cl_id": null,
    "parent": null,
    "notes": "Highest in fetal-specific migrating excitatory neurons; enriched in CNS excitatory neurons including mouse; proposed conserved inducer/maintainer of excitatory neuron fate; expression dynamic over pseudotime in matching sci-RNA-seq excitatory neurons."
  },
  {
    "type": "feature",
    "id": "excitatory_neuron_pseudotime_dynamic_accessibility_3387_sites",
    "action": "create",
    "title": "Excitatory Neuron Pseudotime Dynamic Accessibility (48,733 cells; 7 clusters; migrating → maturing → deep-layer differentiated; 3,387 pseudotime-dependent sites, negative binomial regression p<0.05)",
    "cl_id": null,
    "parent": null,
    "notes": "Opening motifs: Rfx-related, Tal-related; closing motifs: paired-related homeodomain + POU factors; logistic regression motif-trend test with BH q<0.05; migrating top peaks: 4 intronic neuronal genes, 4 intronic ncRNAs, 2 distal conserved (one overlapping negative VISTA element); fetal migrating/maturing excitatory states do NOT match adult 10x cortex — match developing cortex GW17-18."
  },
  {
    "type": "feature",
    "id": "chromatin_level_globin_switch_beta_gamma_accessible_epsilon_inaccessible",
    "action": "create",
    "title": "Globin-Switch Chromatin Accessibility — Adult β- and Fetal γ-Globin Promoters Accessible, Embryonic ε-Globin Promoter Inaccessible in Midgestation Erythroblasts",
    "cl_id": null,
    "parent": null,
    "notes": "LCR–β-globin co-accessibility by Cicero in erythroblasts; complements existing feature fetal_haemoglobin_gower_to_fetal_switch (transcriptional arm); erythroblasts liver > spleen > adrenal."
  },
  {
    "type": "feature",
    "id": "erythroblast_subclusters_gata1_tal1_nfe2_klf1_succession",
    "action": "create",
    "title": "Erythroblast Chromatin Subpopulations (5 Louvain clusters): progenitor (GATA1::TAL1) → erythroblast_3 (early) → erythroblast_1 (NFE2/NFE2L2) → erythroblast_2/4 (NFYB/KLF1, GATA-motif absent); late clusters are subpopulations rather than succession",
    "cl_id": null,
    "parent": null,
    "notes": "GYPA distal upstream regulatory element (malaria parasite receptor) most accessible in erythroblast_1, negligible in megakaryocytes; NFE-2-like motif at GYPA element; extends existing erythroblast_chromatin_atac_beta_globin_cluster13."
  },
  {
    "type": "feature",
    "id": "endothelial_tissue_of_origin_chromatin_identity_94023_peaks",
    "action": "create",
    "title": "Tissue-of-Origin Endothelial Chromatin Identity (13/15 organs; 94,023 merged tissue-specific peaks; FOXF1 lung, CLEC1B liver with GATA-motif element; no single dominant JASPAR motif — combinatorial control)",
    "cl_id": null,
    "parent": null,
    "notes": "27,576 endothelial cells; tissue-specific enhancers corroborated by accessibility in tissue-of-origin track (argues against doublet/ambient-DNA artifacts); CLEC1B accessible in liver EC AND liver megakaryocyte cluster (platelet gene) cross-lineage consistency; relates to existing feature organ_specific_ec_program_retention and endothelial_artery_clu_low_collagen lineage."
  },
  {
    "type": "feature",
    "id": "maternal_cell_detection_placenta_y_read_ratio_souporcell",
    "action": "create",
    "title": "Maternal Cell Identification in Fetal Placentome — Low Y-Chromosome Read Ratio (male fetuses) + souporcell Genotype Clustering",
    "cl_id": null,
    "parent": null,
    "notes": "Maternal populations: PAEP+ MECOM+ endometrial epithelium; IGFBP1+ DKK1+ decidualized stroma; lymphoid; a myeloid subgroup; unannotated GATA1::TAL1-enriched cluster = erythroblast absent from placental RNA data."
  },
  {
    "type": "feature",
    "id": "ccre_site_cluster_promoter_11_ctcf_loop_anchor_1_region_umap",
    "action": "create",
    "title": "Site-Cluster Functional Taxonomy of 447,879 Accessible Regions (15 Louvain clusters on 88,983-cell subsample): cluster 11 promoters (10,983 sites, 75% within 1 kb TSS, CpG-rich, housekeeping 1.9×), cluster 1 CTCF-only (41,128 sites, looping anchors), cluster 0 narrow/low/no-motif",
    "cl_id": null,
    "parent": null,
    "notes": "CTCF inside looping regions (8,253 GM12878 CTCF peaks overlapping CTCF motifs) vs equal ChIP-score-matched non-looping controls; cluster 0 = possible transient/rare states or noise; de novo PWMs per cluster (HOMER, CpG-matched background); pioneer TF motifs boldfaced."
  },
  {
    "type": "feature",
    "id": "fetal_chromatin_ldsc_34_trait_celltype_enrichment",
    "action": "create",
    "title": "Fetal cCRE Stratified-LDSC Heritability Enrichment (UKBB 34 phenotypes; 45/54 cell types and 32/34 phenotypes enriched; T2D in islet/acinar/ductal/hepatoblast/goblet; cholesterol in hepatoblasts; menopause in adrenocortical cells)",
    "cl_id": null,
    "parent": null,
    "notes": "Top 10,000 specific sites per cell type; neurological traits in neurons; blood traits in blood lineages; complement to existing assay cell_type_stratified_ldsc_gwas_enrichment; trait-by-neuronal-subtype: bipolar & male number-of-children in inhibitory subtype 2, educational attainment stronger deep-layer excitatory, anorexia maturing excitatory."
  },
  {
    "type": "feature",
    "id": "quasar_allelic_imbalance_rs61851769_rs362649",
    "action": "create",
    "title": "sci-ATAC Allelic Imbalance (QuASAR; 586 SNPs at 20% FDR, liver & brain, 2 individuals): rs61851769 disrupts TAL1 site upstream of SLC30A1 (mean corpuscular hemoglobin GWAS, erythroblasts); rs362649 in RELN intron (cerebellar vermal lobule volume, excitatory neurons)",
    "cl_id": null,
    "parent": null,
    "notes": "Caveats: limited individual number, power differences across cell types; one hepatoblast signal likely contaminating erythroblasts; complements existing feature ad_pd_gwas_non_coding_variant_tier_framework."
  },
  {
    "type": "feature",
    "id": "adrenal_fetal_hematopoiesis_chromatin_accessibility",
    "action": "create",
    "title": "Fetal Adrenal Hematopoiesis Chromatin Signature — HSC/Progenitor-Specific Peaks Accessible in Fetal but Not Adult Bulk Adrenal DNase",
    "cl_id": null,
    "parent": null,
    "notes": "Adrenal gland is one of three erythroblast sites (liver > spleen > adrenal); supports midgestation adrenal HSC niche; connects to existing fetal_liver_hsc_mpp_central_node and hsc_mpp_gestational_potency_switch_trilineage_decline."
  }
]
```