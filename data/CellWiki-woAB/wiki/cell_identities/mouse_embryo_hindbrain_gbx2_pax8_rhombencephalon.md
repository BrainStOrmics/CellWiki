---
id: mouse_embryo_hindbrain_gbx2_pax8_rhombencephalon
type: cell_identity
granularity: cell_type
title: Mouse Embryo Rhombencephalon Neural Identity — Gbx2+ Pax8+ (caudal to the MHB)
aliases: [Gbx2+ hindbrain, rhombencephalon Gbx2, Gbx2+ Pax8+ hindbrain, caudal MHB neural identity, hindbrain (Lohoff 2022 seqFISH)]
cl_id: CL:0000540
parent: neuron
confused_with: [mouse_embryo_midbrain_prosencephalon_otx2_lmo1, neuroepithelial_early_embryo, early_neuroblast_nhlh]
core_signature:
  rna:
    pos: [Gbx2, Pax8]
    neg: [Otx2, Lmo1]
---

# Mouse Embryo Rhombencephalon Neural Identity — Gbx2+ Pax8+

> **位于中脑–后脑边界（MHB）尾侧**的小鼠 E8.5–E8.75 神经身份：核心门控 **`Gbx2+`**（划出 MHB 尾侧的后脑）+ **`Pax8+`**（`Gbx2+` 后脑的差异表达基因）[r1]。与 `Otx2+` 中脑共 **66 个 DEG（|LFC| > 0.2, FDR < 0.05）**[r1]。

## Contexts

### Mus musculus · Whole embryo (E8.5–E8.75, 8–12 somite stage; sagittal seqFISH, 387-gene panel)
- **RNA** (`seqFISH`): +Gbx2[r1], +Pax8[r1] —— `Gbx2` 标出**位于 MHB 尾侧**的后脑；`Pax8` 为 `Gbx2+` 后脑的 DEG[r1]
- **RNA** (`seqFISH`, 差异表达): 对比 `Otx2+` 中脑共 **66 个 DEG（|LFC| > 0.2, FDR < 0.05）**[r1]（见 [[midbrain_hindbrain_boundary_otx2_gbx2_eph_ephrin_compartmentalization]]）
- **Spatial** (`diffusion components`): 沿 **DC1 = 吻–尾轴**排布（**DC1 极值位于 MHB** 并向两侧辐射）；**DC2 = 新兴背–腹轴**[r1]
- **RNA** (`seqFISH`, 边界两侧的空间信号): `Fgf17` 与 ephrin-sorting 基因 **`Ezr`、`Efna2`、`Efnb1`** 在**边界两侧**携带空间信号（空间可变，分处两侧 → 区室化）；**`En1` 跨越边界但无偏**[r1]
- **RNA** (`seqFISH`, 边界反相关): `Fgf8` 在 **MHB 处最高**且与 `Otx2` 反相关 —— 为两侧共有的边界信号，非本群专属 marker[r1]
- **Clustering**: 脑重聚类得 **4 大区 + 7 亚簇**（prosencephalon、mesencephalon、rhombencephalon、tegmentum）；本页身份对应 **rhombencephalon**[r1]
- **Imputed**（近邻表达转移）: 本群的下游区域化/分化程序大部分属 **imputed** 层，不得当作 seqFISH 直接检出[r1]（见 [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]]）

### Mus musculus · Whole embryo (E8.5–E8.75; 全胚参照)
- 神经/外胚层基因检出率在本图谱中**无系统性偏置**（外胚层 31.6%、中胚层 21.0%、内胚层 25.9%、胚外 28.6%）→ 本群丰度读数不因检测偏置失真（见 [[organogenesis_spatial_germ_layer_unbiased_gene_detection]]）[r1]
- 同窗口相邻神经参照：`Sox2`（脑 + 背侧神经管）、底板 `Foxa2`/`Shh`、背侧神经管 `Msx3`（高度受限）[r1]

## Distinguishing

