---
id: pan_cancer_t_cell_atlas_chu2023
type: context
title: Pan-Cancer T Cell Atlas — TSTR / Immunotherapy Resistance Cohort (Chu 2023)
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases:
- Chu 2023 pan-cancer T cell atlas
- pan-cancer T cell stress-response atlas
- SCRP pan-cancer T cell atlas
- pan-cancer TSTR atlas
conditions:
- normal
- tumor
- metastasis
- immunotherapy-treated
- pan-cancer
- 16 cancer types
---

# Pan-Cancer T Cell Atlas — TSTR / Immunotherapy Resistance Cohort (Chu 2023)

> **308,048 high-quality T cells / 486 samples / 324 individuals / 27 scRNA-seq datasets** spanning **16 cancer types + 9 non-neoplastic tissues**, resolved into **6 major lineages** (CD4, CD8, Tgd, NKT, MAIT, proliferative) and **32 T cell states**. The organizing claim is the discovery of a **cellular stress-response T cell state (TSTR)** — `HSPA1A`/`HSPA1B`-high with the highest NF-κB signalling of any state — that forms a **divergent Monocle3 branch off the TN → t-TEFF axis** rather than a point on the exhaustion trajectory, and that **associates with immunotherapy resistance** when combined with a low CD4 TFH compartment[r1].

## Spatial Compartments

- **Lymphocyte aggregate (LA) / TLS niche**: the dominant TSTR location — CosMx (NSCLC, HCC) places `CD3D+ HSPA1A/HSPA1B+` T cells **mainly within lymphocyte aggregates** near the tumour bed / myeloid-enriched stroma; Visium-SRT (33 sections, 6 cancer types) maps TSTR primarily to **LAs or likely tertiary lymphoid structures**, at tumour beds/edges[r1]
- **Hypoxic cancer-cell domain**: Visium-SRT shows TSTR predominantly **near or within hypoxic cancer-cell domains**, and `HSPA1A/B` correlates with hypoxia transcription-factor activity in a subset of cancer types[r1]
- **Peritumoral lymphocyte zone (RNAscope)**: in melanoma lymph-node metastasis, `HSPA1B` RNAscope signal is found in **peritumoral lymphocytes and melanoma cells**[r1]
- **Primary tumour vs metastasis**: [[cd8_t_isg15]] and TEX are enriched in metastases of HNSC, NSCLC and melanoma; TEX is elevated in primary tumours and further enriched in metastases (U vs M p=2.8e-4; P vs M p=8.4e-4)[r1]
- **Tumour vs uninvolved normal**: [[cd4_t_treg_activated_tnfrsf4_18_9_tumor]] and the TFH compartment are enriched in tumours vs uninvolved normal (TREG U vs P FDR 4.1e-13, U vs M 4.0e-16; TFH U vs P 0.023, U vs M 9.0e-8)[r1]
- **No dissociation-free control cohort**: all spatial layers are **external in-situ validations** of a dissociation-based scRNA-seq atlas — see [[dissociation_heat_shock_artifact_in_situ_control]] for the artifact-control logic[r1]

## Cell Roster

### normal (9 non-neoplastic tissues, uninvolved-adjacent and healthy donor)
- **CD8**: TN (naive, c3/c13), [[cd8_t_tcm_gzmk_ccr7_dkk3]] (TCM, c6), [[cd8_t_trm_il7r_prdm1_itga1]] (TRM, c12) — the reference arm against which tumour enrichment is computed[r1]
- **CD4**: TN (c2/c6/c7/c9/c10), [[cd4_t_tcm_gzmk_ccr7_dkk3|CD4 TCM]] (c0, CD69/GPR183/IL7R/KLF2/TOB1 + anti-apoptosis), Th17 (c8, RORA/IL17A/F), TREG naive-like (c1)[r1]
- **Unconventional**: [[mait_cell_trav1_2_slc4a10_gzmk]] (c2), [[nkt_cell_eomes_xcl1_tissue_resident]] (c4, tissue-resident-like) — the resident pole of the innate-like compartment[r1]
- **Compartment note**: normal tissues contribute the bulk of the naive/memory and tissue-resident states; the stress and ISG states are relatively depleted here[r1]

