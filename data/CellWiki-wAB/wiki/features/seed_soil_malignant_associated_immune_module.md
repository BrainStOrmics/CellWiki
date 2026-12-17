---
id: seed_soil_malignant_associated_immune_module
type: feature
feature_kind: program
title: Seed-vs-Soil Immune Linkage Module (M-Type Malignancy Module vs N-Type Liver-Niche Module)
aliases:
- seed vs soil immune module
- M-type / N-type / C-type immune classification
- malignancy-associated immune module
- liver-niche immune module
modalities:
- rna
- protein
key_cells:
- cd8_t_exhausted_layn
- cd4_treg_tnfrsf9
- spp1_macrophage
- macro_c1qc_phagocytic
- cdc2_c1qa_dc3
- cd8_t_trm_klrb1
---

# Seed-vs-Soil Immune Linkage Module (M-Type Malignancy Module vs N-Type Liver-Niche Module)

> Co-evolving immune module of colorectal cancer liver metastasis resolved into **M-type (malignancy/"seed"-associated)**, **N-type (host-niche/"soil"-associated)** and **C-type (combined)** classes by [[phenoaligner]]: cells adopt either a programme shared with the primary colorectal tumor or a programme retained from the adjacent liver, with a small combined class in between[r1].

## Composition / Mapping

**M-type — seed-driven** (aligned to primary colorectal tumor)[r1]:

| Cell state | Atlas cluster |
|---|---|
| [[cd8_t_exhausted_layn]] | `c11_Tex-LAYN` |
| [[cd8_t_tex_proliferative]] | `c13_Tex-MKI67` |
| [[cd4_t_th17_il23r]] | `c23_CD4_Th17-IL23R` |
| [[cd4_t_cxcl13_th1_tfh_mixed]] | `c24_CD4_Th1-CXCL13` |
| [[cd4_treg_il10_gut_niche]] | `c26_CD4_Treg-IL10` |
| [[cd4_treg_tnfrsf9]] | `c27_CD4_Treg-CTLA4` |
| [[macro_c1qc_phagocytic]] | `c53_Mph-C1QC` |
| [[spp1_macrophage]] | `c54_Mph-SPP1` |
| proliferative TAM | `c55_Mph-MKI67` |
| [[cdc2_c1qa_dc3]] (DC3) | `c38_cDC2-C1QC` |
| mast cells | the only **immune compartment** classified M at compartment level |

**N-type — soil-driven** (aligned to adjacent liver)[r1]:

- **Lymphoid**: NK, NKT, γδ T, [[cd8_t_temra_cx3cr1]] (`c04_Temra-CX3CR1|RGS1`), `c09_Trm-XCL1`, [[cd8_t_trm_klrb1]] (`c10_Trm-KLRB1`), `c14_MAIT-SLC4A10` (`SLC4A10`, `KLRB1`, `RORC`, `RORA`), `c18_CD4_Temra-GNLY|RGS1`, `c29_CD4_MKI67`
- **Myeloid**: the DC **compartment** (compartment-level), `c48_Mph-FCN1` (`S100A8/A9`, `THBS1`, `VCAN`), `c51_Mph-PLTP` (`PLTP`, `LYVE1`, `STAB1`, `SEPP1` → [[macro_lyve1_resident]]), `c52_Mph-CXCL12` (`CD5L`, `LIPA`, `SDC3`, `CETP`)

**C-type — combined** (aligned to both)[r1]:

- monocyte/macrophage **compartment**, `c07_CD8_IEL-CD160` (`CD160`, `KIR2DL4`, `TMIGD2`, `ITGAE`; Adj.Col/Pri.CT-enriched, gut-like), `c49_Mph-NLRP3` (`CCL20`, `PTGS2`, `EREG`), [[cdc2_timp1_antiinflammatory]] (`c40_cDC2-TIMP1`), `cDC-LAMP3` ([[lamp3_dendritic_cell]])

**B cells and T cells are heterogeneous at compartment level** — their M/N/C assignment exists only at subcluster resolution (e.g. within CD8: Tex-LAYN = M while Trm-KLRB1 = N)[r1]

**Shared peripheral precursors**[r1]:

- blood [[cd8_t_temra_cx3cr1]] → [[cd8_t_exhausted_layn]] (Tex clonotypes detected in blood Temra; velocity blood Temra ↔ Tem, perm p = 0.018/0.037; Tem → Tex-LAYN **irreversible**; candidate TFs `BHLHE40`, `NKX3-1`)
- blood-like `c25_Treg-FOXP3` → [[cd4_treg_tnfrsf9]] (velocity, p < 0.001)

## Cross-modal Behavior

