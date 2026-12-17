---
id: cop_lineage_arrest_myelination_absence_human_fetal
type: feature
feature_kind: program
title: COP Lineage Arrest / Absence of Mature Oligodendrocytes in 5.5–14 p.c.w. Human Brain
aliases: [COP arrest, no mature oligodendrocytes first trimester, pre-myelination arrest, ENPP6 MAG COP arrest]
modalities: [rna]
key_cells: [cop_committed_oligodendrocyte_precursor_human, opc_regional_patterning_human_fetal]
---

# COP Lineage Arrest / Absence of Mature Oligodendrocytes (5.5–14 p.c.w.)

> 人类妊娠后 5.5–14 周（p.c.w.）脑内，`ENPP6+`、`MAG+` 的 **COP（committed oligodendrocyte precursor）会持续累积，但不再向髓鞘化的成熟少突胶质细胞推进**——该窗口内**未见成熟少突胶质细胞**，形成一段**谱系停滞（lineage arrest）**；COP 可能承担**非髓鞘化**功能[r1]。

## Composition / Mapping

- **停滞的空档**：`ENPP6+`/`MAG+` COPs 出现并累积，但**无成熟（髓鞘化）少突胶质细胞**被检出[r1]。
- **时空特征**：COP **后脑占优**，自 **6 p.c.w.** 起被检出；停滞状态延续至 **14 p.c.w.**[r1]。
- **上游来源**：OPC（`PDGFRA+ OLIG1+`，8 簇 / 6,190 细胞）→ pre-OPC（簇 #510，`EGFR+ DLL3+`）位于 COP 上游（见 [[opc_regional_patterning_human_fetal]]）[r1]。
- **人–鼠差异**：人特异 `BMPER`（**BMP 拮抗剂**，被推测可能**调节分化速率**）；鼠特异 `Cbln2`[r1]。
- **保守项**：`PDGFRA`、`ENPP6`、`MAG`、`BMP4` 在人–鼠间保守；人–鼠 DEG 共享 67/211（32%）[r1]。
- **非髓鞘化功能的候选解释**：COP 在此窗口可能执行与髓鞘无关的功能，而非「等待髓鞘化」的静息态[r1]。

## Cross-modal Behavior

- **RNA (`scRNA-seq`)**：判定依赖 `ENPP6`/`MAG` 转录本检出；**`MAG` 属低至中等丰度基因，dropout 高**，因此「MATURE ZERO」需按检出率而非单细胞阴性判定[r1]。
- **Spatial (`EEL FISH`/Visium)**：COP 的空间域映射与后脑占优一致（见 [[eel_fish_spatial]]）；空间层不能自行给出「成熟 vs 未成熟」的蛋白判据[r1]。
- **无蛋白/超微结构证据**：Braun 2023 未提供 MBP/PLP1 蛋白共染或电镜髓鞘证据，「无成熟少突胶质细胞」是**转录组层面的阴性观察**[r1]。

## Specificity & Pitfalls

- **阴性观察非否证**：5.5–14 p.c.w. 是**极早窗口**（人髓鞘化主要在孕晚期起始）；本页的「缺失」是**观察窗限制**，不得外推为「人类不发生或少发生髓鞘化」[r1]。
- **`MAG+` ≠ 成熟少突胶质细胞**：`MAG` 在 COP 阶段已可阳性；用 `MAG` 单项阳性判「成熟」会把 COP 误升级。须联合 `ENPP6+` 与缺失的成熟标记（如 `MBP`/`PLP1`/`MOG`）[r1]。
- **采样不均匀 + 13–14 p.c.w. 覆盖不全**：晚期阴性更可能来自覆盖不足；「停滞至 14 p.c.w.」的端点置信度低[r1]。
- **`BMPER` 的机制是假设**：BMP 拮抗 → 调控分化速率仅是推测，**未做功能验证**；不得把 `BMPER` 当作「停滞的原因」写入因果陈述[r1]。
- **跨物种不得搬运**：鼠 `Cbln2` 与 人 `BMPER` 为**物种特异**基因；不得以鼠的时间表（如 E15 已出现 MOL）否证本页的人观测[r1]。
- **与 COP 身份页的粒度差异**：本页为**程序/时间学**特征，[[cop_committed_oligodendrocyte_precursor_human]] 为**身份页**（门控、鉴别）；不要把「停滞」写进身份页的 core_signature 门控[r1]。
- **与 [`oligodendrocyte`] 的语义冲突**：成人/小鼠图谱中的 `COP → NFOL → MOL` 四段离散谱系在此**只有前两段**；跨年龄/跨物种比较必须先声明窗口[r1]。

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- 本页与 [[radial_glia_to_glioblast_switch_timing_cascade]] 呼应：COP 的 6 p.c.w. 出芽与后脑先行的切换级联同步[r1]。
- 若后续有孕中期/晚期数据，应在此页补上「停滞解除」的时间点与解除机制候选[r1]。