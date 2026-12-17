---
id: otic_spiral_ganglion_neuron
type: cell_identity
granularity: cell_type
title: Spiral Ganglion Neuron (SGN; Epha5+ Myt1+ Shox2-high Casz1+ Tlx3− Sall3−)
aliases: [SGN, spiral ganglion neuron, cochlear ganglion neuron, E11.5-5-4, E13.5-3-1, differentiating SGN]
cl_id: CL:0000101
parent: otic_neuroblast_late
confused_with: [otic_vestibular_ganglion_neuron, otic_geniculate_ganglion_neuron, otic_neuroblast_late]
core_signature:
  rna:
    pos: [Epha5, Myt1, Shox2, Casz1, Meis2, Shh, Igfbp1, Spp1]
    neg: [Tlx3, Sall3, Phox2b, Tlx2]
---

# Spiral Ganglion Neuron (SGN; Epha5+ Myt1+ Shox2-high Casz1+ Tlx3− Sall3−)

> The cochlear branch of the cochleovestibular ganglion (CVG): `Epha5+ Myt1+ Shox2-hi Casz1+ Insm1+`, with `Tlx3− Sall3− Phox2b− Tlx2−` excluding the vestibular, geniculate and placodal neighbours. Derives from `Neurog1+` otocyst progenitors that commit through `Insm1+ Shox2+` [[otic_neuroblast_early]] and pass through the undifferentiated [[otic_neuroblast_late]] pool.

## Contexts

### Mus musculus · Otic Region (E11.5, CVG/GG cluster)
- **RNA** (`10x 3' scRNA-seq`, Foxg1Cre-Ai9 fate labeling): cluster **E11.5-5-4** (83 cells)[r1], +Epha5[r1], +Myt1[r1], +Shox2[r1], +Casz1[r1], +Meis2[r1], +Insm1[r1], +Neurod1[r1], +Fgf10[r1], lo:Sox2[r1], -Tlx3[r1], -Phox2b[r1]
- **DEG axis**: emerging SGNs enriched for `Epha5` and `Meis2` among 54 SGN-enriched genes (vs 135 VGN-enriched at the same time point)[r1]
- **Onecut2 protein**: low/absent in emerging SGNs and in undifferentiated CVG, in contrast to the high `Onecut2` of emerging VGNs[r1]
- **Provenance**: `Ngn1-CreER+` fate mapping shows the shared `Neurog1+` progenitor pool can yield either VGNs or SGNs[r1]

### Mus musculus · Otic Region (E13.5, CVG cluster)
- **RNA** (`10x 3' scRNA-seq`): cluster **E13.5-3-1**, 570 cells, "differentiating SGNs", `Insm1`-high[r1]
- **Transient cochlear marker**: +Shh[r1] at E13.5 — a stage-restricted discriminator from VGNs, which do not express it[r1]
- **SGN-vs-undifferentiated-CVG DEGs**: +Epha5[r1], +Igfbp1[r1], +Spp1[r1], +Rgs4[r1], +Alcam[r1], +Casp3[r1], +Chrdl1[r1], +Thsd7a[r1], +Ntng1[r1], +Adarb2[r1], +Nhlh1[r1], +Nell2[r1], +Myo6[r1], +Sncg[r1]
- **Subtype status**: **no SGN subtype is detectable at E13.5**[r1] — the `Lypd1` that marks an adult SGN subtype is switched on in only a small fraction of E13.5 SGNs, so the four adult SGN subtypes must emerge shortly after E13.5[r1]
- **Pseudotime**: E11.5 differentiating SGNs are *older* than E13.5 undifferentiated CVG cells, i.e. SGN differentiation begins while the progenitor pool is still being produced (see [[otic_concurrent_neurogenesis_differentiation_mode]])[r1]
- **Permanent markers**: `Myt1`, `Casz1` and `Shox2` persist into adult SGNs (P30–P42); `Shox2` is higher in SGNs than in VGNs and does not decline between E11.5 and E13.5 (unlike in VGNs)[r1]

## Distinguishing

