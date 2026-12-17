---
id: utricle_hair_cell_type2_extrastriolar
type: cell_identity
granularity: cell_type
title: Utricle Type II Hair Cell, Extrastriolar (CABP1+ RASD2+ CALB2hi SYN3hi SOX2+)
aliases: [U.S5, extrastriolar type II hair cell, type 2 hair cell extrastriola, cylindrical hair cell, bouton-afferent hair cell]
cl_id: CL:0000424
parent: avian_sensory_hair_cell
confused_with: [utricle_hair_cell_type2_striolar, utricle_hair_cell_type1_striolar, nascent_regenerated_hair_cell_type2_like, utricle_supporting_cell]
core_signature:
  rna:
    pos: [CABP1, RASD2, CALB2, SYN3, SOX2]
    neg: [KCNQ5, SYT12]
  protein:
    pos: [MYO7A, VIM]
---

# Utricle Type II Hair Cell, Extrastriolar (CABP1+ RASD2+ CALB2hi SYN3hi SOX2+)

> The **cylindrical, bouton-innervated** vestibular hair cell of the chicken utricle's **extrastriola** (U.S5). Defined by `CABP1`, the extrastriolar-specific `RASD2`, high `CALB2` and `SYN3`, and `SOX2` positivity, on the pan-HC gate `TMEM255B+`; `VIM` is expressed across all utricle hair cells[r1]. Negative for the type-I markers `KCNQ5` and `SYT12`[r1]. This is the only utricle hair-cell subtype that **regenerates correctly**: at 3 weeks post-sisomicin, extrastriolar regenerates carry a `CABP1+` type II profile matching the normal distribution[r1].

## Contexts

### Gallus gallus · Utricle (normal)
- **RNA** (`Smart-seq2`, 96-well sorted single cells; see [[smart_seq2_full_length_scrnaseq]]): +CABP1[r1], +RASD2[r1], +CALB2[r1], +SYN3[r1], +SOX2[r1]; pan-HC gate of [[avian_sensory_hair_cell]] `+TMEM255B`[r1], `+B3GNTL`[r1]
- **Negative**: `-KCNQ5`[r1], `-SYT12`[r1] (type-I markers); no `MYO1H` (striolar type II marker)[r1]
- **Protein** (`immunostaining`): MYO7A+[r1]; VIM+ (across all utricle hair cells)[r1]; SOX2+ nuclei[r1]
- **Spatial** (`HCR in situ`, see [[hcr_in_situ_hybridization]]): `CALB2`, `SYN3`, `RASD2`, `CRABP1`, `NREP` and `VIM` all HCR-validated as utricle-exclusive (absent from mature BP hair cells)[r1]
- **Position enrichment**: `RASD2` is **extrastriolar-specific**; `CALB2` and `SYN3` are graded higher in the extrastriola than in the striola; `CRABP1` is slightly higher extrastriolar; `NREP` is equal between type II zones by scRNA-seq but **extrastriolar-biased by HCR** (an explicitly flagged discordance)[r1]
- **Morphology & synapse**: cylindrical soma with **bouton-type afferent endings**, versus the flask-shaped calyx-innervated type I cell[r1]
- **Program**: utricle hair cells carry 163 genes enriched vs BP hair cells with ten exclusive GO terms all concerning microtubule/cilium/cell-projection assembly — the kinocilium-maintenance signature (see [[vestibular_kinocilium_hair_cell_program]])[r1]
- **Lineage**: arises from [[utricle_supporting_cell]] via the common HC/SC progenitor in homeostatic turnover[r1]

### Gallus gallus · Utricle (sisomicin ablation / 3 wk PST)
- **Regenerated correctly**: extrastriolar regenerates are `CABP1+` type II cells, matching the normal spatial distribution[r1]
- **Recovery timeline**: `CALB2+` hair cells are lost throughout the utricle at 2 d PST; by 3 wk `TMEM255B+` and `CALB2+` hair cells reappear[r1]
- **Contrast**: unlike the striola, the extrastriolar compartment shows no cell-type diversification deficit — the failure is specific to [[utricle_hair_cell_type1_striolar]] (all striolar hair cells remain SOX2+, n = 4, p < 0.0001)[r1]
- **Related nascent state**: the regenerating hair-cell state seen in both organs is [[nascent_regenerated_hair_cell_type2_like]], which places closest to extrastriolar type II in the hierarchical dendrogram[r1]

## Distinguishing

