---
id: brain_mural_sma_acta2_cell
type: cell_identity
granularity: cell_type
title: Vascular Smooth Muscle (SMA) Mural Cell — Adult Mouse Brain
aliases: [SMA cell, Mural cell SMA, Acta2+ mural cell, Vascular smooth muscle cell (brain), Mural cluster 1 Aldh1a1+]
cl_id: CL:0000192
parent: smooth_muscle_cell
confused_with: [pericyte, fibroblast]
core_signature:
  rna:
    pos: [Acta2, Myl9, Tagln, Aldh1a1, Rgs5]
    neg: [Vtn, Kcnj8, Abcc9, Art3, Pecam1, Cldn5]
---

# Vascular Smooth Muscle (SMA) Mural Cell — Adult Mouse Brain

> Contractile mural cell of larger-caliber cerebral vessels (arterioles/arteries and veins); in the adult mouse brain atlas it forms the `Acta2`-high arm of a **continuous `Rgs5` ↔ `Acta2` gradient** rather than a discrete cluster boundary.

## Contexts

### Mus musculus · Brain (normal, adult P60-70)
- **RNA** (`Drop-seq`, 9-region atlas): +Acta2[r1], +Myl9[r1], +Tagln[r1], lo:Vtn[r1], -Pecam1[r1], -Cldn5[r1]
- **RNA** (`Drop-seq`, mural partition): subclass of the mural class (n = 4,713 cells, 7 subclusters, 7 ICs); **IC 13** encodes the pericyte↔SMA axis[r1]
- **RNA** (`Drop-seq`, transitional arm): subcluster 1 co-expresses `Rgs5` + `Acta2` and is marked by **+Aldh1a1**[r1]
- **Spatial** (`ISDbrain` / on-slide validation): SMA-high cells track larger vessels; `Acta2` signal varies between venous and arterial segments[r1]

## Distinguishing

- **vs [[pericyte]]**: pericytes are `+Vtn` (strongest pericyte marker), `+Kcnj8`, `+Abcc9`, `+Art3` and `lo:Acta2`; SMA cells are `hi:Acta2/+Myl9/+Tagln` and `lo:Vtn`[r1]. **The axis is graded** — `Acta2` alone is neither necessary nor sufficient, because capillary pericytes can be `Acta2+` on venous segments[r1]. Resolve ambiguous cells with `Vtn`/`Kcnj8`/`Abcc9` rather than by `Acta2` threshold.
- **vs [[brain_fibroblast_like_ecm_collagen]]**: both sit in the perivascular space, but fibroblast-like cells are `+Col1a1/+Col3a1/+Col4a1/+Dcn` and `-Acta2/-Tagln`[r1].
- **Transitional state**: `Rgs5` + `Acta2` double-positive, `Aldh1a1`-marked cells (subcluster 1) should be annotated as pericyte-to-SMA transitional rather than assigned forcibly to either pole[r1].

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular Diversity and Specializations among the Cells of the Adult Mouse Brain. Cell, 174(4), 1015-1030. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **Annotation pitfall (graded boundary)**: Saunders 2018 explicitly frames the pericyte/SMA distinction as a gradient — `Acta2` expression varies by vessel segment (venous vs arterial) — so a categorical `Acta2` cutoff will misassign mural cells. Prefer the `Vtn` vs `Acta2` dosage ratio plus `Kcnj8/Abcc9/Art3` for pericytes[r1].
- **Coverage caveat**: mural cells are a small class in this Drop-seq atlas (n = 4,713 of 690,207 cells); the 7 subclusters were resolved from 7 ICs, so fine arterial/venous mural substructure is likely under-sampled[r1].
- Canonical ontology anchor `CL:0000192` is used via `parent: smooth_muscle_cell`; the brain-specific prefix identifies this as the atlas-derived cerebral mural arm rather than a systemic vascular smooth muscle cell.