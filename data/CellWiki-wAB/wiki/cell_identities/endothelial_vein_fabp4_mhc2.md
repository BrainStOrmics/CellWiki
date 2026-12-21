---
id: endothelial_vein_fabp4_mhc2
type: cell_identity
granularity: cell_state
title: FABP4+ MHC-II-High Venous EC (E08-veins-FABP4)
aliases: [E08-veins-FABP4, E08-veins-fabp4, FABP4+ vein EC, FABP4hi MHC-IIhi venous EC, capillary-FABP4 venous state]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_capillary_tmem100_scavenging, endothelial_vein_sele_proinflammatory, endothelial_vein_clu_mhc2, endothelial_artery_clu_low_collagen]
core_signature:
  rna:
    pos: [FABP4, PECAM1, CDH5, VWF, HLA-DRA, HLA-DRB1, CD74, HLA-DPA1, HLA-DPB1, HLA-DMA, HLA-DMB, HLA-DOA, HLA-DQA1]
    neg: [SELE, ICAM1, VCAM1, PROX1, COL1A1, COL4A1]
  protein:
    pos: [CD31]
---

# FABP4+ MHC-II-High Venous EC (E08-veins-FABP4)

> Venous endothelial state of the pan-cancer TEC compendium: `FABP4`-high on a pan-endothelial backbone **plus a strong MHC-II antigen-presentation module**, with `-SELE/-ICAM1/-VCAM1` (i.e. lacking the adhesion-program of the proinflammatory venous pole)[r1]. It is **NT-enriched** and **BRCA-enriched**, and — importantly — it is a **vein** state while the `FABP4` capillary state (`E12-capillaries-FABP4`) is **tumor-enriched**: `FABP4` therefore marks both a vein NT-state and a capillary tumor-state[r1].

## Contexts

### Homo sapiens · Pan-cancer (Pan-cancer / NT-enriched vein)
- **RNA** (`scRNA-seq`, 149,854 ECs, 19 solid tumor types, 575 patients, 723 T/NT samples; two-round unsupervised clustering): +FABP4[r1], +PECAM1[r1], +CDH5[r1], +VWF[r1], +HLA-DRA[r1], +HLA-DRB1[r1], +CD74[r1], +HLA-DPA1[r1], +HLA-DPB1[r1], +HLA-DMA[r1], +HLA-DMB[r1], +HLA-DQA1[r1], -SELE[r1], -ICAM1[r1], -VCAM1[r1], -PROX1[r1]
- **Cluster label**: `E08-veins-FABP4` — one of the venous subsets (with [[endothelial_vein_sele_proinflammatory]] E06, [[endothelial_vein_clu_mhc2]] E07, `E09-veins-COL4A1`, [[endothelial_vein_igfbp5_ephb4]] E10); full taxonomy in [[pan_cancer_tec_atlas_li2024]][r1]
- **T/NT polarity**: **NT-enriched** — part of the venous module that is relatively depleted from tumor tissue, in contrast with the collagen-high venous states `E09`/`E10`, which are tumor-enriched[r1]
- **MHC-II module**: carries the MHC-II gene set (`HLA-DMA/DMB/DOA/DPA1/DPB1/DQA1/DRA/DRB1/DRB5`) that is also a hallmark of `E06-veins-SELE` and `E07-veins-CLU`; the venous compartment as a whole is **MHC-II-high** relative to capillaries and arteries[r1]
- **Cancer-type enrichment**: enriched in **BRCA** (breast cancer), matching the organ-specific `FABP4` vascular program of breast tissue (see [[organ_specific_ec_program_retention]])[r1]
- **Adhesion axis**: unlike [[endothelial_vein_sele_proinflammatory]] (top leukocyte-endothelial adhesion AUCell score, 0.43), this state is **not** the adhesion-high vein subset and is not the T-cell-correlated pole[r1]
- **Clinical position**: **not** one of the two clinical poles (E02 tip / E06 vein) carrying the survival, AAT or ICB associations — see [[e02_e06_ratio_therapeutic_selection_axis]][r1]
- **TEC signature**: like all blood vascular compartments, venous subsets upregulate the pan-cancer [[pan_cancer_tec_signature]] in tumor despite the NT enrichment of this particular state[r1]
- **Spatial niche**: not validated spatially at subset level; MERFISH validation in the atlas targeted the CXCR4⁺ tip (malignant-adjacent) and ICAM1⁺ vein (T-cell-adjacent) niches only[r1]

## Distinguishing