### tumor (16 cancer types, primary tumours)
- **CD8 — naive → effector axis**: TN (c3, c13); t-TEFF transitional (c0, GZMK/CXCR4/CD44/CD69); TEFF (c2, c8, c10, c11; FGFBP2/CX3CR1/FCGR3A/KLRG1, high cytotoxicity + TCR signalling)[r1]
- **CD8 — memory/resident**: [[cd8_t_tcm_gzmk_ccr7_dkk3]], [[cd8_t_trm_il7r_prdm1_itga1]][r1]
- **CD8 — stress / IFN / senescence overlay**: [[cd8_t_tstr_hspa1a_stress_response]] (c4), [[cd8_t_isg15]] (c5), [[cd8_t_senescent_tsen_state]] (c9)[r1]
- **CD8 — exhaustion axis**: p-TEX precursor (c7, TCF7/CD27/CD28/EOMES > TEX, lower checkpoint/cytotoxicity) → TEX terminal (c1, HAVCR2/LAG3/TIGIT/PDCD1/CTLA4/LAYN/CXCL13/ENTPD1/TNFRSF9; TOX hi, TCF7 lo)[r1]
- **CD4**: TN (c2, c6, c7, c9, c10), TFH (c3), Th17 (c8), TCM (c0), [[cd4_t_treg_activated_tnfrsf4_18_9_tumor]] lineage TREG (c1) with the activated tumour-enriched subcluster, CTL (c5), [[cd4_t_tstr_hspa1a_stress_response]] (c4), CD4 TISG (c11)[r1]
- **Unconventional**: [[nkt_cell_cd8_fcgr3a_cytotoxic]] (NKT c0 — **decreased in primary tumours**), [[nkt_cell_eomes_xcl1_tissue_resident]] (NKT c4), [[mait_cell_trav1_2_slc4a10_gzmk]] (c2 + c1 MAIT-like, `TRAV1-2`-low `SLC4A10`-absent), Tgd (c3, distinct branch in hierarchical clustering)[r1]
- **Proliferative (8 clusters)**: CD8 c0 (activated), c4 (`C1QB`, `MT1G/E/X`), c5 (TEX-like, highest cytotoxicity/checkpoints), c7 (`PRF1`, `NKG7`, `GZMK`, `LAG3`, TIM-3, `TGFB1`); CD4 c1 (activated), c6 (proliferative TREG); DNT c2 (lowest cytotoxicity), c3 (`GZMK` hi). **CD4 c1 and c6 are higher in tumours**[r1]
- **Aggressive-phenotype association of TSTR**: CD4/CD8 TSTR associate with TNBC, rectal adenocarcinoma, HCC, HNSC, and NSCLC in smokers[r1]

### metastasis (lymph-node and distant)
- **Expanded / emergent**: [[cd8_t_isg15]] and TEX are enriched in metastases of HNSC, NSCLC and melanoma[r1]
- **TSTR in metastasis**: in NSCLC pre-ICB, [[cd8_t_tstr_hspa1a_stress_response]] is enriched in **lymph-node metastases vs primary tumours**, with `HSPA1A/B` up in LN-Met and in non-responders[r1]
- **Mutual exclusivity**: TEX is **mutually exclusive** with TN/TEFF in metastases (Ro/e-based co-occurrence) — the tumour-edge co-occurrence structure seen in primary tumours does not carry over[r1]

### immunotherapy-treated (6 ICB scRNA-seq cohorts, 247 samples / 133 patients / 4 cancer types; CPI1000+ bulk)
- **Baseline R vs NR**: **no single-state difference** separates responders from non-responders at baseline; the reported predictor is the **ratio combination of high CD4/CD8 TSTR with low CD4 TFH** (RCC and melanoma)[r1]
- **BCC**: CD4/CD8 TSTR enriched in NR pre- and especially post-ICB; `HSPA1A/B` up in NR vs R and post vs pre (FDR < 2.2e-16)[r1]
- **NSCLC**: CD8 TSTR enriched in LN metastases vs primary pre-ICB; CD4/CD8 TSTR greater in NR during treatment[r1]
- **RCC**: CD8/CD4 TSTR enriched in ICB-exposed tumours; CD4 TSTR enriched in NR[r1]
- **Breast cancer**: CD4/CD8 TSTR fractions increased 2–3× in on-treatment tumours with **limited/no clonal expansion** (p=0.015, p=0.026)[r1]
- **TNBC**: `HSPA1A/B` up in NR with **paclitaxel alone**, not paclitaxel + anti-PD-L1[r1]
- **Neoantigen-specific (MANA) CD8**: TSTR enriched in non-MPR tumours; `HSPA1A/B` significantly higher in non-MPR vs MPR (FDR < 2.2e-16) — **not** seen in viral-specific CD8[r1]
- **Urothelial exception**: the TSTR-high/TFH-low rule does **not** hold in urothelial cancer, where a TGF-β fibroblast mechanism dominates instead[r1]

