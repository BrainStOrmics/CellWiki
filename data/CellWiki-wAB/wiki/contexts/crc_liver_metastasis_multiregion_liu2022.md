---
id: crc_liver_metastasis_multiregion_liu2022
type: context
title: Colorectal Cancer Liver Metastasis Multi-Region Immune Atlas (Liu 2022; 17 patients, 101 samples, 6 anatomical sites)
species: Homo sapiens
tissue: Liver
uberon_id: UBERON:0002107
aliases:
- Liu 2022 CRLM multi-region atlas
- CRLM immune linkage atlas
- Colorectal cancer liver metastasis multi-region immune atlas
- seed vs soil CRLM immune atlas
- Pri.CT / Adj.Col / MLN / Liv.Mets / Adj.Liv atlas
conditions:
- colorectal cancer liver metastasis
- treatment-naive
- primary colorectal tumor
- adjacent colon
- metastatic lymph node
- liver metastasis
- adjacent liver
- peripheral blood
---

# Colorectal Cancer Liver Metastasis Multi-Region Immune Atlas (Liu 2022)

> Multi-region, paired sampling of treatment-naive **colorectal cancer liver metastasis (CRLM)** across 6 anatomical sites, designed to separate **malignant "seed"–driven** from **host "soil" (liver niche)–driven** immune phenotypes. Main thesis: the T/myeloid compartment is **phenotypically heterogeneous at subcluster resolution** — seed-shaped states (Tex, Th17/Th1, Treg-CTLA4, SPP1⁺/C1QC⁺ TAM, DC3) coexist with liver-niche states (NK/NKT/MAIT, Trm-KLRB1, liver-resident macrophages), and two of them (Tex-LAYN, Treg-CTLA4) are seeded from **shared peripheral precursors** rather than by local conversion[r1].

## Cohort Frame

- **Discovery cohort**: **17 treatment-naive CRLM patients** (6 F / 11 M, median age 61; **15 adenocarcinoma, 2 neuroendocrine**; **16 AJCC stage IV / 1 stage III**), **101 matched samples** from 6 anatomical sites[r1]:
  - `Pri.CT` — primary colorectal tumor; `Adj.Col` — adjacent colon; `MLN` — metastatic lymph node; `Liv.Mets` — liver metastasis; `Adj.Liv` — adjacent (non-tumorous) liver; peripheral **blood**[r1]
- **Scale**: **323,444 high-quality 10x CD45⁺ transcriptomes** (`10x 5'` GEX + V(D)J) **+ 5,004 Smart-seq2 cells**[r1]
- **Cross-dataset integration**: SciBet re-clustering together with published **non-metastatic CRC** (49 samples / 18 patients) and **non-metastatic HCC** (51 samples / 16 patients) → **201 samples / 51 patients, 78 immune clusters**[r1]
- **Exclusion**: patient **P0410** was excluded from primary-vs-metastatic comparisons[r1]
- **Core analytic layers**: [[phenoaligner]] M/N/C classification · STARTRAC-migr migration index · hypergeometric **TCR-clonotype sharing** tests · `velocyto`/`scVelo` RNA velocity · ROGUE purity · multicolor IHC/IF (CD68/MARCO; CD1C/CD14/CD163) · FACS · bulk RNA-seq **GSE14297** · **TCGA COAD/READ** OS and **GSE39583** RFS survival[r1]

## Spatial Compartments

- **Primary tumor core (Pri.CT)**: [[cd8_t_exhausted_layn]], [[cd8_t_tex_proliferative]], [[cd4_t_th17_il23r]], [[cd4_t_cxcl13_th1_tfh_mixed]], [[cd4_treg_il10_gut_niche]], [[cd4_treg_tnfrsf9]], [[spp1_macrophage]], [[macro_c1qc_phagocytic]], [[cdc2_c1qa_dc3]] — the seed-driven (M-type) module [[seed_soil_malignant_associated_immune_module]] [r1]
- **Gut-like mucosal niche (Adj.Col / Pri.CT)**: [[cd4_treg_il10_gut_niche]] (gut-resident signature) and `c07_CD8_IEL-CD160` (C-type, intraepithelial-like) — abundant in colon, **rare in liver metastasis / adjacent liver**[r1]
- **Liver metastasis (Liv.Mets)**: malignancy-associated TAM states ([[spp1_macrophage]] median frequency ~0.22) and the anti-inflammatory cDC2 [[cdc2_timp1_antiinflammatory]] (most abundant DC in Liv.Mets); shared Tex/Treg-CTLA4 clonotypes with Pri.CT[r1]
- **Liver parenchyma / adjacent liver (Adj.Liv)**: the soil compartment — NK, NKT, γδ T, MAIT, [[cd8_t_trm_klrb1]], `c09_Trm-XCL1`, and liver-resident macrophages (`Mph-PLTP` ↔ [[macro_lyve1_resident]], `Mph-FCN1`, `Mph-CXCL12`) [r1]
- **Metastatic lymph node (MLN)**: `cDC-LAMP3` ([[lamp3_dendritic_cell]]) and malignancy-associated mast cells are enriched here; **SPP1⁺ TAM signature present in metastatic MLN but not non-metastatic MLN**[r1]
- **Peripheral blood**: the shared **precursor reservoir** — [[cd8_t_temra_cx3cr1]] (shares Tex clonotypes) and the blood-like `c25_Treg-FOXP3` state upstream of [[cd4_treg_tnfrsf9]]; also blood-enriched `cDC2-CD1C` / `cDC2-FCN1` ([[cdc2_fcn1_blood]])[r1]