- **vs [[endothelial_capillary_tmem100_scavenging]] / the `FABP4` capillary cluster (`E12-capillaries-FABP4`)**: **`FABP4` is shared** — but `E12` is a **capillary, tumor-enriched** state whereas this is a **venous, NT-enriched** state. Do not annotate on `FABP4` alone; resolve venous vs capillary identity with compartment markers and the T/NT direction[r1]. `E12-capillaries-FABP4` is also BRCA-enriched, which is exactly the confounder: in a breast-cancer sample, `FABP4` alone cannot discriminate the two.
- **vs [[endothelial_vein_sele_proinflammatory]] (E06-veins-SELE)**: E06 is the proinflammatory venous pole — `+SELE/+ICAM1/+VCAM1/+CCL2`, top adhesion score, highest T-cell correlation (TCGA R≈0.45–0.62), ICB-benefit-associated; this state lacks the adhesion module and carries no clinical association[r1].
- **vs [[endothelial_vein_clu_mhc2]] (E07-veins-CLU)**: the two share MHC-II-high status and NT enrichment; they differ on `CLU` (E07) vs `FABP4` (this state), and E07 is abundant in **PRAD** whereas this state is BRCA-enriched[r1].
- **vs [[endothelial_artery_clu_low_collagen]] (E15-arteries-CLU)**: `CLU`-high arterial, collagen-low state — a different compartment with a different T/NT behaviour and no MHC-II emphasis[r1].
- **vs [[endothelial_lyve1_lymphatic]] (E18-lymphatics-PROX1)**: lymphatic identity is `+PROX1/+LYVE1/+CCL21` with `FLT4/NRP2/TIE1`-high; this state is `-PROX1` blood venous endothelium[r1].
- **vs [[endothelial_ackr1_hev_like]]**: the LARC ACKR1⁺ HEV-like venule carries the active `ACKR1/SELP/SELE/IL33/MADCAM1` recruitment program; the MHC-II module here is not accompanied by a recruitment/adhesion program, so "MHC-II-high" ≠ "recruitment-competent" in this atlas (no lymph-node samples were profiled, so bona fide HEV clusters were not resolvable at all)[r1].

## Annotation Pitfalls

- **`FABP4` is shared across EC compartments and across non-EC cells**: it is high in a vein NT-state (`E08`), a capillary tumor-state (`E12`), and in adipocytes/macrophages. Gate on `+PECAM1/+CDH5/+VWF`, `-PTPRC`, and use T/NT direction plus compartment markers[r1].
- **MHC-II-high EC ≠ professional APC**: MHC-II transcripts in endothelium are IFNγ-inducible and their functional antigen-presenting capacity is far below macrophages; do not upgrade an `E08` call to "endothelial APC" on MHC-II alone (see [[ifng_endothelial_feedforward_antigen_presentation]])[r1].
- **Cluster names carry markers**: `E08-veins-FABP4` is a filtered figure label, not a formal taxonomy; keep it in `aliases`[r1].
- **EC scarcity**: median EC abundance **~2.8%** of the TME, no prior cell sorting; a rare venous subset's per-cancer frequency is the noisiest output of the atlas, and the BRCA enrichment is a compositional claim, not a validated abundance measurement[r1].
- **Residual integration bias**: imbalanced sample sizes across cancer types and platform differences in rare-cell capture can generate apparent cancer-type enrichment; the authors flag this explicitly as a caveat[r1].
- **NT enrichment is a residual statement**: it compares tumor vs normal-tissue samples pooled across cancers and does not mean the state is absent in tumor[r1].
- **No protein / spatial validation**: fine subsets in this atlas are scRNA-only; MHC-II protein-level confirmation in endothelium was shown in the LARC mIF/HUVEC work, not in this pan-cancer cohort[r1].
- **Do not use for prognosis**: subset-level clinical claims are restricted to E02 and E06; compartment-level signatures showed no significant clinical association[r1].

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- Child state of [[endothelial_cell]]; member of the E01–E18 pan-cancer TEC taxonomy registered in [[pan_cancer_tec_atlas_li2024]].
- **Cross-compartment `FABP4` pairing**: `E08-veins-FABP4` (NT-enriched vein) vs `E12-capillaries-FABP4` (tumor-enriched capillary) — a concrete example of a single marker marking opposite T/NT states in two compartments, and of why marker-only annotation fails in this atlas.
- **Organ program link**: `FABP4` is also the breast-cancer organ-specific vascular program retained in tumor ([[organ_specific_ec_program_retention]]).
- **Resource**: pan-cancer EC portal `http://pan-endo.cancer-pku.cn/`[r1].