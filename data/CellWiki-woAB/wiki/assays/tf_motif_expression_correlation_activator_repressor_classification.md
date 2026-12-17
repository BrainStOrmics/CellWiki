---
id: tf_motif_expression_correlation_activator_repressor_classification
type: assay
title: Motif-Enrichment vs TF-Expression Pearson Correlation — activator/repressor classification of 455 TFs (chromVAR-style enrichment × sci-RNA-seq ln(CPM+1))
modality: chromatin
aliases: [motif–expression correlation, TF activator/repressor classification, chromVAR–expression correlation, motif enrichment vs TF expression]
---

# Motif-Enrichment vs TF-Expression Pearson Correlation (Activator / Repressor Classification)

> Cross-modality test that asks whether a transcription factor's **motif accessibility** moves with its **own expression**: Pearson **R** between motif enrichment (chromatin) and TF expression (RNA) across **455 TFs**, used to sort TFs into **activators** (positive R) and **repressors** (negative R) without any perturbation experiment[r1].

## Composition / Mapping

1. **Motif enrichment per cell type**: for each cell type, compute **chromVAR-style** enrichment of **JASPAR** motifs in its cell-type-specific peaks relative to the rest (fold change = log10 mean motif occurrence in that cell type's peaks vs. the rest; significance **q < 0.01**)[r1].
2. **De novo PWMs**: **HOMER** run on the **2,000 most specific peaks per cell type** against a **CpG-matched genomic background**, so newly derived motifs are not biased toward CpG-rich promoters[r1].
3. **TF expression**: matching **sci-RNA-seq3** expression, transformed to **ln(CPM+1)**, per cell type[r1].
4. **Correlation**: Pearson **R** across cell types for each of the **455 TFs** for which both a motif value and an expression value exist[r1].
5. **Reading**: **R > 0 → activating**; **R < 0 → repressive**. Most TFs correlate positively; **GO-annotated repressors have a lower median R** than activators, with outliers attributable to **incomplete GO annotation**[r1].

## Cross-modal Behavior

- **Named negatives**: **GFI1B** — expression negatively correlates with its motif's accessibility (erythroblast / megakaryocyte)[r1].
- **Predicted repressor**: **NFATc3** — high expression with a **depleted** motif, especially in developing T cells; nominated a repressor by this test alone[r1].
- **Ambiguous class**: **FOXO3** — interpreted as an activator when unmodified and a repressor when **phosphorylated**; the correlation cannot separate the two[r1].
- **Method's explicit failure mode — REST**: REST represses transcription **while maintaining an accessible binding site**, so it is **not distinguishable from activators** by this analysis[r1].
- **Contrast with the top-motif view**: the per-cell-type "top enriched motif" (hierarchical clustering of top motifs) nominates e.g. **SPI1/PU.1** (myeloid), **TWIST-1** (stroma), **FOS::JUN (AP1)** (extravillous trophoblast), **CRX** (retina), **MEF2B** (muscle), **SRF** (endocardial/smooth muscle), **ERG + SOX15** (endothelial, de novo), **CTCF** (site-cluster 1) — enrichment alone says nothing about sign[r1].
- **The exception that proves the specificity claim**: **HNF1B** motif is enriched in **13 cell types** (specialized epithelial/secretory) — a TF whose motif is *not* cell-type specific[r1].
- **Developmental vs adult sign check**: **NFKB1/2** MOTIFs are more enriched in **mouse lymphoid and adult** B/T cells than fetal (adult B ~1.5–1.6-fold; fetal B ~1.1-fold; fetal T none) — an adult-biased motif program[r1].
- **Expression dynamics over pseudotime confirm the sign**: **POU2F1** expression peaks early in excitatory-neuron pseudotime in the matching sci-RNA-seq data — see [[pou2f1_motif_excitatory_neuron_maturation_dynamics]][r1].

## Specificity & Pitfalls

- **Motif enrichment ≠ TF binding**: the paper's own caveat. Enrichment means a sequence is over-represented in accessible peaks, not that the TF occupies it[r1].
- **Correlation is across cell types, not across cells** — it cannot establish direction of causation, and a TF whose activity is post-translationally gated (FOXO3) or whose binding is constitutive-repressive (REST) breaks the mapping[r1].
- **Negative R is a nomination, not a mechanism**: NFATc3's repressor status is inferred from high expression + depleted motif, with no reporter or knockout[r1].
- **GO annotation incompleteness biases the sanity check**: the author's validation ("repressors have lower median R") holds in the median only; outliers exist because GO lacks repressor annotation for many TFs[r1].
- **CpG-matched background is essential**: without it, de novo PWMs from the 2,000 most specific peaks would be dominated by promoter CpG islands and yield housekeeping motifs rather than cell-type regulators[r1].
- **The same de novo motif approach on site clusters** gives promoter motifs (**SP, KLF, NRF1, ZFX, CCAAT**) — see [[ccre_site_cluster_promoter_11_ctcf_loop_anchor_1_region_umap]][r1].
- **Thresholds are paper-specific**: q < 0.01, 2,000 peaks, ln(CPM+1). Reusing this pipeline on another atlas requires re-deriving all three[r1].
- **Not the same as motif-module dictionaries**: this is a per-TF sign test; the TF-motif-module approach in [[tf_motif_module_master_regulator_dictionary_zhang2021]] builds co-enrichment modules instead.

## References

- [r1] Domcke, S., Hill, A. J., Ameen, R., Girtman, S. J., Shendure, J., Trapnell, C., ... & Cusanovich, D. A. (2020). A human cell atlas of fetal chromatin accessibility. Science, 370(6518), eaba7612. 10.1126/science.aba7612 | year: 2020 | if: 44.7 | weight: 41.7

## Notes

- **Companion context**: [[domcke2020_human_fetal_chromatin_accessibility_atlas]].
- **Companion assay pages**: [[nnls_gene_activity_cluster_matching_atac_to_rna]] (supplies the cell-type labels this test is computed over), [[sci_atac_seq3_three_level_ligation_indexing]] (supplies the peaks).
- **Transferable rule**: a "repressor TF" claim from motif–expression correlation must be reported as a **nomination** and flagged for the REST/FOXO3 failure modes unless an independent perturbation exists[r1].
- **Companion feature pages using the sign output**: [[pou2f1_motif_excitatory_neuron_maturation_dynamics]], [[erythroblast_subclusters_gata1_tal1_nfe2_klf1_succession]].