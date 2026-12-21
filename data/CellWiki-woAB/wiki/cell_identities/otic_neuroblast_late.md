---
id: otic_neuroblast_late
type: cell_identity
granularity: cell_state
title: Late Migrating Otic Neuroblast (Neurod1+ Isl1+, B3)
aliases: [B3, bicluster B3, late otic neuroblast, migrating otic neuroblast, Neurod1+ Isl1+ neuroblast, otic neuroblast C3]
cl_id: CL:0000151
parent: neuron
confused_with: [otic_neuroblast_early, otocyst_cell, otic_dorsal_b4]
core_signature:
  rna:
    pos: [Neurod1, Isl1, Eya2, Neurog2, Fzd10, Jag2]
    neg: [Oc90, Gata2, Lfng]
---

# Late Migrating Otic Neuroblast (Neurod1+ Isl1+, B3)

> Alias resolution note: this page aggregates the E10.5 `Pax2-Cre`-sorted bicluster **B3** (`Neurod1+ Isl1+`)[r1] with the later undifferentiated cochleovestibular ganglion (CVG) clusters **E11.5-5-1** (248 cells) and **E13.5-3-2** (238 cells) from the multi-age atlas[r3]. All three share `Neurod1+ Insm1+ Neurog1+` identity; the Sun 2022 clusters additionally resolve **`Sox2+` / `Myt1−`** undifferentiated status and high proliferation.

> The maturing, migrating wave of otic neuroblasts: `Neurod1+ Isl1+ Eya2+ Neurog2+ Fzd10+ Jag2+`, with `Isl1` **20-fold higher** than in early neuroblasts and a progressive loss of Shh/Wnt/Fgf/Notch competence. Network community **C3**; precursor of cochleo-vestibular ganglion neurons.

## Contexts

### Mus musculus · Otocyst (E10.5, migrating neuroblast zone)
- **RNA** (single-cell high-throughput qRT-PCR; see [[scrna_high_throughput_qrtpcr]]): +Neurod1[r1], +Isl1[r1] (20-fold vs C1), +Eya2[r1], +Neurog2[r1], +Fzd10[r1], +Jag2[r1], lo:Neurog1 (50.0% positive vs 93.3% in C1)[r1], -Oc90 (virtually mutually exclusive with Neurod1)[r1], -Gata2 (mutually exclusive with Neurod1)[r1]
- **Biclustering**: bicluster **B3**, 65 cells, nested inside major bicluster **A1 (110 neuroblasts)** — see [[biclustering_bipartite_spectral]][r1]
- **Maturation position**: extreme late end of the 1D `PC1` vector; pure-late coexpression community **C3** (C1 → C2 → C3) — see [[neuroblast_maturation_competence_shutoff]][r1]
- **Competence shutoff** (the defining feature of this state): declining Shh transduction (`Smo`, `Ptc2`, `Gli3` fall — no otic `Shh` ligand is expressed), declining Wnt responsiveness (`Frizzled` family and `Axin2` fall — no otic Wnt ligands), declining Notch components (`Dll1`, `Jag1`, `Notch2`, `Hes1`, `Hes5`, `Hey2` down; `Jag2`/`Hey1` rise slightly late), and Fgf shunt to full shutoff (`Spry2` up, `Fgfr1` down)[r1]
- **Tgfβ axis**: `Noggin` collapses early→late, `Acvr2b` falls, `Bmpr2` rises[r1]
- **Prosensory markers lost**: `Lfng` is the fastest-decaying prosensory gene, followed by `Jag1` and `Sox2`[r1]
- **Neurotrophins**: `Ntf3`/`Bdnf` are lost late[r1]
- **Sub-structure**: contains a small `Isl1+`/`Neurod1-`, `Eya2+`/`Neurod1-` subpopulation; a `Foxg1`/`Jag2` split hints at an early vestibular vs spiral ganglion divergence — **explicitly flagged speculative by the authors**[r1]
- **Lineage**: receives the transitional community C2 from [[otic_neuroblast_early]]; output is cochleo-vestibular ganglion neurons (delamination `E9.5–E11`)[r1]

