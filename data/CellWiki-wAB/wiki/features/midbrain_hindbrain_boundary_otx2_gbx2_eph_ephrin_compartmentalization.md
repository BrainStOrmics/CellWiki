---
id: midbrain_hindbrain_boundary_otx2_gbx2_eph_ephrin_compartmentalization
type: feature
feature_kind: program
title: Midbrain–Hindbrain Boundary Organization — Otx2 vs Gbx2 (66 DEGs), Fgf8/Fgf17/Wnt1/En1, Ezr–Efna2–Efnb1 Ephrin Sorting, Diffusion Axes DC1 (A–P) and DC2 (D–V)
aliases: [MHB organization, isthmus organizer, midbrain-hindbrain boundary, Otx2 Gbx2 boundary, Fgf8 isthmic organizer, brain 4 regions 7 subclusters, ephrin sorting MHB]
modalities: [spatial, rna]
key_cells: [mouse_embryo_midbrain_prosencephalon_otx2_lmo1, mouse_embryo_hindbrain_gbx2_pax8_rhombencephalon]
---

# Midbrain–Hindbrain Boundary (MHB) 的空间组织

> 8–12 体节期脑被再聚类为 **4 个主要区域 + 7 个亚簇**（prosencephalon / mesencephalon / rhombencephalon / tegmentum）；**MHB** 由 `Otx2`（中脑/前脑侧）与 `Gbx2`（菱脑侧）**划界**，两侧间有 **66 个 DEG**（|LFC| > 0.2，FDR < 0.05）[r1]。空间弥散成分给出两条轴：**DC1 = 吻–尾轴**（极值恰在 MHB 处、向两端辐射）、**DC2 = 正在出现的背–腹轴**[r1]。

## Composition / Mapping

- **区域框架**：4 区 / 7 亚簇；`Otx2` 侧（mesencephalon + prosencephalon）vs `Gbx2` 侧（rhombencephalon）[r1]
  - **Otx2+ 中脑/前脑侧**：`Otx2`, `Lmo1`（中脑 DEG）、`Six3`, `Lhx2`, `Pou3f1`[r1] → [[mouse_embryo_midbrain_prosencephalon_otx2_lmo1]]
  - **Gbx2+ 菱脑侧**：`Gbx2`, `Pax8`（菱脑 DEG）[r1] → [[mouse_embryo_hindbrain_gbx2_pax8_rhombencephalon]]
- **边界两侧的差异表达**: **66 DEG**（|LFC| > 0.2, FDR < 0.05），即两区虽同为神经上皮，其差异**有限但可分辨**[r1]
- **边界调控基因的空间行为**（每一基因的具体空间读数）：
  - **`Fgf8`**: 在 **MHB 处达峰**，并与 `Otx2` **反相关**[r1]
  - **`Fgf17`**: 另一 MHB 相关 FGF[r1]
  - **`Wnt1`**: 位于 **MHB 的吻侧**；已知其**调控 `Otx2`**，且为 **`En1`** 所必需[r1]
  - **`En1`**: **跨越边界、无明显偏侧**（unbiased）——即 `En1+` 本身**不能**判中脑或后脑侧[r1]
  - **Ephrin 分选**: `Ezr`、`Efna2`、`Efnb1` 具有**空间可变性**，且位于边界**两侧相对**位置 → 构成**锐化区室化**的分选机制[r1]
- **弥散成分（diffusion components）**：
  - **DC1 = 吻–尾轴**，**极值位于 MHB**（向吻/尾两端递减）→ DC1 是「距边界距离」的转录读数[r1]
  - **DC2 = 正在出现的背–腹轴**（本时相刚开始建立）[r1]
- **底板/背侧域**: 底板 `Foxa2`+`Shh`+；背侧神经管 `Msx3`（高度局限）；脑与背侧神经管广义 `Sox2`+[r1]

## Cross-modal Behavior

