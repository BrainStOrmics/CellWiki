---
id: brain_fibroblast_like_ecm_collagen
type: cell_identity
granularity: cell_type
title: ECM-Type Brain Fibroblast-Like Cell (Col4a1/Col4a2/Col15a1; basal-ganglia/thalamic)
aliases: [ECM fibroblast-like cell, Collagen fibroblast-like cell, Col15a1+ brain fibroblast-like cell, Fibroblast subclass 1-3, Basal ganglia/thalamic fibroblast-like cell]
cl_id: CL:0000057
parent: fibroblast
confused_with: [brain_fibroblast_like_transport_slc38a2, pericyte, brain_mural_sma_acta2_cell, fibroblast]
core_signature:
  rna:
    pos: [Col4a1, Col4a2, Col15a1, Col1a1, Col3a1, Dcn]
    neg: [Slc38a2, Slc4a10, Acta2, Vtn, Pecam1, Cldn5]
---

# ECM-Type Brain Fibroblast-Like Cell (Col4a1/Col4a2/Col15a1; basal-ganglia/thalamic)

> Perivascular/meningeal fibroblast-like cell of the adult mouse brain defined by a basement-membrane and fibrillar collagen program; regionally skewed toward basal ganglia and thalamus.

## Contexts

### Mus musculus · Brain (normal, adult P60-70)
- **RNA** (`Drop-seq`, 9-region atlas): +Col4a1[r1], +Col4a2[r1], +Col15a1[r1], +Dcn[r1], -Slc38a2[r1], -Acta2[r1], -Pecam1[r1]
- **RNA** (`Drop-seq`, fibroblast-like partition): corresponds to fibroblast-like subclasses 1-3 (of 1,587 fibroblast-like cells, 7 subclusters)[r1]
- **RNA** (`Drop-seq`, fibrillar arm): subcluster 3 additionally expresses **+Col1a1/+Col3a1**[r1]
- **RNA** (`Drop-seq`, regional skew): collagen-type cells (subclusters 2-3) are enriched in **basal ganglia** and **thalamus**[r1]

## Distinguishing

- **vs [[brain_fibroblast_like_transport_slc38a2]]**: transport-type cells are `+Slc38a2/+Slc4a10/+Slc26a2/+Slc47a1/+Fxyd5/+Atp1b1` and lack fibrillar collagen; ECM-type is `+Col4a1/+Col4a2/+Col15a1` (+`Col1a1/Col3a1` in subcluster 3)[r1].
- **vs [[pericyte]]** and **[[brain_mural_sma_acta2_cell]]**: mural cells are `+Vtn/+Rgs5/+Kcnj8` (pericyte) or `+Acta2/+Myl9/+Tagln` (SMA); ECM fibroblasts are `-Acta2/-Tagln/-Vtn`[r1]. Shared basement-membrane collagen (`Col4a1/Col4a2`) is not a mural marker.
- **vs classical dermal [[fibroblast]]**: brain ECM fibroblast-like cells are `Col15a1`-rich and anchored to the cerebral perivascular/meningeal niche; treat `parent: fibroblast` as ontology borrowing, not molecular equivalence[r1].

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular Diversity and Specializations among the Cells of the Adult Mouse Brain. Cell, 174(4), 1015-1030. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **Subcluster 3 as a fibrillar-extending state**: the addition of `Col1a1/Col3a1` on the `Col4a1/Col4a2/Col15a1` backbone marks a more matrix-depositing extreme; whether this is a distinct cell state or a continuum endpoint is not resolved at n = 1,587 fibroblast-like cells[r1].
- **Regional caveat**: because basal ganglia/thalamus are enriched for this arm while cortex/hippocampus are enriched for the transport arm, regional sampling differences will masquerade as "fibroblast subtype" differences in cross-study comparisons[r1].
- **Col4a1/Col4a2 are not specific**: these basement-membrane genes are also expressed by endothelial cells and pericytes; always pair with `-Pecam1/-Cldn5` and `-Vtn/-Rgs5`[r1].