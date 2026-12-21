---
id: skin_lymphatic_ec_le1_le2_pdpn_lyve1
type: cell_identity
granularity: cell_type
title: Skin Lymphatic Endothelial Cell — LE1 (CCL21hi PDPNlo, initial afferent) vs LE2 (PDPNhi, collecting)
aliases: [Skin LEC, Cutaneous lymphatic endothelial cell, LE1, LE2, CCL21hi lymphatic EC, PDPNhi collecting lymphatic EC]
cl_id: CL:0002138
parent: endothelial_cell
confused_with: [endothelial_cell, skin_fetal_ve_developmental_endothelium, skin_fibroblast_mmp2_col1a1_fb1]
core_signature:
  rna:
    pos: [LYVE1, PDPN, PROX1, CCL21]
    neg: [PECAM1_lo, EPCAM, PTPRC]
  protein:
    pos: [LYVE1, PDPN]
---

# Skin Lymphatic Endothelial Cell — LE1 vs LE2

> Two states of human dermal lymphatic endothelium, both `LYVE1+ PDPN+`: **LE1** = `CCL21^hi PDPN^lo CAVIN2+ CCND1+` **initial, afferent** lymphatics; **LE2** = `PDPN^hi` **collecting** lymphatics[r1].

## Contexts

### Homo sapiens · Skin (normal, adult — dermis)
- **RNA** (`10x 3′ scRNA-seq`, dermal EC compartment): all lymphatic EC +LYVE1[r1], +PDPN[r1], +PROX1[r1]
  - **LE1 (initial afferent)**: `hi:`CCL21[r1], `lo:`PDPN[r1], +CAVIN2[r1], +CCND1[r1]
  - **LE2 (collecting)**: `hi:`PDPN[r1], with `CCL21` lower than LE1 and without the LE1 `CAVIN2/CCND1` program[r1]
- **Spatial reading**: LE1 is the **initial afferent** lymphatic segment (the CCL21-high entry point for DC/lymphocyte trafficking), LE2 the downstream **collecting** vessel — a **phenotype/segment axis**, not two lineages[r1]
- **Subsetting context**: the atlas's EC compartment comprises lymphatic endothelium (LE) plus vascular `VE1/VE2/VE3`; VE3 is the `ACKR1^hi SNCG+` venular/HEV-like state (see [[endothelial_cell]] and [[skin_fetal_ve_developmental_endothelium]])[r1]

### Homo sapiens · Skin (first trimester, 7–10 PCW)
- **RNA** (`10x 3′ scRNA-seq`, fetal skin): lymphatic endothelium is present; the fetal vascular EC comparison point in this atlas is the **VE3-aligned** endothelium, not the LE states — fetal LE1/LE2 equivalence was not the reported alignment[r1]

## Distinguishing

- **vs [[skin_fetal_ve_developmental_endothelium]] / blood vascular EC**: lymphatic EC are `+LYVE1/+PDPN/+PROX1` and `PECAM1`-low relative to blood EC, which are `PECAM1(CD31)^hi SNCG+ ACKR1^hi` in the VE3 state[r1]. **Do not** use `PECAM1` alone to call endothelium blood vs lymphatic.
- **LE1 vs LE2**: `CCL21^hi PDPN^lo CAVIN2+ CCND1+` (initial/afferent) vs `PDPN^hi` (collecting)[r1]. `CCL21` alone under-calls LE2; `PDPN` alone under-calls LE1.
- **vs [[endothelial_cell]] pan-EC markers**: `PECAM1/CDH5/VWF/CLDN5` are shared pan-endothelial; the lymphatic-vs-blood split requires `LYVE1/PDPN/PROX1`.
- **vs [[skin_fibroblast_mmp2_col1a1_fb1]]**: dermal fibroblasts express `COL1A1/COL1A2/DCN/LUM` and are `PECAM1−`; the atlas resolves EC and fibroblasts as separate lineages[r1].

## Annotation Pitfalls

- **Segment state, not lineage**: LE1/LE2 are the same lymphatic lineage at different vessel positions. Reporting them as "two lymphatic cell types" overstates the atlas; reporting a single "LEC" cluster loses the `CCL21` axis on which the afferent-vs-collecting distinction rests[r1].
- **`PDPN` is not lymphatic-specific** in skin: podoplanin is also expressed by fibroblast subsets and by some keratinocytes; require `LYVE1/PROX1` co-positivity[r1].
- **`CCL21` is the functional readout, not just a marker**: `CCL21^hi` marks the site of CCR7-dependent DC/T entry — when annotating afferent lymphatics, `CCL21` and `PDPN` should be read as a **ratio pair** (hi/lo vs lo/hi), not as independent binaries[r1].
- **Dissociation sensitivity**: dermal EC are low-abundance and fragile; EC proportions (LE vs VE) are more affected by enzyme/dissociation than by real abundance differences[r1].

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- **Companion context**: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]].
- **Contrast with the disease axis**: the **disease-expanded** endothelial state in this atlas is the *vascular* VE3 (`ACKR1^hi`, HEV-like), not a lymphatic one — see [[skin_ackr1_cxcl8_ve3_mac2_lymphocyte_recruitment_axis]]. LE1/LE2 were not reported as disease-expanded[r1].
- **Sampling caveat**: interfollicular mammoplasty skin to top reticular dermis ([[skin_mammoplasty_top_reticular_dermis_sampling_caveat]]) — deep dermal/hypodermal collecting lymphatics and lymph-node-side segments are not covered.