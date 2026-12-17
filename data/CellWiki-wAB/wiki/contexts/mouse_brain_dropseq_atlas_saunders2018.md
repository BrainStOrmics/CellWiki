---
id: mouse_brain_dropseq_atlas_saunders2018
type: context
title: Adult Mouse Brain Drop-seq Cell Atlas (Saunders 2018; 9 regions, 690,207 cells, 565 subclusters)
species: Mus musculus
tissue: Brain
uberon_id: UBERON:0000955
aliases: [Saunders 2018 mouse brain atlas, DropViz 690,207 cells, 9-region adult mouse brain Drop-seq atlas, 565 subclusters, 601 biological ICs]
conditions: [adult, normal]
---

# Adult Mouse Brain Drop-seq Cell Atlas (Saunders 2018)

> 成年（**P60–70**）雄性 C57BL/6N 小鼠脑的 **9 个解剖区域** Drop-seq 图谱：**690,207 个细胞**，经 **ICA 独立成分分解**剔除 **1,157 个技术 IC**、保留 **601 个生物学 IC**，再经基于图的网络聚类得到 **565 个亚簇（subcluster，其中 323 个为神经元）**。本页是 Saunders 2018 全部 `cell_identity` / `feature` / `assay` 页的**母 context**：只记录取材架构、空间分区、先验细胞池与群体变化，marker 表归各细胞身份页。

## Spatial Compartments

### 取材与样本架构
- **9 个解剖区域**（每区独立取样、独立解离）：**皮层（cortex）、海马（hippocampus）、纹状体（striatum）、苍白球/基底节区（pallidum/GP）、中脑（midbrain）、小脑（cerebellum）、丘脑（thalamus）、后脑/延髓–脑桥、嗅球（olfactory bulb）**[r1]。
- **动物与时期**：**P60–70 成年雄性 C57BL/6N**，每区 2–3 只动物的混合样本；整套数据为**正常稳态**（无疾病/损伤/干预模型）[r1]。
- **平台**：**Drop-seq 液滴 scRNA-seq**（见 [[drop_seq_mouse_brain_saunders2018]]）[r1]。
- **降维与聚类架构**：**ICA（独立成分分析）→ 人工剔除技术 IC（1,157 个）→ 保留 601 个生物学 IC → 基于图的网络聚类 → 565 个亚簇**[r1]。IC 是本文的核心分析单元（见下文 Annotation Pitfalls：IC 编号不等于簇编号）。
- **跨模态/外部验证**：**smFISH（多重单分子原位杂交）** 与**独立的 28,194 核 snRNA-seq 队列**（见 [[snrna_seq]]）用于验证 Neurofilament IC、纹状体 SPN 三轴等结论；另有 **Allen Mouse Brain Atlas ISH** 作为组成比例的对照基准[r1]。

### 区域 → 讨论单元映射（cluster 编号）
- **cluster 1** = 苍白球/无名质 **胆碱能（GP/NB）**，218 细胞[r1]。
- **cluster 2** = **GPe**（外侧苍白球），n = 11,103[r1]。
- **cluster 3** = **SNr**（黑质网状部），n = 10,049[r1]。
- **cluster 4** = **VTA/SN 多巴胺能**，919 细胞[r1]。
- **cluster 10 / 11 / 13** = 纹状体 **SPN 三轴**（dSPN / iSPN / eccentric SPN）[r1]。
- **血管-壁细胞-成纤维样细胞**构成独立的非神经元大类（见 Cell Roster）[r1]。

## Cell Roster

### 各区共同大类（每区 8–11 个大类）
- **神经元**：[[neuron]]（各区占比最高；谷氨酸能 与 GABA 能两侧，见 [[cortical_excitatory_regionalization]]）[r1]
- **星形胶质细胞**：[[astrocyte]][r1]
- **小胶质/巨噬**：[[microglia]]（与 border-associated macrophage 合并记作 microglia/macrophage 大类）[r1]
- **少突胶质细胞**：[[oligodendrocyte]][r1]
- **少突胶质前体（polydendrocyte/OPC）**：[[oligodendrocyte]] 页内 OPC 状态[r1]
- **内皮细胞**：[[endothelial_cell]]（n = 16,248；亚状态见下）[r1]
- **成纤维样细胞（fibroblast-like）**：[[fibroblast]]（n = 1,587；亚状态见下）[r1]
- **壁细胞（mural）**：[[pericyte]] + [[brain_mural_sma_acta2_cell]]（n = 4,713）[r1]

### 海马独有补充大类
- **脉络丛细胞**（choroid plexus，`Ttr+`）与**室管膜细胞** [[ependymal_cell]]（`Foxj1+`）[r1]
- **成年神经发生类**：齿状回/室下区神经母细胞，见 [[neuroblast_postnatal]][r1]