### Mus musculus · Inner ear (E11.5 + E13.5, undifferentiated CVG; Foxg1Cre-Ai9, 10x 3′ scRNA-seq)
- **RNA** (`10x 3′ scRNA-seq` E11.5-5-1; see [[mouse_otic_neuronal_lineage_sun2022]]): +Neurod1[r3], +Insm1[r3], +Sox2[r3], +Neurog1[r3], +Fgf10[r3], -Myt1[r3] (the `Myt1−` / `Sox2+` combination is what marks this cluster as *undifferentiated*)[r3]
- **RNA** (`10x 3′ scRNA-seq` E13.5-3-2, 238 cells): +Neurog1-high, **predominantly SGN progenitors**[r3]; part of the CVG cluster E13.5-3 (1,310 cells; `Insm1+ Myt1+ Fgf10+ Epcam−`) which also contains differentiating SGNs and both VGN subtypes[r3]
- **Proliferative state** (defining DEGs of undifferentiated CVG vs differentiating SGN at E13.5): +Mki67[r3], +Top2a[r3], +Pclaf[r3], +Birc5[r3], +Ube2c[r3], +Cenpf[r3], +Cenpa[r3], +Hmgb2[r3], +Mdk[r3], +Ccnd1[r3]
- **Exit cue**: `Myt1` **upregulation marks exit from this state**; `Insm1`/`Neurod1` downregulation appears to be a *prerequisite* for `Myt1` — see [[otic_neuroblast_maturation_cascade]][r3]
- **Temporal ordering** (pseudotime, VGN and SGN lineages analysed separately): E13.5 undifferentiated CVG cells are **"younger" than E11.5 differentiating SGNs** — i.e. undifferentiated CVG is produced concurrently with, and later than, early differentiating neurons of an earlier age[r3]. This is the basis of [[otic_concurrent_neurogenesis_differentiation_mode]]
- **Not a static pool**: the atlas reports 12 → 12 → 10 main clusters across E9.5/E11.5/E13.5 and pan-CVG markers `Insm1`, `Neurod1`, `Neurog1`, `Sox2`, `Myt1`, `Shox2`, `Casz1`, `Fgf10` in both lineages[r3]
- **Neighbours in the same compartment**: E11.5-5-2 [[otic_vestibular_ganglion_neuron]] (162), E11.5-5-3 [[otic_geniculate_ganglion_neuron]] (125), E11.5-5-4 [[otic_spiral_ganglion_neuron]] (83), E11.5-5-5 mesenchyme (27, `Prrx1+`)[r3]

## Distinguishing

- **vs [[otic_neuroblast_early]]**: B1 is `+Neurog1` (93.3% positive) with high `Fgf3/Fgf8/Fgf10/Hes5/Notch1/Six1/Acvr2a` and low `Isl1`; the present state is `Neurog1-lo`, `Isl1-hi`, `Jag2+`[r1].
- **vs [[otocyst_cell]]**: `Neurod1` is virtually mutually exclusive with the dorsal otic-identity gene `Oc90`, and B3 sits in bicluster A1 (neuroblasts) rather than A2 (otocyst)[r1].
- **vs [[otic_dorsal_b4]]**: dorsal otocyst cells are `+Gata2`; `Gata2` is mutually exclusive with `Neurod1`[r1].
- **vs [[otic_neuroblast_early]] competence**: the previously "responsive" state shows `Smo`/`Ptc2`/`Gli3`, `Frizzled`/`Axin2`, `Notch2`/`Hes1`/`Hes5` and `Fgfr1` high — all of which are lost here[r1].
- **Internal caution**: the `Isl1+`/`Neurod1-` and `Eya2+`/`Neurod1-` B3 subpopulations show that `Neurod1` alone does not define the late state at single-cell resolution[r1].
- **vs [[otic_vestibular_ganglion_neuron]]**: VGN (E11.5-5-2) is `Tlx3+ Myt1+ Sox2− Phox2b−`; the present state keeps `Sox2+` and is `Myt1−`[r3].
- **vs [[otic_spiral_ganglion_neuron]]**: SGN (E11.5-5-4) is `Epha5+ Myt1+ Sox2−`, and differentiating SGNs at E13.5-3-1 add `Shh+ Insm1`-high; the present state is `Epha5− Shh− Myt1−` and proliferation-high[r3].
- **vs [[otic_geniculate_ganglion_neuron]]**: GG is `Phox2b+ Tlx3+ Myt1+`; `Phox2b` and `Myt1` both separate it from undifferentiated CVG[r3].
- **vs [[otic_neuroblast_early]] (Sun 2022 framing)**: the E9.5 committed-CVG pole is `Insm1+ Shox2+` with residual `Epcam` and no `Myt1`; here `Epcam` is fully lost (`Epcam−` in the whole E13.5-3 CVG cluster)[r3].
- **vs [[otic_inner_ear_glia]]**: glia are `Sox10+`/`Mpz+`/`Plp1+`, NCC-derived and `Tdtomato− Myt1− Shox2−` — i.e. they share `Sox2`-independent markers with neither this state nor the Foxg1 lineage[r3].

