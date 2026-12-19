---
id: cortical_excitatory_l23_pfc_cpne8_kcnj6
type: cell_identity
granularity: cell_state
title: PFC-Restricted Maturation-Stage Excitatory Neuron — KCNJ6+ CPNE8+ (dual SATB2+/BCL11B+ co-expression)
aliases: [PFC maturing excitatory neuron, Rostral area-restricted excitatory neuron, KCNJ6+ excitatory neuron, CPNE8+ upper-layer neuron, PFC-restricted excitatory neuron]
cl_id: null
parent: cortical_excitatory_pallial_lineage_emx1_human_fetal
confused_with: [cortical_excitatory_v1_temm2_segregated_satb2_bcl11b, cortical_plate_newborn_excitatory_neuron_human_fetal, immature_neuron_migrating_human_fetal, neuroblast_nhlh1_human_developing]
core_signature:
  rna:
    pos: [KCNJ6, CPNE8, SATB2, BCL11B, EOMES]
    neg: [TENM2]
---

# PFC-Restricted Maturation-Stage Excitatory Neuron — KCNJ6+ CPNE8+

> 人类胎儿**前额叶（PFC，rostral）**的成熟期兴奋性神经元状态：`KCNJ6+`；上层（upper-layer）附加 `CPNE8+`，亚板（subplate）变体 `HCRTR2+`[r1]。**定义性性质是 `SATB2` 与 `BCL11B` 在整个成熟过程中共表达** —— 即同时携带**皮质内（intracortical, CPN）与皮质下（subcortical, SCPN）双重投射表型**，PFC 神经元并不被干净地分成 CPN 与 SCPN 两类[r1]。

## Contexts

### Homo sapiens · Telencephalon, Prefrontal Cortex (fetal ~7–24 p.c.w., peak neurogenesis)
- **RNA** (`plate-based scRNA-seq`, microdissected VZ+OSVZ germinal zone and cortical plate; 4,261 cells, 13 paired PFC–V1 specimens + MGE): +KCNJ6[r1], +CPNE8[r1], +SATB2[r1], +BCL11B[r1], +EOMES[r1]
- **`KCNJ6+` 区域签名**：rostral/PFC 成熟期兴奋性神经元的区限性 signature（G 蛋白偶联内向整流钾通道亚基）[r1]
- **上层标记 `CPNE8+`**：PFC 上层（upper-layer）成熟神经元的标志[r1]
- **亚板变体 `HCRTR2+`**：PFC subplate 神经元的标志，作为本页区域内的**亚层变体**存在，不单建 cell_type[r1]
- **区域间的二元反差（本页的核心判别性）**：PFC 神经元**全程共表达 `SATB2` + `BCL11B`**；而 **V1 中两者自 13.3 p.c.w. 起即分入互不重叠的群体**（见 [[cortical_excitatory_v1_temm2_segregated_satb2_bcl11b]]）[r1]
- **区域赋值随分化放大**：面积相关 DEG 数量**沿神经元分化单调递增**，在**成熟期兴奋性神经元**达峰 —— 本页即该峰值端（见 [[protomap_cascade_area_deg_amplification_along_differentiation]]）[r1]
- **上/下层精细化是「分阶段」的**：粗层标记（subplate / deep-layer）在 **<15.5 p.c.w. 富集的簇**中即出现，上层标记见于混龄簇；但**成年样精细层/型转录精细化出现较晚**[r1]
- **时间锚点**：本页处于 pseudoage 高端（成熟期），PFC radial glia 的 pseudoage **领先 V1 约 3 周**（见 [[pfc_radial_glia_accelerated_maturation_pseudoage_lead]]）[r1]
- **谱系**：背侧端脑 `EMX1+`；上游 [[cortical_excitatory_pallial_lineage_emx1_human_fetal]]

## Distinguishing

