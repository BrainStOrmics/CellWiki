---
id: tumor_treg_exhausted_cd8_shared_gene_program
type: feature
feature_kind: program
title: Tumor Treg / Exhausted-CD8 Shared Gene Program — 22 of 82 Exhaustion Signature Genes Also High in Tumor Tregs (incl. CTLA4, TIGIT)
aliases: [Treg–Tex shared program, tumor Treg / exhausted CD8 shared genes, 22-gene Treg-Tex overlap, exhaustion-treg intersection program]
modalities: [rna]
key_cells: [cd4_t_treg_ctla4_tumor_enriched, cd8_t_exhausted_layn]
---

# Tumor Treg / Exhausted-CD8 Shared Gene Program

> HCC 中**肿瘤 Treg（C8_CD4-CTLA4）与耗竭 CD8⁺（C4_CD8-LAYN）共用的一套转录程序**：82 基因 exhaustion signature 与 401 基因 tumor-Treg signature 在 **22 个基因**上相交，含 `CTLA4`、`TIGIT`、`LAYN`、`TNFRSF9`。该交汇是「两类抑制性 T 细胞收敛到同一功能模块」的**转录层**证据，也是**跨模态注释陷阱**（同一 marker 不能区分 CD4 Treg 与 CD8 Tex）。

## Composition / Mapping

- **两个母 signature 的口径**（同队列、同平台 Smart-Seq2）[r1]：
  - **Exhaustion signature：82 基因** —— 定义为 exhausted vs **non-exhausted TTC**（肿瘤富集 CD8⁺）差异基因；落在 C4_CD8-LAYN 侧[r1]
  - **Tumor-Treg signature：401 基因** —— limma moderated t，**adj. p<0.01、FC≥2**；落在 C8_CD4-CTLA4 侧[r1]
- **交集 = 22 基因**，含 **`CTLA4`、`TIGIT`、`LAYN`、`TNFRSF9`** [r1]
- **程序内的代表性成员与其独立页**：
  - `LAYN` → [[layn_layilin_immunosuppressive_axis_hcc]]（其中 LAYN 蛋白与 LAG-3 互斥，且过表达降低 CD8 IFNγ）[r1]
  - `CTLA4`、`TIGIT`、`TNFRSF9` 与各自细胞状态的核心门控重叠：[[cd4_t_treg_ctla4_tumor_enriched]]（`FOXP3, CTLA4, TNFRSF18/4, TIGIT, CCR8, LAYN`）、[[cd8_t_exhausted_layn]]（`CTLA4, PDCD1, HAVCR2, LAYN, ENTPD1, TIGIT, TNFRSF9, CXCL13`）[r1]
- **跨癌种 Treg signature 保守性（同一 401 基因集）**：与已发表 **melanoma / breast / colon / lung** Treg signature 重叠 **p<2e-85**；**31/33 个已知 shared genes 被恢复**；**146 个本数据集独有基因**（如 `RGS1`、`STAT3`、`PTPN22`）[r1]
- **不在交集中的方向**：`FOXP3` 属 tumor-Treg signature 而非 exhaustion signature——即共享程序的边界由共抑制受体/功能分子（`CTLA4`/`TIGIT`/`LAYN`/`TNFRSF9`）划定，而非由谱系主控 TF 划定[r1]

## Cross-modal Behavior

- **单模态（Smart-Seq2 转录组）**：本程序的两个 signature 及其 22 基因交集**全部来自转录本层**[r1]
- **无蛋白层交集验证**：本队列的蛋白确认仅覆盖 `LAYN`、`PD-1`、`LAG-3`、`Helios/FOXP3`；`CTLA4`/`TIGIT`/`TNFRSF9` 的蛋白共表达未被独立读出[r1]
- **跨队列可迁移性受平台限制**：401 基因 tumor-Treg signature 曾跨 4 个癌种 signature 比较（p<2e-85），但**与 droplet 平台的 10x 数据未做对齐**——plate-based Smart-Seq2 的 signature 不能直接套用于 10x 3′ 数据而不做检出率校正[r1]
- **`LAYN` 的蛋白–转录解耦（唯一有蛋白证据的成员）**：静息 PBMC 上 `LAYN` 蛋白阴性，TCR 刺激 2 天后 Treg 与 CD8⁺ 上 >30% 阳性，常规 CD4⁺ 极低 → 程序中的部分基因是**活化诱导**而非**谱系固有**[r1]

