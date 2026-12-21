---
id: mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022
type: context
title: seqFISH Mouse Embryo Organogenesis Atlas (Lohoff 2022; 8–12 somite stage, E8.5–E8.75, 387-gene panel, 57,536 cells)
species: Mus musculus
tissue: Whole embryo
uberon_id: UBERON:0000922
aliases: [seqFISH mouse organogenesis atlas, Lohoff 2022 seqFISH atlas, E8.5 seqFISH embryo, 387-gene seqFISH embryo panel, 8-12 somite stage seqFISH atlas]
conditions: [early_organogenesis, E8.5, E8.75, 8_somite, 12_somite, sagittal_section, somite_stage, spatial_transcriptomics]
---

# seqFISH Mouse Embryo Organogenesis Atlas (Lohoff 2022)

> **8–12 体节期（E8.5–E8.75）小鼠胚胎的矢状切片靶向空间转录组图谱**：N = 3 枚胚胎，**387 基因面板**（351 条形码基因 / 16 轮杂交 + 36 个顺序 smFISH 基因），**57,536 细胞 / 11,004,298 个 mRNA 分子**，每细胞约 **196 个转录本 / 93 个基因**（面板的 ≈ 26.6%）[r1]。核心主张：**靶向面板 + 空间坐标**即可在 scRNA-seq 级别上恢复细胞类型，并额外解析出**解离图谱看不见的解剖「状态」**——混合间充质中胚层 5 个空间簇、中脑–后脑边界（MHB）与肠管背–腹命运分叉[r1]。与本库的 E6.5–E8.5 原肠胚 scRNA 图谱（[[mouse_gastrulation_early_organogenesis_pijuansala2019]]）**互补**：该图谱提供转录身份，本页提供**坐标**[r1]。

## Spatial Compartments

- **Sagittal section（近似中线，左右平面可变）**：每枚胚胎一张矢状切片；三枚胚胎的**切片平面在左右方向上不一致**，且**胚胎 2 存在尾端倾斜**（中胚层/尾部群体被抽稀）[r1] → 见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]。
- **心脏 / 心管（前部腹侧中线）**：`Ttn`/`Popdc2` 最高的心肌群体，与肠管在**置换接触图**上**空间与形态均相互独立**；其**腹侧**覆有 BMP 富集的间充质簇 1（心包/心肌中胚层）[r1]（见 [[mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2]]、[[mixed_mesenchymal_mesoderm_five_spatial_clusters_heart_hepatic_dermal]]）。
- **隔膜（septum transversum）/ 成形肝板**：间充质簇 2–3 所在；**簇 3** 共表达前心外膜 `Tbx18` + `Wt1` 且位于成形心脏的**尾侧** → 前心外膜；簇 2–3 产出**肝间充质**；生态位逻辑为**心脏 BMP + 隔膜间充质 FGF** 共同指令前肠肝化[r1]。
- **体壁（body wall）方向**：间充质簇 4–5 位于体壁侧 → somatic mesoderm → 真皮[r1]。
- **神经管 / 脑**：脑被再聚类为 **4 大区 + 7 亚簇**（prosencephalon / mesencephalon / rhombencephalon / tegmentum）；`Otx2` 划出中脑–前脑、`Gbx2` 划出菱脑，**MHB** 处 `Fgf8` 达峰；弥散成分 **DC1 = 吻–尾轴（极值位于 MHB）**、**DC2 = 正在出现的背–腹轴**[r1]（见 [[midbrain_hindbrain_boundary_otx2_gbx2_eph_ephrin_compartmentalization]]）。
- **肠管（A–P 走行）**：`Foxa1`/`Cldn4` 沿前后轴勾勒肠管，**Hox 码已确认**；其上叠有**背–腹命运分离**：腹侧 `Osr1+ Shh+ Tbx3+`（肺/气管）vs 背侧 `Chrd+ Tbx1+ Sox2+`（食管）[r1]（见 [[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]]、[[gut_tube_lung_vs_esophageal_dorsoventral_fate_split_early]]）。
- **脏壁中胚层（splanchnic mesoderm）**：`Foxf1+` 勾勒肠管、侧板中胚层与尿囊胚外中胚层；不同**脏壁中胚层群与肠内胚层空间对齐**，构成内胚层–中胚层信号证据[r1]。
- **内皮（全胚弥散）**：`Cdh5+` 内皮**弥散分布于整个胚胎**，**不形成空间上连贯的域**——与心肌/肠管的接触图形成对照（见 [[mouse_embryo_endothelial_cdh5_interspersed]]）[r1]。
- **生殖系**：`Utf1` 为**缺失**基因（仅生殖系），本图谱未回收（见 [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]]）[r1]。

## Cell Roster

### E8.5–E8.75 (somite stage 8–12, sagittal sections)
- **Cardiac**: [[mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2]]（`Ttn`/`Popdc2` 最高；`Hand1`/`Gata5` 亦标后部侧板中胚层；`Nkx2-5` 仅由插补回收）[r1]
- **Neural**: [[mouse_embryo_midbrain_prosencephalon_otx2_lmo1]]（`Otx2+ Lmo1+`，MHB 吻侧）、[[mouse_embryo_hindbrain_gbx2_pax8_rhombencephalon]]（`Gbx2+ Pax8+`，MHB 尾侧）[r1]
- **Ectoderm / neural 相关**: 前部表面外胚层 `Dlx5+`、`Tmem54+`（第一鳃弓 / 肠管，插补 + HCR 验证）、脑与背侧神经管 `Sox2+`；底板 `Foxa2+`/`Shh+`；背侧神经管 `Msx3+`（高度局限）[r1]
- **Endoderm**: [[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]]（`Foxa1+ Cldn4+`，A–P + Hox 码）；背–腹分叉见 [[gut_tube_lung_vs_esophageal_dorsoventral_fate_split_early]][r1]
- **Endothelium**: [[mouse_embryo_endothelial_cdh5_interspersed]]（`Cdh5+`，全胚弥散）[r1]
- **Mesenchyme / mesoderm**: **mixed mesenchymal mesoderm** 的 5 个空间簇见 [[mixed_mesenchymal_mesoderm_five_spatial_clusters_heart_hepatic_dermal]]；后部 presomitic mesoderm `Mesp1+`[r1]
- **Blood / primitive**: 本图谱以靶向面板覆盖，红系/原始造血与内皮同源群由 MNN 映射到 [[mouse_gastrulation_early_organogenesis_pijuansala2019]] 的对应簇（见 [[whole_embryo_scrna_10x_gastrulation_pijuansala]]）[r1]

