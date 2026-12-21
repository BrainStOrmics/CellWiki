---
id: endothelial_vein_igfbp5_ephb4
type: cell_identity
granularity: cell_state
title: EPHB4+ Venous EC (E10-veins-IGFBP5)
aliases: [E10-veins-IGFBP5, E10-veins-igfbp5, EPHB4+ vein EC, EPHB4hi venous EC, IGFBP5+ venous EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_vein_sele_proinflammatory, endothelial_vein_clu_mhc2, endothelial_vein_fabp4_mhc2, endothelial_artery_col1a1_activated]
core_signature:
  rna:
    pos: [EPHB4, IGFBP5, PECAM1, CDH5, VWF, COL1A1, COL4A1, COL4A2, NR2F2]
    neg: [SELE, ICAM1, VCAM1, PROX1, EFNB2]
  protein:
    pos: [CD31]
---

# EPHB4+ Venous EC (E10-veins-IGFBP5)

> Venous endothelial state of the pan-cancer TEC compendium: **`EPHB4`-high** (the venous-morphogenesis receptor tyrosine kinase) with a **collagen-high** extracellular-matrix program and `IGFBP5` as the cluster's second anchor marker[r1]. It is **tumor-enriched** — one of the few venous states that expands in tumor, together with `E09-veins-COL4A1` — the mirror image of the NT-enriched venous states [[endothelial_vein_sele_proinflammatory]] (E06), [[endothelial_vein_clu_mhc2]] (E07) and [[endothelial_vein_fabp4_mhc2]] (E08)[r1].

## Contexts

### Homo sapiens · Pan-cancer (Pan-cancer / tumor-enriched vein)
- **RNA** (`scRNA-seq`, 149,854 ECs, 19 solid tumor types, 575 patients, 723 T/NT samples; two-round unsupervised clustering): +EPHB4[r1], +IGFBP5[r1], +PECAM1[r1], +CDH5[r1], +VWF[r1], +COL1A1[r1], +COL4A1[r1], +COL4A2[r1], +NR2F2[r1], -SELE[r1], -ICAM1[r1], -VCAM1[r1], -PROX1[r1]
- **Cluster label**: `E10-veins-IGFBP5` — one of the venous subsets with [[endothelial_vein_sele_proinflammatory]] (E06), [[endothelial_vein_clu_mhc2]] (E07), [[endothelial_vein_fabp4_mhc2]] (E08) and `E09-veins-COL4A1`; full taxonomy in [[pan_cancer_tec_atlas_li2024]][r1]
- **T/NT polarity**: **tumor-enriched** — the veins as a compartment are broadly **expanded NT→T**, but the expansion is carried by the collagen-high venous states (`E09`, `E10`), while the MHC-II-high/adhesion states `E06`/`E07`/`E08` are NT-enriched[r1]
- **Venous morphogenesis**: `EPHB4` is the canonical venous/angiogenic guidance receptor (its arterial ligand is `EFNB2`); the cluster's venous identity is therefore anchored by a morphogenesis receptor rather than by an adhesion or MHC-II program[r1]
- **Collagen-formation axis**: collagen-high by AUCell collagen-formation score, consistent with the pan-cancer observation that tumor-enriched EC states upregulate the collagen program (see [[angiogenesis_collagen_formation_coupling]] and [[pan_cancer_tec_signature]])[r1]
- **Cancer-type enrichment**: `E09-veins-COL4A1` is uniquely abundant in **OV**; `E10` itself carries no single-cancer specificity claim, but comes from the same tumor-enriched collagen-high venous pool[r1]
- **Not the clinical pole**: this state is **not** the ICB/AAT-associated venous pole. The adhesion-high, T-cell-correlated, favorable-OS venous subset is [[endothelial_vein_sele_proinflammatory]] (E06) — see [[e02_e06_ratio_therapeutic_selection_axis]][r1]
- **Spatial niche**: subset-level spatial validation was performed for the CXCR4⁺ tip (malignant-adjacent core) and ICAM1⁺ vein (T-cell-adjacent) niches; a collagen-high venous state's own niche is unresolved[r1]
- **Organ retention**: venous identity programs are retained but diminished in tumor (see [[organ_specific_ec_program_retention]])[r1]

## Distinguishing

