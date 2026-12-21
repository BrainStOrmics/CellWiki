---
id: fetal_lung_airway_fibroblast_agtr2_s100a4
type: cell_identity
granularity: cell_type
title: Fetal Airway Fibroblast (AGTR2+ S100A4+; adjacent to ASM; sends TGFβ3/BMP4/FGF7/18/WNT5A to epithelium; physical barrier excluding WNT2)
aliases: [Fetal airway fibroblast, Airway fibroblast (fetal lung), AGTR2+ S100A4+ fibroblast, Subepithelial airway fibroblast, 胎儿气道成纤维细胞]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fetal_lung_alveolar_fibroblast_wnt2_fgfr4, fetal_lung_myofibroblast_notum_wnt_inhibitor, myofibroblast_acta2_subepithelial_pf_lung, pericyte_tbx5_human_lung]
core_signature:
  rna:
    pos: [AGTR2, S100A4, WNT5A, FGF7, FGF18]
    neg: [WNT2, EPCAM, PTPRC, PECAM1]
---

# Fetal Airway Fibroblast (AGTR2+ S100A4+)

> 人类胎儿肺**气道壁**成纤维细胞：**紧贴气道平滑肌（ASM）**，向**气道上皮**输送 `TGFβ3`、`BMP4`、`FGF7`、`FGF18`、`WNT5A` [r1]。核心门控：`AGTR2+ S100A4+`。
>
> 其关键结构性作用是**物理屏障**：把气道上皮与远端 `WNT2` 源（[[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]]）隔开，从而建立一个独立的 **WNT5A/FGF 微域** [r1]。见 [[fetal_lung_proximodistal_space_reflects_time_axis]]。

## Contexts

### Homo sapiens · Lung (fetal, 5–22 pcw)
- **RNA** (`10x Chromium scRNA-seq`, ~71,752 cells, 5–22 pcw): +AGTR2[r1], +S100A4[r1], +WNT5A[r1], +FGF7[r1], +FGF18[r1], +TGFB3[r1], +BMP4[r1]
- **谱系排除（RNA）**: -EPCAM（上皮）、-PTPRC（CD45）、-PECAM1（CD31）——基质隔室 [r1]
- **WNT2 阴性**: `-WNT2`——与远端肺泡成纤维互斥；**气道侧不含 WNT2 配体** [r1]
- **Spatial** (`Visium` + `HCR` in situ): 位于**气道上皮下方、紧邻 ASM** 的间质带 [r1]
- **屏障模型**: 本页的物理位置**阻断**远端 `WNT2` 向气道上皮扩散 → 是"近端 WNT5A/FGF、远端 WNT2"两个信号微域得以并存的解剖学基础 [r1]

### Homo sapiens · Lung (fetal, 15–22 pcw; airway niche 配体侧)
- **Niche 归属** (`CellPhoneDB`, 15–22 pcw): **airway niche** = 气道成纤维 + **airway SMC** + **气道上皮** [r1]
- **配体输出**: `TGFβ3` / `BMP4`；`FGF7` / `FGF18` → 上皮 `FGFR2/FGFR3`；`WNT5A`（**非经典 WNT**）→ `FZD`/`ROR` 受体 [r1]
- **与远端 niche 的定量对比**: 气道 niche **FGF 高、canonical WNT 低**；肺泡 niche 相反（`WNT2` 高、FGF 低）[r1]
- **Chromatin** (`scATAC`, ~100K cells / 67 clusters): 气道 niche 的 `WNT5A`/`FGF` 位点开放染色质与远端 `WNT2` 位点呈**区域互斥**状态 [r1]

### Homo sapiens · Lung (fetal, functional test — 撤除 WNT 保留 FGF)
- **Functional test** (`distal tip organoid`): 在**去掉 canonical WNT、保留 FGF** 的培养基中，远端芽尖细胞大量分化为 **basal / secretory / ciliated** —— 即获得**气道样**命运 [r1]
- **推论**: FGF（本页的配体输出之一）足以驱动气道上皮程序；canonical WNT 才是维持 tip 命运的因子 → 与本页"气道侧 FGF-high"的 niche 分工一致 [r1]

### Homo sapiens · Lung (fetal)  <!-- 邻近间质亚型边界 -->
- **vs adventitial fibroblasts（同图谱另型，同页记录）**: `SFRP2+ PI16+ SERPINF1+`，**环绕大血管**；执行 ECM / BMP / TGFβ / WNT 信号 [r1] —— **不是**本页（本页 `AGTR2+ S100A4+`、紧贴 ASM 与气道上皮）
- **vs ASM**: ASM 自 9 pcw 出现；本页为 ASM 旁的成纤维层，二者空间相邻但身份不同 [r1]
- **vs vSMC1 / vSMC2 / pericyte**: 血管壁侧（`NTRK3+ NTN4+ PLN−` / `PLN+` 收缩型 / `FAM162B+` 周细胞），非气道壁 [r1]

