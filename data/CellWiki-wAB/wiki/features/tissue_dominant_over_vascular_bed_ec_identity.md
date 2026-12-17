---
id: tissue_dominant_over_vascular_bed_ec_identity
type: feature
feature_kind: program
title: Tissue Context Dominance Over Vascular-Bed Type in Adult Mouse Endothelial Identity (78 subclusters group by organ, not by artery/capillary/vein)
aliases: [tissue-over-vessel principle, organ-dominant EC identity, EC tissue dominance, tissue context dominates endothelial identity]
modalities: [rna]
key_cells: [brain_endothelial_adult_mouse_pglyrp1_foxq1, adult_mouse_lung_endothelial_tmem100_foxf1, adult_mouse_liver_endothelial_gata4, adult_mouse_spleen_endothelial_gata6_nfic, adult_mouse_testis_endothelial_hoxd9_lcn2, adult_mouse_skeletal_muscle_endothelial_pparg, endothelial_arteriovenous_pseudotime_axis_adult_mouse]
---

# Tissue Context Dominance Over Vascular-Bed Type in Adult Mouse Endothelial Identity

> Kalucka 2020 的组织学组织原则：**78 个成年鼠 EC 亚簇的层级聚类按取材组织分组，而非按动脉/毛细血管/静脉分组**[r1]。与之并存的两条反直觉事实：① 成对 Jaccard 相似度仍是「同血管床跨组织 > 跨血管床同组织」；② 血管床 marker 在动脉/静脉/淋巴中高度保守，仅**毛细血管**高度组织特异（>65% 组织特异）—— 即**毛细血管是 EC 中最可塑、最被组织驯化的区室**[r1]。

## Composition / Mapping

- **分析单元**：11 组织、>32,000 QC-pass EC、**78 个亚簇**；unbiased 层级聚类（非预设床标签）[r1]。
- **聚类拓扑（层级近邻配对）**：**脑 ↔ 睾丸**、**肝 ↔ 脾**、**小肠 ↔ 结肠**、**soleus ↔ EDL ↔ 心**[r1] — 每一对都是「功能基因集相通」的组织，而非同一血管床。
- **跨组织保守 vs 组织特异的定量阈值**[r1]：
  - **动脉 / 静脉 / 淋巴**：marker 丰富且在 **>80% 组织** 中保守，**中位排名 <35** → 床身份是保守骨架。
  - **毛细血管**：**>65% 为组织特异** → 毛细血管 marker 不可跨组织搬运。
- **代谢臂复现同一拓扑**：**1,180 个代谢基因**的聚类同样按组织分组 —— 组织主导不是「结构基因附带效应」，也体现在代谢程序上[r1]。
- **SCENIC 层面的组织定义 regulon**：**Foxq1**（脑）、**Foxf1**（肺）、**Hoxd9**（睾丸）、**Pparg**（肌）、**Gata4**（肝）、**Gata6 / Nr5a1 / Nfic**（脾）[r1] → 每个组织身份各有一套组织特异 TF 程序（见各组织身份页）。
- **组织唯一 lead marker**：`Pglyrp1`（脑）、`Lcn2`（睾丸）、`Tmem100`（肺）；**≥2 组织保守**：`Fabp4`、`Aqp7`、`Nkx2-3`[r1]。
- **口径边界（重要）**：同一篇同时报告 **Jaccard 相似度在同血管床内跨组织仍高于跨血管床** —— 即「组织压过血管床」是**全簇拓扑层**的陈述，不是成对相似度层的陈述[r1]。层级聚类与成对相似度回答的是两个不同问题，必须分开记账。

## Cross-modal Behavior

