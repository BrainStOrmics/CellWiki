# Dossier: Zhang et al. (2021) *Cell* — A Single-Cell Atlas of Chromatin Accessibility in the Human Genome

## 1. Study Identity & Scope

Zhang, K. et al. (2021), *Cell* 184: 10.1016/j.cell.2021.10.024 (IF 45.5). The first **cross-organ, cross-life-stage human chromatin-accessibility atlas**, built by applying **sci-ATAC-seq** (combinatorial cellular indexing) to flash-frozen primary tissues. Two life stages only (adult and fetal), with no expression, histone, methylation, 3D-conformation or spatial readout — pure accessibility of dissociated nuclei (internal "Accessibility-Only Modality" caveat applies).

| Component | Adult arm | Fetal integration (Domcke 2020 reprocessed) | Combined |
|---|---|---|---|
| Tissue types | 30 (GTEx/ENTEx postmortem) | 15 | — |
| Nuclei (high-quality) | **615,998** | ~707,000 (integrated) | **1,323,041** |
| QC | median 2,822 unique fragments/nucleus; mean TSS enrichment 12.8 ± 3.2; mean 6,464 raw reads; median duplication 44.88% | identical QC/clustering | — |
| Cell types | **111 clusters** (30 major groups → two-round clustering) | 111 cell types | **222 cell types** |
| cCREs | **890,130** non-overlapping | 802,025 | **1,154,611** |
| Genome coverage | — | — | **14.8% of human genome** |

**Lineage observations.** Endothelial and myeloid cells cluster **by cell type, not by tissue or donor** (prevalent, cross-organ). Fibroblasts resolve into **7 subtypes** spanning diverse tissues — a shared core fibroblast cCRE set plus subtype-unique regulatory elements. Tissue-restricted specialized types (thyroid follicular cells, lung pneumocytes, hepatocytes) are each confined to one tissue. GI epithelium subdivides into 3 colon epithelial clusters, 1 small-intestine enterocyte cluster and 2 goblet clusters (colon vs small intestine); the three rarest gut types are **enterochromaffin (0.060%)**, **tuft (0.050%)** and **Paneth (0.045%)**. Cardiomyocytes split into atrial and ventricular with high heart-enhancer accessibility (z ≈ 1.41 and 1.43).

**Coverage caveat.** 44/111 adult cell types (40%) showed **no significant correlation with any ENCODE bulk DNase-seq biosample**; their median maximal tissue abundance is 3.2% and 36/44 (81.8%) are <10% of cells in any tissue — i.e. bulk chromatin references systematically under-represent rare/unique populations.

## 2. cCRE Architecture

