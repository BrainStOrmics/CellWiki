---
id: olfactory_ensheathing_cell
type: cell_identity
granularity: cell_type
title: Olfactory Ensheathing Cell (OEC)
aliases: [OEC, OECs, Olfactory ensheathing glia, Olfactory ensheathing cell]
cl_id: CL:0002369
parent: schwann_cell
confused_with: [schwann_cell, oligodendrocyte, astrocyte, satellite_glia]
core_signature:
  rna:
    pos: [Plp1, Sox10, Vtn, Cldn5, Npy, Aldoc]
    neg: [Mpz, Pmp22, Mog, Cldn11]
---

# Olfactory Ensheathing Cell (OEC)

> Neural-crest-derived, **non-myelinating** glia of the olfactory nerve; defined by a chimeric transcriptional signature mixing oligodendrocyte-, pericyte-, endothelial-, neuron- and astrocyte-like programs.

## Contexts

### Mus musculus · Olfactory Bulb / Olfactory Nerve (normal, P12–30)
- **RNA** (`10x Chromium scRNA`): +Plp1[r1], +Sox10[r1], +Vtn[r1], +Cldn5[r1], +Npy[r1], +Aldoc[r1], -Mpz[r1], -Pmp22[r1], -Mog[r1], -Cldn11[r1]
- **Chimeric program** (the diagnosis rests on the combination, not any single gene)[r1]:
  - oligodendrocyte-like: +Plp1, +Sox10
  - pericyte-like: +Vtn
  - endothelial-like: +Cldn5
  - neuron-like: +Npy
  - astrocyte-like: +Aldoc
- **Myelination status**: OECs **do not myelinate** — `-Mog`, `-Cldn11`, `-Mpz`[r1]
- **Origin**: neural crest (`Wnt1-Cre;R26Tomato` labelling)[r1]
- **Spatial**: OECs ensheath olfactory axon bundles into the olfactory bulb[r1]

## Distinguishing

- vs [[oligodendrocyte]]: both are `Plp1+`/`Sox10+`, but OECs are `-Mog/-Cldn11/-Trf` and non-myelinating; MOL are `+Cldn11/+Mobp/+Mog/+Trf`[r1].
- vs [[schwann_cell]]: Schwann cells are `+Pmp22/+Mpz/+Cd9/+Sparc`; OECs are `-Mpz/-Pmp22`[r1].
- vs [[astrocyte]]: `Aldoc` is shared but OECs lack `Aqp4`[r1].
- vs [[satellite_glia]]: satellite glia are `Slc7a2+ Slc43a3+ Slc27a1+` ganglionic cells[r1].

## Annotation Pitfalls

- **Do not trust the chimeric signature as doublets**: `Cldn5` (endothelial) and `Vtn` (pericyte) and `Npy` (neuronal) in a `Plp1+`/`Sox10+` cell is the **real** OEC program — filtering such cells as heterotypic doublets removes the true population[r1].
- **`Cldn5` is not an endothelial exclusivity marker** in olfactory nerve material[r1].
- **Not a myelinating glia**: OEC must never be merged into the Schwann/oligodendrocyte myelinating axis despite `Plp1`/`Sox10` positivity[r1].
- **Olfactory epithelium itself was excluded from the atlas** (explicit omission), so OEC were captured only via olfactory bulb/nerve sampling — absence of further OEC subtypes is a sampling limit[r1].

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- Canonical Cell Ontology anchor: `CL:0002369`.
- **Taxon membership (Zeisel 2018)**: OECs belong to the **neural-crest-like glia taxon** with Schwann cells, satellite glia, enteric glia and CNS OPCs — shared `Sox10`/`Sox9` dependence, migratory behavior, indifference to developmental borders[r1].
- **`parent: schwann_cell`** is used as the available neural-crest-glia lineage anchor; OEC are **not** a Schwann cell subtype — lineage borrowing, not equivalence[r1].
- **Regenerative interest**: OECs uniquely cross the PNS–CNS boundary in the olfactory system, which is why their chimeric signature is of interest for axon-regeneration biology (recorded here as context, not as a claim from the paper)[r1].