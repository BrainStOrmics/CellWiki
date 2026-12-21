---
id: pancreatic_acinar_secretory_state
type: cell_identity
granularity: cell_state
title: acinar-s — Secretory Acinar State (~50% of transcriptome = digestive enzymes; XBP1/GATA4/NR5A2/MECOM regulons)
aliases: [Acinar-s, acinar-s, Secretory acinar cell, Secretory acinar state, Digestive-enzyme-high acinar cell]
cl_id: CL:0002079
parent: pancreatic_acinar_cell_reg1a
confused_with: [pancreatic_acinar_idling_state, pancreatic_acinar_reg3a_acute_ductal_metaplasia_like, pancreatic_ductal_cell_cftr]
core_signature:
  rna:
    pos: [PRSS1, PNLIP, CPA1, CPB1, CELA3A, AMY2A, CLPS, SPINK1]
    neg: [CFTR, KRT19, INS, GCG]
  chromatin:
    motifs: [GATA4, NR5A2, MECOM, XBP1]
---

# acinar-s — Secretory Acinar State

> The **digestive-enzyme-filled acinar state** resolved by Tosti 2021 from >120,000 adult human pancreatic nuclei: ~50% of the acinar transcriptome is digestive enzymes, with the highest UMI/nucleus of any acinar state. Regulon identity is `prog:XBP1` (UPR) + `GATA4` / `NR5A2` / `MECOM` — the latter three are **acinar-s-only** and absent from acinar-i.

## Contexts

