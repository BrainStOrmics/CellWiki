---
id: intestinal_large_cell_enriched_epithelial_sort
type: assay
title: Large-Cell-Enriched Intestinal Epithelial Sort
modality: rna
aliases: [Large-cell sort, SSC/FSC Paneth-enriched sort, CD24+/c-Kit+ epithelial sort]
---

# Large-Cell-Enriched Intestinal Epithelial Sort

> Flow-cytometric enrichment of the large-cell fraction (high SSC/FSC, `CD24+`/`c-Kit+`) of dissociated intestinal epithelium, recovering Paneth cells at 13.9% instead of the 3.6% obtained with standard dissociation and sorting.

## Detection Biases

- **Composition of the two protocols**: large-cell-enriched sorts yield 1,449 Paneth cells out of 10,396 cells (13.9%) versus 3.6% in standard epithelial sorts — a ~4-fold recovery gain [r1].
- **Counteracting bias**: standard intestinal dissociation is crypt-enriched because post-mitotic mature enterocytes undergo anoikis, so mature [[intestinal_enterocyte]] states are under-represented in default atlases; the large-cell gate partially restores the balance at the Paneth end [r1].
- **Size-based selection**: gating on SSC/FSC selects large granule-rich cells, which also biases toward Paneth and against small lymphocytes and EEC [r1].
- **Marker choice**: `CD24+`/`c-Kit+` epithelial gating keeps the sort epithelial-specific but does not by itself separate Paneth from other large epithelial cells [r1].

## QC & Artifact Signals

- **Frequency, not program**: the sort changes measured frequencies, so Paneth expansion claims must be confirmed in sorted material rather than in standard dissociations [r1].
- **Granule-associated transcripts**: Paneth granule contents (`Lyz1`, `Defa` family) are abundant and prone to ambient bleed into neighbouring droplets; screen for `Lyz1`/`Defa`-positive non-Paneth clusters (and for EEC doublets carrying the same signature) [r1].
- **Doublets with EEC**: 16 `Chga`/`Chgb+` clusters co-expressing `Lyz1`/`Defa5`/`Defa22` were removed as Paneth–EEC doublets in the EEC analysis [r1].
- **Differential recovery is expected**: do not compare cell-type proportions between standard and large-cell-enriched libraries as if they were the same assay [r1].

## Cross-modal Alignment

- Used to confirm the *Salmonella*-induced Paneth expansion (2,029 cells, n = 4 mice) and to resolve the two regional Paneth subsets (Paneth-1 ileum-enriched, Paneth-2 duodenum/jejunum-enriched) [r1].
- Pair with [[intestinal_paneth_cell]] marker panels (`Lyz1`, `Defa`, `Mptx2`, `Klf15`) and with [[negative_binomial_sampling_power_model_iec]] when asking whether a rare type was truly absent or simply under-sampled [r1].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- The 13.9% vs 3.6% Paneth comparison is the headline validation that intestinal IEC atlases under-sample Paneth cells unless size-selected [r1].
- Applies to droplet-based scRNA-seq workflows; the reporter/reporter-negative gating strategy is described on [[haber2017_mouse_small_intestinal_epithelium_atlas]] [r1].