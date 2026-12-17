---
id: bp_hair_cell_mature
type: cell_identity
granularity: cell_state
title: Mature Basilar Papilla Hair Cell (Auditory; TRIM2+ CA2+ ST3GAL1+ MYO1H+ NR2F2+)
aliases: [BP.S1, BP.S2, cluster 5 BP hair cell, mature auditory hair cell, chicken basilar papilla hair cell, tall hair cell, short hair cell, avian IHC/OHC equivalent]
cl_id: CL:0000424
parent: avian_sensory_hair_cell
confused_with: [nascent_regenerated_hair_cell_type2_like, utricle_hair_cell_type2_striolar, utricle_hair_cell_type2_extrastriolar, basilar_papilla_supporting_cell]
core_signature:
  rna:
    pos: [TRIM2, CA2, ST3GAL1, MYO1H, NR2F2]
    neg: [CALB2, SYN3, RASD2, CRABP1, NREP, VIM]
  protein:
    pos: [MYO7A]
---

# Mature Basilar Papilla Hair Cell (Auditory; TRIM2+ CA2+ ST3GAL1+ MYO1H+ NR2F2+)

> The mature mechanosensory cell of the chicken **basilar papilla** (BP), the avian auditory epithelium homologous to the mammalian organ of Corti. It carries **348 genes enriched relative to utricle hair cells**, topped by `TRIM2`, `CA2`, `ST3GAL1`, `MYO1H`, `NR2F2`, `NRGN`, `S100A1`, `GATA3`, `BMP4`, and its **only enriched GO term is sialyltransferase activity**[r1]. Mature BP hair cells have **shed the vestibular hair-cell programme entirely** — no cilium/kinocilium GO enrichment and HCR-negative for `CALB2`, `SYN3`, `RASD2`, `CRABP1`, `NREP`, `VIM`[r1].

## Contexts

### Gallus gallus · Basilar Papilla (normal)
- **RNA** (`Smart-seq2`, 96-well sorted single cells; see [[smart_seq2_full_length_scrnaseq]]): +TRIM2[r1], +CA2[r1], +ST3GAL1[r1], +MYO1H[r1], +NR2F2[r1], +NRGN[r1], +S100A1[r1], +GATA3[r1], +BMP4[r1]; pan-HC gate [[avian_sensory_hair_cell]] `+TMEM255B`[r1], `+B3GNTL`[r1]
- **Negative / vestibular-module-free**: `-CALB2`[r1], `-SYN3`[r1], `-RASD2`[r1], `-CRABP1`[r1], `-NREP`[r1], `-VIM`[r1] — all six also HCR-negative in the BP[r1]
- **Protein** (`immunostaining`): MYO7A+ hair-cell somata in the sensory layer, F-actin+ stereociliary bundles, DAPI counterstain[r1]
- **Spatial** (`HCR in situ`, see [[hcr_in_situ_hybridization]]): `TRIM2`, `CA2`, `ST3GAL1` and `MYO1H` validated as BP-selective in tissue sections[r1]
- **Program** (`GO enrichment`, BP hair cells vs utricle hair cells): sole enriched term `prog:sialyltransferase activity` (via `ST3GAL1`), interpreted as glycan sialylation mediating **tectorial-membrane interaction** — a mechanical coupling the otolithic membrane of the utricle does not require[r1]
- **Absent programme**: no cilium / kinocilium / microtubule-assembly GO enrichment, in contrast to the ten such terms enriched in utricle hair cells (see [[vestibular_kinocilium_hair_cell_program]])[r1]
- **Morphological axis**: BP.S1 and BP.S2 correspond to the **tall** and **short** hair-cell populations, the avian functional equivalents of mammalian inner and outer hair cells[r1]
- **Lineage**: derived from [[basilar_papilla_supporting_cell]] (BP.S3/BP.S4) — the avian regenerative reservoir — via a common HC/SC progenitor[r1]
- **Damaged state**: after sisomicin ablation the mature programme is not re-acquired within the sampled window; the emergent 96 h PST state is instead [[nascent_regenerated_hair_cell_type2_like]], and ABR is still absent at 96 h with hearing recovering over ~5 weeks[r1]

