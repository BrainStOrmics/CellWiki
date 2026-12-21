---
id: hepatocellular_carcinoma_cell_akr1b10_il32
type: cell_identity
granularity: cell_state
title: Hepatocellular Carcinoma Cell (AKR1B10+ IL32+; CYP2E1/CYP2C8/CPS1 loss; WNT+Hedgehog)
aliases: [HCC cell, Hepatocellular carcinoma cell, AKR1B10+ tumor cell, IL32+ HCC cell, Malignant hepatocyte, HCC malignant cell]
cl_id: CL:0000182
parent: hepatocyte
confused_with: [hepatocyte, epcam_trop2int_bipotent_progenitor, epcam_trop2low_hepatocyte_biased, cholangiocyte_epcam_krt19_high]
core_signature:
  rna:
    pos: [AKR1B10, IL32]
    neg: [CYP2E1, CYP2C8, CPS1]
  protein:
    pos: [AKR1B10]
---

# Hepatocellular Carcinoma Cell (AKR1B10+ IL32+)

> Malignant hepatocyte state from HCC-bearing livers: **loses** the differentiated hepatocyte metabolic program (`-CYP2E1 -CYP2C8`, periportal `-CPS1`, loss of the general hepatocyte metabolic signature) and **gains `+AKR1B10 +IL32`** (IHC-confirmed) plus **WNT and Hedgehog signaling**, **converging on the normal EPCAM+ progenitor transcriptional program**[r1].

## Contexts

### Homo sapiens · Liver (HCC)
- **RNA** (`mCEL-Seq2`, 3 patients, **1,282 cells**, `CD45+`/`CD45−` sorted): +AKR1B10[r1], +IL32[r1], -CYP2E1[r1], -CYP2C8[r1], -CPS1[r1]
- **Loss of zonation**: the periportal `CPS1` pole and the general hepatocyte metabolic signature are lost, alongside `CYP2E1`/`CYP2C8` — the porto-central axis ([[hepatocyte_lsec_cozonation_scavenger_module]]) is flattened in tumour cells[r1]
- **Gain**: `AKR1B10` and `IL32`, both **IHC-confirmed** at the protein level[r1]
- **Pathway program**: `prog:WNT` + `prog:Hedgehog` signaling active in these cells[r1]
- **Convergence**: the tumour transcriptional program **converges on the normal EPCAM+ progenitor program** — the same TROP2-graded compartment documented in [[epcam_trop2int_bipotent_progenitor]] and [[epcam_trop2_gradient_bifurcation_fateid]][r1]
- **Annotation discipline**: this is a *transformation state* annotated separately; it must not be used to redefine the normal [[hepatocyte]] identity[r1]

### Homo sapiens-derived · FRG humanized mouse liver (model-adaptation comparison)
- **Engrafted human hepatocytes** (311 cells, `Fah-/- Rag2-/- Il2rg-/-` + Ad-uPA) retain `+ALB +PCK1` but **up-regulate `+AKR1B10`**, down-regulate hemostasis genes and up-regulate **WNT/Hedgehog + cell-cycle** — a program **shared with HCC cells and with liver organoids**[r1]
- **Interpretation caveat**: because the model-adaptation program and the HCC program overlap, `AKR1B10`/WNT-Hedgehog gain in a PDX/organoid model **cannot be read as tumour-intrinsic** without an in vivo comparator[r1]
- **Cross-dataset comparison** is **DGE-based only** (datasets clustered separately, no joint embedding)[r1]

## Distinguishing

- **vs [[hepatocyte]]** (primary confusion): tumour cells **remain `ALB+`**, so `ALB` cannot separate them. Use the *loss* combination (`-CPS1 -CYP2E1 -CYP2C8`, collapsed zonation) plus the *gain* combination (`+AKR1B10 +IL32`)[r1]
- **vs [[epcam_trop2int_bipotent_progenitor]]**: the progenitor is `+EPCAM +TACSTD2int +HES1 +PROX1 +SFRP5 +FGFR2/3` and `-AFP`; HCC cells converge on a progenitor-*like* WNT/Hedgehog program but are distinguished by `+AKR1B10 +IL32` and by the hepatocyte-metabolic loss. Convergence ≠ identity[r1]
- **vs [[epcam_trop2low_hepatocyte_biased]]**: the TROP2^low/− EPCAM+ cell is `+ALB +HP +HNF4A +ASGR1` with an intact hepatocyte-biased program; HCC cells have lost the metabolic signature[r1]
- **vs [[cholangiocyte_epcam_krt19_high]]**: cholangiocyte-biased pole is `hi:KRT19 hi:CFTR TROP2hi`; `AKR1B10/IL32` is not a ductal marker[r1]
- **`AKR1B10` alone is not malignancy**: it is also induced in FRG-engrafted and organoid hepatocytes — an AKR1B10+ cell in a model system is not automatically a tumour cell[r1]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Disease arm scale**: **3 patients, 1,282 cells**, `CD45+`/`CD45−` sorted — small; patient-level heterogeneity is not resolvable, and no `cell_state` children are created from this arm[r1]
- **Assay**: plate-based mCEL-Seq2, ~150–200k reads/cell (same chemistry as the non-diseased arm, 10,372 QC-passed cells, 9 donors)[r1]
- **Tumour endothelium (context, not this page)**: HCC ECs gain `CD34 PLVAP AQP1 COL4A2 SPARC` and lose `CLEC4G` → a MaVEC-like endothelium — see [[mavec_cd34_aqp1]][r1]
- **Conflict to watch (logged)**: "HCC converges on the normal EPCAM+ progenitor program" is a **transcriptome-level analogy** from a 3-patient arm; it is in tension with the loss-of-hepatocyte-metabolic-program direction (dedifferentiation) and with `AFP`-negativity of the normal progenitor. Both statements kept; see `contradictions.md`[r1]
- **Sampling caveat**: HCC samples come from resection margins of the same donor pool used for the "non-diseased" arm (colorectal metastasis / cholangiocarcinoma margins, no chronic liver disease) — this is **not** a cirrhosis-background HCC cohort[r1]
- Related: [[hepatocyte]], [[epcam_trop2int_bipotent_progenitor]], [[mavec_cd34_aqp1]], context [[aizarani2019_human_liver_atlas]]