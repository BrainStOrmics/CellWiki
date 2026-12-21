---
id: mouse_embryo_endothelial_cdh5_interspersed
type: cell_identity
granularity: cell_type
title: Mouse Embryo Endothelial Cell — Cdh5+, Interspersed Throughout the Embryo (Non-Coherent Spatial Distribution)
aliases: [seqFISH endothelial cell, Cdh5+ endothelium (8-12 ss), Lohoff 2022 endothelial cell, Embryo-wide interspersed endothelium]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2, mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis, haemogenic_endothelium_kdr_spi1_itga2b, yolk_sac_primitive_erythroid_wave]
core_signature:
  rna:
    pos: [Cdh5]
    neg: [Foxa1]
---

# Mouse Embryo Endothelial Cell (Cdh5+, Interspersed Throughout the Embryo)

> 8–12 体节期（E8.5–E8.75）小鼠胚胎中 `Cdh5+` 的**内皮细胞**，在 seqFISH 空间图谱里**弥散分布于胚胎全域而非形成空间连贯（coherent）结构**[r1]。这是一条**定义性的阴性空间结论**：与**心肌细胞**（[[mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2]]）和**肠管内胚层**（[[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]]）在**排列置换（permutation）接触图**下表现为 distinct morphology 不同，内皮在接触图中**不呈现空间非随机性** —— 即**空间连贯性本身是细胞类型的属性（a cell-type property）**，而不是靶向 panel 空间图谱的普适假设[r1]。因此，「把坐标加入解离聚类可拆出解剖状态」这一策略对**内胚层/神经/间充质有效，对内皮不成立**（对照见 [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]）[r1]。

## Contexts

### Mus musculus · Whole embryo (early organogenesis, 8–12 somite stage, E8.5–E8.75; sagittal seqFISH)
- **RNA** (`seqFISH`, 387-gene targeted panel, 57,536 cells / N=3 embryos): +Cdh5[r1]；本页的唯一面板门控即为 `Cdh5`
- **空间分布（核心读数）**：内皮在胚胎中**散在分布于全域（interspersed throughout the embryo）**，**不构成**空间连贯的解剖域；与心肌/肠管在接触图中的 non-randomness 形成**相反对照**[r1]
- **置换检验层**：排列置换（permutation）接触图显示，心肌细胞与肠管为**空间/形态 distinct**；内皮的接触模式**未偏离随机** → 本页的「散在」是**统计层结论**，不是目视描述[r1]
- **形态学含义**：8–12 ss 时相的内皮尚为**散在的血管母细胞/原始丛**状态（并非已成型血管网），故坐标不携带区域身份信息；空间坐标不能替代**内皮亚型判别**（该亚型判别在本图谱层面**未被解析**）[r1]
- **`Foxf1` 语境**：`Foxf1` 勾勒肠管、侧板中胚层与尿囊胚外中胚层，**不**覆盖内皮 → 内皮不应被读作 `Foxf1+` 间充质邻居[r1]
- **Spatial** (`seqFISH` 坐标): 坐标对**内皮**的注释增益**为零**（对照：肠管与中脑—后脑边界因坐标而拆分）[r1]

### Mus musculus · Whole embryo / yolk sac (E8.25–E8.5, dissociated atlas reference; 引用对照)
- **RNA** (`scRNA`, 10x droplet; Pijuan-Sala 2019): 解离图谱在 **E8.25–E8.5** 最丰富的内皮簇为 `Kdr`(FLK1)-high **EC1–8**，并含**造血内皮 EC6/EC7**（`Kdr`-high `Spi1` `Itga2b` `Cbfa2t3`，见 [[haemogenic_endothelium_kdr_spi1_itga2b]]）[r2]
- **注意**：EC1–8 的**解剖来源**（yolk sac / allantois / embryo proper）与**状态**（EC3 最早、EC6/EC7 造血内皮）是两个**不同变异轴**，须以 288 细胞 Smart-seq2 解剖分选校准；本页的「散在」空间读数与该解剖异质性**不可互换**[r2]
- **第一波红系无经典内皮 marker**：E7.5 第一波原始红系**不表达** `Cdh5`/`Pecam1`，故 `Cdh5+` 门控**不覆盖**第一波群体（[[yolk_sac_primitive_erythroid_wave]]）[r2]

## Distinguishing

