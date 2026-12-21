---
id: radial_glia_neurogenic
type: cell_identity
granularity: cell_type
title: Neurogenic Radial Glia (Neurog2+ Dlx2+; regionally retained, ~89% cell-cycle genes enriched)
aliases: [Neurogenic radial glia, Neurogenic RG, Neurog2+ radial glia, Dlx2+ radial glia]
cl_id: "CL:0000082"
parent: neuroepithelial_early_embryo
confused_with: [glioblast, neuroepithelial_early_embryo, pre_opc_early_gliogenic]
core_signature:
  rna:
    pos: [Neurog2, Dlx2, Pax6]
    neg: [Tnc, Egfr, Olig1, Olig2, Aqp4]
---

# Neurogenic Radial Glia

> E12–E16 neurogenic radial glia: the proliferative, neurogenesis-driving progenitor state that **retains positional (regional) identity**, in direct contrast to the OPC/oligodendrocyte lineage.

## Contexts

### Mus musculus · Embryonic brain (E12–E16, neurogenic phase)
- **RNA** (`scRNA`, 10x Chromium v1): +Neurog2[r1], +Dlx2[r1]
- **RNA** (`scRNA`, proliferative program): enriched for **~89% of 600+ cell-cycle genes**[r1] — the cell-cycle program is the strongest statistical feature of this state
- **RNA** (`scRNA`, regional structure): regionally split into **discrete clusters that retain positional identity**[r1]
- **RNA** (`scRNA`, gliogenic-receptor background): carries glutamate and GABA receptor genes, shared with the glioblast transition context[r1]
- **Spatial** (Voxhunt → Allen Developing Mouse Brain ISH, E11/E13): regional cluster identities validated orthogonally against the Allen ISH atlas[r1]

## Distinguishing

- **vs [[glioblast]]** (daughter): the radial-glia → glioblast transition is the **largest transcriptional divergence in embryonic brain** (~6,000 genes enriched in the glioblast-vs-radial-glia contrast); glioblasts gain `Tnc`, `Egfr`, `Olig1`, `Olig2`, `Aqp4`, `Stat3`[r1]. See [[glioblast_radial_glia_transition_program]].
- **vs [[pre_opc_early_gliogenic]]**: pre-OPC (earliest gliogenic state, ~E12–E13) is `Egfr+` with Notch ligands `Dll1/Dll3/Dll4` and high `Olig1/Olig2/Crlf1`; neurogenic radial glia are `Egfr−`-low and `Neurog2+ Dlx2+`[r1].
- **vs [[neuroepithelial_early_embryo]]** (parent): the earlier E7–E9 neuroepithelium carries the `Fez1/Sox3/Pax6/Pdzph1` stem module without the neurogenic `Neurog2/Dlx2` programs[r1].
- **Regional-identity asymmetry (key annotation rule)**: neurogenic radial glia **retain** regional identity (distinct region-specific clusters), whereas the OPC/oligodendrocyte lineage **loses** it on commitment[r1].

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- **Lineage output**: the **forebrain GABAergic lineage** descends from `Dlx2`-positive radial glia (see [[forebrain_gabaergic_lineage]]); the cortical excitatory pseudolineage descends from the same neurogenic RG compartment through a separate transcriptional clade (see [[cortical_excitatory_pseudolineage]])[r1].
- **Annotation pitfall**: the 89% cell-cycle-gene enrichment makes **cluster identity sensitive to cell-cycle stage** — a radial glia cluster defined mostly by cell-cycle genes carries no regional information; require regional markers for positional assignment[r1].
- **Assay caveat**: RNA content per cell declines with developmental age in this dataset, so E12–E16 progenitors are shallower than E7–E9 neuroepithelium; do not compare cluster sizes across ages[r1].