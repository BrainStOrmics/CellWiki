---
id: cortical_excitatory_v1_temm2_segregated_satb2_bcl11b
type: cell_identity
granularity: cell_state
title: V1-Restricted Maturation-Stage Excitatory Neuron — TENM2+, SATB2/BCL11B Segregated (from 13.3 p.c.w.)
aliases: [V1 maturing excitatory neuron, V1-restricted excitatory neuron, Caudal cortical excitatory neuron (TENM2+), V1 TENM2+ neuron, Occipital (V1) maturing excitatory neuron]
cl_id: CL:0002609
parent: cortical_excitatory_pallial_lineage_emx1_human_fetal
confused_with: [cortical_excitatory_l23_pfc_cpne8_kcnj6, cortical_excitatory_rostral_caudal_area_lineage_split, cortical_plate_newborn_excitatory_neuron_human_fetal, cortical_excitatory_l23_velmeshev_asd, dlpfc_laminar_excitatory_layer_gradient]
core_signature:
  rna:
    pos: [EMX1, TENM2, SLC17A7, SATB2, BCL11B]
    neg: [GAD1, GAD2, DLX2, NKX2-1]
---

# V1-Restricted Maturation-Stage Excitatory Neuron — TENM2+, SATB2/BCL11B Segregated

> 人类胎儿**枕叶初级视皮层（V1）**成熟中兴奋性神经元：`TENM2+`，是**尾侧（caudal）** 端元。其判别性特征是 **`SATB2` 与 `BCL11B` 早在 13.3 p.c.w. 即分落于互不重叠的离散群体**（`SATB2+` = 皮层内投射 / `BCL11B+` = 皮层下投射两类彻底分开），与 [[cortical_excitatory_l23_pfc_cpne8_kcnj6]]（PFC：`SATB2+BCL11B` 共表达）构成**一黑一白**的区域-表型二分[r1]。

## Contexts

### Homo sapiens · Telencephalon, V1 / occipital neocortex (fetal ~7–24 p.c.w., peak neurogenesis)
- **RNA** (`plate-based scRNA-seq`, 显微解剖 VZ+OSVZ 生发带 + 皮层板；4,261 cells，13 对配对的 PFC–V1 标本 + MGE): +TENM2[r1], +SATB2[r1] 或 +BCL11B[r1]（**互斥**）, -GAD1[r1], -GAD2[r1], -DLX2[r1], -NKX2-1[r1]
- **V1 限制性标记 `TENM2+`**：`TENM2`（teneurin 家族跨膜蛋白）是本文给出的**尾侧/V1 区域限制**成熟兴奋性神经元签名；它与 PFC 侧的 `KCNJ6` 签名**成对互补**（见 [[cortical_excitatory_l23_pfc_cpne8_kcnj6]]）[r1]
- **`SATB2` / `BCL11B` 的干净分离（本页定义性特征）**：V1 神经元的 `SATB2` 与 `BCL11B` **从 13.3 p.c.w. 起即占占据离散、互不重叠的群体** —— 即上层（intracortical, CPN）与深层（subcortical, SCPN）投射命运在 A 尾侧极**早期即完成二选一**；这与 PFC 侧两基因**全程共表达**（dual projection phenotype）形成直接对照[r1]
- **区域分化沿成熟度递增**：区域相关差异基因（area-DEG）在本文**每一种细胞类型**中都非零，但计数**沿神经元分化单调上升**，在**成熟兴奋性神经元**处达峰；本页即为该级联的**峰值载体**（见 [[protomap_cascade_area_deg_amplification_along_differentiation]]）[r1]
- **不是「梯度末端」而是独立谱系**：PFC 与 V1 之间在皮层片上**大致位于中点**处存在一个 **rostral→caudal 过渡带**；作者据此主张两极是**真正分离的喙侧/尾侧兴奋性神经元谱系**，而非一条平滑梯度的两顶端（见 [[cortical_excitatory_rostral_caudal_area_lineage_split]]）[r1]
- **时间/成熟度轴**：本页属**成熟期**状态，其上游是生发带产出、沿 `pseudoage` 递增的 [[cortical_plate_newborn_excitatory_neuron_human_fetal]]；伪年龄轴定义见 [[pseudoage_pseudolamina_pseudodifferentiation_axes]][r1]
- **分层精修是分阶段的（归因于全图谱，非 V1 专属）**：早期簇已带**粗糙的下板/深层签名**（<15.5 p.c.w. 富集簇），上层签名出现在混合龄簇；**细分辨的成人式层级/类型转录精修仅出现于后期** —— 因此本页 `TENM2+` 不可当作成人 V1 层标记的直接等价物[r1]
- **共享的保守核心程序**：本页仍执行跨区域、跨谱系共享的 `GLI3 → EOMES → STMN2` 神经发生级联（见 [[conserved_neurogenic_core_network_gli3_eomes_stmn2]]）；区域/DEG 信号是**叠加在保守核心之上**的，而非替代它[r1]

