---
id: g1_to_s_ipc_fate_decision_umi_and_72_gene_program
type: feature
feature_kind: program
title: Late-G1/Early-S IPC Fate Decision — UMI Content + 72 Differentiation-Associated Genes
aliases: [IPC fate decision, 72-gene differentiation program, late-G1 early-S transition IPC, UMI-based IPC bifurcation]
modalities: [rna]
key_cells: [neuronal_ipc_human_developing, radial_glia_neurogenic, neuroblast_nhlh1_human_developing]
---

# Late-G1 / Early-S IPC Fate Decision: UMI Content + 72-Gene Program

> 人类发育脑 neuronal IPC 在**晚 G1 / 早 S 期**发生命运决定：由**细胞总 UMI 含量**（neuron-like IPC 在整个细胞周期各期均更高）叠加 **72 个分化相关基因**（`INA`、`STMN2`、`SNAP25`、`BCL11B`）把 IPC 分为**neuron-like** 与 **radial-glia-like** 两支，同时伴随 `SOX2` 丢失[r1]。

## Composition / Mapping

- **两支 IPC**：radial-glia-like（`SOX2+`）vs neuron-like（`BCL11B+`、`NEUROD6+`、`INA+`）；两者共享 EOMES/NHLH1/NEUROD4 评分、以 **S 期为主**[r1]。
- **72 基因分化程序**：`INA`、`STMN2`、`SNAP25`、`BCL11B` 等；其 72 基因集合是在 IPC 内区分神经向分化状态的核心特征[r1]。
- **总 UMI 差异**：neuron-like IPC **在整个细胞周期（含各期）总 UMI 更高**——UMI 含量本身即可作为区分轴，与 72 基因程序并列[r1]。
- **`SOX2` 丢失**：分化过渡伴 `SOX2` 表达下降，是把 neuron-like IPC 与 radial-glia-like IPC 分开的第二个分子轴[r1]。
- **过渡时刻**：分化过渡发生在 **M 期之后不久**[r1]。

## Cross-modal Behavior

- **RNA (`scRNA-seq`)**：本特征为纯转录组读出；UMI 含量对**测序深度/批次敏感**，跨样本比较须先做深度标准化[r1]。
- **DeepCycle 解析的有丝分裂**：用 DeepCycle 细化细胞周期后可见有丝分裂点上有**UMI 的急剧下降**——因此「UMI 更高」的判读必须限制在同一时相内，不能跨时相直接比较[r1]。
- **无蛋白/染色质/空间证据**：Braun 2023 未在本特征上提供蛋白层（如 BCL11B 抗体）或空间定位记录[r1]。

## Specificity & Pitfalls

- **UMI 含量不是纯粹的生物学信号（首要坑点）**：低质量细胞/低深度细胞天然 UMI 更低，若不先做 QC 与深度归一，会被系统性误判为 radial-glia-like IPC。**任何跨样本 UMI 判读必须先做细胞周期分箱 + 测序深度归一**[r1]。
- **不要用 UMI 跨时相排序**：M 期前后的 UMI 急剧下降会反转结论；只能在**同一 cell-cycle bin** 内比较[r1]。
- **非周期态 IPC 的语义**：**non-cycling IPC** 可能代表**直接的 radial glia → neuron 分化**路径，而非「未决定」的中间态；不得把它归入两支之一作为缺失数据[r1]。
- **与 S 期长短的关连**：IPCs 的 S 期比 radial glia 更长（同页 IPC cell-cycle loop 特征）；因此以细胞周期比例推断分化速度时需先校正 S 期长度差[r1]。
- **72 基因程序 ≠ 单一 marker**：任选其一（如 `INA`）都会与 [[immature_neuron_migrating_human_fetal]]（`INA+ DAB1+ VLDLR+ DSCAM+`）重叠，须以**组合程序**打分而非单基因门控[r1]。
- **与 GABAergic 谱系的差异**：ventral forebrain GABAergic 轨迹为 **NHLH1 阴性**，本节的 EOMES/NHLH1/NEUROD4 IPC 评分**不适用于** GE 谱系（见 [[forebrain_gabaergic_radial_glia_dlx2_human_fetal]]）[r1]。
- **`radial glia`→`glioblast` 二分边界本为任意切分**（作者自陈）：不要把 UMI/72 基因的二分解读为预先存在的离散谱系开关[r1]。

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- 本页与 [[neuronal_ipc_human_developing]] 互为参考：身份页给门控与鉴别，本页给**判读方法学**（UMI + 72 基因 + 周期解析）[r1]。
- 需注意与 [[radial_glia_late_early_human_fetal_program]] 的区分：后者是 RG/glioblast 的早晚程序（728 DEGs），本页是 **IPC 内部的分支决策**[r1]。