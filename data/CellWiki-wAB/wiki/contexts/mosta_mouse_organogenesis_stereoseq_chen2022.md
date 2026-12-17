---
id: mosta_mouse_organogenesis_stereoseq_chen2022
type: context
title: MOSTA — Mouse Organogenesis Spatiotemporal Transcriptomic Atlas (Stereo-seq; Chen 2022; E9.5–E16.5, 14 sagittal sections, 616,125 bin50 bins)
species: Mus musculus
tissue: Whole embryo
uberon_id: UBERON:0000922
aliases: [MOSTA, Mouse Organogenesis Spatiotemporal Transcriptomic Atlas, Chen 2022 mouse organogenesis atlas, Stereo-seq mouse embryo atlas]
conditions: [embryonic, organogenesis, brain_regionalization, neurogenesis, skeletal_development, hematopoiesis_onset]
---

# MOSTA — Mouse Organogenesis Spatiotemporal Transcriptomic Atlas

> 小鼠器官发生期的**全胚胎空间转录组图谱**（Chen et al. 2022, *Cell*）：**E9.5 / E10.5 / E11.5 / E12.5 / E13.5 / E15.5 / E16.5** 七个时点、**14 张矢状切片（每时点 2 张胚胎，每胚胎 1 张切片）**、**616,125 个 bin50** 单元，平台为自研 **[[stereoseq_dna_nanoball_spatial]]**（DNB 图案阵列）。本页只记录**空间分区、注释先验池、群体变化与注释陷阱**；marker 判据一律回到各 `cell_identity` / `feature` 页。

## Spatial Compartments

### 采样与网格（binning）
- **时点**：E9.5、E10.5、E11.5、E12.5、E13.5、E15.5、E16.5（**E14.5 缺失**）[r1]。
- **切片**：每时点 **2 张矢状切片**（共 14 张），**每胚胎 1 张切片** —— 无同胚胎连续切片重建 3D，也无生物学重复的胚内复制[r1]。
- **bin 尺度**：DNB×DNB 聚合 bin1–bin140；**bin20 ≈ 14 µm**（组织/结构尺度的 telencephalon 分析）、**bin50 ≈ 36 µm**（全胚胎分析口径）、**bin140 ≈ 100 µm**[r1]。bin 尺度–灵敏度权衡见 [[stereoseq_binning_resolution_sensitivity_tradeoff]]。
- **主分析口径是全胚胎 bin50 / 616,125 bins**；bin20 只用于 **E15.5 端脑**的精细分层解析[r1]。

### 全胚胎解剖域（bin50 空间簇 → 结构域，非细胞）
- **心血管**：E10.5 心房 `Myh6+`、心室 `Myh7+ Myl2+`[r1]
- **四肢**：E15.5 软骨原基 `Col2a1+`、真皮 `Dcn+`、表皮 `Krt15+`[r1]
- **脊髓（E16.5）**：边缘带 `Scng+`；套层 `Snrpn+ Plxna2−`；室周带 `Snrpn+ Plxna2+`[r1]
- **肾上腺（E16.5）**：髓质 `Dbh+`、皮质 `Fdx1+`、被膜 `Col1a2+`[r1]
- **脑（E9.5）**：四个神经上皮区域簇（端脑/间脑/中脑/后脑）+ 小 `Nhlh1/2+` 神经母细胞簇[r1]
- **次级组织者生态位**：roof plate（Wnt/Rspo）、floor plate（Shh）、ANR / ZLI / isthmus（Fgf8/Fgf15）[r1]
- **胎肝**：E11.5 起成为肝细胞 + 定向红系/巨核/中性粒程序的共富集区（见 [[definitive_hematopoiesis_onset_liver_e115_colocalization]]）[r1]

### 无监督空间聚类如何定义"域"
- 聚类图为**空间 kNN(k=8) ∪ 表达 kNN(k=30)** 的并图，再做 Leiden；因此簇边界**同时受空间连续性与表达相似性约束**（见 [[spatially_constrained_leiden_stereoseq_clustering]]）[r1]
- bin50 簇 = **结构/组织域（domain）**；论文明确其为**多细胞分辨率**，不得读作单细胞身份[r1]

## Cell Roster

### E9.5 · 区域化的神经上皮与组织者
- **神经上皮区域簇（4 个，`Pax6+`/`Sox2+`）**: [[tal_regional_telencephalon_diencephalon_midbrain_hindbrain]] [r1]
  - 端脑 `Emx1/Emx2+`；间脑 `Tcf7l2+ Barhl2+ Dbx1+`；中脑 `En1/En2+`；后脑 `Hoxa5+ Hoxb5+`；中/后脑共享 `Barhl1/Lmx3`[r1]
