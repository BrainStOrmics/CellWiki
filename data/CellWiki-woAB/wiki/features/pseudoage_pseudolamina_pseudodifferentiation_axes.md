---
id: pseudoage_pseudolamina_pseudodifferentiation_axes
type: feature
feature_kind: program
title: Tri-Axis Trajectory Decomposition — Pseudoage (maturation), Pseudolamina (VZ→OSVZ depth), Pseudodifferentiation
aliases: [pseudoage, pseudolamina, pseudodifferentiation, tri-axis trajectory, three orthogonal axes, pseudo-time axes cortex]
modalities: [rna]
key_cells: [radial_glia_outer_org_ps6_mtor, radial_glia_ventricular_vrg_nfatc2, radial_glia_truncated_trg_dab1_neg, cortical_plate_newborn_excitatory_neuron_human_fetal]
---

# Tri-Axis Trajectory Decomposition — Pseudoage / Pseudolamina / Pseudodifferentiation

> 人类胎儿皮层单细胞图谱中用 **WGCNA 共表达网络**派生的三条**正交**轨迹评分，作为 2-D 基因表达景观的两个坐标：
> **pseudoage**（时间 / 成熟度）、**pseudolamina**（VZ→OSVZ→皮层板的深度）、**pseudodifferentiation**（分化程度）[r1]。
> 其价值在于把**时间保守**轨迹（如 `GLI3 → EOMES → STMN2`，跨区域、甚至跨背/腹谱系共享）与**时间限制**轨迹分离，从而避免把「深度差」误读成「年龄差」（反之亦然）[r1]。

## Composition / Mapping

- **来源模块**[r1]：
  - **pseudoage** ← 与**标本年龄（p.c.w.）相关**的 WGCNA 模块评分；作者**校准（calibrated）**到样本年龄，但评分本身是网络派生的成熟度读数。
  - **pseudolamina** ← 与**解剖层位（VZ / OSVZ / cortical plate）相关**的模块评分；编码深度，不编码时间。
  - **pseudodifferentiation** ← 与**分化状态**相关的模块评分；与前两者正交。
- **构建逻辑**：以 WGCNA 共表达网络替代单基因定量，**正是为了缓冲 scRNA-seq dropout** —— 轨迹是在**模块级**而非基因级计算（见 [[wna_coexpression_network_microdissected_cortex_scrna]]）[r1]。
- **读出形式**：三轴评分两两组合成 **2-D 基因表达景观**；轨迹连续性由该景观上的流向给出，而非离散簇的连线[r1]。
- **保守 vs 限制的判读**：在两轴上形状一致的轨迹判为**时间保守**（参照例 [[conserved_neurogenic_core_network_gli3_eomes_stmn2]]）；在两轴上路径分离的判为**时间限制**[r1]。
- **区域应用示例**：同深度（pseudolamina 匹配）的 PFC vs V1 radial glia 比较给出 pseudoage 差 → **PFC 领先约 3 周**（见 [[pfc_radial_glia_accelerated_maturation_pseudoage_lead]]）[r1]。
- **分化应用示例**：面积相关 DEG 计数沿神经元分化单调上升，是**按分化程度**（pseudodifferentiation/pseudoage 方向）而非按层位排布（见 [[protomap_cascade_area_deg_amplification_along_differentiation]]）[r1]。

## Cross-modal Behavior

- **RNA (`plate-based scRNA-seq`)**：三轴全部为 RNA 单一模态派生；无 scATAC / 蛋白层支撑（见 [[wna_coexpression_network_microdissected_cortex_scrna]]）[r1]。
- **Protein（IHC）**：仅有 **pS6** 与 **NEUROD1** 的免疫组化作为状态定位的蛋白锚，**不**构成三轴的蛋白验证（见 [[ps6_mtor_readout_org_selective_vulnerability]]）[r1]。
- **Spatial**：脑室面/OSVZ/皮层板位置来自**显微解剖取材**本身（而非原位空间转录组），因此 pseudolamina 的名称为「pedo-lamina」式的深度代理，不是层状定位测量[r1]。

## Specificity & Pitfalls

- **pseudoage ≠ 标本年龄**：pseudoage 是网络派生的成熟度评分，**校准**到年龄但不等同；PFC 领先 V1 约 3 周是该评分的**生物学读数**，不是两个标本的年龄差[r1]。
- **三轴不可互换**：pseudolamina 高分（OSVZ）≠ 更老；pseudodifferentiation 高 ≠ 时间晚。用深度轴替代时间轴会造出「深层 = 老」的伪结论[r1]。
- **全部为计算推断，非谱系追踪**：作者自陈无 lineage tracing / barcoding；「轨迹」「分叉」「先后」一律是相关性表述，禁止写成因果或实测谱系[r1]。
- **dropout 是方法学前置**：单基因阈值重算会系统性失败，必须回到模块评分层复核[r1]。
- **评分依赖参考模块集**：三轴的数值在**本图谱的模块定义内**可比；跨图谱（如 [[braun2023_first_trimester_human_brain_atlas]]）搬运 pseudoage 数值无意义，只能搬运方法论[r1]。
- **采样不均匀放大会夸大轴差**：13 对 PFC–V1 + MGE、4,261 cells 属小规模；跨孕周比较须先看每层支持细胞数[r1]。

## References

- [r1] Nowakowski, T. J., Bhaduri, A., Pollen, A. A., Alvarado, B., Mostajo-Radji, M. A., Di Lullo, E., Haeussler, M., Sandoval-Espinosa, C., Liu, S. J., Velasquez, D., Yoon, S.-J., Cobos, I., Grubb, M. S., Pérez, Y., Kriegstein, A. R. (2017). Spatiotemporal gene expression trajectories reveal developmental hierarchies of the human cortex. Science, 358(6368), 1318-1323. 10.1126/science.aap8809 | year: 2017 | if: na | weight: 1

## Notes

- 主 context 页：[[human_fetal_cortex_pfc_v1_mge_scrna_nowakowski2017]]。
- 本页属「多基因 program / 方法学读数」类 feature，**不**用于单基因 marker 判定。
- 交互浏览器：`bit.ly/cortexSingleCell`[r1]。
- 下游页：[[pfc_radial_glia_accelerated_maturation_pseudoage_lead]]（时间轴应用）、[[protomap_cascade_area_deg_amplification_along_differentiation]]（区域轴应用）、[[conserved_neurogenic_core_network_gli3_eomes_stmn2]]（保守轨迹参照）。