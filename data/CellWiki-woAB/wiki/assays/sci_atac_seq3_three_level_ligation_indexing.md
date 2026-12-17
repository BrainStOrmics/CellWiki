---
id: sci_atac_seq3_three_level_ligation_indexing
type: assay
title: sci-ATAC-seq3 — Three-Level Combinatorial-Indexing ATAC-seq (bulk Tn5 tagmentation; rounds 1–2 by successive ligation, round 3 by PCR; no barcoded Tn5)
modality: chromatin
aliases: [sci-ATAC-seq3, sciATAC-seq3, three-level sci-ATAC, 3-level combinatorial indexing ATAC, version 3 sci-ATAC]
---

# sci-ATAC-seq3 — Three-Level Combinatorial-Indexing ATAC-seq

> **Three successive levels of combinatorial indexing** applied to a **bulk Tn5 tagmentation** reaction, so that no barcoded transposase is required. Rounds **1 and 2** are added by **ligation to each end of the Tn5 complex in turn**; round **3** is added **by PCR**. The design raised single-nucleus yield to the **~800,000-nucleus** scale of the human fetal atlas at a **1–4% collision rate**[r1].

## Protocol Architecture

- **Tagmentation is bulk, not indexed**: nuclei are tagmented in bulk with Tn5 carrying **uniquely loaded Nextera ends** — the innovation is that the first barcode is **ligated on** afterwards rather than carried by the transposase[r1].
- **Round 1 — ligation to one Tn5 end**: a first barcoded adaptor is ligated to one end of the Tn5 complex, in a first plate pooling step[r1].
- **Round 2 — ligation to the other Tn5 end**: nuclei are repooled and redistributed, and a second barcode is ligated to the **remaining** Tn5 end[r1].
- **Round 3 — PCR indexing**: a third barcode is introduced during **library PCR**, completing the three-level combinatorial index[r1].
- **Why three levels**: the collision probability of a split-pool scheme falls with each additional indexing round; three levels reach the target collision rate **without** the cost of barcoded-Tn5 chemistry or a droplet instrument[r1].
- **Deployment**: **59 fetal samples**, **15 organs**, **23 karyotypically normal fetuses** at **89–125 estimated post-conceptual days**, **3 processing batches** → **790,957 high-quality nuclei** of ~1.6 M profiled[r1]. See [[domcke2020_human_fetal_chromatin_accessibility_atlas]].
- **Paired expression arm**: matched-tissue **sci-RNA-seq3** from the same samples (several million cells) supplies the annotation reference; see [[nnls_gene_activity_cluster_matching_atac_to_rna]][r1].
- **Sentinel / spike-in controls**: a **trisomy-18 cerebrum** barnyard sentinel plus **mouse CH12-LX** spike-in for batch and doublet monitoring[r1].

## Detection Biases

- **Bulk tagmentation ≠ bulk accessibility**: because tagmentation happens before any indexing, a nucleus's fragments are indexed only by ligation and PCR rounds — a failure of either ligation step drops that nucleus rather than mis-assigning it[r1].
- **Depth is nucleus-limited, not sequence-limited**: median **6,042 unique fragments per nucleus** with **49%** of fragments falling inside the master peak set and **19%** within **±1 kb of a TSS**[r1].
- **Chromatin-only modality**: no transcriptome; cell-type calls must be transferred from the paired sci-RNA-seq3 arm through gene-activity scores[r1].
- **Collision rate is low but non-zero (1–4%)**: residual collisions and **9 unannotated clusters** judged likely doublets remain in the published atlas[r1]. See [[scatac_seq]] for the assay family's general sparsity/binarity behaviour.
- **Sample type is midgestation primary fetal tissue**: the assay was run on fresh fetal material, so it does not carry the frozen-postmortem constraints of [[sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021]][r1].
- **Zero-accessibility sites are uninformative**: with ~6,000 fragments per nucleus across a 1.05 M-peak space, per-nucleus accessibility is overwhelmingly **binary absent**; a site's signal exists only as a cluster aggregate[r1].