**Novelty relative to bulk registries.** The adult-only union comprises 890,130 cCREs (58.9% of the ENCODE cCRE registry), including **420,152 previously unannotated elements**. The fetal+adult union covers 58.5% of EpiMap and 69.7% of the ENCODE cCRE registry, with 34.8% (EpiMap) and 51.0% (ENCODE) — i.e. the majority of the regulatory lexicon — previously unannotated. Distributed via Mendeley Data (10.17632/yv4fzv6cnm.1) and CATLAS (http://catlas.org/humanenhancer).

**Genomic geometry.** **80.94% of cCREs lie >2,000 bp from annotated TSSs**. TSS/promoter-proximal cCREs show higher sequence conservation and higher accessibility; gene-distal cCREs are less accessible with **larger accessibility variance across cell types and species** — a key argument for single-cell rather than bulk discovery.

**Restriction, modules, grammar.**
- **435,142** entropy-defined cell-type-restricted cCREs (one or a few cell types); GREAT ontology + motif enrichment matches expected cell-type function (FDR < 0.01).
- **150 cis-regulatory modules (CRMs)** derived by clustering all 1,154,611 cCREs on normalized accessibility across 222 cell types — most restricted to a single fetal/adult cell type or a shared lineage group.
- **1,565 human TF motifs** measured to infer master regulators; a **lineage tree** separates major lineages into independent groups carrying lineage-specific motif-enriched cCREs.

## 3. Regulatory Signatures & Life-Stage Remodeling

### TF-motif master-regulator dictionary (Basset-style module calls)
| Cell type / module | Enriched motif | Statistics |
|---|---|---|
| Ubiquitous (Module 1, strongest in all cell types) | **SP1** | P = 1e-9180 |
| Hepatocytes | **HNF1A/B, HNF4A/G, ONECUT1/2** (+ steroid-metabolism ontology) | — |
| Fetal skeletal myocyte | **MRF family** (embryo development, wound response; DA cCREs at MYH3, MYH8) | — |
| Adult skeletal myocyte | **MEF** family; **AP-1 / FOSL1** (contractile adaptation, insulin/steroid response; DA cCREs at MYH6/7 type I slow, MYH1/2 type II fast) | MEF P = 1e-424; FOSL1 P = 1e-274 |
| Adult CD8+ T / NKT (Module 8) | **TBR, EOMES, TBX** | P < 1e-84 |
| B cells (Modules 13, 17) | **EBF** | P = 1e-27, 1e-197 |
| Adult mast cells (Module 25) | **GATA** | P = 1e-84 |
| Gastric epithelium (fetal Module 92 / adult Module 93) | **ESRR** (P = 1e-357) + **FOX** (P = 1e-36) / **FOX** (P = 1e-255) | — |
| Fetal & adult adrenal cortex (Modules 135–138) | **FOS/JUN** | P < 1e-10 |

### Fetal ↔ adult chromatin remodeling
Normalized-accessibility correlation across 1,154,611 cCREs separates two regimes: **high fetal–adult correlation (conserved cCRE usage)** for immune (lymphoid, myeloid) and endothelial cells, which cluster adjacent to their adult counterparts; and **low correlation / extensive remodeling** for **neurons, glial cells and skeletal myocytes**. Across the atlas, **72,648 fetal-vs-adult differential-accessibility cCREs** were called, the dominant contributions coming from the three remodeled lineages. Developmental genetic signal is life-stage-specific: **birth-weight GWAS variants enrich in fetal fibroblasts (FDR < 0.01) and not in adult fibroblasts**.

## 4. GWAS → Cell-Type Regulatory Mapping

**Design.** NHGRI-EBI GWAS catalogue screened to **1,123 well-powered GWAS** (≥10 significant SNPs, >20,000 cases; 14% of 8,219 publications); hypergeometric enrichment of index variants in cell-type cCREs (FDR < 0.1%). **Stratified LDSC** on the 240 GWAS with summary statistics yielded **3,220 significant cell-type–trait associations** (FDR < 0.1). Compared with the bulk EpiMap (457 GWAS capturable), for 290 shared traits this atlas gave the **strongest enrichment in 74.8% (217/290)** and newly enabled **160 additional traits**.

**Significant enrichments.**
- **Atrial fibrillation** → adult *and* fetal atrial + ventricular cardiomyocytes (FDR < 0.001).
- **Coronary artery disease** → adult vascular smooth muscle (FDR < 0.001); additionally fetal/adult fibroblasts, pericytes and endothelial cells (FDR < 0.01).
- **COPD** → adult stromal smooth-muscle cell types (FDR < 0.01).
- **Triglycerides / HDL-C** → adult adipocytes (FDR < 0.01).
- **Standing height** → all adult fibroblast populations (FDR < 0.001); **balding** → **adult dermal (epithelial) fibroblasts specifically** (FDR < 0.001); **myocardial fractal dimensions** → adult cardiac fibroblasts only (FDR < 0.1).
- **Birth weight** → fetal fibroblasts (FDR < 0.01), not adult.
- **Eczema** → adult T lymphocytes; **TSH** → thyroid follicular cells; **ulcerative colitis** → colon epithelial cells (nominal P < 0.02).
- **eQTL behaviour:** across 49 GTEx adult tissues, eQTLs are most accessible in prevalent cell types (endothelial, smooth muscle); in homogeneous tissues (liver, thyroid) they peak in the dominant cell type — bulk eQTLs therefore under-represent rare/unique cell types.

## 5. Variant-to-Function Pipeline & Cases

- **ABC (Activity-by-Contact)** using promoter capture Hi-C from 15 adult tissues → **5,723,307 unique distal cCRE–gene linkages** across 111 adult cell types (median 726,514 total; **6,804 cell-type-specific linkages per cell type**).
- **Bayesian fine-mapping** (PPA > 0.1) of 48 GWAS → **3,096 likely causal variants** in cCREs, **2,096** linked to a target gene.
- **deltaSVM** (94 TF models) → **527** variants predicted to alter TF binding.
- **Final prioritized set: 361 variants** meeting all three filters (cell-type cCRE + altered TF binding + linked target gene).

**rs16940186 (ulcerative colitis):** intergenic cCRE restricted to GI epithelium (colon epithelial cells, enterocytes, goblet cells), ABC-linked to the **IRF8** TSS (ABC score > 0.015); risk allele is a colon eQTL raising IRF8 and creates an **ETS-family** binding site for activating TFs expressed in intestinal epithelium → proposed therapeutic direction is epithelial-IRF8 modulation.
**rs75621460 (osteoarthritis):** cCRE accessible primarily in immune cells, predicted target **TGFB1**, disrupts a binding site for the zinc-finger TF **ERG1**.

## 6. Methods, Stressors & Caveats

- **Assay:** sci-ATAC-seq (combinatorial indexing of nuclei), optimized semi-automated workflow for flash-frozen primary tissue; no microfluidics-per-cell cost ceiling.
- **Compute:** **SnapATAC** (scales to millions of cells) with batch correction; **two-round clustering** (30 major groups → 111 clusters); marker genes from PanglaoDB; promoter accessibility used as gene-activity proxy.
- **Limitations:** accessibility only (no RNA, histone mark, methylation, 3D conformation, TF occupancy, spatial); two discrete life stages; incomplete organ-system sampling; donor eligibility excluded metastatic cancer and chemotherapy within 2 years; dissociation-based nuclei.

## 7. Recommended Assay / Feature / Context Pages

- **Assays:** sci-ATAC-seq combinatorial indexing (reuse/update `sci_atac_seq_polyploid_nucleus_workflow` logic), SnapATAC clustering/batch-correction, two-round hierarchical clustering, ABC distal linkage, stratified LDSC, deltaSVM motif-altering scoring, Bayesian fine-mapping.
- **Features:** fetal–adult chromatin remodeling divergence (immune/endothelial conserved vs neuron/glia/myocyte remodeled), cell-type-restricted cCRE entropy framework, 150-CRM module taxonomy, TF-motif module dictionary, ETS/IRF8 ulcerative-colitis enhancer, ERG1/TGFB1 osteoarthritis cCRE, 44/111 ENCODE-blind cell types, birth-weight GWAS fetal-fibroblast enrichment.
- **Context:** adult 30-tissue atlas (615,998 nuclei), fetal 15-tissue reprocessed integration (Domcke 2020).

```json entity-manifest
[
  {
    "type": "context",
    "id": "adult_30_tissue_sciatac_atlas_zhang2021",
    "action": "create",
    "title": "Adult Human 30-Tissue sci-ATAC-seq Chromatin Atlas (Zhang 2021; 615,998 nuclei, 111 cell types, 890,130 cCREs)",
    "cl_id": null,
    "parent": null,
    "notes": "Postmortem adult GTEx/ENTEx tissues, 30 anatomic sites; median 2,822 fragments/nucleus, TSS enrichment 12.8±3.2, duplication 44.88%; two-round SnapATAC clustering into 30 major groups → 111 cell types; 420,152 novel cCREs; 44/111 types ENCODE-bulk-blind (median abundance 3.2%, 81.8% <10%)."
  },
  {
    "type": "context",
    "id": "fetal_15_tissue_reprocessed_atac_integration_zhang2021",
    "action": "create",
    "title": "Reprocessed Fetal 15-Tissue Chromatin Accessibility Arm (Domcke 2020 integrated; 802,025 fetal cCREs, 111 fetal cell types, 222 combined)",
    "cl_id": null,
    "parent": null,
    "notes": "Fetal arm reprocessed with identical QC/clustering/annotation to the adult arm; combined 1,154,611 cCREs across 222 cell types spanning 14.8% of the human genome; 72,648 fetal-vs-adult differential-accessibility cCREs; birth-weight GWAS enriches in fetal fibroblasts only."
  },
  {
    "type": "assay",
    "id": "sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021",
    "action": "create",
    "title": "sci-ATAC-seq Semi-Automated Pan-Tissue Nuclei Workflow (flash-frozen primary tissue; SnapATAC) — Zhang 2021",
    "cl_id": null,
    "parent": null,
    "notes": "Combinatorial indexing of nuclei optimized for flash-frozen postmortem tissue; SnapATAC clustering with batch correction scalable to >1M nuclei; promoter accessibility as gene-activity proxy; PanglaoDB markers; active over existing sci-ATAC assay page."
  },
  {
    "type": "assay",
    "id": "two_round_hierarchical_snatac_clustering",
    "action": "create",
    "title": "Two-Round Hierarchical Clustering of Chromatin Accessibility (30 major groups → 111 cell types)",
    "cl_id": null,
    "parent": null,
    "notes": "Coarse grouping followed by within-group subclustering; 22/30 (73%) major groups split further, enabling rare gut populations (enterochromaffin 0.060%, tuft 0.050%, Paneth 0.045%)."
  },
  {
    "type": "assay",
    "id": "abc_activity_by_contact_promoter_capture_hic_linkage",
    "action": "create",
    "title": "Activity-by-Contact (ABC) Model with Promoter Capture Hi-C (15 adult tissues) — 5,723,307 distal cCRE–gene linkages",
    "cl_id": null,
    "parent": null,
    "notes": "Median 726,514 linkages total; 6,804 cell-type-specific linkages per cell type; coupled to Bayesian fine-mapping (PPA>0.1), deltaSVM (94 TF models) and stratification LDSC to yield the 361-variant prioritized set."
  },
  {
    "type": "feature",
    "id": "fetal_vs_adult_chromatin_remodeling_divergence_axiscode",
    "action": "create",
    "title": "Fetal–Adult Chromatin Remodeling Divergence Axis (immune/endothelial conserved; neuron, glia, skeletal myocyte remodeled)",
    "cl_id": null,
    "parent": null,
    "notes": "Normalized accessibility correlation across 1,154,611 cCREs; 72,648 fetal-vs-adult DA cCREs; fetal skeletal myocyte MRF motifs with DA cCREs at MYH3/MYH8 vs adult MEF/FOSL1 with MYH6/7/MYH1/2; birth-weight GWAS fetal-fibroblast specific."
  },
  {
    "type": "feature",
    "id": "cell_type_restricted_ccre_entropy_framework",
    "action": "create",
    "title": "Cell-Type-Restricted cCRE Entropy Framework (435,142 restricted cCREs; 150 CRMs; 1,565 TF motifs; 1,154,611 cCREs = 14.8% genome)",
    "cl_id": null,
    "parent": null,
    "notes": "GREAT + motif enrichment matches expected cell-type functions (FDR<0.01); 150 cis-regulatory modules cluster across 222 cell types; 80.94% of cCREs >2 kb from TSS; gene-distal cCREs show larger cross-cell-type/cross-species accessibility variance; covers 69.7% ENCODE / 58.5% EpiMap with 51.0%/34.8% unannotated."
  },
  {
    "type": "feature",
    "id": "bulk_dnase_biosample_enatlas_coverage_gap_rare_cell_types",
    "action": "create",
    "title": "Coverage Gap Between Single-Cell cCRE Atlases and Bulk ENCODE DNase Biosamples (44/111 adult cell types undetected by bulk)",
    "cl_id": null,
    "parent": null,
    "notes": "40% of adult cell types show no significant correlation with any ENCODE bulk DNase-seq biosample; median maximal tissue abundance 3.2%; 36/44 (81.8%) <10% of cells in any tissue; parallels bulk eQTL bias toward prevalent cell types."
  },
  {
    "type": "feature",
    "id": "tf_motif_module_master_regulator_dictionary_zhang2021",
    "action": "create",
    "title": "Per-Cell-Type Master-Regulator TF Motif Dictionary (SP1 ubiquitous P=1e-9180; HNF/MRF/MEF-AP-1/TBR-EOMES-TBX/EBF/GATA/ESRR-FOX/FOS-JUN)",
    "cl_id": null,
    "parent": null,
    "notes": "HNF1A/B, HNF4A/G, ONECUT1/2 → hepatocytes; MRF → fetal myocyte; MEF (P=1e-424) and FOSL1/AP-1 (P=1e-274) → adult myocyte; TBR/EOMES/TBX Module 8 → CD8 T/NKT; EBF Modules 13/17 → B cell; GATA Module 25 → mast cell; ESRR/FOX Modules 92/93 → gastric epithelium; FOS/JUN Modules 135-138 → adrenal cortex; lineage tree separation by motif-enriched cCREs."
  },
  {
    "type": "feature",
    "id": "rs16940186_irf8_ulcerative_colitis_gut_epithelial_enhancer",
    "action": "create",
    "title": "rs16940186 — Ulcerative Colitis Enhancer in GI-Epithelium-Restricted cCRE, ABC-Linked to IRF8 (creates ETS binding site)",
    "cl_id": null,
    "parent": null,
    "notes": "Intergenic cCRE restricted to colon epithelial cells/enterocytes/goblet cells; ABC score >0.015 to IRF8 TSS; risk allele is a colon eQTL increasing IRF8 and creates an ETS-family activating site; proposed therapeutic direction: epithelial IRF8."
  },
  {
    "type": "feature",
    "id": "rs75621460_tgfb1_osteoarthritis_immune_ccre_erg1",
    "action": "create",
    "title": "rs75621460 — Osteoarthritis Variant in Immune-Accessible cCRE Linked to TGFB1 (disrupts zinc-finger TF ERG1 binding site)",
    "cl_id": null,
    "parent": null,
    "notes": "cCRE accessible primarily in immune cell types; predicted target TGFB1 immunosuppressive cytokine; deltaSVM-predicted disruption of ERG1 binding; one of the 361 prioritized variants."
  },
  {
    "type": "feature",
    "id": "stratified_ldsc_celltype_trait_associations_3220_zhang2021",
    "action": "create",
    "title": "Stratified LDSC Cell-Type–Trait Association Set (240 GWAS → 3,220 significant associations; strongest for 74.8% of 290 shared traits vs EpiMap)",
    "cl_id": null,
    "parent": null,
    "notes": "Screened 1,123 well-powered GWAS (≥10 SNPs, >20,000 cases); hypergeometric cCRE enrichment FDR<0.1%; enriched traits: atrial fibrillation→atrial/ventricular CM; CAD→vascular SMC + fibroblasts/pericytes/EC; COPD→stromal SMC; TG/HDL→adipocytes; height→all fibro; balding→dermal fibro (FDR<0.001); eczema→T cells; TSH→thyroid follicular; UC→colon epithelium; birth weight→fetal fibroblasts; 160 newly tractable traits."
  },
  {
    "type": "cell_identity",
    "id": "enterocyte_colon_chromatin_atac_three_subclusters",
    "action": "create",
    "title": "Colon Epithelial Chromatin States — 3 Colon Clusters and 2 Goblet Clusters (colon vs small-intestine) plus Small-Intestine Enterocyte Cluster",
    "cl_id": "CL:0000584",
    "parent": "intestinal_enterocyte",
    "notes": "GI epithelial subclusters resolved in the 111-cell-type chromatin atlas: 3 colon epithelial clusters, 1 small-intestine enterocyte cluster, 2 goblet clusters separated by colon vs SI origin; carries the GI-epithelium-restricted cCRE harbouring rs16940186 (IRF8-linked)."
  },
  {
    "type": "cell_identity",
    "id": "fibroblast_adult_seven_subtype_cross_tissue_chromatin",
    "action": "create",
    "title": "Adult Fibroblast Cross-Tissue Chromatin Subtypes (7 subtypes; shared core fibroblast cCREs + 7 subtype-unique element sets)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Fibroblasts are the one group that resolves by both subtype and tissue origin; standing-height GWAS enriches in all adult fibroblast populations (FDR<0.001), balding in adult dermal fibroblasts specifically, myocardial fractal dimensions in cardiac fibroblasts only; birth-weight signal is fetal-fibroblast restricted."
  },
  {
    "type": "cell_identity",
    "id": "cardiomyocyte_atrial_ventricular_chromatin_enhancer_states",
    "action": "create",
    "title": "Atrial and Ventricular Cardiomyocyte Chromatin States (heart-enhancer accessibility z ≈ 1.41 / 1.43; atrial-fibrillation GWAS enriched in both fetal and adult)",
    "cl_id": "CL:0000746",
    "parent": "cardiomyocyte",
    "notes": "Two cardiomyocyte chromatin clusters recovered from the 30-tissue adult arm and their fetal counterparts; both atrial and ventricular (fetal and adult) strongly enriched for atrial-fibrillation GWAS (FDR<0.001), a canonical example of life-stage-conserved cardiac regulatory program unlike neuron/glia remodeling."
  }
]
```