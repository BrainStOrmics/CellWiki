---
id: mihc_codex
type: assay
title: Multiplex IHC / CODEX (PhenoCycler)
modality: protein
aliases: [mIHC, mIF, CODEX, PhenoCycler, CyCIF, IMC]
---

# Multiplex IHC / CODEX (PhenoCycler)

> Cyclic antibody-based spatial proteomics profiling ~6–60+ protein markers at single-cell resolution in intact tissue architecture.

## Detection Biases

- **Antibody-limited lineage resolution**: High specificity for validated epitopes (`CD3`, `CD8`, `CD68`, `Pan-CK`, `alpha-SMA`, `S100B`), but limited plex prevents fine transcriptional state discovery without scRNA-seq priors[r1].
- **Epitope masking & fixation sensitivity**: FFPE antigen retrieval variability can attenuate fragile epitopes (`PD-1`, `TIM-3`, `TCF1`)[r1].

## QC & Artifact Signals

- **Tissue autofluorescence & spillover**: Erythrocytes, lipofuscin, and collagen emit strong background fluorescence; verify blank-cycle subtraction and cell segmentation masks[r1].

## Cross-modal Alignment

- Bridge protein antibody names (`Pan-CK`, `alpha-SMA`, `PD-1`, `Ki-67`) to scRNA symbols (`KRT8/18/19`, `ACTA2`, `PDCD1`, `MKI67`) via `feature_synonyms`[r1].

## References

- [r1] Goltsev, Y., Samusik, N., Kennedy-Darling, J., et al. (2018). Deep profiling of mouse splenic architecture with CODEX multiplexed imaging. Cell, 174(4), 968-981. 10.1016/j.cell.2018.07.010 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- Record antibody clones and antigen-retrieval conditions when comparing staining intensity across cohorts.