- **RNA (`10x scRNA-seq`, 单管法)**：本 program 的唯一支撑模态 —— 86,766 reads/cell、93% 饱和、1,308 genes/cell；聚类 Seurat（res=1, k=10）、DE `limma`、marker rank-product、GSVA（615 条 MSigDB 血管集）、SCENIC（RcisTarget mm9）[r1]。
- **Protein (`双免疫染色`)**：仅 4 项验证（CD105/CD31 + `AQP7` / `ESM1` / `ISG15` / `MKI67`）—— **「组织压过血管床」这一组织层结论未获蛋白层验证**[r1]。
- **Spatial**：**无**。血管床拓扑（动脉→毛细血管→静脉伪时序）与组织主导分组均为 **in silico 推断**，作者自陈结论「待空间层佐证」[r1]。
- **Tabula Muris 外投影 (`scmap`)**：用 top-10 marker 成功投影 Tabula Muris 六器官 EC 与三套外部数据（Vanlandewijck 脑、He 肺、Zhao 心）；未见性别偏置；非 EC 类型中 EC marker 富集 >0.5 log2FC（**未见非 EC 污染**）[r1]。

## Specificity & Pitfalls

- **与 [[tabula_muris_endothelial_cell_crossorgan_cluster]] 不是矛盾，是不同变异轴**：Tabula Muris 的结论是「**细胞类型身份压过组织来源**」（跨器官 EC 簇 3/48，≥5 器官共聚），其变异轴为「**谱系 vs 组织**」；本页的变异轴是「**组织 vs 血管床**」（同一谱系内部）[r1]。两页并列引用时必须写明各自槽位，**禁止**互相否证。
- **禁止把「组织主导」读成「血管床 marker 无用」**：动脉/静脉/淋巴 bed marker 在 >80% 组织保守（中位排名 <35）[r1]；放弃 bed axis 会丢掉伪时序骨架（[[endothelial_arteriovenous_pseudotime_axis_adult_mouse]]）。
- **禁止用单一毛细血管 gate 跨组织注释毛细血管**：>65% 组织特异 —— 必须回落到组织身份页（脑 `Mfsd2a` 型 vs 肠 `Aqp7` 型 vs 肺 `Tmem100` 型分别建页）[r1]。
- **禁止把「组织唯一 lead marker」当单基因门控**：`Lcn2` 同时是**脑大静脉** marker，`Aqp7` 同时是**跨 ≥2 组织保守** marker —— 单基因判读必然串簇[r1]。
- **成对相似度陷阱**：若只算 Jaccard 会得出「血管床压过组织」的相反结论；引用本页必须标注统计口径（层级聚类拓扑 vs 成对相似度）[r1]。
- **组织特异 ≠ 组织唯一**：8 个跨组织共享状态（IFN、angiogenic tip、proliferating）**嵌在多个组织簇内部**，其身份在组织簇之上交叉（[[endothelial_interferon_activated_isg15_cross_tissue]]、[[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]]、[[endothelial_proliferating_mki67_li6_sp7]]）[r1]。
- **方法学限制**：11 组织、仅小鼠、LEC 单独分选（覆盖不足）、酶解+FACS 选择性丢失大型/脆弱 EC；`tissue-over-vessel` 结论在缺失的器官与空间层上未经检验[r1]。
- **与 [[organ_specific_ec_program_retention]] 互补**：该页记录的是**组织特异程序被保留**（组织程序的存续），本页记录的是**组织程序在聚类拓扑上压过血管床类型**（组织程序的排位）—— 两者同一现象的不同层，互为补页而非重复。

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5

## Notes

- **程序定义**：本页是一个 **多基因/多特征 program** 载体（非单基因 marker），承载「组织情境压过血管床类型」这一**组织原则**，并集中记录它与其反面读数（成对 Jaccard）的**口径分账**。
- **宿主 context**：[[kalucka2020_murine_endothelial_atlas]]（11 组织、>32,000 EC、78 亚簇）。
- **落地的组织身份页**：[[brain_endothelial_adult_mouse_pglyrp1_foxq1]]、[[adult_mouse_testis_endothelial_hoxd9_lcn2]]、[[adult_mouse_lung_endothelial_tmem100_foxf1]]、[[adult_mouse_liver_endothelial_gata4]]、[[adult_mouse_spleen_endothelial_gata6_nfic]]、[[adult_mouse_skeletal_muscle_endothelial_pparg]]。
- **未配套的血管床骨架页**：[[endothelial_arteriovenous_pseudotime_axis_adult_mouse]]（`Vwf` / `Vcam1` 两极的伪时序）。
- **待空间佐证**：作者明确把「tissue over vessel」列为需空间层复核的结论[r1] —— 引用时应附此限定。