---
id: mouse_embryonic_brain_development_lamanno2021
type: context
title: Mouse Embryonic Brain Developmental scRNA-seq Atlas (La Manno 2021; E7-E18, 292,495 cells, 942 clusters)
species: Mus musculus
tissue: Brain
uberon_id: UBERON:0000955
aliases: [La Manno 2021 developing mouse brain atlas, Mouse embryonic brain atlas E7-E18, 942-cluster developmental atlas]
conditions: [embryonic, gastrulation, neurulation, neurogenesis, gliogenesis, glioblastoma_comparison]
---

# Mouse Embryonic Brain Developmental scRNA-seq Atlas (La Manno 2021)

> 小鼠胚胎脑发育的连续时间窗图谱：**96 个样本、292,495 个高质量细胞、942 个簇**，覆盖 **E7–E18**（CD-1 小鼠），以 10x Chromium v1 液滴 scRNA-seq 为主模态，**HybISS 119 基因原位测序（E10.5）** 与 **Voxhunt → Allen Developing Mouse Brain ISH（E11/E13）** 为空间锚点。本页只记录空间分区、注释先验池与群体结构逻辑；marker 全部归各 `cell_identity` 页。

## Spatial Compartments

### 样本与时间窗
- **96 个样本 / E7–E18 连续取样**：覆盖原肠胚形成（E7–E8）→ 神经胚形成 → 神经发生 → 胶质发生（E12–E16）[r1]。
- **深度**：平均 **5,766 UMI / 1,934 基因** 每细胞；**< 2,000 UMI 的细胞被剔除**；**血液污染簇整体移除**（红细胞/血细胞污染另置于断开 islet，见下）[r1]。
- **空间锚点 ①**：**HybISS**（见 [[hybiss_in_situ_sequencing]]）119 基因靶向原位测序，E10.5 切片上解析出 **40 个胚胎 territor（区域）**，每个区域具独特的信号/pattern 基因组合[r1]。
- **空间锚点 ②**：**Voxhunt** 计算映射到 **Allen Developing Mouse Brain ISH（E11 / E13）** 三维体素，用于正交校验基因的时空位置（如 `Emx1→Eomes→Tbr1→Satb2` 时序）[r1]。

### 分区轴（胚胎 Axes）
- **前后轴 (AP) 与背腹轴 (DV)**：最早期的神经上皮并非均质板，而是**区域性化干细胞池的马赛克**——12 个 NEpit 簇共享干细胞模块、按 octant（八分区）分化出不同 positional 基因集（见 [[neuroepithelial_octant_spatial_divergence]]）[r1]。
- **中线区室（midline）**：`NEpitML`（中线）与中线两侧的组织者群体分离；**继发组织者**分泌形态发生素（Shh 腹侧 vs Wnt/Bmp 背侧，见 [[secondary_organizer_morphogen_repertoire]]）[r1]。
- **前后向时序梯度**：早期神经母细胞（ENbl）富集**中脑/后脑**特征、端脑基因低 → **最先诞生的神经元出现在后方**，这是「神经发生起始顺序」的空间-统计读法[r1]。

### 断开 islet（非神经上皮支）
- 嵌入图上存在**与神经上皮流形不相连的非神经上皮 islet**：**microglia**、**erythrocytes**（原始 vs 定向红细胞生成各为独立 islet）、**vascular cells**——这些**非神经谱系**不得并入神经上皮流形[r1]。

## Cell Roster

### E7–E9 · 原肠胚/神经胚期
- **Primitive streak（原条）**: `Pou5f1+`, `T+`（brachyury）——原肠胚形成阶段原始条带细胞[r1]
- **Non-neural lineage-restricted progenitors**: `Foxa2+`, `Krt8+`——非神经限制性前体[r1]
- **Early neuroepithelial**: [[neuroepithelial_early_embryo]]（12 簇 NEpit 家族；`Fez1+ Sox3+ Pax6+ Pdzph1+`）[r1]
- **Neuromesodermal progenitor**: [[neuromesodermal_progenitor]]（`Cdx1+ Cdx4+` + caudal Hox；后方生长引擎）[r1]

### E8–E11 · 继发组织者与早期神经元
- **Shh+ 腹侧组织者**: [[secondary_organizer_shh_ventral]]（下丘脑底板 / ZLI / 中脑底板）[r1]
- **Wnt/Bmp+ 背侧组织者**: [[secondary_organizer_wnt_bmp_dorsal]]（cortical hem / roof plate / 中脑与菱脑 roof plate）[r1]
- **Fgf 边界诱导者**（3 簇）与 **Neuregulin antihem 组织者**（2 簇，出现较晚）[r1]
- **Early neuroblast**: [[early_neuroblast_nhlh]]（`Nhlh1+ Nhlh2+`；早生、后方为主）[r1]

### E12–E16 · 神经发生 → 胶质发生
- **Neurogenic radial glia**: [[radial_glia_neurogenic]]（`Neurog2+ Dlx2+`；**区域身份保留**，约 89% 细胞周期基因在此富集）[r1]
- **Glioblast**: [[glioblast]]（`Tnc+ Egfr+ Olig1+ Olig2+ Aqp4+ Stat3+`；与放射状胶质的对比涉及约 **6,000 个基因**，为胚胎脑最大的转录转变，见 [[glioblast_radial_glia_transition_program]]）[r1]
- **Pre-OPC（最早胶质生成态，E12–E13）**: [[pre_opc_early_gliogenic]]（`Egfr+ Dll1+ Dll3+ Dll4+ Olig1+ Olig2+ Crlf1+`）[r1]
- **Astrocyte**（约 E15 首现，`Gfap+ Agt+ Aqp4+`）→ 见 [[astrocyte]]；成熟少突胶质谱系 → 见 [[oligodendrocyte]]（OPC 谱系**丢失区域身份**，见 [r1] 与 [[glioblast_radial_glia_transition_program]]）[r1]

