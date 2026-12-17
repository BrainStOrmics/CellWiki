---
id: radial_glia_late_early_human_fetal_program
type: feature
feature_kind: program
title: Late-vs-Early Radial Glia / Glioblast Program (728 DEGs; TNC / HOPX / FAM107A)
aliases: [late radial glia program, early radial glia program, late RG glioblast DEGs, HOPX FAM107A TNC program]
modalities: [rna]
key_cells: [radial_glia_neurogenic, pre_astrocyte_human_fetal]
---

# Late-vs-Early Radial Glia / Glioblast Program

> 人类妊娠后 5–14 周（p.c.w.）脑内，**晚期 vs 早期** radial glia / glioblast 之间的差异程序由 **728 个 DEG** 构成：晚期富集 `TNC`、`HOPX`、`FAM107A` 及 ECM / 黏着斑 / 轴突导向通路，并在**小鼠–人间保守**[r1]。

## Composition / Mapping

- **DEG 规模**：728 个基因（radial glia + glioblast 的早晚对比）[r1]。
- **晚期（late）marker**：`TNC`、`HOPX`、`FAM107A`；功能富集指向 **ECM、focal adhesion（黏着斑）、axon guidance（轴突导向）**[r1]。
- **兴奋谱系独立的时间程序（相邻证据）**：晚期 = `FABP7`、`POU3F2`、`HTRA1`；早期 = `GADD45B`、`TTR`、`DDIT4`、`LEF1`；`POU3F2`/`POU3F3` 促进 `SATB2+` 上层神经元[r1]。
- **区域特异的时序 marker**：`HOPX` 标记晚期 RG/IPC；`NHLH2` 标记早期 neuroblast[r1]。
- **保守性**：该时间程序在**小鼠与人间保守**[r1]。

## Cross-modal Behavior

- **RNA (`scRNA-seq`)**：本程序的所有证据均来自 scRNA-seq 差异表达；`HOPX`/`FAM107A`/`TNC` 为低至中等丰度转录本，需注意 10x 3' 捕获效率[r1]。
- **无蛋白/染色质层**：Braun 2023 未提供 HOPX/FAM107A 的蛋白定量或 scATAC 读出[r1]。
- **Spatial (`EEL FISH`)**：本程序未作为独立空间定量项呈现；空间验证以簇→解剖域映射为主（见 [[eel_fish_spatial]]）[r1]。

## Specificity & Pitfalls

- **「basal radial glia」marker 的重新解读（核心坑点）**：`HOPX`、`FAM107A`、`TNC` 常被用作**基底 radial glia（bRG）**的判别 marker；Braun 2023 主张这些基因属于**更宽泛的晚期 RG/glioblast 程序**，而非一种独立的 bRG 细胞类型[r1]。→ 在人类胎儿脑数据中**不得**仅凭 `HOPX+ FAM107A+ TNC+` 判定一个细胞的 bRG 身份；须结合是否 post-mitotic、`TNC+ BCAN+` 的 glioblast 门控与区域信息。
- **与 glioblast 门控重叠**：`TNC+ BCAN+` 是 [[pre_astrocyte_human_fetal]]/纯 glioblast 的门控；`TNC` 在此同时作为晚期 RG marker。**同一基因在两套口径下语义不同**，反向误判（把晚期 RG 读成 glioblast）常见[r1]。
- **时间 vs 区域**：本程序是**同一区域内的早晚对比**；跨区域比较需先按 region-matched 分组（见 [[regional_glial_identity_retention_human_fetal]]），否则区域差异会冒充时间程序[r1]。
- **与切换级联的关系**：[[radial_glia_to_glioblast_switch_timing_cascade]] 描述**跨区域的切换时刻平移**（后脑 ~7.5 → 前脑 ~10.5 p.c.w.），本页描述**早↔晚的基因程序**；两者不可互替[r1]。
- **`radial glia`→`glioblast` 边界为任意切分**（作者自陈）：因此「晚期 RG」与「glioblast」之间的 DEG 归属带有切分人为性[r1]。

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- 本页属「多基因 program」类 feature，不适用于单基因 marker 判定[r1]。
- 若后续研究给出 bRG 定义的蛋白/超微结构证据，应在本页回到「program vs cell_type」的争议处更新[r1]。