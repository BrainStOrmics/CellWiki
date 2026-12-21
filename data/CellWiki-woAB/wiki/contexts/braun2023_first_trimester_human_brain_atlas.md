---
id: braun2023_first_trimester_human_brain_atlas
type: context
title: First-Trimester Developing Human Brain (5–14 p.c.w., Braun 2023 Atlas)
species: Homo sapiens
tissue: Brain
uberon_id: UBERON:0000955
aliases: [Braun 2023 first-trimester atlas, Human first-trimester brain atlas, 5-14 pcw human brain, Braun brain atlas]
conditions: [first_trimester_development_5_14_pcw]
---

# First-Trimester Developing Human Brain (5–14 p.c.w.)

> 人类胚胎/胎儿**妊娠后 5–14 周（p.c.w.）**脑发育先验池：26 个胚胎/胎儿、111 份独立样本、1,665,937 个高质量细胞、约 616–617 个簇、12 大类。三模态互补——解离单细胞/核 `10x 3' v2/v3` scRNA-seq 为主体，[[eel_fish_spatial]]（440 基因，3 张矢状切片）与 10x Visium（8 张切片）做空间验证[r1]。

## Spatial Compartments

- **Ventricular zone (VZ) / germinal zone**: [[radial_glia_neurogenic]] 与区域化 radial glia，`HES1+ SOX2+`，以 G1 期为主[r1]
- **Subventricular zone (SVZ)**: [[neuroblast_nhlh1_human_developing]] 与 [[neuronal_ipc_human_developing]]（EOMES/NHLH1/NEUROD4 评分，多为 S 期），位于 VZ 与 mantle 之间[r1]
- **Mantle zone / intermediate zone**: [[immature_neuron_migrating_human_fetal]]（`INA+ DAB1+ VLDLR+ DSCAM+`），5 p.c.w. 即以 `NRXN3+ STMN2+`  mantle 群体存在[r1]
- **Gliogenic zone (post-mitotic)**: 纯 glioblast（`TNC+ BCAN+`，44 簇）自 6 p.c.w. 出现，其内约一半为 [[pre_astrocyte_human_fetal]]（`AQP4+ GJA1+`，间脑/中脑/后脑为主）[r1]
- **Prosomeric framework**: 以 5 p.c.w. 参照图谱按 prosomere（神经管节段）判定解剖归属，作为区域化注释与误解剖检测的坐标[r1]
- **Spatial validation (EEL FISH / Visium)**: 3 张 EEL FISH 矢状切片 + 8 张 Visium 切片将 scRNA-seq 簇映射回解剖域（见 [[eel_fish_spatial]]）[r1]

## Cell Roster

### first_trimester_development_5_14_pcw — Neural-tube–derived (regional)
- **Proliferative / progenitor**: [[radial_glia_neurogenic]]（区域化）、[[neuroblast_nhlh1_human_developing]]（SVZ）、[[neuronal_ipc_human_developing]]（radial-glia-like `SOX2+` vs neuron-like `BCL11B+ NEUROD6+ INA+`）[r1]
- **Post-mitotic neuron**: [[immature_neuron_migrating_human_fetal]]（迁移中/未成熟）[r1]
- **Macroglia**: 纯 glioblast（`TNC+ BCAN+`，44 簇）→ [[pre_astrocyte_human_fetal]]、pre-OPC（簇 #510，`EGFR+ DLL3+`）[r1]
- **Oligodendrocyte lineage**: [[opc_regional_patterning_human_fetal]]（`PDGFRA+ OLIG1+`，8 簇 / 6,190 细胞）、[[cop_committed_oligodendrocyte_precursor_human]]（`ENPP6+ MAG+`，后脑为主）[r1]
- **Minor glial**: 脉络丛（`FOLR1+ TTR+`）、室管膜（`PIFO+ CCNO+`）[r1]
- **Regionalized lineages (索引)**: [[cortical_excitatory_pallial_lineage_emx1_human_fetal]]（`EMX1+` 皮质兴奋谱系，含次要 `RELN+` Cajal–Retzius 分支）、[[forebrain_gabaergic_radial_glia_dlx2_human_fetal]]（`DLX2+ FOXG1+ EMX1−` 神经节隆起谱系）[r1]

### first_trimester_development_5_14_pcw — Non-neural-tube–derived (region-agnostic)
- **Immune**: microglia/macrophage、monocyte 类群；**缺乏区域特异性**（非神经管起源）[r1]
- **Vascular**: 内皮细胞、pericyte 类群；**缺乏区域特异性**[r1]
- **Mesenchymal**: 成纤维样 / 脑膜样群体；**缺乏区域特异性**[r1]
- **Delta**: 随孕周（age）**上升**——neuronal IPC、immune、oligodendrocyte、vascular 组分；neurons/neuroblasts 大致恒定；**radial glia 组分下降**[r1]

