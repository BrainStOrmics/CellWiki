---
id: scatac_seq
type: assay
title: Single-cell ATAC-seq (scATAC-seq)
modality: chromatin
aliases:
- scATAC
- snATAC-seq
- Chromatin Accessibility
- snatac_seq
- Single-Nucleus ATAC-seq (snATAC-seq) — Droplet-Based Nuclei Chromatin Accessibility Profiling
- snATAC
- single-nucleus ATAC-seq
- nuclei ATAC
- droplet snATAC
---

# Single-cell ATAC-seq (scATAC-seq)

> Tn5 transposase profiling of genome-wide open chromatin in single nuclei, capturing lineage-defining cis-regulatory elements and TF motif activity.

## Detection Biases

- **Binary & sparse signal**: Diploid loci yield at most 2–4 fragments per cell; aggregate into peaks, TF motif deviations (`chromVAR`), or locus-wide gene activity scores[r1].
- **Chromatin priming vs expression lag**: Enhancers and promoters often open prior to or persist after active transcription, causing gene-activity vs mRNA discordance[r1].
- **Feature space is orders of magnitude larger and sparser than mRNA**: scATAC features are hundreds of thousands of binary accessible regions (e.g., 344,592 peaks in the SHARE-seq skin benchmark), versus thousands of genes for RNA and tens-to-hundreds of features for ADT[r2].
- **Sparsity manifests at cell level only**: cell-level non-zero ratio is typically <0.5, while aggregated to cell-type level it exceeds 0.5[r2].

<!-- merged from snatac_seq -->
- **核 vs 细胞的选择性**：核法便于冷冻组织、无需解离，但**胞浆/线粒体信号缺失**，与 [[snrna_seq]] 共享核内偏置（长非编码富集、胞浆短寿命转录本缺失）[r2]
- **二元 + 极稀疏**：二倍体位点每核仅 0–2 片段；必须聚合到 peak、`chromVAR` motif deviation 或基因活性分才能读（同 [[scatac_seq]] 的稀疏规律）[r2]
- **tile matrix 尺度**：本次分析用 **499 bp tile matrix** 做 LSI/聚类，而非仅 peak matrix —— tile 网格分辨率决定了能看见的远端增强子数量 [r2]
- **LSI 组分的选择性**：聚类用 **LSI 2–30**、UMAP 用 **LSI 2–40**；**高 LSI2 loading 上的 TF motif 组织特异性更低**，即主要变异轴由**泛谱系/技术因素**主导 [r2]
- **TF motif 两层同源**：来自 **gene score** 与来自 **peak matrix** 的 motif 评分**相近** → motif 结论对矩阵选择不敏感（但这是本流程的观察，非普适保证）[r2]
- **motif 共现结构**：LSI 特征相关矩阵显示明确的 motif 共现（TF 组合模块），可据此做 regulon 级解读（见 [[archr_pancancer_snatac_epigenome_processing]]）[r2]

## QC & Artifact Signals

- **TSS enrichment & nucleosome banding**: High-quality nuclei require strong TSS enrichment score and characteristic nucleosomal fragment periodicity (~147 bp)[r1].
- **Blacklisted & sex-chromosome regions**: Filter ENCODE blacklist and mitochondrial Tn5 reads before peak calling[r1].

<!-- merged from snatac_seq -->
- **TSS 富集与核小体周期性**：高质量核须有强 TSS enrichment 与 ~147 bp 周期性（同 [[scatac_seq]]）[r2]
- **样本来源异质性**：本队列部分 ccRCC/GBM snATAC 来自既往研究与 CPTAC → **chemistry 与深度 regime 不同**，跨癌种 DACR 对比被 batch 混淆 [r2]
- **肿瘤纯度与癌细胞占比**：癌细胞核占 588,895/1,019,175（约 58%）；其余为免疫/基质/正常上皮，**低纯度样本的癌特异 ACR 会被正常核稀释** [r2]
- **CNV 伪影**：拷贝数增益会抬高该区段可及性；须用 [[tumour_denoising_remove_scree_normalization_projection_framework]] 的去拷贝数（LOCO）加权，或做 CN-projected 检查 [r2]
- **无 spatial、无蛋白层**：本队列无空间验证与蛋白验证，故「注释修正」只到 chromatin + snRNA 层 [r2]

