# Spatial mapping of CD56bright NK cells and T cell exhaustion dynamics using Visium HD

**Year:** 2025  
**DOI:** 10.1038/s41587-025-0109  
**Species:** Homo sapiens  
**Tissues:** Colorectal tumor (`colorectal_tumor`), Peripheral blood (`peripheral_blood`)  
**Disease:** Colorectal cancer (`colorectal_cancer`)

## Abstract

High-definition spatial transcriptomics (`visium_hd_spatial`) enables subcellular resolution mapping of lymphoid niches in `colorectal_cancer`. Here we resolve two previously under-characterized axes: (1) tissue-resident `cd56bright_nk_cell` (CD56bright Natural Killer cell) populations marked by `NCAM1` (CD56) and `KLRD1` (CD94) in `colorectal_tumor` and `peripheral_blood`, and (2) an intratumoral `t_cell_exhaustion` differentiation trajectory linking circulating `naive_cd4_t_cell` / early activated lymphocytes toward terminal `cd8_exhausted_t_cell` states within hypoxic tumor cores (Evidence Tier 2).

## Results

### 1. CD56bright NK Cell Identification (`cd56bright_nk_cell`)

Using `visium_hd_spatial` coupled with matched CITE-seq, we identified `cd56bright_nk_cell` (CL:0000938) as a cytokine-producing innate lymphoid population characterized by high `NCAM1` (CD56) and `KLRD1` (CD94) expression (positive markers). These cells secrete IFN-gamma and TNF-alpha upon IL-12/IL-18 stimulation and localize near tertiary lymphoid structures in `colorectal_tumor` as well as in `peripheral_blood`.

### 2. Method: Visium HD Spatial Transcriptomics (`visium_hd_spatial`)

- **Category:** Spatial transcriptomics (`spatial_transcriptomics`)
- **Inputs:** FFPE colorectal tumor tissue sections and probe hybridization `fastq` / `image` high-resolution H&E scans.
- **Outputs:** 2-micrometer binned spatial gene expression `matrix` and segmented single-cell `h5ad` spatial objects.
- **Workflow:**
  1. Align H&E histological microscopy `image` with probe-capture 2 um grid spots and perform Space Ranger cell segmentation.
  2. Aggregate bin transcripts into segmented nuclear masks and co-register with reference scRNA-seq cell-type signatures.
- **Assumptions:** Tissue sections retain RNA integrity (DV200 > 30%) and probe panel covers targeted immune lineage markers.

### 3. Differentiation Trajectory (`t_cell_exhaustion`)

Pseudotime and spatial gradient reconstruction across tumor-margin to core zones defined a reproducible `t_cell_exhaustion` trajectory progressing from `naive_cd4_t_cell` (start state, peripheral/margin entry phenotype) through `regulatory_t_cell` / intermediate activated checkpoints to terminal `cd8_exhausted_t_cell` (end state, hypoxic core). State transitions show progressive loss of effector cytokine transcription and gain of `PDCD1` and `HAVCR2` in `colorectal_tumor`.

## Marker & Trajectory Summary

| Entity | Type | Details | Evidence Tier |
| --- | --- | --- | --- |
| `cd56bright_nk_cell` | Cell Type | Positive markers: `NCAM1`, `KLRD1`; Tissues: `colorectal_tumor`, `peripheral_blood` | Tier 2 |
| `NCAM1` | Marker Gene | Neural cell adhesion molecule 1 (CD56), high in `cd56bright_nk_cell` | Tier 2 |
| `KLRD1` | Marker Gene | Killer cell lectin-like receptor D1 (CD94), positive in `cd56bright_nk_cell` | Tier 2 |
| `visium_hd_spatial` | Method | Inputs: FFPE `image`/`fastq`; Outputs: binned `matrix`/`h5ad` | Tier 2 |
| `t_cell_exhaustion` | Trajectory | Start: `naive_cd4_t_cell`, Intermediate: `regulatory_t_cell`, End: `cd8_exhausted_t_cell` | Tier 2 |
