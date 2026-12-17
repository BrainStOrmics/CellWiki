---
id: chamber_da_ccre_asymmetry_atrial_ventricular
type: feature
feature_kind: spatial_niche
title: Chamber Differential-Accessibility cCRE Landscape (atrial vs ventricular; RV/LV near-symmetry)
aliases: [chamber DA cCREs, atrial-ventricular differential accessibility, RV vs LV DA cCREs, LA vs RA fibroblast divergence]
modalities: [chromatin]
key_cells: [atrial_cardiomyocyte, ventricular_cardiomyocyte, fibroblast]
---

# Chamber Differential-Accessibility cCRE Landscape

> The chamber-axis of cardiac gene regulation: which cis-regulatory elements are differentially accessible between atria and ventricles, between left and right of the same chamber, and between the two ventricles[r1].

## Composition / Mapping

| Contrast | DA cCREs | Notes |
|---|---|---|
| Pooled atria vs ventricles | **16,451** | majority in cardiomyocytes; **~88% distal**[r1] |
| LA vs LV | **12,962** | [r1] |
| RA vs RV | **11,159** | [r1] |
| LA vs RA | **2,687** | **primarily cardiac fibroblasts**[r1] |
| **RV vs LV** | **101 only** | striking ventricular regulatory symmetry[r1] |

- **DA calling**: edgeR GLM with a **sex covariate**, |log2FC| > 1, FDR < 0.05; requiring ≥50 nuclei per dataset and ≥300 nuclei per condition, tested within **CM, fibroblast, EC, SMC, macrophage**[r1].
- **Distal dominance**: ~88% of chamber DA cCREs lie away from promoters; Cicero coaccessibility (±250 kbp) links them with a **median distance of 88.7 kbp**[r1].

### Chamber-restricted regulatory links

- **Atrial-CM-higher DA cCREs** are coaccessible with **PITX2** (atrial development TF), **SCN5A**, and **HAMP** — the `HAMP` link being a *distal* element, i.e. a putative cardiac ion-homeostasis gene with no promoter-proximal chamber signal[r1].
- **Ventricular-CM-higher DA cCREs** enrich for trabecula formation / ventricular muscle cell differentiation; multiple link to the **MYL2** promoter[r1].
- **LA-higher fibroblast DA cCREs** link to **FN1** (activated-fibroblast state), **MMP2**, and **FBLN2** — consistent with the higher ECM content of left-atrial fibroblasts; the RA counterpart instead enriches heart development / growth / tube development[r1].
- **Chamber TF motifs**: atrial CM = **TBX5** (strong in both RA and LA), plus GATA4 and TGIF1; ventricular CM = **NFAT, ERRG, HAND1/2**, with **NFAT5** top in LV and **TBX20** strongly enriched in RV; RA fibroblast = **FOX** motifs, LA fibroblast = **CUX1** homeobox — see [[cardiac_cell_type_tf_motif_dictionary_231]][r1].

## Cross-modal Behavior

- **Chromatin-only readout**: the chamber axis is defined by accessibility, not by transcriptome. Only 7,081 1:1 promoter–peak pairs were available for accessibility–expression correlation, so most distal chamber DA cCREs have no matched expression test in this atlas[r1].
- **Concordance check**: chamber-preferential expression is consistent in direction (`NPPA`/`MYH6`/`KCNJ3`/`MYL7` atrial; `MYH7`/`HEY2`/`MYL2`/`IRX4` ventricular) but the DA cCRE counts are far larger than the differentially expressed gene counts — the expected distal-regulatory excess[r1].
- **Symmetry is a positive finding**: the RV-vs-LV count (101) is **two orders of magnitude** below the LA-vs-LV count, so the near-identity of the two ventricles is not a power artifact — it is a paired comparison within the same donors and nuclei budget[r1].

## Specificity & Pitfalls

- **Chamber composition confound**: donor and chamber cell composition varies widely. A contrast restricted to one cell type (as done here) is required; a bulk "atrial vs ventricular" DA call would largely recapitulate composition[r1].
- **LA/RA divergence is fibroblast, not cardiomyocyte**: the left–right atrial difference is carried mostly by [[fibroblast]] DA cCREs, so atria are *not* symmetric in the way the ventricles are[r1].
- **Direction of enrichment is motif-level, not gene-level**: `TBX5` motif enrichment in atrial CM, or `CUX1` in LA fibroblasts, is a chromVAR motif signature; the paper's figure motif P-values are **uncorrected** (hypergeometric) — treat as candidate[r1].
- **Gene-link ≠ causal gene**: coaccessibility links (PITX2, SCN5A, HAMP, MYL2, FN1) are correlation-based within ±250 kbp; a linked promoter is not a validated target. Validation requires reporter/CRISPR, see [[hpsc_cardiomyocyte_enhancer_reporter_crispr_validation]].
- **A single-donor-count asymmetry**: snATAC datasets were 4 LV / 4 RV / 3 LA / 2 RA — LA/RA contrasts rest on fewer datasets than LV/RV, so left–right atrial numbers are the least powered of the four contrasts[r1].

## References

- [r1] Hocker, J. D., Mok, T., Sridhar, A., Moreno, A., Yu, C., Chung, B., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- Companion context: [[human_heart_sci_atac_snrna_hocker2021]].
- Companion feature: [[gata_combinatorial_code_cardiac_chambers]], [[cardiac_cell_type_tf_motif_dictionary_231]].
- **Transferable reading**: ventricular near-symmetry co-exists with an AF heritability enrichment that is *stronger* in ventricular than atrial cardiomyocytes (Z=6.80 vs 5.61, see [[cell_type_stratified_ldsc_gwas_enrichment]]) — chamber-equal chromatin does not mean chamber-equal genetic risk.