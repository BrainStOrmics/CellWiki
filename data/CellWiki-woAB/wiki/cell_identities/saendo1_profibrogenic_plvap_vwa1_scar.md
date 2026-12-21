---
id: saendo1_profibrogenic_plvap_vwa1_scar
type: cell_identity
granularity: cell_state
title: Scar-Associated Endothelial Cell, Pro-Fibrogenic Type — CD34+ PLVAP+ VWA1+ (SAEndo(1); Endo(6), Cirrhosis-Expanded)
aliases: [SAEndo(1), SAEndo1, Endo(6), Pro-fibrogenic scar-associated endothelial cell, CD34+ PLVAP+ VWA1+ scar EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [saendo2_immunomodulatory_ackr1_scar, lssec_clec4g_lyve1, mavec_cd34_aqp1, endothelial_esm1_tumor_angiogenic, endothelial_ackr1_hev_like]
core_signature:
  rna:
    pos: [PLVAP, VWA1, CD34, PDGFD, PDGFB, LOX, LOXL2]
    neg: [CLEC4M, LYVE1, PTPRC]
  protein:
    pos: [CD34, CD31]
---

# Scar-Associated Endothelial Cell, Pro-Fibrogenic Type (SAEndo(1))

> Cirrhosis-expanded, **scar-restricted** endothelium gating `CD34+ PLVAP+ VWA1+`, carrying a **pro-fibrogenic metagene** (signature A: `PDGFD`, `PDGFB`, `LOX`, `LOXL2`; ECM-organisation ontology)[r1]. One of the three cell types of the hepatic fibrotic niche (see [[fibrotic_niche_three_cell_scar_core]])[r1].

## Contexts

### Homo sapiens · Liver (cirrhosis / fibrotic niche)
- **RNA** (`10x 3' v2`, CD45− NPC fraction): +PLVAP[r1], +VWA1[r1], +CD34[r1], +PDGFD[r1], +PDGFB[r1], +LOX[r1], +LOXL2[r1]
- **Cluster origin**: endothelial compartment cluster **Endo(6) = SAEndo(1)**; the authors split endothelium on `CD34`, `CLEC4M`, `PLVAP`, `VWA1`, `ACKR1`, `JAG1` because classical EC markers (`PECAM1`, `CDH5`) are **not discriminative** within the liver[r1]
- **Expansion**: **expanded in cirrhosis** and **scar-restricted**; present in the fibrotic niche alongside [[samphi_scar_associated_macrophage_trem2_cd9]] and [[sames_scar_associated_mesenchymal_pdgfra]][r1]
- **Pro-fibrogenic metagene (signature A)**: `PDGFD`, `PDGFB`, `LOX`, `LOXL2` — lysyl oxidases provide the cross-linking arm of ECM organisation, i.e. this EC state is positioned as a *matrix-modifying* rather than merely angiogenic endothelium[r1]
- **Ligand side of the Notch axis**: cirrhotic primary ECs show **increased `JAG1`**; the wider SAEndo compartment supplies the non-canonical Notch ligands **`JAG1`, `JAG2`, `DLL4`** to `NOTCH3` on `PDGFRα+` SAMes — see [[fibrotic_neck_saendo_jag_notch3_axis_dbz]][r1]
- **Spatial reference**: collagen-positive scar septae; the mutually exclusive sinusoidal counterpart is the `CD34− CLEC4M+` LSEC (Endo(1)), which is **reduced** in fibrotic liver[r1]
- **Loss of the homeostatic pole**: the same compartment analysis reports `CD34− CLEC4M+` LSEC (compare [[lssec_clec4g_lyve1]]) as reduced in cirrhotic tissue, so the `CD34+ PLVAP+` scar states are read as a **replacement** of the sinusoidal endothelium rather than an addition to it[r1]

### Homo sapiens · Liver (healthy comparison arm)
- **RNA** (`10x 3' v2`, CD45− NPC fraction, n=5 healthy livers): the SAEndo(1) cluster is present at low abundance and **expands** in the cirrhotic arm[r1]

## Distinguishing

- **vs [[saendo2_immunomodulatory_ackr1_scar]]**: the two scar EC states share `CD34+ PLVAP+`; SAEndo(1) is `+VWA1` with a pro-fibrogenic metagene (signature A), SAEndo(2) is `+ACKR1` with an immunomodulatory metagene (signature B). Do not merge — they differ in both marker and inferred function[r1]
- **vs [[lssec_clec4g_lyve1]] (sinusoidal EC)**: LSEC are `CD34− CLEC4M+ CLEC4G+ LYVE1+`; SAEndo(1) is `CD34+ PLVAP+ VWA1+`. `CD34` positivity plus `PLVAP` is the discriminative axis in this atlas, and `CLEC4M` positivity is what marks the sinusoidal pole[r1]
- **vs [[mavec_cd34_aqp1]]**: MaVEC-type endothelium is `CD34+ AQP1+ PECAM1hi` and arises in tumour/hilar contexts; SAEndo(1) is `VWA1+ PLVAP+` with the `PDGFD/PDGFB/LOX/LOXL2` fibrogenic program and a scar address[r1]
- **vs [[endothelial_esm1_tumor_angiogenic]]**: `ESM1+` tumour-angiogenic EC is a VEGFA-driven tip/stalk-like state; SAEndo(1) is not defined by `ESM1` and its dominant program is ECM organisation, not angiogenesis[r1]
- **vs [[endothelial_ackr1_hev_like]]**: the HEV-like tumour venule is `ACKR1+ SELP+ SELE+ IL33+ MADCAM1+`; `ACKR1` here belongs to SAEndo(2), not SAEndo(1)[r1]
- **vs [[samphi_scar_associated_macrophage_trem2_cd9]] / [[sames_scar_associated_mesenchymal_pdgfra]]**: both are the niche partners, not EC: SAMΦ is `+PTPRC/+CD163`; SAMes is `PDGFRA+ COL1A1+`. SAEndo(1) is `-PTPRC`, `-COL1A1`, `+CD34/+PLVAP`[r1]

## Annotation Pitfalls

- **Classical EC markers do not resolve liver endothelium**: `PECAM1`/`CDH5` are shared across all EC states here — the annotation must be built on the `CD34 / CLEC4M / PLVAP / VWA1 / ACKR1 / JAG1` panel[r1]
- **`CD34+ PLVAP+` alone does not distinguish SAEndo(1) from SAEndo(2)**: add `VWA1` versus `ACKR1`[r1]
- **`PLVAP` is not disease-specific**: it is expressed by normal fenestrated/venular endothelium and by tumour endothelium; the cirrhosis claim rests on **expansion plus scar localisation**, not on `PLVAP` positivity[r1]
- **Enrichment sorting**: the endothelial compartment required FACS enrichment and the fraction is `CD45−`-sorted — absolute proportions are not tissue abundances (see [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]])[r1]
- **Functional claims are inferred**: the pro-fibrogenic designation comes from the signature-A metagene and ligand–receptor inference (see [[fibrotic_neck_saendo_jag_notch3_axis_dbz]]); the direct perturbation evidence is on the *Notch* arm (DBZ, NOTCH3 knockdown in HSC) rather than on SAEndo(1)-specific sorting[r1]
- **Aetiology heterogeneity**: cirrhosis aetiologies were mixed (viral, alcohol); aetiology-specific EC states are not resolved[r1]

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., ... & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. 10.1038/s41586-019-1631-3 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Assay / cohort**: 10x Genomics Chromium 3′ v2, FACS `CD45−` NPC fraction, 66,135 liver-resident cells from 10 livers (5 healthy, 5 cirrhotic), 21 clusters / 10 lineages[r1]
- **Context page**: [[human_cirrhotic_liver_cd45_npc_ramachandran2019]]; non-diseased comparator [[aizarani2019_human_liver_atlas]] (`mavec_cd34_aqp1`, `lssec_clec4g_lyve1`)[r1]
- **Granularity rationale**: `cell_state` of [[endothelial_cell]] — a disease-restricted endothelial state, not a new lineage; `parent: endothelial_cell`[r1]
- Related features: [[fibrotic_niche_three_cell_scar_core]], [[fibrotic_neck_saendo_jag_notch3_axis_dbz]]
- **Conflict status**: new scoped entity — neither the HEV-like (`endothelial_ackr1_hev_like`) nor the tumour-angiogenic (`endothelial_esm1_tumor_angiogenic`) EC pages capture a `PLVAP+ VWA1+` scar endothelium, so no marker contradiction is registered; the shared `CD34/PLVAP` overlap is logged as an annotation pitfall[r1]