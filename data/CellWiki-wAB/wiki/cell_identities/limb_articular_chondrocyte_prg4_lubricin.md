---
id: limb_articular_chondrocyte_prg4_lubricin
type: cell_identity
granularity: cell_type
title: Limb Articular Chondrocyte (PRG4 / lubricin+, ERG-active)
aliases: [Articular chondrocyte, Joint surface chondrocyte, PRG4+ chondrocyte, Lubricin+ chondrocyte, Superficial zone chondrocyte]
cl_id: CL:0001990
parent: null
confused_with: [limb_interzone_gdf5_foxp2_erg, limb_chondrocyte_progenitor_sox9_col2a1_hi, limb_osteoblast_runx2_satb2_bone_collar]
core_signature:
  rna:
    pos: [PRG4]
  chromatin:
    motifs: [ERG]
---

# Limb Articular Chondrocyte (PRG4 / lubricin+)

> Surface-restricted chondrocyte state of the developing human joint; `PRG4` (lubricin) is the defining marker (logFC 5.15, P = 4.1 × 10⁻²⁶) and the cluster **maps to articular joint surfaces** in spatial deconvolution[r1].

## Contexts

### Homo sapiens · Limb (embryonic, PCW5–PCW9)
- **RNA** (`scRNA 10x 3' v2`): +PRG4 (logFC 5.15, P = 4.1e-26)[r1]
- **Chromatin / regulon** (`SCENIC`): motif:ERG[r1]
- **Spatial** (`Visium`, cell2location deconvolution): the cluster maps to the **articular joint surfaces**, i.e. the surface lining of the joint cavity — a surface-restricted spatial validation[r1]
- **Temporal**: a differentiated state emerging from **PCW7 onward**; absent from the PCW5–PCW6 progenitor-dominated phase[r1]

## Distinguishing

- **vs [[limb_interzone_gdf5_foxp2_erg]]**: interzone cells are `GDF5+` with SOX5/6/9 **inactive** and mark the presumptive joint site; articular chondrocytes are `PRG4+` and occupy the articular surface[r1]. **Both** clusters show ERG activity, so `ERG` cannot be used as a discriminating gate[r1].
- **vs [[limb_chondrocyte_progenitor_sox9_col2a1_hi]]**: the SOX9hi COL2A1hi chondrocyte populations (UCMA+ resting / UCMA− IHH− proliferating / IHH+ prehypertrophic) constitute the growth-plate programme of the shaft; articular chondrocytes are a separate, surface-restricted cluster defined by `PRG4`[r1].
- **vs [[limb_osteoblast_runx2_satb2_bone_collar]]**: osteoblasts are `RUNX2+ SATB2-hi` in the mid-diaphyseal bone collar; no `PRG4`[r1].

## Annotation Pitfalls

- **PRG4 is the only reported discriminating marker in this dossier**: the effect size (logFC 5.15, P = 4.1e-26) is large, but the atlas dossier presents `PRG4` as the single defining gene rather than a panel; downstream users should not over-extend to a multi-gene articular signature from this page alone[r1].
- **Articular vs growth-plate chondrocyte are not interchangeable**: conflating them ("chondrocyte") discards both the `PRG4` readout and the joint-surface spatial assignment[r1].
- **Spatial evidence is Visium-level**: the "articular joint surface" assignment comes from **cell2location deconvolution of 10 µm Visium spots** (low spatial resolution, multi-cellular), not from single-cell imaging; spot-level co-localization of `PRG4` with the surface is an inference[r1].
- **Sampling**: PCW5–PCW8 Visium coverage plus PCW8 whole-hindlimb sagittal reconstruction; joints outside the sampled planes are not covered[r1].

## References

- [r1] Zhang, B., et al. (2024). A human embryonic limb cell atlas resolved in space and time. Nature. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **Biology**: `PRG4`/lubricin is the boundary-lubricating mucin of synovial joints; its expression marks the articular (superficial-zone-like) chondrocyte population, which in the adult is non-weight-bearing and slow-cycling.
- **Neighbours**: [[limb_interzone_gdf5_foxp2_erg]] (joint-forming precursor state, shares ERG activity), [[limb_chondrocyte_progenitor_sox9_col2a1_hi]] (growth-plate chondrocytes).
- **Atlas context**: [[human_embryonic_limb_atlas_pcw5_pcw9]].
- Cell Ontology anchor `CL:0001990` (articular chondrocyte) is a generic placement; the embryonic limb cluster described here is not itself a CL term.