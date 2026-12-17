---
id: utricle_hair_cell_type2_striolar
type: cell_identity
granularity: cell_type
title: Utricle Type II Hair Cell, Striolar (MYO1H+ TMC2+ OCM+ CABP1+ SOX2+)
aliases: [U.S7, Utricle striolar type II hair cell, Striolar type II HC, U.S7 striolar type II]
cl_id: CL:0000424
parent: avian_sensory_hair_cell
confused_with: [utricle_hair_cell_type2_extrastriolar, utricle_hair_cell_type1_striolar, nascent_regenerated_hair_cell_type2_like]
core_signature:
  rna: { pos: [MYO1H, TMC2, OCM, CABP1, SOX2, TMEM255B], neg: [KCNQ5, SYT12] }
---

# Utricle Type II Hair Cell, Striolar

> Avian vestibular hair cell of the utricular **striola**, cylindrical with bouton-type afferent contact and **SOX2-positive**; distinguished from extrastriolar type II by `+MYO1H` and from striolar type I by `+SOX2`, `-KCNQ5`, `-SYT12`.

## Contexts

### Gallus gallus · Utricle (normal)
- **RNA** (`Smart-seq2`): +MYO1H[r1], +TMC2[r1], +OCM[r1], +CABP1[r1], +SOX2[r1], +TMEM255B[r1], -KCNQ5[r1], -SYT12[r1]
- **RNA** (`CellTrails` state): U.S7; resolves inside utricle hair-cell clusters 1/6 as the striolar type II state[r1]
- **Spatial** (`HCR in situ`): MYO1H signal is confined to the utricular striola in the intact epithelium — a low-level but positionally specific domain, absent from the extrastriola and from the basilar papilla[r1]

### Gallus gallus · Utricle (sisomicin ablation / 3 wk PST)
- **Spatial** (`HCR in situ` + `immunostaining`): the **MYO1H-positive domain is enlarged** across the regenerated striola, consistent with a shift of regenerated striolar hair cells toward the striolar type II state[r1]
- **Phenotype**: regenerated striolar hair cells acquire location markers +TMC2, +OCM and remain +SOX2 (n = 4 striolar HC, p < 0.0001 for absence of any SOX2-negative cell) while failing to activate type I markers -KCNQ5, -SYT12[r1]

## Distinguishing

- **vs [[utricle_hair_cell_type2_extrastriolar]]**: both are `+SOX2`, `+CABP1`, `-KCNQ5`, `-SYT12`; striolar type II is defined by `+MYO1H` and striolar position markers `+TMC2`, `+OCM`, whereas extrastriolar type II carries `+RASD2` and higher `CALB2`/`SYN3`[r1].
- **vs [[utricle_hair_cell_type1_striolar]]**: type I shares the striolar location markers `TMC2`/`OCM` but is `-SOX2` with `+KCNQ5`, `+SYT12`; SOX2 is the practical type I/II discriminator in the striola[r1].
- **vs [[bp_hair_cell_mature]]**: `MYO1H` is also a top basilar-papilla marker; in the utricle it is restricted to the striolar type II domain, so MYO1H positivity alone cannot be used to assign an organ — pair it with `TMC2/OCM` (striolar) and `CALB2/SYN3/CRABP1` (utricle) versus `TRIM2/CA2/ST3GAL1` (BP)[r1].

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. | year: 2025 | if: 4.6 | weight: 4.1

## Notes

- **Regenerative readout**: an expanded MYO1H domain is the practical HCR proxy for "striolar hair cells regenerated as type II". Whether these cells later convert to type I is not demonstrated by this study — the type II→type I trajectory is explicitly flagged as a long-term hypothesis[r1].
- **Naming**: `U.S7` is the CellTrails state label used in the source study; it is kept in `aliases` for traceability and should not be used as a primary identifier.