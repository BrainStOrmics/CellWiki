---
id: endovascular_evt_spiral_artery
type: cell_identity
granularity: cell_state
title: Endovascular Extravillous Trophoblast (eEVT) — Spiral-Artery Plug and Endothelial-Replacing State
aliases: [eEVT, Endovascular EVT, Endovascular trophoblast, Intramural trophoblast, eEVT (Arutyunyan 2023)]
cl_id: CL:0000351
parent: extravillous_trophoblast_distal_evt2
confused_with: [interstitial_evt_invasion_front, extravillous_trophoblast_distal_evt2, decidual_extravillous_trophoblast_hlag_pdl1]
core_signature:
  rna:
    pos: [NCAM1, GGT1, MMP12, FLT4, HMGA2, PAX8]
    neg: [TGFB1, CXCR6, CSF1R, MKI67]
  protein:
    pos: [NCAM1, HLA-G]
  chromatin:
    motifs: [GATA6, PBX3, NOTCH2]
---

# Endovascular Extravillous Trophoblast (eEVT)

> 螺旋动脉内**腔内塞（arterial plug）与内皮替代**态的滋养层，定位于微环境 **ME5**。由 [[extravillous_trophoblast_distal_evt2]] 在**分子分叉点**处分出，与 [[interstitial_evt_invasion_front]] 为**并列而非先后**的两条终末路；其程序特征是 **NOTCH-high / TGFβ-low**，与 iEVT 的 TGFβ-high / Wnt-low 恰好互补[r2]。

## Contexts

### Homo sapiens · Placenta (normal first trimester, 5–13 PCW) — ME5 spiral arteries
- **RNA** (`snRNA-seq`, 10x): +NCAM1[r2], +GGT1[r2], +MMP12[r2], +FLT4[r2], +HMGA2[r2], +PAX8[r2], +PLAGL1[r2], +MYCN[r2], +PBX3[r2], +GATA6[r2], lo:TGFB1[r2], -MKI67[r2]
- **RNA** (`snRNA-seq`, differential vs iEVT): **NOTCH 通路高**（`JAG1`/`JAG2` 配体，`NOTCH2`/`NOTCH3` 受体，`HES4` 下游）、**TGFβ 通路低**；iEVT 侧的 `SERPINE1/2`、`ASCL2`、`NFKBIZ` 在本状态不突出[r2]
- **Chromatin** (`10x Multiome`, MEFISTO 联合因子): 本状态对应**晚期侵袭因子 F6→F10** 的末段（F10 为 eEVT 特征）；`GATA6`/`PBX3` 基序可及性上升[r2]
- **Protein** (`IHC`): `NCAM1` 在螺旋动脉**腔内塞与近端衬里**阳性；**细胞柱（VCT-CCC）为阴性** —— 即 `NCAM1` 是 eEVT 的**位置分辨门控**而非泛 EVT 门控[r2]
- **Spatial** (`multiplexed smFISH`): `NCAM1` 信号按 **CCC− / plug+ / proximal lining+** 分布，与 eEVT 的空间占据一致；这是 eEVT 在**原位**被确认的主要依据[r2]
- **Spatial** (`Visium` + cell2location): eEVT 得分集中于 ME5（螺旋动脉周围），与 iEVT 的 ME3（蜕膜浸润前沿）分离[r2]

### Homo sapiens · Placenta (normal first trimester) — 微环境交互
- **Ligand–receptor** (`CellPhoneDB v4`, smFISH 校验部分): eEVT `JAG1` → 动脉侧 `NOTCH2`；eEVT `COL21A1` → `ITGA2`；`NCAM1–NCAM1` 同源黏附；`EPHA1`/`CXCL12`/`FLT4`/`ANGPT4` ↔ 内皮侧 `EFNA1`/`EFNA5`/`VEGFC`/`TEK` —— 详见 [[spiral_artery_remodeling_crosstalk_axes]][r2]
- **Spatial** (`smFISH`): `FLT4`（VEGFR3）在动脉内 eEVT 上可检出，提示淋巴管型 VEGF 信号参与[r2]

### Homo sapiens · Placenta (in vitro, PTO/TSC benchmark)
- **RNA** (`snRNA-seq` of PTOs / TSCs): **eEVT 在两类体外模型均缺失**（`FLT4`/`NCAM1`/`GGT1` 无 bona fide 对应簇）—— 作者据此推断 eEVT 分化**需要母体蜕膜与动脉线索**；参见 [[organoid_tsc_model_benchmark_limits_gc_eevt_absent]][r2]

