---
id: nascent_regenerated_hair_cell_type2_like
type: cell_identity
granularity: cell_state
title: Nascent / Regenerated Hair Cell (Type-II-Utricle-Like Plastic State; NREP+ CALB2+ SYN3+ CRABP1+ EYA1+)
aliases: [BP.96hPST, U.S6, cluster 5, cluster 7, differentiating hair cell, regenerating hair cell, nascent hair cell, regenerating BP hair cell]
cl_id: CL:0000424
parent: avian_sensory_hair_cell
confused_with: [bp_hair_cell_mature, utricle_hair_cell_type2_extrastriolar, utricle_hair_cell_type2_striolar, basilar_papilla_supporting_cell, utricle_supporting_cell]
core_signature:
  rna: { pos: [TMEM255B, NREP, CALB2, SYN3, CRABP1, EYA1], neg: [KCNQ5, SYT12] }
---

# Nascent / Regenerated Hair Cell (Type-II-Utricle-Like Plastic State)

> Organ-independent, transient **cell state** through which regenerating auditory (basilar papilla) hair cells and homeostatic vestibular (utricle) turnover hair cells both pass. Transcriptomically it is **utricle type-II-like**, not mature basilar-papilla-like.

## Contexts

### Gallus gallus · Basilar papilla (sisomicin ablation / 96 h PST)
- **RNA** (`Smart-seq2`): state label **BP.96hPST** (cluster 7); +TMEM255B[r1], +NREP[r1], +CALB2[r1], +SYN3[r1], +CRABP1[r1], +EYA1[r1], transient +CREB5[r1], +BCL11A[r1], +HMGB2[r1], -KCNQ5[r1], -SYT12[r1]
- **Spatial** (`HCR in situ`, 7 d PST): re-expression of the utricle-type-II genes `NREP`, `CALB2`, `SYN3`, `CRABP1` in regenerating basilar-papilla hair cells is HCR-validated[r1]
- **Kinetics**: first detectable ~96 h after sisomicin, when ABR is still absent; hearing recovers over ~5 weeks[r1]
- **Composition caveat**: only **26 genes** shared with mature basilar-papilla hair cells; **35 genes** overlap the utricle-HC-enriched set; a subset of these nascent cells still clusters with basilar-papilla supporting cells, i.e. early progenitors retain supporting-cell transcriptional features[r1]

### Gallus gallus · Utricle (normal turnover)
- **RNA** (`Smart-seq2`): state label **U.S6** (differentiating hair cell) collapses with BP.96hPST into the single shared **cluster 5**[r1]
- **Within-cluster DE**: near-identical between organs — only `VIM` (utricle-type) versus `NR2F2`, `GATA3`, `S100A1` (BP-type)[r1]

### Gallus gallus · Utricle (sisomicin ablation / 3 wk PST)
- **Spatial** (`HCR in situ` + `immunostaining`): TMEM255B+ / CALB2+ hair cells reappear by 3 weeks; extrastriolar regenerates carry the CABP1+ type II profile; striolar regenerates remain SOX2-positive with no KCNQ5/SYT12 (see [[utricle_hair_cell_type2_striolar]])[r1]

## Distinguishing

- **vs [[bp_hair_cell_mature]]**: mature auditory hair cells are `+TRIM2`, `+CA2`, `+ST3GAL1`, `+NR2F2`, `+GATA3`, `+S100A1`, `+BMP4` and HCR-negative for `CALB2`, `SYN3`, `RASD2`, `CRABP1`, `NREP`, `VIM`; the nascent state inverts this — it activates the vestibular module and lacks the auditory sialylation signature[r1]. Only 26 genes are shared with the mature BP state[r1].
- **vs [[utricle_hair_cell_type2_extrastriolar]]**: in hierarchical clustering the nascent state sits **closest to extrastriolar type II** and shares `NREP`, `CALB2`, `SYN3`, `CRABP1`; it is distinguished by transient `EYA1`, `CREB5`, `BCL11A`, `HMGB2` and by the absence of a settled mature type-II location program[r1].
- **vs [[utricle_hair_cell_type2_striolar]]**: a minority of *mature* striolar type II cells also fall in the shared cluster 5; genuine nascent cells are resolved by proliferative/regeneration markers (`HMGB2`) and by experimental context (post-ablation or homeostatic turnover) rather than by cluster membership alone[r1].
- **vs [[basilar_papilla_supporting_cell]] / [[utricle_supporting_cell]]**: nascent cells re-express `TMEM255B`/`MYO7A` and lose epithelial supporting-cell identity (`SOX2`-retaining progenitors are the exception; `U.S3` differentiating supporting cells transiently share features with this state)[r1].

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. | year: 2025 | if: 4.6 | weight: 4.1

## Notes

- **Why this matters**: the shared state reframes the avian "regeneration program" as re-accessing a conserved vestibular ground-state hair-cell transcriptome rather than a basilar-papilla-specific repair script. It also rationalizes the regeneration phenotype: newly formed striolar hair cells are type II (SOX2+, KCNQ5−, SYT12−; MYO1H domain enlarged) and type I diversification fails, matching the persistent vestibular dysfunction at 3–4 weeks[r1].
- **State, not type**: model this as a `cell_state` — the same cells are expected to exit toward organ-appropriate mature identities. Whether the utricle route later converts type II → type I is unverified over the long term[r1].
- **Gap**: no scRNA-seq exists for cristae, saccule or lagena, so the "vestibular ground state" claim currently rests on the utricle alone[r1].