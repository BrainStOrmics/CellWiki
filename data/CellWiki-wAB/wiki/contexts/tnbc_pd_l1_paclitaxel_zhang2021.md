---
id: tnbc_pd_l1_paclitaxel_zhang2021
type: context
title: Advanced TNBC Anti-PD-L1 (Atezolizumab) + Paclitaxel Longitudinal Single-Cell Cohort (Zhang 2021)
species: Homo sapiens
tissue: Breast
uberon_id: UBERON:0000310
aliases:
- TNBC anti-PD-L1 + paclitaxel cohort
- Zhang 2021 TNBC cohort
- TNBC atezolizumab single-cell cohort
conditions:
- triple-negative breast cancer
- advanced/metastatic
- atezolizumab + paclitaxel
- paclitaxel monotherapy
---

# Advanced TNBC Anti-PD-L1 (Atezolizumab) + Paclitaxel Longitudinal Single-Cell Cohort (Zhang 2021)

> Longitudinal, site-matched multi-omic atlas of **advanced triple-negative breast cancer under first-line paclitaxel ± atezolizumab (anti-PD-L1)**: the source of the **Pi / Ti (predictive / therapeutic) index** framework and of the TLS-like CXCL13⁺ lymphoid circuit that predicts combination response.

## Cohort Frame

- **N=22 patients**, advanced/metastatic TNBC, first-line; randomized to **paclitaxel monotherapy** (n≈11) or **paclitaxel + atezolizumab** (n≈11)[r1].
- **Samples**: **78 site-matched tumor biopsies + matched peripheral blood**, at three timepoints — **baseline (pre), 4 weeks on-treatment (post), disease progression**[r1].
- **Assays**: paired `10x 5' scRNA-seq` + `scTCR-seq`; `scATAC-seq` (30,758 immune cells / 19,615 T cells across 5 samples including paired pre/post); whole-exome sequencing; validation multiplex IF — see [[paired_scrna_scatac_sc_tcr_tnbc]][r1].
- **Cells**: **489,490 high-quality immune cells** after QC, spanning myeloid, innate lymphoid, T and B compartments. Cluster labels carry **`b_` (blood) / `t_` (tumor)** prefixes encoding compartment of origin[r1].
- **Response**: classified at **8 weeks** by tumor size change[r1].
- **Two indices** (the analytic backbone of the paper): **Pi (predictive index)** = correlation of *baseline* cell proportion with tumor size change; **Ti (therapeutic index)** = correlation of *on-treatment cell-proportion dynamics* with tumor size change — see [[pi_ti_response_index_axis]][r1].

## Spatial Compartments

- **TLS-like lymphoid aggregate (combination-responder niche)**: [[b_cell_bfoc_germinal_center_like]], [[ilc3_il7r_lti_like]], [[cd8_t_cxcl13_exhausted_effector]], [[cd4_t_cxcl13_th1_tfh_mixed]], [[cdc1_cross_presenting_tnbc]] — colocalized by multiplex IF; CXCR5 reporter on B cells — see [[cxcl13_t_bcell_tam_tls_circuit]][r1]
- **Tumor core / myeloid niche (combination non-responder)**: [[macro_spp1_trem2_suppressive_tnbc]] (SPP1/TREM2/FN1/C3) and other suppressive TAM states, correlating with [[cd4_treg]]; [[pdc_tnbc_cxcl13_niche]] and [[cdc2_clec10a_proinflammatory_tnbc]] populate DC compartments[r1]
- **Proinflammatory TAM niche (combination responder)**: [[macro_cxcl9_mmp9_proinflammatory]] — CXCL9/CXCL10-high, co-varying with CXCL13⁺ T cells[r1]
- **Peripheral blood compartment**: CD8⁺ Tem clonotypes shared with tumor CD8-CXCL13 in responders (elevated migration index); blood myeloid enriched for CD163/VCAN/THBS1 in nonresponders and for CD74/HLA-II in responders[r1]

## Cell Roster

### Baseline (all arms)
- **CD8 compartment**: [[cd8_t_cxcl13_exhausted_effector]] (tumor-only, absent in blood), [[cd8_t_cell]] naive/Tcm/Tem/Teff/Trm, `t_Tprf` (proliferative, mixed CD4/CD8), [[mait_cell_trav1_2_slc4a10_gzmk]] (liver-metastasis-enriched)[r1]
- **CD4 compartment**: [[cd4_t_cxcl13_th1_tfh_mixed]], [[cd4_t_cell]] (Tn incl. `Tn-LEF1`, Tcm, Tact), [[cd4_treg]] (`CTLA4/TIGIT/ICOS`-hi)[r1]
- **B / plasma**: [[b_cell_bfoc_germinal_center_like]] (follicular/GC-like), `Bn` (TCL1A), `Bmem` (CD27), proliferating Bmem / Bfoc, [[plasma_cell]] (`pB`)[r1]
- **Innate lymphoid**: [[ilc3_il7r_lti_like]] (LTi-like), `ILC1-CD160`, `ILC1-ZNF683`, `ILC1-FGFBP2/IL32`, `ILC2-CNOT2`, `ILC3-AREG`[r1]
- **Dendritic**: [[cdc1_cross_presenting_tnbc]] (tumor only, undetected in blood), [[pdc_tnbc_cxcl13_niche]], [[cdc2_clec10a_proinflammatory_tnbc]], `cDC2-CD207` (LC-like), `cDC2-FCGR2B` (anti-inflammatory), [[lamp3_dendritic_cell]] (`mDC`: CCR7/LAMP3/CCL19/IDO1/PD-L1)[r1]
- **Macrophage / monocyte**: [[macro_cxcl9_mmp9_proinflammatory]] (`Mφ-MMP9`, `Mφ-CCL2`), [[macro_spp1_trem2_suppressive_tnbc]] (`Mφ-MGP`/`Mφ-SLC40A1`/`Mφ-MKI67`), `Mφ-CX3CR1`/`Mφ-TUBA1B`/`Mφ-FOLR2`, blood monocytes[r1]