## Distinguishing

- **vs [[interstitial_evt_invasion_front]]**: iEVT 是 `PLAC8+ SERPINE1/2+ ASCL2+ GATA3+ NFKBIZ+` + **TGFβ-high / Wnt-low**；eEVT 是 `NCAM1+ GGT1+ MMP12+ FLT4+ HMGA2+ PAX8+` + **NOTCH-high / TGFβ-low**。两群**共享 `HLA-G+` EVT 身份**，判别的唯一可靠轴是 **NCAM1/GGT1/MMP12 vs PLAC8/SERPINE1/SERPINE2** 加**空间位置（动脉内 vs 蜕膜间质）**[r2]。
- **vs [[extravillous_trophoblast_distal_evt2]]**: EVT-2 是**分叉点/非增殖母态**（`ADAMTS20+ ITGA1+ CSF1R+ PVR+ CCR1+ CXCR6+ PLXND1+`），保留母体免疫交互受体；eEVT **丢失 `CXCR6`/`CSF1R`** 而获得 `NCAM1`/`GGT1`/`MMP12`——即从“读取蜕膜免疫线索”切换到“改造血管壁”[r2]。见 [[evt_bifurcation_evt2_ievt_eevt_isevt_trajectory]]。
- **vs [[decidual_extravillous_trophoblast_hlag_pdl1]]**: dEVT（Vento-Tormo 2018 体系）是 `HLA-G-hi PAPPA/PAPPA2+ CD274+ NT5E+` 的**泛蜕膜 EVT** 集合；本页是其**动脉内亚态**的进一步解析。引用 dEVT 的 `PAPPA`/`CD274` 极性别直接搬到 eEVT —— 本状态未以这些基因为判别轴[r1,r2]。
- **`PAX8`/`HMGA2`/`MYCN` 的陷阱**: 这些是**非滋养层经典**（苗勒管/Müllerian、间质）相关基因，在此处作为 eEVT 的**肿瘤样重编程**特征出现；把它们当作谱系门控（如“苗勒来源”）是错误读法[r2]。
- **`NCAM1` 非泛 EVT 门控**: dNK 与神经/肌肉亦 `NCAM1+`；在本组织内 `NCAM1+` 需配 `HLA-G+` 与**动脉腔内位置**才判 eEVT[r2]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5
- [r2] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Prigmore, E., Teissandier, A., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **粒度与谱系**: `cell_state`，`parent: extravillous_trophoblast_distal_evt2`（与 [[interstitial_evt_invasion_front]] 为**姐妹态**，非父子）。CL 号 `CL:0000351`（trophoblast）为多页共享，不具区分力。
- **分化方向的证据强度**: “EVT-2 → eEVT”来自**转录组相似度/伪时序 + 空间邻近（动脉内）+ `NCAM1` smFISH/IHC 极性（CCC−、plug+、proximal lining+）**；**无谱系追踪、无时间戳**。因此它是**高度一致的推断**，而非方向性证据；不得用 eEVT 的分化顺序去否证 EVT-2 作为 iEVT 前体的独立性[r2]。
- **血管重塑的因果链未建立**: `MMP12`、`COL21A1`、`JAG1–NOTCH2` 等提示**动脉壁介质破坏与纤维蛋白样变（fibrinoid change）**，但本图谱**未**做功能扰动或直接观察介质破坏动力学；“eEVT 引起重塑”应读作**配体–受体与空间共定位支持的一致性模型**[r2]。
- **为什么体外模型做不出 eEVT**: 该状态需要**血流/动脉壁线索**（`NOTCH2/3` 受体端来自动脉侧、`FLT4`–`VEGFC`）与**母体来源配体**；PTO/TSC 培养体系缺少这些输入[r2]。见 [[organoid_tsc_model_benchmark_limits_gc_eevt_absent]]。
- **`PAX8` 在滋养层中的非经典性**: 若下游查询以 `PAX8` 检索（常见于苗勒管/卵巢/甲状腺注释管线），会**误纳** eEVT —— 务必以组织与 `HLA-G`/`NCAM1` 上下文共同限定。