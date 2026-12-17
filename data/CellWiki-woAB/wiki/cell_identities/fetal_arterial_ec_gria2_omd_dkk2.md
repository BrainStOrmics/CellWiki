---
id: fetal_arterial_ec_gria2_omd_dkk2
type: cell_identity
granularity: cell_type
title: Fetal Arterial Endothelial Subtypes (GRIA2+ GJA5+ / DKK2+ SSUH2+ pseudotime axis / OMD+ PTGIS+ proximal)
aliases: [Fetal arterial EC, Arterial endothelial cell (fetal lung), GRIA2+ arterial EC, DKK2+ SSUH2+ arterial EC, OMD+ arterial EC, PTGIS+ arterial EC, 胎儿动脉内皮细胞]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [fetal_lung_aerocyte_ca4_low_s100a3, pericyte_tbx5_human_lung, endothelial_tip_cxcr4_angiogenic, endothelial_artery_clu_low_collagen]
core_signature:
  rna:
    pos: [GRIA2, GJA5, DKK2, SSUH2, OMD, PTGIS]
    neg: [PROX1, PLVAP, ACKR3, HDAC9, EPCAM, PTPRC]
---

# Fetal Arterial Endothelial Subtypes (GRIA2+ / DKK2+ SSUH2+ / OMD+ PTGIS+)

> 人类胎儿肺**动脉内皮**谱。三个可分的读出：**`GRIA2+ GJA5+`**（早期已指定）、**`DKK2+ SSUH2+`**（构成**伪时序轴**）、**`OMD+ PTGIS+`**（**近端**肺动脉 EC）[r1]。
>
> 关键时间学：**动脉指定先于静脉**——5–6 pcw 即见 `GRIA2+`（`GJA5+`）动脉 EC；中/晚期毛细血管**同时**产出动脉与静脉方向 [r1]。`OMD+` 动脉 EC 在 **adventitial niche** 向 `vSMC` 侧输出 Notch 与 `CXCL12–CXCR4` [r1]。

## Contexts

### Homo sapiens · Lung (fetal, 5–6 pcw; 早期)
- **RNA** (`10x Chromium scRNA-seq`, ~71,752 cells, 5–22 pcw): +GRIA2[r1], +GJA5[r1]（`GJA5` = Cx40，动脉标志连接蛋白）
- **时间序**: 早期（5–6 pcw）**已见** `GRIA2+` 动脉（`GJA5+`）、毛细血管（`THY1+ CD24+`）与淋巴（`PROX1+ STAB1+ UCP2-LO`）→ **动脉指定早于静脉** [r1]
- **谱系排除（RNA）**: -EPCAM、-PTPRC [r1]

### Homo sapiens · Lung (fetal, 9–22 pcw; 伪时序轴)
- **RNA** (`10x scRNA` + 伪时序): **`DKK2+ SSUH2+`** 构成动脉方向的**伪时序（pseudotime）轴** [r1]
- **来源**: 中/晚期**毛细血管同时产生动脉与静脉方向**（非"动脉只来自动脉"的简单谱系）[r1]
- **Chromatin** (`scATAC`, ~100K cells / 67 clusters): 动脉相关染色质状态沿该伪时序轴推进 [r1]

### Homo sapiens · Lung (fetal, 15–22 pcw; 近端动脉 / adventitial niche)
- **`OMD+` 动脉 EC**: `OMD+`、`GJA5+`、`PTGIS+`；**位于近端肺** [r1]
- **Niche 归属** (`CellPhoneDB`, 15–22 pcw): **adventitial niche** = adventitial fibroblasts（`SFRP2+ PI16+ SERPINF1+`）+ **动脉/OMD+ 内皮** + vSMC [r1]
- **配体输出**: **Notch 配体/受体**；**`CXCL12 → CXCR4`** [r1]
- **与气道/肺泡 niche 的区分**: adventitial niche 的信号轴是 Notch 与 CXCL12，而气道 niche 为 `TGFβ3/BMP4`/`FGF7/18`/`WNT5A`，肺泡 niche 为 `WNT2`/`VEGFA–FLT1/FLT4/KDR`/`ALPN–ALPNR` [r1]

### Homo sapiens · Lung (fetal)  <!-- 同时期非动脉内皮边界 -->
- **毛细血管（早期）**: `THY1+ CD24+`；**aerocyte** 20–22 pcw（[[fetal_lung_aerocyte_ca4_low_s100a3]]）[r1]
- **静脉**: `PLVAP+ ACKR3+ HDAC9+`（无清晰亚簇）[r1]
- **淋巴**: `PROX1+ STAB1+ UCP2-LO`；另有 `SCG3+` 淋巴 EC（瓣膜样）[r1]
- **未检出**: systemic / pulmonary circulation EC [r1]