## Distinguishing

- **vs [[cortical_excitatory_l23_pfc_cpne8_kcnj6]]（喙侧反极）**：PFC 侧 `+KCNJ6`（上层 `+CPNE8`，下板变体 `+HCRTR2`），且 **`SATB2` 与 `BCL11B` 全程共表达**；本页 `+TENM2`，且 **`SATB2`/`BCL11B` 互斥分离**。**区域标记（KCNJ6 ↔ TENM2）+ 共表达与否去（PFC-on ↔ V1-segregated）** 是双轴二元判据[r1]。
- **vs [[cortical_excitatory_rostral_caudal_area_lineage_split]]**：该页是**谱系层**页（描述整个 protomap 级联与区域-DEG 的递增以及过渡带的存在）；本页是**尾侧终态载体**（一个 matured state）。判读上：本页给「V1 在这一端长什么样子」，谱系页给「差异如何沿分化累加起来」[r1]。
- **vs [[cortical_plate_newborn_excitatory_neuron_human_fetal]]**：新生（newborn）簇是**刚迁入皮层板**的过渡态，层标记随 `pseudoage` 递次富集，尚未到区域分化的峰值；本页是**成熟终态**、区域-DEG 已至峰值且 SATB2/BCL11B 已二分[r1]。
- **vs [[immature_neuron_migrating_human_fetal]]**：`.braun` 侧该页为**第一孕期（5–14 p.c.w.）的迁移态**（`INA+ DAB1+ VLDLR+ DSCAM+`）；本页为**约 7–24 p.c.w. 的成熟期**、且带区域身份与投射二分。二者的发育窗口**重叠但不重合**，不得互并（详见 Annotation Pitfalls）[r1,r2]。
- **vs [[cortical_excitatory_l23_velmeshev_asd]] / [[dlpfc_laminar_excitatory_layer_gradient]]（成人层标记体系）**：后两者为**成人** PFC/ACC 层的注释（L2/3、L4、L5/6 等），本页 `[r1]` **并未**给出 `RORB`/`CUX2`/`HS3ST5`/`PCP4` 这类层标记；作者明言此时点**映射到成人层标记有限**。两套层系**不得互相回填**[r1,r2]。
- **vs [[forebrain_gabaergic_radial_glia_dlx2_human_fetal]]（及一切 DLX2+ / NKX2-1+ 抑制性群）**：本页 `-GAD1/-GAD2/-DLX2/-NKX2-1`（背侧 `EMX1+` 谱系）；抑制性谱系为 `+DLX2/+GAD1/+GAD2`、`-EMX1`（见 [[cortical_interneuron_mge_conserved_core_network]]）。这是端脑内最硬的分界[r1]。

## Annotation Pitfalls

