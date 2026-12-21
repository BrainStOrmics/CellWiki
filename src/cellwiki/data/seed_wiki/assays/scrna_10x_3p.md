---
id: scrna_10x_3p
type: assay
title: 10x Genomics 3' scRNA-seq
modality: rna
aliases: [10x 3' scRNA-seq, Chromium 3', 10x v3]
---

# 10x Genomics 3' scRNA-seq

> Droplet-based poly(A) 3'-end single-cell RNA sequencing; the baseline workhorse for fresh-tissue cellular atlases.

## Detection Biases

- **3'-end transcript capture**: Cannot resolve 5'-proximal splicing isoforms (see [[cd45_isoforms]]) or full-length V(D)J chains[r1].
- **Low-abundance dropout**: Surface receptors (`CD4`, `IL2RA`, `PDCD1`) and TFs often exhibit high zero-inflation despite strong protein expression[r1,r2].
- **Dissociation sensitivity**: Fresh enzymatic digestion introduces immediate-early stress programs (see [[dissociation_stress_signature]]) and under-captures large/fragile cells (e.g., neurons, adipocytes, mature neutrophils)[r2].

## QC & Artifact Signals

- **Ambient RNA**: High-expression tissue transcripts (e.g., `HBB`, `INS`, `PRSS1`, `IGKC`) bleed into empty and non-parent droplets (see [[ambient_rna_contamination]])[r2].
- **Multiplet rate**: Scales linearly with loading density (~0.8% per 1,000 captured cells); screen heterotypic clusters (see [[doublet_heterotypic_artifacts]])[r1].

## Cross-modal Alignment

- Absence of a lowly expressed transcript (`CD4`, `IL2RA`) should be corroborated via co-expressed lineage markers or [[cite_seq]] protein before negative gating[r1,r2].

## References

- [r1] Zheng, G. X. Y., Terry, J. M., Belgrader, P., et al. (2017). Massively parallel digital transcriptional profiling of single cells. Nature Communications, 8, 14049. 10.1038/ncomms14049 | year: 2017 | if: 14.7 | weight: 10.2
- [r2] Slyper, M., Porter, C. B. M., Ashenberg, O., et al. (2020). A single-cell and single-nucleus RNA-Seq toolbox for fresh and frozen human tumors. Nature Medicine, 26(5), 792-802. 10.1038/s41591-020-0844-1 | year: 2020 | if: 58.7 | weight: 55.7

## Notes

- Canonical baseline assay manual; update incrementally when new chemistry versions alter dropout or multiplet profiles.
