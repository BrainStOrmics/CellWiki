---
id: scrna_10x_5p
type: assay
title: 10x Genomics 5' scRNA-seq + Paired TCR-seq
modality: rna
aliases: [10x 5' scRNA-seq, 5' scRNA-seq + TCR-seq]
---

# 10x Genomics 5' scRNA-seq + Paired TCR-seq

> Droplet-based 5'-end single-cell RNA sequencing paired with V(D)J TCR repertoire capture used to profile 148,500 CD45+ immune cells from `[[colorectal_tumor]]` and `[[peripheral_blood]]`[r1].

## Detection Biases

- Captures full-length 5' transcript ends and paired TCR alpha/beta clonotypes, enabling clonal expansion tracking of `[[cd8_exhausted_t_cell]]` and `[[regulatory_t_cell]]`[r1].
- Low-abundance transcription factors such as `FOXP3` and basal `IL2RA` can suffer droplet dropout; intracellular flow cytometry validation resolves low-level transcript ambiguity in `[[naive_cd4_t_cell]]`[r1].

## QC & Artifact Signals

- Fresh surgical resections and paired blood processed within 2 hours with 7-AAD dead-cell exclusion; sequenced to median 52,000 reads/cell and aligned with Cell Ranger v7.1 against GRCh38[r1].

## Cross-modal Alignment

- Paired with flow cytometry and ex vivo anti-CD3/CD28 stimulation assays to confirm protein-level `PDCD1`/`HAVCR2` (`[[t_cell_exhaustion_program]]`) and Treg suppression phenotypes[r1].

## References

- [r1] Single-cell immune atlas of human colorectal cancer (2024). Nature Immunology (raw/paper_treg_crc_2024). https://doi.org/10.1038/s41590-024-0001 | year: 2024 | if: 27.8 | weight: 25.8

## Notes

- Baseline assay for `paper_treg_crc_2024`[r1].
