---
id: cholangiocyte_epcam_krt19_high
type: cell_identity
granularity: cell_type
title: Mature Cholangiocyte (EPCAM+ KRT19high CFTRhigh CD24+; TROP2high; KRT7+ KRT8/18+ SOX9+ AQP1+ ANXA4+ PIGR+ DEFB1+ SPP1+)
aliases: [Cholangiocyte, Mature cholangiocyte, Large cholangiocyte, Bile duct cell, KRT19high cholangiocyte, TROP2high cholangiocyte, EPCAM+ KRT19high ductal cell, Chol-4, Mature large cholangiocyte (Chol-4), KRT7+ SOX9+ cholangiocyte]
cl_id: CL:0000068
parent: epithelial_cell
confused_with: [cholangiocyte_cxcl8_mmp7_subset, epcam_trop2int_bipotent_progenitor, hepatocyte, small_cholangiocyte_hlnf1b_bcl2, cholangiocyte_bipotent_progenitor_anpep_notch2, cholangiocyte_cv_hepatocyte_like_cyp3a4]
core_signature:
  rna:
    pos: [KRT7, KRT19, SOX9, AQP1, ANXA4, PIGR, DEFB1, CD24]
    neg: [ALB, PCK1, ASGR1, BCL2]
  protein:
    pos: [EPCAM, KRT19, TROP2]
    neg: [BCL2]
---

# Mature Cholangiocyte (EPCAM+ KRT19high CFTRhigh CD24+)

