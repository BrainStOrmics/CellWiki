---
id: otic_epithelium_tbx1_ov
type: cell_identity
granularity: cell_type
title: Otic Vesicle Epithelium (Tbx1-hi Tbx2+ Fbxo2+ Foxg1+ Pax2+ Sox2+ Six1+ Eya1+ Lmx1a+)
aliases: [otic vesicle epithelium, OV epithelium, E9.5-12, E11.5-4, Tbx1-high otic epithelium, Foxg1+ otic epithelium]
cl_id: CL:0000066
parent: otocyst_cell
confused_with: [otocyst_cell, otic_neuroblast_early, otic_dorsal_b4, otic_endolymphatic_duct_wnt]
core_signature:
  rna:
    pos: [Tbx1, Tbx2, Fbxo2, Foxg1, Pax2, Sox2, Six1, Eya1, Lmx1a]
    neg: [Insm1, Neurod1, Myt1, Shox2]
---

# Otic Vesicle Epithelium (Tbx1-hi Tbx2+ Fbxo2+ Foxg1+ Pax2+ Sox2+ Six1+ Eya1+ Lmx1a+)

> The `Foxg1`-lineage otic vesicle (OV) epithelium of the early mouse inner ear. Core gate: `Tbx1-hi Tbx2+ Fbxo2+ Foxg1+ Pax2+ Sox2+ Six1+ Eya1+ Lmx1a+`, with exclusion of the neurogenic program (`Insm1/Neurod1/Myt1/Shox2−`). This is the epithelial sheet that gives rise to the cochleovestibular ganglion (CVG); the dorsal `Tbx1` domain suppresses that fate, and the **anterior–ventral** OV is the neurogenic source.

## Contexts

### Mus musculus · Otic Vesicle (E9.5)
- **RNA** (`10x 3' scRNA-seq`, Foxg1Cre-Ai9): cluster **E9.5-12** (106 cells)[r1], +Tbx1 (high)[r1], +Tbx2[r1], +Fbxo2[r1], +Foxg1[r1], +Pax2[r1], +Sox2[r1], +Six1[r1], +Eya1[r1], +Lmx1a[r1]
- **Dorsal OV marks**: +Sp5[r1], +Id3[r1] — validated as dorsal-OV-enriched by smFISH (see [[smfish]])[r1]
- **Lineage label**: `Foxg1-IRES-Cre/+; Rosa26-Ai9/+` → the OV epithelium and its CVG descendants are `TdTomato+`, whereas the inner-ear glia are not[r1]
- **Fate veto**: the `Tbx1`-high dorsal domain **suppresses CVG fate**; committed CVG instead emerges from the anterior–ventral OV adjacent to `Neurog1+` cells[r1]

### Mus musculus · Otic Vesicle (E11.5)
- **RNA** (`10x 3' scRNA-seq`): cluster **E11.5-4** (772 cells)[r1], still `Fbxo2+` in both subdivisions[r1]
- **Ventral domain**: +Rorb[r1]
- **Dorsal domain**: +Sema3e[r1]
- **Boundary with the neurogenic compartment**: the epithelial cluster is transcriptionally separate from the E11.5-5 CVG/GG compartment, whose differentiating members are `Tubb3+ Insm1+ Myt1+ Shox2+` with **markedly reduced `Epcam`**[r1]

## Distinguishing

