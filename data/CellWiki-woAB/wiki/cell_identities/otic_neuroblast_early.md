---
id: otic_neuroblast_early
type: cell_identity
granularity: cell_state
title: Early Delaminating Otic Neuroblast (Neurog1-High, B1)
aliases: [B1, bicluster B1, early otic neuroblast, delaminating otic neuroblast, Neurog1-high otic neuroblast, otic neuroblast C1]
cl_id: CL:0000151
parent: neuron
confused_with: [otic_neuroblast_late, otic_prosensory_precursor, otocyst_cell]
core_signature:
  rna:
    pos: [Neurog1, Fgf3, Fgf8, Fgf10, Hes5, Notch1, Six1, Acvr2a]
    neg: [Neurod1, Oc90, Lfng]
---

# Early Delaminating Otic Neuroblast (Neurog1-High, B1)

> Alias resolution note: this page aggregates two independently derived descriptions of the same committed-CVG pole — the E10.5 `Pax2-Cre`-sorted bicluster **B1** (`Neurog1-hi`)[r1] and the E9.5 cluster **E9.5-12-1** (`Insm1+ Neurog1+ Neurod1+`, delaminating/committed CVG)[r3]. They agree on `Neurog1-hi`, `Fgf10+`, `Six1+` and `Epcam` decline, and differ only in panel/assay coverage (fixed 96-gene qRT-PCR vs whole-transcriptome 10x 3′ scRNA-seq).

> The first, neurogenin-high wave of otic neuroblasts: `Neurog1+ Fgf3/8/10+ Hes5+ Notch1+ Six1+ Acvr2a+`, delaminating from the **ventro-anterior** otocyst margin at E10.5. Network community **C1** (pure early) of the maturation trajectory.

## Contexts

### Mus musculus · Otocyst (E10.5, delaminating neuroblast zone)
- **RNA** (single-cell high-throughput qRT-PCR; see [[scrna_high_throughput_qrtpcr]]): +Neurog1[r1] (93.3% of B1 cells positive), +Fgf3[r1], +Fgf8[r1], +Fgf10[r1], +Hes5[r1], +Notch1[r1], +Six1[r1], +Acvr2a[r1], lo:Oc90[r1], lo:Lfng[r1]
- **Biclustering**: bicluster **B1**, 50 cells, nested inside major bicluster **A1 (110 neuroblasts)** — see [[biclustering_bipartite_spectral]][r1]
- **Isolation**: `mEGFP(+)/mTomato(-)` cells FACS-sorted from the otocyst **plus the adjacent delaminating neuroblast zone** of *Pax2-Cre/+;Gt(ROSA)26Sor(mtdTomato,mEGFP)* embryos[r1]
- **Maturation position**: extreme early end of the 1D `PC1` maturation vector (PC1 = 22.28% of variance; PC1+PC2 = 35.12%); pure-early coexpression community **C1** — see [[neuroblast_maturation_competence_shutoff]][r1]
- **Competence state**: still fully competent for Shh transduction (`Smo`/`Ptc2`/`Gli3` high), Wnt responsiveness (`Frizzled` genes + `Axin2` high), Notch (`Dll1`/`Jag1`/`Notch2`/`Hes1`/`Hes5`/`Hey2` high) and Fgf signaling (ligand-high / antagonist-low) — all of which are progressively shut off in [[otic_neuroblast_late]][r1]
- **Trophic/neurotrophin**: +Ntf3[r1], +Bdnf[r1] (both lost late)[r1]
- **Spatial** (computational 3D sphere projection; no native coordinates): maps to the ventro-anterior otocyst margin, where `Fgf3`/`Fgf10` producers reside — see [[otic_octant_spatial_signaling_map]][r1]
- **Spatial (ventral axis)**: ventral otocyst cells co-express `Ntf3`/`Neurog1`/`Neurod1`, read by the authors as putative not-yet-transitioned cells[r1]
- **Lineage**: derives from the [[otocyst_cell]] epithelium; transitions through the transitional community C2 into [[otic_neuroblast_late]] (B3)[r1]

