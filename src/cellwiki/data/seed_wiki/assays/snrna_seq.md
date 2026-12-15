---
id: snrna_seq
type: assay
title: Single-nucleus RNA-seq (snRNA-seq)
modality: rna
aliases: [snRNA, Single-nucleus RNA sequencing]
---

# Single-nucleus RNA-seq (snRNA-seq)

> Profiles nuclear pre-mRNA and nuclear transcripts from fresh or snap-frozen tissues, rescuing fragile or large parenchymal cells.

## Detection Biases

- **Nuclear & intronic enrichment**: Strongly enriched for long non-coding RNAs (`MALAT1`, `NEAT1`) and long intron-rich transcripts; alignment must count intronic reads (`--include-introns`)[r1].
- **Cytoplasmic depletion**: Mitochondrial transcripts, ribosomal protein genes, and short-lived cytoplasmic immune mRNAs are markedly reduced relative to [[scrna_10x_3p]][r1].
- **Immune under-representation**: Often yields higher parenchymal/neural/stromal recovery and lower relative lymphocyte capture compared with whole-cell dissociation[r1].

## QC & Artifact Signals

- **Stricter mitochondrial cutoff**: Intact nuclei typically show very low mitochondrial fraction (often < 1%–5%); elevated MT% indicates cytoplasmic debris or damaged nuclei[r1].
- **Lower dissociation stress**: Avoids enzymatic warm-digestion artifacts ([[dissociation_stress_signature]]), though nuclear ambient soup still requires correction[r1].

## Cross-modal Alignment

- When transferring [[scrna_10x_3p]] markers to snRNA-seq, do not treat absent cytoplasmic/ribosomal genes as negative lineage evidence; shares RNA bias profile with [[multiome_10x]][r1].

## References

- [r1] Slyper, M., Porter, C. B. M., Ashenberg, O., et al. (2020). A single-cell and single-nucleus RNA-Seq toolbox for fresh and frozen human tumors. Nature Medicine, 26(5), 792-802. 10.1038/s41591-020-0844-1 | year: 2020 | if: 58.7 | weight: 55.7

## Notes

- Preferred assay for archived frozen tissues, CNS neurons, and fragile parenchymal cells.
