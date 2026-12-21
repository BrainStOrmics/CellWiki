---
id: pfc_radial_glia_accelerated_maturation_pseudoage_lead
type: feature
feature_kind: program
title: PFC Radial Glia Mature ~3 Weeks Ahead of V1 (Anterior-Accelerated Pseudoage Trajectory)
aliases: [anterior acceleration, PFC pseudoage lead, rostral accelerated maturation, 3-week lead, anterior-first cortical maturation]
modalities: [rna]
key_cells: [radial_glia_outer_org_ps6_mtor, radial_glia_ventricular_vrg_nfatc2, cortical_excitatory_l23_pfc_cpne8_kcnj6]
---

# PFC Radial Glia Mature ~3 Weeks Ahead of V1 (Anterior-Accelerated Pseudoage Lead)

> 核心定量发现：尽管 **PFC 与 V1 的背侧 radial glia 在祖细胞阶段完全混叠（intermingled）**，两者的 **pseudoage 并不相同** —— 吻侧（PFC）radial glia 的伪年龄**领先尾侧（V1）约 3 周（weeks）**[r1]。
> 该领先为**前部优先（anterior-first）的 protomap 级联**提供**时间底物**：区域身份先以「成熟的先后差」存在，随后才在分化神经元上放大为面积相关 DEG 峰（见 [[protomap_cascade_area_deg_amplification_along_differentiation]]）[r1]。

## Composition / Mapping

- **量化陈述**：PFC radial glia 的 pseudoage 相对 V1 radial glia **约领先 3 周**[r1]。
- **读出的坐标**：由 **WGCNA 年龄相关模块评分**派生的 pseudoage 轴（见 [[pseudoage_pseudolamina_pseudodifferentiation_axes]]）——即**前瞻性成熟度**读数，不是取样年龄[r1]。
- **与深度轴解耦**：比较必须在**同深度（pseudolamina 匹配）**下进行；pseudolamina 轴与 pseudoage 轴正交，故领先不能由「取样到了更深的 OSVZ 层」解释[r1]。
- **祖细胞阶段无区域分离**：PFC/V1 背侧 radial glia 在表达空间**混叠**——即「`EMX1+ NKX2-1−` 是唯一门控，区域不进门控」；领先只在**评分轴**上可见，不在**簇分离**上可见[r1]。
- **与背/腹门控的关系**：更上游的分岔是背侧（`EMX1+ / NKX2-1−`）vs 腹侧 MGE（`NKX2-1+ / EMX1−`）radial glia；PFC↔V1 之差发生在**背侧内部**，量级远小于背↔腹分岔[r1]。
- **下游后果**：PFC 神经元较早进入成熟程序 → 吻侧兴奋性神经元携带 `KCNJ6+ CPNE8+` 双投影（SATB2+BCL11B+）表型（见 [[protomap_cascade_area_deg_amplification_along_differentiation]]）[r1]。

## Cross-modal Behavior

- **RNA (`plate-based scRNA-seq`, 13 paired PFC–V1 + MGE, 4,261 cells)**：领先全部为 RNA 网络评分派生；无蛋白层验证（见 [[wna_coexpression_network_microdissected_cortex_scrna]]）[r1]。
- **Protein**：本图谱仅有 pS6 与 NEUROD1 免疫组化，**未**对 pseudoage 领先做蛋白验证（见 [[ps6_mtor_readout_org_selective_vulnerability]]）[r1]。
- **Spatial**：区域标签来自**配对取材标注**（同一标本取 PFC 与 V1），非原位空间测量；跨标本比对的解剖精度受显微解剖限制[r1]。

## Specificity & Pitfalls

- **不是标本年龄差**：13 对标本为**配对**采样，PFC 与 V1 来自同一胎儿；「领先 3 周」是**评分的生物学偏移**，不可能由取材时点差异解释[r1]。
- **不是谱系追踪**：作者自陈轨迹为计算推断；「先」「后」「加速」均为伪年龄评分上的排序，**不是**实测的时间顺序或可遗传命运[r1]。
- **不要把领先读成「PFC 更成熟所以 PFC 是成体缘到」**：本窗口为 7–24 p.c.w. 神经发生峰值期，领先只描述该窗口内的相对时序[r1]。
- **小样本规模**：4,261 cells、13 对标本；领先的 3 周数值应视作**图谱内的近似估计**，跨图谱不可搬运（[[braun2023_first_trimester_human_brain_atlas]] 为 5–14 p.c.w. 全脑、无此评分轴）[r1]。
- **不得与「区域 DEG 放大」当成同一现象**：领先 = 时间轴现象（pseudoage）；DEG 放大 = 分化推进时的**幅度**现象，二者机制不同、证据独立[r1]。
- **「rudimentary rostral-caudal 分界在皮层片中段」是另一独立陈述**：过渡区位置来自面积 DEG 的分布，不由 pseudoage 领先推出[r1]。

## References

- [r1] Nowakowski, T. J., Bhaduri, A., Pollen, A. A., Alvarado, B., Mostajo-Radji, M. A., Di Lullo, E., Haeussler, M., Sandoval-Espinosa, C., Liu, S. J., Velasquez, D., Yoon, S.-J., Cobos, I., Grubb, M. S., Pérez, Y., Kriegstein, A. R. (2017). Spatiotemporal gene expression trajectories reveal developmental hierarchies of the human cortex. Science, 358(6368), 1318-1323. 10.1126/science.aap8809 | year: 2017 | if: na | weight: 1

## Notes

- 主 context 页：[[human_fetal_cortex_pfc_v1_mge_scrna_nowakowski2017]]。
- **假说级解释**：作者以「前部加速的发育时钟」解释该领先，并把它作为 protomap 级联的时间底物；属**相关 + 时序推断**证据，非因果实验[r1]。
- 相关页：[[pseudoage_pseudolamina_pseudodifferentiation_axes]]（评分轴定义）、[[protomap_cascade_area_deg_amplification_along_differentiation]]（幅度后果）、[[conserved_neurogenic_core_network_gli3_eomes_stmn2]]（作为基线的保守轨迹）。
- 待补：领先的蛋白/鞘内证据；小鼠同源区域是否具同等领先；领先幅度与孕周的定量曲线。