### Mus musculus · Inner ear (E9.5, committed CVG; Foxg1Cre-Ai9, 10x 3′ scRNA-seq)
- **RNA** (`10x 3′ scRNA-seq`; see [[mouse_otic_neuronal_lineage_sun2022]]): +Insm1[r3], +Neurog1[r3], +Neurod1[r3], +Shox2[r3] (mirrors `Insm1` at E9.5, marking `Neurog1+` OV cells committing to CVG)[r3], +Fgf10[r3], +Epcam (residual)[r3], -Myt1[r3]
- **Newly identified CVG-enriched genes** (candidate, from the 10-cell cluster): +Gadd45g[r3], +Tmsb4x[r3], +Hes6[r3], +Miat[r3], +Dll1[r3] — all **co-expressed with `Neurod1`** by smFISH (see [[smfish]])[r3]
- **Cluster**: E9.5-12-1, **10 cells only** (of 9,485 profiled at E9.5)[r3]; `Tbx1`-high OV epithelium (E9.5-12, 106 cells) sits adjacent and its dorsal `Tbx1` domain **suppresses CVG fate** — CVG arises preferentially from the anterior–ventral OV[r3]
- **Commitment logic**: NOT all `Neurog1+` otic cells are undifferentiated [[otic_neuroblast_late]] — `Insm1` in this dataset is restricted to **delaminating CVG**, and `Insm1+` cells give rise exclusively to VGN or SGN[r3]; co-activation of `Insm1` + `Shox2` at E9.5 is the operational definition of commitment[r3]
- **Maturation position**: earliest stage of the sequential activation `Neurog1/Neurod1` (E9.5, OV) → `Insm1`+`Shox2` (committed CVG) → delamination → `Myt1` (absent at E9.5, first detected E10.5) → `Casz1` (slightly later), with progressive `Epcam` loss — see [[otic_neuroblast_maturation_cascade]][r3]
- **Confusable neighbour**: the placode-derived [[otic_geniculate_ganglion_neuron]] (E9.5-8, 269 cells; `Tlx2+ Neurog2+ Phox2a+ Phox2b+ Neurod1+`) overlaps transcriptionally with CVG at E9.5[r3]

## Distinguishing

- **vs [[otic_neuroblast_late]]**: late neuroblasts are `+Neurod1/+Isl1` (`Isl1` 20-fold higher in C3 vs C1), `+Eya2/+Neurog2/+Fzd10/+Jag2`, with `Neurog1` declined ~3-fold (93.3% → 65.9% → 50.0% positive across C1 → C2 → C3)[r1]. The present state is the `Neurog1-hi` / `Isl1-lo` pole.
- **vs [[otic_prosensory_precursor]]**: B2a pre-prosensory cells sit inside the ventro-medial otocyst and have `Neurog1` **downregulated** with Notch prosensory components (`Hey1`/`Hey2`/`Hes1`/`Hes5`/`Dll1`/`Jag1`/`Notch2`); B1 is `Neurog1-hi` and belongs to bicluster A1, not A2[r1].
- **vs [[otocyst_cell]]**: the parent otic epithelium is `+Pax2/+Sox2/+Lfng/+Otol1`; `Lfng` and `Oc90` are low in B1, and B1 has exited onto the neurogenic (A1) side of the A1/A2 partition[r1].
- **vs other neural crest / placode derivatives**: strain provenance is `Pax2-Cre` lineage `mEGFP(+)`, and non-otic tissue was excluded with the `Pax6` negative-control gene[r1].
- **vs [[otic_neuroblast_late]] (Sun 2022 framing)**: E11.5-5-1 / E13.5-3-2 undifferentiated CVG is `Neurod1+ Insm1+ Sox2+ Neurog1+ **Myt1−**`; the present E9.5 state is the same committed pool *before* delamination, still `Insm1+ Shox2+` and still `Epcam`-residual[r3].
- **vs [[otic_epithelium_tbx1_ov]]**: OV epithelium (E9.5-12) is `Tbx1`-high with `Tbx2`, `Fbxo2`, `Foxg1`, `Pax2`, `Sox2`, `Six1`, `Eya1`, `Lmx1a`; CVG commitment requires exit from the `Tbx1` domain and loss of `Epcam`, and is marked by `Insm1`/`Shox2`[r3].
- **vs [[otic_spiral_ganglion_neuron]] / [[otic_vestibular_ganglion_neuron]]**: this page is the *pre-fate* pool; the VGN/SGN axis markers (`Tlx3`, `Epha5`, `Shh`) are absent at this stage — see [[otic_vgn_sgn_specification_marker_axis]][r3].

