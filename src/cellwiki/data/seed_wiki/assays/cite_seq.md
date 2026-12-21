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

## QC & Artifact Signals

- **Ambient antibody background**: Unbound oligo-antibodies create nonzero baseline counts across all droplets; normalize with CLR or DSB against empty droplets[r1,r2].
- **Fc-receptor binding**: Myeloid cells (`macrophage`, `monocyte`) can show nonspecific IgG binding if Fc block is insufficient[r2].

## Cross-modal Alignment

- Use `feature_synonyms` mapping (`CD25`↔`IL2RA`, `CD127`↔`IL7R`, `CD20`↔`MS4A1`, `CD56`↔`NCAM1`) when reconciling protein and RNA gating[r1,r2].

## References

- [r1] Stoeckius, M., Hafemeister, C., Stephenson, W., et al. (2017). Simultaneous epitope and transcriptome measurement in single cells. Nature Methods, 14(9), 865-868. 10.1038/nmeth.4380 | year: 2017 | if: 36.1 | weight: 31.6
- [r2] Hao, Y., Hao, S., Andersen-Nissen, E., et al. (2021). Integrated analysis of multimodal single-cell data. Cell, 184(13), 3573-3587. 10.1016/j.cell.2021.04.048 | year: 2021 | if: 45.5 | weight: 43

## Notes

- Always record antibody panel coverage so absent surface epitopes are not confused with unprobed proteins.
