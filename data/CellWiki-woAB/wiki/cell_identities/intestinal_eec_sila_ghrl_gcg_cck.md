---
id: intestinal_eec_sila_ghrl_gcg_cck
type: cell_identity
granularity: cell_type
title: SILA Enteroendocrine Subset (Cck+ Ghrl+ Gcg+)
aliases: [SILA, SILA EEC, Cck+Ghrl+Gcg+ EEC, Gal+ EEC, Gpr119-high EEC]
cl_id: CL:0000164
parent: intestinal_enteroendocrine_cell
confused_with: [intestinal_eec_gip_ffar4_sik, intestinal_eec_progenitor_neurog3]
core_signature:
  rna:
    pos: [Cck, Ghrl, Gcg, Gal, Gpr119]
    neg: [Pyy]
  protein:
    pos: [ChgA]
---

# SILA Enteroendocrine Subset (Cck+ Ghrl+ Gcg+)

> Mature EEC subset that is **triple-positive** for `Cck`, `Ghrl` and `Gcg` — the clearest single demonstration that classical hormone taxonomy does not partition EEC clusters (see [[intestinal_eec_hormone_agnostic_taxonomy]]).

## Contexts

### Mus musculus · Small intestine (normal)
- **RNA** (`10x 3' droplet`, 533 EECs): `+Cck`, `+Ghrl`, `+Gcg`, `+Gal`; `Pyy` negative[r1].
- **Spatial** (`smFISH`, inset ×5): `Cck`/`Ghrl`/`Gcg` **triple co-expression validated** within single cells[r1].
- **RNA** (`10x 3' droplet`, GPCR mapping): `Gpr119` **highest in SILA** among EEC subsets — the oleoylethanolamide sensor[r1].
- **RNA** (`10x 3' droplet`): `Gal` marks SILA within the SILA supertype[r1].

### Mus musculus · Small intestine (regional — duodenum / jejunum / ileum)
- **RNA** (`10x 3' droplet`, chi-square): `Ghrl`/`Gcg` **proximal-enriched** (duodenum/jejunum), FDR < 0.25 — a directional trend, not a tight threshold[r1].
- **Discrimination from ileal subsets**: `Pyy`-expressing ileal subsets (SIL-P, SIK-P) are separated from duodenal SILA; do not merge them on shared `Cck` (see [[intestinal_eec_gip_ffar4_sik]])[r1].

## Distinguishing

- **vs [[intestinal_eec_gip_ffar4_sik]] (SIK / SIK-P)**: SIK subsets are `Ffar4`-high and `Ffar2`-absent, with `Gip`; SILA is `Gpr119`-highest, `Ffar4`-low, and carries `Ghrl`/`Gcg`[r1].
- **vs [[intestinal_eec_progenitor_neurog3]] (Prog-A)**: Prog-A is also `Ghrl`⁺ but retains stem genes (`Slc12a2`, `Ascl2`, `Axin2`) and `Neurog3`; SILA is a mature subset and additionally `Cck`⁺/`Gcg`⁺[r1].
- **Hormone-name pitfall**: `Cck` is expressed in **5** mature subsets and `Sct` in **all** mature subsets — a `Cck`⁺ cell is **not** automatically SILA.

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Hervieu, A., Denefel, K., Avraham-Davidi, I., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **Novel subset cutting across traditional hormone taxonomy** — SILA was defined by TF/signature clustering, then hormone co-expression was read off it; smFISH triple-coexpression (inset ×5) is the key validation.
- Regional enrichment rests on **n = 2 mice per segment** and a lenient FDR < 0.25 — report as a trend only.
- `Gpr119`-highest status makes SILA the candidate oleoylethanolamide-sensing EEC of the proximal small intestine (inference from expression, no functional assay here).
- `Gal` is a useful secondary marker for SILA inside its supertype, but the primary gate is the `Cck`/`Ghrl`/`Gcg` triple.