## Cell Roster

### CRLM — M-type (malignancy / seed-associated)
- **CD8**: [[cd8_t_exhausted_layn]] (`c11_Tex-LAYN`), [[cd8_t_tex_proliferative]] (`c13_Tex-MKI67`) [r1]
- **CD4**: [[cd4_t_th17_il23r]] (`c23`), [[cd4_t_cxcl13_th1_tfh_mixed]] (`c24`), [[cd4_treg_il10_gut_niche]] (`c26`), [[cd4_treg_tnfrsf9]] (`c27_Treg-CTLA4`) [r1]
- **Myeloid**: [[macro_c1qc_phagocytic]] (`c53_Mph-C1QC`), [[spp1_macrophage]] (`c54_Mph-SPP1`), `c55_Mph-MKI67`, [[cdc2_c1qa_dc3]] (`c38_cDC2-C1QC` = **DC3**), mast cells (the only M-type immune compartment at compartment level)[r1]
- **CD45⁻ malignant cells** (Liv.Mets): 81% aligned to Pri.CT — the M-type reference benchmark[r1]

### CRLM — N-type (liver-niche / soil-associated)
- **Lymphoid**: NK, NKT, γδ T, [[cd8_t_temra_cx3cr1]] (`c04_Temra-CX3CR1|RGS1`), `c09_Trm-XCL1`, [[cd8_t_trm_klrb1]] (`c10_Trm-KLRB1`), `c14_MAIT-SLC4A10`; CD4 counterpart `c18_CD4_Temra-GNLY|RGS1`, `c29_CD4_MKI67` [r1]
- **Myeloid**: DC compartment (compartment-level N-type), `c48_Mph-FCN1`, `c51_Mph-PLTP` (→ [[macro_lyve1_resident]]), `c52_Mph-CXCL12` [r1]

### CRLM — C-type (combined) and heterogeneous compartments
- **C-type**: monocytes/macrophages compartment, `c07_CD8_IEL-CD160`, `c49_Mph-NLRP3`, [[cdc2_timp1_antiinflammatory]] (`c40_cDC2-TIMP1`), `cDC-LAMP3` ([[lamp3_dendritic_cell]]) [r1]
- **Unresolved at compartment level**: B cells and T cells — their M/N/C assignment requires **subcluster-level** resolution, since compartment-wide averaging conceals the seed/soil split (e.g. Tex-LAYN = M vs Trm-KLRB1 = N within CD8) [r1]

### CRLM — other microenvironment populations present
- **DC**: `c35_cDC1-CLEC9A`, `c34_cDC-MKI67`, `c42_pDC-LILRA4`, `c37_cDC2-CD1C` (blood-enriched), `c39_cDC2-FCN1` (blood-enriched, inflammatory; cf. [[cdc2_fcn1_blood]]) [r1]
- **Macrophage C-type**: `c50_Mph-IL1B`, `c56_Mph-CD3E` [r1]

### Delta — CRLM primary vs matched liver metastasis vs non-metastatic CRC
- **SPP1⁺ TAM**: median ~**0.22** in CRLM liver vs ~**0.13** in CRLM colon vs ~**0.08** in non-metastatic CRC vs ~**0.01** in HCC (p < 0.001) — see [[spp1_tam_metastasis_specific_signature]] [r1]
- **DC3**: enriched in Pri.CT **vs matched Liv.Mets** and vs non-metastatic CRC (FACS-confirmed) — see [[dc3_prognostic_axis]] [r1]
- **cDC2-TIMP1**: most abundant DC in Liv.Mets (Adj.Liv alignment ~0.8, MLN ~0.18) [r1]
- **Treg-IL10 vs Treg-CTLA4**: Treg-IL10 abundant in Adj.Col/Pri.CT and **rare in Liv.Mets/Adj.Liv**; **both Treg states higher in Pri.CT of CRLM patients vs non-metastatic CRC** (one-tailed Wilcoxon p < 0.05) [r1]
- **Trans-metastatic clonal sharing**: Tex-LAYN 42 of 172 Pri.CT clonotypes shared with 149 Liv.Mets clonotypes (hypergeometric p = 9.66 × 10⁻¹⁸); Th1-CXCL13 p = 2.5 × 10⁻⁹; **Treg-CTLA4 p = 5.32 × 10⁻⁷⁵** (252 shared clonotypes)[r1]
- **Migration**: STARTRAC-migr Pri.CT↔Liv.Mets index exceeds all other tissue pairs for Tex (Kruskal-Wallis p = 1.42 × 10⁻¹⁵) and is the only CD4 cluster where tumor↔metastasis exceeds tumor↔non-tumor pairs (Treg-CTLA4) — interpreted as a **shared precursor**, not ongoing migration[r1]

