---
id: cerebellar_opc_oraov1_lrp6
type: cell_identity
granularity: cell_type
title: Cerebellar-Specific OPC (OPC_Cer; ORAOV1+ LRP6+ RCN2+)
aliases: [OPC_Cer, Cerebellar OPC, ORAOV1+ OPC]
cl_id: CL:0002086
parent: oligodendrocyte
confused_with: [immature_oligodendrocyte_ioli, oligodendrocyte, astrocyte]
core_signature:
  rna:
    pos: [ORAOV1, LRP6, RCN2]
    neg: [PLP1, MOG, AQP4]
---

# Cerebellar-Specific OPC (OPC_Cer)

> 成人人脑整合图谱中**小脑取材特异**的寡突胶质前体（`OPC_Cer`）：`ORAOV1+ LRP6+ RCN2+`，与皮层型（`LUZP2+ CASK+`）成对出现而非同一簇。本文另一个关键结构事实：**小脑的成熟少突胶质细胞大多并非来自小脑局部前体**（仅少数来自局部祖细胞），因此 OPC_Cer 与局部来源的少突胶质并非一一对应。

## Contexts

### Homo sapiens · Cerebellum (normal, post-mortem lateral hemisphere; snDrop-seq + scTHS-seq)
- **RNA** (`snDrop-seq` 核转录组)[r1]: +ORAOV1[r1], +LRP6[r1], +RCN2[r1]
- **区域二分**：本文的 OPC 存在**皮层-小脑成对结构** —— 广谱/皮层样 **`LUZP2+ CASK+`** vs 小脑特异 **`ORAOV1+ LRP6+ RCN2+`**[r1]；两类型共享 OPC 泛程序（`PDGFRA`、`CSPG4`、`SOX6`、`VCAN`；+ 承诺前体标志 `ITPR2`、`NEU4`）
- **Chromatin** (`scTHS-seq`)[r1]: 细胞数极少（本文 scTHS-seq 中 **OPC 505 核 vs 成熟 Oli 4,572 核**）—— 低核数使可接近性层面的 OPC 亚型解析受限
- **发育来源不对称（本文结论）**[r1]: 小脑少突胶质**多数不来源于小脑局部祖细胞**（少数来自局部祖细胞）；这是解释「小脑 OPC 与皮层 OPC 分子上不同」的候选机制之一，也是**跨区域不得直接套用 OPC 亚型**的正面理由
- **Spatial**：本文未对 OPC_Cer 做原位验证（RNAscope 用于皮层板层亚型与 Purkinje 轴）[r1]

### Homo sapiens · Cortex (comparison; same dataset)
- **皮层/广谱 OPC**：`LUZP2+ CASK+` 型[r1] —— 与本页构成**区域判别对**；标注时先按取材脑区，再取区域 marker，不可仅凭 `PDGFRA/CSPG4` 泛 OPC 门控判型[r1]

## Distinguishing

- **vs 皮层 OPC（`LUZP2+ CASK+`）**：唯一判别轴是**区域特异 marker**（`ORAOV1/LRP6/RCN2` vs `LUZP2/CASK`）[r1]；泛 OPC 程序（`PDGFRA/CSPG4/SOX6/VCAN`、`ITPR2/NEU4`）两者共有，**不具判别力**。
- **vs [[immature_oligodendrocyte_ioli]]**：iOli 是 OPC → mOli 的**中间状态**（`TCF4`/Wnt 活跃、`GRIN2A/GRIN2B` 富集），保留 `PDGFRA` 之外的分化程序；本页为前体身份（`-PLP1/-MOG`）[r1]。
- **vs [[oligodendrocyte]]（成熟）**：成熟 Oli 为 `PLP1/MBP/MOG+`；本页不表达髓鞘程序[r1]。
- **vs [[astrocyte]] / [[bergmann_glia_cerebellar_astrocyte]]**：无 `AQP4/GFAP/SLC1A3` 星形胶质程序[r1]。

## Annotation Pitfalls

- **OPC 数量太小**：scTHS-seq 中 OPC 仅 **505 核**（vs Oli 4,572 核）—— 表观组层面的 OPC 亚型不可轻信；且作者明确声明本图谱的**细胞类型比例不可靠**[r1]。
- **Gran 超采样压低稀有胶质**：小脑颗粒细胞极度超采样，OPC 的簇大小与占比受分母效应主导；不要把簇比例读作体内的前体丰度[r1]。
- **`LRP6` 的 Wnt 语境**：`LRP6` 是 Wnt/β-catenin 共受体；本文在 iOli 侧另以 `TCF4` TF 活性刻画 Wnt 链接程序（见 [[adult_human_remyelination_glutamate_ontogeny]]）。**不得**仅凭 `LRP6+` 在本页与 iOli 之间断言同一谱系状态。
- **来源不对称 ≠ 谱系无关**：文中「小脑 Oli 多数非小脑局部来源」是**发育来源结论**，不改变本页的 OPC 身份定义；也不可据此把 OPC_Cer 当作「外来污染」剔除[r1]。
- **核数据浅覆盖**：中位 928 UMI / 719 基因/核；单个核缺 `ORAOV1` 不足以排除 OPC_Cer，须簇级判读[r1]。
- **物种搬运禁忌**：小鼠全神经系统图谱（[r2]，`OPC` 为**单一全脑通用类型**）未报告与 `ORAOV1/LRP6/RCN2` 对应的小脑 OPC 亚型，反而强调 OPC 的区域身份沿谱系丢失；该轴目前是**成人人**证据，不得据 [r2] 的「单一 OPC」结论否证人侧区域二分，反之亦不可把人侧 `ORAOV1+` 亚型搬入小鼠[r1,r2]。

## References

- [r1] Lake, B. B., Chen, S., Sos, B. C., Fan, J., Kaeser, G. E., Yung, Y. C., ... & Zhang, K. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology, 36(1), 70-80. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1
- [r2] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **主图谱页**：[[adult_human_brain_integrative_sn_atlas_lake2018]]；谱系上游锚定：[[oligodendrocyte]]（`parent`，本文未单立 OPC 页，故按本文体例挂到少突胶质谱系锚点）。
- **本体**：`cl_id = CL:0002086` 借用「oligodendrocyte precursor cell」层级锚点；不代表与皮层 OPC 分子等价。
- **同区域伙伴**：[[purkinje_cell_sorcs3_subtype]]、[[cerebellar_granule_cell]]、[[bergmann_glia_cerebellar_astrocyte]]。
- **相关程序页**：[[adult_human_remyelination_glutamate_ontogeny]]（OPC → iOli → mOli 六阶段轨迹与 `SOX9→TCF4` 调控码，取材自皮层侧）。
- **待补**：小脑 OPC_Cer → 局部来源少突胶质的轨迹验证；`ORAOV1` 蛋白层验证；小脑 vs 皮层 OPC 的功能差异实验。