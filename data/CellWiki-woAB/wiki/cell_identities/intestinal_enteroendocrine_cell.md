---
id: intestinal_enteroendocrine_cell
type: cell_identity
granularity: cell_type
title: Intestinal Enteroendocrine Cell (EEC)
aliases: [Enteroendocrine cell, EEC, Intestinal EEC, ChgA+ EEC, Chga+ enteroendocrine]
cl_id: CL:0000164
parent: epithelial_cell
confused_with: [intestinal_tuft_cell, intestinal_goblet_cell, intestinal_paneth_cell, intestinal_enterochromaffin_cell]
core_signature:
  rna:
    pos: [Chgb, Chga, Neurod1, Sox4, Neurog3]
    neg: [Muc2, Lyz1, Defa, Fabp1]
  protein:
    pos: [ChgA]
---

# Intestinal Enteroendocrine Cell (EEC)

> Hormone-secreting, chemosensory cell of the small intestinal epithelium. **12 clusters** = 4 precursors (`Neurog3`/`Neurod1`/`Sox4`) + 8 mature subsets; the classical hormone-based **S/I/L/K** taxonomy is revised (see [[intestinal_eec_hormone_agnostic_taxonomy]]).

## Contexts

### Mus musculus · Small intestine (normal)
- **RNA** (`10x 3' droplet`, 533 EECs after doublet removal; 553 pre-doublet, n = 8 mice): pan-EEC `+Chga`, `+Chgb`, `+Neurod1`, `+Sox4`, `+Neurog3` subset; `-Muc2`, `-Lyz1`, `-Fabp1`[r1].
- **RNA** (`10x 3' droplet`): **every EEC subset enriches >10 GPCRs**, including the bile-acid receptor `Gpbar1` and `Gpr119`[r1].
- **RNA** (`10x 3' droplet`, subtype-enriched genes at FDR < 0.01): canonical hormones **span multiple clusters** — `Sct` in **all** mature subsets, `Cck` in **5** — so hormone names cannot substitute for cluster identity (see [[intestinal_eec_hormone_agnostic_taxonomy]])[r1].
- **Spatial** (`smFISH`): subset hormones validated in situ — `Gal`→SILA, `Nts`→SIN, `Nucb2` (Nesfatin-1)→SA, `Iapp`/`Sst`→SAKD; `Reg4`/`Tph1` with `ChgA` for the two enterochromaffin subsets[r1].
- **Droplet QC**: 16 `Chga`/`Chgb`⁺ `Lyz1`/`Defa`⁺ **doublets** (EEC × Paneth) removed before analysis — expect such doublets in other droplets datasets[r1].

### Mus musculus · Small intestine (regional — duodenum / jejunum / ileum)
- **RNA** (`10x 3' droplet`, chi-square): subset regional distribution differs across segments — `Ghrl`/`Gcg` proximal-enriched (FDR < 0.25), `Pyy` ileal-enriched (FDR < 0.1); segment-level FDR values are 0.25 / 0.1 / 0.01 depending on the comparison[r1].

### Mus musculus · Small intestine (pathogen challenge)
- **RNA**: EECs are not a reported component of the pathogen-specific compositional shifts; their GPCR-rich chemosensory identity is described only in homeostasis[r1].

## Subtype Index

- **Progenitors**: [[intestinal_eec_progenitor_neurog3]] (4 clusters: Prog-A `Ghrl`⁺, Prog-early/mid/late).
- **Mature subsets (8)**: [[intestinal_eec_sila_ghrl_gcg_cck]] (SILA, `Cck`/`Ghrl`/`Gcg` triple-positive), [[intestinal_eec_gip_ffar4_sik]] (SIK / SIK-P, `Ffar4`-high), [[intestinal_enterochromaffin_cell]] (EC) and [[intestinal_enterochromaffin_reg4]] (EC-Reg4).
- **Taxonomy revision**: [[intestinal_eec_hormone_agnostic_taxonomy]].

## Distinguishing

- **vs [[intestinal_tuft_cell]]**: both are chemosensory with >10 enriched GPCRs; tuft cells are `Dclk1+`, `Il25+`, `Trpm5+` and `-Chga`/`-Chgb`[r1].
- **vs [[intestinal_goblet_cell]]** / **[[intestinal_paneth_cell]]**: EEC are `-Muc2`, `-Lyz1`, `-Defa`; the `Chga`⁺`Lyz1`⁺ co-expression seen in droplets is a **doublet** artefact, not a hybrid cell[r1].
- **vs EC subsets**: enterochromaffin cells are a daughter pair — see [[intestinal_enterochromaffin_cell]].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Hervieu, A., Denefel, K., Avraham-Davidi, I., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **Doublet hygiene**: 16 `Chga`/`Chgb`⁺ `Lyz1`/`Defa`⁺ doublets were removed (553 → 533 EECs); large-cell-enriched sorts will inflate such doublets because Paneth cells are enriched ([[intestinal_large_cell_enriched_epithelial_sort]]).
- Regional distribution tests are **n = 2 mice per segment** and the FDR values (0.25 / 0.1 / 0.01) span weak to strong — only `Pyy` ileal enrichment and the `Ghrl`/`Gcg` proximal trend are reportable, and both are provisional.
- Rare-subset inference is bounded by the sampling model: EEC subsets well below 0.75% prevalence fall under the detection floor without enrichment ([[negative_binomial_sampling_power_model_iec]]).
- GPCR chemosensing map (subset-level): `Ffar1` highest in SIN and `Cck`⁺ subsets; `Ffar4` highest in the GIP subsets ([[intestinal_eec_gip_ffar4_sik]]); `Gpr119` highest in SILA ([[intestinal_eec_sila_ghrl_gcg_cck]]); `Ffar2` in progenitors and EC, **absent** in GIP cells.