## Distinguishing

- **vs [[nascent_regenerated_hair_cell_type2_like]]**: the nascent state is `+NREP +CALB2 +SYN3 +CRABP1` (the vestibular module) and only **26 genes** are shared with mature BP hair cells; mature BP hair cells are HCR-negative for all four, and additionally lack the transient regeneration factors `EYA1`, `CREB5`, `BCL11A`, `HMGB2`[r1]
- **vs [[utricle_hair_cell_type2_striolar]]**: striolar type II is `SOX2+ CABP1+ TMC2+ OCM+` with a low but specific `MYO1H` signal; `MYO1H` therefore cannot be used alone as a BP-exclusive gate — combine with `TRIM2`/`CA2`/`ST3GAL1`[r1]
- **vs [[utricle_hair_cell_type2_extrastriolar]]**: extrastriolar type II is `CABP1+ RASD2+ CALB2hi SYN3hi`; BP hair cells are HCR-negative for `CALB2`/`SYN3`/`RASD2` and lack any cilium-assembly enrichment[r1]
- **vs [[utricle_hair_cell_type1_striolar]]**: type I is `SOX2-negative` with `KCNQ5`/`SYT12`; the BP hair-cell programme has no equivalent of these type-I markers[r1]
- **vs [[basilar_papilla_supporting_cell]]**: supporting cells are `SOX2+ VIM+` and carry **186 genes enriched relative to utricle supporting cells**; BP hair cells are the differentiated partner sharing the same epithelium, not a SC substate[r1]
- **vs mammalian organ-of-Corti hair cells**: tall/short BP hair cells are functional analogues of IHC/OHC, but this dataset makes no molecular one-to-one claim; the gates above are avian-anchored[r1]

## Annotation Pitfalls

- **`MYO1H` is a low-level striolar type II marker in the utricle, not BP-restricted**: the authors explicitly note its small specific striolar-type-II signal; requiring `+MYO1H` alone will pull in striolar type II cells from the utricle[r1]
- **The "sole enriched GO term" is a ranked-enrichment statement**: enrichment was computed on a Smart-seq2-derived gene set in a merged 512-cell working set — it identifies sialyltransferase activity as the *standout* term, not as the only biological difference between BP and utricle hair cells[r1]
- **`ST3GAL1` → tectorial-membrane function is a hypothesis**: no tectorial-membrane binding or glycan-binding assay is performed; the sialylation interpretation is inferential from GO plus the anatomical difference in accessory membranes[r1]
- **Cluster 5 is mixed**: in the cross-organ working set cluster 5 contains mature BP hair cells *and* nascent BP hair cells *and* some striolar type II cells — never annotate a cluster number as "mature BP hair cell"[r1]
- **No recovery of `TRIM2`/`CA2`/`ST3GAL1` at 96 h PST**: absence of the mature programme in the ablation arm is a property of the sampled time point (96 h, ABR still absent), not evidence that regenerated BP hair cells never mature[r1]
- **Tall vs short is not resolved by these markers**: `TRIM2/CA2/ST3GAL1/MYO1H/NR2F2` are pan-BP-hair-cell hits rather than tall- or short-specific gates in this dataset[r1]

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. 10.1016/j.isci.2025.113780 | year: 2025 | if: 4.6 | weight: 4.1
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000424`; this is an organ+state-specific `cell_state` mounted under `parent: avian_sensory_hair_cell`[r2].
- **Program feature**: [[auditory_sialyltransferase_hair_cell_signature]] (sialylation + `TRIM2/CA2/ST3GAL1/MYO1H`); pan-HC module at [[pan_hair_cell_core_tmem255b]].
- **Context**: [[avian_auditory_vestibular_sensory_epithelia_sato2025]] · **Assays**: [[smart_seq2_full_length_scrnaseq]], [[hcr_in_situ_hybridization]].
- **Sister page**: the regeneration-specific counterpart is [[nascent_regenerated_hair_cell_type2_like]], shared across organs (see [[regenerative_nascent_hair_cell_convergence]])[r1].