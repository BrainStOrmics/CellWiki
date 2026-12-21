---
id: limb_osteoblast_runx2_satb2_bone_collar
type: cell_identity
granularity: cell_type
title: Limb Osteoblast (RUNX2+ SATB2-high; mid-diaphyseal bone collar)
aliases: [Limb osteoblast, Embryonic limb osteoblast, Bone collar osteoblast, Perichondrial cell, SATB2+ osteoblast]
cl_id: CL:0000062
parent: null
confused_with: [limb_chondrocyte_hypertrophic_col10a1_mmp13, limb_interzone_gdf5_foxp2_erg, limb_chondrocyte_progenitor_sox9_col2a1_hi]
core_signature:
  rna:
    pos: [RUNX2, SATB2, SP7, THBS2]
    neg: [COL10A1, MMP13]
  chromatin:
    motifs: [RUNX2]
---

# Limb Osteoblast (RUNX2+ SATB2-high)

> Bone-forming cell of the developing human limb skeleton; `SATB2` is the most osteoblast-specific marker in the PCW5–PCW9 limb atlas, and the cluster maps to the **mid-diaphyseal bone collar** of tibia and femur[r1]. A perichondrial `RUNX2+ THBS2+ COL2A1+` cuff extends the full length of the same bones[r1].

## Contexts

### Homo sapiens · Limb (embryonic, PCW5–PCW9)
- **RNA** (`scRNA 10x 3' v2`): +RUNX2[r1], +SATB2[r1], +SP7[r1], +THBS2[r1], -COL10A1[r1], -MMP13[r1]
- **RNA** (`scRNA`, perichondrium): +RUNX2[r1], +THBS2[r1], +COL2A1[r1] — perichondrial cells extend the **full length** of tibia and femur, whereas bone-collar osteoblasts are restricted to the mid-diaphysis[r1]
- **Protein** (`IF`): perichondrial `RUNX2+ THBS2+ COL2A1+` cells immune-fluorescence confirmed along the tibia/femur shaft[r1]
- **Spatial** (`Visium`, cell2location deconvolution): osteoblast cluster assigned to the mid-diaphyseal bone collar of tibia and femur[r1]
- **Chromatin / regulon** (`SCENIC`): motif:RUNX2[r1]; RUNX2 is the shared osteogenic TF of perichondrium, osteoblasts, prehypertrophic chondrocytes and hypertrophic chondrocytes[r1]
- **Temporal**: differentiated state emerging from **PCW7 onward**; the osteoblast cluster is nearly absent in the PCW5–PCW6 progenitor-dominated phase[r1]

## Distinguishing

- **vs [[limb_chondrocyte_hypertrophic_col10a1_mmp13]]**: hypertrophic chondrocytes (HCC) share `+RUNX2` but are `+COL10A1 +MMP13` and sit at the mid-diaphyseal tibial shaft core; limb osteoblasts are `-COL10A1 -MMP13` and sit in the surrounding **bone collar** (periosteum) [r1]. The two clusters are spatial neighbours, so co-occurrence in a Visium spot is expected and is not evidence of a shared identity[r1].
- **vs [[limb_chondrocyte_progenitor_sox9_col2a1_hi]]**: chondrogenic cells are `SOX9hi COL2A1hi` with SOX5/SOX6/SOX9 activity; osteoblasts are `+RUNX2 +SATB2 +SP7`[r1]. **Caveat**: perichondrial cells are `RUNX2+ THBS2+ COL2A1+`, i.e. they retain `COL2A1` — so `COL2A1` alone cannot exclude the osteochondral boundary, and `SATB2` is the discriminating marker of choice[r1].
- **vs [[limb_interzone_gdf5_foxp2_erg]]**: interzone cells are `+GDF5 +FOXP2 +ERG` with SOX5/6/9 **inactive** and mark presumptive joint sites; osteoblasts lack GDF5 and occupy the diaphyseal collar[r1].
- **vs [[fibroblast]] / [[limb_fibroblast_dermal_f10_hoxc5_neural_foxs1]]**: limb fibroblasts lack `RUNX2/SATB2/SP7` and are not spatially restricted to the bone collar[r1].

## Annotation Pitfalls

- **Perichondrium ≠ bone collar**: the atlas defines **two** RUNX2+ non-chondrocyte compartments — the bone-collar osteoblast cluster (mid-diaphysis only, `SATB2+`) and perichondrial cells (`THBS2+ COL2A1+`) spanning the entire tibia/femur length. Merging them under "osteoblast" hides a real spatial difference; `COL2A1+` perichondrium should be annotated as osteochondral boundary rather than as mature osteoblast[r1].
- **SATB2 as the primary gate**: `RUNX2` is shared across the whole osteochondral programme (chondrocyte progenitors, PHC, HCC, perichondrium, osteoblasts), so `RUNX2+` alone cannot define the osteoblast; use `SATB2-hi`[r1].
- **Spatial resolution**: Visium spots are multi-cellular and low-resolution; the bone-collar assignment is a deconvolution inference (cell2location), not a single-cell coordinate[r1].
- **3′ end bias**: 10x 3′ v2 chemistry under-samples the 5′ end; do not interpret absent 5′-proximal transcripts as negative[r1].

## References

- [r1] Zhang, B., et al. (2024). A human embryonic limb cell atlas resolved in space and time. Nature. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **Cluster context**: 34 LPM-derived clusters of the 125,955-cell PCW5–PCW9 atlas cover mesenchyme/skeleton/stroma, of which osteoblast is one of the differentiated (PCW7+) end-points[r1].
- **Neighbours**: see [[limb_chondrocyte_progenitor_sox9_col2a1_hi]] and [[limb_chondrocyte_hypertrophic_col10a1_mmp13]] for the chondrogenic trajectory that the bone collar surrounds; see [[human_embryonic_limb_atlas_pcw5_pcw9]] for the atlas context.
- **Cell Ontology anchor** `CL:0000062` (osteoblast) is a generic placement; this page describes the embryonic-limb-specific cluster, which is not itself a CL term.
- **Not recorded in the dossier**: perichondrial `THBS2` is reported as an atlas marker; `IHH` prehypertrophic signalling to the perichondrium is part of general endochondral biology but is not queried in this page's evidence base.