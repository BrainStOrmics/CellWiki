---
id: hnsc_malignant_basal_subtype_pemt_high
type: cell_identity
granularity: cell_state
title: HNSCC Malignant-Basal Tumor Cell (malignant-intrinsic TCGA basal-like subtype; highest p-EMT, top PCs = p-EMT anti-correlated with epithelial differentiation)
aliases: [malignant-basal, malignant basal HNSCC cell, basal-like malignant cell (HNSCC), TCGA-basal malignant cell, p-EMT-high malignant cell]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [hnsc_caf_fap_pdpn_il1r1_mmp11_activated, hnsc_myofibroblast_acta2_mylk_myl9]
core_signature:
  rna:
    pos: [TGFBI, LAMC2, LAMB3, MMP10, PDPN, ITGA5]
    lo: [EPCAM, SPRR1B, CLDN4]
    neg: [PTPRC, PECAM1, COL1A1]
---

# HNSCC Malignant-Basal Tumor Cell (p-EMT-High)

> The **malignant-intrinsic basal-like subtype** of head and neck squamous cell carcinoma. After regression-based removal of the non-malignant (CAF/myofibroblast/myocyte) contribution, three malignant-intrinsic TCGA subtypes remain — **malignant-basal, classical, atypical** — and malignant-basal is the predominant one (>70% of oral-cavity TCGA tumors; 7/10 scRNA tumors) with the **highest p-EMT program**; its top principal components are p-EMT, anti-correlated with epithelial differentiation[r1].

## Contexts

### Homo sapiens · Head and Neck (HNSCC / treatment-naïve, primary + matched lymph-node metastasis)
- **RNA** (`full-length plate-based scRNA-seq`, Puram 2017): +TGFBI[r1], +LAMC2[r1], +LAMB3[r1], +MMP10[r1], +PDPN[r1], +ITGA5[r1], lo:EPCAM[r1], lo:SPRR1B[r1], lo:CLDN4[r1] — the p-EMT program (see [[partial_emt_program_tgfbi_lamc2_mmp10]])[r1]
- **Program architecture**: p-EMT-high cells are **epithelial-differentiation-low**; the top PCs of malignant-basal cells are the p-EMT axis anti-correlated with the epithelial differentiation program A/B (a single anti-correlated axis rather than two independent programs)[r1]
- **Not classical EMT**: the classical EMT transcription factors `ZEB1`, `ZEB2`, `TWIST1`, `TWIST2`, `SNAIL1` are **complex-absent** in this state; `SNAI2` is detected in ~70% of cells but varies **across tumors, not across cells within a tumor**, so it does not explain intra-tumoral p-EMT[r1]
- **Epithelial identity retained**: only some epithelial markers are reduced — the state is explicitly *partial* EMT; malignant-cell status was called by concordant **inferCNV** (matching WES/SNaPshot), epithelial-origin markers, and global expression clustering (see [[scrna_full_length_hnscc_with_infercnv_malignant_calling]])[r1]
- **Non-malignant exclusion**: malignant calls are negatively anchored on the non-malignant compartments, i.e. `-PTPRC` (immune), `-PECAM1` (endothelial), `-COL1A1` (fibroblast/CAF)[r1]
- **Frequency**: predominant malignant subtype — **>70% of oral-cavity TCGA tumors** and **7 of 10** deeply characterized scRNA tumors[r1]
- **Spatial position** (`IHC`): p-EMT-high malignant cells (`PDPN/LAMC2/LAMB3/MMP10/TGFBI/ITGA5` in `p63+` tumor nests) sit at the **tumor leading edge**, in direct apposition to `FAP+/PDPN+` CAFs ([[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]]); absent in tumors lacking the scRNA p-EMT program — see [[hnsc_malignant_pemt_leading_edge_iih_localization]][r1]
- **Lymph-node metastases**: matched LN metastases retain both p-EMT-high and p-EMT-low subpopulations, with p-EMT markers at the **periphery of malignant nests** surrounded by CAFs[r1]
- **Paracrine input**: incoming CAF→malignant pairs `TGFB3–TGFBR2`, `FGF7–FGFR2`, `CXCL12–CXCR7`; TGFβ induces this state in SCC9 within 4 h via `TGFBI` (see [[caf_to_malignant_pemt_tgfb3_fgf7_cxcl12_paracrine_axis]])[r1]
- **Dynamics**: transient/metastable rather than a fixed lineage — p-EMT-high and p-EMT-low SCC9 states are distinct at 4 h and 24 h but **converge by day 4**; p-EMT-high cells are more invasive and less proliferative[r1]
- **Clinical axis**: high p-EMT score associates with LN metastasis presence/number, higher nodal stage, higher tumor grade, extracapsular extension, and lymphovascular invasion (`p<0.05`) — but **not** primary tumor size; it outperforms the TCGA mesenchymal and conventional EMT signatures (see [[pemt_score_nodal_metastasis_prognostic_axis]])[r1]
- **Tumor-of-origin dominates**: inter-tumoral differences exceed the shared programs (>2,000 genes per tumor, enriched in CNV regions); the seven shared intra-tumoral programs are catalogued in [[tumor_intrinsic_seven_shared_malignant_programs_nmf]][r1]