### external bulk validation (TCGA 52 cancer types/subtypes; CPI1000+ n=1,008)
- **TCGA correlates**: the CD8 TEX signature positively correlates with TMB in LUAD and MSI-high UCEC, subtype-specifically in KRAS-mutant LUAD, EBV+ STAD and 9p21-loss bladder — see [[cd8_t_tex_tmb_msi_correlation]][r1]
- **Survival**: CD4 TCM linked to improved OS in sarcoma; virus-related cancers show favourable OS associations; LGG reduced OS; melanoma improved OS[r1]
- **CPI1000+ genomic correlates**: clonal TMB positively correlates with CD8 TEX, CD4/CD8 TSTR and CD8 TISG; UV signature ↔ TN/TEFF/TISG/TEX; APOBEC ↔ **negative** with TEX; PD-L1 ↔ TEX, TISG, TREG (urothelial)[r1]

## Annotation Pitfalls

- **TSTR is not a dissociation artifact by assumption, and not proven biology by assumption either**: the atlas explicitly addresses the heat-shock artefact question and **confirms `HSPA1A/B` in situ** by RNAscope, CosMx and Visium rather than dismissing the cluster — the validation logic (and its limits) is documented in [[dissociation_heat_shock_artifact_in_situ_control]]; the general dissociation program is [[dissociation_stress_signature]][r1]
- **Bulk deconvolution is unreliable for TSTR**: `HSPA1A`/`HSPA1B` are also expressed by cancer cells and other lineages, so a bulk TSTR score cannot be attributed to T cells — single-cell resolution is required[r1]
- **Three stress-adjacent CD8 states are not the same**: TSTR (c4, heat-shock/NF-κB) ≠ [[cd8_t_isg15]] (c5, IFN/ISG) ≠ [[cd8_t_senescent_tsen_state]] (c9, senescence, low CD27, low cytotoxicity)[r1]
- **No single-state baseline R-vs-NR separation**: any claim of a single-cluster response biomarker in this cohort contradicts the paper — use the TSTR-high/TFH-low combination and read [[tstr_state_immunotherapy_resistance_signature]][r1]
- **In-situ resolution limits**: Visium/SRT lacks single-cell resolution and may miss **diffuse infiltrates**, so "TSTR in LAs" is biased toward aggregated cells[r1]
- **Cluster strings are paper-internal** (`c4`, `c9`, `c12` …): anchor identity on the marker panel, never on the cluster number — the cluster labels sit in the child pages' `aliases`[r1]
- **Compartment mixing**: ICB cohorts pool pre/on/post samples and different biopsy sites (primary vs lymph-node metastasis); "tumour TSTR" spans two anatomies in the NSCLC cohort[r1]
- **Limited paired scTCR-seq and no paired primary–metastatic data**: clonality and metastasis-origin claims are bounded by these two gaps[r1]
- **Cross-atlas deduplication**: [[cd8_t_isg15]] is a **parallel pan-cancer TISG cluster** to the Zheng `ISG+ CD8+ T` metacluster on [[cd8_t_isg15]] — the two cohorts used different integration/clustering stacks and must be quoted by cohort[r1]

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2

## Notes