- **vs [[cortical_excitatory_v1_temm2_segregated_satb2_bcl11b]]**（V1）：V1 为 `TENM2+`，且 `SATB2`/`BCL11B` **自 13.3 p.c.w. 起干净分离**；本页 `KCNJ6+ CPNE8+`，`SATB2`/`BCL11B` **共表达**。这是可用于**区域归属**的硬二分[r1]。
- **vs [[cortical_plate_newborn_excitatory_neuron_human_fetal]]**：新生儿（newborn）簇为**刚抵达皮层板的过渡态**，层标记随 pseudoage 逐步富集；本页为**区域身份已成熟确立**的后期状态（区域 DEG 峰值端）[r1]。
- **vs [[immature_neuron_migrating_human_fetal]] / [[neuroblast_nhlh1_human_developing]]**：迁移神经元与神经母细胞为前体-输出态（`NHLH1+`/`INA+` 主导、`DAB1/`迁移程序高）；本页已具备成熟期区域程序与 `SATB2`/`BCL11B` 定位身份[r1]。
- **「不是梯度端点」**：作者据 rostro-caudal 过渡带约位于皮层片中段，主张 PFC 与 V1 是**两条独立的 rostral / caudal 兴奋性神经元谱系**，而非平滑梯度的两极 —— 见 [[cortical_excitatory_rostral_caudal_area_lineage_split]]（该页未在本批创建，见 `contradictions.md`/manifest）[r1]。
- **vs 成年层型 V1/PFC 类别**：本窗口**无法**以成年层标记作图；映射到成年 layer 标记的能力有限，故不得以成年 L2/3 类型名直接等同[r1]。

## Annotation Pitfalls

- **`SATB2+/BCL11B+` 双阳 ≠ 双细胞（doublet）**：PFC 神经元的**共表达是生物学事实**（双重投射表型），不能按常规「CPN vs SCPN 互斥」假设判为双联体[r1]。
- **`HCRTR2+` 是亚板变体不是独立类型**：同一 PFC 区域簇内按层位分化；把它另立 cell_type 会与 [[cortical_plate_newborn_excitatory_neuron_human_fetal]] 系列重复建页[r1]。
- **成年层标记不可外推**：本图谱自陈「映射到成年层标记的能力有限」，精细 adult-like 层/型精细化出现较晚；用成年 L2/3 命名锚定本页属外推[r1]。
- **scRNA dropout 严重**：作者以 WGCNA 网络而非单基因证据做人造轨迹与状态定义[r1]。
- **轨迹与区域赋值非谱系追踪**：pseudoage/pseudolamina 为计算推断；「独立谱系」的论断基于 DEG 计数模式与过渡带位置，非克隆追踪证据[r1]。
- **免疫荧光覆盖有限**：本图谱仅少数 marker 做了蛋白层验证，不得将本页 signature 当作已验证面板。
- **采样配对性**：13 对 PFC–V1 标本，采样覆盖**不均匀**（p.c.w. 7–24）；跨龄比较须分层。

## References

- [r1] Nowakowski, T. J., Bhaduri, A., Pollen, A. A., Alvarado, B., Mostajo-Radji, M. A., Di Lullo, E., Haeussler, M., Sandoval-Espinosa, C., Liu, S. J., Velasco, S., Özemek, B., Wang, Y., Shuga, J., Kriegstein, A. R. (2017). Spatiotemporal gene expression trajectories reveal developmental hierarchies of the human cortex. Science, 358(6368), 1318-1323. 10.1126/science.aap8809 | year: 2017 | if: na | weight: 1

## Notes

- 主 context 页：[[human_fetal_cortex_pfc_v1_mge_scrna_nowakowski2017]]。
- **`parent = cortical_excitatory_pallial_lineage_emx1_human_fetal`**（背侧端脑 `EMX1+` 兴奋性谱系）—— 本页为该谱系内的**区域限制型成熟状态**锚。
- **`cl_id` 置 null**：`CL:0002609` 在 bundled Cell Ontology 表中不可解析（L1 `unknown_cl_id`），故不借用；本体锚定改由 `parent = cortical_excitatory_pallial_lineage_emx1_human_fetal` 承担（与既有谱系页写法一致）。
- **`granularity: cell_state`**：本页刻画的是「区域 × 成熟阶段」的状态，不是一个独立 cell_type。
- **`aliases` 说明**：作者本页对应的原簇标签为**未收录**（paper 未给出可稳定追溯的簇编号）；命名以 marker 组合锚定，见消歧说明。
- 待补：`KCNJ6` 的蛋白层验证（本图谱未做）；PFC 双阳表型是否延续到成年；rostro-caudal 过渡带的定位采样；`HCRTR2+` 亚板变体的定量比例。