### E11–E18 · 神经元谱系
- **Cortical excitatory pseudolineage**: [[cortical_excitatory_pseudolineage]]（`Emx1 → Eomes → Tbr1 → Satb2`；Allen ISH 正交定时）[r1]
- **Forebrain GABAergic lineage**: [[forebrain_gabaergic_lineage]]（`Dlx2+` 放射状胶质来源；**`Nhlh1` 阴性**）[r1]
- **Pan-neuronal neuroblast state**（全谱系，除胶质）：`Nhlh1+ Nhlh2+ Ebf1+ Ebf2+ Ebf3+`；端脑 GABA 谱系为例外[r1]

### 非神经与脑膜谱系
- **Meningeal VLMC / brain fibroblast-like**: [[meningeal_vlmc_neural_crest]]（颅神经嵴来源；E8–E10 出现、E10–E16 分化；形成 **pia** 与 **arachnoid** 两层）— 该页挂接在既有 [[vlmc_meningeal_fibroblast]] 之下[r1]
- **Microglia** → [[microglia]]；**Vascular/endothelial** → [[endothelial_cell]]（在断开 islet 中）[r1]

### 群体结构 Delta
- **簇数**：**942 个簇**，其中神经上皮系 **12 个 NEpit 簇**、组织者系 **13 个**（4 Shh-ventral + 4 Wnt/Bmp-dorsal + 3 Fgf + 2 Neuregulin）[r1]。
- **末端神经元极少**：92% 的簇在 E18 时尚未产生末端/终末分化的神经元，大多数簇为前体/神经母细胞，故「发育终点」应读作仍在进行的过程[r1]。
- **转录组复杂度随时间下降**——除最成熟神经元簇外，**每细胞 RNA 含量随发育年龄下降**，而 **unspliced RNA 比例在 post-mitotic 细胞中升高**[r1]。
- **红细胞 islet**：**极高 UMI / 极低基因数** 的强偏斜（原始 vs 定向红细胞生成各一簇）[r1]。

## Annotation Pitfalls

- **注释为规则驱动、非人工逐簇**：簇名由 **Cytograph trinarization（基因 +/- 定义规则）** 自动指派，属**可复现但非人工精审**的注释；引其簇名须保留该来源限定[r1]。
- **Doublet 过滤非标准**：使用**修改版 DoubletFinder**（**簇平均 doublet 分数 > 0.3** 才剔除簇/细胞），与常规 Scrublet 阈值不可直接比较；见 [[computational_cell_gating_scrna]] 的阈值段[r1]。
- **UMI 阈值**：**< 2,000 UMI 的细胞被排除**——这一阈值比常规 `<200 基因` 门控更严，浅测深度细胞（如后期小型神经母细胞）可能被系统性丢弃，比例分析须注意[r1]。
- **血液污染簇整体移除**：血细胞相关簇被移除，但胎肝/造血来源信号可能残留；红细胞 islet 与免疫细胞 islet 的存在提示**不得把 islet 当作神经上皮流形的分支**[r1]。
- **tSNE 仅用于可视化**：**perplexity = 150、exaggeration = 1.5**；**不得**从 tSNE 相邻/距离读出生理关系（尤其 islet 的「断开」是技术现象而非生物学隔离）[r1]。
- **unspliced 比例是状态信号，不是质量信号**：post-mitotic 细胞 unspliced 比例升高属生物学，不应作为阈值剔除依据[r1]。
- **跨模态限度**：本篇主模态为 10x Chromium 3' 液滴 scRNA-seq（见 [[scrna_10x_3p]]），**无配对蛋白/染色质**；HybISS 仅 119 基因、仅 E10.5。引用 marker 不得写作蛋白阳性证据[r1]。
- **发育时点不均衡**：E7–E8 细胞数最少（原条/原肠胚期），跨时点比例比较须按时间窗分层，不能全局比较簇丰度[r1]。

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- **母页关系**：本页为**胚胎期**小鼠脑 master context； adolescent/adult 期小鼠全神经系统图谱见 [[mouse_nervous_system_cell_atlas_zeisel2018]]（P12–30，265 簇）。两页共用 cytograph 聚类与 trinarization 注释传统，簇命名可直接迁移[r1]。
- **Glioblastoma 对照（本页的肿瘤学外延）**：5 例 GBM + 1 例间变性星形细胞瘤 mapped 到 942 发育簇 + 265 青少年簇的组合参考；非整倍体肿瘤细胞匹配**胚胎**前体（放射状胶质/神经母细胞），整倍体基质匹配**成年**类型（唯血管匹配胚胎血管型）。详见 [[aneuploid_embryonic_euploid_adult_tumor_reference_mapping]][r1]。
- **RNN geodesic 伪时序树**：以早期 NEpit 为根，pia/arachnoid 由颅神经嵴下行，星形胶质与 OPC 由**不同但相近**的放射状胶质下行[r1]。
- 本页不含 marker 表：所有 `+gene`/`-gene` 判据请回到对应 `cell_identity` 页；空间分辨请回到 [[hybiss_in_situ_sequencing]] 与 Voxhunt→Allen ISH[r1]。