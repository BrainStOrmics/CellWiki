---
id: pancreatic_ductal_muc5b_interlobular
type: cell_identity
granularity: cell_state
title: MUC5B+ Ductal Cell (~1% of ductal; MUC5B, TFF1/2/3, CRISP3) — Interlobular-Duct-Localized by ISS
aliases: [MUC5B+ ductal cell, MUC5B+ ductal, Mucinous ductal cell (pancreas), TFF2+ pancreatic ductal cell]
cl_id: CL:0002078
parent: pancreatic_ductal_cell_cftr
confused_with: [pancreatic_ductal_cell_cftr, airway_goblet1_tff2_muc5b, muc5b_secretory_cell_airway]
core_signature:
  rna:
    pos: [MUC5B, TFF1, TFF2, TFF3, CRISP3]
    neg: [PRSS1, CEL, INS]
---

# MUC5B+ Ductal Cell (Interlobular)

> A **small mucinous ductal sub-state** (~1% of ductal cells) in the human pancreas: `MUC5B+ TFF1+ TFF2+ TFF3+ CRISP3+`. In Tosti 2021 it is separated from classical ductal on **PC3** and localized by ISS to **interlobular ducts**; it is **absent from the neonatal dataset**.

## Contexts

### Homo sapiens · Pancreas (normal)
- **RNA** (`snRNA-seq`, >120,000 adult nuclei): separated from the classical ductal cluster on **PC3**; `+MUC5B`, `+TFF1`, `+TFF2`, `+TFF3`, `+CRISP3`; `-PRSS1`, `-CEL`[r1]
- **Abundance**: **~1% of ductal cells** — ductal cells overall are 18.5% of adult nuclei[r1]
- **Spatial** (`ISS / SSAM`, 83-gene CARTANA panel + segmentation-free mapping): the MUC5B+ ductal signature maps to **interlobular ducts** rather than to the small intralobular/centroacinar region[r1]
- **Morphology / context**: consistent with a **mucus-secreting interlobular duct epithelium**, i.e. the larger-calibre collecting ducts of the exocrine tree, not the fine ductules[r1]

### Homo sapiens · Pancreas (neonatal, 1-day)
- **Absent**: not recovered in the neonatal snRNA-seq dataset (~10,528 nuclei)[r1]
- **Authors' caveat**: the neonatal dataset yielded **low ductal recovery** generally, so absence may be a **sampling** effect rather than a real developmental absence[r1]

## Distinguishing

- **vs [[pancreatic_ductal_cell_cftr]]**: classical ductal = `CFTR+ ANXA4+ SLC4A4+ SCTR+` (secretory/bicarbonate regulators); MUC5B+ ductal is defined by the **mucin/trefoil module** (`MUC5B`, `TFF1/2/3`, `CRISP3`). Both are ductal (`CL:0002078`, `-PRSS1`), and the distinction is a sub-state, not a lineage[r1].
- **vs [[pancreatic_acinar_cell_reg1a]] / acinar states**: `TFF2`/`MUC5B` can also appear in intestinal-type metaplasia, but this cluster is `-PRSS1`, `-CEL` and maps to ducts[r1].
- **Cross-organ trap — airway `MUC5B` cells**: `MUC5B` is the flagship mucin of airway secretory/goblet cells (see [[airway_goblet1_tff2_muc5b]], [[muc5b_secretory_cell_airway]]). `+MUC5B` or `+TFF2` alone is **not** pancreas-specific — require pancreas context plus the ductal anchor (`+KRT19`/`+SOX9`/`+CFTR`-lineage assignment in this study's ductal cluster)[r1].
- **Cross-organ trap — Paneth/intestinal**: `TFF3` and `CRISP3` are also intestinal-epithelial genes (see [[intestinal_paneth_cell]]); again anchor on organ context.

## Annotation Pitfalls

- **~1% abundance = fragile call**: a subtype composing ~1% of ductal cells (~0.2% of all adult nuclei) is highly sensitive to Louvain resolution (1.0), QC gene thresholds, and doublet pruning. Replication in an independent dataset is required before treating it as a robust adult pancreatic cell type[r1].
- **PC3 separation only**: the subtype was split from classical ductal on a single principal component; no independent marker-based clustering validation (e.g. binary marker panel or subclustering) is reported for this split in the paper[r1].
- **Spatial claim rests on a filtered ISS map**: SSAM discards mRNA spots >10 µm from a same-type nearest neighbour (51–65% exclusion across the panel); the interlobular-duct localization comes from this filtered map plus the 83-gene panel's ability to resolve ducts at all (see [[iss_padlock_probe_ssam_segmentation_free]])[r1].
- **Neonatal absence is explicitly flagged as possibly technical** by the authors — low ductal nuclei yield in the neonatal dataset. Do **not** write "MUC5B+ ductal cells arise postnatally" without independent evidence[r1].
- **No centroacinar cells recovered**: the study reports **no centroacinar cell** population at all, so this subtype must not be confused with a centroacinar/cystic-fibrosis-relevant ductal subset[r1].
- **`MUC5B` expression is low-magnitude in droplet snRNA-seq**: mucin genes are long, repetitive and poorly captured in 3′-end nuclear libraries; the cluster definition leans on `TFF1/2/3` + `CRISP3` as much as on `MUC5B` itself.

## References

- [r1] Tosti, L., Hang, Y., Debnath, O., Maroun, A., Dehghani, Z., Schlesinger, M., ... & Kaestner, K. H. (2021). Single-nucleus and in situ RNA-sequencing reveal cell topographies in the human pancreas. Gastroenterology, 160(4), 1330-1344.e11. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]]; assays: [[iss_padlock_probe_ssam_segmentation_free]], [[citric_acid_sucrose_nuclei_isolation_pancreas]].
- **Parent identity**: [[pancreatic_ductal_cell_cftr]] (classical ductal, `CFTR+ ANXA4+ SLC4A4+ SCTR+`).
- **Unresolved in the same study**: **no `LHX1`/`MUC1` subpopulation** was resolved among ductal cells, and **no centroacinar cells** were identified — so the ductal compartment in this atlas is effectively classical ductal + this MUC5B+ minority.
- **Why the interlobular localization is notable**: interlobular ducts are the segment embedded in connective tissue septa — the same compartment where activated pancreatic stellate cells ([[pancreatic_stellate_cell_activated]]) and the `vortex` neighbourhood analysis place fibrogenic stroma. This is a spatial coincidence, not a demonstrated interaction.
- **Mucus biology**: `TFF1/TFF2/TFF3` (trefoil factors) are mucin-stabilizing peptides; a `MUC5B+TFF2+` ductal state is the pancreatic analogue of the protective mucinous barrier described in other foregut-derived ducts. Whether it protects against intraductal stone/cyst formation is untested here.