---
id: cite_seq
type: assay
title: CITE-seq / Antibody-Derived Tags (ADT)
modality: protein
aliases: [CITE-seq, TotalSeq, REAP-seq, ADT]
---

# CITE-seq / Antibody-Derived Tags (ADT)

> Simultaneous single-cell surface protein quantification (oligo-tagged antibodies) and scRNA-seq in the same droplet.

## Detection Biases

- **High sensitivity for dropout-prone surface markers**: Cleanly resolves `CD4`, `CD8A`, `CD25` (`IL2RA`), `CD127` (`IL7R`), and splice isoforms `CD45RA`/`CD45RO` invisible to [[scrna_10x_3p]] (see [[cd45_isoforms]])[r1,r2].
- **Panel-bounded & surface-only**: Detects only antibodies included in the panel; intracellular proteins (`FOXP3`, `CD68`, `MKI67`) are invisible unless specialized fixation workflows are used[r1].
- **Low feature dimensionality relative to other modalities**: ADT covers tens to hundreds of features, versus thousands of genes for RNA and hundreds of thousands of regions for scATAC; the protein modality is therefore the information-poor arm of a multi-modal pair[r3].

## QC & Artifact Signals

- **Ambient antibody background**: Unbound oligo-antibodies create nonzero baseline counts across all droplets; normalize with CLR or DSB against empty droplets[r1,r2].
- **Fc-receptor binding**: Myeloid cells (`macrophage`, `monocyte`) can show nonspecific IgG binding if Fc block is insufficient[r2].

## Cross-modal Alignment

- Use `feature_synonyms` mapping (`CD25`↔`IL2RA`, `CD127`↔`IL7R`, `CD20`↔`MS4A1`, `CD56`↔`NCAM1`) when reconciling protein and RNA gating[r1,r2].
- **Benchmark task placement**: 13 paired scRNA+ADT and 8 mosaic scRNA+ADT integration tasks; paired biological-conservation leaders are totalVI, Seurat v4 WNN and bindSC, and batch-removal leaders are bindSC, scMDC and Seurat v4 WNN[r3].
- **Imputation of ADT↔RNA**: MIDAS is reported SOTA for ADT↔RNA imputation in the mosaic task (a 6-method comparison only)[r3]. See [[cross_modality_imputation_benchmark_metrics]].
- **Scaling**: in RNA+ADT mode, Seurat v4 WNN and bindSC exceed 500 GB at 500,000 cells; MIDAS needs >10 h / 80 GB on the largest RNA+ADT mosaic while StabMap runs in ~2 min / 5 GB[r3]. See [[integration_method_scalability_limits]].
- **Optional batch label**: supplying the batch label (e.g., totalVI) improved most metrics — graph iLISI 0.1→0.4 and ARI 0.37→0.62[r3]. See [[integration_batch_label_supply_effect]].

## References

- [r1] Stoeckius, M., Hafemeister, C., Stephenson, W., et al. (2017). Simultaneous epitope and transcriptome measurement in single cells. Nature Methods, 14(9), 865-868. 10.1038/nmeth.4380 | year: 2017 | if: 36.1 | weight: 31.6
- [r2] Hao, Y., Hao, S., Andersen-Nissen, E., et al. (2021). Integrated analysis of multimodal single-cell data. Cell, 184(13), 3573-3587. 10.1016/j.cell.2021.04.048 | year: 2021 | if: 45.5 | weight: 43
- [r3] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- Always record antibody panel coverage so absent surface epitopes are not confused with unprobed proteins.
- Integration-benchmark context: [[multimodal_integration_benchmark_fu2025]]; ADT-specific granularity-controlled dataset: [[bmmc_multiome_citeseq_benchmark]].