### 血管与脑膜间质（本篇的异质性重点）
- **壁细胞（n = 4,713；7 亚簇 / 7 IC）**：毛细血管 [[pericyte]]（IC 13 的最强周细胞 marker `Vtn`；周细胞富集 `Kcnj8`/`Abcc9`/`Art3`）与 [[brain_mural_sma_acta2_cell]]（`Acta2+`）。**`Rgs5` ↔ `Acta2` 是连续梯度而非类别切分**；1 号簇共表达 `Rgs5` + `Acta2`，以 `Aldh1a1` 标记，属**周细胞→SMA 过渡态**[r1]。
- **成纤维样细胞（n = 1,587；7 亚簇）**：**转运型** [[brain_fibroblast_like_transport_slc38a2]]（亚簇 4,5：`Slc38a2`/`Slc4a10`/`Slc26a2`/`Slc47a1`/`Fxyd5`/`Atp1b1`；亚簇 6 偏皮层/海马）与 **ECM 型** [[brain_fibroblast_like_ecm_collagen]]（亚簇 1–3：`Col4a1`/`Col4a2`/`Col15a1`；亚簇 3 另加 `Col1a1`/`Col3a1`；偏基底节/丘脑）[r1]。
- **内皮细胞（n = 16,248；7 亚簇）**：[[endothelial_tm4sf1_slc38a5_a_v_gradient]]（动脉 IC 5, 20 ↔ 静脉 IC 3, 12 的**连续互倒梯度**，`Tm4sf1`/`Slc38a5`）；[[endothelial_cytl1_arterial_remodeling]]（亚簇 6：`Cytl1` 唯一表达 + 动脉 `Bmx` + 重塑基因 `Mgp`/`Fbln5`/`Eln`/`Igfbp4`/`Clu`）；[[endothelial_interferon_antiviral_isg_state]]（IC 10：跨血管类型的干扰素/抗病毒状态）[r1]。

### 基底节（GPe / SNr / GP–NB 胆碱能）
- **GPe（cluster 2, n = 11,103）**：8/25 个亚簇与 VP 共享；原型的快速放电 **`Pvalb+`** 群（2–14、2–13，其中 2–13 以 `Scn4b`/`Kcnc3` + `Grem1` 区分）；arkypallidal 慢放电 **`Penk`/`Foxp2+`**（2–19）；未定性的 `Elfn1`/`Grik3` 群（2–17）[r1]
- **SNr（cluster 3, n = 10,049）**：6/19 个亚簇；相关成对 `Sema3a`/`Adarb2`（3–18/3–19）与 `Pax5`/`Pou6f2`（3–17/3–13），以 `Kcnc3`/`Kcna1`/`Tmem132c`/`Pou3f1` 分开；`Slc17a6±` 谷氨酸能群（3–12）；`Gad2+`/`Pvalb−`/`Zfpm2`/`Sox14`/`Cplx3` 群（3–2）[r1]
- **多巴胺能（cluster 4, 919 细胞；9 亚簇）**：SN/VTA，**存在区域极化**（dorsal VTA IC 10 vs ventral IC 12）[r1]
- **胆碱能（cluster 1, 218 细胞；2 亚簇）**：GP/NB，**无空间信号**，仅显示 Neurofilament 样 IC 4[r1]

### 纹状体 SPN 三轴
- **dSPN** [[striatal_spn_dSPN]]（cluster 10, n = 30,835；`Drd1+`）与 **iSPN** [[striatal_spn_iSPN]]（cluster 11, n = 25,305；`Adora2a+`）相差 **68 个 DEG**；patch 约占各 10%，泛 patch 用 `Tac1`/`Pdyn`/`Tshz1`，**iSPN-patch 用 `Asic4`，dSPN-patch 用 `Necab1`**[r1]
- **第三条轴**：[[striatal_eccentric_span_espn]]（eSPN，cluster 13, n = 2,744；约占 `Ppp1r1b+` SPN 的 **4.5%**），共表达 `Ppp1r1b`、`Adora2a`、`Drd1`，与 dSPN+iSPN 相差 **110 个 DEG（多于 dSPN–iSPN 之间的差异）**，空间上**与其它 SPN 混杂**、属投射神经元而非中间神经元[r1]
- **超稀有 13–5 亚型**：`Adora2a±`/`Th±`/`Npffr1+`，约 **0.3% SPN（n = 88）**——提示亚纹状体层面的隐藏复杂度[r1]

