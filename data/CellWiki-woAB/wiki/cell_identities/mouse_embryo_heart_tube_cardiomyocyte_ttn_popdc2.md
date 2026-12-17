---
id: mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2
type: cell_identity
granularity: cell_type
title: Mouse Embryonic Heart-Tube Cardiomyocyte (Ttn+ Popdc2-highest; Hand1+ Gata5+ posterior lateral plate; imputed Nkx2-5)
aliases: [heart tube cardiomyocyte, embryonic heart tube cardiomyocyte, mouse E8.5 cardiomyocyte, seqFISH heart-tube cluster, cardiomyocyte (Lohoff 2022 seqFISH), posterior lateral plate-derived cardiomyocyte]
cl_id: CL:0000746
parent: cardiomyocyte
confused_with: [cardiomyocyte, ventricular_cardiomyocyte, atrial_cardiomyocyte, mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis, mouse_embryo_endothelial_cdh5_interspersed]
core_signature:
  rna:
    pos: [Ttn, Popdc2, Hand1, Gata5]
    neg: [Foxa1, Cldn4]
---

# Mouse Embryonic Heart-Tube Cardiomyocyte (Ttn+ Popdc2-highest)

> **E8.5–E8.75（8–12 somite stage）小鼠心管心肌细胞**，来自矢状切片 seqFISH 图谱：`Ttn` 与 `Popdc2` 为该群**最高**表达基因，`Hand1`/`Gata5` 同时标记**后部侧板中胚层**，而经典心脏门控 **`Nkx2-5` 只能靠近邻插补（imputation）恢复**，不在 387 基因靶向 panel 的直接检出之上[r1]。本群是第一次心场（first heart field）早期心管的**已定型心肌状态**，位于心脏相关「混合间充质中胚层簇 1（BMP 富集）」的**腹侧**[r1]。

## Contexts

### Mus musculus · Whole embryo (E8.5–E8.75, 8–12 somite stage; sagittal seqFISH, 387-gene panel)
- **RNA** (`seqFISH`, 3 胚胎矢状切片，57,536 细胞): hi:Ttn[r1], hi:Popdc2[r1], +Hand1[r1], +Gata5[r1] —— `Ttn` 与 `Popdc2` 是**本群的最高表达基因**，构成该群的核心门控[r1]
- **RNA** (`seqFISH`, 后部侧板中胚层共标): `Hand1` 与 `Gata5` **同时标记后部侧板中胚层**，故二者**不是心管专属门控** —— 判心管必须与 `Ttn`/`Popdc2` 联合，单看 `Hand1+` 会把侧板中胚层误纳[r1]
- **Imputed**（近邻表达转移，"10,000-plex"）: imputed:+Nkx2-5[r1] —— `Nkx2-5` 的插补值**定位到心脏**，作为独立的空间一致性检验；但 `Nkx2-5` 本身**未在 panel 中直接检出**，不得作为 seqFISH 直接读数引用[r1]（插补性能与 9 个劣质插补基因见 [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]]）
- **Spatial** (`permutation contact map`): 心肌细胞与 [[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]]（gut tube）在**置换接触图中空间与形态上均判然可分** —— 与 [[mouse_embryo_endothelial_cdh5_interspersed]]（内皮，全域散布、非空间连贯）形成对照[r1]（见 [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]）
- **Spatial** (相对位置): 位于心脏相关**混合间充质中胚层簇 1（BMP 信号富集）的腹侧**；该簇 1 覆盖发育中的心脏 → 心包/心脏中胚层，BMP 信号由此供给[r1]（见 [[mixed_mesenchymal_mesoderm_five_spatial_clusters_heart_hepatic_dermal]]）

### Mus musculus · Whole embryo (E8.5–E8.75; 解剖参照)
- `Foxf1` 勾勒 gut tube、侧板中胚层与尿囊胚外中胚层 —— 心管**不属** `Foxf1` 勾勒的 gut tube 轮廓，可作为形态学对照[r1]
- 心管的 `Hand1`/`Gata5` 共标与后部侧板中胚层重叠，提示本群处于**后部侧板 → 心管**的早期连续谱上[r1]

## Distinguishing

