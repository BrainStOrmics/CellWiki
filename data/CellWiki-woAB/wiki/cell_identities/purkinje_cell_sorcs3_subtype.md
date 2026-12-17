---
id: purkinje_cell_sorcs3_subtype
type: cell_identity
granularity: cell_state
title: Cerebellar Purkinje Cell Subtypes (Purk1 GAD1+SORCS3+ vs Purk2 GAD1+SORCS3−)
aliases: [Purk1, Purk2, SORCS3+ Purkinje, SORCS3- Purkinje, SORCS3-resolved Purkinje axis]
cl_id: CL:0000121
parent: purkinje_cell
confused_with: [purkinje_cell, cortical_interneuron_pvalb_ca8, cortical_interneuron_sst_calb1]
core_signature:
  rna:
    pos: [GAD1, SORCS3]
    neg: [SLC17A7, GRM4]
---

# Cerebellar Purkinje Cell Subtypes (Purk1 / Purk2)

> 成人人小脑 Purkinje 的 **SORCS3 二分轴**：`Purk1 = GAD1+ SORCS3+` 与 `Purk2 = GAD1+ SORCS3−/low`。本页是 [[purkinje_cell]] 的**人源亚状态子页**（`parent = purkinje_cell`），只记录该数据集特有的亚型判别轴与验证，不重复 Purkinje 的经典标记（`Pcp2/Calb1/Itpr1`）。

## Contexts

### Homo sapiens · Cerebellum (normal, post-mortem lateral hemisphere; snDrop-seq + scTHS-seq)
- **RNA** (`snDrop-seq` 核转录组)[r1]: +GAD1[r1], -SLC17A7[r1], -GRM4[r1]（GABA 能；`GAD1`/`GAD2` 共表达是 Purkinje 的通用锚点）
- **亚型判别轴（本文）**[r1]:
  - **Purk1**: +GAD1[r1], +SORCS3[r1]
  - **Purk2**: +GAD1[r1], lo/负 SORCS3[r1]
- **原位验证**：**GAD1 / SORCS3 多重荧光 RNAscope** 在小脑切片中分离出两个 Purkinje 群体，并报告了两者的**量化比例**[r1] —— 这是本文对 Purkinje 亚型最重要的正交验证（非仅聚类）
- **Chromatin** (`scTHS-seq`)[r1]: 可接近性单独分辨率弱于 snDrop-seq；亚型细化需借表达侧引导的梯度提升模型（见 [[snrna_scatac_gbm_crossmodality_mapping]]）
- **区域**：取材为**小脑外侧半球**（lateral cerebellar hemisphere），非蚓部；叶/条带（zebrin）分区未在本文解析[r1]

### Homo sapiens · Cerebellum (comparison note)
- 经典 Purkinje 门控（`PCP2 / CALB1 / ITPR1 / GRID2 / CBLN1`）在 [[purkinje_cell]] 页以**小鼠**证据立页；本文（人）以 `GAD1` 为泛抑制性锚点、以 `SORCS3` 为亚型轴，**未**在本数据集报告上述经典面板的亚型分辨力[r1]

## Distinguishing

- **Purk1 vs Purk2**：唯一判别轴是 `SORCS3`（`+` vs `lo/负`），二者同为 `GAD1+`[r1]。在核数据浅覆盖下（中位 928 UMI / 719 基因），`-SORCS3` 必须**在簇级**判定；单核阴性不足以定 Purk2[r1]。
- **vs [[purkinje_cell]]（经典 Purkinje）**：本页不重新定义 Purkinje 身份，只加一条人源亚型轴；经典面板与本轴**不互斥**，但本文未给出二者对应关系，**禁止**把 `SORCS3+` 直接等同于任何既有的 zebrin/aldolase-C 条带分区[r1]。
- **vs 小脑其他抑制性神经元**：颗粒层/分子层中间神经元同为 `GAD1+`，但缺乏 Purkinje 的大胞体与 `PCP2/CALB1/ITPR1` 程序（见 [[purkinje_cell]]）；本文未对这些中间神经元单独建亚型页[r1]。
- **vs 皮层抑制性亚型**（如 [[cortical_interneuron_pvalb_ca8]]、[[cortical_interneuron_sst_calb1]]）：同用 `GAD1+` 泛抑制性框架，但**脑区完全不同**（小脑 vs 新皮层 BA17/BA6/9/10）；跨区不得只凭 `GAD1` 合并[r1]。

## Annotation Pitfalls

- **不可回填到小鼠**：`SORCS3` 轴是**成人人小脑**的结果；小鼠图谱（[[purkinje_cell]] 的 `[r2]`/`[r1]` 小鼠节）未做亚聚类，不能据此声称小鼠也存在 Purk1/Purk2。
- **不 zod 等同于 zebrin 条带**：本文未做 `Aldoc`(zebrin) / 条带分区，`SORCS3` 轴与经典小脑条带分区的对应关系**未知**，不得互换。
- **比例不可当体内丰度**：作者明确声明本图谱（核数据、Gran 超采样、浅覆盖）的**细胞类型比例不可靠**；RNAscope 报告的 Purk1/Purk2 比例是切片计量，与 snRNA 计数不可混用[r1]。
- **Purkinje 捕获极低**：Purkinje 胞体大，液滴/核捕获效率低（同 [[purkinje_cell]] 的欠采样 caveat）；簇内细胞数少时亚型划分的稳定性须谨慎，本文以 RNAscope 交叉确认正是对此的补强[r1]。
- **`GAD1` 不是亚型 marker**：它在 Purk1 与 Purk2 中同阳；只写 `+GAD1` 等于没做亚型判别[r1]。

## References

- [r1] Lake, B. B., Chen, S., Sos, B. C., Fan, J., Kaeser, G. E., Yung, Y. C., ... & Zhang, K. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology, 36(1), 70-80. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1
- [r2] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **主图谱页**：[[adult_human_brain_integrative_sn_atlas_lake2018]]；谱系上游：[[purkinje_cell]]（`parent`）。
- **粒度选择**：本页设为 `granularity: cell_state`（而非并列 `cell_type`），因为它是 `purkinje_cell` 在**成人人小脑**中的亚状态划分，而非新立一个 Purkinje 细胞类型。
- **本体**：`cl_id = CL:0000121` 随 `parent` 借用以保持检索一致，不代表与 Purkinje 的身份差异。
- **同区域伙伴**：[[cerebellar_granule_cell]]（颗粒细胞，兴奋性输入）、[[bergmann_glia_cerebellar_astrocyte]]（Bergmann 样星形胶质，支持 Purkinje 突触；`GRIA1+` AMPA 程序）。
- **待补**：zebrin（Aldoc）条带分区与 `SORCS3` 轴的对应、蛋白层面（SORCS3 抗体 IHC）验证。