### 群体变化 Delta（群体比例与采样偏置）
- **神经元过度代表**：图谱中神经元占 **0.76**，而组织学（ISH）估计为 **0.51**[r1]
- **抑制性比例被放大**：GABA : 谷氨酸比 **11 : 1**，ISH 基准为 **5.1 : 1**；其中 **`Vip+` 过度**、**`Pvalb+`/`Sst+` 不足**——归因为转录本丰度/细胞活性的**取材偏置**（见 Annotation Pitfalls）[r1]
- **区域差异的层级**：谷氨酸能神经元的区域特化最强（区域特异 IC、亚簇丰度偏斜、DEG 数均最大），GABA 能与非神经元大类远弱（见 [[cortical_excitatory_regionalization]]）[r1]

## Annotation Pitfalls

- **IC 编号 ≠ 亚簇编号**：本文的 **IC（independent component）是 ICA 分析单元**，与 565 个网络聚类亚簇不是同一编号体系；正文中「IC 13 编码周细胞–SMA 区分」「IC 10 跨血管类型」「IC 4 = Neurofilament 样」等表述**不可**与亚簇编号互换[r1]。
- **`Rgs5` ↔ `Acta2` 是梯度不是二分**：壁细胞被 IC 13 分为周细胞 vs SMA，但 `Acta2` 强度随动脉/静脉而变、且 1 号簇 `Rgs5+Acta2+`；**不得把 `Acta2+` 直接读作 SMA 细胞身份**，需结合 `Aldh1a1` 过渡态与 `Vtn`/`Kcnj8`/`Abcc9`[r1]。
- **组成比例不得直接用**：GABA:Glu 11:1 vs ISH 5.1:1、神经元 0.76 vs 0.51、`Vip+` 过度 + `Pvalb+`/`Sst+` 不足——**任何利用本篇做「群体比例」结论的分析必须先做此偏置校正**；仅可用于簇的**相对丰度偏斜**（见下条）[r1]。
- **无空间坐标**：本篇是**解离液滴 scRNA-seq**，区域归属来自**取样区域标签**而非空间转录组；「空间混杂/空间极化」（如 eSPN 与其它 SPN 混杂、VTA 背腹极化）均依据原区域的切片 smFISH/ISH 复核，不是本篇的坐标信息[r1]。
- **胆碱能群（cluster 1）的阴性结果**：仅 218 细胞、2 亚簇、**无空间信号**、只有 Neurofilament 样 IC 4——「无结构」应读作**统计效力受限**而非生物学同质性证明[r1]。
- **非神经元大类粒度为「类」级**：内皮/成纤维/壁细胞的 7 亚簇是基于 IC 的再分，跨类比较（如内皮亚簇 vs 成纤维亚簇）须以 IC 而非簇编号为轴[r1]
- **无配对蛋白/染色质**：本篇为单模态 Drop-seq scRNA-seq，**不能**作为蛋白阳性证据引用（见 [[drop_seq_mouse_brain_saunders2018]] 的 Detection Biases）[r1]

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular Diversity and Specializations among the Cells of the Adult Mouse Brain. Cell, 174(4), 1015-1030.e16. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 本页为 **Saunders 2018 母 context**：所有由本篇派生的 `cell_identity`（[[pericyte]]、[[brain_mural_sma_acta2_cell]]、[[brain_fibroblast_like_transport_slc38a2]]、[[brain_fibroblast_like_ecm_collagen]]、[[endothelial_tm4sf1_slc38a5_a_v_gradient]]、[[endothelial_cytl1_arterial_remodeling]]、[[endothelial_interferon_antiviral_isg_state]]、[[striatal_spn_dSPN]]、[[striatal_spn_iSPN]]、[[striatal_eccentric_span_espn]]）、`feature`（[[neurofilament_ic_fast_firing_program]]、[[nAChR_subunit_coexpression_blocks]]、[[vgkc_vgnc_fast_firing_channel_module]]、[[cortical_excitatory_regionalization]]）与 `assay`（[[drop_seq_mouse_brain_saunders2018]]）均挂接到本页。
- **与 [[mouse_nervous_system_cell_atlas_zeisel2018]] 的分工（同一物种、不同队列）**：Zeisel 2018 为 **10x Chromium 3'**、**19 区域 / 133 样本**、**cytograph 265 簇、160,796 策展细胞**，含 PNS（DRG/交感/肠神经）与发育期 P12–30；本篇为 **Drop-seq**、**P60–70 成年**、**9 区、565 亚簇、690,207 细胞**、仅 CNS。**两篇的簇编号与命名体系互不通用**（详见 [[mouse_nervous_system_cell_atlas_zeisel2018]] 的 Annotation Pitfalls）。
- **跨队列一致性提示（待后续整合）**：本篇「GABA : Glu 采样偏置」与 Zeisel 2018「星形胶质被低估、Purkinje 欠采样」属同类取材偏置问题；在两页各自保留其自陈 caveat，不互相覆盖（见 contradictions.md）。
- 相关表：[[vglut1_vglut2_regional_transition]]（VGLUT1/VGLUT2 的 AP 边界，可作为本篇区域分层的外部参照）。