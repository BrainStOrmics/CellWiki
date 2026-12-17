---
id: phenoaligner
type: assay
title: PhenoAligner (k-NN/PCA Phenotypic Alignment & Permutation Test for Tissue-of-Origin Classification)
modality: multiome
aliases:
- PhenoAligner
- PhenoAligner M/N/C classification
- M-type / N-type / C-type classification
- seed-vs-soil alignment index
---

# PhenoAligner (k-NN/PCA Phenotypic Alignment & Permutation Test)

> Computational framework that assigns each metastatic-tissue immune cluster an **organ-association index** against reference tissues by **k-NN/PCA alignment in a shared subspace plus permutation testing**, yielding a three-way class: **M-type** (malignancy / primary-tumor-associated, "seed"), **N-type** (host-niche-associated, e.g. adjacent liver, "soil"), or **C-type** (alignment to both)[r1].

## Detection Biases

- **Measures phenotypic similarity, not lineage origin**: the alignment index is a transcriptome-space proximity statistic. Origin claims additionally require **TCR-clonotype sharing** or genetic lineage tracing; the authors state this caveat explicitly[r1].
- **Resolution-dependent**: classification is valid at the level it is computed on. In [r1] the **T-cell and B-cell compartments are unassignable at compartment level** and only become classifiable at subcluster level — averaging a lineage's clusters cancels the M/N signal (e.g. Tex-LAYN = M vs [[cd8_t_trm_klrb1]] = N within CD8; the DC compartment is N while its DC3 subcluster is M)[r1].
- **Reference-set dependence**: the index is only as good as the reference panels used (`Pri.CT`, `Adj.Liv`, `MLN`, blood). A reference that itself contains metastatic cells will absorb metastatic phenotype into "N"[r1].
- **Cross-dataset cluster mixing**: applied to the 78-cluster integration of CRLM + non-metastatic CRC + non-metastatic HCC; a matched cluster across cohorts is a *mapping*, not an identity[r1].
- **Threshold and index interpretation**: reported indices are graded, not binary (e.g. [[cdc2_c1qa_dc3]] ≈ 0.28 to Pri.CT with p < 0.001 but ≈ 0.7 to Adj.Liv — assigned M-type despite liver proximity)[r1].

## QC & Artifact Signals

- **Permutation test is required**: indices must be read with the permutation p-value (in [r1] p < 0.001 for the reported assignments); an index without its permutation null is uninterpretable[r1].
- **`CD45⁻` malignant cells are the positive control**: 81% of Liv.Mets CD45⁻ malignant cells aligned to Pri.CT (r > 0.5, perm p < 0.05) — a check that the framework recovers a genuinely seed-derived population[r1].
- **Compartment vs subcluster discordance is a validity signal, not noise**: mismatched assignments at the two resolutions indicate genuine intra-lineage heterogeneity and should prompt subclustering, not a bug report[r1].
- **Small cohort effect**: 17 CRLM patients (2 neuroendocrine; patient P0410 excluded from primary-vs-metastatic comparisons) — class frequencies are descriptive[r1].
- **Not a substitute for clonal evidence**: STARTRAC-migr and hypergeometric TCR-sharing tests were run *in parallel*, and only they converted "M-type" into "shared clonotype across sites"[r1].

## Cross-modal Alignment

- **Paired modality**: **[r1] `10x 5'` GEX + V(D)J**, so the same cells carry alignment indices and TCR clonotypes; Smart-seq2 (5,004 cells) reproduced the clonotype-sharing results[r1].
- **Downstream association layer**: phenotypic M/N/C classes are then linked to survival (TCGA COAD/READ OS, GSE39583 RFS), bulk deconvolution (GSE14297) and in situ protein validation (CD68/MARCO IHC for [[spp1_macrophage]]; CD1C/CD14/CD163 IHC+FACS for [[cdc2_c1qa_dc3]])[r1].
- **Conceptual analogue**: the framework formalizes the "seed vs soil" question for immune phenotypes, in the same spirit as organ-specific endothelial-program retention analyses — it does **not** measure gene-program retention directly[r1].
- **Reported output**: per-cluster organ-association index + M/N/C class across 78 immune clusters, e.g. M-type = [[cd8_t_exhausted_layn]] (`c11_Tex-LAYN`, index ≈ 0.5–0.65 to Pri.CT, p < 0.001), [[cd8_t_tex_proliferative]], [[cd4_t_th17_il23r]], [[cd4_t_cxcl13_th1_tfh_mixed]], [[cd4_treg_il10_gut_niche]], [[cd4_treg_tnfrsf9]], [[macro_c1qc_phagocytic]], [[spp1_macrophage]], `c55_Mph-MKI67`, [[cdc2_c1qa_dc3]], mast cells; N-type = NK, NKT, γδ T, DC compartment, [[cd8_t_temra_cx3cr1]], `c09_Trm-XCL1`, [[cd8_t_trm_klrb1]], `c14_MAIT-SLC4A10`, `c48_Mph-FCN1`, `c51_Mph-PLTP`, `c52_Mph-CXCL12`; C-type = monocyte/macrophage compartment, `c07_CD8_IEL-CD160`, `c49_Mph-NLRP3`, [[cdc2_timp1_antiinflammatory]], [[lamp3_dendritic_cell]] [r1]

## References

- [r1] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8

## Notes

- The three classes are collected on the feature page [[seed_soil_malignant_associated_immune_module]]; cohort is [[crc_liver_metastasis_multiregion_liu2022]].
- Usage guidance: use PhenoAligner classes to **prioritize** candidate niche-origin hypotheses, then test origin with TCR sharing ([[tcr_clonotype_tracing_shared_clonotypes]]) or genetic lineage tracing.
- Analogue of STARTRAC (migration index) within the same paper: STARTRAC-migr answers "how mobile", PhenoAligner answers "which tissue does this look like".