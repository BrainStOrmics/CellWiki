---
id: microglia
type: cell_identity
granularity: cell_type
title: Microglial Cell
aliases:
- Microglia
- CNS resident macrophage
- allen_whb_microglia
- Human Whole-Brain Microglia (Allen WHB Siletti 2023)
- WHB Microglia
- Siletti 2023 Microglia
cl_id: CL:0000129
parent: myeloid_cell
confused_with:
- macrophage
- monocyte
core_signature:
  rna:
    pos:
    - P2RY12
    - TMEM119
    - CX3CR1
    - AIF1
    - CSF1R
    - TREM2
    - CD74
    - LNCAROD
    - FYB1
    - APBB1IP
    - HLA-DRA
    neg:
    - CD3E
    - GFAP
  protein:
    pos:
    - CD11B
    neg:
    - CD3
  chromatin:
    motifs:
    - SALL1
    - SPI1
---

# Microglial Cell

> Yolk-sac-derived central nervous system resident myeloid cell responsible for synaptic pruning, immune surveillance, and neuroinflammation.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +P2RY12[r1], +TMEM119[r1], +CX3CR1[r1], +AIF1[r1], +CSF1R[r1], +TREM2[r1], -CD3E[r1], -GFAP[r1]
- **Protein** (`CITE-seq/mIHC`): +CD11B[r2], -CD3[r2]
- **Chromatin** (`scATAC`): motif:SALL1[r1], motif:SPI1[r1]

### Mus musculus · Brain (normal, archived fresh-frozen; hippocampus + prefrontal cortex)
- **RNA** (`DroNc-seq` snRNA, adult archival frozen, n=4 mice): microglial nuclei form a **cleanly partitioned non-neuronal cluster** alongside astrocyte / oligodendrocyte / OPC nuclei, at a mean of **1,077 genes/nucleus** for non-neuronal nuclei (vs 1,810 for neurons)[r4]
- **Why this is a nontrivial result**: 1,077 genes is roughly half the whole-cell yield, and microglia are among the lowest-RNA populations in brain — retention of a distinct cluster is direct evidence that nuclear prep does not collapse low-transcript immune nuclei into a debris/unassigned bin[r4]. See [[nuclear_low_rna_non_neuronal_recovery]].
- **Nuclei vs cells readout**: nuclear libraries are 46.2% exonic / 41.8% intronic (vs 75.2% / 9.1% in cells), so microglial transcripts detected in nuclear data skew toward nascent intronic reads[r4]. See [[nuclear_vs_cellular_read_composition]].
- **No dissociation step**: nuclei come straight from frozen tissue, so microglial activation programs cannot be dissection-induced artifacts in this dataset[r4]. See [[dissociation_stress_signature]].
- **Not marker-validated by this study**: the paper reports the microglial *cluster partition* but publishes no microglial marker panel; canonical `P2RY12/TMEM119`-type gating is untouched by this source[r4].

### Homo sapiens · Brain (normal, archived post-mortem GTEx; hippocampus + prefrontal cortex)
- **RNA** (`DroNc-seq` snRNA, 7 frozen post-mortem specimens, adults 40–65 y, archived 3.5–5.5 y at GTEx): microglial nuclei recovered from **every** specimen as part of the non-neuronal partition; non-neuronal mean **607 genes/nucleus** (vs 1,238 for neurons)[r4]
- **Donor-independence**: nuclei grouped **by cell type rather than by donor**, i.e. microglial signals are donor-independent across the adult brains[r4]
- **Caveat**: at ~607 genes/nucleus, `P2RY12`/`TMEM119`/`TREM2` are individually droppable per nucleus; homeostatic microglial calls in archived human nuclear data should be cluster-level[r4]


### Mus musculus & Homo sapiens · Brain (Allen Whole-Brain WMB & WHB Reference)

- **Mouse WMB** (`10x scRNA-seq / MERFISH`): Allen class `34 Immune` distinguishes parenchymal `334 Microglia NN` (`+Cx3cr1`, `+P2ry12`, `+Tmem119`, `+Hexb`) from border-associated `335 BAM NN` (`+Mrc1`, `+Cd163`, `+Pf4`) — see [[allen_wmb_immune]] and [[allen_wmb_sub_microglia_nn]][r5][r6].
- **Human WHB** (`10x snRNA-seq`): Human `Microglia` supercluster (9 clusters) spans homeostatic and regional CNS myeloid populations — see [[microglia]][r7].