## Temporal Dynamics (5–14 p.c.w.)

- **Caudal→rostral 成熟波**: radial-glia→glioblast 切换 后脑 ~7.5 → 中脑 ~9.5 → 前脑 ~10.5 p.c.w.（见 [[radial_glia_to_glioblast_switch_timing_cascade]]）[r1]
- **OPC 出芽顺序**: 后脑 ~6 p.c.w. 先行，中脑/前脑 ~8 p.c.w. 随后[r1]
- **Glioblast 异质性由「区域」而非「时间」主导**[r1]
- **区域身份保留**: region-specific RG → 中间态 → region-matched neurons / astrocytes / oligodendrocytes（见 [[regional_glial_identity_retention_human_fetal]]）[r1]
- **late vs early RG/glioblast 程序**: 728 DEGs，晚期 `TNC/HOPX/FAM107A` + ECM/黏着斑/轴突导向（见 [[radial_glia_late_early_human_fetal_program]]）[r1]

## Annotation Pitfalls

- **不均匀时间采样**: 各 p.c.w. 样本数不等；13–14 p.c.w. 覆盖不完整，14 p.c.w. 丘脑仅 1 个样本——**不得**据此断言晚期丘脑群体「缺失」[r1]。
- **误解剖（misdissection）**: 解剖取材跨越神经解剖边界（粗放取材）。作者构建**解剖来源分类器（dissection-provenance classifier）**标记误解剖细胞；例如「LGE 来源的皮质内中间神经元」被判定为取材污染而非真实迁移路径（见 [[cortical_interneuron_ganglionic_eminence_arrival_timing]]）[r1]。
- **损伤区域**: 部分样本含机械损伤区域，须按质控剔除后解读[r1]。
- **解离延迟与温度变异**: 不同样本解离延迟/温度不一致，是批次效应来源之一[r1]。
- **兴奋谱系批次效应强**: 需按 p.c.w. 用 Scanorama、跨年龄用 scVI 校正（见 [[scrna_10x_3p]]）[r1]。
- **radial glia→glioblast 边界人为**: 该二分边界被作者自陈为**任意切分**，跨页比较时不得当作离散谱系开关[r1]。
- **NHLH1 阴性作为谱系判别**: ventral forebrain GABAergic 轨迹**不表达 NHLH1**，不可把 `NHLH1+` 当作泛 neuroblast 门控套用到 GE 谱系（见 [[neuroblast_nhlh1_human_developing]]）[r1]。
- **`FOXG1−` 排除非端脑「类中间神经元」**: 间脑/丘脑/下丘脑存在 `DLX2+`/`DLX2−` 的中间神经元样细胞（`FOXD1+` 6 p.c.w.、`CALB2+` 8 p.c.w.），**不属**端脑中间神经元（见 [[cortical_interneuron_ganglionic_eminence_arrival_timing]]）[r1]。
- **供体性别**: 15 名女性供体（以 `XIST` 判定）——X 失活相关基因不得作细胞类型 marker[r1]。
- **无成熟少突胶质细胞**: 5.5–14 p.c.w. 窗口内未见成熟（髓鞘化）少突胶质细胞，COP 呈谱系停滞（见 [[cop_lineage_arrest_myelination_absence_human_fetal]]）[r1]。

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- **Assay design**: 解离单细胞/核，10x Chromium 3' v2/v3；111 份唯一样本；1,665,937 高质量细胞；616–617 簇 / 12 大类 / >600 cell states[r1]。
- **Integration**: Harmony（主）、Scanorama（按 p.c.w. 校正兴奋谱系）、scVI（跨年龄）[r1]。
- **Spatial validation**: EEL FISH 440 基因、3 张矢状切片 + BoneFight/FISHscale 簇→解剖域映射；Visium 8 张切片（见 [[eel_fish_spatial]]）[r1]。
- **Caveats（作者自陈）**: 不均匀时间采样、损伤区域、解离延迟/温度变异、粗放解剖跨边界、兴奋谱系强批次效应、radial glia→glioblast 边界任意、13–14 p.c.w. 覆盖不全、14 p.c.w. 丘脑单样本[r1]。
- 本页为 Braun 2023 全部 `cell_identity` / `feature` 页的共用上下文；跨页引用一律回指本页 [r1]。