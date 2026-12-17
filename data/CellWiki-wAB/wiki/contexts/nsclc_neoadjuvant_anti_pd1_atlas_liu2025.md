---
id: nsclc_neoadjuvant_anti_pd1_atlas_liu2025
type: context
title: NSCLC Neoadjuvant Anti-PD-1 + Chemotherapy Single-Cell Immune Atlas (Liu 2025; 234 patients, 1.25M CD45+ cells, 51 subtypes)
species: Homo sapiens
tissue: Lung
uberon_id: UBERON:0002048
aliases:
- Liu 2025 NSCLC neoadjuvant anti-PD-1 atlas
- NSCLC neoadjuvant chemo-immunotherapy immune atlas
- Liu 2025 1.25M CD45+ NSCLC atlas
conditions:
- non-small cell lung cancer
- neoadjuvant anti-PD-1
- platinum chemotherapy
- MPR
- pCR
- LUAD
- LUSC
---

# NSCLC Neoadjuvant Anti-PD-1 + Chemotherapy Single-Cell Immune Atlas (Liu 2025)

> **Real-world prospective** single-cell atlas of surgically resected NSCLC after **neoadjuvant anti-PD-1 + platinum chemotherapy**: 234 patients, **1,254,749 CD45⁺ immune cells**, **51 immune subtypes** (24 T/NK, 10 B/plasma, 17 myeloid) profiled by `5' scRNA-seq + paired scTCR-seq`. Adds a **pathological response endpoint** (MPR/pCR by RVT%) and **RFS** to the Texp framework, and introduces the **five TIME subtypes** ([[time_subtype_classification_nmf5]]).

## Spatial Compartments

- **Mature tertiary lymphoid structure core** (`CD21⁺ DC-LAMP⁺` by mIF): B cell aggregates + Tfh + DCs; the histological anchor of TIME-BE — see [[mature_tls_cd21_dclamp_axis]][r1]
- **Immature TLS** (`CD21⁻ DC-LAMP⁻`): the same B cell aggregates without the maturation markers; MPR patients with B cell aggregates carried **more mature TLS** than non-MPR[r1]
- **Tumor bed / residual viable tumor (RVT) interface**: RVT% scored on H&E of the resected tumor bed; MPR = **≤10% RVT**, pCR = **0% RVT** — the response axis that TIME subtype proportions are compared against[r1]
- **Immune-infiltrated compartment (CD45⁺ sort frame)**: all cell proportions in this page are **immune-only** (FACS live non-erythroid enrichment), not tumor-wide[r1]

## Cell Roster

### neoadjuvant anti-PD-1 + chemotherapy / TIME-NK (MPR 75.9%, n=29)
- **NK axis**: [[nk_fgfbp2_cd16hi_cytotoxic]], [[nk_cd56bright_cd16low]]; the `PDCD1⁻` cytotoxic arm dominates[r1]
- **NK-like T**: [[cd8_nk_like_fgfbp2_cytotoxic]] — **highest clonal expansion in TIME-NK**, minimal TCR sharing with terminal Tex[r1]
- **Treg**: CCR8⁻ Treg higher, [[cd4_t_ccr8_treg]] low[r1]
- **Survival**: among the **best RFS** subtypes together with TIME-Teff[r1]

### neoadjuvant anti-PD-1 + chemotherapy / TIME-BE (MPR 68.6%, n=51)
- **B / TLS compartment**: memory [[b_cell]] infiltration high; **CD20⁺ B cell aggregates most abundant** (per 5×5 mm FFPE region), shared TCR/signatures with [[cd4_tfh_il6st]] and dendritic cells → mature TLS ([[mature_tls_cd21_dclamp_axis]])[r1]
- **Survival**: **best RFS** subtype; complements the CRC TLS program [[tls_program_nmf2]][r1]

