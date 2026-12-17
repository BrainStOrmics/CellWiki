---
id: macro_nlrp3_il1b
type: cell_identity
granularity: cell_state
title: NLRP3+ IL1B-High Perineural Macrophage
aliases: [M07_Macro-NLRP3, M07, NLRP3+ macrophage, IL1B-high perineural macrophage, Inflammatory perineural macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_apoc1, macro_lyve1_resident, spp1_macrophage, neutrophil]
core_signature:
  rna:
    pos: [NLRP3, IL1B, TGFB1, CD68, C1QA]
    neg: [LYVE1, FOLR2]
  protein:
    pos: [CD68]
    neg: [CD3]
---

# NLRP3+ IL1B-High Perineural Macrophage

> Inflammatory perineural macrophage defined by `NLRP3` and high `IL1B`, and the **strongest macrophage source of `TGFB1`**; it appears essentially only around **invaded** nerves and co-occurs with Th17-like CD4 T cells.

## Contexts

### Homo sapiens · Pancreas (PDAC / invaded nerve)
- **RNA** (`10x 3' scRNA-seq`): +NLRP3[r1], +IL1B[r1], +CD68[r1], +C1QA[r1], -LYVE1[r1], -FOLR2[r1]
- **Ligand readout**: **highest `TGFB1` level among all macrophage subsets** — ~60% of cells `TGFB1`+, average expression ~1.0[r1] (see [[tgfb1_nerve_invasion_axis]])
- **Nerve-spot composition** (`RCTD` deconvolved Visium): **~0% in non-invaded → ~3% in invaded** nerve spots (fraction of the macrophage/monocyte compartment)[r1]
- **Functional program** (`GO`/enrichment): positive regulation of **inflammatory response**; high `IL1B`[r1]
- **Spatial niche** (`MISTy` / juxta-neural windows): enriched in **invaded nerves** and in the juxta-neural spot layers around them; neighbourhoods around invaded nerves are dominated by IL-1, IL-10, TGFβ, GALECTIN, ANNEXIN, SEMA3, BMP, WNT, HGF, EGF, SPP1, MIF signalling[r1]
- **Cell–cell communication** (`CellChat`): strong **TGFβ signalling toward [[schwann_tgfbi_transforming]]** (`S02_Schwann-TGFBI`)[r1]

### Homo sapiens · Pancreas (PDAC / high-NI TME)
- **RNA** (`10x 3' scRNA-seq`): *inherits Pancreas (PDAC / invaded nerve)* — enriched in **high-NI** tumors by `Ro/e` association[r1]
- **Co-occurrence module** (`Spearman > 0.6`): positive link to [[cd4_th17_like_ccr6]] (`T11_CD4_Th17-like-CCR6`); the module comprises NLRP3/APOC1 macrophages plus activated T cells, distinct from the progenitor-CAF/stellate/endocrine/acinar module[r1]

## Distinguishing

- **vs [[macro_lyve1_resident]]**: the resident state is `+LYVE1/+FOLR2/-SPP1` and makes up ~85% of non-invaded nerve-spot macrophages; [[macro_nlrp3_il1b]] is `-LYVE1`, `+NLRP3/+IL1B` and is essentially absent from non-invaded nerves[r1].
- **vs [[macro_apoc1]]**: both expand around invaded nerves and both contribute `TGFB1`, but the NLRP3+ state carries the **higher** `TGFB1` burden (~60% of cells, avg 1.0) whereas APOC1+ macrophages are a **minor** contributor (~1% → ~6% of the compartment)[r1].
- **vs [[spp1_macrophage]]**: `M10_Macro-SPP1` is defined by `+SPP1/+TREM2` and a phagocytosis/synapse-pruning program; [[macro_nlrp3_il1b]] is defined by the inflammasome/`IL1B` axis. Both rise around invaded nerves (~8% → ~30% vs ~0% → ~3%) and are listed separately in the invaded-nerve enrichment set[r1].
- **vs [[neutrophil]]** (`M11_Neutrophil-CXCL8`): also co-enriched at invaded nerves, but `+CSF3R/+FCGR3B/+CXCL8` and `-C1QA/-CD68`[r1].

## Annotation Pitfalls

- **NLRP3 is lowly captured**: `NLRP3` is a low-abundance transcript in droplet scRNA-seq (see [[scrna_10x_3p]]); the cluster label `M07_Macro-NLRP3` reflects enriched signal plus the `+IL1B` inflammatory program, and single-cell `NLRP3` zeros should not be read as absence[r1].
- **Inflammasome activation is not measured**: no caspase-1 activity, IL-1β protein, or pyroptosis readout was performed; "NLRP3+ IL1B-high" is a transcriptional state, not evidence of assembled inflammasome[r1].
- **`TGFB1` percentages are within-macrophage**: "~60% of cells, avg 1.0" is the share of `TGFB1`+ cells **among this cluster**, not of all cells in the nerve; ductal cells are near-zero for `TGFB1`[r1].
- **Spearman co-occurrence is not physical contact**: the >0.6 M07–T11 link is abundance co-variation across spots/samples in the co-occurrence network, not a ligand–receptor pair or adjacency measurement[r1].
- **`Ro/e` enrichment is association, not causation**: high-NI vs low-NI claims (as throughout this cohort) are compositional associations from 25 patients (8 low-NI / 17 high-NI)[r1] — see [[pdac_neural_invasion_cohort]].

## References

- [r1] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`[r3]. Modelled as a `cell_state` of [[macrophage]] (`parent: macrophage`).
- **Synthesis position**: together with [[mycaf_mmp11_tgfb_source]], this state forms the **TGFβ1 supply arm** of neural invasion — TGFβ1 converts myelinating [[schwann_abca8_myelinating]] into [[schwann_tgfbi_transforming]] (high signature → worse OS in TCGA-PDAC) and enables the [[schwann_serpina3_repair_like]] repair-like expansion[r1].
- Predicted partner T-cell state is [[cd4_th17_like_ccr6]]; the myeloid pair member [[macro_apoc1]] completes the invaded-nerve myeloid expansion set together with [[spp1_macrophage]][r1].
- Spatial toolchain behind the nerve-spot fractions and neighbourhood claims: [[rctd_deconvolution]].