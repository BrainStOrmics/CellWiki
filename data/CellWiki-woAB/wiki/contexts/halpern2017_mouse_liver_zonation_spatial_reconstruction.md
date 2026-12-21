---
id: halpern2017_mouse_liver_zonation_spatial_reconstruction
type: context
title: Mouse Liver Lobule Spatial Reconstruction — smFISH + MARS-seq Zonation Atlas (Halpern 2017; 9-layer porto-central axis, >1,500 cells, 3 populations)
species: Mus musculus
tissue: Liver
uberon_id: UBERON:0002107
aliases: [Halpern 2017 mouse liver, Mouse lobule spatial reconstruction, smFISH-MARS-seq liver zonation atlas, Lobule 9-layer coordinate system]
conditions: [fasted, normal]
---

# Mouse Liver Lobule Spatial Reconstruction (Halpern 2017)

> 小鼠**肝小叶（hepatic lobule）**的空间重建图谱：把 **smFISH 地标定位** 与 **MARS-seq 单细胞转录组** 融合，将解离后丢失的位置信息还原为沿 **门管–中央 9 层坐标轴** 的全基因组 zonation 图谱 [r1]。>1,500 个解离肝细胞，仅回收 **3 个群体**（Kupffer 细胞、内皮细胞、肝细胞）；**7,277 个表达基因中 3,496（~50%）显著 zonated**（Kruskal–Wallis q<0.2），比此前估计高约 **10 倍** [r1]。

## Spatial Compartments

- **Layer 1（pericentral / central-vein end）**: `Glul`、`Cyp2e1` 达峰 [r1]；Wnt 靶基因与 APC-KO 上调基因的峰值层（810/3,496 基因中位层 = 1）[r1]；见 [[liver_pericentral_wnt_morphogen_field_ec_source]]、[[liver_zonation_gene_set_wnt_hypoxia_ras_pituitary]]
- **Layers 2–3（midzonal, central-shifted）**: 胆酸合成中段的 `Cyp8b1` 峰值层 [r1]；见 [[liver_bile_acid_spatial_enzyme_cascade]]
- **Intermediate layers（mid-lobule）**: 非单调类基因峰值（`Hamp`/`Hamp2`、`Igfbp2`、`Mup3`、`Cyp8b1`）[r1]；见 [[liver_nonmonotonic_midlobule_zonation_program]]
- **Layer 6（periportal-shifted）**: APC-KO **下调**基因的中位层；含氧量、营养物质与激素梯度的高端 [r1]
- **Periportal pole（portal triad end）**: `Ass1`、`Asl`、`Alb`、`Cyp2f2` 达峰 [r1]；氧化磷酸化、补体/凝血级联（分泌型血浆蛋白）富集 [r1]；见 [[liver_pathway_level_zonation_kegg]]
- **Sinusoid / Space of Disse（非实质区室）**: [[endothelial_cell]]（**pericentral EC 是 Wnt 形态发生素来源**）与 [[kupffer_cell_cd163_vsig4]]；本图谱中二者**不携带地标层坐标**，仅作非实质参照群 [r1]

## Cell Roster

### fasted, normal（MARS-seq + smFISH 重建；>1,500 cells）
- **Parenchymal**: [[hepatocyte]] —— 唯一被赋予 9 层坐标的群体；地标 = pericentral `Glul`/`Cyp2e1` + periportal `Ass1`/`Asl`/`Alb`/`Cyp2f2` [r1]
- **Endothelial**: [[endothelial_cell]] —— 三个回收群体之一；pericentral 端为 Wnt 来源 [r1]
- **Myeloid (sinusoidal lumen)**: [[kupffer_cell_cd163_vsig4]] —— 三个回收群体之一，非实质空间参照 [r1]
- **Missing from this atlas**: 星状细胞、胆管细胞、T/NK/B 细胞在本 MARS-seq 数据中**未被作为独立群体报告**（FACS gate 针对肝细胞/非实质二路，且 ND filter 富集肝细胞）[r1]

## Annotation Pitfalls