- **早期神经母细胞（小簇）**: [[early_neuroblast_nhlh]]（`Nhlh1/2+`，E9.5 已见于间脑/后脑区）[r1]
- **次级组织者形态发生素中心**: [[secondary_organizer_morphogen_centers_shh_wnt_fgf_set]] [r1]
- **器官域（bin50 簇）**：心脏（`GATA4` regulon 顶端）、血（`GATA1`）、脑（`SOX2`）、鳃弓（`DLX6`）、脊索（`FOXA2`）、肝（`HNF4A`）[r1] —— 见 [[tissue_regulon_modules_410_regulons_gata4_gata1_sox2_dlx6_foxa2_hnf4a]]
- **硬骨/软骨谱系起点**：sclerotome 间充质（E9.5–E11.5）[r1] —— 见 [[skeletal_lineage_sox5_sox9_to_sp7_xbp1_ecm_col9a3_col22a1]]

### E11.5 · 共定位关系开始出现的时点
- **径向胶质 + 神经母细胞共定位自 E11.5 起** [r1]
- **肝细胞 + 红系/巨核/中性粒程序共富集仅自 E11.5 起**（E11.5 前不共定位）[r1] —— 见 [[definitive_hematopoiesis_onset_liver_e115_colocalization]]
- **颌/牙原基与成骨细胞 + 结缔组织前体仅在 E11.5 之后对齐** [r1]

### E12.5–E13.5 · 软骨原基与区域 TF 切换
- **软骨原基（E12.5–E13.5）**: `SOX5/SOX9` 凝聚阶段 → [[skeletal_lineage_sox5_sox9_to_sp7_xbp1_ecm_col9a3_col22a1]] [r1]
- **间脑 `Dbx1`/`Barhl2` 在 E12.5 之后下降** [r1]
- **端脑皮层板（CPN）最早于 E12.5 出现**，随后集中于 IZ；**SCPN 亦于 E12.5 出现**后定位于上层 CP[r1] —— 见 [[cortical_projection_neuron_lamina_subtype_spatial_mapping_mosta]]

### E15.5 · 端脑细胞多样化（bin20）
- **投射神经元层位**: [[cortical_projection_neuron_lamina_subtype_spatial_mapping_mosta]]（CThPN 内侧 CP、SCPN 外侧 CP、UL.CPN 吻侧 CP、DL.CPN 均匀分布）[r1]
- **双流迁移**: [[radial_vs_tangential_migration_dual_flow_dynamo]]（径向 VZ/SVZ→CP→MZ；切向 MGE→SVZ/IZ→CP）[r1]
- **吻→尾分化梯度**: [[rostral_caudal_cortical_plate_nrg3_axonogenesis_gradient]]（`Nrg3` 梯度 + axonogenesis 梯度）[r1]
- **抑制性神经元**：`Dlx5+ Gad2+`，于 E13.5 首次进入 CP，E15.5/E16.5 扩张[r1]
- **丘脑成熟 TF（`Rora`/`Tfap2b`）出现于 E15.5**；**pallial 边缘带 `Cux2`/`Bcl6` 自 E13.5 起上升**[r1]

### E16.5 · 终末器官程序
- **肾上腺髓质/皮质/被膜**：`Dbh+` / `Fdx1+` / `Col1a2+`[r1]
- **脊髓三层**：`Scng+`（边缘带）/ `Snrpn+ Plxna2−`（套层）/ `Snrpn+ Plxna2+`（室周带）[r1]
- **软骨细胞（E15.5–E16.5）→ 成骨（SP7/XBP1；ECM `Col9a3 → Col22a1` 切换）** [r1]
- **`Lef1`/`Shox2` 上升至 E16.5**（间脑/丘脑方向）[r1]

### 群体变化 Delta（空间自相关模块数，E9.5→E16.5）
- **Hotspot 空间自相关基因模块数**：28 / 28 / 33 / 30 / 24 / 23 / 28 → 见 [[hotspot_spatial_autocorrelation_gene_modules_developing]] [r1]
- **空间自相关 regulon 数**：481 / 553 / 554 / 500 / 380 / 467 / 480 → 见 [[tissue_regulon_modules_410_regulons_gata4_gata1_sox2_dlx6_foxa2_hnf4a]] [r1]
- **每 bin50 检出基因数**：峰值 3,153（E11.5），谷值 1,088（E12.5）；**UMI/bin50**：3,473（E13.5）– 10,939（E11.5）[r1]
- **模块数在 E13.5–E15.5 回落**（24 / 23 模块；380 regulons）—— 该时点窗口**组织复杂性上升但空间自相关系数下降**，不得读作"发育停滞"[r1]

