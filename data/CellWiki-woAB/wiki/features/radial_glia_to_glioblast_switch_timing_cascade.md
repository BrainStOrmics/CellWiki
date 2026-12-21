---
id: radial_glia_to_glioblast_switch_timing_cascade
type: feature
feature_kind: program
title: Radial-Glia→Glioblast Switch Timing Cascade (hindbrain ~7.5 → midbrain ~9.5 → forebrain ~10.5 p.c.w.)
aliases: [RG-to-glioblast switch, gliogenic switch timing, caudal-to-rostral gliogenesis wave, glioblast emergence cascade]
modalities: [rna]
key_cells: [radial_glia_neurogenic, pre_astrocyte_human_fetal, cop_committed_oligodendrocyte_precursor_human, opc_regional_patterning_human_fetal]
---

# Radial-Glia→Glioblast Switch Timing Cascade

> 人类妊娠后 5–14 周（p.c.w.）脑内，radial glia 向 glioblast 的切换沿**尾→吻（caudal-to-rostral）**方向顺序发生：**后脑 ~7.5 p.c.w. → 中脑 ~9.5 p.c.w. → 前脑 ~10.5 p.c.w.** [r1]。这是一个**时间程序（program）**而非细胞身份，用于解释胶质发生的区域时序。

## Composition / Mapping

- **切换的分子标志**：纯 glioblast 定义为 `TNC+ BCAN+`、**post-mitotic**、44 个簇，最早于 **6 p.c.w.** 被检出[r1]。
- **因果顺序（glioblast 先行）**：[[pre_astrocyte_human_fetal]]（`AQP4+ GJA1+`，占 glioblast 约一半，间脑/中脑/后脑）与 pre-OPC（簇 #510，`EGFR+ DLL3+`）**仅在 glioblast 之后出现**——即 glioblast 是 pre-astrocyte/pre-OPC 的**前置态**，而非并列分支[r1]。
- **区域切换时间（同一切换的后脑→前脑平移）**：后脑 ~7.5 / 中脑 ~9.5 / 前脑 ~10.5 p.c.w.[r1]。
- **OPC 出芽的平行波**：[[opc_regional_patterning_human_fetal]] 后脑从 **~6 p.c.w.** 起出现，中脑/前脑约 **~8 p.c.w.**[r1]。
- **COP 的时空匹配**：[[cop_committed_oligodendrocyte_precursor_human]]（`ENPP6+ MAG+`）后脑占优，亦自 6 p.c.w. 起[r1]。

## Cross-modal Behavior

- **RNA (`scRNA-seq`)**：本特征为**跨簇的时间学推断**，由各 p.c.w. 样本的分组比例与簇出现顺序得出，非单细胞的基因签名[r1]。
- **Spatial (`EEL FISH` / Visium)**：矢状切片上 glioblast 解剖域的**尾侧先成熟**，把「时间先后」锚定到确切的解剖位置（见 [[eel_fish_spatial]]）[r1]。
- **不做蛋白/染色质验证**：Braun 2023 未在本特征上给出蛋白层或 scATAC 证据[r1]。

## Specificity & Pitfalls

- **组分「随年龄」的变化方向（context 层面的 Delta）**：随孕周**上升**——neuronal IPC、immune、oligodendrocyte、vascular；**下降**——radial glia；neurons/neuroblasts 大致恒定[r1]。这些是全组织组分变化，**不可**当作单细胞状态判据。
- **`radial glia`→`glioblast` 边界本为任意切分**：作者自陈该二分边界为人为设定，因此「切换时间」是一个**连续的时序估计**，不是离散的谱系开关；跨页比较（尤其与小鼠 E15/Cell 分子分型比对）时不得当作同义定义[r1]。
- **不均匀时间采样**：各 p.c.w. 样本数不等、13–14 p.c.w. 覆盖不全，切换时刻的置信区间宽；不要把 ~7.5/~9.5/~10.5 当作精确的点值[r1]。
- **区域 vs 时间混淆**：glioblast 的异质性**由区域而非时间主导**（见 [[regional_glial_identity_retention_human_fetal]]）；因此「后脑更早」不能与「后脑型胶质」混为一谈。
- **与 late-vs-early RG 程序区分**：[[radial_glia_late_early_human_fetal_program]]（728 DEGs，`TNC/HOPX/FAM107A`）描述的是**同一时期内的早晚梯度**，本页描述的是**跨区域的时间平移**；两者相关但不可互替[r1]。

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- 本页是时间学/程序类 feature，建议在 [[braun2023_first_trimester_human_brain_atlas]] 的 `Temporal Dynamics` 小节中作为索引被引用[r1]。
- 与小鼠胶质发生（E11–E18）的跨物种时序对齐未在原文中给出，跨物种迁移需谨慎[r1]。