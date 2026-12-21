---
id: kalucka2020_murine_endothelial_atlas
type: context
title: Murine Endothelial Cell Single-Cell Transcriptome Atlas (Kalucka 2020; 11 tissues, >32,000 ECs, 78 subclusters)
species: Mus musculus
tissue: Multi-tissue
uberon_id: null
aliases: [Kalucka 2020 EC atlas, Murine EC atlas, Mouse endothelial cell atlas, 11-tissue EC atlas, vibcancer EC atlas, ec-atlas]
conditions: [normal]
---

# Murine Endothelial Cell Single-Cell Transcriptome Atlas (Kalucka 2020)

> 成年健康小鼠 **11 组织 / >32,000 EC / 78 亚簇** 的血管内皮细胞单管 10x scRNA-seq 先验池。核心组织学结论：**层级聚类按取材组织而非血管床排序** —— 组织情境压过动脉/毛细血管/静脉身份[r1]（见 [[tissue_dominant_over_vascular_bed_ec_identity]]）。

## Spatial Compartments

- **Blood–tissue barrier beds (brain, testis)**: 跨膜转运程序（葡萄糖 `Slc2a1`、氨基酸 `Slc3a2/Slc7a5`、脂肪酸 `Bsg`）为富集基因集；两组织在层级聚类中互为最近邻[r1] → [[brain_endothelial_adult_mouse_pglyrp1_foxq1]], [[adult_mouse_testis_endothelial_hoxd9_lcn2]]
- **Choroid plexus (brain B9, 1.4%)**: 该页唯一被作者点名的**血—组织屏障例外** —— 有孔型、`Plvap+ Esm1+`，不参与 BBB 转运程序[r1] → [[brain_choroid_plexus_fenestrated_capillary]]
- **Scavenging / immunoregulatory beds (liver, spleen)**: GSVA 富集清除与免疫调节；脾明确富集**胆固醇代谢**；两组织互为聚类最近邻[r1] → [[adult_mouse_liver_endothelial_gata4]], [[adult_mouse_spleen_endothelial_gata6_nfic]]
- **Gut vascular barrier (small intestine, colon)**: 基底膜/胶原沉积、VEGF 信号、EC 迁移基因集；SI↔colon 互为最近邻[r1] → [[intestinal_capillary_aqp7_cd36_fabp5]], [[intestinal_vein_madcam1_ackr1_hev_like]]
- **Oxidative beds (heart, soleus, EDL)**: 膜转运 + 氧化还原稳态 + 脂质摄取/代谢；soleus↔EDL↔heart 互为最近邻[r1] → [[adult_mouse_skeletal_muscle_endothelial_pparg]]
- **Immune-surveillance bed (lung)**: 免疫调节 + **MHC class II** + cAMP 代谢[r1] → [[adult_mouse_lung_endothelial_tmem100_foxf1]]
- **Conduit pole (large arteries / large veins, all tissues)**: 轨迹两极共享 `Vwf`/`Vcam1`；大型管腔 EC 在动脉/静脉/淋巴床中为**保守 marker 密集**群体（>80% 组织、中位排名 <35）[r1] → [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]]
- **Kidney**: 干扰素激活信号为最富集基因集[r1] → [[endothelial_interferon_activated_isg15_cross_tissue]]

## Cell Roster

### normal（全库 78 亚簇按功能身份归并；聚类前缀 b/c/h/K/L/SI/So/EDL/T/Sp 见各页 aliases）

- **跨组织血管床轴（bed-conserved）**:
  - [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]] — 动脉 → 毛细血管 → 静脉 伪时序主干（`Vwf`/`Vcam1` 两极）
- **组织主导身份（organ-dominant；顶层聚类轴）**:
  - [[brain_endothelial_adult_mouse_pglyrp1_foxq1]]（`Pglyrp1`-unique, Foxq1）
  - [[adult_mouse_testis_endothelial_hoxd9_lcn2]]（`Lcn2`-unique, Hoxd9）
  - [[adult_mouse_lung_endothelial_tmem100_foxf1]]（`Tmem100`-unique, Foxf1）
  - [[adult_mouse_liver_endothelial_gata4]]（Gata4）
  - [[adult_mouse_spleen_endothelial_gata6_nfic]]（Gata6 / Nr5a1 / Nfic）
  - [[adult_mouse_skeletal_muscle_endothelial_pparg]]（Pparg）
