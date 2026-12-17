---
id: pancreatic_acinar_reg3a_acute_ductal_metaplasia_like
type: cell_identity
granularity: cell_state
title: acinar-REG+ — REG3A/REG3G/REG1B-High Acinar State (ADM/PanIN-linked; islet-delta/gamma and macrophage-adjacent)
aliases: [acinar-REG+, acinar-REG, REG3A-high acinar cell, REG3G-high acinar cell, REG+ acinar]
cl_id: CL:0002079
parent: pancreatic_acinar_cell_reg1a
confused_with: [pancreatic_acinar_secretory_state, pancreatic_acinar_idling_state, pancreatic_ductal_cell_cftr]
core_signature:
  rna:
    pos: [REG3A, REG3G, REG1B, CPB1]
    neg: [INS, GCG, SST, PPY]
---

# acinar-REG+ — REG3A/REG3G/REG1B-High Acinar State

> A rare **REG-high acinar sub-state**: `REG3A+ REG3G+ REG1B+`, resting on a `CPB1+` acinar backbone. Tosti 2021 links it to **acinar-to-ductal metaplasia (ADM) / PanIN** biology and to a specific neighbourhood — **islet delta/gamma cells and macrophages**. It is **absent in the neonatal** dataset.

## Contexts

### Homo sapiens · Pancreas (normal)
- **RNA** (`snRNA-seq`, >120,000 adult nuclei): `+REG3A`, `+REG3G`, `+REG1B`; the cluster is a **subset of `CPB1+` acinar cells** — it is not a ductal population (`-CFTR`, `-KRT19`)[r1]
- **Spatial in situ** (`RNAscope v2`, FFPE 4 µm; **REG3A probe #312061**): REG3A-high acinar cells confirmed in tissue sections, alongside the CPB1/RBPJL/AMY1A probes that anchor acinar-s vs acinar-i[r1]
- **Spatial neighbourhood** (`ISS / SSAM`, 83-gene panel, 800 µm radius in 200 equal-spaced distance rings; vortex observed/expected ratios): acinar-REG+ cells are **spatially closer to islet delta and gamma cells and to macrophages** than expected by chance[r1]
- **Mechanism hint** (`literature-anchored`): REG3A / PAP is **chemotactic for macrophages**, which the authors use to interpret the observed macrophage proximity as a plausible recruitment axis[r1]
- **Disease link** (`interpretation`, not measured): the state is discussed in the context of **ADM and PanIN** — i.e. the inflammatory pre-neoplastic axis — but this dataset is **histologically normal** pancreas; no ADM/PanIN tissue was profiled[r1]

### Homo sapiens · Pancreas (neonatal, 1-day)
- **Absent**: this state is **not recovered** in the neonatal snRNA-seq dataset (~10,528 nuclei)[r1]
- **Caveat**: absence in the neonate can reflect the state being pathological/stress-induced (not present in normal infant pancreas) rather than a sampling gap — but with ~10,528 neonatal nuclei the power to detect a rare state is limited[r1]

## Distinguishing

- **vs [[pancreatic_acinar_secretory_state]]**: acinar-s is defined by the digestive-enzyme module (~50% of transcriptome) and `GATA4`/`NR5A2`/`MECOM` regulons. acinar-REG+ sits **within the `CPB1+` acinar pool** but is called by the REG module, not by enzyme output[r1].
- **vs [[pancreatic_acinar_idling_state]]**: acinar-i is enzyme-**low** (<4%), lacks `GATA4`/`NR5A2`/`MECOM`, and is spatially ubiquitous with **no** specific neighbourhood — the exact opposite of acinar-REG+'s delta/gamma/macrophage proximity[r1].
- **vs [[pancreatic_ductal_cell_cftr]]**: REG3A is a canonical **ADM marker** in mouse models, so a `REG3A+` cell is often mis-read as "ductal". Here the cluster is `CFTR-`, `KRT19-` and `CPB1+` — an **acinar** state, not a ductal one[r1].
- **REG family overlap (cross-organ trap)**: `REG3A`/`REG1A`/`REG1B` are also Paneth-cell / intestinal epithelial antimicrobial genes — see [[intestinal_paneth_cell]]. Without pancreas context, `+REG3A` alone does **not** identify this state.

## Annotation Pitfalls

- **ADM attribution is inferential**: this is **normal** adult pancreas; the ADM/PanIN connection is a biological reading of the REG module, not an observation. Do not write "acinar-REG+ = ADM" — write "acinar-REG+ is a REG-high acinar state that the authors associate with ADM/PanIN-like programs"[r1].
- **Macrophage chemotaxis is a literature-based mechanism, not a measurement**: the chemotaxis statement about REG3A/PAP comes from prior literature cited by the authors. CellPhoneDB-style ligand–receptor inference was not the basis of the neighbourhood claim — the claim rests on ISS proximity statistics[r1].
- **ISS spot-exclusion bias**: SSAM discards mRNA spots >10 µm from a same-type nearest neighbour (51–65% of spots excluded). Rare-state neighbourhood estimates (acinar-REG+) sit on this filtered map, so proximity magnitudes should be read as relative, not absolute (see [[iss_padlock_probe_ssam_segmentation_free]])[r1].
- **Ambient / doublet risk**: rare REG-high acinar cells in droplet data commonly arise from ambient zymogen+REG transcripts around inflamed foci; the study used SoupX correction anchored on `PRSS1`, and pruned `CFTR+ PRSS1+` doublet clusters[r1].
- **Low cell numbers**: rare states are the most sensitive to Louvain resolution (1.0, 30 PCs) and to the QC gene window (150/400–2,000/5,000 genes). Do not over-interpret per-donor frequencies.

## References

- [r1] Tosti, L., Hang, Y., Debnath, O., Maroun, A., Dehghani, Z., Schlesinger, M., ... & Kaestner, K. H. (2021). Single-nucleus and in situ RNA-sequencing reveal cell topographies in the human pancreas. Gastroenterology, 160(4), 1330-1344.e11. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]]; assays: [[iss_padlock_probe_ssam_segmentation_free]], [[citric_acid_sucrose_nuclei_isolation_pancreas]].
- **Parent identity**: [[pancreatic_acinar_cell_reg1a]].
- **Neighbour cell pages**: islet delta / gamma cells and [[pancreatic_myeloid_cell_hla_dr_cd74]] (macrophage).
- **Why the delta/gamma proximity matters**: islet delta (`SST`) and gamma (`PPY`) cells are the two islet types that the atlas finds most spatially peripheral; acinar-REG+ being nearest to them suggests the REG-high state sits at the **islet–exocrine interface**, a region already highlighted for its macrophage content.
- **Cross-species caution**: murine ADM models use `Reg3b`/`Reg3g` induction; in human pancreas the paper reports `REG3A`, `REG3G` and `REG1B`. Do not transfer the mouse gene set as a human marker panel.
- **Open question**: whether acinar-REG+ is a stable cell state or a transient stress response is unresolved in this dataset (no lineage tracing, no longitudinal sampling).