### neoadjuvant anti-PD-1 + chemotherapy / TIME-Teff (MPR 64.0%, n=86)
- **CD8 effector/memory**: [[cd8_t_mait_klrb1]], [[cd8_t_trm_znf683]], GZMK⁺NR4A1⁺ Tem; early-activation genes `IL7R/TCF7/GZMK`[r1]
- **CD4**: naive/memory/effector-memory CD4, [[cd4_tfh_il6st]]; Treg compartment is CCR8⁻-dominant[r1]
- **Tex axis**: higher **Texp proportion of Tex-relevant cells** than TIME-Treg — see [[texp_fraction_prognostic_axis]]; the Texp pole is [[cd8_t_precursor_exhausted_texp]][r1]
- **Histology skew**: LUAD only 38.5% vs LUSC 75.0% of patients in this subtype[r1]
- **Survival**: **best RFS** together with TIME-NK[r1]

### neoadjuvant anti-PD-1 + chemotherapy / TIME-Treg (MPR 6.5%, n=31)
- **Treg-dominated**: [[cd4_t_ccr8_treg]] (CCR8, TNFRSF4/18, FOXP3/IL2RA/CTLA4-high), [[cd4_t_treg_proliferating]] (MKI67⁺STMN1⁺), plus CCR8⁻ Treg[r1]
- **Exhaustion pole**: Tex and **terminal Tex** ([[cd8_t_exhausted_layn]]) both `CXCL13⁺`; terminal Tex uniquely `ENTPD1⁺ LAYN_hi`[r1]
- **CD4**: `CD4T_Th1-like_CXCL13` ([[cd4_t_cxcl13_th1_tfh_mixed]], PDCD1_hi IFNG_hi DUSP4_hi) significantly enriched, plus [[cd4_tfh_il6st]][r1]
- **Clonal shape**: highest number/expansion of **expanded CCR8⁺ Treg clonotypes** — see [[ccr8_treg_clonal_expansion_risk]][r1]
- **Survival**: **worst RFS**; lowest MPR of all five subtypes[r1]

### neoadjuvant anti-PD-1 + chemotherapy / TIME-Mye (MPR 36.0%, n=25)
- **Myeloid-skewed** composition of CD45⁺ cells (17 myeloid subtypes in the atlas); **reduced RFS**[r1]
- **Interferon compartment**: [[cd8_t_isg15]] (ISG15, IFIT2, IFIT3) present across subtypes, overlapping ISG-high states of prior atlases[r1]

### neoadjuvant anti-PD-1 + chemotherapy / Treg-hi non-MPR (≥9 expanded CCR8⁺ Treg clonotypes, n=42)
- **Spans all five TIME subtypes** — Treg-hi is a *patient-level clonality stratum*, not a TIME subtype[r1]
- **Lowest Texp%** with the **highest Tex-relevant clonotype number/expansion** → converges on the same reduced-Texp endpoint as Treg-low non-MPR (n=51)[r1]
- **Pre-treatment CCR8⁺ Tregs already highest** in Treg-hi non-MPR (paired pre-treatment FFPE, n=20)[r1]

### neoadjuvant anti-PD-1 + chemotherapy / chemo-only MPR (external reanalysis)
- **NK-like cytotoxic enrichment**: [[cd8_nk_like_fgfbp2_cytotoxic]] enriched in MPR with chemotherapy alone (NSCLC n=9; TNBC reanalysis) — a PD-1-independent cytotoxic route[r1]

## Annotation Pitfalls

