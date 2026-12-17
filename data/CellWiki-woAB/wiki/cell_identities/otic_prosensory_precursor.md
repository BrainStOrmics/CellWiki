---
id: otic_prosensory_precursor
type: cell_identity
granularity: cell_state
title: Pre-Prosensory Otocyst Cell (Ventro-Anterior, Lfng+ Sox2+, B2a)
aliases: [B2a, bicluster B2a, pre-prosensory otocyst cell, pre-prosensory pool, B2a pre-prosensory subpopulation]
cl_id: CL:0000066
parent: otocyst_cell
confused_with: [otic_ventromedial_prosensory_b2, otic_neuroblast_early, otic_dorsal_b4]
core_signature:
  rna:
    pos: [Lfng, Sox2, Hey1, Hey2, Hes1, Hes5, Dll1, Notch2]
    neg: [Neurog1, Oc90, Dlx5]
---

# Pre-Prosensory Otocyst Cell (Ventro-Anterior, Lfng+ Sox2+, B2a)

> A 22-cell **coexpression community nested inside the ventro-medial B2 domain**, spatially mapped to the **ventro-anterior** otocyst (59.1% ventro-latero-anterior). `Lfng+ Sox2+` with a prosensory Notch cassette (`Hey1`/`Hey2`/`Hes1`/`Hes5`/`Dll1`/`Jag1`/`Notch2`), active Shh transduction (`Gli2`/`Gli3`/`Smo`) and intrinsic Fgf antagonism (`Spry1`/`Spry2`), with `Neurog1` **downregulated**. Proposed precursor of hair cells and supporting cells.

## Contexts

### Mus musculus · Otocyst (E10.5, ventro-anterior prosensory zone)
- **RNA** (single-cell high-throughput qRT-PCR; see [[scrna_high_throughput_qrtpcr]]): +Hey1[r1], +Hey2[r1], +Hes1[r1], +Hes5[r1], +Dll1[r1], +Jag1[r1], +Notch2[r1], +Gli2[r1], +Gli3[r1], +Smo[r1], +Fgf3[r1], +Fgf10[r1], +Spry1[r1], +Spry2[r1], lo:Neurog1[r1]
- **Inherited domain gate** (`*inherits*` the host B2 domain — see [[otic_ventromedial_prosensory_b2]]): +Lfng[r1], +Sox2[r1], +Pax2[r1], +Otol1[r1], +Fbxo2[r1], lo:Oc90[r1], lo:Dlx5[r1]
- **Biclustering**: sub-population **B2a**, 22 cells, defined not by the A/B partition but by **coexpression network topology** (Girvan–Newman community detection) inside bicluster B2 — see [[biclustering_bipartite_spectral]][r1]
- **Spatial** (computational 3D sphere projection; no native coordinates): maps **ventro-anterior** — 59.1% of its cells fall in the ventro-latero-anterior octants — see [[otic_octant_spatial_signaling_map]][r1]
- **Spatial signaling match**: this position coincides with the `Fgf3`/`Fgf10` producer zone (ventro-latero-anterior), the `Hes1`/`Hey1`/`Hey2` effector zone (ventro-anterior) and the `Dll1`/`Jag1` ligand zone (ventro-medio-anterior)[r1]
- **Position on the neurogenic axis**: `Neurog1` is downregulated relative to [[otic_neuroblast_early]], so this pool is **pre-prosensory and not yet proneural-committed**[r1]
- **Notch logic**: co-expression of *ligands* (`Dll1`, `Jag1`) and *receptors/effectors* (`Notch2`, `Hes1`, `Hes5`, `Hey1`, `Hey2`) is read as lateral induction maintaining the prosensory pool[r1]
- **Fgf logic**: ligand-high (`Fgf3`/`Fgf10`) **with** cell-autonomous antagonists (`Spry1`/`Spry2`), i.e. an intrinsically buffered Fgf state rather than the ligand-high/antagonist-low state of [[otic_neuroblast_early]][r1]
- **Lineage**: a [[otocyst_cell]]-derived ventral-domain state inside [[otic_ventromedial_prosensory_b2]]; proposed output is sensory hair cells and supporting cells (not directly observed — no differentiated hair cells were profiled)[r1]