- **vs [[cardiomyocyte]]（parent，成体/晚期心肌细胞）**: 本页是 **E8.5–E8.75 心管阶段**的最早期心肌身份，只由 `Ttn`/`Popdc2`（+ `Hand1`/`Gata5`）这套**靶向 panel 内**的基因门控；成体心肌的 `MYH6/MYL2/MYL7/TNNT2` 等成熟肌节/腔室面板在本窗口**尚未建立**，不得搬运[r1]。`Nkx2-5` 在此**仅有插补值**，而成体心肌页可依直接测序；两极不可互作充要条件。
- **vs [[ventricular_cardiomyocyte]] / [[atrial_cardiomyocyte]]**: 心室/心房腔室身份（`Myh7`/`Myl2`/`Irx` vs `Nppa`/`Synpr` 等）在本图谱的 387 基因 panel 中**未做腔室拆分** —— 本群是**心管级别**的统一身份，不得据 `Ttn+` 判为心室或心房[r1]。
- **vs [[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]]**: gut tube 为 `Foxa1+ Cldn4+` 内胚层，本群 `-Foxa1 -Cldn4`；且置换接触图显示二者**空间与形态均分离**[r1]。
- **vs [[mouse_embryo_endothelial_cdh5_interspersed]]**: 内皮 `Cdh5+` 且**散布于整个胚胎、无空间连贯性**；本群是**空间连贯的连贯组织（心管）**。故「空间连贯性」本身是细胞类型属性，不能作为通用假设[r1]。
- **vs 混合间充质中胚层簇 1（心脏相关，BMP 富集）**: 该簇是**间充质/心包**身份、BMP 信号富集、**位于心管腹侧的邻近位置**（「覆盖发育中的心脏」→ 心脏中胚层/心包）；本群是**心管肌性壁**。注意措辞方向：原文写簇 1 **overlies** 发育中的心脏，故本群相对该簇**偏腹侧**；二者是**相邻两类身份**，共用「心脏区」空间语义但 marker 面板不同（见 [[mixed_mesenchymal_mesoderm_five_spatial_clusters_heart_hepatic_dermal]]）[r1]。
- **vs 后部侧板中胚层（`Hand1+ Gata5+`）**: 见上 —— 二者**共享 marker**，本群靠 `Ttn`/`Popdc2` 高表达分出[r1]。

## References

- [r1] Lohoff, T., Ghazanfar, S., Missarova, A., Koulena, N., Pierson, N., Griffiths, J. A., ... & Marioni, J. C. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nature Biotechnology, 40(1), 74-85. 10.1038/s41587-021-01006-2 | year: 2022 | if: 33.1 | weight: 31.1

## Notes

- **为何单建页**: 心管心肌是**第一次心场已定型输出**，在本图谱中有独立的空间坐标、独立的置换接触图读出（与 gut tube 分离）与独立的 marker 面板（`Ttn`/`Popdc2`），属 `cell_type` 级实体；`cl_id` 取 `CL:0000746`（cardiomyocyte 类锚），`parent` 挂 [[cardiomyocyte]]。
- **`Nkx2-5` 使用规则（硬约束）**: 在 seqFISH 本图谱中 **`Nkx2-5` 只以插补值存在** —— 凡引用必须写 `imputed Nkx2-5`，并附注「panel 未含该基因的直接探针、值为 E8.5 gastrulation atlas 近邻加权转移」。**禁止**把 imputed `Nkx2-5+` 当作 seqFISH 直接检出，也**禁止**用其插补值跨群比较相对表达量[r1]。
- **panel 覆盖限制**: 387 基因 panel 由 E8.5 原肠胚 atlas 的**低–中等表达**基因选出（兼顾分子分辨极限与转录本拥挤），故**高表达肌节基因的完整成熟程序不在 panel 内**；「最高表达 = `Ttn`/`Popdc2`」是本 panel 内的读数、不是全转录组的最高表达[r1]。
- **Caveat — 切片平面**: 矢状切片平面**近似中线但左右有波动**，故本群的双侧对比受限；胚胎 2 存在**尾部倾斜**，影响的是中胚层/尾部群体而非心管（见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]）[r1]。
- **Caveat — 检测偏置**: 各胚层基因检出**无系统性偏置**（中胚层 21.0%、内胚层 25.9%、外胚层 31.6%、胚外 28.6%），故心肌这些中胚层来源群体的丰度读数不因胚层检测偏置而失真（见 [[organogenesis_spatial_germ_layer_unbiased_gene_detection]]）[r1]。
- **Conflict status**: 本批为单篇文献入库，本页 `[r1]` 无既有 `[r1]..[rK]` 交叉，未在 `contradictions.md` 登记新条目。跨页张力提醒：本群为**鼠 E8.5–E8.75、靶向 387 基因 panel、单细胞空间层**结论，与成体/器官尺度心肌页（`MYH6`/`MYL2` 面板）**物种窗口与平台均不同**，不得互作 marker 搬运[r1]。
- Related: [[cardiomyocyte]], [[ventricular_cardiomyocyte]], [[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]], [[mouse_embryo_endothelial_cdh5_interspersed]], [[mixed_mesenchymal_mesoderm_five_spatial_clusters_heart_hepatic_dermal]], [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]; context [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]