> The **TROP2-high, cholangiocyte-biased terminal pole** of the EPCAM+ epithelial continuum in human liver; gating `EPCAM+ KRT19hi CFTRhi CD24+ TACSTD2(TROP2)hi`, `-ALB`[r1]. Independently recovered as the mature large-duct state `KRT7+ KRT8/18+ SOX9+ AQP1+ ANXA4+ PIGR+ DEFB1+ CD24+ SPP1+` (**Chol-4**) in a paired scRNA-seq + snRNA-seq + Visium donor-liver atlas[r2].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`): +EPCAM[r1], hi:KRT19[r1], hi:CFTR[r1], +CD24[r1], hi:TACSTD2/TROP2[r1], -ALB[r1]
- **Position on the TROP2 gradient**: TROP2-high pole; TROP2 anti-correlates with hepatocyte fate bias and is highest in mature cholangiocytes[r1]
- **IHC**: TROP2 is restricted to bile ducts / ductules, matching the ductal assignment of this identity[r1]
- **Subsets**: intra-population structure splits into `+CXCL8` (cluster 8) and `+MMP7` (clusters 4, 13) — see [[cholangiocyte_cxcl8_mmp7_subset]][r1]

### Homo sapiens · Liver (normal donor, caudate lobe)
- **RNA** (`scRNA` + `snRNA`, paired 10x 3′; Harmony integration after per-dataset scaling): **Chol-4 = mature large cholangiocyte**; +KRT7[r2], +KRT8[r2], +KRT18[r2], +KRT19[r2], +SOX9[r2], +ANXA4[r2], +AQP1[r2], +PIGR[r2], +DEFB1[r2], +CD24[r2], +SPP1[r2], -BCL2[r2]
- **Functional enrichment**: cell polarity, ion transport and ABC-transporter gene sets — the transport/barrier pole of the biliary tree[r2]
- **Modality balance**: **equally captured by scRNA-seq and snRNA-seq** (in contrast to the nuclei-rich progenitor/small-cholangiocyte states) — cholangiocytes overall are 3.4% of nuclei vs 2.4% of cells[r2]
- **Adjacent states in the same atlas**: [[small_cholangiocyte_hlnf1b_bcl2]] (Chol-5, `+BCL2`, nuclei-only), [[cholangiocyte_bipotent_progenitor_anpep_notch2]] (Chol-1), [[hepatic_progenitor_chol2_chol6_proliferative]] (Chol-2/Chol-6), [[cholangiocyte_cv_hepatocyte_like_cyp3a4]] (Chol-3)[r2]
- **Reference-mapping asymmetry**: scmap-cell projection of Chol-4 (and Chol-1) onto prior healthy-liver scRNA-seq succeeds, whereas the intermediate Chol-2/Chol-3/Chol-5/Chol-6 states are unrecoverable — a **combined sc+sn reference** is required[r2]

## Distinguishing

- **vs [[epcam_trop2int_bipotent_progenitor]]**: the progenitor is TROP2^int with `+HES1`, `+PROX1`, `+SFRP5`, `+FGFR2`, `+FGFR3` and *lower* `KRT19`/`CFTR`; mature cholangiocytes are `hi:KRT19`, `hi:CFTR` and TROP2-high[r1]
- **vs [[cholangiocyte_cxcl8_mmp7_subset]]**: that page carries the `+CXCL8` / `+MMP7` sub-structure of *this* population; use it only after `EPCAM+ KRT19hi TROP2hi` is already established[r1]
- **vs [[hepatocyte]]**: `-ALB/-PCK1` vs `+ALB/+PCK1/+CPS1`; note that the TROP2^low/− pole shares `ALB` and is a different entity[r1]
- **vs [[epcam_trop2low_hepatocyte_biased]]**: `+ASGR1 +HNF4A +HP` and TROP2-low/− marks the hepatocyte-biased pole, not the duct[r1]
- **vs [[small_cholangiocyte_hlnf1b_bcl2]]**: the small-duct cholangiocyte is **`+BCL2`** with `+HNF1B +ONECUT1` and stemness/WNT programs; it is **IHC-confirmed duct-restricted** and its BCL2 positivity separates small from large cholangiocytes[r2]. Mature large cholangiocytes are `-BCL2`[r2]. Note that the two populations were separated on a **snRNA-seq-dominated** comparison (177 nuclei vs 33 cells for Chol-5), so the small/large split is depth- and preparation-sensitive[r2]
- **vs [[cholangiocyte_bipotent_progenitor_anpep_notch2]]**: the Chol-1 bipotent progenitor is `+ANPEP(CD133) +FGFR3 +POU5F1 +FOXO3 +GATA6 +RUNX2 +SOX6` with a `NOTCH2/RBPJ/MAML2-4` module and **lacks mature cholangiocyte markers**; mature cholangiocytes carry the full `KRT7/KRT8/KRT18/KRT19 AQP1 PIGR DEFB1` program[r2]
- **vs [[hepatic_progenitor_chol2_chol6_proliferative]]**: Chol-2/Chol-6 are `+HNF4A +FOXA2 +PROX1 +ONECUT1/2 +HES1 +JAG1` progenitors (Chol-6 additionally cycling) and sit *between* the bipotent progenitor and the mature duct, rather than at the terminal pole[r2]
- **vs [[cholangiocyte_cv_hepatocyte_like_cyp3a4]]**: Chol-3 is a ductal cell that has turned on hepatocyte-like metabolic machinery (`+CYP3A4 +GPC6 +AOX1 +HNF4A`, bile-metabolism transporters `ABCA8/ABCA6/HAO1/ABCA1/SLC27A2`); mature cholangiocytes keep the transport/barrier program without the pericentral hepatocyte program[r2]
- **Naming caution across atlases**: [r1] gates on the **TROP2/KRT19 axis** (unpaired mCEL-Seq2, EPCAM-enriched); [r2] gates on **KRT7/KRT8/KRT18/SOX9/AQP1/PIGR** (paired 10x, unbiased + nuclei). Both converge on a mature large-duct cholangiocyte, but the two panels do **not** share a marker set — never treat "TROP2-high" and "Chol-4" as interchange log-free synonyms in a cross-dataset query[r1][r2]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47
- [r2] Andrews, T. S., et al. (2022). Single-Cell, Single-Nucleus, and Spatial RNA Sequencing of the Human Liver Identifies Cholangiocyte and Mesenchymal Heterogeneity. Hepatology Communications. 10.1002/hep4.1854 | year: 2022 | if: na | weight: 1

## Notes

- **Isolation bias (critical)**: mature bile-duct cells require harsh digestion, so the dissociation protocol likely **enriches TROP2^int KRT19^low/− immature ductal cells** over this population; the true `KRT19high` tissue fraction is presumed higher than observed[r1]. Hence **observed cluster proportions ≠ tissue abundance** — see `contradictions.md` entry 17; do not read the enrichment-sorted mCEL-Seq2 composition as a tissue fraction[r1]
- **Sorting**: the EPCAM+ compartment as a whole required enrichment sorting — unbiased sorting returns almost only hepatocytes + immune cells[r1]
- **Validated novel markers** (IHC-confirmed across the EPCAM+ compartment): `TACSTD2 (TROP2)`, `FGFR2`, `TM4SF4`, `CLDN1`, `ANXA4`, `WWTR1`[r1]
- **Organoid counterpart**: `KRT19high` organoids represent the cholangiocyte-biased arm of the organoid TROP2 axis; organoid-forming capacity is *lower* and organoids smaller than for TROP2^int[r1]
- **Proliferation caveat**: `MKI67`/`PCNA` are only stochastically detected in the EPCAM+ compartment; `AFP` is negative throughout, arguing against a hepatoblast-like state[r1]
- **Recovery-bias correction from a second atlas**: [r2] samples the liver **without EPCAM enrichment** and with a paired nuclei arm, and still finds cholangiocytes to be the *nuclei-favored* compartment (3.4% of nuclei vs 2.4% of cells) while **Chol-4 itself is captured equally by both modalities**[r2]. This partially answers the [r1] isolation caveat (mature ducts systematically under-collected after harsh digestion): the mature large-duct state is the *robustly* recoverable cholangiocyte, whereas the immature/intermediate cholangiocyte states (Chol-1, Chol-2, Chol-5, Chol-6) are the ones lost by a whole-cell-only protocol[r1][r2]
- **Assay note**: [r2] integrates scRNA-seq and snRNA-seq by per-dataset scaling followed by **Harmony** (the two modalities do not co-cluster natively) — see [[harmony_batch_integration_paired_sc_sn]][r2]
- **Contexts**: [[aizarani2019_human_liver_atlas]], [[andrews2022_human_liver_paired_sc_sn_rna_atlas]]