## Annotation Pitfalls

- **`Neurog1` is a state, not a lineage**: 93.3% of B1 cells are `Neurog1+` but the gene also declines across the trajectory without a lineage change; do not create a separate "Neurog1+ neuroblast type" page distinct from this developmental state[r1].
- **Fixed 96-gene panel**: absence of a gene here means "not on the panel or not detected", not biological absence; the panel was literature-curated for E9.5–E11 otic/neuroblast markers[r1].
- **Delamination timing is a window, not a timestamp**: E9.5–E11 delamination is inferred from a single E10.5 time point; the `C1→C2→C3` ordering is a *pseudotemporal vector computed from expression covariance*, not staged embryos[r1].
- **Zero-floored correlations**: `low Oc90`/`low Lfng` calls come from Pearson correlations on `Log2Ex` values with undetected transcripts floored to zero, which inflates co-absence[r1].
- **PC1 conflates time and lineage**: the authors note PC1 mixes temporal progression with a possible vestibular vs spiral ganglion divergence — do not read PC1 rank as pure maturity[r1].
- **Ten cells at E9.5**: the Sun 2022 committed-CVG cluster (E9.5-12-1) contains **only 10 cells**, so the newly annotated CVG-enriched genes (`Gadd45g`, `Tmsb4x`, `Hes6`, `Miat`, `Dll1`) may miss unique markers and are reported as *candidates*; their key claim (`Neurod1` co-expression) rests on smFISH, not on the 10-cell cluster alone[r3].
- **`Neurog1+` alone is not commitment**: at E9.5 `Neurog1+` also covers OV cells that have not committed; require `Insm1` (restricted to delaminating CVG here) and/or `Shox2` before assigning this page[r3].
- **`Dll1` direction of change**: `Dll1` is cited both as high in early, still-signalling-competent neuroblasts[r1] and as a CVG-*enriched* commitment marker at E9.5[r3]; these are the same transcript read against different reference clusters (whole-neuroblast trajectory vs otic epithelium) — see [[contradictions]] ledger note.
- **`Epcam` residual ≠ epithelium**: residual `Epcam` in the 10-cell cluster is expected from recent delamination; `Epcam` declines progressively thereafter and is gone by E13.5[r3].
- **Dissection contaminants**: `Trp63+` epidermal cells in these microdissections are not inner ear and must be excluded before marker calling[r3].

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Regev, A., & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. 10.1016/j.cell.2014.03.036 | year: 2014 | if: 45.5 | weight: 39.5
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20
- [r3] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 38(12), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000151` (secretory cell / progenitor anchor used by this workspace for the otic neuroblast pool) under `parent: neuron`; the neuroblast state itself is developmental and not separately resolved in CL[r2].
- **Mis-association warning**: this page is a `cell_state` along a *single* maturation axis, paired with [[otic_neuroblast_late]]; the two should always be interpreted jointly via [[neuroblast_maturation_competence_shutoff]].
- **Framework**: [[mouse_e10_5_otocyst_development]] · [[scrna_high_throughput_qrtpcr]] · [[biclustering_bipartite_spectral]].
- **Sun 2022 anchor**: E9.5 committed CVG = cluster **E9.5-12-1** (10 cells) within the multi-age atlas [[mouse_otic_neuronal_lineage_sun2022]]; the E9.5 `Insm1+`/`Shox2+` gate is the earliest commitment point in the cascade described in [[otic_neuroblast_maturation_cascade]][r3].
- **Proposed VGN/SGN loss-of-function targets downstream of this state**: `Tlx3` and `Sall3` (predicted phenotype: fewer VGNs / excess SGNs with vestibular defects); the field still lacks an established VGN/SGN specification determinant, and `Tlx3` remains the only VGN-specific gene with fate-mapping validation[r3].