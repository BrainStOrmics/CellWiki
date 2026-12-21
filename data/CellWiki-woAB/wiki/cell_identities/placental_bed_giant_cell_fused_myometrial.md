---
id: placental_bed_giant_cell_fused_myometrial
type: cell_identity
granularity: cell_state
title: Placental Bed Giant Cell (GC) — Fused Multinucleated Myometrial-Border Trophoblast
aliases: [GC, Placental bed giant cell, Placental giant cell, Multinucleated trophoblast giant cell, GC (Arutyunyan 2023)]
cl_id: CL:0000351
parent: interstitial_evt_invasion_front
confused_with: [interstitial_evt_invasion_front, syncytiotrophoblast, endovascular_evt_spiral_artery]
core_signature:
  rna:
    pos: [RAC1, PRG2, PAPPA, AOC1, EFNB1, JAM2, IFI27]
    neg: [CXCR6, CSF1R, MKI67, HLA-G]
  protein:
    pos: [EFNB1, PRG2]
  chromatin:
    motifs: [GATA2, STAT1]
---

# Placental Bed Giant Cell (GC)

> **多核融合**的滋养层巨细胞，定位于微环境 **ME4（内膜肌层 / inner myometrium，蜕膜–肌层交界）**——即人胎盘植入的**最深侵袭前沿**。由 [[interstitial_evt_invasion_front]] 越过蜕膜后融合而成，携带**I 型干扰素（IFN）程序**并高表达 `EFNB1`/`JAM2`/`SEMA4C` 等**融合与迁移**相关分子[r2]。

## Contexts

### Homo sapiens · Placenta (normal first trimester, 5–13 PCW) — ME4 inner myometrium
- **RNA** (`snRNA-seq`, 10x): +RAC1[r2], +PRG2[r2], +PAPPA[r2], +AOC1[r2], +EFNB1[r2], +JAM2[r2], +SEMA4C[r2], +IFNAR1[r2], +IFNAR2[r2], hi:IFI27[r2], -MKI67[r2]
- **RNA** (`snRNA-seq`, differential vs iEVT): **丢失 `CXCR6` 与 `CSF1R`**（蜕膜髓系交互受体），**获得 I 型 IFN 应答模块**（`IFI27`-hi、`IFNAR1`/`IFNAR2`）[r2]
- **Morphology** (`IHC` on placental bed): **多核巨细胞**形态，位于内膜肌层；`EFNB1` 在**多核 GC** 上经 smFISH 验证[r2]
- **Spatial** (`Visium` + cell2location): GC 得分集中于 **ME4**（蜕膜–肌层交界），与 [[interstitial_evt_invasion_front]] 的 ME3 相邻但可分辨[r2]
- **Spatial** (`smFISH`): `EFNB1` 信号在肌层交界处的**多核细胞内**共定位[r2]
- **Chromatin** (`10x Multiome`, snATAC 可及性): 本状态以 `GATA2`（EVT/滋养层谱系转录因子）与 `STAT1`（**I 型 IFN 通路下游**、与 `IFI27`-hi 极性一致）基序可及性为特征；`STAT1` 的可及性上升是该 IFN 程序在**染色质层**的对应读数[r2]

### Homo sapiens · Placenta (normal first trimester) — 与肌层平滑肌的导向轴
- **Ligand–receptor** (`CellPhoneDB v4`): iEVT/GC 的 `EFNB1` → **肌层 μSMC（`EPHB1`/`EPHB4+`）**；`JAM2`/`JAM3` 同源黏附；`SEMA4C` → `PLXNB2` —— 详见 [[giant_cell_fusion_myometrial_migration_efnb1_ephb_axis]][r2]
- **Spatial**: `EFNB1` 在 GC 表达而受体 `EPHB1`/`EPHB4` 在肌层侧，形成**由浅至深的导向极性**；smFISH 验证 RC 方向[r2]

### Homo sapiens · Placenta (in vitro, PTO/TSC benchmark)
- **RNA** (`snRNA-seq` of PTOs / TSCs): **GC 在两类体外模型均不存在**——既无 `PRG2`/`AOC1` 簇，也无多核形态。作者据此推断 GC 融合分化**需要母体蜕膜/肌层线索**（`EFNB1–EPHB`、`JAM2/JAM3`、`SEMA4C–PLXNB2` 的受体端均来自母体）[r2]。见 [[organoid_tsc_model_benchmark_limits_gc_eevt_absent]][r2]

