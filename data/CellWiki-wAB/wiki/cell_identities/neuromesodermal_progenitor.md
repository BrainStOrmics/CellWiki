---
id: neuromesodermal_progenitor
type: cell_identity
granularity: cell_type
title: Neuromesodermal Progenitor (NMP; Cdx1+ Cdx4+ caudal Hox+, posterior growth engine)
aliases: [NMP, Neuromesodermal progenitor cell, Cdx4+ NMP, Caudal bipotent progenitor]
cl_id: "CL:0002321"
parent: neuron
confused_with: [neuroepithelial_early_embryo, early_neuroblast_nhlh]
core_signature:
  rna:
    pos: [Cdx4, Cdx1, Pou5f1, T]
    neg: [Fez1, Sox3, Pax6, Pdzph1]
---

# Neuromesodermal Progenitor (NMP)

> Posteriorly positioned **bipotent** progenitor of the E7–E8 mouse embryo: the growth engine that extends the body axis, sitting transcriptionally apart from the neuroepithelial clusters.

## Contexts

### Mus musculus · Embryonic brain (E7–E8, posterior / caudal)
- **RNA** (`scRNA`, 10x Chromium v1): +Cdx4[r1], +Cdx1[r1], caudal `Hox` genes[r1]; -Fez1, -Sox3, -Pax6, -Pdzph1 (i.e. no neuroepithelial stem module)[r1]
- **Spatial**: posteriorly positioned, caudal to the NEpit compartment — the "posterior growth engine" of axial extension[r1]

## Distinguishing

- **vs [[neuroepithelial_early_embryo]]**: NEpit clusters carry the `Fez1/Sox3/Pax6/Pdzph1` stem module and lack the caudal `Cdx`/`Hox` code; NMP is the inverse profile (`Cdx4+ Cdx1+`, caudal `Hox+`, no NEpit stem module)[r1].
- **vs mesoderm-derived tissue**: although bipotent, NMP must **not** be collapsed into a mesoderm cluster — it is defined by its own `Cdx4/Cdx1` + caudal `Hox` transcriptional identity, distinct from both the neuroepithelial clusters and mesoderm-derived tissue[r1].
- **vs [[early_neuroblast_nhlh]]**: early neuroblasts are post-mitotic `Nhlh1+ Nhlh2+` cells; NMP are the upstream mitotic progenitors supplying the caudal neural tube[r1].

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- **Annotation pitfall**: `Cdx1`/`Cdx4` are the discriminating gate; `Pou5f1`/`T` are shared with primitive-streak progenitors, so a `Pou5f1+ T+` profile alone does **not** identify NMP[r1].
- **Lineage placement**: the `parent` here is provisionally the neuronal lineage (`neuron`); the NMP is genuinely **bipotent** (neural + mesodermal), so neural-lineage placement reflects its neural-tube contribution and must not be read as a mesodermal exclusion[r1].
- **Scope caveat**: sampled at E7–E8 only; this atlas does not resolve NMP sub-structure (e.g. neuromesodermal vs axial stem-cell splits) at finer granularity[r1].