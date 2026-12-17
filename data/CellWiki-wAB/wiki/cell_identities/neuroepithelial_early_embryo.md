---
id: neuroepithelial_early_embryo
type: cell_identity
granularity: cell_type
title: Early Embryonic Neuroepithelial Cell (NEpit; Fez1+ Sox3+ Pax6+ Pdzph1+)
aliases: [NEpit, Early neuroepithelial cell, Neuroepithelium, NEpitA1, NEpitA2, NEpitA3, NEpitMd, NEpitMH, NEpitH, NEpitC, NEpitML, NEpitB]
cl_id: "CL:0002320"
parent: epithelial_cell
confused_with: [radial_glia_neurogenic, neuromesodermal_progenitor, secondary_organizer_shh_ventral, secondary_organizer_wnt_bmp_dorsal]
core_signature:
  rna:
    pos: [Fez1, Sox3, Pax6, Pdzph1, Hes3]
    neg: [Nhlh1, Neurog2, Gad1]
---

# Early Embryonic Neuroepithelial Cell (NEpit)

> E7–E9 mouse neural-plate/neurula-stage neuroepithelium: a **mosaic of 12 regionally distinct stem pools** sharing one canonical stem module (`Fez1+ Sox3+ Pax6+ Pdzph1+`) and diverging in spatial-patterning genes.

## Contexts

### Mus musculus · Embryonic brain (E7–E9, neurulation)
- **RNA** (`scRNA`, 10x Chromium v1): +Fez1[r1], +Sox3[r1], +Pax6[r1], +Pdzph1[r1], +Hes3[r1], -Nhlh1[r1], -Neurog2[r1], -Gad1[r1]
- **RNA** (`scRNA`, cluster resolution): the NEpit family resolves into **12 clusters** that share the `Fez1/Sox3/Pax6/Pdzph1` stem module but differ by positional patterning genes[r1]; see [[neuroepithelial_octant_spatial_divergence]].
  - **NEpitA1–A3** — forebrain / anterior neural ridge (ANR) / eye field[r1]
  - **NEpitMd** — midbrain[r1]
  - **NEpitMH** — midbrain–hindbrain boundary[r1]
  - **NEpitH** — hindbrain[r1]
  - **NEpitC** — spinal cord[r1]
  - **NEpitML** — midline[r1]
  - **NEpitB** — neural fold (mediolateral pattern)[r1]
- **Spatial** (`HybISS`, 119-gene E10.5 panel): resolves **40 embryonic territories**, each with a unique signaling/patterning repertoire — the spatial ground truth for the regionalized NEpit roster[r1] (see [[hybiss_in_situ_sequencing]]).

### Mus musculus · Embryonic brain (E7–E8, adjacent non-NEpit progenitors)
- **Primitive streak**: +Pou5f1[r1], +T[r1] — gastrulation-stage progenitors outside the NEpit manifold.
- **Non-neural lineage-restricted progenitors**: +Foxa2[r1], +Krt8[r1].
- These are explicitly **not** NEpit: they are recorded here only as the non-neural boundary of the E7–E8 embryo and should not be merged into the neuroepithelial manifold[r1].

## Distinguishing

- **vs [[neuromesodermal_progenitor]]**: NMP are posteriorly positioned `Cdx1+ Cdx4+` caudal-`Hox` progenitors; the NEpit clusters lack the caudal Cdx/Hox code and instead carry the `Fez1/Sox3/Pax6/Pdzph1` stem module[r1].
- **vs [[radial_glia_neurogenic]]**: NEpit is the earlier (E7–E9) neuroepithelial state; neurogenic radial glia appear from ~E12 and add `Neurog2`, `Dlx2` and a strong cell-cycle program (89% of 600+ cell-cycle genes enriched)[r1].
- **vs [[secondary_organizer_shh_ventral]] / [[secondary_organizer_wnt_bmp_dorsal]]**: the E9–E11 secondary organizers are radial-glia-like **daughters** of the neuroepithelium specialized for morphogen secretion (`Shh` or `Wnt/Bmp` modules); organizer identity requires the morphogen repertoire, not the stem module alone[r1].
- **vs [[epithelial_cell]]** (parent): the NEpit is a specialized pseudostratified neuroepithelium; general epithelial `EPCAM/CDH1` gating is not discriminative here — use the `Fez1/Sox3/Pax6/Pdzph1` module[r1].

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- **Annotation pitfall**: the shared `Fez1/Sox3/Pax6/Pdzph1` stem module is a *family* gate — it cannot separate the 12 regional clusters. Regional assignment requires the octant-specific patterning genes plus spatial validation (HybISS / Voxhunt to Allen Developing Mouse Brain ISH)[r1].
- **Assay caveat**: RNA content per cell declines with developmental age in this dataset (except the most mature neuronal clusters), so E7–E9 NEpit cells have systematically higher UMI depth than later states — cluster sizes are not directly comparable across ages[r1].
- Cytograph trinarization (rules-based `gene+`/`gene-` annotation) was used for cluster naming; cluster labels (`NEpitA1` etc.) are retained in `aliases`[r1].