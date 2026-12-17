---
id: monobase_sequencing_by_ligation_indexing
type: feature
feature_kind: program
title: Monobase Sequencing-by-Ligation Bead Indexing (offset-primer, open reagent; SOLiD di-base replacement)
modalities: [spatial, rna]
aliases: [monobase SBL, monobase sequencing-by-ligation, SBL bead indexing, Slide-seqV2 bead indexing, offset-primer SBL]
key_cells: []
---

# Monobase Sequencing-by-Ligation Bead Indexing

> Open, reproducible bead-barcode **decoding** chemistry introduced with [[slideseqv2_spatial]]. Recombinant chemistry: **offset primers + commercial ligation reagents** replace the proprietary **SOLiD di-base** ligation scheme, at equivalent indexing performance[r1].

## Composition / Mapping

- **What is being read**: the spatially-random bead barcode synthesized by split-pool phosphoramidite chemistry on each ~10 μm bead; positions are decoded by sequencing-by-ligation, read after read, then matched to the puck image[r1].
- **Reagent composition**: a ligation enzyme + fluorescently labeled oligonucleotides + **offset primers** that shift the interrogation register one base at a time — a *monobase* readout per ligation cycle rather than SOLiD's two-base (di-base) encoded ligation[r1].
- **Why "open"**: the original Slide-seq (v1) indexing depended on proprietary SOLiD di-base chemistry and the accompanying instrument/reagent chain; Slide-seqV2's scheme runs on **commercially available ligation reagents**, so any lab with a standard sequencing or imaging setup can reproduce a decodable array[r1].

## Cross-modal Behavior

- **Spatial (array indexing)**: barcode identity → bead coordinate on the puck. Decoding quality is the gate on every downstream spatial statistic (see [[open_source_slideseq_tools_pipeline]] for the merge of imaging and short-read data)[r1].
- **RNA (readout)**: independent of the indexing chemistry — the same beads carry a poly(T) capture tail and UMI; indexing errors do not appear as expression bias but as dropped or mis-placed beads[r1].
- **Failure mode**: an incorrectly decoded barcode produces a bead with plausible counts but wrong coordinates, i.e. pure spatial noise with no expression signature. This is why replicate correlation (ρ = 0.98 for Slide-seqV2 arrays) is a required QC before spatial testing[r1].

## Specificity & Pitfalls

- **Not SOLiD**: do not describe Slide-seqV2 as "SOLiD sequencing" — the di-base encoding, the two-base error-correction property, and the SOLiD platform are all absent. The monobase variant intentionally trades the di-base error code for reagent freedom[r1].
- **Not the same axis as capture efficiency**: indexing chemistry explains bead *identity* precision; the ~10× UMI/bead gain over Slide-seq v1 comes from **second-strand synthesis** and improved barcode *synthesis* (see [[slide_seq_capture_efficiency_scaling])[r1].
- **Pitfall in text mining**: "sequencing-by-ligation" appears in both Slide-seq papers; only Slide-seqV2 uses the offset-primer monobase form. Check the assay page ([[slideseqv2_spatial]]) rather than the ligation keyword alone.

## References

- [r1] Stickels, R. R., Murray, E., Kumar, P., Li, J., Marshall, J. L., Di Bella, S., ... & Chen, F. (2021). Highly sensitive spatial transcriptomics at near-cellular resolution with Slide-seqV2. Nature Biotechnology, 39(3), 313-319. 10.1038/s41587-020-0739-1 | year: 2021 | if: 33.1 | weight: 30.6

## Notes

- Belongs to the same "open reagent substitution" family as other de-proprietarized array chemistries: the scientific claim is *equivalence at lower barrier*, not a performance gain.