- **Immune-only denominators**: every proportion here is of **CD45⁺ cells**, from FACS live/erythroid-depleted libraries; do not convert to whole-tissue fractions or compare with whole-tissue Visium proportions[r1]
- **No pre-treatment sequencing biopsies**: the atlas is **post-treatment only**. Pre-treatment evidence is limited to 20 paired FFPE slides (CCR8 IHC), so "increased/decreased" claims are cross-patient comparisons, not paired temporal changes[r1]
- **Sampling bias in histology**: from Feb 2023 only **LUAD** was sequenced; LUSC patients contribute mainly response-rate documentation. Overall LUAD MPR is lower than LUSC (37.5% vs 62.2% in the RFS cohort), and that difference is driven by the TIME-Teff subtype — within the other four subtypes LUAD/LUSC MPR does not differ[r1]
- **Subtype-specific denominators**: 222 patients for NMF (≥500 immune cells/patient), 214 for high-quality TCR, 159 for RFS (median follow-up 19.48 mo) — never mix these arms[r1]
- **Exclusions narrow the population**: large cell, mucinous, adeno-squamous, EGFR-mutant/ALK-rearranged LUAD and non-surgical patients were excluded; KRAS mutation frequency is lower than TCGA[r1]
- **"Tumor-reactive" is a TCR-sharing proxy**: Tex-relevant cells are defined by sharing a TCR with expanded terminal Tex; no antigen-specificity assay was performed[r1]
- **Texp% is a proportion of Tex-relevant cells, not of all CD8⁺ T cells** — the denominator is small (42,399 of 144,162 expanded CD8⁺ cells; 14.7% of clonotypes) and shifts with clonotype capture[r1]
- **Sample QC failures** (transport delays, COVID-era interruptions) and Scrublet doublet removal may bias cell and clonotype composition[r1]
- **Co-administered chemotherapy**: platinum backbone in all arms, so anti-PD-1-specific effects are inseparable; drug type and duration did not affect MPR but do confound mechanistic attribution[r1]
- **The `PDCD1⁻` NK-like lineage claim rests on TCR-sharing absence**: "distinct from exhaustion" is inferred from minimal TCR overlap with terminal Tex plus separate clonotype expansion, not from lineage tracing[r1]

## References

- [r1] Liu, Z., et al. (2025). A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer. Cell. 10.1016/j.cell.2025.03.018 | year: 2025 | if: 45.5 | weight: 45

## Notes

- **Extends the Liu 2021 temporal tracing cohort** [[nsclc_anti_pd1_temporal_tracing_liu2021]: same group, same `5' scRNA + scTCR` paradigm, same Texp discovery lineage — this cohort scales from 47 temporally paired biopsies to 234 neoadjuvant resections and adds **MPR/pCR (RVT%)** and **RFS** endpoints[r1].
- **Patient-level archetypes**: the five TIME subtypes ([[time_subtype_classification_nmf5]]) are an NMF rank=5 decomposition of immune-subtype proportions; they are orthogonal to histological subtype and to the Treg-hi clonality stratum.
- **Two independent T-cell fates** proposed: (i) antigen-specific `CXCL13⁺` exhaustion continuum ([[cd8_t_precursor_exhausted_texp]] → [[cd8_t_exhausted_layn]], `ENTPD1⁺ LAYN_hi`) and (ii) `PDCD1⁻` `FGFBP2⁺ GZMB⁺` cytotoxic NK-like arm ([[cd8_nk_like_fgfbp2_cytotoxic]], [[nk_fgfbp2_cd16hi_cytotoxic]]) — the latter dominates TIME-NK/TIME-BE responses.
- **Immunosuppression anchor**: clonally expanded [[cd4_t_ccr8_treg]] (TNFRSF4/18_hi, FOXP3/IL2RA/CTLA4_hi) — rationale for anti-CCR8 + anti-PD-1 combination ([[ccr8_treg_clonal_expansion_risk]]).
- **Response refinement**: non-MPR patients with Texp% ≥ median (80.5%) had recurrence risk comparable to MPR patients → Texp% refines "incomplete pathological response" ([[texp_fraction_prognostic_axis]]).
- **Assay frame**: [[scrna_tcr_10x_5p_paired]] (CellRanger 6.1.2, GRCh38, Harmony on sampleID, Leiden, Scrublet, CellTypist 1.6.3, AUCell); protein layer = FFPE IHC (CD8, PD-L1, CD20, CD68, CCR8, cytokeratin, α-SMA) + 6-color mIF (CD21, DC-LAMP, FOXP3, CCR8) with HALO quantification.
- **Distinct from the CRC/LARC neoadjuvant contexts** [[crc_neoadjuvant_pd1_blockade]] / [[larc_total_neoadjuvant_therapy_gao2025]]: this is a **234-patient real-world NSCLC neoadjuvant chemo-immunotherapy** cohort with pathological response + RFS readouts, not a treatment-modality comparison (nCT/nRT/TNT) and not a pure anti-PD-1 cohort.