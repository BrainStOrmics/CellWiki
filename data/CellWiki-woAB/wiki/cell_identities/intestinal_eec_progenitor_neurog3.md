---
id: intestinal_eec_progenitor_neurog3
type: cell_identity
granularity: cell_state
title: EEC Progenitor Pool (Neurog3+)
aliases: [EEC precursor, Prog-A, Prog-early, Prog-mid, Prog-late, Neurog3+ EEC precursor]
cl_id: CL:0002495
parent: intestinal_enteroendocrine_cell
confused_with: [intestinal_enteroendocrine_cell, intestinal_stem_cell_lgr5]
core_signature:
  rna:
    pos: [Neurog3, Neurod2, Neurod1, Sox4, Ghrl]
    lo: [Slc12a2, Ascl2, Axin2]
  protein:
    pos: [Chga]
---

# EEC Progenitor Pool (Neurog3+)

> The 4 precursor clusters of the 12 EEC clusters: **Prog-A** (`Ghrl`⁺) and an ordered **Prog-early → Prog-mid → Prog-late** series that loses stem genes and gains pro-endocrine TFs.

## Contexts

### Mus musculus · Small intestine (normal)
- **RNA** (`10x 3' droplet`, 533 EECs): precursors defined by `+Neurog3`, `+Neurod1`, `+Sox4`; `Prog-A` additionally carries `+Ghrl`[r1].
- **RNA** (`10x 3' droplet`, ordering within the series): stem genes `Slc12a2`, `Ascl2`, `Axin2` **decrease** from Prog-early → Prog-mid → Prog-late while `Neurog3`, `Neurod1`, `Neurod2` **increase** — i.e. an interneuron-like pro-endocrine progression[r1].
- **RNA** (`10x 3' droplet`): `Ffar2` expressed in progenitors (and in enterochromaffin cells), **absent** in the GIP subsets (see [[intestinal_eec_gip_ffar4_sik]])[r1].
- **RNA** (`10x 3' droplet`): precursors also enrich >10 GPCRs, as do mature EECs[r1].

### Mus musculus · Small intestine (regional — duodenum / jejunum / ileum)
- **RNA**: precursor clusters do not carry the strong regional hormone skew seen in mature subsets (`Ghrl`/`Gcg` proximal, `Pyy` ileal)[r1].

## Distinguishing

- **vs [[intestinal_enteroendocrine_cell]] (mature)**: precursors are `Neurog3`-hi, retain stem genes (`Slc12a2`, `Ascl2`, `Axin2`) and lack the mature subset hormone/GPCR signature; mature subsets lose `Neurog3` and gain `Sct` (present in **all** mature subsets)[r1].
- **vs [[intestinal_stem_cell_lgr5]]**: ISCs are `Lgr5`-hi, `Olfm4`-hi, `Mki67`⁺; the progenitor pool is `Chga`⁺ and `Neurog3`⁺.
- **vs [[intestinal_eec_sila_ghrl_gcg_cck]]**: Prog-A is `Ghrl`⁺ but is a **precursor**; SILA is a mature triple-positive (`Cck`/`Ghrl`/`Gcg`) subset — do not equate `Ghrl` positivity across the two[r1].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Hervieu, A., Denefel, K., Avraham-Davidi, I., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **4 precursor clusters out of 12 EEC clusters** — i.e. one third of the EEC compartment is non-mature by this annotation; this proportion is sensitive to how the boundary between `Prog-late` and the earliest mature subset is drawn[r1].
- The Progeny ordering (decreasing stem genes / increasing `Neurog3`/`Neurod1`/`Neurod2`) is a **transcriptional gradient**, not lineage-traced timing.
- `Ffar2` presence/absence separates progenitors+EC from GIP subsets and is a useful cross-check when subset assignment is ambiguous.
- Total EEC numerator is small (533 cells over n = 8 mice); per-cluster counts for the progenitors are correspondingly low — power limits apply ([[negative_binomial_sampling_power_model_iec]]).