## Distinguishing

- **vs [[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]]**: 后者 `WNT2+ FGFR4+ VEGFD+`，围绕**芽尖/微血管与茎部**；本页 `AGTR2+ S100A4+` 且 **`-WNT2`**，紧贴 ASM/气道上皮。**位置 + 配体极性双重互斥** [r1]。
- **vs [[fetal_lung_myofibroblast_notum_wnt_inhibitor]]**: 后者 `CXCL14+ KCNK17+ CT45A3+ THBD-HI PDGFRA+ NOTUM+`（Wnt 抑制剂输出）；本页输出 `WNT5A`（非经典 WNT 配体）+ FGF，无 `NOTUM` 门控 [r1]。
- **vs [[myofibroblast_acta2_subepithelial_pf_lung]]**: 该页是**纤维化/疾病**（PF）语境的 `ACTA2+ LUM+ COL1A1+` 上皮下肌成纤维；本页为**发育**语境、无疾病背景，判别轴为 `AGTR2/S100A4` 而非 `ACTA2` [r1]。
- **vs [[pericyte_tbx5_human_lung]]**: 壁细胞 `RGS5/PDGFRB/MCAM+`、毛细血管周；本页为 `AGTR2+ S100A4+` 气道壁间质 [r1]。
- **vs adventitial fibroblasts**: `SFRP2+ PI16+ SERPINF1+` 环绕**大血管**；本页紧贴 **ASM/气道上皮** [r1]。

## Annotation Pitfalls

- **`S100A4` 不是"纤维化/EMT"判据**：在本胎儿肺图谱中 `S100A4` 是**气道成纤维的区域门控**，与疾病语境的 `S100A4+` CAF 语义无关；跨语境引用必须限定 [r1]。
- **`AGTR2` 是发育语境 marker**：其血管紧张素 II 受体含义**不**意味着本页参与 RAS 功能（本图谱未做功能实验）[r1]。
- **`WNT5A` ≠ canonical WNT**：`WNT5A` 走 `FZD`/`ROR` 非经典分支；因此"气道 niche canonical WNT 低"与本页 `+WNT5A` **不矛盾** —— 两轴必须分开记 [r1]。
- **"物理屏障"是空间推断，非谱系/功能实证**：屏障模型来自 HCR/Visium 定位 + 配体–受体计算（CellPhoneDB），**无**阻断或异位表达实验 [r1]。
- **配体–受体预测的粒度**：`FGF7/FGF18 → FGFR2/FGFR3`、`TGFβ3/BMP4`、`WNT5A → FZD/ROR` 均为 **15–22 pcw 的 CellPhoneDB 汇总**，不指定到单个细胞对；不得写成"本细胞直接激活某上皮细胞"[r1]。
- **"ASM 相邻"不等于"ASM 来源"**：本页与 ASM 的空间邻接是定位描述，**不构成**分化关系证据 [r1]。
- **adventitial fibroblasts 别混用**：同图谱的 `SFRP2+ PI16+ SERPINF1+` 群围绕大血管，与本页不共享门控 [r1]。
- **`cl_id` 借用**：`CL:0000057`（fibroblast）为宽带锚点；`parent` = [[fibroblast]] 表谱系归属。

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Zhang, Q., Sun, J., ... & Rawlins, E. L. / Teichmann, S. A. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860.e25. 10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **主 context**: [[human_fetal_lung_multiomic_atlas_he2022]]（5–22 pcw；71,752 scRNA cells + ~100K scATAC cells/67 clusters + Visium + HCR；144 细胞类型）。
- **三大间质 niche 的分工（He 2022 模型）**：**airway niche**（本页 + airway SMC + 气道上皮；`TGFβ3/BMP4`、`FGF7/18`、`WNT5A`）/ **alveolar niche**（[[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]] + 气腔上皮 + 毛细血管；`WNT2`、`VEGFA–FLT1/FLT4/KDR`、`ALPN–ALPNR`）/ **adventitial niche**（adventitial fibroblast + 动脉/OMD+ 内皮 + vSMC；Notch、`CXCL12–CXCR4`）。
- **待补**：`AGTR2`/`S100A4` 蛋白层共标（固定区域边界）；WNT2 与 AGTR2 的**互斥边界原位定量**（检验"物理屏障"假说）；FGF7/FGF18 的原位蛋白层证实；本页配体对气道上皮类器官的**单独扰动**（当前仅靠撤除 WNT 的间接证据）。