- **9 层是推断坐标，不是解剖测量**：每细胞的位置由 6 个 smFISH 地标的**概率层似然**推断而来，精度随层内细胞间变异而下降，重建准确度在 **6 个地标处饱和** [r1]；见 [[smfish_single_molecule_rna_fish_landmarks]]、[[mfphosphor_landmark_positional_registration_scrnaseq_smfish]]
- **分离纯度检查**：`Ass1` 与 `Glul` 在单细胞中**互斥**，用作解离纯度的对照；`Ass1+/Glul+` 双阳细胞应视为双体/污染而非中间层肝细胞 [r1]
- **禁绝二分法**：~50% 基因 zonated 且**多为分级（graded）而非二元**，把 [[hepatocyte]] 硬切为 periportal/central 两簇会损失该轴信息 [r1]；见 [[liver_metabolic_division_of_labour_multilayer_grading]]
- **禁食状态限定**：全部测量在**禁食（fasted）**小鼠上完成；zonation 随昼夜节律与进食状态动态变化，不得当作稳态常数 [r1]
- **解离丢失语境**：位置信息在解离时被抹除，正是本图谱必须靠 smFISH 地标反推坐标的原因；跨平台套用需重新注册 [r1]
- **分选偏置**：FACS 用 ND filter 分别富集肝细胞（3 只小鼠）与非实质细胞（1 只小鼠），故「肝细胞 : 非实质」比例**不可**作组织学解读 [r1]
- **约 2/3 未解释**：3,496 个 zonated 基因中 2,314 个无法用已知四轴（Wnt / 缺氧 / Ras / 垂体激素）解释，未知形态发生素的存在必须显式保留 [r1]

## Notes

- **方法链**：smFISH 6 地标 → 每细胞层似然 → 层坐标 → 与 MARS-seq 转录组融合 → 全基因组 zonation 曲线（9 层）[r1]；平台见 [[mars_seq_single_cell_rnaseq]]
- **核心定量**：7,277 个表达肝基因中 3,496（~50%）zonated（Kruskal–Wallis q<0.2），跨越 **>4 个数量级**表达量，含低表达的 pericentral `Axin2` 与 periportal `Sox9` [r1]
- **通路层**：186 条 KEGG 通路中 **25 条**富集（q<0.1）——periportal 氧化磷酸化/补体凝血/糖异生-尿素生成 vs pericentral 外源物代谢/谷胱甘肽/胆酸合成/蛋白酶体 [r1]；见 [[liver_pathway_level_zonation_kegg]]
- **功能解读**：periportal 血浆蛋白（分泌型）合成据估计占用肝脏约 **20% 的 O₂ 消耗** [r1]
- **概念结论**：肝小叶是**连续的多层坐标系**而非二元门管/中央分区，被解读为「多样化代谢劳动的优化分配」，作者主张可推广到其他具结构的器官 [r1]
- **物种/平台对照**：本页为**小鼠 MARS-seq + smFISH**（推断坐标）；人肝 mCEL-Seq2 侧的等价记录为 [[aizarani2019_human_liver_atlas]]（hepatocyte 41% / LSEC 67% 基因 zonated），两套定量口径不同、不可直接合并计数 [r1]
- 相关 feature：[[hepatocyte_lsec_cozonation_scavenger_module]]、[[liver_pericentral_wnt_morphogen_field_ec_source]]、[[liver_nonmonotonic_midlobule_zonation_program]]、[[liver_bile_acid_spatial_enzyme_cascade]]、[[liver_metabolic_division_of_labour_multilayer_grading]]
- **Conflict status**：本批为单篇文献入库，与既有 `[r1]`（人肝图谱 Aizarani 2019）在「zonation 为连续轴、非亚型」上方向一致，无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目；唯**物种与平台差异**（小鼠 9 层推断坐标 vs 人 SOM+dpt、50% 泛肝基因 vs 41% 肝细胞基因）须在引用时显式限定。

## References

- [r1] Halpern, K. B., Shenhav, R., Matcovitch-Natan, O., Toth, B., Lemze, D., Golan, M., Massasa, E. E., Bayd, R., Landen, S., Moor, A. E., Brand, L., Itzkovitz, S., & Amit, I. (2017). Single-cell spatial reconstruction reveals global division of labour in the mammalian liver. Nature, 542(7641), 352-356. 10.1038/nature21065 | year: 2017 | if: 50.5 | weight: 46