### Delta（空间坐标带来的状态增益）
- **Emergent（解离图谱中为单一转录状态的解剖态）**: mixed mesenchymal mesoderm → **5 个空间簇**；脑 → **4 区 / 7 亚簇**（含 MHB 分划）；肺祖细胞 → **Lung 1（腹侧）/ Lung 2（背侧）**[r1]（见 [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]）
- **Spatially incoherent**: [[mouse_embryo_endothelial_cdh5_interspersed]] 在整个胚胎中弥散 → **空间内聚性本身是细胞类型的性质**[r1]
- **Not captured**: **大肠区域未被切片取到**；胚胎 2 尾部被倾斜抽稀[r1]（见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]）
- **Temporal**: 单时点（E8.5–E8.75）快照；本页与 E9.5 起的空间图谱（[[mosta_mouse_organogenesis_stereoseq_chen2022]]）之间**无时间序列连接**，但给出**时相更早**的背–腹命运分离证据（比 E9.5 基准早约 12–24 h）[r1]

## Annotation Pitfalls

- **面板外基因未测量**：387 基因之外的一切「空间表达」都来自**最近邻插补**（中位归一化得分 0.73；9 个基因插补差；`Xist` 排除），必须写成「imputed」[r1]（见 [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]]）。
- **面板需超额取样**：随机子集模拟显示**恢复准确率低于 scRNA-seq** → 不得用 scRNA-seq 的基因数估计来设计空间面板[r1]（见 [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]]）。
- **簇标签是 MNN + 人工精修的半自动产物**：跨论文引用时必须写全「体系限定名」（如 `Lohoff 2022 簇 1–5`、`Lung 1 / Lung 2`）[r1]。
- **无一概的胚层检测偏置**（mesoderm 21.0% / endoderm 25.9% / ectoderm 31.6% / extraembryonic 28.6%）→ **不得**把比例差异读作检测偏置，也不得反推「无偏置即无误差」[r1]（见 [[organogenesis_spatial_germ_layer_unbiased_gene_detection]]）。
- **矢状切片的左右平面差异**：中线近似但非严格中线，**左右对称性/双侧比较不在覆盖范围**[r1]。
- **`Xist` 类性特异基因**被排除于插补之外；三枚胚胎的性别组成**未在本页可用的文本中给出**，故不得据 `Xist` 赋性别或据其缺失判「无 X 失活」[r1]。
- **接触图是统计检验，不是物理接触或谱系追踪**：cardiomyocyte/gut 的「空间独立」是**置换检验**的读数[r1]。
- **本图谱不放 marker 表**：`+gene` 极性一律归各 `cell_identity` 页；本页只给**空间分区、先验池与群体 delta**。

## References

- [r1] Lohoff, T., Ghazanfar, S., Missarova, A., Koulena, N., Pierson, N., Griffiths, J. A., ... & Marioni, J. C. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nature Biotechnology, 40(1), 74-85. 10.1038/s41587-021-01006-2 | year: 2022 | if: 33.1 | weight: 31.1

## Notes

- **平台页**: [[seqfish_sequential_fish_hydrogel_organogenesis]]（acrydite 水凝胶 + 16 轮条形码杂交 + cadherin 抗体/oligo 分割）；**映射/插补页**: [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]]。
- **规模**: 3 枚胚胎（8–12 ss，E8.5–E8.75）；57,536 细胞；11,004,298 mRNA 分子；387 基因（351 条形码 / 16 轮 + 36 顺序 smFISH）；17–48 探针/基因[r1]
- **每细胞**: 196 ± 19.3 转录本；93.2 ± 6.6 基因（≈ 面板 26.6%）[r1]
- **与本库其它胚胎图谱的分工**: scRNA 先验池 = [[mouse_gastrulation_early_organogenesis_pijuansala2019]]（E6.5–E8.5）；无偏全转录组空间域 = [[mosta_mouse_organogenesis_stereoseq_chen2022]]（E9.5–E16.5, bin50）。本页是**单细胞级靶向空间面板**，三者**物种/时相/分辨率/模态均不同，禁止 marker 极性互搬**[r1]。
- **正交验证**: 36 基因独立 smFISH + HCR 整胚（E8.75, N = 2, split-initiator V3.0, 60 pmol hairpin/0.5 ml, 12–14 h RT）[r1]
- **Conflict status**: 本批为单篇文献入库。与既有页面 `[rN]` **无 marker 极性/富集方向冲突**，未在 `contradictions.md` 登记新条目；但**跨页时相张力**需注意：肠管背–腹 Fate separation 的时相（8–12 ss）**早于**既有 E9.5 基准约 12–24 h（见 [[gut_tube_lung_vs_esophageal_dorsoventral_fate_split_early]]），引用时必须写明体系与时相层[r1]