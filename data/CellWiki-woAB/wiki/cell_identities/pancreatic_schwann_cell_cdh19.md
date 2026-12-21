---
id: pancreatic_schwann_cell_cdh19
type: cell_identity
granularity: cell_type
title: Pancreas Schwann Cell (CDH19+ S100B+ CRYAB+ PMP22+ SCN7A+; 0.02% of nuclei)
aliases: [Pancreatic Schwann cell, Pancreas glial cell, CDH19+ Schwann cell, Intrapancreatic Schwann cell]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [fibroblast, pancreatic_stellate_cell_quiescent]
core_signature:
  rna:
    pos: [CDH19, S100B, CRYAB, PMP22, SCN7A]
    neg: [EPCAM, PTPRC, PECAM1, COL1A1]
---

# Pancreas Schwann Cell (CDH19+; 0.02% of nuclei)

> Intrapancreatic peripheral glia: a **80-nucleus / 0.02%** population with an axonogenesis-and-synapse gene program and **no** transcriptional evidence of dedifferentiation or myelin loss.

## Contexts

### Homo sapiens · Pancreas (normal / adult, 30–77 y)
- **RNA** (`snRNA`): +CDH19[r1], +S100B[r1], +CRYAB[r1], +PMP22[r1], +SCN7A[r1]
- **Abundance**: **80 nuclei**, i.e. **0.02% of all nuclei** in the adult panel[r1]
- **Functional enrichment** (GO): **axonogenesis** and **synapse organization / synapse assembly**[r1]
- **State readout**: **no dedifferentiation transcripts and no myelin-loss transcripts** are detected — the population is read as an intact, non-repair glial state[r1]

## Annotation Pitfalls

- **0.02% / 80 nuclei is a detection floor**: any negative claim about this population (absence of repair markers, absence in a subsample) is underpowered. Treat "no dedifferentiation signature" as *not detected*, not as *absent*[r1].
- **`S100B` is not glia-specific** in pancreas — it is also expressed by other stromal/neural-crest derivatives; the Schwann gate relies on the **combination** `CDH19` + `CRYAB` + `PMP22` + `SCN7A`[r1].
- **`CRYAB` is a stress/crystallin gene** shared with other stressed stromal cells; do not use it alone[r1].
- **`SCN7A` is a sodium-channel-like transcript** also reported in other pancreatic stromal/neuronal-adjacent cells; it supports but does not define the glial call[r1].
- **vs [[fibroblast]] / [[pancreatic_stellate_cell_quiescent]]**: both are paucicellular stromal compartments in this dataset; Schwann cells are `-COL1A1` and `+CDH19/+PMP22`, whereas stellate cells are `+PDGFRB/+COL4A1/+FABP4`[r1].
- **snRNA caveat**: myelin transcripts (`MPZ`, `PLP1`, `MBP`) are abundant in nuclei, so their low level here is informative; conversely the small axon-support module may be compressed[r1].

## References

- [r1] Tosti, L., et al. (2021). Single-Nucleus and In Situ RNA–Sequencing Reveal Cell Topographies in the Human Pancreas. Gastroenterology. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Parent**: `parent: schwann_cell` (`CL:0002573`); the lineage page already lists `CDH19` as a Schwann marker, which this pancreas population corroborates[r1].
- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]].