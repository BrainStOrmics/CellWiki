---
id: intestinal_enterocyte
type: cell_identity
granularity: cell_type
title: Small Intestinal Enterocyte
aliases: [Enterocyte, Absorptive enterocyte, Intestinal absorptive cell, IH mature enterocyte, IH immature enterocyte]
cl_id: CL:0000584
parent: epithelial_cell
confused_with: [intestinal_stem_cell_lgr5, intestinal_goblet_cell, intestinal_paneth_cell, colonocyte]
core_signature:
  rna:
    pos: [Krt20, Alpi, Fabp1, Fabp2, Slc5a1, Apoa1]
    neg: [Lgr5, Mki67, Lyz1, Muc2]
  protein:
    pos: [CD24a]
---

# Small Intestinal Enterocyte

> The absorptive lineage of the small intestinal epithelium — called **enterocyte** here (paper cluster prefix `IH` = "intestinal, high" absorptive) — occupying the villus; a single continuous maturation series rather than discrete types.

## Contexts

### Mus musculus · Small intestine (normal)
- **RNA** (`10x 3' droplet`): 7 clusters ordered along diffusion-map DC-1/DC-3 as **stem → progenitor → immature enterocyte → mature enterocyte**; mature clusters are marked by `+Alpi`, `+Fabp1`, `+Fabp2`, `+Slc5a1`, `+Apoa1`, `+Krt20`, with `lo:Lgr5`, `lo:Mki67`[r1].
- **RNA** (`10x 3' droplet`): Absorptive-lineage transcriptional regulators recovered — known `Sox4` plus novel `Batf2`, `Mxd3`, `Foxm1`[r1].
- **RNA** (`SMART-Seq2`, CD24a⁺ full-length validation): maturing enterocyte clusters confirmed in 1,522 plate-based profiles; `Alpi`/`Fabp1` retain same ordering along maturation[r1].
- **RNA** (`10x 3' droplet`, regional arm): proximal (duodenum/jejunum) vs distal (ileum) mature enterocytes are transcriptionally distinct, 1,041 cells, FDR < 0.05; jejunum spans the proximal/distal midpoint (mixed regional identity)[r1].
- **RNA** (`10x 3' droplet`, regional arm): region-associated transcription factors — known `Gata4`, `Nr1h4` plus novel `Creb3l3`, `Jund`, `Osr2`, `Nr1i3`[r1].
- **Spatial** (`smFISH`): regional axis validated in situ — `Lct` proximal, `Fabp6` distal; jejunum shows both[r1].

### Mus musculus · Small intestine (primary survey / low-crypt dissociation)
- **RNA** (`10x 3' droplet`): Mature enterocytes are **systematically under-represented** because post-mitotic enterocytes undergo anoikis during crypt-enriched dissociation ([[intestinal_large_cell_enriched_epithelial_sort]])[r1].

### Mus musculus · Small intestine (*Salmonella enterica* SL1344, 48 h)
- **RNA** (`10x 3' droplet`): Enterocyte-intrinsic induced program of 40 genes, 65% *Salmonella*-specific, including `+Nlrp6`; distal-enterocyte `+Saa1`, `+Saa2` induction; pan-epithelial `+Reg3b`, `+Reg3g` (see [[salmonella_pan_epithelial_reg_antimicrobial_induction]])[r1].
- **Composition** (`Wald test on per-mouse frequencies`): mature enterocytes **expand 13.1% → 21.7%** of IECs while TA and stem fall (see [[pathogen_specific_vs_shared_iec_inflammatory_module]])[r1].

### Mus musculus · Small intestine (*Heligmosomoides polygyrus*, day 3 / day 10)
- **Composition**: Enterocyte fraction **decreases** while secretory lineages (goblet, tuft) expand [r1].

## Distinguishing

- **vs [[intestinal_stem_cell_lgr5]]**: continuous maturation series shares markers; `Lgr5`-EGFP-high / `Mki67+` / `Olfm4`-hi identifies stem, mature enterocytes are `+Alpi`, `+Fabp1`, `+Krt20`, `lo:Lgr5`, `lo:Mki67`[r1].
- **vs [[intestinal_goblet_cell]]** / **[[intestinal_paneth_cell]]**: secretory lineages carry `Muc2`/`Klf4` (goblet) or `Lyz1`/`Defa` (Paneth); enterocytes are `-Muc2`, `-Lyz1`, `-Defa`[r1].
- **vs colonocyte**: regional markers (`Lct` proximal, `Fabp6` distal) are small-intestine-specific and should not be transferred to large intestine.
- **Jejunum caution**: jejunal enterocytes are a **proximal/distal midpoint** — do not assign a single regional identity to jejunum[r1].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Hervieu, A., Denefel, K., Avraham-Davidi, I., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **Anoikis sampling bias**: crypt-enriched dissociation means observed enterocyte proportions are not tissue abundance; mature-enterocyte frequencies are depressed in the primary survey ([[intestinal_large_cell_enriched_epithelial_sort]]).
- 1,041 cells used for the proximal/distal comparison (FDR < 0.05); regional and infection arms rest on **n = 2 mice per arm**.
- `granularity: cell_type` retained for the lineage page; the 7 maturation clusters are treated as an **intercellular trajectory** rather than 7 separate types (see [[negative_binomial_sampling_power_model_iec]] for detection limits).
- Regional identity of enterocytes is **imprinted at the stem level** ([[intestinal_stem_cell_lgr5]]: `Gkn3` proximal / `Bex1` distal) and is not acquired post-mitotically — inference is based on diffusion-map separation, not lineage tracing[r1].