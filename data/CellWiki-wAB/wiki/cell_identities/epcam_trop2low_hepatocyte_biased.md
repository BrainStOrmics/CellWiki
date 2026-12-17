---
id: epcam_trop2low_hepatocyte_biased
type: cell_identity
granularity: cell_state
title: TROP2low/− ASGR1+ Hepatocyte-Biased EPCAM+ Cell (ALB+ HP+ HNF4A+ ASGR1+)
aliases: [TROP2low EPCAM+ cell, Hepatocyte-biased EPCAM+ cell, TROP2low/- progenitor pole, ASGR1+ EPCAM+ cell]
cl_id: CL:0000066
parent: epcam_trop2int_bipotent_progenitor
confused_with: [hepatocyte, epcam_trop2int_bipotent_progenitor, cholangiocyte_epcam_krt19_high]
core_signature:
  rna:
    pos: [EPCAM, ALB, HP, HNF4A, ASGR1]
    lo: [TACSTD2]
    neg: [KRT19]
  protein:
    pos: [EPCAM, TROP2]
---

# TROP2low/− ASGR1+ Hepatocyte-Biased EPCAM+ Cell

> The **hepatocyte-biased pole** of the human liver EPCAM+ TROP2 gradient: `EPCAM+ ALB+ HP+ HNF4A+ ASGR1+` with `TROP2low/−`; **zero organoid-forming capacity**[r1].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`, enrichment-sorted EPCAM+): +EPCAM[r1], +ALB[r1], +HP[r1], +HNF4A[r1], +ASGR1[r1], lo:/-:TACSTD2(TROP2)[r1], -KRT19[r1]
- **Fate bias** (`FateID`): hepatocyte-biased end of the continuum; TROP2 level **anti-correlates** with hepatocyte fate bias[r1]
- **Position**: sits between the mature [[hepatocyte]] (which is `-EPCAM`) and the central [[epcam_trop2int_bipotent_progenitor]] on the TROP2 axis[r1]
- **Progenitor-association**: not resolved as an independent cluster set; treated as the hepatocyte-biased sub-pole of the TROP2 gradient (see [[epcam_trop2_gradient_bifurcation_fateid]])[r1]

### Homo sapiens · Liver-derived organoids (validation arm)
- **Organoid-forming capacity**: **none** — this is the only TROP2 subset with zero organoid output in the plating assay[r1]
- **Organoid counterpart**: the organoid `SERPINA1high` subset represents the hepatocyte-biased arm of the same axis[r1]
- **Caveat**: organoids down-regulate `ALB`/`AQP1`/`SFRP5` and up-regulate `MKI67`/`AGR2`/`MUC5AC`/`MUC5B` + WNT[r1]

## Distinguishing

- **vs [[hepatocyte]]**: mature hepatocytes are `-EPCAM -KRT19` and are recovered by *unbiased* sorting; this state is inside the EPCAM+ gate. Do not merge them purely on `ALB+`[r1]
- **vs [[epcam_trop2int_bipotent_progenitor]]**: `TROP2int` + `HES1/`+`PROX1/`+`SFRP5/`+`FGFR2/`+`FGFR3` and organoid-competent; this pole is TROP2-low/−, `ASGR1+`, and organoid-incompetent[r1]
- **vs [[cholangiocyte_epcam_krt19_high]]**: cholangiocytes are `KRT19high CFTRhigh CD24+ TROP2high`; here `-KRT19`[r1]
- **`ASGR1` is the practical anchor** when TROP2 is dropout-prone: `+ASGR1 +HNF4A +HP` with `EPCAM+` places a cell at this pole[r1]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Granularity**: annotated as `cell_state` (a position on a gradient), with `parent: epcam_trop2int_bipotent_progenitor` — the gradient's central bifurcation point[r1]
- **Why `cell_state` and not `cell_type`**: the paper reports a *continuum* graded by TROP2, not three discrete lineages; FateID is a probability-based fate-bias readout, not a lineage assignment[r1]
- **Sorting/isolation caveat**: the EPCAM+ compartment required enrichment sorting; the harsh digestion needed for mature ducts biases the recovered EPCAM+ composition toward `TROP2int KRT19low/−` cells[r1]
- **Marker IHC validation** for the compartment: `TACSTD2`, `FGFR2`, `TM4SF4`, `CLDN1`, `ANXA4`, `WWTR1`[r1]
- **No proliferation signal**: `MKI67`/`PCNA` stochastic; `-AFP`[r1]