- **vs [[otic_vestibular_ganglion_neuron]]** (the central axis): `+Epha5`, `+Shh` (transient, E13.5), `+Meis2` (E11.5), `-Tlx3`, `-Sall3`, `-Pvalb`, and `hi:Shox2` (SGN) vs `lo:Shox2` (VGN). VGN instead carries `Tlx3`, `Onecut1/Onecut2`, and later `Sall3` (VGN-1) or `Gata3` (VGN-2)[r1]. See [[otic_vgn_sgn_specification_marker_axis]].
- **vs [[otic_geniculate_ganglion_neuron]]**: geniculate neurons are `+Phox2b/+Phox2a/+Tlx2/+Neurog2(Ngn2)`; SGNs are negative for all four[r1].
- **vs [[otic_neuroblast_late]]** (undifferentiated CVG): the CVG is `Neurog1`-high with the proliferation module (`Mki67`, `Top2a`, `Pclaf`, `Birc5`, `Ube2c`, `Cenpf`, `Cenpa`, `Hmgb2`, `Mdk`, `Ccnd1`); SGNs are `Myt1+`, `Insm1`-high, proliferation-low, and `Epha5+`[r1].
- **vs glia / mesenchyme inside the CVG cluster**: SGNs are `Myt1+ Tuj1+ Sox2−`, excluding `Sox10+` glia ([[otic_inner_ear_glia]]) and `Prrx1+` mesenchyme (E11.5-5-5)[r1].

## Annotation Pitfalls

- **`Tlx3` is not an SGN marker**: `Tlx3` is the *only* VGN-specific gene with fate-mapping validation, and the authors explicitly flag that assigning progenitors by `Tlx3` alone is a limitation of the E11.5/E13.5 classification[r1]. Absence of `Tlx3` is a necessary but not sufficient SGN call — pair it with `Epha5`.
- **`Shh` is transient and stage-restricted**: it is an E13.5 differentiating-SGN signal only; do not use it as a pan-SGN marker, and do not extrapolate it back to E11.5 (where the SGN signal is `Epha5`/`Meis2`)[r1].
- **SGN "subtypes" at E13.5 are an absence-of-evidence call**: "no subtype detectable" means no transcriptionally separable SGN subcluster emerged in the E13.5 CVG split, not that the sampling proved homogeneity; the four adult SGN subtypes (Petitpré 2018 / Shrestha 2018 / Sun 2018) are reported to be present at birth, so diversification must happen in the window just after E13.5[r1].
- **`Lypd1` is not a reliable E13.5 SGN subtype marker**: it labels a small minority of E13.5 SGNs but is also a `Lypd1+ Meis2+` marker of [[otic_vestibular_ganglion_neuron_2_gata3]], so `Lypd1+` alone cannot discriminate an early SGN subtype from a VGN-2 cell[r1].
- **DEGs are cluster-vs-cluster, not cell-vs-cell**: the `Igfbp1/Spp1/Rgs4/...` list is a differentiating-SGN vs undifferentiated-CVG differential, so several entries (`Casp3`, `Sncg`) reflect maturation stage as much as cochlear lineage[r1].
- **Dissociation loss**: this dataset carries no spatial coordinates, so "spiral" identity is assigned from transcriptional markers (candidate cochlear vs vestibular fate), not from anatomically localized somata[r1].

## References

- [r1] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 43(11), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000101` (cochlear / spiral ganglion neuron), `parent: otic_neuroblast_late` — the SGN is the cochlear terminal identity of the same `Insm1+ Shox2+` CVG lineage that also yields [[otic_vestibular_ganglion_neuron]][r2].
- **The other pole of the axis**: [[otic_vestibular_ganglion_neuron]]; both arise from the shared `Neurog1+` otocyst progenitor pool, and the specification determinant between them remains unestablished — `Tlx3` and `Sall3` are proposed candidates pending loss-of-function testing[r1].
- **Maturation context**: [[otic_neuroblast_maturation_cascade]] (`Insm1/Shox2 → Myt1 → Casz1`, permanent `Shox2`) and [[otic_vgn_subtype_emergence_asynchrony]] (VGN subtypes precede SGN subtypes).
- **Context page**: [[mouse_otic_neuronal_lineage_sun2022]]; glial neighbours are NCC-derived and *not* CVG-derived — see [[otic_inner_ear_glia]].
- **Scope limit**: cluster identities (`E11.5-5-4`, `E13.5-3-1`) and subtype claims apply strictly to E11.5–E13.5; adult SGN subtypes are inferred from post-E13.5 diversification, not directly profiled here[r1].