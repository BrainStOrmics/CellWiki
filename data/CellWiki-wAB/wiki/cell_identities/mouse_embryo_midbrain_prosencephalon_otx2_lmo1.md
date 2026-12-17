---
id: mouse_embryo_midbrain_prosencephalon_otx2_lmo1
type: cell_identity
granularity: cell_type
title: Mouse Embryo Mesencephalon / Prosencephalon Neural Identity — Otx2+ Lmo1+ (rostral to the MHB)
aliases: [Otx2+ midbrain, Otx2+ prosencephalon, mesencephalon Otx2, Otx2+ brain cluster, midbrain/forebrain neural identity, Otx2+ Lmo1+ midbrain]
cl_id: CL:0000540
parent: neuron
confused_with: [mouse_embryo_hindbrain_gbx2_pax8_rhombencephalon, neuroepithelial_early_embryo, early_neuroblast_nhlh]
core_signature:
  rna:
    pos: [Otx2, Lmo1]
    neg: [Gbx2, Pax8]
---

# Mouse Embryo Mesencephalon / Prosencephalon Neural Identity — Otx2+ Lmo1+

> **位于中脑–后脑边界（MHB）吻侧**的小鼠 E8.5–E8.75 神经身份：核心门控 **`Otx2+`**（中脑/前脑，与 `Six3`、`Lhx2`、`Pou3f1` 共标）+ **`Lmo1+`**（Otx2+ 中脑的差异表达基因）[r1]。`Otx2` 与 MHB 边界的 `Fgf8` **反相关**；`Wnt1` 在 MHB 吻侧调节 `Otx2`[r1]。

## Contexts

### Mus musculus · Whole embryo (E8.5–E8.75, 8–12 somite stage; sagittal seqFISH, 387-gene panel)
- **RNA** (`seqFISH`): +Otx2[r1], +Lmo1[r1], +Six3[r1], +Lhx2[r1], +Pou3f1[r1] —— `Otx2` 划出**中脑/前脑**区；`Six3`、`Lhx2`、`Pou3f1` 为同区的共标基因[r1]
- **RNA** (`seqFISH`, 相对于 MHB): `Otx2` 位于 **MHB 吻侧**（rostral to the MHB），与 MHB 侧 `Fgf8` **最高**的表达**反相关**（anti-correlated）[r1]
- **RNA** (`seqFISH`, 差异表达): 与 `Gbx2+` 后脑相比共 **66 个 DEG（|LFC| > 0.2, FDR < 0.05）**；**`Lmo1` 是 Otx2+ 中脑的 DEG**[r1]
- **Spatial** (`diffusion components`): 沿 **DC1 = 吻–尾轴**排布，**DC1 的极值出现在 MHB** 并向两侧辐射；**DC2 = 新兴背–腹轴**[r1]（见 [[midbrain_hindbrain_boundary_otx2_gbx2_eph_ephrin_compartmentalization]]）
- **RNA** (`seqFISH`, 边界调控): `Wnt1` 在 **MHB 吻侧**并**调节 `Otx2`**（为 `En1` 所需）；`En1` **跨越边界但无偏**；`Ezr`/`Efna2`/`Efnb1` 在**边界两侧**呈空间可变（ephrin sorting）[r1]
- **Clustering**: 脑重聚类得 **4 大区 + 7 个亚簇**（prosencephalon、mesencephalon、rhombencephalon、tegmentum）；本页身份对应其中 **mesencephalon / prosencephalon** 侧[r1]
- **Imputed**（近邻表达转移）: 本群的大部分下游神经分化程序属 **imputed** 层，不得当作 seqFISH 直接检出[r1]（见 [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]]）

### Mus musculus · Whole embryo (E8.5–E8.75; 全胚参照)
- 神经/外胚层基因检出率在本图谱中**无系统性偏置**（外胚层 31.6% 为四个隔间中最高，中胚层 21.0%、内胚层 25.9%、胚外 28.6%）→ 本群丰度读数不因检测偏置失真（见 [[organogenesis_spatial_germ_layer_unbiased_gene_detection]]）[r1]
- `Sox2` 见于脑与背侧神经管；底板 `Foxa2`/`Shh`；背侧神经管 `Msx3`（高度受限）—— 为同窗口的相邻神经身份参照[r1]

## Distinguishing

