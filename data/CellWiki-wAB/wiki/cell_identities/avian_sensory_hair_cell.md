---
id: avian_sensory_hair_cell
type: cell_identity
granularity: cell_type
title: "Avian Inner-Ear Sensory Hair Cell (Pan-HC: TMEM255B+ B3GNTL+ MYO7A+)"
aliases: [avian hair cell, chicken hair cell, inner ear hair cell, auditory hair cell, vestibular hair cell, BP hair cell (pan), utricle hair cell (pan), U.S hair cell]
cl_id: CL:0000424
parent: epithelial_cell
confused_with: [bp_hair_cell_mature, utricle_hair_cell_type1_striolar, utricle_hair_cell_type2_extrastriolar, utricle_hair_cell_type2_striolar, nascent_regenerated_hair_cell_type2_like, basilar_papilla_supporting_cell, utricle_supporting_cell]
core_signature:
  rna:
    pos: [TMEM255B, B3GNTL]
    neg: [SOX2]
  protein:
    pos: [MYO7A]
---

# Avian Inner-Ear Sensory Hair Cell (Pan-HC — TMEM255B+ B3GNTL+ MYO7A+)

> The mechanosensory cell of the avian inner ear, spanning the **auditory basilar papilla** and the **vestibular utricle**. Pan-hair-cell core: `TMEM255B+`, `B3GNTL+`, MYO7A protein+[r1]. It is the parent node for organ-restricted and regeneration-restricted hair-cell states; the auditory and vestibular branches are separable by large transcriptional programmes rather than by the pan-HC gate itself.

## Contexts

### Gallus gallus · Basilar Papilla (normal)
- **RNA** (`Smart-seq2`, 96-well sorted single cells; see [[smart_seq2_full_length_scrnaseq]]): +TMEM255B[r1], +B3GNTL[r1]; mature cells additionally +TRIM2[r1], +CA2[r1], +ST3GAL1[r1], +MYO1H[r1], +NR2F2[r1]
- **Protein** (`immunostaining`): MYO7A+ hair-cell nuclei/somata in the sensory layer, co-stained with F-actin and DAPI[r1]
- **Regenerative lineage**: the avian basilar papilla hair cell arises from [[basilar_papilla_supporting_cell]] via a common HC/SC progenitor; supporting cells re-enter the cell cycle or transdifferentiate after aminoglycoside damage[r1]
- **Trunk identity**: the auditory branch carries **348 genes enriched relative to utricle hair cells** and is HCR-negative for the vestibular module[r1]

### Gallus gallus · Utricle (normal)
- **RNA** (`Smart-seq2`): +TMEM255B[r1], +B3GNTL[r1]; vestibular branch additionally +CALB2[r1], +SYN3[r1], +RASD2[r1], +CRABP1[r1], +NREP[r1], +VIM[r1]
- **Protein** (`immunostaining`): MYO7A+[r1], VIM+ across utricle hair cells[r1]
- **Subtypes hosted under this node**: [[utricle_hair_cell_type1_striolar]] (SOX2-negative, striola-restricted), [[utricle_hair_cell_type2_striolar]] (SOX2-positive), [[utricle_hair_cell_type2_extrastriolar]] (SOX2-positive)[r1]
- **Regenerative lineage**: utricle hair cells likewise arise from [[utricle_supporting_cell]] (U.S1 general / U.S2 striolar / U.S3 differentiating); `CALB2+` hair cells are lost throughout the utricle by 2 d after sisomicin and `TMEM255B+` cells reappear by 3 weeks, confirming the pan-HC marker as an ablation/recovery readout[r1]
- **Trunk identity**: the vestibular branch carries **163 genes enriched relative to BP hair cells**, with ten exclusive GO terms all concerning microtubule/cilium/cell-projection assembly — the kinocilium-maintenance programme[r1]

### Gallus gallus · Basilar Papilla (sisomicin ablation / 96 h PST)
- **RNA** (`Smart-seq2`, BP.96hPST arm): +TMEM255B[r1] plus the transient state [[nascent_regenerated_hair_cell_type2_like]][r1]
- **Delta**: nascent regenerating hair cells re-access the utricle-type-II programme (`NREP`, `CALB2`, `SYN3`, `CRABP1`) and share only 26 genes with mature BP hair cells[r1]

## Distinguishing