## QC & Artifact Signals

| Metric | Observed value |
|---|---|
| Cells profiled → retained | ~1.6 M → **790,957** high-quality nuclei |
| Median unique fragments / nucleus | **6,042** |
| Fragments inside master peaks | **49%** |
| Fragments within ±1 kb of a TSS | **19%** |
| Master peak set | **1.05 M sites**, **532 Mb** = **17.1%** of the genome |
| Collision rate | **1–4%** |
| Batches | **3** processing batches |

- **Library complexity is the primary assay metric**: the protocol's validation used **estimated unique reads per cell (Picard)** alongside a specificity metric, **FRiTSS** (fraction of reads within **500 bp** of a GENCODE TSS)[r1].
- **Validation design is a head-to-head on mixed human/mouse suspension cell lines** against (i) the two-level **v1** protocol and (ii) a **simultaneous-ligation two-level** variant — so the gain is attributable to the extra indexing round, not to a change in nuclei preparation[r1].
- **Barnyard + trisomy sentinel controls** are the doublet/batch diagnostic: cross-species and copy-number-abnormal reads flag collisions and batch structure independently of the clustering[r1].
- **Reported depth is a median over retained nuclei** — a cell-type proportion inherits this gate; state the gate when exporting proportions[r1].

## Cross-modal Alignment

- **Annotation runs RNA-first, ATAC-second**: cell types are called in the matching-tissue **sci-RNA-seq3** data from marker expression, then ATAC **Louvain clusters** are matched to RNA clusters by **non-negative least squares (NNLS)** on gene-activity scores — see [[nnls_gene_activity_cluster_matching_atac_to_rna]][r1].
- **Gene activity is the bridge quantity**: transposition events in the **gene body + 2 kb upstream of the TSS**, giving gene-level scores comparable to expression[r1].
- **Manual refinement at marker loci is part of the method**, not an optional extra: one unannotated cluster was reassigned to **hepatoblasts** on the strength of specific ***TTR*** accessibility[r1].
- **TF-level readout**: [[tf_motif_expression_correlation_activator_repressor_classification]] correlates motif enrichment with TF expression across 455 TFs to separate activators from repressors[r1].
- **Output granularity is deliberately broad**: 172 initial clusters → 124 annotations → **54 main cell-type annotations** (54–59 including low-confidence), i.e. the labels are "preliminary" by design[r1].
- **Sibling protocols, do not conflate**: [[sci_atac_seq_polyploid_nucleus_workflow]] (two-level split-pool; polyploid-tolerant heart and intact-islet pancreas deployments) and [[sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021]] (the same fetal data later reprocessed as the fetal arm of the CATLAS pipeline). All three are sci-ATAC-seq, but the **number of indexing levels, depth gates and analysis stack differ**[r1].

## References

- [r1] Domcke, S., Hill, A. J., Ameen, R., Girtman, S. J., Shendure, J., Trapnell, C., ... & Cusanovich, D. A. (2020). A human cell atlas of fetal chromatin accessibility. Science, 370(6518), eaba7612. 10.1126/science.aba7612 | year: 2020 | if: 44.7 | weight: 41.7

## Notes

- **Transferable rule**: when comparing sci-ATAC datasets, state **(i) the number of indexing levels**, **(ii) whether the transposase is barcoded**, and **(iii) the depth gate** — the fetal atlas is three-level ligation, ~6,042 fragments/nucleus, 49% in peaks[r1].
- **Companion context**: [[domcke2020_human_fetal_chromatin_accessibility_atlas]].
- **Companion assay pages**: [[nnls_gene_activity_cluster_matching_atac_to_rna]], [[tf_motif_expression_correlation_activator_repressor_classification]].
- **Reprocessing caveat**: the reprocessed fetal arm [[fetal_15_tissue_reprocessed_atac_integration_zhang2021]] uses the identical Domcke data but Zhang 2021's QC gate (median 2,822 fragments/nucleus in the adult arm) and SnapATAC clustering — see [[sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021]]. Any difference from the original publication is a **pipeline** difference[r1].