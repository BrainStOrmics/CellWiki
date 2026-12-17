---
id: otic_geniculate_ganglion_neuron
type: cell_identity
granularity: cell_type
title: Geniculate Ganglion Neuron (Tlx2+ Neurog2+ Phox2a+ Phox2b+ Neurod1+ Myt1+)
aliases: [GG neuron, geniculate ganglion neuron, geniculate ganglion, E9.5-8, E11.5-5-3, Tlx2+ Phox2b+ otic neuron]
cl_id: CL:0000100
parent: neuron
confused_with: [otic_vestibular_ganglion_neuron, otic_spiral_ganglion_neuron, otic_neuroblast_early, otic_neuroblast_late]
core_signature:
  rna:
    pos: [Tlx2, Neurog2, Phox2a, Phox2b, Neurod1, Myt1]
    neg: [Tlx3, Epha5, Sall3, Gata3]
---

# Geniculate Ganglion Neuron (Tlx2+ Neurog2+ Phox2a+ Phox2b+ Neurod1+ Myt1+)

> The placode-derived facial-branch sensory neuron that shares the otic microdissection with the cochleovestibular ganglion (CVG). Core gate: `Tlx2+ Neurog2(Ngn2)+ Phox2a+ Phox2b+ Neurod1+ Myt1+`, and **negative for the CVG-subtype discriminators** `Tlx3`, `Epha5`, `Sall3`, `Gata3`. Transcriptionally overlapping with CVG at early ages, so it must be excluded — not merged — when annotating the otic neuronal lineage.

## Contexts

### Mus musculus · Otic Region (E9.5)
- **RNA** (`10x 3' scRNA-seq`, Foxg1Cre-Ai9): cluster **E9.5-8** (269 cells)[r1], +Tlx2[r1], +Neurog2 (Ngn2)[r1], +Phox2a[r1], +Phox2b[r1], +Neurod1[r1]
- **Provenance**: **placode-derived** (epibranchial placode programme, in the same microdissection where `Ripply3+ Six1+` marks epibranchial placode/pharyngeal arch tissue)[r1]
- **Early overlap**: at E9.5 the geniculate population is already transcriptionally distinct from the 10-cell committed-CVG cluster (`Insm1+ Neurog1+ Neurod1+`), but shares `Neurod1` with it[r1]

### Mus musculus · Otic Region (E11.5, shared CVG/GG cluster)
- **RNA** (`10x 3' scRNA-seq`): subcluster **E11.5-5-3** (125 cells) inside the 645-cell E11.5-5 CVG/GG compartment[r1]
- **Overlapping signature**: `Phox2b+`[r1], `Tlx3+`[r1], `Myt1+`[r1] — i.e. the geniculate neurons **occupy the same transcription space as emerging VGNs**, so this subcluster cannot be called on `Tlx3`/`Myt1` alone
- **Discriminators from CVG**: `Phox2b`, `Phox2a`, `Tlx2`, `Neurog2(Ngn2)`[r1]
- **Neighbours in the E11.5-5 split**: E11.5-5-1 undifferentiated CVG (248), E11.5-5-2 VGN (162), E11.5-5-4 SGN (83), E11.5-5-5 mesenchyme (27, `Prrx1+`)[r1]

## Distinguishing

- **vs [[otic_vestibular_ganglion_neuron]]**: both can be `Tlx3+ Myt1+`, but VGNs are `Phox2b−` and `Phox2a−`, and are `Tlx2− Neurog2−`; the VGN is additionally `Sox2−` and carries the `Onecut1/Onecut2` enrichment at E11.5[r1]. The cleanest split is `Phox2b/Phox2a/Tlx2` positive (GG) vs negative (VGN).
- **vs [[otic_spiral_ganglion_neuron]]**: SGNs are `Epha5+`, `Shh+` (E13.5) and `Phox2b− Phox2a− Tlx2−`; the geniculate neuron is `Epha5−`[r1].
- **vs [[otic_neuroblast_early]] / [[otic_neuroblast_late]]**: committed and undifferentiated CVG are `Insm1+` and lack `Phox2a/Phox2b/Tlx2`; `Myt1` appears in both the geniculate neurons and differentiating CVG, so `Myt1` is **not** a lineage discriminator[r1].
- **vs the `Foxg1`-lineage CVG in general**: the geniculate ganglion is a separate placodal lineage whose cells sit inside the same dissociated cluster; fate-labeling provenance and the `Phox2` code, not cluster position, separate them[r1].

## Annotation Pitfalls

- **Position in the CVG cluster is misleading**: at E11.5 the geniculate neurons are *inside* the CVG/GG cluster (subcluster 5-3) and share `Tlx3` with VGNs. Any pipeline that gates VGNs on `Tlx3+ Myt1+` alone will silently absorb 125 geniculate neurons — a ~44% inflation of the VGN cluster (162 VGN vs 125 GG)[r1].
- **`Tlx3` is a shared VGN/GG marker, not VGN-specific in this dataset**: the authors' claim that `Tlx3` is VGN-specific holds only after `Phox2b`-positive cells are removed; `Tlx3` remains the only fate-mapping-validated VGN marker (via `Tlx3-Cre;Ai9`), and the authors flag `Tlx3`-only progenitor assignment as a limitation[r1].
- **`Myt1` cannot separate lineages**: `Myt1` is a pan-differentiating-CVG marker and also present in geniculate neurons, so `Myt1+` proves "differentiating otic neuron", not "CVG"[r1].
- **`Neurog2` vs `Neurog1` is a real but subtle code**: the geniculate lineage uses `Neurog2 (Ngn2)`, the CVG uses `Neurog1`; in low-depth 10x 3' data these paralogs are easily confused and both are neurogenic — do not treat `Neurog*+` as interchangeable[r1].
- **Small clusters at both ages**: 269 cells at E9.5 and 125 at E11.5 — the geniculate population is small enough that slight clustering re-seedings can move it, and it was not the focus of the study's fate-mapping arm[r1].
- **Dissection contamination boundary**: `Trp63+` epidermal cells are non-inner-ear contaminants and must be excluded; the geniculate ganglion, by contrast, is genuine periotic sensory tissue captured by design[r1].

## References

- [r1] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 43(11), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000100` (sensory neuron of the peripheral nervous system), `parent: neuron` — the geniculate ganglion is **not** a CVG derivative, so its parent is the pan-neuronal gate rather than [[otic_neuroblast_late]][r2].
- **Right-hand neighbour of the specification axis**: [[otic_vgn_sgn_specification_marker_axis]] — the `Phox2a/Phox2b/Tlx2/Neurog2` block is the third, non-CVG arm that any VGN/SGN classifier must discard first.
- **CVG identities in the same dataset**: [[otic_neuroblast_early]], [[otic_neuroblast_late]], [[otic_vestibular_ganglion_neuron]], [[otic_spiral_ganglion_neuron]]; non-neuronal neighbours [[otic_inner_ear_glia]].
- **Context page**: [[mouse_otic_neuronal_lineage_sun2022]].
- **Scope limit**: profiled at E9.5 and E11.5 only; the geniculate ganglion is not followed to its adult target (taste/facial sensory) in this dataset[r1].