- **RNA** (`10x 5' scRNA-seq + scTCR-seq`, 323,444 CD45⁺ cells; 78-cluster integration): M/N/C classes are assigned per cluster by k-NN/PCA alignment index with permutation p-values — e.g. Tex-LAYN index ≈ 0.5–0.65 to Pri.CT (p < 0.001), DC3 ≈ 0.28 (p < 0.001)[r1]
- **Clonal evidence (the origin layer)**: hypergeometric TCR-sharing tests show the M-type module is **clonally linked across sites** — Tex-LAYN p = 9.66 × 10⁻¹⁸ (42/172 Pri.CT clonotypes shared with 149 Liv.Mets clonotypes), Th1-CXCL13 p = 2.5 × 10⁻⁹, **Treg-CTLA4 p = 5.32 × 10⁻⁷⁵** (188 unique Pri.CT / 252 shared / 316 unique Liv.Mets); [[cd4_treg_il10_gut_niche]] clonotypes are instead **mutually exclusive** between sites[r1]
- **Migration (STARTRAC-migr)**: Tex Pri.CT↔Liv.Mets index exceeds all other tissue pairs (Kruskal-Wallis p = 1.42 × 10⁻¹⁵); Treg-CTLA4 is the only CD4 cluster where tumor↔metastasis exceeds tumor↔non-tumor pairs[r1]
- **Protein / in situ**: `CD68/MARCO` IHC for the SPP1⁺ TAM arm ([[spp1_tam_metastasis_specific_signature]]), `CD1C/CD14/CD163` IHC + FACS for the DC3 arm ([[dc3_prognostic_axis]])[r1]
- **Survival projection (bulk)**: the M-type myeloid arms are poor-prognosis — SPP1⁺ TAM (TCGA COAD/READ OS p = 0.014; GSE39583; CMS4/CMS1) and DC3 fraction (worse OS and RFS)[r1]
- **Positive control**: 81% of Liv.Mets `CD45⁻` malignant cells align to Pri.CT (r > 0.5, perm p < 0.05) — the seed benchmark for the framework[r1]

## Specificity & Pitfalls

- **Phenotypic similarity ≠ origin**: the M/N/C class is an alignment statistic; origin must be established with TCR sharing or lineage tracing (the authors' own caveat, see [[phenoaligner]])[r1]
- **Compartment-level averaging destroys the module**: the macrophage compartment is C-type and the DC compartment N-type, while individual subclusters are M-type — assigning classes at compartment level produces exactly the wrong roster[r1]
- **Site-restricted ≠ shared clone**: two Treg states in the same module differ qualitatively — [[cd4_treg_il10_gut_niche]] is gut-niche-induced and site-restricted (clonotypes exclusive to Pri.CT), whereas [[cd4_treg_tnfrsf9]] is a shared-clonotype expansion from a peripheral precursor; treat them as separate therapeutic targets[r1]
- **Not a marker panel**: the module is a *classification* of clusters with heterogeneous markers; individual genes (`CXCL13`, `SPP1`, `C1QA`, `KLRB1`) recur across classes[r1]
- **C-type is a residual class**: C-type assignment partly reflects the reference set (both Pri.CT and Adj.Liv references) and the resolution limit, not necessarily a mixed ontogeny[r1]
- **Small cohort**: 17 CRLM patients (2 neuroendocrine; P0410 excluded from primary-vs-metastatic comparisons) — class frequencies are descriptive and not validated in an independent CRLM cohort[r1]
- **Liver-niche classes are liver-specific**: the N-type roster (lymphoid NK/NKT/MAIT/Trm-KLRB1 + LYVE1/PLTP⁺ macrophages) is derived against an **adjacent-liver** reference — it does not transfer to lung or other metastatic sites[r1]
- **"Seed-driven" enrichment ≠ seed causation**: enrichment of M-type states in tumor sites is correlational; no perturbation of the primary tumor was performed[r1]

## References

- [r1] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8

## Notes

- **Cohort**: [[crc_liver_metastasis_multiregion_liu2022]]; framework: [[phenoaligner]].
- **Component arms**: [[spp1_tam_metastasis_specific_signature]] (angiogenesis-high TAM, poor prognosis) and [[dc3_prognostic_axis]] (DC3 fraction, poor prognosis) are the two prognostic readouts of the M-type module.
- **Seed-active transcriptional counterpart**: many of these states also load the tumor-enriched CRC program [[tme_program_tumor_enriched_nmf4]] (Tex, activated Treg, LAMP3 DC, SPP1⁺ Mph) — an independent CRC cohort's view of the same module.
- **Therapeutic reading**: the M-type module is the candidate target compartment (Treg-CTLA4 / Tex-LAYN clonal pools), while the N-type module is the host niche that must be modelled separately when interpreting liver vs other metastatic sites.