- **vs [[utricle_hair_cell_type2_striolar]]**: both are SOX2-positive type II cells; `RASD2` (extrastriolar-specific) vs `MYO1H` (striolar) separate them, and the striolar type II additionally carries the position markers `TMC2` and `OCM`[r1]
- **vs [[utricle_hair_cell_type1_striolar]]**: type I is `SOX2-negative` with `KCNQ5`/`SYT12` and is striola-restricted; extrastriolar type II is `SOX2-positive` and negative for both type-I markers[r1]
- **vs [[nascent_regenerated_hair_cell_type2_like]]**: the nascent state re-expresses `NREP`, `CALB2`, `SYN3`, `CRABP1` (i.e. most of this page's vestibular module) but lacks the mature extrastriolar discriminators and adds transient regeneration factors `EYA1`, `CREB5`, `BCL11A`, `HMGB2`; it also clusters with nascent BP hair cells rather than with mature extrastriolar cells[r1]
- **vs [[bp_hair_cell_mature]]**: BP hair cells are `TRIM2+ CA2+ ST3GAL1+ MYO1H+ NR2F2+` and HCR-negative for `CALB2`, `SYN3`, `RASD2`, `CRABP1`, `NREP`, `VIM`[r1]
- **vs [[utricle_supporting_cell]]**: supporting cells are `SOX2+ VIM+` as well, so neither marker separates type II hair cells from support cells; use the hair-cell gate (`TMEM255B`, MYO7A) first, then `CABP1`/`RASD2` for this state[r1]
- **vs [[utricle_hair_cell_type2_striolar]] again, on gradient markers**: `CALB2`/`SYN3` are *higher* here but not exclusive — a `CALB2hi` call alone does not localize a cell to the extrastriola; `RASD2` and HCR-anchored `NREP` do[r1]

## Annotation Pitfalls

- **`NREP` scRNA-seq vs HCR discordance**: `NREP` reads equal between striolar and extrastriolar type II in the Smart-seq2 data, yet HCR shows an extrastriolar bias. Use HCR for the spatial claim and scRNA-seq only for the (negative) equal-abundance claim; do not build a striolar/extrastriolar gate on scRNA-seq `NREP` alone[r1]
- **`SOX2` is not a hair-cell/supporting-cell separator in the utricle**: it is positive in type II hair cells and in supporting cells, and negative only in type I hair cells — always apply the pan-HC gate first[r1]
- **`VIM` is pan-utricle-hair-cell and pan-supporting-cell here**: it cannot be used as an extrastriolar marker, even though it is HCR-validated as utricle-exclusive relative to the basilar papilla[r1]
- **"Extrastriolar" is a spatial claim from imaging, not from the sorted transcriptome**: plate-based Smart-seq2 loses position; the extrastriolar assignment comes from HCR/immunostaining localization of `RASD2`/`NREP`[r1]
- **CABP1+ regenerates prove type II identity, not full maturation**: at 3 wk PST the profile "matches the normal distribution", which is a marker-level match, not a demonstration of restored mechanotransduction or vestibular function (dysfunction persists 3–4 weeks)[r1]
- **Small per-state cell numbers**: the cross-organ analysis used a 512-cell merged working set, so individual vestibular states are represented by small cell counts; treat one-gene differences cautiously[r1]
- **Cluster numbers belong to the merged working set**: U.S5 is a CellTrails state label from this study, not a cross-study identifier[r1]

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. 10.1016/j.isci.2025.113780 | year: 2025 | if: 4.6 | weight: 4.1
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000424`; mounted under `parent: avian_sensory_hair_cell`[r2].
- **Sister pages**: [[utricle_hair_cell_type2_striolar]] · [[utricle_hair_cell_type1_striolar]] · [[bp_hair_cell_mature]] · [[nascent_regenerated_hair_cell_type2_like]].
- **Program features**: [[vestibular_kinocilium_hair_cell_program]] (this page's `CALB2/SYN3/RASD2/CRABP1/NREP/VIM` module) · [[pan_hair_cell_core_tmem255b]] · [[regenerative_nascent_hair_cell_convergence]].
- **Context**: [[avian_auditory_vestibular_sensory_epithelia_sato2025]] · **Assays**: [[smart_seq2_full_length_scrnaseq]], [[hcr_in_situ_hybridization]].
- **Naming note**: the study's CellTrails state label is `U.S5`; other vestibular end organs (cristae, saccule, lagena) have no scRNA-seq coverage here[r1].