- **组织特化亚状态（organ-restricted substates）**:
  - [[brain_choroid_plexus_fenestrated_capillary]]（B9, 1.4%，血—组织屏障例外）
  - [[intestinal_capillary_aqp7_cd36_fabp5]]（C5/SI4，5.6–23.2%，`Prox1− Pdpn−`）
  - [[intestinal_vein_madcam1_ackr1_hev_like]]（C6/SI5，4.7–5.0%，HEV 样）
- **跨组织共享状态（cross-tissue states；出现在多个组织簇内）**:
  - [[endothelial_interferon_activated_isg15_cross_tissue]]（B8/EDL5/H6/So6/Sp6，1.7–11.6%）
  - [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]]（K7/H7/EDL6/So7/T6，2.1–11.1%）
  - [[endothelial_proliferating_mki67_li6_sp7]]（Li6 1.4%、Sp7 0.6%）

### 谱系索引（不在本页重复 marker 表）
- **血 vs 淋巴**：本 atlas 的 LEC（`Prox1+ Lyve1+`）**另行分选、单独成库**，不进入 78 个血血管亚簇的聚类[r1] → [[endothelial_cell]], [[endothelial_lyve1_lymphatic]]
- **外源参照**：本页可作 Tabula Muris 六器官（肝、心、脑、肾、后肢肌、肺）与三套外部数据（Vanlandewijck 脑、He 肺、Zhao 心）的 **scmap** 注释参考[r1] → [[tabula_muris_endothelial_cell_crossorgan_cluster]], [[tabula_muris_brain_endothelial_heterogeneous]]

## Annotation Pitfalls

- **【核心坑】「组织优先于血管床」不可读成「血管床 marker 不存在」**：**Jaccard 相似度在「同血管床跨组织」仍高于「跨血管床同组织」**，但 78 亚簇的**层级聚类**按组织分组[r1]。两个陈述层级不同（成对相似度 vs 全簇拓扑），引用时必须分开写，见 [[tissue_dominant_over_vascular_bed_ec_identity]]。
- **毛细血管是唯一「组织特异性 >65%」的床**：动脉/静脉/淋巴的 marker 在 >80% 组织中保守，毛细血管多为组织特异的（>65% 阈值）—— 因此**不得用统一的毛细血管 gate 跨组织注释毛细血管**，须回到各组织身份页[r1]。
- **命名陷阱**：作者用 **"capillary-arterial" = arteriolar**、**"capillary-venous" = venular**；勿把它读成「毛细血管的一部分」而与本表 arteriole/venule 并列另立子簇[r1]。
- **`Lcn2` 双重身份**：既是**睾丸组织唯一 lead marker** 又是**脑大静脉 marker** —— 组织-lead marker 与床-lead marker 语义重叠，不可单基因判睾丸身份[r1]。
- **`Aqp7` 双重身份**：既是肠 `Aqp7+` 毛细血管亚簇的 lead marker，又是跨 ≥2 组织保守 EC marker（连同 `Fabp4`、`Nkx2-3`）；判肠亚簇须联合 `Tcf15/Cd36/Fabp5`[r1]。
- **`Aqp7+` 肠毛细血管不是乳糜管**：`Prox1− Pdpn−` 明确排除 lacteal；「有代谢摄取程序 + 形态像淋巴」的误判是典型陷阱[r1]。
- **性别偏置检查**：subcluster 表型分配未见性别偏置；非 EC 的 Tabula Muris 类型中 EC marker 相对富集 >0.5 log2FC（即**未见非 EC 污染证据**）[r1]。
- **【限制】蛋白层证据仅 4 个**：CD105/CD31 双染 + `AQP7`/`ESM1`/`ISG15`/`MKI67` —— 其余身份全部为**转录组单一模态**（SCENIC regulon 与 GSVA 亦为转录组派生）[r1]。
- **【限制】床定位为 in silico**：artery→capillary→vein 的伪时序为转录相似度排序，**无空间原位验证**；「组织压过血管床」结论亦待空间层佐证[r1]。
- **【限制】取材与分选损失**：酶解 + FACS 对脆弱/大体积 EC（如大型动脉）有选择性丢失，且覆盖仅限 **11 个组织**（非全身）—— 缺失组织的读数**不得**当作阴性生物学结论[r1]。
- **【限制】LEC 覆盖不足**：LEC 单独分选但覆盖不足（其转录组跨组织较稳定仍被报告）；本页的 78 亚簇**不描述 LEC** [r1]。

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5

