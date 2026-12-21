---
id: immature_oligodendrocyte_ioli
type: cell_identity
granularity: cell_state
title: Immature Oligodendrocyte (iOli; intermediate remyelination state, TCF4-Wnt-active)
aliases: [iOli, Immature oligodendrocyte, iOL, TCF4-high immature oligodendrocyte]
cl_id: CL:0002453
parent: oligodendrocyte
confused_with: [oligodendrocyte, cerebellar_opc_oraov1_lrp6, astrocyte]
core_signature:
  rna:
    pos: [GRIN2A, GRIN2B, TCF4]
    neg: [PLP1, MOG, AQP4]
---

# Immature Oligodendrocyte (iOli)

> 成人人视觉皮层的**再髓鞘化中间态**：位于 OPC → 成熟 Oli（mOli）之间的分化中间点，由扩散映射（Destiny）伪时序定序，**签名独立于实验批次**。核心特征有二：① **NMDA 受体程序（`GRIN2A`/`GRIN2B`）仅在此阶段富集**；② 染色质可接近性在 OPC 与 iOli 之间**近乎互斥**，TF 活性从 `SOX9`（OPC）切换到 `TCF4`（iOli，Wnt/β-catenin 链接）。

## Contexts

### Homo sapiens · Visual cortex (normal, post-mortem BA17; snDrop-seq + scTHS-seq)
- **RNA** (`snDrop-seq` 核转录组)[r1]: +GRIN2A[r1], +GRIN2B[r1], +TCF4[r1], -PLP1[r1], -MOG[r1]
- **伪时序定位**：扩散映射（Destiny）把 `OPC → iOli → mOli` 排成一条轨迹，iOli 为**中间点**；其签名**与实验批次无关**[r1]
- **谷氨酸受体程序**：AMPA/kainate 家族基因在 OPC 与 iOli 中富集；**NMDA 受体基因 `GRIN2A`、`GRIN2B` 仅在 iOli 富集** —— 支持「人白质中神经元活动→胶质轴突信号以**氨基酸/谷氨酸**而非 GABA 为媒介」的模型[r1]
- **六阶段 ontogeny（本文）**[r1]: (I) neurogenesis → (II) glutamate receptor activity → (III) synaptic transmission → (IV) ion channel activity → (V) membrane assembly → (VI) axon ensheathment
- **Chromatin** (`scTHS-seq`, TF 活性)[r1]: **OPC 与 iOli 的可接近位点近乎互斥**；OPC 位点 = `SOX9` TF 活性，iOli 位点 = `TCF4` TF 活性（Wnt/β-catenin 链接）
- **微环境关系（本文模型）**[r1]: CNS 髓鞘/再髓鞘化依赖**神经元活动与轴突-OPC 突触信号**；人类成年白质仍存在该可塑性轴
- **与小鼠差别的自陈**：本文**未**在成人人寡突胶质中回收小鼠式的「幼态状态」亚聚类，而 iOli 是人侧以**连续伪时序状态**（非离散类型）呈现的对应物[r1]

### Homo sapiens · Cerebellum (comparison; same dataset)
- 小脑取材侧：成熟少突胶质**多数并非小脑局部来源**（仅少数来自局部祖细胞）；小脑 OPC 为另一区域型（见 [[cerebellar_opc_oraov1_lrp6]]）[r1]
- 本页的 iOli 轨迹证据来自**视觉皮层**侧；小脑侧是否含同一 iOli 状态，本文**未单列**[r1]

## Distinguishing

- **vs [[oligodendrocyte]]（mOli）**：mOli 为 `PLP1/MBP/MOG+` 成熟髓鞘程序；iOli 尚未进入髓鞘装配终末（`-PLP1/-MOG` 的门控方向）且以 `GRIN2A/GRIN2B` + `TCF4` 为特征[r1]。
- **vs [[cerebellar_opc_oraov1_lrp6]]（OPC 侧）**：OPC 侧为 `PDGFRA/CSPG4/SOX6/VCAN`（+ `ITPR2/NEU4` 承诺前体标志）与 `SOX9` TF 活性；iOli 为 `TCF4` TF 活性 —— **两态可接近位点近乎互斥**，这是本文给出的最硬区分[r1]。
- **vs [[astrocyte]]**：无 `AQP4/GFAP/SLC1A3` 程序[r1]。
- **vs 小鼠「幼态寡突胶质状态」**：本文未在成人人数据中复现小鼠式 sub-clustering[r1]；小鼠图谱把谱系离散地刻为 `OPC → COP → NFOL → MOL`，且每一段为**全脑通用单一类型**、并声明无新 MOL 亚型[r2]。切勿把小鼠 `NFOL`/`COP` 簇名直接搬作 iOli 的同义词[r1,r2]（见 `contradictions.md` 条目 13）。

## Annotation Pitfalls

- **iOli 是状态、不是类型**：本文以伪时序（diffusion map）刻画，无离散边界；把 iOli 当作独立 `cell_type` 会与「成人人脑无幼态亚簇」的观测冲突。本页因此设 `granularity: cell_state`，并挂 `parent: oligodendrocyte`[r1]。
- **`GRIN2A/GRIN2B` 不等于功能性 NMDA 通道**：证据为核转录本富集，**无**电生理或蛋白层验证；不得写成「iOli 具备功能性 NMDA 受体」[r1]。
- **伪时序 ≠ 谱系追踪 / RNA velocity**：Destiny 扩散映射是基于转录邻近的排序，非遗传谱系追踪[r1]。
- **低深度核数据**：snDrop-seq 中位 928 UMI / 719 基因/核；`GRIN2A/GRIN2B` 表达量低，单核阴性不足以排除 iOli（须簇级判读）[r1]。
- **比例不可定量**：作者自陈本图谱的**细胞类型比例不可靠**（核数据偏向长基因、神经元过度代表）；「iOli 占比」不可作体内定量引用[r1]。
- **`TCF4` 语境冲突提醒**：`TCF4` 亦见于其他谱系/状态（如皮层中间神经元发育相关讨论），在小脑与皮层注释中须结合 `SOX9` 互斥性与位点互斥性一并读，不得单基因定性[r1]。
- **批次独立性只对 iOli 签名成立**：作者声明 iOli 签名不依赖批次；这不代表其它亚型也批次稳健[r1]。

## References

- [r1] Lake, B. B., Chen, S., Sos, B. C., Fan, J., Kaeser, G. E., Yung, Y. C., ... & Zhang, K. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology, 36(1), 70-80. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1
- [r2] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **主图谱页**：[[adult_human_brain_integrative_sn_atlas_lake2018]]；谱系上游：[[oligodendrocyte]]（`parent`）。
- **本体**：`cl_id = CL:0002453`（immature oligodendrocyte）仅作层级锚定；本文的 iOli 是**成人再髓鞘化中间态**，不等同于发育期未成熟寡突胶质。
- **程序页**：[[adult_human_remyelination_glutamate_ontogeny]]（六阶段 ontogeny + `SOX9→TCF4` 调控码 + AMPA/kainate vs NMDA 分工）。
- **跨模态方法依赖**：把转录亚型映射到表观亚型需配对梯度提升模型（见 [[snrna_scatac_gbm_crossmodality_mapping]]）；scTHS-seq 单独解析亚型的能力弱于 snDrop-seq。
- **待补**：iOli 的蛋白层验证（GRIN2A/GRIN2B、TCF4 IHC）；轴突-OPC 突触的人体验证；小脑侧是否存在同型 iOli。