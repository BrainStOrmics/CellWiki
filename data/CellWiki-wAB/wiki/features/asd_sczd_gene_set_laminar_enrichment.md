---
id: asd_sczd_gene_set_laminar_enrichment
type: feature
feature_kind: spatial_niche
title: Clinical Gene-Set Laminar Enrichment (ASD/NDD de novo genes -> L2 vs L5; SCZD/BPD heritability and DEGs across layers)
aliases: [ASD risk gene laminar enrichment, SCZD heritability laminar enrichment, Psychiatric gene-set layer enrichment, L2/L5 ASD enrichment]
modalities: [spatial, rna]
key_cells: [dlpfc_laminar_excitatory_layer_gradient]
---

# Clinical Gene-Set Laminar Enrichment (ASD / SCZD / BPD)

> 用 DLPFC 的 **76 个层聚合谱**检验临床基因集是否**偏好某层**（OR + p），得到的主要结论：**L2 是 ASD/NDD 风险基因与 SCZD 遗传力的反复富集热点，L5 是 ASD-dominant-trait 与 de novo 风险的第二个热点**；而**死后 SCZD/ASD 差异表达基因的层向方向与风险基因富集方向相反**。方法学见 [[cortical_gene_set_layer_enrichment_approach]]，层谱来自 [[layer_enrichment_de_linear_mixed_model]]；本 cohort 本身只有 neurotypical 供体，疾病信息全部来自**基因集/遗传学**而非病例-对照[r1]。

## Composition / Mapping

### ASD / 神经发育（NDD）基因集[r1]

| 基因集 | 富集层 | 统计 |
| --- | --- | --- |
| SFARI ASD risk | **L2** | OR=2.74, p=6.0×10⁻²¹ |
| SFARI ASD risk | **L5** | OR=2.1, p=8.7×10⁻⁷ |
| SFARI ASD risk | **L6** | OR=2.7, p=1.8×10⁻⁷ |
| Satterstrom de novo ASD（102 基因） | **L2** / **L5** | OR=3.6, p=3.9×10⁻⁶ / OR=4.0, p=6.7×10⁻⁵ |
| ASD-dominant-trait（53） | **L5** | OR=4.9, p=5.3×10⁻⁴ |
| 神经发育迟滞 NDD（49） | **L2** | OR=4.5, p=7.8×10⁻⁵ |

- **ASD-dominant-trait 代表基因（L5）**: `TBR1`、`SATB1`、`ANK2`、`RORB`、`MKX`、`CELF4`、`PPP5C`、`AP2S1`[r1]
- **NDD 代表基因（L2）**: `CACNA1E`、`MYT1L`、`SCN2A`、`TBL1XR1`、`NR3C2`、`SYNGAP1`、`GRIN2B`、`IRF2BPL`、`GABRB3`、`RAI1`、`TCF4`、`ADNP`[r1]

### 常见变异和精神分裂症 / 双相障碍[r1]

- **SCZD 风险基因**：L2 与 L5 富集基因与 SCZD GWAS 风险显著重叠（Bonferroni<0.05）
- **BPD 风险基因**：L2 富集基因与 BPD 重叠（FDR<0.05）
- **SCZD 遗传力**：在 **L2** 富集（BPD、教育程度 attainment 亦存在 L2 信号）
- **GWAS–TWAS 风险基因（L2/L5）** 的表达方向与疾病中**下调**一致（即风险等位基因关联低表达）

### 死后脑差异表达基因的层向（方向与风险基因相反）[r1]

- **SCZD 死后 DEGs**：表达**升高**于 **L1 / L2 / L3**，**降低**于 **WM / L4 / L5 / L6**（相对对照）
- **ASD 死后 DEGs**：**升高**于 **WM（p=1.9×10⁻²⁹）** 与 **L1（p=4.5×10⁻⁶¹）**，**降低**于 **L3–L6**

## Cross-modal Behavior

- **Spatial（[[visium_spatial]]）**: 是“层”这一变量的唯一定义者；基因集层富集 OR/p 只在有层谱时可行[r1]。
- **遗传学（GWAS / de novo 变异 / 遗传力）**: 与层富集**独立**的外部证据轴；本页全部疾病关联均由此类基因集给出，不依赖病例样本[r1]。
- **死后 bulk / 亚区差异表达**: 给出**层方向性**的第二条证据；其与风险富集的**反向**是本页最关键的张力（见 pitfalls）[r1]。
- **snRNA-seq（细胞类型层）**: 层富集基因可经 [[snrna_spatial_registration_enrichment_model]] 映射到核簇；NDD 基因集的富集**不限于皮层层向信号**（论文报告其在神经祖细胞及部分外周组织中亦有富集），提示 L2/L5 的层向富集只是 ASD/NDD 风险几何的**一部分**[r1]。

## Specificity & Pitfalls

- **风险基因层富集 ≠ 疾病病理位置**：风险基因在 L2/L5 富集，但 SCZD 死后 DEG 在 L1–L3 升高、L4–L6 降低 —— 两者**方向相反**。把“风险基因在哪层”直接读成“病变在哪层”会得出错误结论[r1]。
- **L2 与 L5 的双热点不可合并**：ASD-dominant-trait 偏偏向 L5（OR=4.9），NDD 偏偏向 L2（OR=4.5）；不同基因集谱系（trait 谱 vs 发育迟滞谱）在**不同层**富集，提示 ASD 遗传结构本身有**层向异质性**[r1]。
- **基因集重叠造成的非独立性**：SFARI、Satterstrom de novo、ASD-dominant-trait、NDD 四套集合彼此大量重叠；它们的层富集不构成四条独立证据，且不同来源/版本的基因清单会改变 OR 估计[r1]。
- **富集分析的功效与基因长度偏置**：OR/p 依赖基因集大小与层 DEG 数（WM 9,124 vs L3 183），因此 L3 的低富集可能只是**统计功效不足**[r1]。
- **ASD 死后 DEG 的 WM/L1 升高不可读成“L1 是 ASD 病理层”**：WM 与 L1 是细胞密度最低/胶质组成最特殊的区室，DEG 方向受**组成差异**强烈影响[r1]。
- **仅 neurotypical 参照、仅 BA46**：层谱基线来自 3 名神经正常供体的 DLPFC；跨脑区（如 BA10、ACC）的外推未经验证[r1]。
- **突触风险基因的亚细胞位置**：`SYNGAP1`/`GRIN2B`/`SCN2A` 等富集于 L2 的突触基因在**神经纤维网区室**也高度富集，提示核图谱对这类风险的采样缺损，见 [[neuropil_synaptic_compartment_risk]]、[[visium_neuropil_spot_synaptic_enrichment]]。

## References

- [r1] Maynard, K. R., Collado-Torres, L., Weber, L. M., Uytingco, C., Barry, B. K., Williams, S. R., ... & Jaffe, A. E. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. Nature Neuroscience, 24(3), 425-436. 10.1038/s41593-020-00787-0 | year: 2021 | if: 21.2 | weight: 18.7

## Notes

- **所属上下文**：[[maynard2021_dlpfc_visium_spatial_libd]]。
- **方法学**：[[cortical_gene_set_layer_enrichment_approach]]；层谱：[[layer_enrichment_de_linear_mixed_model]]；资源共享：[[spatial_libd_annotated_reference]]。
- **层向细胞身份**：[[dlpfc_laminar_excitatory_layer_gradient]]（L2 与 L5 对应的上/深颗粒层兴奋性神经元）。
- **待补**：SCZD 遗传力富集的 **LD-score / 分层遗传力** 定量细节与 BPD 教育程度的交叉富集未在本页展开。