## Distinguishing

- **vs [[interstitial_evt_invasion_front]]**: iEVT 是 `PLAC8+ SERPINE1/2+ ASCL2+ GATA3+ NFKBIZ+`、**保留 `CXCR6`/`CSF1R`** 的单核侵袭态；GC 是**多核**，`+PRG2/+AOC1/+EFNB1/+JAM2/+IFI27-hi` 且**丢失 `CXCR6`/`CSF1R`**[r2]。判别轴须用 **PRG2/AOC1/IFI27 vs PLAC8/SERPINE1** 加**形态学核数**，不得只用 `PAPPA`（两侧均可见）[r2]。
- **vs [[syncytiotrophoblast]]**: 两者都是多核合体，但 SCT 在**绒毛表面**、`CGB+ CSH1+ GCM1+`、`HLA-G−`；GC 在**肌层交界**、`PRG2+ AOC1+ EFNB1+` 并（残留）`HLA-G` 极性。**禁止**把“多核”当作 SCT 的同义证据[r1,r2]。
- **vs [[endovascular_evt_spiral_artery]]**: eEVT 是动脉**腔内/衬里**态（`NCAM1+ GGT1+ MMP12+ FLT4+`，NOTCH-high）；GC 是**肌层内**态（`PRG2+ AOC1+ EFNB1+`，IFN-high）—— 均为 EVT-2 下游但**解剖与程序均分叉**，见 [[evt_bifurcation_evt2_ievt_eevt_isevt_trajectory]][r2]。
- **核数陷阱**: 单核测序**无法直接给出核数**；`GC` 的多核属性来自 **IHC/形态学**，而簇级 **snRNA-seq 读数是“每个核”而非“每个细胞”**。因此把 GC 的表达谱读作单细胞谱时，必须记住它来自**合体核池**[r2]。
- **`AOC1`/`PRG2` 的归属警告**: `PRG2`（主要碱性蛋白/Gd）与 `AOC1`（二胺氧化酶）在嗜酸性粒细胞/嗜碱性粒及肾、胎盘组织中各有表达；单凭 `PRG2+` 判 GC 会在富含嗜酸/嗜碱粒细胞的样本中误纳，须配 `EFNB1`/`JAM2` 与**肌层位置**[r2]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5
- [r2] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Prigmore, E., Teissandier, A., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **粒度与谱系**: `cell_state`，`parent: interstitial_evt_invasion_front`。CL 号 `CL:0000351`（trophoblast）为多页共享。
- **融合的因果性未证**: `JAM2`/`JAM3`（junctional adhesion molecule）与 `EFNB1`/`SEMA4C` 支持**融合-迁移一致性模型**，但本图谱**未做融合功能的扰动实验**；“GC 由 iEVT 融合而来”是**形态学 + 空间梯度 + 受体–配体极性**三重一致性的推断[r2]。
- **I 型 IFN 程序的来源未定**: `IFI27`-hi + `IFNAR1`/`IFNAR2` 提示 GC 处于**I 型干扰素应答**；本数据未区分是**母体蜕膜/肌层来源 IFN**、**自身旁分泌**、还是**衰老/SASP 样**程序。**禁止**把它读作抗病毒感染的直接证据[r2]。
- **`RAC1` 的级别**: `RAC1` 是**融合/细胞骨架**相关的小 GTP 酶；本页把它列为 GC 特征是以**簇级 RNA 富集**为依据，**不是**一个激活态读数（无 GTP-bound 检测）[r2]。
- **缺失于体外模型的意义**: GC 的缺失是 PTO/TSC 的**最明确局限**之一（另一个是 eEVT），因此以 PTO 研究“完全植入/肌层侵袭”会系统性漏掉该终末态[r2]。
- **命名注意**: 人类 GC 与**啮齿类 trophoblast giant cell（TGC）**虽同名但**非同源等价物**（鼠 TGC 由壁滋养层经内复制产生、位于胎盘外环），跨物种引用时须写全物种限定，不得互替。