- **vs [[endothelial_cell]]（`parent`）**：泛内皮谱系锚为 `+PECAM1 +CDH5 +VWF +CLDN5 +KDR +PLVAP`、`-PTPRC -EPCAM -PDGFRB`[r3]。本页是**同一谱系在 8–12 ss 空间图谱中的单基因（`Cdh5`）门控实例**，其特异性结论**只有「是内皮」这一层**，**不含**动/静脉、淋巴、造血内皮的亚型判别[r1,r3]
- **vs [[mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2]]**：心肌为 `Ttn+ Popdc2-highest` 的**空间 distinct** 胚心管；本页为 `Cdh5+` 的**散在**群体。两者在接触图上的表现相反 —— **不得**把「接触图 non-random」当作所有细胞类型的默认读数[r1]
- **vs [[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]]**：肠管为 `Foxa1+ Cldn4+` 的**连续 A–P 上皮管**且已获 Hox 编码；内皮为 `Cdh5+` 且无位置身份。`-Foxa1` 与 `-Cdh5` 互为两页的排除项[r1]
- **vs [[haemogenic_endothelium_kdr_spi1_itga2b]]**：造血内皮为**部分内皮**的 `Kdr`-high `Spi1+ Itga2b+ Cbfa2t3+` 状态[r2]；本页读数为「全部 `Cdh5+` 内皮在空间上散在」，**未区分**是否含造血内皮 —— 面板层面**不可判**，须以 `Spi1`/`Itga2b` 另行门控[r1,r2]
- **vs [[yolk_sac_primitive_erythroid_wave]]**：第一波原始红系**缺** `Cdh5`/`Pecam1`[r2]，因此散在的 `Cdh5−` 血细胞**不属**本页；反之不得用 `Cdh5+` 反推造血发生[r1,r2]
- **vs 淋巴内皮**：成体层面淋巴内皮为 `+PROX1 +LYVE1 +PDPN`[r3]；8–12 ss 时相**尚无**成型淋巴管，本页**不**作淋巴/血血管区分[r1]

## References

- [r1] Lohoff, T., Ghazanfar, S., Missarova, A., Kverneland, M., Piacentini, L., Yau, C., ... & Marioni, J. C. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nature Biotechnology, 40(1), 74-85. 10.1038/s41587-021-01006-2 | year: 2022 | if: 33.1 | weight: 31.1
- [r2] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(7745), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47
- [r3] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- **Annotation pitfall — 「散在」不是「污染」也不是「低质量」**：内皮的弥散分布是**该细胞类型在 8–12 ss 的真实空间属性**（原始血管丛阶段），不是双细胞/ambient/分割伪影；不得据此剔除 `Cdh5+` 细胞，也不得把「接触图偏离随机」作为质控门槛[r1]
- **Annotation pitfall — 坐标不是万能的**：本页是「加坐标能拆出解剖状态」的**反例**；凡引用该策略（[[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]）必须同时写明本页的内皮反例 —— 策略的有效性**依赖细胞类型本身是否 spatially coherent**[r1]
- **Annotation pitfall — 单基因门控**：本页仅有 `Cdh5` 一个面板门控；`Cdh5` 亦见于**非内皮**（如部分造血/内皮祖细胞语境），判内皮应复合 `Kdr` 等，但 `Kdr` 在本 387 面板中的可得性须以面板清单核对；对**未在面板内**的 marker，结论是**不可判**而非阴性[r1]
- **Assay caveat — 面板与插补**：靶向 387 基因 panel 未覆盖的解离图谱内皮 marker（如 `Pecam1`/`Lyve1`/`Prox1`）在此不可判；全转录组依赖**近邻插补**（中位归一化性能分 0.73, IQR 0.32–1.09，**9 个基因插补差**，`Xist` 剔除）→ [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]][r1]
- **Assay caveat — 切片几何**：矢状切片平面**左右可变**且近似中线；embryo 2 有**尾部倾斜**，尾侧群体被稀释 —— 对「散在」读数的影响是**采样面**问题而非内皮本身的空间结构（见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]）[r1]
- **胚层检出无偏**：本图谱胚层层面基因检出 mesoderm 21.0% / endoderm 25.9% / ectoderm 31.6% / extraembryonic 28.6%，故内皮的「散在」不能归因于检出偏置（[[organogenesis_spatial_germ_layer_unbiased_gene_detection]]）[r1]
- **Assay**: 平台见 [[seqfish_sequential_fish_hydrogel_organogenesis]]；空间→解离图谱映射与近邻插补见 [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]]；所属优先池见 [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]
- **Conflict status**：本批为新增文献（本页首个 `[r1]`），与 `[r2]`/`[r3]` 侧页面**无 marker 极性/富集方向冲突**（`Cdh5+` 极性一致）；未在 `contradictions.md` 登记新条目。**跨页张力提示**：本页的「空间非连贯」与 [r2] 的**解剖来源异质性**（YS/allantois/embryo proper）是两个不同变异轴，**不得**互相解释（前者为原位空间统计，后者为解剖分选+转录组）[r1,r2]
- Related: [[endothelial_cell]], [[haemogenic_endothelium_kdr_spi1_itga2b]], [[yolk_sac_primitive_erythroid_wave]], [[mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2]], [[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]], [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]