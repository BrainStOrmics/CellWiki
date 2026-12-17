---
id: sci_atac_seq_polyploid_nucleus_workflow
type: assay
title: sci-ATAC-seq Combinatorial Barcoding for Nuclei (polyploid-nucleus tolerant; Chiou 2021 pancreas islet protocol)
modality: chromatin
aliases: [sci-ATAC-seq, single-cell combinatorial indexing ATAC-seq, sciATAC, combinatorial indexing ATAC]
---

# sci-ATAC-seq Combinatorial Barcoding for Human Heart Nuclei

> Split-pool combinatorial-indexing ATAC-seq (no droplet/microfluidic instrument) scaled to **adult human heart nuclei**, with an explicit **2–8n polyploid-nucleus tolerance** that is a prerequisite for recovering human cardiomyocytes[r1].

## Protocol Architecture

- **Split-pool barcoding**: **~2,000 nuclei/well** distributed into 96 wells → tagmentation + first barcode → **~20 nuclei/well** re-plated into **768 wells** for the second barcode round; pairing of both rounds yields the single-nucleus index[r1].
- **Tagmentation**: Tn5, **60 min at 37 °C**[r1].
- **Sequencing**: paired-end **2 × 80 bp** on a **NextSeq 500**[r1].
- **Throughput**: 79,515 nuclei from 4 adult human hearts (4 LV, 4 RV, 3 LA, 2 RA) across 13 snATAC datasets[r1].

### Pancreas / intact-islet deployment (Chiou 2021)[r2]

- **Why this assay for pancreas**: intact pancreatic **islets and acinar tissue do not dissociate well into viable single cells**, so the split-pool nucleus route is the practical entry point; Chiou 2021 used sci-ATAC-seq for **pancreas (including intact islets)** and 10x droplet scATAC-seq for the paired **PBMC** arm[r2].
- **Reference build**: **hg19**; per-nucleus depth gate **>500 reads** — markedly shallower than the ≥1,000-unique-fragment gate used for heart[r1,r2].
- **Integration**: scanpy PCA (50 PCs) → **Harmony** regression of **donor, sex and assay** → 30-NN cosine graph → **Leiden**; 20,029 low-quality/doublet nuclei removed[r2].
- **Yield**: part of **131,554 nuclei / 28 clusters** spanning pancreas + PBMC[r2].
- **Cross-tissue caveat**: in this design **assay is confounded with tissue** (pancreas = sci-ATAC-seq, blood = 10x scATAC). Harmony removes the batch axis, but any pancreas-vs-PBMC chromatin contrast inherits platform differences[r2].

## Detection Biases

- **Polyploidy is the dominant cardiac bias, and the assay tolerates it**: 2–8n nuclei are **retained rather than filtered**. Human cardiomyocyte nuclei are frequently polyploid, so ploidy-based filtering (as in a typical diploid-assuming scATAC workflow) preferentially destroys the cardiomyocyte compartment and fabricates a "non-myocyte-only" heart atlas[r1].
- **Fragments per nucleus scale with ploidy**: depth comparisons across clones (e.g. CM vs fibroblast) are confounded by genome copy number; per-cell fragment counts are not a ploidy-neutral quality metric[r1].
- **Higher background at low depth**: combinatorial indexing is prone to **index hopping / barcode collisions**; the paper's guard is a hard `<1,000` unique-fragment cutoff plus TSS enrichment, and a **2-component Gaussian mixture (Scrublet)** for doublet/collision removal[r1].
- **Chromatin-only modality**: no transcriptome readout; gene-level interpretation requires **gene-activity scores from promoter +2 kb** or label transfer from a paired [[snrna_seq]] dataset[r1].
- **Depth thresholds are tissue/study-specific, not universal**: heart used ≥1,000 unique fragments[r1] while pancreas used **>500 reads**[r2]. Applying one study's cutoff to another's data changes the recovered composition — state the cutoff alongside any cell-type proportion claim.
- **Nucleus-based targeting misses anucleate/rare compartments unevenly**: like any snATAC route, small cytoplasm-rich immune populations inside a solid organ (e.g. the pancreas-resident [[pancreatic_resident_macrophage_c1qb]] and pancreatic CD8+ T cells) can be recovered in chromatin while being **absent from matched expression atlases**[r2].

## QC & Artifact Signals

- **Minimum depth**: **≥1,000 unique fragments per nucleus**[r1].
- **Signal-to-noise**: **TSS enrichment ≥7**[r1].
- **Median fragments/nucleus** in the Hocker heart atlas: **2,682**[r1].
- **Doublets/collisions**: **Scrublet via a 2-component GMM** fitted on fragment-count logic; discard the high component[r1].
- **Batch/donor structure**: **MNN batch correction** on the SnapATAC/Nyström embedding; per-donor **Harmony** regression for the RNA side[r1].
- **Pancreas arm QC (Chiou 2021)**: **>500 reads per nucleus** retained; 20,029 low-quality/doublet nuclei removed after Harmony + Leiden; doublet/low-quality removal is performed **after** integration, not before[r2].
- **Donor-sex-assay covariates**: in the T1D atlas, **donor, sex and assay** are all regressed by Harmony because two tissues × two platforms are mixed in one embedding[r2].

