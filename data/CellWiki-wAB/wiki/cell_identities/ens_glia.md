---
id: ens_glia
type: cell_identity
granularity: cell_type
title: Enteric Glial Cell
aliases: [ENTG1, ENTG2, ENTG3, ENTG4, ENTG5, ENTG6, ENTG7, ENTG, Enteric glia, ENS glia]
cl_id: CL:0000255
parent: immune_cell
confused_with: [schwann_cell, satellite_glia, enteric_neuron, vlmc_meningeal_fibroblast]
core_signature:
  rna:
    pos: [Sox10, Sox9, Plp1, Slc18a2]
    neg: [Elavl3, Snap25, Col1a1]
---

# Enteric Glial Cell

> Enteric nervous system glia — the dominant cell population of the gut wall (**91% of enteric cells**); seven molecular types (`ENTG1–7`), one of which is proliferating/progenitor-like.

## Contexts

### Mus musculus · Small Intestine (normal, myenteric plexus)
- **RNA** (`10x Chromium scRNA`, myenteric plexus of small intestine): +Sox10[r1], +Sox9[r1], +Plp1[r1], -Elavl3[r1], -Snap25[r1], -Col1a1[r1]
- **Composition**: enteric glia account for **91%** of all enteric cells recovered — the enteric nervous system is overwhelmingly glial in droplet scRNA-seq[r1]
- **`ENTG1`**: +Top2a[r1] — proliferating, **progenitor-like** enteric glia (the only cycling ENTG type)[r1]
- **`ENTG2–7`**: non-proliferating enteric glia types; a subset expresses +Slc18a2[r1] (VMAT2, vesicular monoamine transporter — the glial "monoaminergic" program)[r1]
- **Hox code**: enteric Hox expression indicates **vagal (major) + thoracic (minor)** developmental origin of the enteric nervous system[r1]
- **Reporter**: enteric cells were captured in `Wnt1-Cre;R26Tomato` mice, confirming neural-crest origin[r1]

## Distinguishing

- vs [[schwann_cell]]: both `Sox10+`/`Sox9+`, but enteric glia are `-Mpz` and lack myelinating/Schwann programs; Schwann cells are `+Pmp22/+Mpz/+Cd9/+Sparc`[r1].
- vs [[satellite_glia]]: satellite glia are ganglionic (DRG/sympathetic) and `+Slc7a2/+Slc43a3/+Slc27a1`; enteric glia are `Slc18a2`-subset positive and gut-restricted[r1].
- vs [[enteric_neuron]]: enteric neurons are `+Elavl3`, and the nitrergic/cholinergic split (`Nos1` vs `Chat`/`Slc5a7`) is neuronal; glia lack `Snap25`/`Elavl3`[r1].
- vs [[vlmc_meningeal_fibroblast]] (`ENMFB`): enteric mesothelial fibroblasts are `Col1a1+`, `-Sox10`[r1].

## Annotation Pitfalls

- **Glial dominance is not a biology conclusion**: 91% glia reflects droplet capture of small, abundant enteric glia plus dissociation bias against large myenteric neurons; do not interpret raw proportions as in vivo composition[r1].
- **`Slc18a2` in glia**: `VMAT2` is conventionally a neuronal/monoaminergic marker; its presence in an enteric glial subset is a genuine glial program here and must not be used to call those cells neurons[r1].
- **Only the myenteric plexus of the small intestine was profiled** — submucosal plexus and other gut regions were **not** sampled; absence of a glial type elsewhere is a sampling limit, not evidence[r1].
- **`ENTG1` `Top2a+` is cycling, not a separate lineage**: assign as enteric glia with a proliferative state[r1].

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000255` (enteric glial cell); `parent: immune_cell` per the atlas taxonomy as ingested (see caveat below).
- **Taxon membership (Zeisel 2018)**: enteric glia sit in the **neural-crest-like glia taxon** together with Schwann cells, satellite glia, olfactory ensheathing cells and CNS OPCs — grouped on shared `Sox10`/`Sox9` dependence, migratory behavior and indifference to developmental borders[r1]. This is a transcriptional-similarity grouping; true developmental origin is neural crest for the PNS members only.
- **`parent` caveat**: the assigned `parent: immune_cell` reflects the atlas's coarse "non-neuron / neural-crest-like" grouping rather than a lineage claim; a dedicated neural-crest-glia parent (e.g. `schwann_cell`, as used for [[satellite_glia]] and [[olfactory_ensheathing_cell]]) is the better lineage anchor if one is created[r1].
- **Hox origin code**: vagal-dominant with minor thoracic contribution — contrasts with sympathetic neurons, which express **HoxC-cluster genes only**[r1].