- **vs [[mouse_embryo_midbrain_prosencephalon_otx2_lmo1]]**: 二者以 **MHB 为界**的互补对。本群 `+Gbx2 +Pax8 -Otx2 -Lmo1` 且位于**尾侧**；中脑/前脑侧 `+Otx2 +Lmo1` 位于**吻侧**。两侧共 66 个 DEG[r1]。**禁止**以 `Gbx2`/`Otx2` 单基因判「整个脑区」—— 判别轴是**边界两侧的互补分布**，另由 `Ezr`/`Efna2`/`Efnb1` 的侧向差异强化区室化[r1]。
- **vs [[neuroepithelial_early_embryo]]**: NEpit 是 E7–E9 的**泛神经上皮干性模块**（`Fez1+ Sox3+ Pax6+ Pdzph1+`，含 `NEpitH` 后脑簇等 12 个区域簇）；本群是**区域化身份**（`Gbx2`/`Pax8` 位置基因）。层级不同：泛模块不能分区域，区域基因不判干性；两套分区名**不可互换**[r1]。
- **vs [[early_neuroblast_nhlh]]**: 神经母细胞为干性下降、获得 `Nhlh1/2`/`Ebf1-3` 的下游；本群以位置基因（`Gbx2`）为主门控。不得把 `Gbx2+` 读作「已定型神经元」[r1]。
- **vs 泛神经元（[[neuron]]，parent）**: 本页的身份是**区域位置**而非成熟神经元身份；E8.5–E8.75 脑区为神经上皮/早期神经元混合态，`Gbx2+` 表示**后脑位置**，不表示突触成熟或神经递质表型[r1]。
- **`En1` 不可用作边界判别**: `En1` 跨越 MHB 且**无偏** —— 以 `En1+` 判「在后脑」或「在中脑」均不成立；判别须用 `Gbx2` vs `Otx2` 极性 + `Fgf8` 峰值 + ephrin 侧向[r1]。
- **vs `Gbx2` 的低特异性风险**: `Gbx2` 亦参与更广的尾侧/后脑模式建成；在本图谱中 `Gbx2` 是**空间界定**基因，其判读依赖**坐标**而非单细胞阈 —— 因此**不得**把 `Gbx2+` 搬运到无空间坐标的 dissociated scRNA 语境中作后脑门控[r1]（见 [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]）。

## References

- [r1] Lohoff, T., Ghazanfar, S., Missarova, A., Koulena, N., Pierson, N., Griffiths, J. A., ... & Marioni, J. C. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nature Biotechnology, 40(1), 74-85. 10.1038/s41587-021-01006-2 | year: 2022 | if: 33.1 | weight: 31.1

## Notes

- **为何单建页**: 本群有**独立空间定位**（MHB 尾侧）、**独立 DEG 面板**（66 DEGs，`Pax8` 为此侧代表）与**独立 DC1 极值语义**，属 `cell_type` 级区域身份；`cl_id` 取 `CL:0000540`（神经细胞类锚），`parent` 挂 [[neuron]]。
- **四区 / 七亚簇体系**: 脑重聚类为 **4 大区（prosencephalon · mesencephalon · rhombencephalon · tegmentum）+ 7 亚簇**。本页覆盖 `Gbx2+` 一侧的 **rhombencephalon**；**tegmentum** 跨两区、其 `Otx2`/`Gbx2` 归属在本篇中未单列，故本页**不**代 `tegmentum` 发言[r1]。
- **`Pax8` 门控的正确读法**: `Pax8` 是本文 `Gbx2+` 后脑的**差异表达基因**（相对 `Otx2+` 中脑，66 DEG 之一），而**不是**在任何语境下的后脑唯一 marker；以 `Pax8+` 单基因判后脑须复合 `Gbx2` 极性 + 位置[r1]。
- **`Fgf8`/`Fgf17` 的读法**: `Fgf8` 在 **MHB 最高**且与 `Otx2` 反相关（**边界信号**，非本群身份 marker）；`Fgf17` 与 ephrin-sorting 基因（`Ezr`/`Efna2`/`Efnb1`）**在边界两侧**携带空间信号。**禁止**把 `Fgf8` 峰值当作本群身份或把 `Fgf17` 当作后脑专属[r1]。
- **Caveat — 插补**: "10,000-plex" 全转录组值为**近邻加权转移**（中位归一化性能 0.73，IQR 0.32–1.09；9 基因劣质插补；`Xist` 被排除）；引用 `Gbx2`/`Pax8` 以外的基因须标明 **imputed** 层[r1]。
- **Caveat — 切片平面**: 矢状切片近似中线但**左右有波动**，限制双侧对比；胚胎 2 存在**尾部倾斜**（影响中胚层/尾部群体；脑区判断外推需注意切片平面差异，见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]）[r1]。
- **Caveat — 整合依赖**: 本群集合归属依赖**与 E8.5 gastrulation atlas 的 MNN 校正** + 解剖学人工校正；seqFISH-only 聚类虽得相近分组，但**细胞类型回收精度低于 scRNA-seq**，且随机子集模拟显示**面板须大于 scRNA 计算建议的规模**[r1]（见 [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]]）。
- **Conflict status**: 本批为单篇文献入库，未在 `contradictions.md` 登记新条目。跨页张力提醒：本页为**鼠 E8.5–E8.75 空间转录组层**的区域身份，与 [[neuroepithelial_early_embryo]]（E7–E9 scRNA，12 区簇体系）**聚类体系与粒度不同**，两套区名不可直接互换[r1]。
- Related: [[mouse_embryo_midbrain_prosencephalon_otx2_lmo1]], [[midbrain_hindbrain_boundary_otx2_gbx2_eph_ephrin_compartmentalization]], [[neuroepithelial_early_embryo]], [[early_neuroblast_nhlh]], [[neuron]], [[seqfish_sequential_fish_hydrogel_organogenesis]]; context [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]