<!-- merged from allen_whb_microglia -->
### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +CD74[r7], +LNCAROD[r7], +FYB1[r7], +APBB1IP[r7], +CX3CR1[r7], +HLA-DRA[r7]; neurotransmitter profile `non-neuronal / mixed`; enriched brain regions: Basal forebrain, Hippocampus, Midbrain, Cerebral cortex, Pons, Medulla[r7].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Mgl_4 | SRGN, RGS1, GPR183, CD69, HLA-DRA | Spinal cord: 31.8%, Pons: 26.0%, Medulla: 13.2% |
| Mgl_5 | HLA-DRA, TTR, CD74, HLA-DRB1, SRGN | Hippocampus: 40.4%, Medulla: 29.6%, Basal forebrain: 20.1% |
| Mgl_6 | LNCAROD, ITGAX, CD74, LINC00278, FYB1 | Hippocampus: 25.1%, Basal forebrain: 15.2%, Thalamus: 11.0% |
| Mgl_7 | CD74, CX3CR1, APBB1IP, HLA-DRA, LNCAROD | Basal forebrain: 32.0%, Midbrain: 19.4%, Pons: 12.5% |
| Mgl_8 | CCDC26, LNCAROD, FYB1, CSF1R, APBB1IP | Hippocampus: 19.2%, Midbrain: 18.4%, Basal forebrain: 11.1% |
| Mgl_9 | AIF1, HLA-DRA, CD74, C1QC, C1QB | Cerebral cortex: 27.2%, Midbrain: 16.6%, Hippocampus: 15.0% |
| Mgl_10 | LNCAROD, APBB1IP, CX3CR1, FYB1, CSF1R | Basal forebrain: 27.7%, Midbrain: 22.1%, Cerebral cortex: 10.3% |
| Mgl_11 | CSF1R, CX3CR1, APBB1IP, FYB1, AL392172.1 | Cerebral cortex: 37.4%, Hippocampus: 24.2%, Thalamus: 11.1% |
| Mgl_12 | MRC1, CD163, STAB1, MS4A6A, MS4A4A | Basal forebrain: 29.4%, Cerebral cortex: 14.0%, Cerebellum: 12.2% |

## Distinguishing

- vs border-associated or infiltrating [[macrophage]]: homeostatic microglia express `+P2RY12/+TMEM119/+SALL1` and lack peripheral monocyte/BAM markers `CD163/LYVE1/VCAN` (note `P2RY12/TMEM119` downregulate in disease-associated microglia)[r1,r2].
- **Under nuclear capture**: the microglia-vs-astrocyte/oligodendrocyte split is preserved in snRNA-seq — distinct non-neuronal clusters exist despite ~607–1,077 genes/nucleus, so nuclear data do not require abandoning the microglial identity axis[r4].
- **Nuclear-time caution**: because nuclear capture is intron-rich and low-depth, a microglial nucleus may lack `P2RY12`/`TMEM119` without being a border-associated macrophage; use cluster-level assignment and cross-check against [[nuclear_vs_cellular_read_composition]][r4].

<!-- merged from allen_whb_microglia -->
- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (CD74, LNCAROD, FYB1, APBB1IP, CX3CR1) and regional enrichment in Basal forebrain, Hippocampus, Midbrain, Cerebral cortex[r7].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., ... & Regev, A. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nature Methods, 14(10), 955-958. 10.1038/nmeth.4407 | year: 2017 | if: 36.1 | weight: 31.6
- [r5] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r6] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r7] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Canonical Cell Ontology anchor: `CL:0000129`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: microglia`.
- **Archived-tissue nuclear recovery (Habib 2017)**: microglia are confirmed recoverable from archival fresh-frozen post-mortem brain in mouse and human; the cluster partitions cleanly at ~1,077 (mouse) / ~607 (human, non-neuronal mean) genes per nucleus — do not discard these nuclei as low-quality debris[r4]. See [[nuclear_low_rna_non_neuronal_recovery]].
- **Annotation pitfall for nuclear data**: low per-nucleus transcript capture plus intron-dominated reads mean per-nucleus absence of `P2RY12`/`TMEM119` is weak evidence against microglial identity; only cluster-level absence should be read as a negative[r4]. See [[nuclear_vs_cellular_read_composition]] and [[droncseq_single_nucleus_dropseq]].
- **Assay provenance**: the DroNc-seq microglial cluster is a fresh-frozen-input, dissociation-free observation — it therefore also serves as an artifact-free comparator for dissociation-driven myeloid activation signatures[r4]. See [[dissociation_stress_signature]].

<!-- merged from allen_whb_microglia -->
- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `allen_whb_microglia` (`Human Whole-Brain Microglia (Allen WHB Siletti 2023)`) into `microglia` with lossless `[rN]` preservation.