## Distinguishing

- **vs [[fetal_lung_aerocyte_ca4_low_s100a3]]（aerocyte）**: 后者 `CA4-LO S100A3+`、**20–22 pcw 出现**、位于**远端**气腔毛细血管；本页动脉谱为 `GRIA2+/GJA5+`、`DKK2+/SSUH2+` 或 `OMD+/PTGIS+`（**近端**）[r1]。
- **vs 静脉 EC**: `PLVAP+ ACKR3+ HDAC9+`；本页不以该组为门控 [r1]。
- **vs 淋巴 EC**: `PROX1+ STAB1+ UCP2-LO`；本页 `-PROX1` [r1]。
- **vs [[endothelial_tip_cxcr4_angiogenic]]（血管生成 tip 态）**: tip 态为 `CXCR4+` 的**血管生成前沿**状态，属**状态轴**而非胎儿肺动脉谱；本页的 `CXCL12–CXCR4` 是 niche 内的**配体侧**记录，不可把 `CXCR4+` 当动脉判据 [r1]。
- **vs [[pericyte_tbx5_human_lung]] / vSMC**: 壁细胞为 `RGS5/PDGFRB/MCAM` 或 `MYH11/CNN1/TAGLN` 收缩型（`PLN+` 为 vSMC2）；本页为内皮侧（`PECAM1+`）[r1]。
- **vs [[endothelial_artery_clu_low_collagen]]（其他图谱动脉亚状态）**: 该页为 `CLU+` 胶原低动脉 EC（不同图谱/物种语境）；**不可互套**，仅是动脉家族的借用锚点 [r1]。

## Annotation Pitfalls

- **三个门控不是三个互相排斥的簇**：`GRIA2+/GJA5+`、`DKK2+/SSUH2+`、`OMD+/PTGIS+` 描述的是**同一动脉谱的不同读出轴**（早期指定 / 伪时序轴 / 近端亚群），本页按"同页记录一个动脉身份的多读轴"处理——**不要**据单一组合硬切成三个兄弟页 [r1]。
- **`OMD+` 的区域限定**：`OMD` 阳性动脉 EC 定位于**近端肺**；远端动脉 `OMD` 为阴 → 不得把 `OMD+` 当泛动脉门控 [r1]。
- **"动脉指定先于静脉"≠"动脉只来自动脉"**：中/晚期**毛细血管**同时产出动脉与静脉 → 存在**非层级**的动脉来源路径 [r1]。
- **`GRIA2` 不是"神经"证据**：本页 `GRIA2` 是内皮簇的富集基因（谷氨酸能受体）；在成纤维侧 `GRIA1` 亦见于 [[alveolar_fibroblast_spint2_gpc3]] —— 属**转录层节目**，不是电生理或神经身份 [r1]。
- **`CXCL12–CXCR4` 与 `Notch` 是计算预测**：二者来自 15–22 pcw CellPhoneDB，**未做**阻断实验或蛋白层验证；且为 niche 汇总而非指定单细胞对 [r1]。
- **淋巴 `SCG3+` 亚群**：瓣膜样（valve-like）—— 不要与神经内分泌 `SCG3` 语义混淆 [r1]。
- **"未检出体循环/肺循环 EC"**：阴性为采样/注释限制，非不存在 [r1]。
- **`cl_id` 借用**：`CL:0000115`（endothelial cell）宽带锚点；`parent` = [[endothelial_cell]]。

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Zhang, Q., Sun, J., ... & Rawlins, E. L. / Teichmann, S. A. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860.e25. 10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **主 context**: [[human_fetal_lung_multiomic_atlas_he2022]]（5–22 pcw；71,752 scRNA cells + ~100K scATAC cells/67 clusters + Visium + HCR；144 细胞类型）。
- **动脉谱的"近端化"**：`OMD+` 动脉 EC 的**近端**定位与"空间反映时间"轴（[[fetal_lung_proximodistal_space_reflects_time_axis]]）一致——近端大血管先行成熟。
- **待补**：`GRIA2`/`OMD`/`PTGIS` 蛋白层（IF 共标 `PECAM1`、`GJA5`）；`OMD+` 与 `DKK2+` 亚群的**空间互斥性**原位定量；动脉伪时序轴的**方向性证据**（RNA velocity / 谱系标记）；adventitial niche 的 Notch 与 CXCL12 蛋白层验证。