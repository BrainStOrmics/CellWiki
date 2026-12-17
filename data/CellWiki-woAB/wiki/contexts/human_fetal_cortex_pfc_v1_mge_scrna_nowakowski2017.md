---
id: human_fetal_cortex_pfc_v1_mge_scrna_nowakowski2017
type: context
title: Human Fetal Telencephalon PFC / V1 / MGE scRNA-seq Atlas (Nowakowski 2017; 13 paired PFC–V1 + MGE, 4,261 cells, ~7–24 p.c.w.)
species: Homo sapiens
tissue: Telencephalon
uberon_id: UBERON:0001893
aliases: [Nowakowski 2017 cortical atlas, Cortex single-cell browser, Human fetal PFC-V1-MGE scRNA-seq atlas, bit.ly/cortexSingleCell, 13 paired PFC-V1 specimens]
conditions: [peak_neurogenesis_7_24_pcw, normal]
---

# Human Fetal Telencephalon PFC / V1 / MGE scRNA-seq Atlas (Nowakowski 2017)

> 人类**妊娠后约 7–24 周（p.c.w.，神经发生峰值窗口）**皮层发育先验池：**13 对配对 PFC–V1 标本 + MGE**，显微解剖（microdissected）**生发带（VZ/OSVZ）+ 皮层板（cortical plate）**后做板式 scRNA-seq，共 **4,261 个细胞**，无偏聚类 + PCA/t-SNE + **WGCNA 共表达网络**分析[r1]。
> 本图谱的核心论点是皮层发育由**三条正交层级**组织：**地形层级**（背侧 vs 腹侧端脑；PFC vs V1）、**类型层级**（cell type）与**时间层级**（成熟度），且三者在基因表达空间可分离[r1]。
>
> **与 [[braun2023_first_trimester_human_brain_atlas]] 不可混用**：后者为 5–14 p.c.w. 全脑解离（粗解剖、1.67M cells）；本页为 **显微解剖 GZ/CP + 区域配对（PFC–V1）+ WGCNA 轨迹轴**，覆盖更晚（7–24 p.c.w.）[r1]。

## Spatial Compartments

- **Ventricular zone (VZ)**: 室管膜/脑室面接触的 [[radial_glia_ventricular_vrg_nfatc2]] 与 [[radial_glia_truncated_trg_dab1_neg]] 胞体所在层；VZ 内早期 radial glia 富集 Wnt 信号网络、gliogenic 基因**低而后期升高**[r1]
- **Outer / inner subventricular zone (OSVZ / ISVZ)**: **去层化（delaminated）**的 [[radial_glia_outer_org_ps6_mtor]] 胞体所在层——由切片/解剖位置直接定义而非 marker 定义；OSVZ 厚度随孕周扩张是本窗口的标志[r1]
- **Cortical plate (CP)**: 新生及成熟中的兴奋性神经元（[[cortical_plate_newborn_excitatory_neuron_human_fetal]]、[[cortical_excitatory_l23_pfc_cpne8_kcnj6]]、[[cortical_excitatory_v1_temm2_segregated_satb2_bcl11b]]）逐层累积；VZ→CP 的深度梯度被编码为 **pseudolamina** 轴（见 [[pseudoage_pseudolamina_pseudodifferentiation_axes]]）[r1]
- **MGE (medial ganglionic eminence，腹侧)**: `NKX2-1+ / EMX1−` 腹侧生发带；皮层中间神经元的来源（[[cortical_interneuron_mge_conserved_core_network]]）[r1]
- **微解剖采样 caveat**: 仅取 **VZ/OSVZ + CP**，并不代表全脑 — 被采样层面之外（如 subplate 之外、白质、脑膜）不代表「不存在」[r1]

## Cell Roster

### peak_neurogenesis_7_24_pcw / normal

- **Dorsal radial glia states（本图谱最可移植的贡献）**:
  - [[radial_glia_ventricular_vrg_nfatc2]] — `DAB1+ NFATC2+`，pS6 low，脑室面接触的双极纤维[r1]
  - [[radial_glia_outer_org_ps6_mtor]] — `DAB1+ GLI2+`，pS6 high，mTOR 通路富集，OSVZ 去层化胞体[r1]
  - [[radial_glia_truncated_trg_dab1_neg]] — `DAB1−`，VZ 局限、基底纤维截断，pS6 low[r1]
  - 上游谱系锚：[[radial_glia_neurogenic]]（`+EMX1 / -NKX2-1` 背侧门控）[r1]
