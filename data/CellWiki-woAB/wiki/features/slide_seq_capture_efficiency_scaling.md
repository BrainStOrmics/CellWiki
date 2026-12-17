---
id: slide_seq_capture_efficiency_scaling
type: feature
feature_kind: program
title: Slide-seq Capture-Efficiency Scaling (10× over v1; 4.6× from second-strand synthesis; remainder from bead barcode synthesis)
modalities: [rna, spatial]
aliases: [Slide-seqV2 capture gain, Slide-seq sensitivity scaling, 10x UMI gain, second-strand synthesis gain]
key_cells: []
---

# Slide-seq Capture-Efficiency Scaling

> Decomposition of the **~10× UMI/bead** gain of [[slideseqv2_spatial]] over Slide-seq v1: **4.6×** is attributable to adding **second-strand synthesis** after reverse transcription; the remainder comes from improved **split-pool phosphoramidite bead barcode synthesis**[r1].

## Composition / Mapping

| Step / component | Contribution to gain |
|---|---|
| Second-strand synthesis after RT | **4.6×** of the ~10× UMI/bead gain[r1] |
| Improved bead barcode synthesis (split-pool phosphoramidite) | remainder of the ~10×[r1] |
| Absolute sensitivity | **≈550 UMIs/bead** (E12.5 embryo median) vs **59** for v1 (~**9.3×**)[r1] |
| Adult hippocampus | ~**8.9×** UMI/bead over v1[r1] |
| Genome-wide asymptote | **~44% ± 26%** of Drop-seq counts on matched CA1 neurons (median ± MAD)[r1] |
| Stated ceiling | **~50% of droplet scRNA-seq capture efficiency**[r1] |

## Cross-modal Behavior

- **RNA (spatial bead readout)**: a per-bead 3′ UMI count; the gain is *uniform-ish* across genes rather than gene-specific, which is what makes it usable as a sensitivity multiplier in deconvolution and differential spatial expression[r1].
- **Benchmarks against other spatial platforms** (same paper, adult hippocampus / olfactory bulb): Slide-seqV2 recovers **45,772** UMIs vs **27,952** for 10x Visium at 10 μm vs 55 μm features; and **494** vs **11.5** transcripts per 10 μm feature vs HDST[r1].
- **Orthogonal check**: patterns validated by [[hcr_v3_smfish_validation]]; absolute Slide-seqV2 counts for CA1 markers (`Atp2b1` 15.7, `Ociad2` 2.3, `Slc17a7` 1.9 per feature) remain below scRNA-seq (33.5 / 2.1 / 1.2), i.e. the gain narrows but does not close the drop-vs-droplet gap[r1].
- **Replicates**: cross-replicate **ρ = 0.98**, so the gain is not purchased with positional or compositional noise[r1].

## Specificity & Pitfalls

- **Do not read "~50% of scRNA-seq" as uniform**: the genome-wide figure is a median over genes; low-abundance transcripts and short genes remain under-called, and the ±26% MAD interval is wide[r1].
- **Not a resolution gain**: bead diameter (10 μm) is unchanged between v1 and v2; the improvement is capture chemistry only. Resolution claims belong to [[slideseqv2_spatial]].
- **Attribution caveat**: the 4.6× second-strand-synthesis term is measured under the paper's specific protocol order; transferring that multiplier to a different library prep is an extrapolation not supported by the data[r2].
- **Comparators are not matched**: the Visium and HDST comparisons use different tissues (adult hippocampus vs olfactory bulb) and different feature sizes, so cross-platform UMI ratios are order-of-magnitude indicators only[r1].

## References

- [r1] Stickels, R. R., Murray, E., Kumar, P., Li, J., Marshall, J. L., Di Bella, S., ... & Chen, F. (2021). Highly sensitive spatial transcriptomics at near-cellular resolution with Slide-seqV2. Nature Biotechnology, 39(3), 313-319. 10.1038/s41587-020-0739-1 | year: 2021 | if: 33.1 | weight: 30.6
- [r2] https://github.com/MacoskoLab/slideseq-tools | year: na | if: na | weight: 20

## Notes

- Useful as a **prior for power calculations**: expect ~4× fewer transcripts per feature than scRNA-seq at matched gene coverage, and set minimum-bead filters accordingly.