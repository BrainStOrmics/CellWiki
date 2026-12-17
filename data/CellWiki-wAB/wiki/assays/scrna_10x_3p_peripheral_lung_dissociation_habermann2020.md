---
id: scrna_10x_3p_peripheral_lung_dissociation_habermann2020
type: assay
title: Peripheral Lung Explant Dissociation + 10x 3′ Chromium scRNA-seq Workflow (Habermann 2020; SCTransform)
modality: rna
aliases: [Habermann 2020 PF lung workflow, Peripheral lung explant 10x 3' scRNA-seq, GSE135893 workflow]
---

# Peripheral Lung Explant Dissociation + 10x 3′ Chromium scRNA-seq Workflow (Habermann 2020)

> **终末期 explant 外周肺组织块（胸膜下 ≤2 cm）酶解 → 单细胞悬液 → 10x Chromium 3′ scRNA-seq → Seurat `SCTransform`** 的完整工作流；**114,396 cells / 31 cell types & states**（20 PF + 10 control 肺）[r1]。本页记录该 workflow 的**取样式偏置与跨数据验证路径**，是 PF 病肺注释配方的复用卡。

## Detection Biases

- **解剖取材偏置（最核心）**：只取**胸膜下 2 cm 以内**的外周肺组织块 → **近端大气道、中央肺、胸膜/纵隔结构系统性缺席**；凡「气道相关」结论均限**外周可及气道**语境[r1]。
- **终末期疾病偏置**：PF 侧全为 **explant（移植/终末期）肺**，年龄/病程跨度被压缩；早期疾病信号仅靠 1 例**无症状家族性 IPF 亲属**（轻度 CT 改变）支撑[r1]。
- **细胞大小与脆弱性偏置**：`EPCAM+` 上皮回收充分（**37,325 cells → 12 类型/状态**），而间充质区室仅 **5,232 cells** —— 基质侧**分辨率显著低于**上皮侧，稀有基质状态易被欠采样[r1]。
- **对照组吸烟暴露**：10 例对照来自被拒供者肺，**8/10 有吸烟史** → 吸烟相关程序在两组均活跃，压缩 PF vs control 的差异幅度[r1]。
- **3′ 端化学固有偏置**：只捕获 poly(A) 3′ 端，**无法区分剪接异构体**；低丰度转录本（受体、TF）dropout 高 —— 通用条目见 [[scrna_10x_3p]] [r1,r2]。
- **对照细胞数不足 → 下游分析被排除**：[[lipofibroblast_human_lung]] 与 [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]] 因对照侧细胞数不足，被排除在**差异表达富集**之外；[[has1_high_subpleural_fibroblast_ipf]] 因**仅 IPF 来源**被排除在 iTALK 互作组之外[r1]。

## QC & Artifact Signals

- **归一化**：`SCTransform`（正则化负二项），用于压制测序深度差异；下游 Seurat 聚类 + UMAP[r1]。
- **批次/位点效应**：作者报告**未见显著位点或批次效应**（跨 30 例样本合并分析），故未做激进批次校正[r1]。
- **双体与低质量**：按常规 QC 过滤（基因数/线粒体比例），以标志基因互斥做簇身份判读[r1]。
- **丰度结论必须正交验证**：本 workflow 的**关键比例结论**（AT2↓、`MUC5B+`↑、`SCGB3A2+` 细胞中 `SFTPC` 共表达 **5.4% → 13.7%**、`SFTPC+/AGER+`、`KRT17/SOX9` 共定位）均由 **in situ hybridization** 独立确认[r1]。
- **marker 特异性伪差（病肺特有）**：`HOPX`（AT1）、`VIM`/`S100A4`（间充质）在**病肺**特异性差，会同时污染**簇注释**与**组织学共定位**判读 —— 见 [[diseased_lung_marker_specificity_caveat]] [r1]。

## Cross-modal Alignment

- **Transfer Anchors 外部投射**：以 Seurat **Transfer Anchors** 把本队列的簇标签投射到两个独立病肺数据集 —— **GSE122960（Reyfman）** 与 **GSE128033（Morse）** —— 可**回收本队列首次描述的新状态**（[[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]、[[transitional_at2_ager_cav1_krt8_fibrotic]]）[r1]。
- **跨数据集投射的前提**：投射的是**标签**（簇身份）而非比例；比例比较须先确认对方队列的**解剖取材**（是否同为胸膜下）、**疾病组成**与**对照吸烟史**是否可比[r1]。
- **原位正交**：scRNA-seq 的丰度/相邻关系结论以 ISH 定量为准（见上）；**蛋白层**（IHC/mIF）在本 workflow 中为 scRNA-seq 之外的独立读出，不得与转录层互替。
- **轨迹分析的工具组合**：Slingshot 伪时序（限定 **PF-only cells**）+ **TooManyCells** 互证 —— 见 [[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]]；互作组推断用 **iTALK** —— 见 [[pf_matrix_epithelial_integrin_axis_itgb6]] [r1]。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Bui, L. T., Yahn, S. L., Winters, N. I., Calvi, C. L., ... & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7
- [r2] Zheng, G. X. Y., Terry, J. M., Belgrader, P., et al. (2017). Massively parallel digital transcriptional profiling of single cells. Nature Communications, 8, 14049. 10.1038/ncomms14049 | year: 2017 | if: 14.7 | weight: 10.2

## Notes

- **队列页**：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]（PF：IPF n=12、cHP n=3、NSIP n=2、sarcoidosis n=2、unclassifiable ILD n=1；对照 10 例）[r1]。
- **数据/代码**：GEO **GSE135893**；`github.com/tgen/banovichlab`[r1]。
- **与正常肺图谱 workflow 的差别**：[[human_lung_cell_atlas_travaglini2020]] 为**正常全肺 + FACS 前瞻分选**（比例非组织占比）；本 workflow **无前瞻分选**（全细胞悬液），但**取样限于胸膜下**。两者偏置方向不同，跨页比较比例前须先对齐口径。
- 通用 10x 3′ 平台偏置见 [[scrna_10x_3p]]；snRNA 对比见 [[snrna_seq]]。