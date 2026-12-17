---
id: ambient_rna_contamination
type: feature
feature_kind: program
title: Ambient RNA Contamination (Droplet Soup)
modalities: [rna]
aliases: [Soup RNA, Cell-free RNA bleed, Ambient transcripts]
---

# Ambient RNA Contamination (Droplet Soup)

> Free mRNAs released from lysed cells into suspension are co-encapsulated into every droplet, producing low-to-moderate expression of highly abundant tissue-specific genes inside unrelated cell types.

## Composition / Mapping

- **Common soup culprits**: `HBB`/`HBA1`/`HBA2` (erythrocytes), `IGKC`/`IGHG1`/`JCHAIN` ([[plasma_cell]]), `PRSS1`/`CPA1`/`CELA3A` (pancreatic acinar), `INS`/`GCG` (islets), `SFTPC`/`SCGB1A1` (lung epithelium), `ALB`/`APOA1` (hepatocytes)[r1].

## Cross-modal Behavior

- Affects droplet-based [[scrna_10x_3p]], [[scrna_10x_5p]], and [[snrna_seq]]; analogous antibody soup occurs in [[cite_seq]] and segmentation spillover occurs in [[xenium_spatial]][r1].

## Specificity & Pitfalls

- **Never annotate hybrid lineages from soup**: Seeing `PRSS1+` in [[t_cell]] or `IGKC+` in [[macrophage]] almost always reflects ambient bleed rather than transdifferentiation[r1].
- Inspect empty-droplet background profiles and run `SoupX` or `CellBender` prior to marker gating[r1].

## References

- [r1] Young, M. D., & Behjati, S. (2020). SoupX removes ambient RNA contamination from droplet-based single-cell RNA sequencing data. GigaScience, 9(12), giaa151. 10.1093/gigascience/giaa151 | year: 2020 | if: 11.8 | weight: 8.8

## Notes

- Always check top expressed tissue-specific genes in empty droplets before interpreting unexpected marker co-expression.
