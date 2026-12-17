---
id: hepatic_cv_fibroblast_mfap4_svep1
type: cell_identity
granularity: cell_type
title: Central-Vein Hepatic Fibroblast (Mfap4+ Svep1+ Clic5− Reln−)
aliases: [CV fibroblast, Central-vein fibroblast, Mfap4+ Svep1+ fibroblast, Mfap4+ hepatic fibroblast, Central-vein-associated hepatic fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [hepatic_bileduct_fibroblast_clic5_reln, hepatic_stellate_cell, hepatic_portal_fibroblast_desmin_human, fibroblast]
core_signature:
  rna:
    pos: [Mfap4, Svep1]
    neg: [Clic5, Reln, Ptprc]
---

# Central-Vein Hepatic Fibroblast (Mfap4+ Svep1+ Clic5− Reln−)

> `CD45−` hepatic fibroblast anchored to the **central vein (CV)**, defined by `Mfap4+ Svep1+ Clic5− Reln−`. Together with the bile-duct fibroblast ([[hepatic_bileduct_fibroblast_clic5_reln]]) it forms the murine hepatic fibroblast split established by the Guilliams 2022 spatial proteogenomics atlas: **CV niche fibroblast vs portal/bile-duct niche fibroblast**[r1].

## Contexts

### Mus musculus · Liver (steady state)
- **RNA** (`scRNA-seq` + `snRNA-seq`; CD45− non-parenchymal compartment): +Mfap4[r1], +Svep1[r1], -Clic5[r1], -Reln[r1], -Ptprc/CD45[r1]
- **Niche assignment**: **central-vein-associated** — the CV is a distinct anatomical niche in this atlas, not merely the "low-flow end" of the sinusoid. The CV fibroblast sits in that niche **together with the `Cd207+ Cx3cr1+` macrophage** ([[capsule_central_vein_macrophage_cd207]])[r1]
- **Complementarity**: the two hepatic fibroblast types are **mutually exclusive** on `Clic5`/`Reln` — CV fibroblast `Clic5− Reln−`, bile-duct fibroblast `Clic5+ Reln+`[r1]
- **Not a stellate cell**: this identity is recorded inside the **CD45− / non-parenchymal fibroblast** compartment; hepatic stellate cells ([[hepatic_stellate_cell]]) are a separate cell identity in the same liver[r1]
- **Cross-species scope of the split**: the fibroblast `Clic5`/`Reln` partition is documented in **mouse**; human stromal subsets were only retrieved by snRNA-seq (no CITE-seq surface markers were obtained for human stromal cells) and small fibroblast subsets are under-sampled there[r1]

### Mus musculus · Liver (NASH / Western diet 24–36 wk)
- **Δ abundance**: **↑ fibroblasts overall** in Western-diet NASH (24–36 weeks)[r1]
- **Steatosis-linked position**: the fibroblast population that is **enriched periportally in steatotic regions** is the `Ccl2+ Cd44+ Vcam1+` subset recorded on [[hepatic_bileduct_fibroblast_clic5_reln]] — **not** the CV fibroblast. Keep the two apart when reading disease-enrichment claims[r1]
- **Trajectory caution**: HSC–fibroblast **overlap** in the NASH data suggests a possible trajectory; it is **unvalidated in vivo**[r1]

## Distinguishing

- **vs [[hepatic_bileduct_fibroblast_clic5_reln]]**: the decisive axis is `Clic5`/`Reln` — bile-duct fibroblast `Clic5+ Reln+`; CV fibroblast `Clic5− Reln−`. Additional discriminator for the disease-relevant subset: `Ccl2+ Cd44+ Vcam1+` marks the peri-portal steatotic fibroblast on the bile-duct page[r1]
- **vs [[hepatic_stellate_cell]]**: HSCs are recorded on a separate axis (perisinusoidal, `ACTA2`/`DES`-associated in this atlas's lineage naming); the CV fibroblast is an ECM fibroblast of the venous niche. `Aizarani 2019`-style human HSC labels and the murine CD45− fibroblast clusters are **not** interchangeable[r1]
- **vs [[hepatic_portal_fibroblast_desmin_human]]**: that page is a **human** portal-zone `DESMIN+` subset revealed only by MICS 100-plex imaging and missed by snRNA-seq; do not map the murine CV fibroblast onto it[r1]
- **vs [[fibroblast]]** (generic): shared `COL1A1`-class collagen/ECM program; the CV-vs-bile-duct partition, not a generic fibroblast signature, is what this page adds[r1]
- **`Mfap4`/`Svep1` alone are not liver-restricted**: both are ECM/vascular-wall genes found outside the liver; treat the `Mfap4+ Svep1+ Clic5− Reln−` combination **plus CV localization** as the gate[r1]

## Annotation Pitfalls

- **The CV fibroblast is not the "steatotic fibroblast"**: the disease-enrichment claim in this atlas belongs to the `Ccl2+ Cd44+ Vcam1+` periportal subset. Reading "CV fibroblast expands in NASH" from this paper would be an over-read[r1]
- **Dissociation vs nuclei**: murine frequencies were cross-checked between scRNA-seq (ex vivo and in vivo digestion) and snRNA-seq; snRNA-seq best recapitulates true in vivo frequencies, so fibroblast proportions should be taken from the nuclear data where they disagree[r1]
- **CV niche is not the capsule**: the capsule and the CV **co-cluster** for `Cd207+` macrophages, but they are anatomically distinct; capsule-only populations in healthy liver depend on how the tissue was dissected, and capsule macrophages were **not detected in human biopsies**[r1]
- **No spatial proteomics confirmation required an orthogonal panel**: MICS (60-plex murine) and Visium with a 100-oligo CITE panel were used for the niche visualization; if a CV-fibroblast marker is absent from those panels, absence there is a **panel-coverage** statement, not a negative result (see [[mics_macsima_cyclic_protein_imaging]])[r1]

## References

- [r1] Guilliams, M., Cellier, M. S. J., van Haele, M., Van Vlasselaer, A., Vandenbempt, M., Van Herck, W., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396.e38. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **Atlas context**: 185,894 murine cells/nuclei across 17 cell types; the CD45− niche arm resolved CV endothelial cells, LSECs, portal-vein ECs, lymphatic ECs, `Myh11+` VSMCs (around hepatic artery / portal vein / CV), the CV fibroblast recorded here, the bile-duct fibroblast, capsule-restricted mesothelial cells + fibroblasts, and HSCs[r1]
- **Granularity rationale**: `cell_type` — a named cluster with its own marker combination in the murine hepatic fibroblast compartment
- Related: [[hepatic_bileduct_fibroblast_clic5_reln]], [[hepatic_stellate_cell]], [[capsule_central_vein_macrophage_cd207]], [[lssec_clec4g_lyve1]], [[hepatic_portal_fibroblast_desmin_human]]
- Features: [[alk1_bmp9_bmp10_kc_maintenance_axis]] (stellate-cell `GDF2`/`BMP10` → KC `ACVRL1` — the stromal-to-macrophage signalling axis of the same atlas; **not** attributed to this fibroblast)
- Context: [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]
- **Open question**: whether human CV fibroblasts are resolvable — human stroma was snRNA-seq-only and small fibroblast subsets were under-sampled, so a human counterpart is expected but unproven[r1]