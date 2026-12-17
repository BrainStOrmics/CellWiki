---
id: epcam_trop2int_bipotent_progenitor
type: cell_identity
granularity: cell_type
title: TROP2int EPCAM+ Putative Human Liver Bipotent Progenitor (HES1+ PROX1+ SFRP5+ FGFR2/3+; MUC6high in c7)
aliases: [TROP2int progenitor, Putative human liver bipotent progenitor, EPCAM+ TROP2int, Human liver progenitor, clusters 1 2 5 6 7, MUC6high progenitor (c7)]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [epcam_trop2low_hepatocyte_biased, cholangiocyte_epcam_krt19_high, cholangiocyte_cxcl8_mmp7_subset]
core_signature:
  rna:
    pos: [EPCAM, TACSTD2, HES1, PROX1, SFRP5, FGFR2, FGFR3]
    lo: [KRT19, CFTR, ALB]
    neg: [AFP]
  protein:
    pos: [EPCAM, TROP2, FGFR2]
---

# TROP2int EPCAM+ Putative Human Liver Bipotent Progenitor

> Central anchor of the human liver TROP2 gradient: `EPCAM+ TACSTD2(TROP2)int HES1+ PROX1+ SFRP5+ FGFR2+ FGFR3+` with *lower* `KRT19`/`CFTR`; **FateID gives ≈ equal hepatocyte vs cholangiocyte fate probability** at this point[r1].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`, enrichment-sorted EPCAM+): +EPCAM[r1], +TACSTD2/TROP2 at intermediate level[r1], +HES1[r1], +PROX1[r1], +SFRP5[r1], +FGFR2[r1], +FGFR3[r1], lo:KRT19[r1], lo:CFTR[r1], -AFP[r1]
- **Cluster composition**: central clusters **1, 2, 5, 6, 7**; cluster 7 is distinguished by `hi:MUC6`[r1]
- **Lineage inference** (`FateID`, `StemID2`, diffusion maps): equipotential hepatocyte/cholangiocyte fate; `StemID2` + diffusion maps support a **bifurcation at this central point**[r1]
- **Proliferation**: `MKI67`/`PCNA` detected only **stochastically** — this is not a transcriptionally cycling population[r1]
- **Spatial** (`IHC`): TROP2 marks bile ducts/ductules; validated novel markers for the compartment are `TACSTD2`, `FGFR2`, `TM4SF4`, `CLDN1`, `ANXA4`, `WWTR1`[r1]

### Homo sapiens · Liver-derived organoids (validation arm)
- **Organoid-forming capacity**: highest of the three TROP2 subsets[r1]
- **Single-cell cultures**: TROP2^int single-cell-derived cultures confirm **clonal bipotency** (both hepatocyte-like and cholangiocyte-like output from one cell)[r1]
- **Fidelity caveat**: organoids down-regulate `ALB`, `AQP1`, `SFRP5` and up-regulate `MKI67`, `AGR2`, `MUC5AC`, `MUC5B` + WNT signaling — a proliferative/intestinal-like state rather than a faithful patient-cell surrogate; **in vivo lineage potential remains undemonstrated**[r1]

## Distinguishing

- **vs [[epcam_trop2low_hepatocyte_biased]]**: hepatocyte-biased pole is `TROP2low/−`, `+ALB +HP +HNF4A +ASGR1`, and has **zero** organoid-forming capacity[r1]
- **vs [[cholangiocyte_epcam_krt19_high]]**: mature cholangiocytes are `TROP2high KRT19high CFTRhigh CD24+`; the progenitor is `TROP2int` with lower `KRT19`/`CFTR` and `+HES1/+PROX1/+SFRP5`[r1]
- **vs [[cholangiocyte_cxcl8_mmp7_subset]]**: the `+CXCL8` (c8) / `+MMP7` (c4, c13) clusters are the cholangiocyte-biased terminal pole, not the bifurcation point[r1]
- **Not a hepatoblast**: `-AFP`; the human progenitor state here is AFP-negative, which argues against a hepatoblast-like identity[r1]
- **Gradient, not three types**: the TROP2 axis is reported as a *continuum* whose TROP2 level anti-correlates with hepatocyte fate bias — treat these three pages as poles/positions, not hard lineage boundaries[r1] (see [[epcam_trop2_gradient_bifurcation_fateid]])

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Terminology caution**: "putative" is load-bearing — the bipotency claim rests on FateID/StemID2/diffusion-map inference plus in vitro organoid cloning, **not** on in vivo lineage tracing[r1]
- **Isolation bias**: harsh digestion required for mature ducts means the observed EPCAM+ composition is *enriched* for `TROP2int KRT19low/−` cells relative to the true tissue fraction[r1]
- **Sorting**: EPCAM+ compartment required enrichment sorting (unbiased sorting returns hepatocytes + immune cells)[r1]
- **Shared disease/model program**: HCC cells and FRG-humanized-mouse hepatocytes both converge on a WNT + Hedgehog program resembling this progenitor state — see [[hepatocellular_carcinoma_cell_akr1b10_il32]] and [[aizarani2019_human_liver_atlas]][r1]
- **Assay**: plate-based mCEL-Seq2, ~150–200k reads/cell; 10,372 QC-passed cells, 9 donors, non-diseased resection margins[r1]