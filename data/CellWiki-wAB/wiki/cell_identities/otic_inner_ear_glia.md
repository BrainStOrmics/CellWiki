---
id: otic_inner_ear_glia
type: cell_identity
granularity: cell_type
title: Inner-Ear Glia (NCC-Derived; Sox10+ Mpz+ Plp1+)
aliases: [inner ear glia, otic glia, cochleovestibular glia, E11.5-3, E13.5-4, Sox10+ otic glia]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [otic_neuroblast_late, otic_vestibular_ganglion_neuron, otic_spiral_ganglion_neuron, schwann_cell]
core_signature:
  rna:
    pos: [Sox10, Mpz, Plp1, Pax3]
    neg: [Myt1, Shox2, Insm1, Neurod1]
---

# Inner-Ear Glia (NCC-Derived; Sox10+ Mpz+ Plp1+)

> The non-neuronal support glia of the inner ear: `Sox10+ Pax3+` early, `Mpz+ Plp1+` myelinating-stage by E13.5. **Neural-crest-derived, not CVG-derived** — `Sox10+/Pax3+` cells are `TdTomato− Myt1− Shox2−` in the Foxg1Cre-Ai9 fate-labeling background, keeping them cleanly separate from the Foxg1-lineage otic neurons.

## Contexts

### Mus musculus · Otic Region (E11.5, NCC-glia cluster)
- **RNA** (`10x 3' scRNA-seq`, Foxg1Cre-Ai9): cluster **E11.5-3** (946 cells), +Sox10[r1]
- **Lineage separation**: these cells are **`Tdtomato−`** in the `Foxg1-IRES-Cre/+; Rosa26-Ai9/+` background, i.e. outside the Foxg1 otic-epithelium lineage that labels the CVG — establishment of the glia-vs-neuroblast boundary by genetic fate mapping[r1]
- **Neural crest provenance**: +Pax3[r1] (premigratory/migratory NCC marker; NCC-derived mesenchyme in the same dataset is `Twist1+ Prrx1+ Prrx2+`)[r1]
- **Neuronal exclusion**: -Myt1[r1], -Shox2[r1], -Insm1[r1], -Neurod1[r1] — the pan-CVG and neurogenic marker set is absent[r1]

### Mus musculus · Otic Region (E13.5, myelinating-glia cluster)
- **RNA** (`10x 3' scRNA-seq`): cluster **E13.5-4** (640 cells), +Mpz[r1], +Plp1[r1], +Sox10[r1]
- **Maturation shift**: the glia transition from an early `Sox10+` state (E11.5) to a myelination-program state (`Mpz+ Plp1+`, E13.5)[r1]
- **Ongoing neuronal exclusion**: still `Myt1−` and `Tdtomato−`, so glial maturation does not blur the CVG boundary[r1]

## Distinguishing

- **vs [[otic_neuroblast_late]] and differentiating [[otic_spiral_ganglion_neuron]] / [[otic_vestibular_ganglion_neuron]]**: neurons are `Myt1+ Tuj1+` and `Sox10−`; `Myt1+/Tuj1+` cells were shown to be `Sox2−` as well, so `Myt1`-positive profiles exclude glia[r1]. Glia are `Sox10+ Mpz+ Plp1+ Myt1−`.
- **vs [[otic_geniculate_ganglion_neuron]]**: geniculate neurons sit in the shared CVG/GG cluster as `Phox2b+ Tlx3+ Myt1+`; glia carry none of these and are `Phox2b−`[r1].
- **vs NCC-derived mesenchyme**: mesenchyme within the E11.5-5 CVG cluster is `Prrx1+` (subcluster E11.5-5-5, 27 cells) and lacks both `Sox10` and `Mpz/Plp1`[r1].
- **vs [[schwann_cell]] (parent gate)**: the pan-peripheral-glia program (`SOX10/MPZ/PLP1`) is shared; the inner-ear instance is defined here by its anatomical site (the otic CVG compartment) and its `Pax3+` NCC provenance established alongside the CVG in the same fate-mapping experiment[r1].

## Annotation Pitfalls

- **"Otic glia" are NOT otic-vesicle-derived**: the obvious mis-read is to fold `Sox10+` cells into the otocyst/CVG lineage because they co-cluster geographically in the otic microdissection. Fate mapping refutes this: `Sox10+/Pax3+` cells are `Tdtomato−` and `Myt1−`, while the CVG lineage is `Tdtomato+`[r1]. Treat any `Tdtomato+ Sox10+` cell as a doublet/ambient-RNA suspicion.
- **`Sox10` is not glia-exclusive in this dataset**: `Sox10` also appears broadly in the otic-epithelium gradient (B5) of the E10.5 otocyst work, so a single `Sox10+` call does not establish glial identity — require `Pax3` in the early window and `Mpz/Plp1` in the later window[r1].
- **Cluster numbering is age-specific**: "E11.5-3" and "E13.5-4" are independent cluster IDs from two separate 10x runs with different cluster counts (12 vs 10 main clusters); they are not positions in one shared clustering[r1].
- **Myelination markers arrive late**: `Mpz`/`Plp1` are absent-to-low at E11.5 — absence of `Mpz` in an early `Sox10+` cell is expected, not evidence against glial identity[r1].
- **Small-sample CVG caveat does not apply here, but detection does**: the CVG-side claims of this study rest on as few as 10 E9.5 cells; the glial clusters are comparatively large (946 / 640), yet marker-based gating still depends on 10x 3' dropout for `Mpz`/`Plp1`[r1].

## References

- [r1] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 43(11), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0002573` (Schwann cell / peripheral glia), `parent: schwann_cell` — the inner-ear glia are treated as a tissue-specific instance of the peripheral glial lineage rather than a distinct CL type[r2].
- **Lineage-separation feature page**: the NCC-derived `Sox10+` vs CVG-derived `Tdtomato+` distinction is the headline result of the fate-mapping arm of this study; see the otic glial lineage-separation feature and [[otic_neuroblast_maturation_cascade]] for the contrasting neuronal program.
- **Neighbours in the same microdissection**: [[otic_neuroblast_late]], [[otic_spiral_ganglion_neuron]], [[otic_vestibular_ganglion_neuron]], [[otic_geniculate_ganglion_neuron]], and `Twist1+ Prrx1+ Prrx2+` NCC mesenchyme.
- **Context page**: [[mouse_otic_neuronal_lineage_sun2022]].
- **Scope limit**: glial states are captured at E11.5 and E13.5 only; later myelinating/Schwann maturation and adult inner-ear glia are outside this dataset[r1].