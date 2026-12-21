---
id: cortical_projection_neuron_lamina_subtype_spatial_mapping_mosta
type: cell_identity
granularity: cell_type
title: Neocortical Projection-Neuron Subtype Laminar Placement at E15.5 (CThPN inner CP, SCPN outer CP, UL.CPN rostral CP, DL.CPN evenly distributed)
aliases: [E15.5 neocortical projection-neuron laminar placement, CThPN / SCPN / UL.CPN / DL.CPN spatial map, MOSTA cortical plate subtype map]
cl_id: "CL:0002609"
parent: cortical_excitatory_pseudolineage
confused_with: [cortical_excitatory_l56_cf, cortical_excitatory_l56_cc, radial_glia_neurogenic, ganglionic_eminence_interneuron]
core_signature:
  rna:
    pos: [Eomes, Tbr1, Satb2, Bcl11b, Fezf2]
    neg: [Dlx2, Dlx5, Gad2, Nkx2-1]
---

# Neocortical Projection-Neuron Subtype Laminar Placement at E15.5 (MOSTA / Stereo-seq)

> **Spatial placement map** of the four neocortical projection-neuron (CPN) subtypes at **E15.5**, obtained by **SPOTlight** deconvolution of a neocortical scRNA reference onto Stereo-seq **bin20 (≈14 µm)** pixellated cortex; resolves **which lamina each subtype occupies** within the cortical plate (CP), not a new transcriptional subtype.

## Contexts

### Mus musculus · Telencephalon (neocortex, E15.5; Stereo-seq bin20 ≈ 14 µm)
- **Spatial** (`SPOTlight` deconvolution onto neocortical scRNA reference, bin20): `VZ/SVZ` = radial glia + intermediate progenitors; `IZ` = **immature neurons**; then the CP splits by subtype[r1]
- **CThPN (corticothalamic projection neuron)**: occupies the **inner CP**, immediately adjacent to the IZ immature-neuron zone[r1]
- **SCPN (subcerebral projection neuron)**: **predominantly outer CP**[r1]
- **UL.CPN (upper-layer / intratelencephalic upper CPN)**: **enriched in the rostral CP cluster**[r1]
- **DL.CPN (deep-layer CPN)**: **distributed evenly** across the CP (no laminar bias)[r1]
- **Laminar zones of the E15.5 pallium** (`spatially-constrained Leiden`, spatial kNN=8 ∪ expression kNN=30): DPall (dorsal pallium) partitioned into `VZ → SVZ → IZ → cortical plate (CP) → marginal zone (MarZ)`; MPall = hippocampal allocortex; VPall = ventral pallium[r1] (see [[mosta_mouse_organogenesis_stereoseq_chen2022]])
- **Subpallial negative control**: subpallium is `Dlx5+ Gad2+` (interneuron production) and does **not** deconvolve as CPN; the pallial CPN gate is `-Dlx2` and `-Nkx2-1` (MGE/POA subpallial marker)[r1] — see [[radial_vs_tangential_migration_dual_flow_dynamo]]
- **Temporal emergence rule** (across E12.5 → E15.5, bin50/bin20): CPN appear **early (E12.5)** and then **concentrate at the IZ**; **SCPN** appear at **E12.5** and then occupy the **upper CP**; **CThPN appear later** and settle in the **inner CP**[r1]
- **Rostral→caudal differentiation gradient**: CP differentiation is graded along the rostral→caudal axis with a graded **Nrg3** morphogen gradient plus graded axonogenesis / neuron-projection genes — see [[rostral_caudal_cortical_plate_nrg3_axonogenesis_gradient]]; this gradient is the likely driver of the **rostral enrichment of UL.CPN**[r1]
- **Lineage anchor**: the `Emx1 → Eomes → Tbr1 → Satb2` ordered program of [[cortical_excitatory_pseudolineage]] provides the **temporal** axis; this page supplies the orthogonal **laminar/positional** axis[r1]

## Distinguishing

