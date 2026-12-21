---
id: microglia
type: cell_identity
granularity: cell_type
title: Microglial Cell
aliases: [Microglia, CNS resident macrophage]
cl_id: CL:0000129
parent: myeloid_cell
confused_with: [macrophage, monocyte]
core_signature:
  rna:
    pos: [P2RY12, TMEM119, CX3CR1, AIF1, CSF1R, TREM2]
    neg: [CD3E, GFAP]
  protein:
    pos: [CD11B]
    neg: [CD3]
  chromatin:
    motifs: [SALL1, SPI1]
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

## Distinguishing

- vs border-associated or infiltrating [[macrophage]]: homeostatic microglia express `+P2RY12/+TMEM119/+SALL1` and lack peripheral monocyte/BAM markers `CD163/LYVE1/VCAN` (note `P2RY12/TMEM119` downregulate in disease-associated microglia)[r1,r2].
- **Under nuclear capture**: the microglia-vs-astrocyte/oligodendrocyte split is preserved in snRNA-seq — distinct non-neuronal clusters exist despite ~607–1,077 genes/nucleus, so nuclear data do not require abandoning the microglial identity axis[r4].
- **Nuclear-time caution**: because nuclear capture is intron-rich and low-depth, a microglial nucleus may lack `P2RY12`/`TMEM119` without being a border-associated macrophage; use cluster-level assignment and cross-check against [[nuclear_vs_cellular_read_composition]][r4].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., ... & Regev, A. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nature Methods, 14(10), 955-958. 10.1038/nmeth.4407 | year: 2017 | if: 36.1 | weight: 31.6

## Notes

- Canonical Cell Ontology anchor: `CL:0000129`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: microglia`.
- **Archived-tissue nuclear recovery (Habib 2017)**: microglia are confirmed recoverable from archival fresh-frozen post-mortem brain in mouse and human; the cluster partitions cleanly at ~1,077 (mouse) / ~607 (human, non-neuronal mean) genes per nucleus — do not discard these nuclei as low-quality debris[r4]. See [[nuclear_low_rna_non_neuronal_recovery]].
- **Annotation pitfall for nuclear data**: low per-nucleus transcript capture plus intron-dominated reads mean per-nucleus absence of `P2RY12`/`TMEM119` is weak evidence against microglial identity; only cluster-level absence should be read as a negative[r4]. See [[nuclear_vs_cellular_read_composition]] and [[droncseq_single_nucleus_dropseq]].
- **Assay provenance**: the DroNc-seq microglial cluster is a fresh-frozen-input, dissociation-free observation — it therefore also serves as an artifact-free comparator for dissociation-driven myeloid activation signatures[r4]. See [[dissociation_stress_signature]].