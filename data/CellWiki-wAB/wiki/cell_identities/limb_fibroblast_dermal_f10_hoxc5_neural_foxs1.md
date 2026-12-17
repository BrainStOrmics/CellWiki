---
id: limb_fibroblast_dermal_f10_hoxc5_neural_foxs1
type: cell_identity
granularity: cell_type
title: Limb Fibroblast Subtypes — F10+ & HOXC5+ Dermal Fibroblast Precursors, ADH+Fibro/InterMusFibro, FOXS1+ Neural Fibroblast, Smooth Muscle (GATA6/ARNTL)
aliases: [Limb fibroblast, Dermal fibroblast, F10+ fibroblast, HOXC5+ dermal fibroblast precursor, ADH+Fibro, InterMusFibro, Neural fibroblast, FOXS1+ fibroblast, Limb smooth muscle]
cl_id: CL:0000057
parent: fibroblast
confused_with: [limb_tendon_tenocyte_scx_tnmd, limb_osteoblast_runx2_satb2_bone_collar, schwann_cell]
core_signature:
  rna:
    pos: [F10, HOXC5, FOXS1]
  chromatin:
    motifs: [RUNX1, TFAP2C]
---

# Limb Fibroblast Subtypes

> The non-skeletal stromal compartment of the embryonic human limb, resolved into four transcriptionally separable fibroblast programmes — dermal (`F10+`/`HOXC5+` precursors), intermuscular (`ADH+Fibro`/`InterMusFibro`), neural (`FOXS1+`), and a smooth-muscle/smooth-muscle-precursor arm (`GATA6`/`ARNTL`)[r1].

## Contexts

### Homo sapiens · Limb (embryonic, PCW5–PCW9)
- **RNA** (`scRNA 10x 3' v2`, dermal fibroblast precursors): +F10[r1], +HOXC5[r1]; co-located with basal and periderm epithelial cells[r1]
- **RNA** (`scRNA`, ADH+Fibro / InterMusFibro): ADH-family high[r1]; **colocalized with muscle**[r1]
- **RNA** (`scRNA`, neural fibroblast): +FOXS1[r1]; peripheral to the **sciatic and tibial nerves**, co-located with myelin-gene-expressing glial cells[r1]
- **RNA** (`scRNA`, smooth muscle / precursors): +GATA6[r1], +ARNTL[r1]
- **Chromatin / regulon** (`SCENIC`): motif:RUNX1[r1], motif:TFAP2C[r1] (dermal fibroblast compartment)[r1]; GATA6 active (synthetic smooth-muscle programme)[r1]; ARNTL active in smooth muscle cells[r1]
- **Spatial** (`Visium`, cell2location deconvolution): dermal fibroblasts sit under the surface ectoderm (basal + periderm); ADH+ fibroblasts track muscle masses; FOXS1+ fibroblasts hug nerve trunks[r1]

## Distinguishing

- **Dermal vs intermuscular**: dermal fibroblast precursors are `F10+`/`HOXC5+` and sit at the **ectoderm surface** with basal/periderm cells; `ADH+Fibro`/`InterMusFibro` are ADH-family-high and sit **with muscle**[r1]. Neither is a tendon cell: both are `SCX− TNMD−`.
- **Neural fibroblast vs [[schwann_cell]] / glia**: `FOXS1+` neural fibroblasts are spatially **peripheral to** the sciatic/tibial nerves and are co-located **with** myelin-gene-expressing glial cells, but they are the fibroblast, not the glial, compartment[r1]. Because the two populations interleave in Visium spots, a myelin-gene signal must not be used to reassign the `FOXS1+` cluster as Schwann/glial[r1].
- **vs [[limb_tendon_tenocyte_scx_tnmd]]**: tendon lineage is `SCX+`; perimysium is `SCX+ TNMD+ BGN+ KERA−`. Limb fibroblasts in this cluster lack the `SCX/TNMD` tendon programme[r1].
- **Smooth muscle vs [[fibroblast]] proper**: the smooth-muscle/precursor arm is defined by `GATA6` (synthetic programme) and `ARNTL` activity, contrasting with the dermal fibroblast regulons `RUNX1`/`TFAP2C`[r1].
- **vs [[limb_osteoblast_runx2_satb2_bone_collar]]**: osteoblasts are `RUNX2+ SATB2-hi` and bone-collar-restricted[r1].

## Annotation Pitfalls

- **Dermal fibroblast identity is an ectoderm-adjacency call**: the atlas assigns dermal fibroblast precursors by co-location with basal and periderm cells plus `RUNX1`/`TFAP2C` activity. On a dissociated dataset without spatial coordinates, `F10`/`HOXC5` are the only available gates, and they are not independently validated by the atlas[r1].
- **Neural fibroblast is not neural crest glia**: the 5 neural-crest-derived clusters cover Schwann/glial cells **and** neural fibroblasts; do not collapse them[r1]. `FOXS1` marks the fibroblast arm.
- **Smooth muscle is grouped here, not in the skeletal muscle lineage**: the 8 skeletal-muscle clusters are the somite-derived `PAX3+`/`PAX7+` programme; `GATA6+`/`ARNTL+` smooth muscle is stroma-side, and mixing the two would conflate two different embryonic origins[r1].
- **`ADH` family is a gene family, not one gene**: "ADH-family high" is the reported definition for `ADH+Fibro`; details of which ADH paralogues are used are not specified in the dossier — do not substitute a single `ADH` gene as the gate[r1].
- **Assay bias**: 10x 3′ v2 end bias plus a ≥200-gene/≤10% mito QC filter preferentially drops small, low-RNA cells; low fibroblast counts may be technical[r1].

## References

- [r1] Zhang, B., et al. (2024). A human embryonic limb cell atlas resolved in space and time. Nature. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **Compositional context**: of the 34 LPM-derived clusters, the fibroblast/smooth-muscle arm is one of four major LPM fates alongside mesenchymal hub, chondro-osseous lineage, and tendon[r1].
- **Smooth-muscle biology**: `GATA6` activation marks a synthetic smooth-muscle programme; `ARNTL` (BMAL1) activity indicates a clock-component regulon in limb SMCs[r1].
- **Lineage parent**: `parent: fibroblast` per the atlas's own non-skeletal mesenchymal compartment; the fibroblast page dates from a multi-tissue reference and is not limb-specific.
- **Atlas context**: [[human_embryonic_limb_atlas_pcw5_pcw9]].
- Cell Ontology anchor `CL:0000057` is inherited from the parent fibroblast page.