- **Spatial（seqFISH，单细胞级，387 基因面板）**：区域划分靠**坐标 + 表达联合聚类**；上述调控基因均在**面板内**（可直接观测），而 66 DEG 的完整名单含面板外基因（**插补**层）[r1]。
- **解离 scRNA（E8.5 原肠胚图谱）**：同一脑区在该图谱中为**更粗的转录状态**；MHB 两侧的 7 亚簇**只有在坐标下**才分离（见 [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]）[r1]。
- **与 E9.5 空间图谱的正交关系**：[[mosta_mouse_organogenesis_stereoseq_chen2022]] 在 E9.5 给出**四个 `Pax6+`/`Sox2+` 神经上皮区域簇**（端脑/间脑/中脑/后脑）+ 小 `Nhlh1/2+` 神经母细胞簇（bin50 多细胞域）；**与本节 4 区/7 亚簇口径不一致（时相、分辨率、模态均不同）** → 不得混用[r1]。
- **与 E7–E9 脑 scRNA 图谱的区域簇**：[[neuroepithelial_early_embryo]] 的 `NEpitMd`（中脑）/ `NEpitMH`（MHB）/ `NEpitH`（后脑）为**同窗口独立图谱**的区室名；命名体系不同，仅可做**语义对齐**[r1]。
- **扩散成分是转录相似度结构**：DC1/DC2 为 diffusion map 的低维轴，**不具方向性**，不可读作分化轨迹或因果轴[r1]。

## Specificity & Pitfalls

- **`En1+` 不可作侧别门控**：`En1` 跨 MHB 无偏 → 判中脑/后脑必须用 `Otx2` vs `Gbx2`（而非 `En1`）[r1]。
- **`Fgf8` 的峰 ≠ `Fgf8+` 细胞=组织者**：本图谱给的是**空间峰位 + 与 `Otx2` 的反相关**（相关层），非功能扰动；不得写成「`Fgf8+` 细胞已证为 isthmus organizer」[r1]。
- **`Wnt1` 的「吻侧」是相对边界的位置陈述**：其「调控 `Otx2`/为 `En1` 必需」来自既有遗传学（文献层），**本图谱未做扰动**[r1]。
- **Ephrin 结论是空间相对位置**：`Ezr`/`Efna2`/`Efnb1` 的「两侧相对的表达式」是**空间可变性**读数，不是分选功能的原位证明[r1]。
- **DC2 是「emerging」**：本时相背–腹轴**尚未定型**，不得用它作 D–V 区域指派[r1]。
- **7 亚簇 = 半自动标签**（MNN + 人工精修）→ 跨页引用须写 `Lohoff 2022 脑 4 区 / 7 亚簇`[r1]。
- **切片几何**：矢状切片近似中线，左右平面可变 → **双侧对称性比较不在覆盖范围**[r1]（见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]）。

## References

- [r1] Lohoff, T., Ghazanfar, S., Missarova, A., Koulena, N., Pierson, N., Griffiths, J. A., ... & Marioni, J. C. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nature Biotechnology, 40(1), 74-85. 10.1038/s41587-021-01006-2 | year: 2022 | if: 33.1 | weight: 31.1

## Notes

- **上游 context**: [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]；**平台**: [[seqfish_sequential_fish_hydrogel_organogenesis]]；**映射/插补**: [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]]
- **统计口径**: 66 DEG（\|LFC\| > 0.2, FDR < 0.05）；4 区 / 7 亚簇；DC1 吻–尾（极值在 MHB）、DC2 背–腹（emerging）[r1]
- **关键基因**: `Otx2` / `Gbx2`（界线）、`Lmo1` / `Pax8`（侧别 DEG）、`Fgf8` / `Fgf17` / `Wnt1` / `En1`（边界调控）、`Ezr` / `Efna2` / `Efnb1`（ephrin 分选）[r1]
- **配套 cell_identity**: [[mouse_embryo_midbrain_prosencephalon_otx2_lmo1]]、[[mouse_embryo_hindbrain_gbx2_pax8_rhombencephalon]]
- **Conflict status**: 单篇文献入库，与既有页面 `[rN]` 无 marker 极性/富集方向冲突，未登记 `contradictions.md`