## Distinguishing

- **vs the TCGA "mesenchymal" subtype**: there are **no malignant cells of mesenchymal identity** — the mesenchymal TCGA score is a CAF/myofibroblast/myocyte signal (mesenchymal tumors carry ~2.7-fold more fibroblasts, `p<0.0001`); after regression-based removal of the non-malignant contribution, former mesenchymal tumors **reclassify as malignant-basal** — see [[tcga_mesenchymal_subtype_caf_content_reassignment]] and [[hnsc_myofibroblast_acta2_mylk_myl9]][r1].
- **vs [[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]]**: `PDPN` is shared between this malignant p-EMT state and CAFs; separate on `EPCAM`/keratins + inferCNV-confirmed malignant status versus `COL1A1`/`FAP`/`CTGF(CCN2)`[r1].
- **vs the classical and atypical malignant subtypes**: p-EMT is largely **absent** in classical (n=2) and atypical (n=1) scRNA tumors, which nevertheless metastasize similarly — so p-EMT is not the sole route to nodal spread[r1].
- **vs full EMT / mesenchymal transition**: this state lacks `ZEB1/2`, `TWIST1/2`, `SNAIL1` and retains epithelial identity and keratins; do not merge it with melanoma AXL/NGFR-like EMT states or with bulk EMT signatures[r1].
- **`lo:EPCAM` is not an epithelial exclusion**: reduced `EPCAM` here reflects the p-EMT program, not loss of epithelial lineage; epithelial-origin markers plus CNV corroborate the malignant epithelial call[r1].

## Annotation Pitfalls

- **Malignant-basal is defined post-regression, not on raw expression**: per-malignant-cell TCGA scoring before removing the non-malignant signal gives basal 7 / classical 2 / atypical 1 / **mesenchymal 0**; only the regression step (removing CAF/myofibroblast/myocyte content) yields the three malignant-intrinsic subtypes. Subtype calls made on un-deconvolved bulk data mis-assign mesenchymal tumors[r1].
- **PCA readout is a single anti-correlated axis**: "highest p-EMT" and "lowest epithelial differentiation" are two ends of the same top-PC axis, so p-EMT score and differentiation score are not independent measurements of a malignant cell[r1].
- **`SNAI2` is uninformative at the single-cell level**: its ~70% detection rate varies between tumors, not between cells within a tumor — do not use it as an intra-tumoral p-EMT gate[r1].
- **p-EMT is transient**: an in-vitro p-EMT-high measure at one timepoint (4 h / 24 h) does not mark a stable lineage; states converge by day 4[r1].
- **Small subtype denominators**: per-cell TCGA mapping of malignant cells covers basal n=7, classical n=2, atypical n=1 scRNA tumors, and only 10 tumors were deeply characterized — the ">70% of oral-cavity TCGA tumors" figure comes from the TCGA reanalysis, not from scRNA tumor counts[r1].
- **Origin dominates**: because >2,000 genes per tumor distinguish tumors (enriched in CNV regions), a shared program like p-EMT should be scored per cell **within** a tumor, not as a cross-tumor identity marker[r1].
- **Causality is limited**: p-EMT may be a correlate rather than a cause of TME-mediated invasion; the causal argument rests on SCC9 TGFβ/TGFBI perturbation and loss of p-EMT induction by cultured (de-activated) primary CAFs, not on in-vivo lineage tracing[r1].

## References

- [r1] Puram, S. V., Tirosh, I., Parikh, A. S., Patel, A. P., Yizhak, K., Gillespie, S., ... & Bernstein, B. E. (2017). Single-cell transcriptomic analysis of primary and metastatic tumor ecosystems in head and neck cancer. Cell, 171(7), 1611-1624. 10.1016/j.cell.2017.10.044 | year: 2017 | if: 45.5 | weight: 41

## Notes

- Owner page for the p-EMT-high malignant cell of HNSCC; the program itself is catalogued in [[partial_emt_program_tgfbi_lamc2_mmp10]], its CAF-side input in [[caf_to_malignant_pemt_tgfb3_fgf7_cxcl12_paracrine_axis]], and its prognostic axis in [[pemt_score_nodal_metastasis_prognostic_axis]].
- Cohort context: [[hnsc_head_and_neck_squamous_carcinoma_puram2017]].