---
id: scatac_seq
type: assay
title: Single-cell ATAC-seq (scATAC-seq)
modality: chromatin
aliases: [scATAC, snATAC-seq, Chromatin Accessibility]
---

# Single-cell ATAC-seq (scATAC-seq)

> Tn5 transposase profiling of genome-wide open chromatin in single nuclei, capturing lineage-defining cis-regulatory elements and TF motif activity.

## Detection Biases

- **Binary & sparse signal**: Diploid loci yield at most 2–4 fragments per cell; aggregate into peaks, TF motif deviations (`chromVAR`), or locus-wide gene activity scores[r1].
- **Chromatin priming vs expression lag**: Enhancers and promoters often open prior to or persist after active transcription, causing gene-activity vs mRNA discordance[r1].

## QC & Artifact Signals

- **TSS enrichment & nucleosome banding**: High-quality nuclei require strong TSS enrichment score and characteristic nucleosomal fragment periodicity (~147 bp)[r1].
- **Blacklisted & sex-chromosome regions**: Filter ENCODE blacklist and mitochondrial Tn5 reads before peak calling[r1].

## Cross-modal Alignment

- Lineage TFs (`PAX5`, `TCF7`, `SPI1`, `FOXP3`, `SOX10`) often provide sharper lineage anchors via `motif:` activity than imputed gene-activity scores alone; pairs natively in [[multiome_10x]][r1].

## References

- [r1] Buenrostro, J. D., Wu, B., Litzenburger, U. M., et al. (2015). Single-cell chromatin accessibility reveals principles of regulatory variation. Nature, 523(7561), 486-490. 10.1038/nature14590 | year: 2015 | if: 50.5 | weight: 45

## Notes

- Combine peak-based TF motifs with gene-activity scores when annotating closely related immune states.