### Paclitaxel monotherapy — responders
- **Depleted**: [[cd8_t_cxcl13_exhausted_effector]], [[cd4_t_cxcl13_th1_tfh_mixed]], [[cd4_treg]][r1]
- **Expanded**: CD8 Tem/Teff, CD4 Tcm[r1]
- **Myeloid shift**: proinflammatory [[macro_cxcl9_mmp9_proinflammatory]] (`Mφ-CCL2`, `Mφ-MMP9`) ↓ and suppressive [[macro_spp1_trem2_suppressive_tnbc]] ↑ — see [[paclitaxel_immunosuppressive_tam_shift]][r1]
- **B/ILC**: [[b_cell_bfoc_germinal_center_like]] ↓ in responders (opposite of the combination arm)[r1]

### Paclitaxel + atezolizumab — responders
- **Expanded**: [[cd8_t_cxcl13_exhausted_effector]] and [[cd4_t_cxcl13_th1_tfh_mixed]] ↑ (higher than chemo-only post-treatment; positive Ti), [[b_cell_bfoc_germinal_center_like]] ↑, [[ilc3_il7r_lti_like]] ↑, [[cdc1_cross_presenting_tnbc]] ↑, [[pdc_tnbc_cxcl13_niche]] ↑[r1]
- **mDC**: [[lamp3_dendritic_cell]] ↓ in responders (paclitaxel-driven reduction partially subdued by atezolizumab)[r1]
- **Post-treatment comparison**: cDC1 / mDC / pDC higher in combination responders vs chemo responders[r1]
- **Epigenetic resolution**: CD8-CXCL13 exhaustion score ↓, effector-memory score ↑, effector TF motifs ↑ — see [[epigenetic_effector_resolution_tcr_tracing]][r1]

### Paclitaxel + atezolizumab — nonresponders
- **Baseline myeloid**: ↑ [[macro_spp1_trem2_suppressive_tnbc]] (SPP1/TREM2/FN1/C3, unfavorable Pi); blood myeloid enriched for CD163/VCAN/THBS1[r1]
- **Suppressive TAM correlates**: suppressive subsets correlate with [[cd4_treg]]; `Mφ-CX3CR1`/`Mφ-TUBA1B`/`Mφ-FOLR2` negatively correlate with CXCL13⁺ T cells[r1]

## Annotation Pitfalls

- **Granulocytes are absent**: neutrophils/granulocytes were **not captured** by the platform — any "no myeloid suppression" or "neutrophil-free TME" reading is a technical artifact, not a biological finding[r1].
- **cDC1 undetected in blood**: absence of [[cdc1_cross_presenting_tnbc]] in the blood compartment is a detection issue, not proof of tumor restriction[r1].
- **Compartment prefix is not a cluster ID**: `b_`/`t_` encode blood vs tumor origin; the same cell state can appear with both prefixes and must not be split into sibling pages[r1].
- **Single on-treatment timepoint (4 weeks)**: dynamics are one-step snapshots; "expansion" cannot distinguish proliferation from recruitment[r1].
- **Response is an 8-week size-change call**, and Pi/Ti are *correlation coefficients across patients*, not per-patient classifiers — small n per arm makes both indices fragile[r1].
- **Steroid premedication** for paclitaxel confounds immune composition in both arms[r1].
- **Responders overall had higher TILs/PD-L1**, yet not all PD-L1-high tumors responded — do not use PD-L1 alone as a response proxy[r1].
- **M1/M2 co-expression in vivo**: macrophages co-express canonical M1 and M2 signatures; do not assign M1/M2 labels from a single gene set (cf. [[m1_m2_coexpression_caveat]])[r1].
- **Cross-cohort naming**: `CD8-CXCL13` / `CD4-CXCL13` here are the same operational states recorded as terminal Tex / Th1-like CXCL13 CD4 elsewhere — see [[cd8_t_exhausted_layn]], [[cd4_t_cxcl13_th1_tfh_mixed]]; `CXCL13` alone never separates them[r1].

## References

- [r1] Zhang, Y., et al. (2021). Single-cell analyses reveal key immune cell subsets associated with response to PD-L1 blockade in triple-negative breast cancer. Cancer Cell. 10.1016/j.ccell.2021.09.010 | year: 2021 | if: 48.8 | weight: 46.3

## Notes

- **Main thesis**: baseline high CXCL13⁺ T cells + proinflammatory CXCL9⁺ macrophages predict response to anti-PD-L1 + paclitaxel; the TLS-like circuit (LTi, Bfoc, CD8-/CD4-CXCL13, cDC1) is the response-mediating unit[r1].
- **Mechanistic proposal**: paclitaxel monotherapy reduces the responsive populations and skews toward suppressive TAMs — offered as a candidate explanation for the IMpassion130 vs IMpassion131 discordance[r1].
- **Cancer-type context**: TCGA BRCA contains fewer CD8⁺CXCL13⁺ T cells than melanoma/lung, consistent with the lower ICB response rates in breast cancer[r1].
- Assay-level notes live in [[paired_scrna_scatac_sc_tcr_tnbc]]; index definitions in [[pi_ti_response_index_axis]].