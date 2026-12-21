---
id: basilar_papilla_supporting_cell
type: cell_identity
granularity: cell_type
title: Basilar Papilla Supporting Cell (SOX2+ VIM+; 186 Genes Enriched vs Utricle SC)
aliases: [BP.S3, BP.S4, BP supporting cell, Basilar papilla SC, auditory supporting cell]
cl_id: CL:0002169
parent: epithelial_cell
confused_with: [utricle_supporting_cell, nascent_regenerated_hair_cell_type2_like, bp_hair_cell_mature]
core_signature:
  rna: { pos: [SOX2, VIM], neg: [MYO7A] }
---

# Basilar Papilla Supporting Cell

> Non-sensory, **SOX2+ VIM+** epithelial cell of the chicken auditory epithelium and the regenerative reservoir for basilar-papilla hair cells; transcriptionally more homogeneous than its utricle counterpart.

## Contexts

### Gallus gallus · Basilar papilla (normal)
- **RNA** (`Smart-seq2`): +SOX2[r1], +VIM[r1]; states **BP.S3** and **BP.S4**, distributed across clusters 2, 4 and 7[r1]
- **RNA** (`immunostaining`): SOX2 protein-positive, VIM-positive; F-actin/DAPI used to resolve epithelial architecture[r1]
- **Differential enrichment**: **186 genes enriched relative to utricle supporting cells**, versus only **55** in the reverse direction — basilar-papilla supporting cells are more homogeneous and show less internal variation than utricle supporting cells[r1]

### Gallus gallus · Basilar papilla (sisomicin ablation / 96 h PST)
- **RNA** (`Smart-seq2`): these cells are the regenerative source for new basilar-papilla hair cells, contributing via cell-cycle re-entry or direct transdifferentiation[r1]; a subset of nascent hair cells ([[nascent_regenerated_hair_cell_type2_like]]) still clusters with them, indicating retained supporting-cell transcriptional features early after ablation[r1]

## Distinguishing

- **vs [[utricle_supporting_cell]]**: both share a common hair-cell/supporting-cell progenitor lineage and the `SOX2+` gate, but basilar-papilla SC carry 186 enriched genes against utricle SC's 55 and lack the resolved striolar-versus-general substructure of the utricle (U.S1/U.S2/U.S3)[r1].
- **vs [[bp_hair_cell_mature]]**: supporting cells are `-MYO7A` and `-TMEM255B` immunonegative, and lack the auditory sialylation signature (`TRIM2`, `CA2`, `ST3GAL1`)[r1].
- **vs [[nascent_regenerated_hair_cell_type2_like]]**: nascent hair cells acquire `TMEM255B`/`MYO7A` and the vestibular module (`NREP`, `CALB2`, `SYN3`, `CRABP1`); early progenitors that retain SC features are the genuine overlap zone and cannot be assigned by clustering alone[r1].

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. | year: 2025 | if: 4.6 | weight: 4.1

## Notes

- **Stated limitation**: the supporting-cell comparison is shallow — small cell numbers and few discriminating genes; the 186-vs-55 asymmetry should be read as a directional hint, not a robust molecular inventory[r1].
- Avian supporting cells, unlike mammalian ones, remain competent to regenerate hair cells throughout life; this page covers the auditory epithelium only — the vestibular counterpart is [[utricle_supporting_cell]].