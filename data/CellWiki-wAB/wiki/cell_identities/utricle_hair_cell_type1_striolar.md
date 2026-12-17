---
id: utricle_hair_cell_type1_striolar
type: cell_identity
granularity: cell_type
title: Utricle Type I Hair Cell (Striolar, SOX2-Negative; KCNQ5+ SYT12+ TMC2+ OCM+)
aliases: [U.S8, utricle type I hair cell, type 1 hair cell, striolar type I hair cell, flask-shaped hair cell, calyx-afferent hair cell, cluster 1/6 utricle hair cell]
cl_id: CL:0000424
parent: avian_sensory_hair_cell
confused_with: [utricle_hair_cell_type2_striolar, utricle_hair_cell_type2_extrastriolar, bp_hair_cell_mature, utricle_supporting_cell]
core_signature:
  rna:
    pos: [KCNQ5, SYT12, TMC2, OCM]
    neg: [SOX2, CABP1, RASD2]
  protein:
    pos: [MYO7A]
---

# Utricle Type I Hair Cell (Striolar, SOX2-Negative; KCNQ5+ SYT12+ TMC2+ OCM+)

> The **flask-shaped** vestibular hair cell of the chicken utricle, defined by `KCNQ5` and the type-I marker `SYT12` plus the striolar position markers `TMC2` and `OCM`, and by being **SOX2-negative** — the practical hallmark separating type I from type II[r1]. In birds, type I cells are **restricted to the striola** (U.S8; clusters 1 and 6)[r1]. This is the cell type that **fails to regenerate**: at 3 weeks post-sisomicin every striolar hair cell is SOX2-positive (n = 4, p < 0.0001), i.e. no type I cell has been re-formed[r1].

## Contexts

### Gallus gallus · Utricle (normal)
- **RNA** (`Smart-seq2`, 96-well sorted single cells; see [[smart_seq2_full_length_scrnaseq]]): +KCNQ5[r1], +SYT12[r1], +TMC2[r1], +OCM[r1]; pan-HC gate of [[avian_sensory_hair_cell]] `+TMEM255B`[r1]
- **Negative**: `-SOX2`[r1] (defining), `-CABP1`[r1], `-RASD2`[r1]; low `MYO1H` relative to striolar type II[r1]
- **Protein** (`immunostaining`): MYO7A+[r1]; SOX2 immunonegative nuclei[r1]
- **Spatial** (`HCR in situ` / immunostaining, see [[hcr_in_situ_hybridization]]): restricted to the **striola**; striolar position identity is tagged by `TMC2`/`OCM` which are shared with [[utricle_hair_cell_type2_striolar]][r1]
- **Morphology & synapse**: flask-shaped soma enveloped by a **calyx-type afferent ending** — the structural distinction from the cylindrical, bouton-innervated type II cell[r1]
- **Program**: belongs to the utricle hair-cell branch carrying 163 genes enriched vs BP hair cells, with ten exclusive GO terms all on microtubule/cilium/cell-projection assembly (kinocilium maintenance; see [[vestibular_kinocilium_hair_cell_program]])[r1]
- **Lineage**: arises from [[utricle_supporting_cell]] (U.S1 general / U.S2 striolar / U.S3 differentiating) in the normal homeostatic turnover of the utricle[r1]

### Gallus gallus · Utricle (sisomicin ablation / 3 wk PST)
- **Absent**: no type I regenerate detected — `KCNQ5` and `SYT12` are not recovered in striolar hair cells at 3 weeks; `SOX2` is positive in **all** striolar hair cells (n = 4, p < 0.0001)[r1]
- **Delta**: position-dependent identity *is* restored (`TMC2+`, `OCM+` striolar regenerates) but cell-type diversification is not; the regenerated striola instead shifts toward [[utricle_hair_cell_type2_striolar]], evidenced by an **enlarged `MYO1H` domain**[r1]
- **Recovery timeline**: `CALB2+` hair cells are lost throughout the utricle at 2 d PST and `TMEM255B+`/`CALB2+` cells reappear by 3 wk — hair-cell number returns while the type-I compartment does not[r1]
- **Functional correlate**: vestibular dysfunction persists 3–4 weeks post-ablation, consistent with this transcriptional gap; a type II → type I conversion at later time points (20–60 d, pigeon work) remains an unverified hypothesis[r1]

