---
id: limb_tendon_tenocyte_scx_tnmd
type: cell_identity
granularity: cell_state
title: Limb Tendon Lineage — SCXhi TNMDlow Progenitor → TNMDhi Tenocyte, plus Perimysium and Enthesis States
aliases: [Limb tenocyte, Tendon cell, SCX+ tenocyte, TNMD+ tenocyte, Perimysium cell, Enthesis cell, Tenocyte progenitor]
cl_id: CL:0000388
parent: fibroblast
confused_with: [limb_fibroblast_dermal_f10_hoxc5_neural_foxs1, limb_interzone_gdf5_foxp2_erg, limb_osteoblast_runx2_satb2_bone_collar]
core_signature:
  rna:
    pos: [SCX, TNMD, BGN]
    neg: [SOX9]
  chromatin:
    motifs: [ETV4, NFIX, HIC1]
---

# Limb Tendon Lineage (SCXhi → TNMDhi)

> Tendon-forming lineage of the embryonic human limb: a `SCXhi TNMDlow` progenitor at PCW5 matures into a `TNMDhi` tenocyte from PCW7 onward, with two additional spatially/transcriptionally separable states — **perimysium** (`SCX+ TNMD+ BGN+ KERA− GCG+`) and **enthesis** (`SCX+ SOX9+`)[r1].

## Contexts

### Homo sapiens · Limb (embryonic, PCW5–PCW9)
- **RNA** (`scRNA 10x 3' v2`, PCW5 progenitor): +SCX (hi)[r1], lo:TNMD[r1]
- **RNA** (`scRNA`, PCW7+ tenocyte): +TNMD (hi)[r1], +SCX[r1], +BGN[r1], +KERA[r1] (perimysium resolves *from* this `BGN+ KERA+` state)[r1]
- **RNA** (`scRNA`, perimysium): +SCX[r1], +TNMD[r1], +BGN[r1], +GCG[r1], -KERA[r1]
- **RNA** (`scRNA`, enthesis): +SCX[r1], +SOX9[r1]
- **Chromatin / regulon** (`SCENIC`): motif:ETV4[r1], motif:NFIX[r1]; HIC1 active[r1]
- **Spatial** (`Visium`, cell2location deconvolution): tenocytes map to the **hamstrings, quadriceps and patellar tendons**; perimysium maps **around muscle**; enthesis is spatial- and RNA-ISH confirmed[r1]
- **Temporal**: progenitor (`SCXhi TNMDlow`) at PCW5; mature `TNMDhi` tenocyte from PCW7[r1]

## Distinguishing

- **Tenocyte vs perimysium**: both are `SCX+ TNMD+ BGN+`, but the perimysium is **`KERA−` and `GCG+`**, whereas the tenocyte state it resolves from is documented as **`KERA+`**[r1]. `KERA` negative status is the reported separating gate — do not treat a `SCX+ TNMD+ BGN+` profile as tenocyte identity. Note: the atlas dossier reports `GCG+` for perimysium but does **not** state a `GCG−` readout for the tenocyte cluster, so `GCG+` should not be used as a reverse gate on this page.
- **Tenocyte vs enthesis**: enthesis cells are `SCX+ SOX9+`, i.e. they co-activate the chondrogenic TF `SOX9`; tendon proper is `SOX9−`[r1]. The atlas does not resolve a `SCX+ SOX9+` cluster of large size — enthesis identity is a **sub-population / spatial reading**, not a separate cluster.
- **vs [[limb_fibroblast_dermal_f10_hoxc5_neural_foxs1]]**: limb fibroblasts (dermal `F10+`/`HOXC5+`, ADH+ intermuscular, FOXS1+ neural) are `SCX− TNMD−`; tendon lineage is `SCX+`[r1].
- **vs [[limb_interzone_gdf5_foxp2_erg]] / [[limb_osteoblast_runx2_satb2_bone_collar]]**: interzone `GDF5+`, osteoblast `RUNX2+ SATB2-hi`, both `SCX−`[r1].
- **`TNMD` is a maturation marker, not a lineage marker**: PCW5 tendon progenitors are `SCXhi TNMDlow`; requiring `TNMD+` would discard the earliest tendon state[r1].

## Annotation Pitfalls

- **KERA polarity**: `KERA+` = tenocyte, `KERA−` = perimysium (which is `GCG+`). Neither direction is a dropout artefact — the atlas explicitly resolves perimysium **from** the `BGN+ KERA+` tenocyte state[r1].
- **Perimysium is a tendon-lineage offshoot, not a fibroblast**: annotating it as generic fibroblast erases the `SCX+ TNMD+ BGN+` tendon programme[r1].
- **`SOX9` overlap at the enthesis**: `SOX9` expression alone must not be used to reassign a tendon cell to the chondrocyte lineage; require `SCX−` to call chondrocyte[r1].
- **Tendon–muscle co-localization**: in a Visium spot, perimysium (`SCX+ TNMD+ BGN+ KERA−`) and adjacent myocytes will co-occur; perimysium deconvolution scores must not be read as muscle contamination and vice versa[r1].
- **`GCG` in a limb tendon state is unexpected**: `GCG` is reported as a perimysium marker in this atlas; do not filter `GCG+` limb cells as endocrine contamination without checking `SCX/TNMD/BGN`[r1].

## References

- [r1] Zhang, B., et al. (2024). A human embryonic limb cell atlas resolved in space and time. Nature. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **TF program**: `ETV4` and `NFIX` activity define the tenocyte regulon; `HIC1` is active in tendon — an independent link between the tendon lineage and the `HIC1+` mesenchymal hub state (see [[limb_mesenchymal_six_state_pcw5_6_temporal_hub]])[r1].
- **Anchoring**: `CL:0000388` (tenocyte) is a generic placement; perimysium and enthesis cells have no dedicated CL anchor and are covered as states of this page.
- **Lineage parent**: assigned `parent: fibroblast` on the basis of the shared mesenchymal/`BGN+` ECM programme; the atlas itself does not resolve tendon and dermal fibroblasts into a common `SCX−` fibre-progenitor cluster[r1].
- **Atlas context**: [[human_embryonic_limb_atlas_pcw5_pcw9]].