- **Cohort design in one line**: 308,048 T cells · 486 samples · 324 individuals · 27 datasets · 16 cancer types + 9 normal tissues · 6 lineages → 32 T cell states · integration by [[seurat_v4_rpca_pancancer_t_cell_integration]][r1]
- **Validation stack**: TCGA bulk (52 cancer types/subtypes) · CPI1000+ (n=1,008, 562 with paired genomic + expression + ICB response) · 6 ICB scRNA-seq cohorts (247 samples / 133 patients / 4 cancers) · CosMx subcellular spatial (NSCLC, HCC) · Visium/SRT (6 cancers, 33 sections) · RNAscope (melanoma LN metastasis)[r1]
- **Knowledge produced by this atlas** (each with its own page): the TSTR state itself ([[cd8_t_tstr_hspa1a_stress_response]], [[cd4_t_tstr_hspa1a_stress_response]]); the resistance combination [[tstr_state_immunotherapy_resistance_signature]]; the TEX+TREG+TFH co-occurrence module [[tex_treg_tfh_tumor_cooccurrence_module]]; the TEX–TMB/MSI axis [[cd8_t_tex_tmb_msi_correlation]]; the integration stack [[seurat_v4_rpca_pancancer_t_cell_integration]]; the artifact-control strategy [[dissociation_heat_shock_artifact_in_situ_control]]
- **CD8 partition (14 clusters)**: TN c3/c13 · t-TEFF c0 · TEFF c2/c8/c10/c11 · [[cd8_t_tcm_gzmk_ccr7_dkk3]] c6 · [[cd8_t_trm_il7r_prdm1_itga1]] c12 · [[cd8_t_tstr_hspa1a_stress_response]] c4 · [[cd8_t_isg15]] c5 · [[cd8_t_senescent_tsen_state]] c9 · p-TEX c7 · TEX c1[r1]
- **CD4 partition (12 clusters)**: TN c2/c6/c7/c9/c10 · TFH c3 · Th17 c8 · TCM c0 · TREG c1 · CTL c5 · [[cd4_t_tstr_hspa1a_stress_response]] c4 · CD4 TISG c11[r1]
- **TREG subclusters (7)**: c1 naive-like; **c2 activated** (`TNFRSF4`/`TNFRSF18`/`TNFRSF9`, `IL1R1`, `IL1R2`, `IL21R`) — **enriched in tumours** ([[cd4_t_treg_activated_tnfrsf4_18_9_tumor]]); c3 Th2-like (`GATA3`); c4 `TNFRSF13B` hi; c5 stress-response; c6 `LRRC32`; c0 bridging[r1]
- **TFH subclusters (5)**: c1 mature (`PDCD1`, `TIGIT`, `TOX2`, `CXCR5`, `CD40LG`, `ICOS`, `ASCL2`); c0 `IL7R`/`CCR7`/`SELL`/`CXCL13`; c2 transitional (`KLRB1`, `ICOS`, `CD69`, `GPR183`, `KLF2`); c4 `IRF4`/`BATF`; c3 late developmental stage[r1]
- **Trajectory**: Monocle3 CD8 paths from TN → t-TEFF → three fates: (1) terminal TEFF, (2) p-TEX → TEX, (3) **TSTR (divergent)**[r1]
- **Co-occurrence (Ro/e)**: CD4/CD8 TSTR and CD4/CD8 TISG strongly co-occur; TEX + TREG + TFH co-occur and negatively correlate with TN/TEFF/CD4 CTL in primary tumours — see [[tex_treg_tfh_tumor_cooccurrence_module]][r1]
- **Analytic stack**: [[seurat_v4_rpca_pancancer_t_cell_integration]] (rPCA, SNN, ROGUE purity), Monocle3, **TCellMap** automatic alignment/annotation, **SCRP** web portal[r1]
- **Stated limitations**: limited paired scTCR-seq; no paired primary–metastatic data; Visium lacks single-cell resolution; bulk deconvolution unreliable for TSTR (heat-shock genes expressed by cancer and other lineages)[r1]
- **Adjacent pan-cancer cohort for the same biology**: [[pan_cancer_t_cell_atlas_zheng2021]] (397,810 T cells / 316 donors / 21 cancers, 17 CD8 + 24 CD4 metaclusters) — a different integration stack and vocabulary; see per-page `Distinguishing` sections for how the two clusterings align
- **Not yet covered**: paired CITE-seq/protein layer, paired primary–metastatic sampling, and single-cell-resolution spatial of diffuse infiltrates are absent from this cohort[r1]