- **vs [[endothelial_vein_sele_proinflammatory]] (E06-veins-SELE)**: E06 is the **proinflammatory** venous pole — `+SELE/+ICAM1/+VCAM1/+CCL2`, top leukocyte-endothelial adhesion AUCell score (0.43), highest T-cell correlation (TCGA R≈0.45–0.62), ICB-benefit-associated (R=0.72), and **NT-enriched**. This state is collagen-high, lacks the adhesion module, is **tumor-enriched**, and carries no clinical association[r1].
- **vs [[endothelial_vein_clu_mhc2]] (E07) and [[endothelial_vein_fabp4_mhc2]] (E08)**: those are `CLU`-high / `FABP4`-high **MHC-II-high** NT-enriched veins; this state is `EPHB4/IGFBP5`-high, collagen-high and tumor-enriched — the MHC-II axis and the T/NT direction are both inverted[r1].
- **vs `E09-veins-COL4A1`**: the two collagen-high tumor-enriched veins differ by anchor: `EPHB4/IGFBP5` (this state) vs `COL4A1/COL4A2`; E09 is notable for unique **OV** abundance[r1].
- **vs [[endothelial_artery_col1a1_activated]] (E16-arteries-COL1A1)**: both are collagen-high tumor-enriched states (arterial vs venous) — the parallel tumor-expansion of collagen-high states across the arterial and venous compartments is the coupling described in [[angiogenesis_collagen_formation_coupling]]; use `EPHB4/NR2F2` (vein) vs `JAG1/EFNB2/HEY1/HES1` (artery) to separate them[r1].
- **vs [[endothelial_lyve1_lymphatic]] (E18)**: lymphatic endothelium is `+PROX1/+LYVE1/+CCL21`, `FLT4/NRP2/TIE1`-high, and **depleted** in tumor; this is `-PROX1` blood venous endothelium[r1].
- **vs [[endothelial_ackr1_hev_like]]**: ACKR1⁺ HEV-like venule endothelium carries the `ACKR1/SELP/SELE/IL33/MADCAM1` recruitment program; this state does not[r1].

## Annotation Pitfalls

- **`EPHB4` is not vein-exclusive**: it is a broadly expressed angiogenic receptor, present on arterial endothelium and on tip/stalk cells in some contexts, and `EPHB4` transcript is also found in some tumor cells. Require the pan-EC backbone (`+PECAM1/+CDH5/+VWF`) plus venous markers (`NR2F2`, `-EFNB2` arterial) before calling this state[r1].
- **`IGFBP5` is highly non-specific**: it is a secreted ECM-binding protein expressed by fibroblasts, myofibroblasts and stressed cells — in a tumor sample, an `IGFBP5`-high cluster can be stromal. `IGFBP5` is a cluster *label*, not a gating marker[r1].
- **"collagen-high EC" ≠ collagen-producing fibroblast**: `COL1A1` expression in an EC cluster in whole-tissue scRNA-seq must be interpreted alongside `-DCN/-LUM` and the EC identity module; conversely, do not drop `COL1A1`+ ECs from the EC compartment automatically[r1].
- **Cluster names carry markers**: `E10-veins-IGFBP5` is a figure label, not a formal taxonomy; keep it in `aliases`[r1].
- **EC scarcity & two-round clustering**: median EC abundance **~2.8%** of the TME with no prior sorting; fine subsets were resolved only by a second, within-compartment clustering round, so tumour-enrichment residuals for a low-abundance venous state are sensitive to the sample composition of each cancer type[r1].
- **Residual integration bias**: imbalanced sample sizes and platform variability in rare-cell capture are flagged by the authors as an unresolved caveat for exactly this kind of claim[r1].
- **No protein or spatial validation at subset level**: the atlas is scRNA-only for fine subsets; MERFISH targeted only the two clinical poles[r1].
- **Do not use for prognosis or therapy selection**: subset-level clinical associations were found for E02 and E06 only; compartment-level (tip vs vein) signatures showed **no** significant clinical association[r1].

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- Child state of [[endothelial_cell]]; member of the E01–E18 pan-cancer TEC taxonomy registered in [[pan_cancer_tec_atlas_li2024]].
- **T/NT polarity partner**: [[endothelial_vein_sele_proinflammatory]] (E06) — the tumor-enriched, collagen-high vein state vs the NT-enriched, adhesion-high vein state, i.e. the venous compartment's internal split along the collagen/adhesion axis.
- **Coupling**: the co-expansion of collagen-high states across veins (`E10`, `E09`) and arteries ([[endothelial_artery_col1a1_activated]] E16) underlies the [[angiogenesis_collagen_formation_coupling]] observation (R=0.49 across all ECs; R=0.6 across cancer types).
- **Resource**: pan-cancer EC portal `http://pan-endo.cancer-pku.cn/`[r1].