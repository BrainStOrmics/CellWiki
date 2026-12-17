---
id: brain_fibroblast_like_transport_slc38a2
type: cell_identity
granularity: cell_type
title: Transport-Type Brain Fibroblast-Like Cell (Slc38a2/Camk2a/Atp1b1-high; cortical/hippocampal)
aliases: [Transport fibroblast-like cell, Slc38a2+ brain fibroblast-like cell, Fibroblast subclass 4-5, Cortical/hippocampal fibroblast-like cell, Subcluster 6 fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [brain_fibroblast_like_ecm_collagen, pericyte, astrocyte]
core_signature:
  rna:
    pos: [Slc38a2, Slc4a10, Slc26a2, Slc47a1, Fxyd5, Atp1b1, Camk2a]
    neg: [Col1a1, Col3a1, Col4a1, Col15a1, Vtn, Rgs5, Pecam1]
---

# Transport-Type Brain Fibroblast-Like Cell (Slc38a2/Camk2a/Atp1b1-high; cortical/hippocampal)

> Non-pericyte, non-endothelial perivascular fibroblast-like cell of the adult mouse brain defined transcriptionally by a **solute-carrier / ion-transport program** instead of extracellular matrix production; regionally skewed toward cortex and hippocampus.

## Contexts

### Mus musculus · Brain (normal, adult P60-70)
- **RNA** (`Drop-seq`, 9-region atlas): +Slc38a2[r1], +Slc4a10[r1], +Slc26a2[r1], +Slc47a1[r1], +Fxyd5[r1], +Atp1b1[r1], +Camk2a[r1], -Col1a1[r1], -Col3a1[r1], -Pecam1[r1]
- **RNA** (`Drop-seq`, fibroblast-like partition): corresponds to fibroblast-like subclasses 4-5 (of 1,587 fibroblast-like cells, 7 subclusters)[r1]
- **RNA** (`Drop-seq`, regional skew): transport-type cells (notably subcluster 6) are enriched in **cortex** and **hippocampus**[r1]

## Distinguishing

- **vs [[brain_fibroblast_like_ecm_collagen]]**: the two arms are separated by a transport-vs-matrix axis — ECM-type is `+Col4a1/+Col4a2/+Col15a1` (subcluster 3 adds `+Col1a1/+Col3a1`), transport-type is `+Slc38a2/+Slc4a10/+Atp1b1` with no fibrillar collagen[r1]. Regional skew is also opposite: transport cells cortex/hippocampus, collagen cells basal ganglia/thalamus[r1].
- **vs [[pericyte]]**: pericytes are `+Vtn/+Kcnj8/+Abcc9/+Rgs5`; transport fibroblasts are `-Vtn/-Rgs5`[r1].
- **vs astroglia**: `+Atp1b1/+Camk2a` overlaps with neuronal/glial ion-homeostasis genes, but these cells lack `Aqp4/Gfap/Slc1a3` astrocyte identity and sit in the perivascular/meningeal compartment[r1].

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular Diversity and Specializations among the Cells of the Adult Mouse Brain. Cell, 174(4), 1015-1030. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **Nomenclature caveat**: "fibroblast-like" is the atlas's operational label for a perivascular/meningeal non-neuronal class that is distinct from pericytes and endothelial cells; it is not a fibroblast identity claim in the classical dermal sense[r1].
- **Regional interpretation**: the cortex/hippocampus enrichment of the transport arm means pan-brain fibroblast-like marker panels drawn from cortical samples will under-report the ECM arm (and vice versa for basal-ganglia/thalamic samples)[r1].
- **Marker overlap risk**: `Slc38a2` and `Atp1b1` are widely expressed housekeeping-style transport genes; require `+Slc4a10/+Slc26a2/+Slc47a1/+Fxyd5` co-expression plus absence of `Col4a1/Col15a1` before assigning to this type[r1].