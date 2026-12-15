---
id: dissociation_stress_signature
type: feature
feature_kind: program
title: Dissociation-Induced Stress Signature
modalities: [rna]
aliases: [Dissociation artifact, IEG stress program, FOS/JUN/HSP artifact]
---

# Dissociation-Induced Stress Signature

> Warm enzymatic tissue dissociation (37C collagenase/trypsin) rapidly induces immediate-early genes (IEGs) and heat-shock proteins across diverse lineages, frequently misannotated as an "activated" or "stress-specific" cell subtype.

## Composition / Mapping

- **RNA** (`10x 3'/5' scRNA`): `FOS`, `FOSB`, `JUN`, `JUNB`, `JUND`, `DUSP1`, `EGR1`, `ATF3`, `ZFP36`, `HSPA1A`, `HSPA1B`, `HSP90AA1`, `DNAJB1`[r1].

## Cross-modal Behavior

- Prominent in fresh warm-digested [[scrna_10x_3p]] and [[scrna_10x_5p]]; strongly attenuated in [[snrna_seq]], cold-protease dissociation, and fixed-tissue spatial assays ([[xenium_spatial]], [[visium_spatial]])[r1,r2].

## Specificity & Pitfalls

- **False-positive subclusters**: Appears simultaneously across unrelated lineages ([[t_cell]], [[macrophage]], [[fibroblast]], [[epithelial_cell]]) in enzymatically digested samples[r1].
- Verify against [[snrna_seq]] or spatial data before declaring a `FOS+/JUN+` or `HSP+` subcluster a biological `cell_state`[r1,r2].

## References

- [r1] van den Brink, S. C., Sage, F., Vértesy, Á., et al. (2017). Single-cell sequencing reveals dissociation-induced gene expression in tissue subpopulations. Nature Methods, 14(10), 935-936. 10.1038/nmeth.4437 | year: 2017 | if: 36.1 | weight: 31.6
- [r2] Slyper, M., Porter, C. B. M., Ashenberg, O., et al. (2020). A single-cell and single-nucleus RNA-Seq toolbox for fresh and frozen human tumors. Nature Medicine, 26(5), 792-802. 10.1038/s41591-020-0844-1 | year: 2020 | if: 58.7 | weight: 55.7

## Notes

- Score as a QC covariate rather than promoting directly to a standalone cell identity.