### 发育疾病与自闭症基因集的图谱投影
- **DDD 疾病基因（1,987 病 / 1,940 基因 → 729 表达基因）**: [[ddd_disease_gene_spatial_projection_729_genes]] [r1]
- **自闭症基因面板（161 基因，约 1/3 CNS）**: [[autism_gene_panel_spatial_1_3_cns_non_neural_dmpk]] [r1]

## Annotation Pitfalls

- **bin50（36 µm）是多细胞单元 —— 域级，不是单细胞身份**：本页所有 `+gene` 都是**域级空间信号**；论文口径明确 bin50 为 multicellular。任何来自 MOSTA 的 marker 极性在写入 `cell_identity` 的 `core_signature` 前，必须注明"空间域级"而非"单细胞级"[r1]（见 [[stereoseq_binning_resolution_sensitivity_tradeoff]]）
- **每时点仅 2 张切片（2 个胚胎）**：无生物学重复的胚内复制，**空间结构域的边界与面积比不可统计检验**；AB 轴被矢状切片的方向固定，冠状/横断面的结构（如是否有背腹对称的左右差异）被系统性遗漏[r1]
- **甲状腺被切片取样低估**：甲状腺在本图谱中**被切片方式系统性低估**（不在全部切片被取到），**不得把其低检出读作甲状腺未发生**[r1]
- **部分时点基因检出稀疏**：E12.5 每 bin50 仅 1,088 基因（本图谱最低），部分时点/区域存在检出稀疏；**阴性结论须先排除灵敏度不足**（见 [[stereoseq_binning_resolution_sensitivity_tradeoff]]）[r1]
- **切片丢失/组织折叠**：10 µm 冰冻切片叠于芯片，边缘与脆弱结构（如 [[at1_cell]] 类大细胞、薄壁腔）易丢；须结合 ssDNA 染色形态与 UMI 密度共同判读；染色/形态图像须与转录本矩阵分开记录[r1]
- **无同染色体 3D**：14 张切片来自**不同胚胎**，跨时点比较**混入了胚胎个体差异**；不得做"同一胚胎的时空连续"读法[r1]
- **"结构域 ≠ 细胞类型"的连锁陷阱**：由 bin50 域 marker（如心房 `Myh6+`）反推"这是心肌细胞"是**域级归纳**，在单细胞层面须回到该谱系的 `cell_identity` 页[r1]
- **模块数/regulon 数不是丰度**：Hotspot 模块数随发育先升后降（33→23），**是组织程序的空间自相关结构变化**，不是细胞类型数[r1]
- **共定位 = 空间共富集（统计），不是物理接触/谱系追踪**：E11.5 起"肝细胞与红系程序共富集"是对参考 scRNA 图谱的**空间共富集检验**，不证明造血干细胞在肝内产生[r1]
- **细胞类型映射（SPOTlight / 参考 scRNA）是跨平台去卷积**：E15.5 端脑的投射神经元层位依赖 **Di Bella et al. 皮层 scRNA 参考**的 label transfer，因此"层位"读法承了参考图谱的标签体系，非本图谱独立注释[r1]
- **RNA velocity（Dynamo）的核内/剪切信息依赖**：>10% intronic reads 支持 velocity，但 bin20 的稀疏性使 velocity 场噪声大；**两条流**为统计场结构，不是谱系追踪[r1]

## References

- [r1] Chen, A., Liao, S., Cheng, M., Ma, K., Wu, L., Lai, Y., ... & Wang, J. (2022). Spatiotemporal transcriptomic atlas of mouse organogenesis using DNA nanoball-patterned arrays. Cell, 185(10), 1777-1792. 10.1016/j.cell.2022.04.003 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **平台页**：[[stereoseq_dna_nanoball_spatial]]；**聚类方法页**：[[spatially_constrained_leiden_stereoseq_clustering]]。
- **与 scRNA 脑图谱的分工**：本页是**空间**图谱（全胚胎、7 时点、14 切片）；小鼠胚胎脑的连续发育 scRNA 图谱（E7–E18、292,495 细胞、942 簇）见 [[mouse_embryonic_brain_development_lamanno2021]]。两者可互为正交验证：例如 E9.5 的四个神经上皮区域簇与 Lamanno 的 NEpit 区域簇、E9.5 `Nhlh1/2+` 神经母细胞簇与 [[early_neuroblast_nhlh]] 的"后方优先"读法一致。
- **数据规模**：616,125 个 bin50、14 张切片、7 时点；bin20 仅在 E15.5 端脑使用。
- **未覆盖**：E14.5；冠状面；超早期（< E9.5）；成年组织；蛋白层（无配对蛋白通道）。
- **相关 feature**：[[stereoseq_binning_resolution_sensitivity_tradeoff]]、[[hotspot_spatial_autocorrelation_gene_modules_developing]]、[[tissue_regulon_modules_410_regulons_gata4_gata1_sox2_dlx6_foxa2_hnf4a]]。