## Specificity & Pitfalls

- **共享 ≠ 同身份（首要陷阱）**：`CTLA4`/`TIGIT`/`TNFRSF9`/`LAYN` 高表达**不能**区分 CD4 Treg 与 CD8 Tex。任何以这组基因为唯一门控的注释都会把 [[cd8_t_exhausted_layn]] 与 [[cd4_t_treg_ctla4_tumor_enriched]] 混为一簇；必须叠加 `+CD4/+FOXP3` vs `+CD8A/+CD8B/+ENTPD1/+CXCL13`[r1]
- **「22 / 82」是比例陈述，不是功能等价**：22 个基因落入 82 基因 exhaustion signature，但**方向一致性、效应量、是否被同一 TF 驱动均未报告**；不得写成「Treg 与 Tex 的耗竭程序相同」[r1]
- **两 signature 的比较基准不同**：exhaustion signature 的比较对象是 **non-exhausted TTC**（同一 CD8 谱系内），tumor-Treg signature 的比较对象是**非同义对照的其余 CD4**（limma, adj p<0.01, FC≥2）——两套统计的标准不同，交集大小部分反映阈值选取[r1]
- **Treg 为事后数字定义**：`CD3⁺CD4⁺CD25ʰⁱ` 分选（top 4%）**不纯**，C7 与 C8 的划分依赖 signature 本身 → 交集基因存在**循环论证**风险（signature 定义簇、簇再定义 signature）[r1]
- **`CTLA4`/`TIGIT` 的区分力弱**：二者在 Treg 与 Tex 中同为高表达，且在其他队列（如结直肠 [[cd4_t_cxcl13_th1_tfh_mixed]] 的 `CXCL13⁺ CD4`）中也可共表达 —— 不可当作「Treg-exclusive」标记[r1]
- **跨癌种 p 值不代表本队列内效应量**：`p<2e-85` 是 signature–signature **重叠检验**的结果（依赖 signature 长度），不是对 22 基因交集功能的检验[r1]
- **`CCR8` 不属预后证据链**：虽在 tumor-Treg signature 中，但 **CCR8 在 HCC 中不具预后价值**（与 [[layn_layilin_immunosuppressive_axis_hcc]] 对照）[r1]
- **细胞周期亚簇被剔除**：C4/C8/C10 的 cell-cycle 亚簇（62 细胞）已排除于 DEG 分析 → 增殖相关基因在 signature 中结构性缺失[r1]
- **`RGS1`/`STAT3`/`PTPN22` 为数据集独有**：这 146 个基因是相对既往 4 个癌种 Treg signature 的**新增项**，须在独立队列复现后才可作为通用 tumor-Treg 门控[r1]

## References

- [r1] Zheng, C., Zheng, L., Yoo, J.-K., Guo, H., Zhang, Y., Guo, X., ... & Zhang, Z. (2017). Landscape of infiltrating T cells in liver cancer revealed by single-cell sequencing. Cell, 169(7), 1342-1356. 10.1016/j.cell.2017.05.035 | year: 2017 | if: 45.5 | weight: 41

## Notes

- 语境页：[[hcc_infiltrating_t_cell_smartseq2_zheng2017]]；域基因页：[[layn_layilin_immunosuppressive_axis_hcc]]。
- 边界提醒：本页只承载**共享程序**本身；`CTLA4`/`TIGIT`/`TNFRSF9` 的一般性 Treg 与 Tex 门控分别见 [[cd4_t_treg_ctla4_tumor_enriched]] 与 [[cd8_t_exhausted_layn]]。
- 同队列的另一共享维度是 **TCR**（TCR sharing），与**基因程序共享**互相独立——两者不可互证（低 TCR 共享仍可有高程序共享）[r1]。