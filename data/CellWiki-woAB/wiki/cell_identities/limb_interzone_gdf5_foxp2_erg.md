---
id: limb_interzone_gdf5_foxp2_erg
type: cell_identity
granularity: cell_type
title: Limb Interzone Cell (GDF5+ FOXP2+ ERG+; SOX5/6/9 inactive)
aliases: [Interzone cell, Joint interzone cell, GDF5+ interzone, Presumptive joint cell]
cl_id: null
parent: null
confused_with: [limb_articular_chondrocyte_prg4_lubricin, limb_chondrocyte_progenitor_sox9_col2a1_hi, limb_osteoblast_runx2_satb2_bone_collar]
core_signature:
  rna:
    pos: [GDF5, FOXP2, ERG]
  chromatin:
    motifs: [FOXP2, ERG]
---

# Limb Interzone Cell (GDF5+ FOXP2+ ERG+)

> Joint-forming cell of the developing human limb, defined by `GDF5` with active `FOXP2` and `ERG` and **inactive SOX5/SOX6/SOX9**, marking presumptive joint sites of the mid-limb segments (knee, elbow)[r1].

## Contexts

### Homo sapiens · Limb (embryonic, PCW5–PCW9)
- **RNA** (`scRNA 10x 3' v2`): +GDF5[r1]
- **Chromatin / regulon** (`SCENIC`): motif:FOXP2[r1], motif:ERG[r1] — SOX5/SOX6/SOX9 **inactive** in this cluster, in contrast to the chondrogenic lineage[r1]
- **Spatial** (`Visium`, cell2location deconvolution): interzone cells are **enriched in the mid-limb segments**, i.e. the knee (hindlimb) and elbow (forelimb) region[r1]
- **Temporal**: a differentiated/joint-associated state, appearing with the PCW7+ wave rather than the PCW5–PCW6 progenitor phase[r1]

## Distinguishing

- **vs [[limb_articular_chondrocyte_prg4_lubricin]]**: articular chondrocytes are `PRG4` (lubricin)+ with ERG activity and map to the **articular joint surface**; interzone cells are `GDF5+` and SOX5/6/9-inactive and mark the **presumptive joint site** prior to / independent of surface cavitation[r1]. Both share ERG activity, so `ERG` cannot separate them; use `GDF5` vs `PRG4`[r1].
- **vs [[limb_chondrocyte_progenitor_sox9_col2a1_hi]]**: chondrogenic cells have SOX5/SOX6/SOX9 **active** and run the SOX9hi COL2A1hi programme; interzone cells explicitly have SOX5/6/9 inactive[r1].
- **vs [[limb_osteoblast_runx2_satb2_bone_collar]]**: osteoblasts are `RUNX2+ SATB2-hi` and occupy the mid-diaphyseal bone collar; interzone cells are `GDF5+` and non-osteogenic[r1].
- **FOXP2 directionality**: FOXP2 is a **negative regulator of endochondral ossification**; its activity in the interzone is therefore read as suppressing chondro-osseous differentiation at the prospective joint, not as a chondrogenic marker[r1].

## Annotation Pitfalls

- **Do not equate interzone with articular chondrocyte**: they are separate atlas clusters with different markers (`GDF5` vs `PRG4`) and different spatial readings (presumptive joint site vs articular surface)[r1].
- **`SOX5/6/9` inactivity is a regulon-level statement**: it comes from SCENIC TF-activity inference, not from `SOX9` transcript absence; `SOX9` transcript may still be detected at low level. Do not re-annotate on `SOX9` transcript alone[r1].
- **Enrichment is mid-limb-segment, not limb-wide**: knee/elbow enrichment reflects joint sites present at PCW5–PCW9; the atlas does not report interzone cells for the digital/interphalangeal joints as a distinct cluster (interphalangeal joint specification is instead read out as digit-enriched `TGFB2`)[r1].
- **Regulon calls in a differentiated-state cluster are inferred from few cells**: the atlas reports all 67 clusters from 125,955 cells, so per-cluster cell numbers for rare states are small; treat FOXP2/ERG activity as qualitative[r1].

## References

- [r1] Zhang, B., et al. (2024). A human embryonic limb cell atlas resolved in space and time. Nature. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **Development**: interzone formation is the canonical first morphological step of synovial joint formation; `GDF5` (CDMP1) loss-of-function underlies brachydactyly type C — the atlas positions `GDF5+` interzone cells in the mid-limb knee/elbow segments[r1].
- **Neighbours**: [[limb_articular_chondrocyte_prg4_lubricin]] (joint surface derivative), [[limb_chondrocyte_progenitor_sox9_col2a1_hi]] (the chondrogenic programme the interzone suppresses).
- **Atlas context**: [[human_embryonic_limb_atlas_pcw5_pcw9]].
- No Cell Ontology anchor is asserted: `interzone cell` is not a standard CL term, hence `cl_id: null`.