### Homo sapiens · Pancreas (normal)
- **RNA** (`snRNA-seq`, citric-acid/sucrose nuclei buffer; >120,000 adult nuclei): `+PRSS1`, `+PNLIP`, `+CPA1`, `+CPA2`, `+CPB1`, `+CEL`, `+CELA2B`, `+CELA3A`, `+CELA3B`, `+AMY2A`, `+AMY2B`, `+CTRB1`, `+CTRB2`, `+CLPS`, `+PLA2G1B`, `+SPINK1`, `+KLK1`, `+CTRC`, `+SYCN`; `-CFTR`, `-KRT19`, `-INS`[r1]
- **RNA** (`snRNA-seq`, quantitative composition): digestive-enzyme transcripts account for **~50% of the transcriptome** in this state (contrast [[pancreatic_acinar_idling_state]] at <4%); this is the **highest-UMI/nucleus** acinar state[r1]
- **Pathway** (`GO/KEGG enrichment`): **Ribosome**, **Protein processing in endoplasmic reticulum**, **Protein export** — i.e. the translation/ER-loading machinery scaled to match the zymogen output[r1]
- **Regulon** (`pySCENIC`, 30,000-nucleus downsampled run; regulon activity score on UMAP): `prog:XBP1` (unfolded-protein-response axis, high in acinar-s), plus the acinar **identity** regulons **GATA4, NR5A2, MECOM** — these three are **enriched in acinar-s but absent/not enriched in acinar-i**[r1]
- **Regulon** (`pySCENIC`): `CREB3L1` regulon activity is **shared with acinar-i**, i.e. not a state-discriminating regulon[r1]
- **Spatial** (`RNAscope v2`, FFPE 4 µm, Mask R-CNN nuclear segmentation, k-means k=3 abundance classes): **CPB1** (probe #569891) and **AMY2A/AMY2B** (AMY1A probe #503551-C2) identify **high-abundance vs low-abundance nuclei**, validating the two-state split in situ — high nuclei correspond to acinar-s[r1]
- **Tissue composition** (`snRNA-seq`): ~70% of adult pancreatic nuclei are acinar; acinar-s is the dominant acinar state, with [[pancreatic_acinar_idling_state]] as the second and [[pancreatic_acinar_reg3a_acute_ductal_metaplasia_like]] as a rare REG-high third[r1]

### Homo sapiens · Pancreas (neonatal, 1-day)
- **RNA** (`snRNA-seq`, ~10,528 neonatal nuclei): acinar-s is present in the neonatal dataset (unlike the REG3A-high state, which is absent)[r1]
- **Composition**: neonatal endocrine fraction is much higher (~22% vs ~6% adult), so exocrine/acinar-s share of total nuclei is correspondingly lower[r1]

## Distinguishing

- **vs [[pancreatic_acinar_idling_state]]**: the cleanest discriminator is **digestive-enzyme transcript share** (~50% vs <4%) and **UMI/nucleus** (acinar-s high). Orthogonal confirmation comes from pySCENIC: `GATA4` / `NR5A2` / `MECOM` regulon activity is **acinar-s-only**. `CREB3L1` does **not** discriminate (shared)[r1]. In situ: `CPB1`/`AMY2A/B` **high** nucleus = acinar-s, **low** = acinar-i[r1].
- **vs [[pancreatic_acinar_reg3a_acute_ductal_metaplasia_like]]**: acinar-REG+ is defined by `REG3A`/`REG3G`/`REG1B` high (mostly shared with acinar-s broadly); anchor on the REG module, plus its islet-delta/gamma + macrophage neighbourhood, rather than on enzyme genes[r1].
- **vs [[pancreatic_ductal_cell_cftr]]**: ductal = `CFTR+ ANXA4+ SLC4A4+ SCTR+`, `-PRSS1`; acinar-s is `-CFTR`, `-KRT19`. Care is needed because acinar+ductal doublet clusters (`CFTR+ PRSS1+`) were explicitly pruned during QC in this study[r1].
- **vs [[pancreatic_islet_beta_cell_ins_maturation]] / [[pancreatic_islet_alpha_cell_gcg]]**: endocrine cells are `+INS` / `+GCG` and `-PRSS1`; acinar-s is `-INS`, `-GCG`[r1] (endocrine pages in the same batch).

## Annotation Pitfalls

- **acinar-s / acinar-i is a *state* axis, not a lineage split**: the three acinar states are sub-states of [[pancreatic_acinar_cell_reg1a]] in the same paper's taxonomy; `granularity: cell_state` and `parent: pancreatic_acinar_cell_reg1a`. Do not promote them to separate `cell_type`s[r1].
- **Autocrine/ambient enzyme signal**: `PRSS1` is the study's SoupX ambient-RNA anchor — high-UMI acinar-s nuclei risk leaking `PRSS1` / other zymogen transcripts into low-content neighbours. Only treat `PRSS1` positivity as informative above the SoupX-corrected background; the acinar+ductal doublet cluster (`CFTR+ PRSS1+`) was removed[r1].
- **`PRSS1`/`CEL`/`CTRB1/CTRB2`/`GP2` are also T1D GWAS anchor genes** on [[pancreatic_acinar_cell_reg1a]] (Chiou 2021, `r1` of the parent page) — but that analysis is per-**acinar cluster**, not per-state; do **not** attribute the `GP2` credible set to acinar-s specifically.
- **snRNA-seq chemistry**: nuclear capture of spliced, short-lived cytosolic messages is lower than scRNA-seq; enzyme-gene ranking within acinar-s should be interpreted as nuclear pre-mRNA/mRNA content, not steady-state cytosolic levels (see [[snrna_seq]]).
- **UMI-depth comparison requires the same buffer**: the 40–50× cDNA yield gain from the citric-acid/sucrose buffer ([[citric_acid_sucrose_nuclei_isolation_pancreas]]) directly inflates detected genes per nucleus; mean 1,287 UMIs / 692 genes per nucleus in this study. Never compare acinar-s UMI content across studies with different nuclei-isolation chemistries[r1].

## References

- [r1] Tosti, L., Hang, Y., Debnath, O., Maroun, A., Dehghani, Z., Schlesinger, M., ... & Kaestner, K. H. (2021). Single-nucleus and in situ RNA-sequencing reveal cell topographies in the human pancreas. Gastroenterology, 160(4), 1330-1344.e11. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]]; assay: [[citric_acid_sucrose_nuclei_isolation_pancreas]], [[iss_padlock_probe_ssam_segmentation_free]].
- **Parent identity**: [[pancreatic_acinar_cell_reg1a]] (broad acinar gate `CPA1/2 PRSS1`, TFs `RBPJL`/`FOXP2`).
- **Sister states**: [[pancreatic_acinar_idling_state]], [[pancreatic_acinar_reg3a_acute_ductal_metaplasia_like]].
- **The XBP1/UPR arm is the biologically load-bearing readout here**: secretory acinar cells run the highest ER protein-processing burden in the pancreas, and this state is the one enriched for `Ribosome` + `Protein processing in ER` + `Protein export`; `XBP1` regulon activity is read as an adaptive UPR signature, not as a disease marker in this paper.
- **Negative result worth remembering**: `CREB3L1` is shared with acinar-i, so regulon "activity" alone (without state-specificity testing) cannot be used to call acinar-s.
- **Caveat**: the study explicitly notes that **acinar heterogeneity/interconversion is not verified functionally** — no mature acinar in vitro model exists, so the acinar-s ↔ acinar-i ↔ ductal relationship (see PAGA in [[pancreatic_acinar_idling_state]]) remains transcriptional inference.