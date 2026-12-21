---
id: satellite_glia
type: cell_identity
granularity: cell_type
title: Satellite Glial Cell
aliases: [SATG1, SATG2, SATG, Satellite cell of ganglion, Ganglionic satellite glia]
cl_id: CL:0000710
parent: schwann_cell
confused_with: [schwann_cell, ens_glia, sensory_neuron_drg, sympathetic_neuron]
core_signature:
  rna:
    pos: [Sox10, Slc7a2, Slc43a3, Slc27a1]
    neg: [Mpz, Pmp22, Elavl3, Snap25]
---

# Satellite Glial Cell

> Ganglionic glia of the peripheral nervous system wrapping sensory and autonomic neuronal somata; two types on a proliferation axis, characterized by a **metabolic-support transporter cassette**.

## Contexts

### Mus musculus · Dorsal Root Ganglion / Sympathetic Ganglion (normal, P12–30)
- **RNA** (`10x Chromium scRNA`): +Sox10[r1], +Slc7a2[r1], +Slc43a3[r1], +Slc27a1[r1], -Mpz[r1], -Elavl3[r1], -Snap25[r1]
- **`SATG1`** — proliferating satellite glia[r1]
- **`SATG2`** — non-proliferating satellite glia (the dominant type)[r1]
- **Metabolic-support cassette**[r1]: +Slc7a2 (cationic/neutral amino-acid transporter), +Slc43a3 (purine nucleobase transporter), +Slc27a1 (long-chain fatty-acid transporter) — glia supply amino acids, nucleobases and fatty acids to the enclosed neuronal soma
- **Hox expression across rostrocaudal levels**: satellite glia retain positional Hox codes from cervical to lumbar ganglia[r1]
- **Spatial**: satellite glia encase neuronal somata in both DRG and sympathetic ganglion[r1]

## Distinguishing

- vs [[schwann_cell]]: satellite glia are ganglionic soma-wrapping glia and `-Mpz/-Pmp22`; Schwann cells are `+Pmp22/+Mpz/+Cd9/+Sparc` and ensheath axons[r1].
- vs [[ens_glia]]: enteric glia carry a `Slc18a2`/VMAT2 subset and are gut-restricted; satellite glia are `Slc18a2`-negative ganglionic cells[r1].
- vs [[sensory_neuron_drg]] / [[sympathetic_neuron]]: neurons are `+Elavl3`, `+Snap25`, and carry the peptidergic/neurofilament or noradrenergic/cholinergic programs[r1].

## Annotation Pitfalls

- **Transporter-high is identity, not ambient**: `Slc7a2`/`Slc43a3`/`Slc27a1` co-expression in ganglion dissociates is the satellite glial metabolic program; do not discard these as contamination from neurons[r1].
- **`Sox10+` is shared across the PNS glia**: `Sox10` alone cannot separate satellite glia from Schwann cells or enteric glia; use anatomy (soma-wrapping vs axon-ensheathing) plus `-Mpz`[r1].
- **`SATG1` is cycling, not a distinct lineage**: assign as satellite glia in a proliferative state[r1].
- **Hox gradient is positional, not subtype**: the rostrocaudal Hox pattern in satellite glia is a position readout and should not be used to define glial subtypes[r1].

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000710`.
- **Taxon membership (Zeisel 2018)**: satellite glia belong to the **neural-crest-like glia taxon** with Schwann cells, enteric glia, olfactory ensheathing cells and CNS OPCs — shared `Sox10`/`Sox9` dependence, migratory behavior, indifference to developmental borders[r1].
- **`parent: schwann_cell`**: used as the neural-crest-glia lineage anchor available in this knowledge base; satellite glia and Schwann cells share a neural-crest glial progenitor in vivo, but satellite glia are **not** a Schwann-cell subtype — treat the parent link as lineage borrowing, not equivalence[r1].