---
id: collecting_duct_ic_pc_interconversion_plasticity
type: feature
feature_kind: program
title: Collecting-Duct Plasticity — IC↔PC Interconversion (Aqp2Cre 9.2% double+, Atp6Cre→PCs; not proliferation-driven)
aliases: [IC-PC interconversion, collecting duct plasticity, IC to PC transdifferentiation, CD-Trans continuum]
modalities: [rna, genetic_lineage_tracing, pseudotime]
key_cells: [kidney_collecting_duct_transitional_cell, kidney_intercalated_cell_atp6v1b1, kidney_principal_cell_aqp2]
---

# Collecting-Duct Plasticity — IC↔PC Interconversion

> 集合管的**间插细胞（IC）与主细胞（PC）不是终末分化的对立类型**，而是同一连续谱的两端：簇 6–8 的伪时序把**过渡细胞**（`Aqp2+ Atp6v1b1+` 双阳性）置于两者之间，成人期 Cre 谱系追踪证明两端**可互转**，且这一转换**不由增殖驱动**[r1]。

## Composition / Mapping

- **伪时序（Monocle，簇 6–8）**：IC 与 PC 位于一条轨迹的两端，[[kidney_collecting_duct_transitional_cell]] 位于中间；A-IC vs B-IC、PC vs 连接小管区段在两端内部再分离[r1]。
- **过渡态身份**：簇 8 为 `Aqp2+ Atp6v1b1+` 双阳性，另带 `Syt7`、`Parm1`、`Sec23b`；在**全部 7 个批次**中均出现（非单批次伪影）；应激与细胞周期基因均低[r1]。
- **谱系追踪（Cre-mTmG，成人）**：
  - `Aqp2Cre`（PC 起点）→ 61.6% `AQP2+`、29.2% `ATP6V1B1+`、**9.2% 双阳性**[r1]。
  - `Atp6Cre`（IC 起点）→ 双阳性过渡细胞 **以及** `ATP6V1B1-` 的 PC，即 IC→PC 方向被直接捕获[r1]。

## Cross-modal Behavior

- **RNA**：连续谱与过渡态由转录组定义；但**方向性**（谁向谁）由 Cre 报告与伪时序共同支持，不是转录组单独给出[r1]。
- **增殖排除**：集合管各簇**无细胞周期基因富集**（对比：全图谱中仅簇 9、16 高表达细胞周期基因，[r1] fig. S18）→ 转换不是由局部增殖扩增解释[r1]。
- **遗传扰动**：`Pax8rtTA/TRE-NICD` 在成人肾诱导 Notch 通路后 `AQP2+`↑、`ATP6V1B1+`/`ADGRF5+`↓，提供 IC→PC 的**充分性**证据（机制见 [[notch_jag1_hes1_intercalated_to_principal_axis]]）[r1]。

## Specificity & Pitfalls

- **双阳性 ≠ 双细胞**：`Aqp2+ Atp6v1b1+` 可被判为 doublet；本图谱以「47 批次均出现 + 低应激/低细胞周期 + 伪时序中间位置 + 谱系追踪」四重论证排除，重新注释时不得仅凭「双阳性」即删[r1]。
- **比例不是速率**：`Aqp2Cre` 的 9.2% 双阳性是**稳态快照**下的累积标记比例，受标记诱导时窗与细胞寿命影响，不能直接读为每代转换率[r1]。
- **方向性不对称**：`Aqp2Cre` 给出 PC→双阳性（及 IC 样），`Atp6Cre` 给出 IC→双阳性与 PC；两侧比例不可直接互相对称换算，需各自报告分母[r1]。
- **CKD 中的同一轴**：叶酸 CKD 模型出现 IC→PC 位移（`Aqp2+`↑ / `Atp6v1b1+`·`Adgrf5+`↓）与血 CO₂ 下降，见 [[ckd_ic_to_pc_shift_metabolic_acidosis]]；该模型的位移是**病理增益**，与本页的生理稳态转换是同一机制的两个语境[r1]。
- **人源缺口**：人 CKD 的 PC/IC 比值升高**不能**由增殖或 IC 死亡基因解释，但也没有人源谱系追踪[r1]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- 归属 context：[[park2018_mouse_kidney_scrna_atlas]]；上位页面 [[kidney_collecting_duct_cell]]。
- 本页只承载「可转换性与方向」，驱动因子放在 [[notch_jag1_hes1_intercalated_to_principal_axis]]，疾病位移放在 [[ckd_ic_to_pc_shift_metabolic_acidosis]]。
- 过渡细胞页：[[kidney_collecting_duct_transitional_cell]]（`granularity: cell_state` 层面的候选，parent 为集合管）。