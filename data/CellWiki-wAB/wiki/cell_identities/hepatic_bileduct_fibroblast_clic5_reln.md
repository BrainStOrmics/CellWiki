---
id: hepatic_bileduct_fibroblast_clic5_reln
type: cell_identity
granularity: cell_type
title: Bile-Duct Hepatic Fibroblast (Clic5+ Reln+); plus Ccl2+ Cd44+ Vcam1+ peri-portal steatotic fibroblast in NASH
aliases: [Bile-duct fibroblast, Bile duct-associated fibroblast, Clic5+ Reln+ hepatic fibroblast, Portal fibroblast (mouse), Ccl2+ Cd44+ Vcam1+ steatotic fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [hepatic_cv_fibroblast_mfap4_svep1, hepatic_stellate_cell, hepatic_portal_fibroblast_desmin_human, fibroblast]
core_signature:
  rna:
    pos: [Clic5, Reln]
    neg: [Mfap4, Svep1, Ptprc]
---

# Bile-Duct Hepatic Fibroblast (Clic5+ Reln+)

> `CD45−` hepatic fibroblast of the **portal / bile-duct niche**, gating `Clic5+ Reln+ Mfap4− Svep1−`. The complement of the central-vein fibroblast ([[hepatic_cv_fibroblast_mfap4_svep1]]) in the murine hepatic fibroblast split of Guilliams 2022[r1].
>
> **Disease substate carried on this page**: in Western-diet NASH a **`Ccl2+ Cd44+ Vcam1+`** fibroblast subset is **enriched periportally in steatotic regions** — the paper's **candidate LAM-recruiting niche**[r1].

## Contexts

### Mus musculus · Liver (steady state)
- **RNA** (`scRNA-seq` + `snRNA-seq`, CD45− compartment): +Clic5[r1], +Reln[r1], -Mfap4[r1], -Svep1[r1], -Ptprc/CD45[r1]
- **Niche assignment**: **bile-duct / portal-zone associated** — matches the anatomical seat of the bile-duct LAM ([[lam_bile_duct_gpnmb_trem2_spp1]]) and of the portal cDC populations in the same atlas[r1]
- **Complementarity**: mutually exclusive with the CV fibroblast on `Clic5`/`Reln` — this page is `Clic5+ Reln+`, the CV fibroblast `Clic5− Reln−`; `Mfap4`/`Svep1` is the reciprocally used axis[r1]
- **Cross-species scope**: the `Clic5`/`Reln` partition is documented in **mouse**; human stromal cells were retrieved by snRNA-seq only (no surface markers obtained for human stromal cells) and small fibroblast subsets are under-sampled[r1]

### Mus musculus · Liver (NASH / Western diet 24–36 wk)
- **Δ abundance**: **↑ fibroblasts** in the steatotic NASH liver overall[r1]
- **Emergent substate**: a **`Ccl2+ Cd44+ Vcam1+`** fibroblast subset expands and is **enriched periportally in steatotic regions**[r1]
- **Functional reading (proposed, not proven)**: the `Ccl2` chemokine output makes this subset the **candidate recruiter for LAMs** (bile-duct lipid-associated macrophages, [[lam_bile_duct_gpnmb_trem2_spp1]]) in the steatotic peri-portal niche. Note the tension with the LAM side of the same paper: the Differential NicheNet analysis found **no conserved LAM-specific ligand–receptor pairs**, and LAM induction was reproduced in vitro by **acetylated LDL + CSF1** alone — i.e. **lipid-driven**, not niche-contact-driven (see [[lam_lipid_driven_induction_acetylated_ldl]])[r1]
- **HSC–fibroblast overlap**: NASH data show overlap between HSCs and fibroblasts, suggesting a **possible trajectory** — explicitly **unvalidated in vivo**[r1]

### Homo sapiens · Liver (portal zone)
- **Protein imaging** (`MICS`, 100-plex): a **`DESMIN+` portal fibroblast** subset is visible in human liver by cyclic protein imaging but was **missed by snRNA-seq** — recorded on [[hepatic_portal_fibroblast_desmin_human]]. Do **not** treat that human `DESMIN+` cell as this murine `Clic5+ Reln+` cell: the marker axes differ and no cross-species equivalence was shown[r1]

## Distinguishing

- **vs [[hepatic_cv_fibroblast_mfap4_svep1]]**: `Clic5`/`Reln` positive here vs negative there; `Mfap4`/`Svep1` the reciprocal. Plus the anatomical address — bile duct/portal vs central vein[r1]
- **vs [[hepatic_stellate_cell]]**: HSCs occupy the perisinusoidal space of Disse; this is an ECM fibroblast of the portal/bile-duct niche. The NASH **HSC–fibroblast overlap** is a trajectory hypothesis, **not** evidence that they are the same cell type[r1]
- **vs [[hepatic_portal_fibroblast_desmin_human]]**: that is a human `DESMIN+` population detected by MICS and absent from the snRNA-seq data; this page is a murine `Clic5+ Reln+` cluster. Same neighbourhood, different species and different assay — no equivalence claim[r1]
- **vs [[lam_bile_duct_gpnmb_trem2_spp1]]**: the LAM is a **macrophage** (`GPNMB+ TREM2+ SPP1+`, `+Ptprc`); this is `-Ptprc` CD45− stroma. The `Ccl2+` fibroblast is proposed as the LAM's recruiter, i.e. **different cell, interacting partner**[r1]
- **`Ccl2` is not this cell's identity**: `Ccl2` is also carried by many myeloid and endothelial compartments; only the `Clic5+ Reln+` background plus the peri-portal steatotic address makes the `Ccl2+ Cd44+ Vcam1+` reading a fibroblast substate[r1]

## Annotation Pitfalls

- **The LAM-recruiting claim is a prediction**: Differential NicheNet is a computational ligand–receptor inference; the paper found **no conserved LAM-specific LR pairs**, so `Ccl2 → (CCR2 on LAMs)` should be read as a hypothesis, with the lipid-driven alternative (ac-LDL) held in parallel[r1]
- **Do not import the CV fibroblast's disease story here or vice versa**: the peri-portal steatotic enrichment belongs to the `Ccl2+ Cd44+ Vcam1+` subset; a blanket "hepatic fibroblasts expand in NASH" statement loses the zonation information[r1]
- **Enzymatic digestion vs nuclei**: murine proportions differ between dissociation workflows and snRNA-seq; snRNA-seq best recapitulates true in vivo frequencies, so cluster proportions should be quoted from nuclei[r1]
- **Small stromal clusters are sampling-fragile**: in the human arm, stromal subsets were recovered by snRNA-seq only and small fibroblast subsets are under-sampled; absence of a cluster in human is not evidence of absence[r1]
- **`Reln` is not unique to this cell**: `Reln` is expressed in many tissues (including CNS neurons); it only discriminates here against the CV fibroblast within the hepatic CD45− compartment[r1]

## References

- [r1] Guilliams, M., Cellier, M. S. J., van Haele, M., Van Vlasselaer, A., Vandenbempt, M., Van Herck, W., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396.e38. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **Atlas context**: the CD45− niche arm of the 185,894-cell murine atlas resolved CV ECs, LSECs, portal-vein ECs, lymphatic ECs, `Myh11+` VSMCs, `Mfap4+ Svep1+` CV fibroblasts, this `Clic5+ Reln+` bile-duct fibroblast, capsule-restricted mesothelial cells + fibroblasts, and HSCs[r1]
- **Granularity rationale**: `cell_type` for the steady-state `Clic5+ Reln+` cluster; the `Ccl2+ Cd44+ Vcam1+` steatotic subset is documented as a **substate inside this page** rather than a separate page (one disease-enriched substate does not justify a split)
- Related: [[hepatic_cv_fibroblast_mfap4_svep1]], [[hepatic_portal_fibroblast_desmin_human]], [[hepatic_stellate_cell]], [[lam_bile_duct_gpnmb_trem2_spp1]], [[mono_cd14_vcan]]
- Features: [[lam_lipid_driven_induction_acetylated_ldl]], [[mics_macsima_cyclic_protein_imaging]]
- Context: [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]
- **Open questions logged**: (i) is the HSC→fibroblast trajectory in NASH real in vivo; (ii) does the `Ccl2+` fibroblast actually recruit LAMs, given the absence of conserved LAM-specific LR pairs; (iii) what is the human counterpart of this cluster (human stroma was snRNA-seq-only)[r1]