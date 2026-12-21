---
id: cd45_isoforms
type: feature
feature_kind: protein
title: CD45 Isoforms (PTPRC / CD45RA vs CD45RO)
modalities: [rna, protein]
aliases: [PTPRC isoforms, CD45RA, CD45RO]
---

# CD45 Isoforms (PTPRC / CD45RA vs CD45RO)

> `PTPRC` encodes pan-leukocyte CD45, whose alternative splicing of exons 4-6 produces naive/Temra `CD45RA` versus memory `CD45RO` surface proteins — a classic cross-modal blind spot.

## Composition / Mapping

- **Protein** (`CITE-seq`/`FACS`): `CD45RA` (naive T, Temra) vs `CD45RO` (central/effector memory T, Treg)[r1].
- **RNA** (`10x 3' scRNA`): Collapses all splice isoforms into a single `PTPRC` gene count (`CD45RA`/`CD45RO` are NOT distinguishable)[r1,r2].

## Cross-modal Behavior

- Resolvable via [[cite_seq]] ADT or full-length RNA sequencing, but invisible in short-read 3' [[scrna_10x_3p]] gene-level count matrices[r1,r2].

## Specificity & Pitfalls

- In [[scrna_10x_3p]], substitute `CCR7`, `SELL`, `TCF7`, `LEF1` (naive) vs `S100A4`, `ANXA1`, `IL7R`, `LMNA` (memory) rather than expecting `CD45RA`/`CD45RO` transcripts[r1,r2].

## References

- [r1] Stoeckius, M., Hafemeister, C., Stephenson, W., et al. (2017). Simultaneous epitope and transcriptome measurement in single cells. Nature Methods, 14(9), 865-868. 10.1038/nmeth.4380 | year: 2017 | if: 36.1 | weight: 31.6
- [r2] Hao, Y., Hao, S., Andersen-Nissen, E., et al. (2021). Integrated analysis of multimodal single-cell data. Cell, 184(13), 3573-3587. 10.1016/j.cell.2021.04.048 | year: 2021 | if: 45.5 | weight: 43

## Notes

- Use `feature_synonyms.tsv` cautiously here: `CD45RA` and `CD45RO` both map to `PTPRC` at gene level despite opposing protein state semantics.