- **`SATB2` / `BCL11B` 在本页是「互斥」而非「共表达」**：**单个** V1 成熟神经元不可同时判为 `SATB2+` 与 `BCL11B+`；把 PFC 侧的「共表达」读法搬过来会把 V1 的两个离散投射类混成一类[r1]。反向亦同理：**不能**把 PFC 的 `SATB2+BCL11B+` 当作 V1 的区段特征。
- **`TENM2` 是区域限制标记，不是泛 V1 门控**：它是**成熟兴奋性神经元**上的 V1 签名；不得用于 V1 的**前体/生发带**注释，也不得反向当作「所有 V1 神经元」的定义 —— 原作者明确 PFC 与 V1 的**背侧 radial glia 在表达空间混叠、无区域专属分离**[r1]。
- **13.3 p.c.w. 是「已被观测到的最早时点」，不是「起始时刻」**：`SATB2`/`BCL11B` 的二分**至少在 13.3 p.c.w. 已确立**；采样窗口 ~7–24 p.c.w. 不含 13.3 p.c.w. 之前的 V1 成熟簇密度评估，故不可断言「在 13.3 p.c.w. 才起始」[r1]。
- **`pseudoage` ≠ `age`**：`pseudoage` 是 WGCNA 网络导出的成熟度分数（可读出 p.c.w. 级别的**相对领先**），与标本采集年龄（p.c.w.）是两个变量；两者不可互换，也不可把 `pseudoage` 的偏移读作采样批次[ r1]（见 [[pseudoage_pseudolamina_pseudodifferentiation_axes]]）。
- **scRNA dropout 严重 —— 一律按簇级聚合判读**：这是一个基于**板式 scRNA-seq**、4,261 cells 的数据集；作者**弃用单基因证据，转以 WGCNA 共表达网络**做状态与轨迹定义（见 [[wna_coexpression_network_microdissected_cortex_scrna]]）。**单细胞级的 `-TENM2` / `-SATB2` 不构成区域或身份证据**[r1]。
- **解剖采样：显微解剖 VZ+OSVZ + 皮层板**：本页为**皮层板**（cortical plate）富集群体的成熟态读数；**生发带（VZ/OSVZ）**的签名与皮层板**不可混读**。`pseudolamina` 轴（VZ→OSVZ→皮层板 深度分）专门用来分离这两类来源[ r1]。
- **轨迹为计算推断、非谱系追踪**：区域-谱系分离的结论来自网络投影下的**二维基因表达景观**，作者自陈**未做 lineage tracing**；`pseudoage`/`pseudolamina` 均为计算推断（caveat）[r1]。
- **免疫荧光只覆盖少量标记**：作者自陈 IF 只验了少数几个标记；本页的 `TENM2` 与 `SATB2`/`BCL11B` 分离**并无原位蛋白层验证**，仅为单细胞转录本层结论[r1]。
- **`cl_id` 仅作本体层级借用**：`CL:0002609`（cortical projection neuron）不表示与成人层特异的 V1 投射亚型分子等价；本页 `granularity: cell_state`[r1]。

## References

- [r1] Nowakowski, T. J., Bhaduri, A., Pollen, A. A., Alvarado, B., Mostajo-Radji, M. A., Di Lullo, E., Haeussler, M., Sandoval-Espinosa, C., Liu, S. J., Velasco, S., Özemek, B., Wang, Y., Shuga, J., Kriegstein, A. R. (2017). Spatiotemporal gene expression trajectories reveal developmental hierarchies of the human cortex. Science, 358(6368), 1318-1323. 10.1126/science.aap8809 | year: 2017 | if: na | weight: 1
- [r2] Braun, E., Schmitz-Abe, K., Hanchard, R., Cha, E. H., Lee, E., Kang, H., ... & Walsh, C. A. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science, 382(6667), eadf1226. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 41.7

## Notes

- 主 context 页：[[human_fetal_cortex_pfc_v1_mge_scrna_nowakowski2017]]；数据浏览器 `bit.ly/cortexSingleCell`。
- **`parent = cortical_excitatory_pallial_lineage_emx1_human_fetal`**：该页为本页的**背侧 `EMX1+` 谱系**锚点（`-DLX2/-GAD1/-GAD2`）。上方各级（radial glia → IPC → neuroblast → neuron）见该页；本页仅为**皮层板成熟段**的区域受限状态。
- **双极结构**：本页与 [[cortical_excitatory_l23_pfc_cpne8_kcnj6]] 构成 rostral↔caudal 双终元；谱系级描述见 [[cortical_excitatory_rostral_caudal_area_lineage_split]]。
- **`granularity: cell_state`**：区域 + 成熟度双重限定下的状态，非独立 cell_type；`aliases` 收入论文的簇命名惯例（V1-restricted / TENM2+），不得作为层特异亚型名。
- 待补：`TENM2` 蛋白层（IHC/RNAscope）在 V1 的定量与区域边界；`SATB2`/`BCL11B` 二分在 13.3 p.c.w. 之前的时点（采样缺）；V1 内 `SATB2+` 与 `BCL11B+` 两簇各自的上/下层定位；与成人 V1 层标记（`RORB`/`CUX2`/`PCP4`）的映射。