## Assays & Platform Notes

- **`10x 5' scRNA-seq` + `scTCR-seq`** (not 3′): 5′ chemistry enables paired TCR analysis, which is the backbone of the clonal-sharing and STARTRAC analyses[r1]
- **Smart-seq2** (5,004 cells): full-length replicate of the clonotype-sharing results[r1]
- **SciBet** cross-dataset classification for the 78-cluster integration[r1]
- **IHC/IF**: CD68/MARCO (SPP1⁺ TAM; CD68⁺MARCO⁺ in Pri.CT and Liv.Mets), CD1C/CD14/CD163 (DC3-like CD1C⁺CD14⁺CD163⁻ vs CD163⁺ TAMs, CRLM05 Liv.Mets)[r1]
- **Bulk survival**: TCGA COAD/READ OS + GSE39583 RFS; **GSE14297** bulk validation[r1]

## Annotation Pitfalls

- **Compartment-level averaging hides the seed/soil split** — T and myeloid lineages must be resolved at subcluster level; never assign an M/N/C class from a major-compartment label alone[r1]
- **PhenoAligner measures phenotypic similarity, not lineage origin**: no genetic lineage tracing was performed; origin claims require TCR sharing (see [[phenoaligner]])[r1]
- **Compartment vs subcluster discordance is real, not an error** — e.g. the DC *compartment* is N-type while the DC3 *subcluster* is M-type; the macrophage compartment is C-type while individual TAM states split M/N/C[r1]
- **Small cohort and tumor-type admixture**: n=17 with 2 **neuroendocrine** tumors; **P0410 excluded** from primary-vs-metastatic comparisons[r1]
- **Two datasets in one integration**: the 78-cluster taxonomy mixes CRLM, non-metastatic CRC and HCC cells; cross-dataset cluster correspondence is a mapping, not an identity (e.g. DC3 ↔ non-metastatic CRC `DC-C1-CD1C`; cDC2-TIMP1 partial-maps to `DC-C1-CD1C`)[r1]
- **`CD4`/`CD8A` dropout** in 10x 5′ and **low-abundance cytokine transcripts** (`CXCL13`, `IL10`, `IL17A`) require panel-based gating; `CXCL13` alone does not separate CD4 Th1-like from CD8 Tex[r1]
- **`SPP1` ambient confounding**: `SPP1` is also expressed by fibroblasts and epithelium, so SPP1⁺ TAM calls must be co-gated on macrophage markers[r1]
- **Transcriptional M/N/C classes are correlational**: enrichment of M-type states in tumor sites does not demonstrate that the primary tumor *causes* the phenotype[r1]

## References

- [r1] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8

## Notes

- **Main thesis**: CRLM immune phenotypes are a **mixture of seed-shaped and soil-shaped states** ([[seed_soil_malignant_associated_immune_module]]); the malignancy-associated module (Tex, Treg-CTLA4, SPP1⁺/C1QC⁺ TAM, DC3) co-evolves as a pro-angiogenic, immunosuppressive unit, while the liver niche retains NK/NKT/MAIT/Trm-KLRB1 and liver-resident macrophages[r1]
- **Two shared peripheral precursors**: blood [[cd8_t_temra_cx3cr1]] → Tex-LAYN, and blood-like `c25_Treg-FOXP3` → [[cd4_treg_tnfrsf9]] — these lineages carry the highest trans-metastatic clonal sharing of any CD8/CD4 clusters[r1]
- **Gut-like vs blood-like Treg programs**: [[cd4_treg_il10_gut_niche]] is site-restricted and niche-induced (TCR clonotypes mutually exclusive between tumor sites), whereas [[cd4_treg_tnfrsf9]] is a shared-clonotype systemic precursor expansion[r1]
- **Computational framework**: [[phenoaligner]] (k-NN/PCA alignment + permutation test), formalizing "seed vs soil" at single-cluster resolution[r1]
- **Prognostic readouts**: [[dc3_prognostic_axis]] (DC3 fraction of cDC2 → worse OS/RFS) and [[spp1_tam_metastasis_specific_signature]] (SPP1⁺ TAM → worse OS, CMS4/CMS1)[r1]
- **Distinct from** the ICB-setting CRC cohort [[crc_neoadjuvant_pd1_blockade]] (Chen 2024, 10x 3′, treatment/response dynamics) and the rectal TNT cohort [[larc_total_neoadjuvant_therapy_gao2025]] (treatment remodeling): this atlas is **treatment-naive** and multi-region, and its axis is anatomical site/niche rather than therapy response[r1]
- **Validation cells bound to this atlas**: [[cd8_t_exhausted_layn]], [[cd8_t_tex_proliferative]], [[cd8_t_temra_cx3cr1]], [[cd8_t_trm_klrb1]], [[cd4_t_cxcl13_th1_tfh_mixed]], [[cd4_t_th17_il23r]], [[cd4_treg_il10_gut_niche]], [[cd4_treg_tnfrsf9]], [[spp1_macrophage]], [[macro_c1qc_phagocytic]], [[cdc2_c1qa_dc3]], [[cdc2_timp1_antiinflammatory]]