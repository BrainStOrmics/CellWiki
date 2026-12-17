---
id: dlpfc_laminar_marker_panel_visium_smfish
type: feature
feature_kind: motif_region
title: DLPFC Laminar Marker Panel (Visium + RNAscope smFISH validation; AQP4 L1, HPCAL1 L2, FREM3 L3, TRABD2A L5, KRT17 L6)
aliases: [DLPFC layer marker panel, Visium laminar markers, RNAscope-validated layer markers, L1-L6 marker panel]
modalities: [rna, spatial]
key_cells: [dlpfc_laminar_excitatory_layer_gradient]
---

# DLPFC Laminar Marker Panel (Visium + RNAscope smFISH)

> 成人人 DLPFC **L1–L6 + WM** 的层向 marker 面板，其“发现”来自 Visium 层富集差异表达、“验证”来自**多重 RNAscope smFISH**。核心价值有二：① **新增 5 个经正交验证的层 marker**；② 既有已发表层 marker 只有 **59.5%** 在本队列 FDR<0.05 —— 提示跨物种/跨脑区 marker 面板不可盲目复用[r1]。

## Composition / Mapping

### 新发现并经 RNAscope smFISH 验证的层向 marker[r1]

| 基因 | 富集层 | 梯度特征 |
| --- | --- | --- |
| `AQP4` | **L1** | 分子层/胶质界膜富集（亦为 Hodge MTG astrocyte marker） |
| `HPCAL1` | **L2** | 高 L2，向 L4→L6 递减 |
| `FREM3` | **L3** | 上颗粒层富集 |
| `TRABD2A` | **L5** | 内颗粒层富集 |
| `KRT17` | **L6** | 高 L6，向 L5→L2 递减 |

### 与本队列一致的既往层 marker[r1]

- **确认（Visium + Allen Brain Atlas ISH）**: `CCK`（L2/L3/L6）、`ENC1`、`CUX2`、`RORB`、`NTNG2`
- **层富集但未被 Allen 收录**: `FABP7`、`ADCYAP1`、`PVALB`
- **来自 Hodge MTG 细胞类型 marker、在 DLPFC 复现**: `LAMP5`、`AQP4`、`FREM3`

### 未能复现的经典 marker[r1]

- 仅 **59.5%** 的已发表层向 marker 在本队列达到 **FDR<0.05**
- **`BCL11B`（经典 L5 marker）层向信号弱/缺失** —— 不能用其单独判定 L5

## Cross-modal Behavior

- **Spatial（[[visium_spatial]]）**: 55 µm spot 的层富集 DEG 给出**候选层 marker**；spot 为细胞混合体（均值 3.3 细胞），故层信号是**群体平均**而非单细胞归属[r1]。
- **Spatial（[[smfish]] / RNAscope 多重 smFISH）**: 在**保留组织形态**的条件下对候选 marker **逐层定位验证**，弥补 Visium 无法给出细胞级归属的缺口；RNAscope 的读数层验证是本面板“新 marker”得以成立的关键一步[r1]。
- **RNA（Allen Brain Atlas ISH）**: 作为第二独立原位通道对 `CCK`、`ENC1`、`CUX2`、`RORB`、`NTNG2` 等给出**一致**的层向模式；`FABP7`/`ADCYAP1`/`PVALB` 层富集但未进 Allen 的 curated 层 marker 集[r1]。
- **RNA（snRNA-seq，跨图谱）**: `LAMP5`/`AQP4`/`FREM3` 等 Hodge MTG **细胞类型层 marker** 在 DLPFC 空间数据中复现，说明层向程序跨脑区可迁移；但**层 marker 集合本身不可逐一对齐**（见 pitfalls）[r1]。

## Specificity & Pitfalls

- **跨物种/跨区/跨发育期的 panel 复用陷阱**：59.5% 的复用率意味着约 40% 的既有 marker 在本队列 FDR>0.05；判定层位必须**在本队列或同等成人 DLPFC 数据中重算**，禁止直接搬用啮齿类或发育期 panel[r1]。
- **`BCL11B` 反例**：作为最广为人知的 L5 marker，在本队列层向信号弱/缺失；若用其做 L5 门控会系统性漏掉 L5 群体[r1]。
- **层间统计功效不均**：L3 仅 **183** 个层特异 DEG（最少），WM 达 **9,124**（最多）。"某 marker 在 L3 不显著"可能只是功效不足，而非层间均一[r1]。
- **梯度而非开关**：`HPCAL1`（L2→L6 递减）与 `KRT17`（L6→L2 递减）是**连续梯度**，不是二元层开关；把梯度 marker 当层边界判据会产生模糊归属[r1]。
- **spot 混合物限制**：`AQP4` 是 astrocyte marker，其 L1 富集在 Visium 上是**层内 astrocyte 密度/突起**的平均；不能读作“L1 兴奋性神经元表达 AQP4”[r1]。
- **正交验证不可省略**：Visium 层富集 ≠ 原位逐层确证；本面板中被列为“新 marker”的 5 个基因**均经 smFISH**，未经原位验证的层向 DEG 只能算候选[r1]。

## References

- [r1] Maynard, K. R., Collado-Torres, L., Weber, L. M., Uytingco, C., Barry, B. K., Williams, S. R., ... & Jaffe, A. E. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. Nature Neuroscience, 24(3), 425-436. 10.1038/s41593-020-00787-0 | year: 2021 | if: 21.2 | weight: 18.7

## Notes

- **所属上下文**：[[maynard2021_dlpfc_visium_spatial_libd]]（12 切片 / 3 供体 / 47,681 spots）。
- **上游模型**：层富集 DEG 来自 [[layer_enrichment_de_linear_mixed_model]]（线性混合效应；76 个层聚合谱）。
- **下游用法**：该 panel 也是 [[spatially_variable_genes_and_layer_clustering_benchmark]] 中“既有 marker 集合”类方法的对照基础；层位细胞身份的层级归属见 [[dlpfc_laminar_excitatory_layer_gradient]]。
- **相关**：[[spatial_libd_annotated_reference]] 提供本面板的 spot 级交互浏览与层富集统计。
- **待补**：`HPCAL1`/`KRT17` 梯度的**蛋白层**（IHC）验证与定量尚未在库内建页。