- **vs [[otic_neuroblast_early]]**: committed CVG (E9.5-12-1) is `Insm1+ Neurog1+ Neurod1+`, retains residual `Epcam`, and its newly identified CVG-enriched genes `Gadd45g`, `Tmsb4x`, `Hes6`, `Miat`, `Dll1` are all co-expressed with `Neurod1` by smFISH; the OV epithelium lacks `Insm1`/`Neurod1` and is `Tbx1-hi`[r1].
- **vs [[otic_neuroblast_late]]**: the undifferentiated CVG is `Neurog1`-high, proliferative (`Mki67`, `Top2a`, `Pclaf`, `Birc5`) and `Myt1−` at E11.5; `Shox2` rises in the differentiating CVG with `Epcam` falling — the OV epithelium is the `Epcam`-retaining, `Shox2`-negative partner[r1].
- **vs [[otocyst_cell]] (parent gate)**: the E10.5 otocyst panel gate (`Pax2+ Sox2+ Lfng+ Otol1+ Ap1m2+ Fbxo2+`) is shared in spirit but comes from a different modality (96-gene qRT-PCR panel, `Oc90`-dorsal/`Lfng`-ventral discrimination); this page is the 10x whole-transcriptome, `Tbx1`-high otic vesicle state at E9.5/E11.5[r1].
- **vs [[otic_dorsal_b4]]**: dorsal otocyst from the E10.5 study is `+Bmp4/+Dlx5/+Gata2/+Oc90/+Fgfr3`; here the dorsal OV is defined by `Sp5`, `Id3` and (at E11.5) `Sema3e`[r1].
- **vs `Trp63+` epidermal cells**: `Trp63+` cells in this microdissection are **dissection contaminants, not inner ear** — they must be excluded before any inner-ear epithelial analysis[r1].

## Annotation Pitfalls

- **`Tbx1` is a fate veto, not a lineage label**: high `Tbx1` marks a dorsal domain that suppresses CVG fate. Do not read `Tbx1+` as "committed otic tissue"; the neurogenic output comes from the **anterior–ventral**, `Tbx1`-low territory[r1].
- **`Foxg1` is not neuron-specific here**: `Foxg1` is expressed by the otic epithelium itself and drives the `Foxg1-IRES-Cre;Ai9` fate label — so `TdTomato+` marks epithelium *and* its CVG descendants, not only neurons. Only the glia (`Sox10+ Pax3+`, `Tdtomato−`) fall outside[r1].
- **Dorsal/ventral splits are cluster-level, not cell-level**: `Rorb` and `Sema3e` define two E11.5 OV subdivisions, both `Fbxo2+`; a single cell's domain assignment from one marker is unreliable, and no spatial coordinates were retained (dissociation)[r1].
- **smFISH validation is marker-sparse**: dorsal-OV `Sp5`/`Id3` enrichment rests on smFISH at E9.5 only; the E11.5 `Rorb`/`Sema3e` domains were not orthogonally validated in this study[r1].
- **`Epcam` loss is progressive, not binary**: `Epcam` is residual in E9.5 committed CVG and markedly reduced only in differentiating CVG — do not use `Epcam−` as a hard gate at E9.5[r1].
- **Small sample for the OV cluster at E9.5**: 106 cells (and only 10 committed CVG cells) — the earliest epithelial/neurogenic boundary may miss rare states[r1].

## References

- [r1] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 43(11), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5
- [r2] https://www.ebi.ac.uk/ols4/ontologies/uberon | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000066` (epithelial cell), `parent: otocyst_cell` — the otic-vesicle epithelium is the E9.5–E11.5 continuation of the same inner-ear epithelial anlage transcribed on [[otocyst_cell]][r2].
- **Neurogenic output**: anterior–ventral OV → [[otic_neuroblast_early]] → [[otic_neuroblast_late]] → [[otic_vestibular_ganglion_neuron]] / [[otic_spiral_ganglion_neuron]]; see [[otic_neuroblast_maturation_cascade]].
- **Sibling epithelial identities from the E10.5 study**: [[otic_ventromedial_prosensory_b2]], [[otic_prosensory_precursor]], [[otic_dorsal_b4]], [[otic_endolymphatic_duct_wnt]].
- **Context page**: [[mouse_otic_neuronal_lineage_sun2022]]; assays used for validation: [[smfish]].
- **Scope limit**: captured at E9.5 and E11.5 only; later epithelial morphogenesis (semicircular canal, organ of Corti) is outside this dataset[r1].