## Cross-modal Alignment

- Lineage TFs (`PAX5`, `TCF7`, `SPI1`, `FOXP3`, `SOX10`) often provide sharper lineage anchors via `motif:` activity than imputed gene-activity scores alone; pairs natively in [[multiome_10x]][r1].
- **Gene activity matrices as the standard cross-modality bridge**: because peak space cannot be matched to gene space directly, a GAM (Signac `GeneActivity` on gene bodies, or Seurat `CreateGeneActivityMatrix` on promoters) is computed externally; 9/14 unpaired scRNA+scATAC integration methods require it, and neither implementation scales to 500,000 cells (R object-length / resource limits)[r2]. See [[gene_activity_matrix_requirement]].
- **Metric choice follows the sparsity rule**: use AUPR when the scATAC non-zero ratio is <0.5 at cell level and AUROC only when >0.5 at cell-type level[r2]. See [[cross_modality_imputation_benchmark_metrics]].
- **Feature dimensionality is an unresolved confounder**: 344,592-peak inputs break otherwise strong methods (MIDAS) — see [[share_seq_skin_benchmark]][r2].

<!-- merged from snatac_seq -->
- **同核 multiome 是唯一的核内升级路径**：129 个样本具备同核 snATAC + snRNA，可用 ArchR `addGeneIntegrationMatrix` 得到同核基因表达分与 ACR–gene 链接（见 [[same_cell_snmultiome_linking_enhancers_to_genes]]）[r2]
- **配对 sc/snRNA-seq（206 样本，1,157,955 细胞）**：可做标签转移与 gene score 互验，但**不是同核**（跨核相关）[r2]
- **不能用 promoter-only gene activity 代替远端读数**：癌症 DACR 远端:启动子 ≈ 6:1（见 [[distal_enhancer_dominance_cancer_dacr_architecture]]），仅用 gene body/promoter 的 gene activity 会系统性漏掉大部分调控改变 [r2]
- **核内 mRNA 缺失 → 弱表达基因不可作阴性**：在 snATAC 侧靠 gene score 判阴性会误排除低表达谱系基因（与 [[snrna_seq]] 同一条纪律）[r2]

## References

- [r1] Buenrostro, J. D., Wu, B., Litzenburger, U. M., et al. (2015). Single-cell chromatin accessibility reveals principles of regulatory variation. Nature, 523(7561), 486-490. 10.1038/nature14590 | year: 2015 | if: 50.5 | weight: 45
- [r2] Terekhanova, N. V., Karpova, A., Atta, L., et al. (2023). Epigenetic regulation during cancer transitions across 11 tumour types. Nature, 623(7986), 432-441. 10.1038/s41586-023-06682-5 | year: 2023 | if: 50.5 | weight: 49

## Notes

- Combine peak-based TF motifs with gene-activity scores when annotating closely related immune states.

<!-- merged from snatac_seq -->
- **与 [[scatac_seq]] 的分工**：该卡为 scATAC 通识与稀疏/基质要求；本卡为**核法 + 肿瘤大队列**的运行口径（499 bp tile、LSI 2–30/2–40、CNV 去噪）。
- 处理流程细则见 [[archr_pancancer_snatac_epigenome_processing]]；同核配对见 [[same_cell_snmultiome_linking_enhancers_to_genes]]；RNA 侧对应卡 [[snrna_seq]]。
- 队列构成见 [[terekhanova2023_pancancer_snatac_11_tumor_atlas]]。
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `snatac_seq` (`Single-Nucleus ATAC-seq (snATAC-seq) — Droplet-Based Nuclei Chromatin Accessibility Profiling`) into `scatac_seq` with lossless `[rN]` preservation.
