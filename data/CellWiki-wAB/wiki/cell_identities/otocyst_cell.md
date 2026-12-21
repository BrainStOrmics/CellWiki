---
id: otocyst_cell
type: cell_identity
granularity: cell_type
title: Mouse Otocyst Epithelial Cell (Pax2+ Inner Ear Anlage)
aliases: [otocyst cell, otic epithelium, Pax2+ otic cell, otic placode-derived epithelium, bicluster A2, mEGFP+ otic cell]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [otic_ventromedial_prosensory_b2, otic_dorsal_b4, otic_endolymphatic_duct_wnt, otic_prosensory_precursor, otic_neuroblast_early]
core_signature:
  rna:
    pos: [Pax2, Sox2, Lfng, Otol1, Ap1m2, Fbxo2]
    neg: [Oc90, Neurod1, Neurog1]
---

# Mouse Otocyst Epithelial Cell (Pax2+ Inner Ear Anlage)

> `Pax2-lineage mEGFP(+)` otic epithelium of the E10.5 mouse otocyst — the puffed, closed inner-ear anlage. Core gate: `Pax2+ Sox2+ Lfng+ Otol1+ Ap1m2+ Fbxo2+` with exclusion of the dorsal (`Oc90+`) and neuroblast (`Neurog1+/Neurod1+`) programs. Parent pool from which prosensory, dorsal-otic and endolymphatic-duct lineages are carved out.

## Contexts

### Mus musculus · Otocyst (E10.5, developmental window)
- **RNA** (single-cell high-throughput qRT-PCR, 96-gene panel; see [[scrna_high_throughput_qrtpcr]]): +Pax2[r1], +Sox2[r1], +Lfng[r1], +Otol1[r1], +Ap1m2[r1], +Fbxo2[r1], +Myo7a[r1], +Trpm3[r1], +Brip1[r1], -Oc90 (dorsal-restricted)[r1], -Neurog1 (neuroblast-restricted)[r1], -Neurod1 (neuroblast-restricted)[r1]
- **Isolation**: FACS-sorted `mEGFP(+)/mTomato(-)` cells from *Pax2-Cre/+;Gt(ROSA)26Sor(mtdTomato,mEGFP)* embryos; `mTomato-high/mEGFP-low` non-otic tissue excluded by the `Pax6` negative-control gene[r1]
- **Biclustering**: occupies bicluster **A2 (272 otocyst cells)** vs A1 (110 neuroblasts), derived from pairwise Pearson correlation of 92-gene `Log2Ex` values (see [[biclustering_bipartite_spectral]])[r1]
- **Sub-structure**: A2 decomposes into B2 (ventro-medial / prosensory), B4 (dorsal), B5 (broad/gradient) and B6 (Wnt-active endolymphatic duct-like) biclusters[r1]
- **Spatial** (computationally reconstructed 3D sphere, 267 cells; no native coordinates — dissociation destroyed them): identity is organized along three cardinal axes — **dorsal** (`Oc90` / `Dlx5` / `Wnt2b`, defined by [[otic_dorsal_b4]] and [[otic_endolymphatic_duct_wnt]]), **ventral** (`Lfng` nearly exclusive; `Sox2` 3.3-fold higher in the ventral half) and **medial** (`Pax2` 4.1-fold medial-higher, p<0.0001; `Gbx2` medial-restricted)[r1]
- **Spatial** (octant signaling domains): the reconstructed octants carry an asymmetric signaling map — see [[otic_octant_spatial_signaling_map]][r1]
- **Novel markers**: `Ap1m2` is ubiquitous across the otocyst with medio-anterior bias and declines as neuroblasts mature; `Fbxo2` peaks medio-anterior; `Otol1` is ventro-medio-anterior; all six are microarray-derived candidates — see [[otic_microarray_candidate_panel]][r1]
- **Lineage output**: ventro-anterior delamination of `Neurog1+` progenitors → [[otic_neuroblast_early]] → [[otic_neuroblast_late]] → cochleo-vestibular ganglion neurons (`E9.5–E11` delamination window)[r1]
- **Lineage output (prosensory)**: [[otic_ventromedial_prosensory_b2]] and its ventro-anterior [[otic_prosensory_precursor]] sub-pool are the proposed progenitors feeding hair cells and supporting cells[r1]

## Distinguishing

