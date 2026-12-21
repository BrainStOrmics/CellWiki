---
id: macro_apoc1
type: cell_identity
granularity: cell_state
title: APOC1+ Perineural Macrophage
aliases: [M09_Macro-APOC1, M09, APOC1+ macrophage, APOC1+ perineural macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_nlrp3_il1b, macro_lyve1_resident, spp1_macrophage]
core_signature:
  rna:
    pos: [APOC1, APOE, CD68, C1QA, TGFB1]
    neg: [LYVE1, FOLR2, S100A8]
  protein:
    pos: [CD68]
    neg: [CD3]
---

# APOC1+ Perineural Macrophage

> Lipid-associated perineural macrophage (`APOC1+ APOE+`) that expands around **invaded** nerves, is enriched in high-NI tumors, and acts as a **minor** contributor to the perineural TGFβ1 pool.

## Contexts

### Homo sapiens · Pancreas (PDAC / invaded nerve)
- **RNA** (`10x 3' scRNA-seq`): +APOC1[r1], +APOE[r1], +CD68[r1], +C1QA[r1], +TGFB1[r1], -LYVE1[r1], -S100A8[r1]
- **Nerve-spot composition** (`RCTD` deconvolved Visium): **~1% in non-invaded → ~6% in invaded** nerve spots (share of the nerve-associated myeloid compartment)[r1]
- **Ligand readout**: **minor `TGFB1` contributor** relative to [[macro_nlrp3_il1b]] (~60% of cells, avg 1.0) and [[mycaf_mmp11_tgfb_source]] (~25% of cells by proportion; 40%, 0.6)[r1] — see [[tgfb1_nerve_invasion_axis]]
- **Niche**: enriched in the invaded-nerve neighbourhood together with `M07_Macro-NLRP3`, `M11_Neutrophil-CXCL8`, `M10_Macro-SPP1`, `M12_Myeloid-proliferating-MKI67`, `F01_myCAF-MMP11`, `F03_tCAF-MME`, `F08_pro-mCAF-IGFBP5`; the `N05_CAF-enriched` niche rises toward invaded nerves[r1]

### Homo sapiens · Pancreas (PDAC / high-NI TME)
- **RNA** (`10x 3' scRNA-seq`): *inherits Pancreas (PDAC / invaded nerve)* — **high-NI-enriched** myeloid state in `Ro/e` TME association[r1]
- **Co-occurrence module** (`Spearman > 0.6`): grouped with [[macro_nlrp3_il1b]] and activated T cells in the activated-T/macrophage co-occurrence module (as opposed to the progenitor/DPT CAF–stellate–endocrine–acinar module)[r1]

## Distinguishing

- **vs [[macro_nlrp3_il1b]]**: both are invaded-nerve/high-NI macrophages, but the NLRP3+ state is the dominant macrophage `TGFB1` source and carries the `+IL1B` inflammasome axis, whereas [[macro_apoc1]] is lipid-associated (`+APOC1/+APOE`) with only minor `TGFB1`[r1].
- **vs [[macro_lyve1_resident]]**: the resident state is `+LYVE1/+FOLR2` and dominates **non-invaded** nerves (~85%); [[macro_apoc1]] is `-LYVE1` and rises only in invaded nerves (~1% → ~6%)[r1].
- **vs [[spp1_macrophage]]**: `M10_Macro-SPP1` carries the `+SPP1/+TREM2` phagocytic program and constitutes ~30% of invaded nerve-spot myeloid cells; [[macro_apoc1]] is a smaller state, but note **APOC1 is also part of the canonical `SPP1+` TAM signature in colorectal cancer** — do not use `APOC1` alone to separate them[r1,r2].
- **vs [[macrophage]] (generic gate)**: `+CD68/+C1QA/+APOE/+MRC1` still hold; this page is an activated perineural `cell_state`, not a lineage[r1,r2].

## Annotation Pitfalls

- **`APOC1` is a shared lipid/TAM marker**: it is high in `SPP1+` TAMs in other tumor types[r2] and in some lipid-loaded macrophages; perineural assignment requires the nerve-spot context (`Schwann`-signature positive spots) or deconvolution, not the marker alone[r1].
- **Minor contributor ≠ negligible**: the "minor TGFB1 contributor" statement is about the **share of `TGFB1`+ cells**; the authors do not report an absolute per-spot TGFβ1 output for this cluster, so its relative weight cannot be recomputed from the text[r1].
- **Compositional percentages**: ~1% → ~6% is within the myeloid fraction of nerve spots; absolute density changes also depend on total macrophage infiltration, which itself changes[r1].
- **Ambient lipid-gene bleed**: `APOE`/`APOC1` are among the most abundant transcripts in pancreas-associated lipid-rich tissue and can raise apparent positivity through ambient RNA (see [[scrna_10x_3p]])[r1].
- **Trajectory placement is not established**: unlike [[macro_lyve1_resident]], this state has no assigned position in the `LYVE1 → SPP1` velocity/PAGA trajectory; its origin (resident conversion vs recruitment) is untested[r1].

## References

- [r1] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`[r3]. Modelled as a `cell_state` of [[macrophage]] (`parent: macrophage`).
- **Synthesis position**: part of the **invaded-nerve myeloid expansion set** ([[macro_nlrp3_il1b]], [[macro_apoc1]], M11 neutrophils, [[spp1_macrophage]], M12 proliferating myeloid) that replaces the resident [[macro_lyve1_resident]]-dominated compartment as the nerve–TLS niche atrophies[r1].
- Cohort-level context (25 treatment-naive PDAC, 8 low-NI / 17 high-NI, 62 samples): [[pdac_neural_invasion_cohort]]. Spatial toolchain: [[rctd_deconvolution]].