## Notes

- **平台与 QC**：10x Genomics 单管法 scRNA-seq；39,182 测序 / **32,567 通过 QC（83%）**；平均 86,766 reads/cell、93% 饱和度、1,308 genes/cell[r1]。
- **门控**：`Pecam1(CD31) + Cdh5(VE-cadherin)` 正向选择；排除 `Acta2`（SMC）、`Col1a1`（成纤维）、`Hba-a1/Hba-a2/Hbb-bs`（RBC）、`Pdgfrb`（周细胞）、`Ptprc`（CD45）[r1]。
- **分析**：Seurat graph-based 聚类（res=1, k=10）；`limma` DE；rank-product marker；GSVA（**615** 条 MSigDB 血管基因集）；SCENIC（RcisTarget **mm9**，各组织约 835 细胞）；pseudotime[r1]。
- **代谢臂**：**1,180 个代谢基因**复现同一组织聚类；组织内床特异代谢基因（脑 `Alpl` 动脉 / `Glul` 毛细血管 / `Car4` 静脉；肝 `Nt5c3` 动脉 / `Aass` 毛细血管 / `Ptgs1` 静脉）[r1]。
- **组织唯一 lead marker**：`Pglyrp1`（脑）、`Lcn2`（睾丸）、`Tmem100`（肺）；**≥2 组织保守**：`Fabp4`、`Aqp7`、`Nkx2-3`[r1]。
- **组织定义 regulon（SCENIC）**：Foxq1（脑）、Hoxd9（睾丸）、Foxf1（肺）、Pparg（肌）、Gata4（肝）、Gata6/Nr5a1/Nfic（脾）[r1]。
- **层级近邻配对**：脑↔睾丸、肝↔脾、SI↔结肠、soleus↔EDL↔心[r1]。
- **公开工具**：`vibcancer.be/software-tools/ec-atlas`[r1]。
- **与既有 EC 页的关系（本批均为 UPDATE 交叉引用，未新建重复兄弟页）**：[[endothelial_cytl1_arterial_remodeling]]（脑大动脉 `Fbln5/Cytl1`）、[[endothelial_ackr1_hev_like]]（肠 `Madcam1+` 静脉为该 HEV 样身份的成年鼠组织特异实例）、[[endothelial_interferon_antiviral_isg_state]]、[[endothelial_tip_cxcr4_angiogenic]]、[[endothelial_esm1_tumor_angiogenic]]、[[endothelial_capillary_tmem100_scavenging]]、[[endothelial_artery_col1a1_activated]] / [[endothelial_vein_sele_proinflammatory]]（胎儿/肿瘤 EC 轴，与成年鼠 bulk-vascular 分床为**不同变异轴**）、[[lssec_clec4g_lyve1]]、[[endothelial_cxcl12_perivascular]]、[[crc_endothelial_ps10_tip_angiogenic_proliferating]]。
- **与 Tabula Muris 的关系**：Tabula Muris 主张「**细胞类型身份压过组织来源**」（跨器官 EC 簇 3/48，≥5 器官共聚，见 [[tabula_muris_endothelial_cell_crossorgan_cluster]]）；本 atlas 在**同一谱系内**给出方向相反的读数（组织压过血管床）[r1]。两者**不矛盾** —— 前者变异轴为「谱系 vs 组织」，后者为「组织 vs 血管床」，见 [[tissue_dominant_over_vascular_bed_ec_identity]] 与工作区 `contradictions.md` 台账。