- **vs [[otic_ventromedial_prosensory_b2]]**: B2 is the ventral-most, `Lfng-hi (~59% positive)/Gli1+/Hes1+/Hey2+/Otx1/+Otx2+/Ptc2+/Fzd8+/Ntf3+` domain with `low Oc90/Dlx5`; the present page is the **parent-level** anlage gate without commitment to that domain[r1].
- **vs [[otic_dorsal_b4]]**: dorsal B4 cells are `+Bmp4/+Dlx5/+Gata2/+Oc90/+Fgfr3` and lack ventral/neuroblast markers; `Oc90` is 9.8-fold and `Dlx5` 3.9-fold dorsal-enriched[r1].
- **vs [[otic_endolymphatic_duct_wnt]]**: B6 is `+Wnt2b/+Wnt7a/+Emx2/+Gbx2/+Fst/+Inhba` and maps to the dorso-medio-posterior endolymphatic duct out-pocketing[r1].
- **vs [[otic_prosensory_precursor]]**: the B2a sub-pool (22 cells) is enriched for Notch components, Shh transducers and `Fgf3/Fgf10` + `Spry1/Spry2` with `Neurog1` down; it is a **state inside B2**, not the whole epithelium[r1].
- **vs [[otic_neuroblast_early]] / [[otic_neuroblast_late]]**: neuroblasts are `+Neurog1` (93.3% of B1) or `+Neurod1/+Isl1` (B3) and sit in bicluster A1; `Neurod1` is virtually mutually exclusive with the otic-identity gene `Oc90`[r1].
- **vs [[epithelial_cell]] (parent gate)**: pan-epithelial identity is shared; the otic anlage is defined here by `+Pax2/+Sox2/+Lfng` and by `mEGFP(+)` Pax2-lineage provenance[r1].

## Annotation Pitfalls

- **"Otocyst epithelium" is a container, not a uniform type**: B2/B4/B5/B6 in this dataset are *inferred spatial domains* of one epithelial sheet, not separate cell types; B5 in particular is a gradient bicluster (65+ broadly expressed genes such as `Lmx1a`, `Sox10`, `Eya1`, `Pax8`, `Prox1`, `Gata3`) that the authors caution is **not spatially resolvable**[r1]. Do not cut new `cell_identity` pages out of B5.
- **No native spatial coordinates**: the entire dorsal/ventral/medial decomposition is a *computational 3D sphere projection* anchored on `Oc90` (dorsal) and `Gbx2` (medial), validated only against prior in situ/anatomical landmarks[r1]. See [[otic_octant_spatial_signaling_map]].
- **Correlation inflation by zero-flooring**: undetected transcripts were floored to zero before Pearson correlation, which inflates co-absence ("mutual exclusivity") signals — notably `Neurod1` vs `Oc90` and `Gata2` vs `Neurod1`[r1].
- **`Sox2` is a domain marker, not a prosensory-only marker**: `Sox2` is nearly ubiquitous in the otocyst (only 3.3-fold ventral-higher); prosensory calling requires the `Lfng/Hey2/Notch` combination[r1].
- **`Lfng` is the sharpest ventral discriminator** but is expressed in ~59% of B2 only; absence of `Lfng` does not exclude dorsally-derived identity, and absence may reflect dropout in a 96-plex qRT-PCR panel[r1].
- **Single time point**: E10.5 only — the E12 vestibular vs spiral ganglion split, hair-cell maturation and endolymphatic duct morphogenesis are not covered here[r1].

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Regev, A., & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. 10.1016/j.cell.2014.03.036 | year: 2014 | if: 45.5 | weight: 39.5
- [r2] https://www.ebi.ac.uk/ols4/ontologies/uberon | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor for the parental gate: `CL:0000066` (epithelial cell); the otocyst anlage itself is a developmental stage-specific entity not separately resolved in CL[r2].
- **Modality note**: all claims on this page come from a 96-gene targeted qRT-PCR panel, not whole-transcriptome sequencing — genes absent from the panel cannot be spoken to, and "negative" calls mean "not detected in this panel" rather than true absence (see [[scrna_high_throughput_qrtpcr]]).
- **Subtype index**: [[otic_ventromedial_prosensory_b2]] (B2), [[otic_prosensory_precursor]] (B2a), [[otic_dorsal_b4]] (B4), [[otic_endolymphatic_duct_wnt]] (B6); neurogenic output [[otic_neuroblast_early]] (B1) → [[otic_neuroblast_late]] (B3).
- **Developmental context page**: [[mouse_e10_5_otocyst_development]].