## Distinguishing

- **vs [[utricle_hair_cell_type2_striolar]] (the critical pair)**: both are striolar and both carry `TMC2` + `OCM`; the discriminators are `SOX2` (**negative** in type I, positive in type II), `KCNQ5` and `SYT12` (type I only) and `MYO1H` + `CABP1` (striolar type II)[r1]
- **vs [[utricle_hair_cell_type2_extrastriolar]]**: extrastriolar type II is `CABP1+ RASD2+ CALB2hi SYN3hi SOX2+` and negative for `KCNQ5`/`SYT12`; it is also spatially excluded from the striola[r1]
- **vs [[bp_hair_cell_mature]]**: auditory hair cells are `TRIM2+ CA2+ ST3GAL1+ MYO1H+ NR2F2+` and HCR-negative for the vestibular module; type I cells belong to the `CALB2`/`SYN3`-positive vestibular branch[r1]
- **vs [[utricle_supporting_cell]]**: supporting cells are `SOX2+` too — so `SOX2+` cannot be used to call type II vs supporting cell, but `SOX2-negative` remains a clean type-I call within the `MYO7A+`/`TMEM255B+` hair-cell gate[r1]
- **vs type I hair cells of mammals**: in mammals type I cells occupy much of the cristae and utricle; in birds type I is **striola-restricted**, so an extrastriolar `SOX2-negative` hair cell should be treated as an annotation error, not a type I cell[r1]

## Annotation Pitfalls

- **`SOX2` is the practical hallmark but is a negative gate**: type I identity is asserted by *absence* of `SOX2`, which is dropout-prone in low-depth data. In this plate-based dataset the SOX2 call is backed by **HCR/immunostaining counts** (all striolar hair cells SOX2+, n = 4, p < 0.0001), not by scRNA-seq alone[r1]
- **n = 4 is small**: the p < 0.0001 statistic refers to the absence of any SOX2-negative striolar hair cell in the counted sample; treat the "systematic block to type I" conclusion as robust in direction but narrow in sampling[r1]
- **Absence at 3 wk is not absence forever**: the sampled window is 3 weeks; later type II → type I conversion is explicitly flagged by the authors as unverified — do not annotate a regenerating type I cell from this context[r1]
- **`KCNQ5`/`SYT12` loss is the readout, not a lineage tracer**: their absence in regenerates shows the type-I programme is not expressed, not that type-I precursors are absent[r1]
- **`TMC2`/`OCM` are position markers, not type markers**: they are shared with striolar type II, so they cannot substitute for `SOX2`/`KCNQ5`/`SYT12` when calling type I[r1]
- **Cluster 1/6 is a merged-working-set label**: the 512-cell cross-organ set re-segments both organs; identity must rest on markers, never on cluster numbers[r1]
- **Calyx morphology is not captured by scRNA-seq**: flask shape and calyx afferents come from histology/immunostaining; a dissociated transcriptome cannot confirm them, and the afferent is not part of the sorted cell[r1]

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. 10.1016/j.isci.2025.113780 | year: 2025 | if: 4.6 | weight: 4.1
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000424`; mounted under `parent: avian_sensory_hair_cell` as the avian striola-restricted type I hair cell[r2].
- **Sister pages**: [[utricle_hair_cell_type2_striolar]] and [[utricle_hair_cell_type2_extrastriolar]] (the other utricle hair-cell states), plus the auditory counterpart [[bp_hair_cell_mature]][r1].
- **Program feature**: [[vestibular_kinocilium_hair_cell_program]] · **Pan-HC core**: [[pan_hair_cell_core_tmem255b]].
- **Context**: [[avian_auditory_vestibular_sensory_epithelia_sato2025]] · **Assays**: [[smart_seq2_full_length_scrnaseq]], [[hcr_in_situ_hybridization]].
- **Regeneration link**: the convergent nascent state that *does* regenerate is [[nascent_regenerated_hair_cell_type2_like]] — see [[regenerative_nascent_hair_cell_convergence]][r1].