- **vs [[basilar_papilla_supporting_cell]] / [[utricle_supporting_cell]]**: supporting cells are `SOX2+ VIM+` (BP.S3/BP.S4; U.S1–U.S3) and dominate the *nucleated* layers, but SOX2 is NOT a usable hair-cell/supporting-cell separator across organs — utricle type I and type II hair cells differ in `SOX2` polarity themselves, so use `TMEM255B` + MYO7A + F-actin morphology for the hair-cell gate and treat `SOX2` as a within-hair-cell marker only[r1]
- **vs [[bp_hair_cell_mature]]**: mature auditory hair cells are `+TRIM2 +CA2 +ST3GAL1 +MYO1H +NR2F2 +GATA3 +S100A1 +BMP4` and negative for the vestibular module; their only enriched GO term is sialyltransferase activity[r1]
- **vs [[utricle_hair_cell_type1_striolar]]**: type I is `SOX2-negative` with `KCNQ5`/`SYT12` and, in birds, is restricted to the striola; flask-shaped with a calyx afferent[r1]
- **vs [[utricle_hair_cell_type2_striolar]] / [[utricle_hair_cell_type2_extrastriolar]]**: type II are `SOX2-positive`, cylindrical, bouton-innervated; `MYO1H` marks striolar type II and `CABP1`/`RASD2` the extrastriolar type II[r1]
- **vs [[nascent_regenerated_hair_cell_type2_like]]**: the nascent state is `TMEM255B+` (so still a hair cell by the pan-HC gate) but carries `NREP/CALB2/SYN3/CRABP1` plus transient `EYA1`, and has not acquired mature organ-specific programmes[r1]
- **vs mammalian organ-of-Corti hair cells**: the avian basilar papilla tall/short hair cells are the functional analogues of mammalian IHC/OHC, but no claim of molecular one-to-one equivalence is made from this dataset — the markers here are avian-anchored[r1]

## Annotation Pitfalls

- **Cluster numbers are merged-working-set artifacts**: cluster 5 in the 512-cell cross-organ working set holds both mature BP hair cells and nascent/striolar type II cells; anchor identity on `TRIM2/CA2/ST3GAL1` (auditory) vs `CALB2/SYN3/RASD2` (vestibular) and never on cluster or figure numbers[r1]
- **"Hair cell" on a plate-based dataset does not imply subtype**: with a 512-cell merged set, per-state cell numbers are small; a hair cell's subtype must be called from its own markers and confirmed by HCR before building gates[r1]
- **`MYO7A` is protein/immunostaining evidence, not a scRNA-seq gate here**: the pan-HC marker set derived from this study is `TMEM255B` + `B3GNTL` at the transcript level, with MYO7A assigned by immunostaining[r1]
- **`SOX2` polarity is inverted** between type I (negative) and type II (positive) hair cells while supporting cells are `SOX2+` — three-way trap; see [[hcr_in_situ_hybridization]] counts of `SOX2+` striolar hair cells[r1]
- **`VIM` does not separate hair cells from supporting cells in the utricle**: it is expressed in all utricle hair cells and in supporting cells too; in the BP it is not part of the hair-cell programme[r1]
- **Absence of cilium/kinocilium GO enrichment in BP hair cells** is a ranked-enrichment result, not a demonstration that BP hair cells lack a kinocilium — the biology is a maintained but transcriptionally distinct cilium[r1]

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. 10.1016/j.isci.2025.113780 | year: 2025 | if: 4.6 | weight: 4.1
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000424` (hair cell); mounted under `parent: epithelial_cell`, not under the mouse otocyst development subtree[r2].
- **Subtree index**: [[bp_hair_cell_mature]] (auditory) · [[utricle_hair_cell_type1_striolar]], [[utricle_hair_cell_type2_striolar]], [[utricle_hair_cell_type2_extrastriolar]] (vestibular) · [[nascent_regenerated_hair_cell_type2_like]] (regeneration/turnover state).
- **Program features**: [[pan_hair_cell_core_tmem255b]] · [[vestibular_kinocilium_hair_cell_program]] · [[auditory_sialyltransferase_hair_cell_signature]] · [[regenerative_nascent_hair_cell_convergence]].
- **Context**: [[avian_auditory_vestibular_sensory_epithelia_sato2025]] · **Assays**: [[smart_seq2_full_length_scrnaseq]], [[hcr_in_situ_hybridization]].
- **Scope caveat**: no scRNA-seq exists for chicken cristae, saccule or lagena, so this page's vestibular evidence comes from the utricle only[r1].