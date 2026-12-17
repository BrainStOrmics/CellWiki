---
id: pdac_normal_ductal_lipid_apoa1_fabp1
type: cell_identity
granularity: cell_state
title: Adjacent-Normal Pancreatic Ductal Cell (APOA1+ FABP1+ ADIRF+ lipid-metabolic)
aliases: [PDAC ductal subcluster 2, ductal subcluster 2 (Elyada 2019), normal-only ductal cell, APOA1+ ductal cell, FABP1+ ADIRF+ ductal cell, lipid-metabolism ductal cell]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [pdac_malignant_ductal_classical_tff1_tff2_lyz, acinar_cell, hepatocyte]
core_signature:
  rna:
    pos: [APOA1, FABP1, ADIRF]
    neg: [TFF1, TFF2, VSIG2, CEACAM6]
---

# Adjacent-Normal Pancreatic Ductal Cell (APOA1+ FABP1+ ADIRF+ lipid-metabolic)

> Non-malignant pancreatic ductal epithelial state defined by a lipid-metabolism / neuroendocrine-like program (`APOA1+ FABP1+ ADIRF+`); in human PDAC resections this state is recovered **only from adjacent-normal pancreas** and is absent from tumor-derived ductal subclusters.

## Contexts

### Homo sapiens · Pancreas (adjacent-normal, PDAC resection margin)
- **RNA** (`10x Chromium v2 scRNA`): +APOA1[r1], +FABP1[r1], +ADIRF[r1]; assignment = ductal **subcluster 2**, the only ductal subcluster detected exclusively in adjacent-normal tissue[r1]
- **RNA** (`10x Chromium v2 scRNA`, negative gate vs tumor subclusters): -TFF1[r1], -TFF2[r1], -VSIG2[r1], -CEACAM6[r1]
- **Program level**: lipid metabolism + a neuroendocrine-like transcriptional character; the tumor subclusters ([[pdac_malignant_ductal_classical_tff1_tff2_lyz]], subcluster 3 `SPP1/CLU/MMP7/CTGF/COL18A1/CTRB2/CFTR`) share **no** marker overlap with this state[r1]
- **Spatial** (`not assayed`): Elyada 2019 profiled dissociated tissue only — no spatial/in-situ localisation reported for this subcluster[r1]

### Homo sapiens · Pancreas (PDAC / tumor)
- **RNA** (`10x Chromium v2 scRNA`): **not detected** in the 6 untreated primary PDAC tumors; tumor ductal cells partition instead into the classical (`TFF1/TFF2/LYZ/VSIG2/CEACAM6`) and `SPP1+` intermediate subclusters[r1]
- **Caveat**: absence is a **sampling/compartment** observation (tumor tissue only), not evidence that a lipid-metabolic ductal state cannot exist within a tumor[r1]

## Distinguishing

- **vs [[pdac_malignant_ductal_classical_tff1_tff2_lyz]]**: classical malignant ductal cells are `+TFF1/+TFF2/+LYZ/+VSIG2/+CEACAM6` and `-APOA1/-FABP1/-ADIRF`; this state is the reciprocal profile and arises only from adjacent-normal pancreas[r1]. Note the classical page does **not** include `APOA1/FABP1/ADIRF` — the two marker sets are disjoint in this dataset[r1].
- **vs [[acinar_cell]]**: acinar cells share `FABP1`-family lipid/retinoid handling but express digestive enzyme genes (`PRSS1/CPA1/CELA3A`), which are not the defining program of this subcluster (the subcluster is named by `APOA1/FABP1/ADIRF` alone in the source cluster-annotation table)[r1].
- **vs [[hepatocyte]]**: `APOA1` is the canonical hepatocyte apolipoprotein; in pancreas it marks a lipid-metabolic ductal state, so `APOA1+` alone is not a liver-identity claim — require `EPCAM+/KRT19+` pancreatic ductal context plus `-ALB/-APOB`[r1].
- **Neuroendocrine-like label caution**: the "neuroendocrine-like" descriptor is the authors' program-level annotation of subcluster 2; no neuroendocrine marker set (`CHGA/CHGB/SYP/INS`) is reported for it, so **do not** use this page as evidence for a pancreatic neuroendocrine cell identity[r1].

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **Tissue-compartment marker, not a tumor subtype**: this page exists to keep the adjacent-normal ductal compartment addressable; it is *not* part of the PDAC malignant ductal hierarchy (`classical` / `SPP1+` intermediate).
- **Cluster provenance**: the id strips the paper-local cluster number; the original label "ductal subcluster 2" is retained in `aliases`[r1].
- **Inheritance**: `*inherits` is not used — the source reports the subcluster as an independent ductal partition obtained on the human ductal compartment, not as a delta over a foreign baseline context[r1].
- **Related atlas page**: [[elyada2019_pdac_cross_species_scrna_atlas]].