- **Intermediate progenitor**: IPC（生发带内非纤维群体）独立成簇；**pS6 低于 oRG**，故不被 pS6 门控误收（见 [[ps6_mtor_readout_org_selective_vulnerability]]）[r1]
- **Excitatory neurons（背侧，EMX1+）**:
  - 祖细胞阶段：**PFC 与 V1 背侧 radial glia 完全混叠（intermingled）**——protomap 在祖细胞层未被转录组分离[r1]
  - [[cortical_plate_newborn_excitatory_neuron_human_fetal]] — CP 内按伪年龄递进富集层状 marker 的新生序列[r1]
  - [[cortical_excitatory_rostral_caudal_area_lineage_split]] — 吻侧/尾侧兴奋性谱系分叉的谱系级实体[r1]
  - [[cortical_excitatory_l23_pfc_cpne8_kcnj6]] — PFC 限制（`KCNJ6+`，上层 `CPNE8+`，亚板 `HCRTR2+`；**SATB2 与 BCL11B 全程共表达**）[r1]
  - [[cortical_excitatory_v1_temm2_segregated_satb2_bcl11b]] — V1 限制（`TENM2+`；**SATB2/BCL11B 自 13.3 p.c.w. 起分立**）[r1]
  - 上层/亚型细化**较晚**：粗粒度纹状分层（亚板/深层 marker）在 <15.5 p.c.w. 富集的簇中即可见，但**成年样精细分层/类型转录细化只在后期出现**，映射到成年层 marker 在本窗口受限[r1]
- **Inhibitory neurons（腹侧，MGE）**: [[cortical_interneuron_mge_conserved_core_network]] — `NKX2-1+` MGE radial glia 产皮层中间神经元，与背侧兴奋性谱系**共享保守分化网络**而保留谱系特异模块[r1]；腹侧锚 [[forebrain_gabaergic_radial_glia_dlx2_human_fetal]]
- **Minor / non-neural clusters（本图谱一并回收）**: astrocyte、OPC、[[microglia]]、choroid plexus、mural cell、endothelial cell[r1]

### Delta（沿孕周 / 沿区域）

- **区域（PFC vs V1）**: 面积相关 DEG 计数在**每种细胞类型中都非零**，但沿神经元分化**单调上升**、在成熟中兴奋性神经元达峰 → 判为**真正的吻/尾两条兴奋性谱系**，而非同一梯度两端（见 [[protomap_cascade_area_deg_amplification_along_differentiation]]）[r1]
- **时间（pseudoage）**: **PFC radial glia 的伪年龄领先 V1 radial glia 约 3 周**——前部加速的发育时钟（见 [[pfc_radial_glia_accelerated_maturation_pseudoage_lead]]）[r1]
- **深度（pseudolamina）**: VZ→OSVZ→CP 的深度轴与时间轴**正交**，两者不可互换（见 [[pseudoage_pseudolamina_pseudodifferentiation_axes]]）[r1]
- **radial glia 亚态**: oRG 的 pS6/mTOR 富集随 OSVZ 扩张；mTOR 通路突变（自闭症、巨脑回）被论证为**选择性打击 oRG**（见 [[ps6_mtor_readout_org_selective_vulnerability]]）[r1]
- **保守共表达级联**: `GLI3 → EOMES → STMN2` 在**区域间、甚至背/腹谱系间保守**，作为「时间保守轨迹」的参照基线（见 [[conserved_neurogenic_core_network_gli3_eomes_stmn2]]）[r1]

## Annotation Pitfalls