## Annotation Pitfalls

- **Competence shutoff ≠ death or dedifferentiation**: the falling `Smo`/`Ptc2`/`Gli3` and `Frizzled`/`Axin2` signal is *permissive loss of responsiveness*, consistent with the `Shh-/-` inner-ear phenotype; it does not imply the neuroblast has lost identity[r1].
- **`Shh` and Wnt ligands are simply not transcribed in the otocyst**: no otic `Shh` ligand and no otic Wnt ligands are detected, so the "shutoff" is read purely from *receptor/effector* decline — a one-sided readout[r1].
- **PC1 is not pure time**: the authors caution that PC1 mixes temporal progression with possible vestibular vs spiral ganglion lineage divergence; the `Foxg1`/`Jag2` split is a hypothesis, not a result[r1].
- **Mutual exclusivity is inflated**: `Neurod1` vs `Oc90` and `Gata2` vs `Neurod1` exclusivity comes from Pearson correlations with undetected transcripts floored to zero, which inflates co-absence[r1].
- **Terminal identity not resolved**: cochleo-vestibular ganglion neurons are inferred as the downstream target; no ganglion neurons were profiled, and the E12 vestibular/spiral ganglion split lies outside this dataset (compare with the E12 landmark noted in [[mouse_e10_5_otocyst_development]])[r1].
- **This caveat is now resolved**: the Sun 2022 atlas profiles both ganglion lineages and assigns VGN and SGN identities at E11.5/E13.5 — see [[otic_vestibular_ganglion_neuron]] and [[otic_spiral_ganglion_neuron]][r3].
- **`Myt1−` is a state, not a lineage**: `Myt1` is absent at E9.5 and first detected at E10.5, then permanently maintained in adult `Map2+` VGNs/SGNs; do not treat `Myt1−` cells as a separate lineage[r3].
- **`Shox2` is pan-CVG, not SGN-specific**: `Shox2` marks both lineages from delamination and is higher in SGNs than VGNs, decreasing slightly in VGNs between E11.5 and E13.5[r3].
- **Pseudotime is per lineage**: VGN and SGN trajectories were computed **separately**, so cross-lineage pseudotime comparisons (e.g. "E13.5 undiff-CVG younger than E11.5 SGN") should be read as an ordering of states, not a shared clock[r3].
- **Excluded contaminant**: `Trp63+` epidermal cells in the microdissection are not inner ear and must be removed before calling proliferation or CVG markers[r3].

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Regev, A., & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. 10.1016/j.cell.2014.03.036 | year: 2014 | if: 45.5 | weight: 39.5
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20
- [r3] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 38(12), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000151` under `parent: neuron`; this is a `cell_state`, not a separate CL type[r2].
- **Pair page**: [[otic_neuroblast_early]] and this page are the two poles of a single maturation axis; see [[neuroblast_maturation_competence_shutoff]] for the program-level description.
- **Framework**: [[mouse_e10_5_otocyst_development]] · [[scrna_high_throughput_qrtpcr]] · [[biclustering_bipartite_spectral]].