## Distinguishing

- **vs [[otic_ventromedial_prosensory_b2]] (host domain)**: B2 is the 93-cell `Lfng-hi (~59%)` ventro-medial domain with `Gli1`/`Otx1`/`Otx2`/`Ptc2`/`Trpm3`/`Fzd8`/`Ntf3`; B2a is the 22-cell sub-community within it that additionally concentrates the **complete Notch cassette** (`Hey1`/`Hey2`/`Hes1`/`Hes5`/`Dll1`/`Jag1`/`Notch2`), `Gli2`/`Gli3`/`Smo`, and `Fgf3`/`Fgf10`+`Spry1`/`Spry2`[r1].
- **vs [[otic_neuroblast_early]]**: B1 is `+Neurog1` (93.3% positive), `+Fgf8`, `+Notch1`, `+Six1`, `+Acvr2a` and belongs to bicluster A1; B2a has `Neurog1` downregulated and belongs to A2[r1].
- **vs [[otic_dorsal_b4]]**: B4 is `+Bmp4/+Dlx5/+Gata2/+Oc90/+Fgfr3` (dorsal); B2a is `low Oc90/Dlx5` and ventrally placed[r1].
- **vs [[otic_neuroblast_late]]**: late neuroblasts are `+Neurod1/+Isl1/+Jag2` with the Notch cassette (`Hes1`/`Hes5`/`Hey2`/`Notch2`) **down**; B2a is the opposite — Notch-high and Neurod1-free[r1].
- **vs [[otocyst_cell]] (parent gate)**: shares `+Pax2/+Sox2/+Lfng/+Otol1/+Fbxo2`, but adds the prosensory Notch/Shh-transduction/Fgf-antagonist combination that defines commitment readiness[r1].

## Annotation Pitfalls

- **Only 22 cells**: B2a was called from a Girvan–Newman community on a coexpression network; with n=22 the enrichment direction is robust but individual gene calls are noisy — do not build finer sub-states on top of it[r1].
- **"Pre-prosensory" is a hypothesis, not an observation**: no hair cells or supporting cells were profiled in this dataset, so the B2a → hair cell/supporting cell lineage is a *proposed* continuity based on marker co-expression[r1].
- **59.1% is not homogeneity**: 40.9% of B2a cells fall in other octants, so the ventro-anterior assignment is a majority tendency on a reconstructed sphere, not a sorted anatomical coordinate[r1].
- **Shh transduction without an otic ligand**: `Gli2`/`Gli3`/`Smo` high here but **no `Shh` transcript is detected in the otocyst** — the signal is expected to arrive from adjacent tissues; a "Shh-producing otocyst cell" page would be wrong[r1].
- **`Spry1`/`Spry2` co-expression is not pathway inactivity**: Fgf ligands and their antagonists are co-expressed in the same cells; do not read `Spry` positivity as Fgf-silent[r1].
- **`Lfng`/`Sox2`/`Pax2` are shared with the host domain** and with the parent [[otocyst_cell]] page — they cannot be used to separate B2a from B2[r1].

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Regev, A., & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. 10.1016/j.cell.2014.03.036 | year: 2014 | if: 45.5 | weight: 39.5
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000066`; this is a `cell_state` mounted under `parent: otocyst_cell`, not a CL type[r2].
- **Single-hop inheritance**: this page inherits the [[otic_ventromedial_prosensory_b2]] (B2) domain gate and adds only the prosensory-competence delta — do not re-inherit through a chain.
- **Framework**: [[mouse_e10_5_otocyst_development]] · [[otic_octant_spatial_signaling_map]] · [[scrna_high_throughput_qrtpcr]] · [[biclustering_bipartite_spectral]].