- **scRNA dropout 是方法学前提而非噪声**：作者明确以 **WGCNA 共表达网络**（而非单基因水平）做轨迹推断正是为了缓冲 dropout；用单基因阈值复核簇边界会系统性失败（见 [[wna_coexpression_network_microdissected_cortex_scrna]]）[r1]。
- **pseudoage ≠ 取样年龄**：pseudoage 是网络派生的成熟度评分，**校准**到标本年龄但不等同；PFC 领先 V1 约 3 周是**该评分的生物学读数**，不是标本年龄差[r1]。
- **三条轴不可互换**：pseudoage（时间）、pseudolamina（深度）、pseudodifferentiation（分化）相互正交；用 pseudolamina 替代 pseudoage 会造出「深层 = 老」的伪结论[r1]。
- **所有轨迹都是计算推断，不是谱系追踪**：作者自陈无 lineage tracing / 无 barcoding；「轨迹」「分叉」「先后」一律为相关性表述，不得写成因果或实测谱系[r1]。
- **蛋白层覆盖有限**：仅有 **pS6** 与 **NEUROD1** 的免疫组化；其余 marker 全部为 RNA 单模态证据，阴性结论须防 dropout[r1]。
- **PFC 与 V1 祖细胞混叠 → 不能用 radial glia 判区域**：区域归属只能在分化后神经元上读出（且以 SATB2/BCL11B 的组合对称性为最硬判据）[r1]。
- **SATB2/BCL11B 的极性随区域反转语义**：PFC = 全程**共表达**（双投影表型，不可干净地分成 CPN vs SCPN）；V1 = 13.3 p.c.w. 起**分立**。把「SATB2+BCL11B+ 双阳」当作污染是常见误判[r1]。
- **pS6 不是泛 radial glia marker**：vRG、tRG、IPC 皆 pS6 low；`pS6 high` 只读作 oRG 身份（见 [[ps6_mtor_readout_org_selective_vulnerability]]）[r1]。
- **`DAB1−` 不等于「非 radial glia」**：tRG 即 `DAB1−` 的 VZ 局限 RG；`DAB1` 读作**基底纤维/软膜接触**的代理，不是 RG 总门控[r1]。
- **标本数与时间分布不均**：13 对 PFC–V1 + MGE、4,261 cells（在本领域属小规模）；跨孕周与跨区域的比较须先看每层支持细胞数[r1]。
- **微解剖只取 VZ/OSVZ + CP**：MZ/subplate 之外的组织不在采样内，缺簇不等于缺细胞类型[r1]。
- **与其他皮层图谱的粒度不兼容**：本页的 oRG/vRG/tRG 三元组与 [[radial_glia_late_early_human_fetal_program]] 把 `HOPX/FAM107A/TNC` 读作「晚期 RG/glioblast 程序」而非 bRG 类型：两者**不得互相覆盖**（物种/窗口/解剖粒度均不同）[r1]。

## References

- [r1] Nowakowski, T. J., Bhaduri, A., Pollen, A. A., Alvarado, B., Mostajo-Radji, M. A., Di Lullo, E., Haeussler, M., Sandoval-Espinosa, C., Liu, S. J., Velasquez, D., Yoon, S.-J., Cobos, I., Grubb, M. S., Pérez, Y., Kriegstein, A. R. (2017). Spatiotemporal gene expression trajectories reveal developmental hierarchies of the human cortex. Science, 358(6368), 1318-1323. 10.1126/science.aap8809 | year: 2017 | if: na | weight: 1

## Notes

- **Assay（见 [[wna_coexpression_network_microdissected_cortex_scrna]]）**：13 对配对 PFC–V1 标本 + MGE；显微解剖 VZ/OSVZ + CP；板式 scRNA-seq **4,261 细胞**；无偏聚类 + PCA/t-SNE；**WGCNA** 生成年龄相关与层位相关模块 → 派生出 pseudoage / pseudolamina 评分；配套 pS6 与 NEUROD1 免疫组化[r1]。
- **交互浏览器**：`bit.ly/cortexSingleCell`（数据探索入口）[r1]。
- **Caveats（作者自陈）**：scRNA-seq dropout 显著（故转向网络级分析）；所有轨迹为**计算推断、非谱系追踪**；pseudoage 校准到样本年龄；免疫荧光仅覆盖少数 marker[r1]。
- **与 [[braun2023_first_trimester_human_brain_atlas]] 的分工**：Braun 2023 = 5–14 p.c.w.、全脑、粗解剖、1.67M cells、EEL FISH/Visium 空间验证；本页 = 7–24 p.c.w.、PFC–V1 配对 + MGE、显微解剖 GZ/CP、4,261 cells、WGCNA 轨迹轴 + pS6/NEUROD1 IHC。两页的「radial glia 亚态」定义口径不可混用。
- 本页为 Nowakowski 2017 全部 `cell_identity` / `feature` 页的共用上下文；跨页引用一律回指本页 [r1]。