- **vs [[mouse_embryo_hindbrain_gbx2_pax8_rhombencephalon]]**: 二者以 **MHB 为界**的互补对。本群 `+Otx2 +Lmo1 -Gbx2 -Pax8` 且位于**吻侧**；后脑侧 `+Gbx2 +Pax8` 位于**尾侧**。两侧共 **66 个 DEG（|LFC|>0.2, FDR<0.05）**[r1]。**禁止**以 `Otx2` 或 `Gbx2` 单基因判「整个脑区」—— 判别轴是**边界两侧的互补分布**，且两侧有 ephrin sorting 基因（`Ezr`/`Efna2`/`Efnb1`）加强区室化[r1]。
- **vs [[neuroepithelial_early_embryo]]**: NEpit 是 E7–E9 的**泛神经上皮干性模块**（`Fez1+ Sox3+ Pax6+ Pdzph1+`，含 12 个区域簇如 `NEpitMd`/`NEpitMH`/`NEpitH`），本群是**区域化身份**（`Otx2`/`Lmo1` 型位置基因）。两者**不互斥**但**层级不同**：泛模块不能分区域，区域基因不能判干性。本文的 4 区 / 7 亚簇重聚类属**区域层**，不与 NEpit 的 12 簇分区一一对应[r1]。
- **vs [[early_neuroblast_nhlh]]**: 神经母细胞为去除干性、获得 `Nhlh1/2`/`Ebf1-3` 的**分化下游**；本群以位置基因（`Otx2`）为主门控，**不**以 neuroblast 转录本为判据。不得把 `Otx2+` 读作「已定型神经元」[r1]。
- **vs 泛神经元（[[neuron]]，parent）**: 本页的身份是**区域位置**而非成熟神经元身份 —— E8.5–E8.75 的脑区细胞尚为神经上皮/早期神经元混合态；`Otx2+` 表示**中脑/前脑的位置**，不表示突触成熟[r1]。
- **vs `Otx2` 的非神经使用**: `Otx2` 在**前部内胚层**（如 CS7 DE2 的 `OTX2+`）亦有表达 —— 跨物种/跨胚层搬运 `Otx2+` 作为脑身份门控会误纳。本页的 `Otx2+` 门控**限于神经隔间**且需与 `Six3`/`Lhx2`/`Pou3f1` 共标[r1]。

## References

- [r1] Lohoff, T., Ghazanfar, S., Missarova, A., Koulena, N., Pierson, N., Griffiths, J. A., ... & Marioni, J. C. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nature Biotechnology, 40(1), 74-85. 10.1038/s41587-021-01006-2 | year: 2022 | if: 33.1 | weight: 31.1

## Notes

- **为何单建页**: 本群有**独立的空间定位**（MHB 吻侧）、**独立的 DEG 面板**（66 DEGs，`Lmo1` 为此侧代表）与**独立的 DC1 极值语义**（DC1 的极值在 MHB），属 `cell_type` 级区域身份；`cl_id` 取 `CL:0000540`（神经细胞类锚），`parent` 挂 [[neuron]]。
- **四区 / 七亚簇体系**: 本图谱把脑重聚类为 **4 大区（prosencephalon · mesencephalon · rhombencephalon · tegmentum）+ 7 亚簇**。本页覆盖其中 `Otx2+` 一侧的 **mesencephalon / prosencephalon**；**tegmentum** 跨两区、其 `Otx2`/`Gbx2` 归属在本篇中未单列，故本页**不**代 `tegmentum` 发言[r1]。
- **`En1` 不可用作边界判别**: `En1` **跨越 MHB 且无偏** —— 以 `En1+` 判「在中脑」或「在后脑」均不成立；判别须用 `Otx2` vs `Gbx2` 极性 + `Fgf8` 峰值 + ephrin 侧向[r1]。
- **`Fgf8` 的读法**: `Fgf8` 在 **MHB 处最高**且与 `Otx2` 反相关 —— 它是**边界信号**而非本群身份 marker；本群自身的 `Fgf8` 水平低。**禁止**把 `Fgf8` 峰值当作本群身份 t[r1]。
- **Caveat — 插补**：本文的 "10,000-plex" 全转录组值为**近邻加权转移**（中位归一化性能 0.73，IQR 0.32–1.09；9 基因劣质插补；`Xist` 被排除）。本群若引用 `Otx2`/`Lmo1` 以外的基因，必须标明是 **imputed** 层[r1]。
- **Caveat — 切片平面**: 矢状切片近似中线但**左右有波动**，限制双侧对比；胚胎 2 存在**尾部倾斜**（见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]）[r1]。
- **Caveat — 整合依赖**: 本群的集合归属依赖**与 E8.5 gastrulation atlas 的 MNN 校正**（外加解剖学人工校正）—— 无参考整合时 seqFISH-only 聚类虽得相近分组，但**细胞类型回收精度低于 scRNA-seq**[r1]（见 [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]]）。
- **Conflict status**: 本批为单篇文献入库，未在 `contradictions.md` 登记新条目。跨页张力提醒：本页为**鼠 E8.5–E8.75 空间转录组层**的区域身份，与 [[neuroepithelial_early_embryo]]（E7–E9 scRNA，12 区簇体系）**聚类体系与粒度不同**，两套区名不可直接互换[r1]。
- Related: [[mouse_embryo_hindbrain_gbx2_pax8_rhombencephalon]], [[midbrain_hindbrain_boundary_otx2_gbx2_eph_ephrin_compartmentalization]], [[neuroepithelial_early_embryo]], [[early_neuroblast_nhlh]], [[neuron]], [[seqfish_sequential_fish_hydrogel_organogenesis]]; context [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]