- **vs [[cortical_excitatory_pseudolineage]]**: this page is a **positional read-out** (where a subtype sits within the CP at one stage), not a new temporal cascade. The pseudolineage supplies `Emx1 → Eomes → Tbr1 → Satb2`; this page supplies inner-CP / outer-CP / rostral-CP / even placement[r1].
- **vs [[cortical_excitatory_l56_cf]] / [[cortical_excitatory_l56_cc]]**: those pages are **layer-resolved adult/naming-scheme** identities for the deep (L5/6, corticofugal `Fezf2/Bcl11b+`) and callosal/corticocortical (`Satb2+`) projection classes. Their mapping to the E15.5 SPOTlight subtypes (`CThPN`, `SCPN`, `UL.CPN`, `DL.CPN`) is a **cross-study correspondence (inference)** and must not be treated as a one-to-one identity match — the reference scRNA atlas and the deconvolution labels come from different studies and different developmental stages[r1].
- **vs [[radial_glia_neurogenic]]**: VZ/SVZ deconvolve as radial glia + intermediate progenitors; the CPN subtypes are the post-mitotic, CP-resident products[r1].
- **vs [[ganglionic_eminence_interneuron]] (tangential flow)**: CPN enter the cortex by **radial** migration (VZ/SVZ → CP → MZ; regulators `Sox2`, `Pax6` early, `Satb2` for projection-neuron maturation), while interneurons enter **tangentially** from the MGE/SVZ/IZ (regulators `Epha3`, `Epha4`, `Epha5`); the MGE/POA source is `Nkx2-1+ Lhx6/8+` and its CP product is `Dlx5+ Gad2+`[r1] — see [[radial_vs_tangential_migration_dual_flow_dynamo]]
- **vs all CPN subtypes (marker-level)**: the four CPN subtypes of this page are distinguished **positionally** (inner CP / outer CP / rostral CP / even), not by a reported per-subtype transcript marker panel; the shared projection-neuron gate is `Eomes`(early) `Tbr1` `Bcl11b` `Fezf2` `Satb2`, with `-Dlx2`, `-Dlx5`, `-Gad2`, `-Nkx2-1` excluding the subpallial/MGE-derived compartment[r1]

## Annotation Pitfalls

- **Deconvolution ≠ spatial measurement of a cell**: SPOTlight assigns **subtype proportion at the bin**, and bin20 (≈14 µm) is still **multi-cell**. A CPN subtype call is a **domain-level** statement; a single bin may contain several CPN subtypes plus interneurons. See [[stereoseq_binning_resolution_sensitivity_tradeoff]].
- **`inner CP` vs `outer CP` at bin20 is only ~10–20 µm apart.** The laminar axis here is recovered at the resolution limit of the assay; do not read a two-bin separation as a hard lamina boundary[r1].
- **Reference-dependent labels**: `CThPN / SCPN / UL.CPN / DL.CPN` are the **Di Bella et al. scRNA reference cluster names** — their definitions are imported wholesale from the reference (a different dataset and stage), so the same labels will not be interchangeable with other studies' CPN taxonomies[r1].
- **No absolute numbers**: the paper reports qualitative placement (inner CP / outer CP / rostral enrichment / even distribution) — it does **not** report a subtype-per-lamina proportion or a columnar density. Do not convert these to fractions.
- **`UL.CPN` rostral enrichment is confounded with the rostral→caudal CD differentiation gradient**: a rostral CP bin is also developmentally **more advanced** (graded axonogenesis genes + `Nrg3`)[r1], so "rostral" is not an axis-independent positional descriptor.
- **Temporal rules come from different resolutions**: the E12.5 timepoint is bin50 (≈36 µm, whole-embryo) whereas the E15.5 subtype map is bin20 — the "appears at E12.5" statements are **domain-level detections** at coarse resolution[r1].
- **Two sections per stage (sagittal)**: rostro-caudal and mediolateral sampling is limited; a subtype reported as "evenly distributed" (`DL.CPN`) is even **within the sampled sagittal section**, not in a 3D model[r1].

## References

- [r1] Chen, A., Liao, S., Cheng, M., Ma, K., Wu, L., Lai, Y., ... & Wang, J. (2022). Spatiotemporal transcriptomic atlas of mouse organogenesis using DNA nanoball-patterned arrays. Cell, 185(10), 1777-1792. 10.1016/j.cell.2022.04.003 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **Assay stack**: Stereo-seq (see [[stereoseq_dna_nanoball_spatial]]) → spatially-constrained Leiden clustering (see [[spatially_constrained_leiden_stereoseq_clustering]]) → SPOTlight mapping onto a Di Bella et al. neocortical scRNA reference; bin20 = ≈14 µm.
- **Anatomical hierarchy**: DPall is split `VZ → SVZ → IZ → CP → MarZ` at E15.5; the CP contains all four CPN subtypes plus interneurons arriving from the MGE (interneurons enter CP at E13.5 and expand at E15.5–E16.5)[r1].
- **Granularity**: recorded as `cell_type` for the **laminar-position** read-out; `cl_id = CL:0002609` (cortical projection neuron) is borrowed strictly as an ontology anchor and does not assert molecular equivalence to the adult cortical projection neuron classes.
- **Coverage gap**: upper-layer maturation markers (`Cux2`, `Bcl6`, `Lhx2`, `E2f` family) rise from E13.5+ in the pallial **marginal zone** — i.e. the MZ route is reported separately from the CP placement map[r1].
- 待补：与 [[cortical_excitatory_l56_cf]] / [[cortical_excitatory_l56_cc]] 的定量对应（需同一坐标系共嵌入）；E15.5 各 CPN 亚型的原位定量比例。