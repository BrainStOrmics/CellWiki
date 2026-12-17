---
id: skin_fibroblast_mmp2_col1a1_fb1
type: cell_identity
granularity: cell_state
title: Skin Fibroblast Fb1 — Dominant Dermal Fibroblast (MMP2+ COL1A1+ COL1A2+ NT5E/CD73+)
aliases: [Fb1, Dermal Fibroblast Fb1, Skin Fibroblast Fb1, Fb1 (Reynolds 2021), Fb2, Fb3, CXCL12+ CCL19+ Dermal Fibroblast, Dermal Fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [pericyte, smooth_muscle_cell, schwann_cell]
core_signature:
  rna:
    pos: [MMP2, COL1A1, COL1A2, NT5E, DCN, LUM]
    neg: [PECAM1, PTPRC, EPCAM, KRT14]
  protein:
    pos: [CD73, CD90]
    neg: [CD45, CD31]
---

# Skin Fibroblast Fb1 — Dominant Dermal Fibroblast

> 真皮成纤维细胞主群（`MMP2+ COL1A1+ COL1A2+ NT5E(CD73)+`），Reynolds 2021 皮肤图谱中比例最高、并在胎儿真皮中共享 ECM 程序的间质群体；同图谱并行定义 **Fb2**（疾病扩增、`CXCL12+ CCL19+`）与 **Fb3** 两个次级状态。

## Contexts

### Homo sapiens · Skin (normal)  <!-- adult mammoplasty, interfollicular -->
- **RNA** (`scRNA 10x 3′`): +MMP2[r1], +COL1A1[r1], +COL1A2[r1], +NT5E[r1], +DCN[r1], +LUM[r1], -PECAM1[r1], -PTPRC[r1]
- **Composition**: Fb1 为真皮成纤维细胞的**主导状态**（Fb1/Fb2/Fb3 三态中占比最高）[r1]
- **State split**: Fb2 = `CXCL12+ CCL19+`；Fb3 为第三个次级状态（本图谱未给出足以独立门控的专属 panel）[r1]
- **Spatial**: 采样深度仅至**网状真皮顶部**（200 µm 环钻），毛囊/附件周围成纤维细胞**未被充分采样**[r1]（见 [[skin_mammoplasty_top_reticular_dermis_sampling_caveat]]）

### Homo sapiens · Skin (atopic dermatitis / psoriasis)
- **RNA** (`scRNA 10x 3′`): Fb2 在 AD 与银屑病的**皮损与非皮损**中均**显著富集**，并上调 +CXCL12[r1], +CCL19[r1]
- **Delta**: Fb1 本身无显著疾病方向性扩增；扩增集中于 Fb2，提示 `CXCL12/CCL19` 轴是炎症真皮中成纤维细胞的主要贡献[r1]

### Homo sapiens · Skin (fetal, 7–10 PCW)
- **RNA** (`scRNA 10x 3′`): 胎儿真皮成纤维细胞表达 **Fb2 样** ECM 基因 +COL1A1[r1], +COL1A2[r1], +COL6A1[r1]，读作基质重塑/维持程序
- **Caveat**: 胎儿比较窗口仅 7–10 PCW（第一孕期），无法覆盖后续真皮成熟段[r1]

## Distinguishing

- **vs [[pericyte]] / [[smooth_muscle_cell]]**: Fb1 为 `+COL1A1/+COL1A2/+DCN/+LUM`，缺乏 mural 门控（`RGS5`, `MYH11`, `MCAM`)；注意 `ACTA2` 在肌成纤维样状态中可共享[r1]。
- **vs [[endothelial_cell]]**: `-PECAM1`（CD31），且无 `ACKR1/SELE` 等内皮活化程序[r1]（VE3 侧见 [[skin_fetal_ve_developmental_endothelium]]）。
- **vs [[skin_macrophage_f13a1_nr4a1_mac2_lesional]]**: 髓系状态为 `+PTPRC(F13A1/NR4A1)`，Fb1 为 `-PTPRC`[r1]。
- **Fb1 vs Fb2 vs Fb3（同图谱内部）**: 三者共享 `MMP2/COL1A1/COL1A2/NT5E` 泛成纤维程序，**Fb2 的判别轴是 `CXCL12`/`CCL19` 而非新的 ECM 基因**；不得用 `MMP2+` 单独判定 Fb1（对 Fb2/Fb3 亦为阳性）[r1]。

## Annotation Pitfalls

- **`NT5E`(CD73) 不是皮肤成纤维细胞专属门控**：T 细胞、内皮细胞亚群亦可表达；在 dermal 悬液注释中须与 `COL1A1/COL1A2/MMP2` 联合使用[r1]。
- **`CXCL12+` 成纤维细胞 ≠ Fb1**：本图谱中 `CXCL12` 是 Fb2 的疾病扩增标志；跨图谱检索 `CXCL12+` 间质时须区分血管周/内皮来源（见 [[endothelial_cxcl12_perivascular]]）[r1]。
- **附件缺失偏置**：环钻仅取网状真皮顶部，Fb1/Fb2/Fb3 的比例不覆盖毛囊乳头/毛囊周真皮鞘成纤维细胞[r1]。

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- 同图谱背景见 [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]]；体表皮损–非皮损共享 T 细胞克隆见 [[skin_t_cell_clonality_shared_lesional_nonlesional]]。
- `Fb1/Fb2/Fb3` 为本图谱的簇标签，收入 `aliases`；跨图谱比较时一律写全「Reynolds 2021 Fb1」。