## Clustering & Embedding

- **SnapATAC / Nyström spectral embedding**: **5-kbp bins**, feature cut `z > 1.65`, ~35,000 training nuclei, **k-NNG with k = 50**, **MNN batch correction**[r1].
- **Two-round clustering**: round-1 **Leiden (modularity)** → round-2 **constant Potts model**, which removes the modularity resolution limit and preserves rare populations — see [[classic_potts_model_rare_population_preservation]][r1].
- **cCRE calling**: union of per-cluster MACS2 peaks, blacklist-filtered → **287,415 consensus cCREs** (4.7% of the genome)[r1].
- **Cis-regulatory linkage**: **Cicero** coaccessibility (±250 kbp, 15,000 subsampled nuclei, >0.1 threshold); median linked distance **88.7 kbp**[r1].
- **Pancreas/PBMC arm (Chiou 2021)**: **448,142 cCREs** across 28 clusters (mean 77,812/cluster, **25,436 cell-type-specific**); **1,028,428 Cicero co-accessibility links** (score >0.05, 1 Mb window, ≤500 kb distance, promoter = ±500 bp of GENCODE v19 TSS)[r2].
- **Co-accessibility is correlation, not causation**: linked cCRE–promoter pairs are significantly more likely to be expressed in the matching cell type, but the link is an across-cells correlation that requires variation in accessibility[r2].

## Cross-modal Alignment

- Aligns to paired [[snrna_seq]] with **93% annotation concordance** via Seurat `FindTransferAnchors`/`TransferData`, using gene activity from promoter + 2 kb[r1].
- **Does not resolve every snRNA identity**: endocardial cells and myofibroblasts are not separable in the snATAC clustering (see [[cardiac_endocardial_cell_nrg3_npr3]], [[cardiac_myofibroblast_myh10_mesenchymal]])[r1].
- **Distinct from generic [[scatac_seq]]**: the split-pool design needs its own collision model, and for heart tissue a ploidy-tolerant gate[r1].
- **GWAS interpretation layer (Chiou 2021)**: T1D credible-set variants were annotated against **cell-type-specific cCREs**, with overlap enrichment reported as Z-scores/FDR and as ln-enrichment per cluster — see [[t1d_gwas_ccre_cell_type_enrichment_lymphocyte]][r2].
- **Motif annotation**: chromVAR over **JASPAR 2018 CORE (580 motifs → TFClass)**, threshold mean deviation **z >2**, matched against TF expression (TPM >1); yields FOXA2/FOXA3 (pancreatic endocrine+exocrine), HNF1B (ductal) and RORC (memory CD8+ T) programs[r2].
- **Chromatin can out-resolve the expression reference**: islet endocrine chromatin splits alpha/beta/delta into multiple states; pancreatic CD8+ T and C1QB+ resident macrophages have **no matched scRNA counterpart**. Conversely some snRNA identities are submerged in snATAC. Neither modality alone defines the taxonomy[r1,r2].
- **Cross-tissue pairing**: [[chiou2021_t1d_gwas_snatac_pancreas_pbmc]] pairs this protocol (pancreas) with 10x droplet scATAC (PBMC); [[human_heart_sci_atac_snrna_hocker2021]] pairs it with snRNA-seq[r1,r2].

## References

- [r1] Hocker, J. D., Mok, T., Sridhar, A., Moreno, A., Yu, C., Chung, B., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. | year: 2021 | if: 11.7 | weight: 9.2
- [r2] Chiou, J., Geusz, R. J., Okino, M.-L., Han, J. Y., Miller, M., Melton, R., ... & Gaulton, K. J. (2021). Interpreting type 1 diabetes risk with genetics and single-cell epigenomics. Nature, 594(7863), 398-402. | year: 2021 | if: 50.5 | weight: 48

## Notes

- **Transferable rule**: for any tissue with polyploid parenchymal nuclei (heart, liver), state the ploidy policy before reporting cell-type proportions; `>2n` filtering is a composition claim, not a QC step.
- **Second transferable rule (from pancreas)**: split-pool indexing is the assay of choice whenever **intact structure** (islets, acini) resists single-cell dissociation[r2].
- **Third transferable rule**: report the **depth gate** and the **batch covariates actually regressed** alongside any cell-type proportion — the same protocol was run at ≥1,000 fragments (heart)[r1] and at >500 reads (pancreas)[r2].
- Paired context pages: [[human_heart_sci_atac_snrna_hocker2021]] (heart, snRNA-paired), [[chiou2021_t1d_gwas_snatac_pancreas_pbmc]] (pancreas + PBMC, T1D GWAS-anchored).