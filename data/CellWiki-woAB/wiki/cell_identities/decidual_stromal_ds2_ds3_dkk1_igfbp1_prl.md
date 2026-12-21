---
id: decidual_stromal_ds2_ds3_dkk1_igfbp1_prl
type: cell_identity
granularity: cell_state
title: Decidual Stromal Cells dS2/dS3 — DKK1+ IGFBP1+ IGFBP2+ IGFBP6+; dS3 additionally PRL+ CYP11A1-high (Decidua Compacta)
aliases: [dS2, dS3, dS-2, dS-3, Decidual stromal cell 2, Decidual stromal cell 3, Decidualized stromal cell]
cl_id: CL:0000057
parent: fibroblast
confused_with: [decidual_stromal_ds1_acta2_dkk1_spongiosa, fibroblast, perivascular_pv1_mcam_acta2, perivascular_pv2_mmp11_acta2]
core_signature:
  rna:
    pos: [PRL, IGFBP1, CYP11A1, IGFBP2, IGFBP6, DKK1]
    neg: [PECAM1, EPCAM, PTPRC]
  protein:
    pos: [PRL, IGFBP1]
    neg: [CD45, CD31]
---

# Decidual Stromal Cells dS2/dS3 — DKK1+ IGFBP1+ IGFBP2+ IGFBP6+ (dS3: PRL+ CYP11A1-high)

> 蜕膜化基质主体，resident in **decidua compacta**；`dS3` 为其中**类固醇合成与泌乳素输出最高**的亚态，标记蜕膜化梯度。

## Contexts

### Homo sapiens · Decidua (early pregnancy, 6–14 gw)
- **RNA** (`10x Chromium 3′ scRNA-seq`, 11 decidua: compacta / spongiosa / basalis): +DKK1[r1], +IGFBP1[r1], +IGFBP2[r1], +IGFBP6[r1], -PECAM1[r1], -EPCAM[r1], -PTPRC[r1]
- **RNA — dS3 增量** (`10x` + `Smart-seq2`): *inherits decidua (early pregnancy) dS2* + +PRL[r1], hi:CYP11A1[r1]（**类固醇生物合成 high**）[r1]
- **Spatial** (`multiplex smFISH` + `IHC` on serial sections): dS2/dS3 位于 **decidua compacta**；**dS3 在 compacta 明显多于 spongiosa**，标记蜕膜化梯度[r1]
- **Niche 输出** (`CellPhoneDB` 计算预测): dS2/dS3 high for **LGALS9**（→ TIM3/`HAVCR2` on dNK）与 **CLEC2D**（→ `KLRB1` on dNK）[r1]

## Distinguishing

- **vs [[decidual_stromal_ds1_acta2_dkk1_spongiosa]]**: dS1 = `ACTA2+ TAGLN+ DKK1+` 但 **`PRL− IGFBP1−`**、位于 spongiosa 腺体间；本页 = `IGFBP1+`（dS3 另加 `PRL+ CYP11A1-hi`）、位于 compacta[r1]。
- **dS2 vs dS3（本页内部）**: `PRL` 与 `CYP11A1` high 为 dS3 侧的增量；`IGFBP1/IGFBP2/IGFBP6/DKK1` 为二者共有 → **以 `IGFBP1+` 不能互分 dS2/dS3**[r1]。
- **vs [[fibroblast]] (泛谱系)**: 本页为蜕膜化后的组织特化基质状态（`parent: fibroblast`）；`ACTA2/TAGLN` 的肌成纤维细胞臂属于 dS1 侧[r1]。
- **vs [[perivascular_pv1_mcam_acta2]] / [[perivascular_pv2_mmp11_acta2]]**: PV 簇是 `MGP+` 的螺旋动脉中膜细胞，非基质；本页不表达 mural 骨架[r1]。

## Annotation Pitfalls

- **`DKK1` 为所有蜕膜基质簇共有**（anti-Wnt tone 全基质共享），**不可**以 `DKK1+` 判别 dS2/dS3 或任一亚态[r1]。
- **dS2/dS3 为一个簇组**：原论文以 dS2/dS3 并称报告 `IGFBP1/2/6` 与免疫调节输出，二者的差异仅在 `PRL`/`CYP11A1` 与 compacta 丰度 —— 若强行二分会把梯度当类型。
- **`LGALS9`/`CLEC2D` 配对为 CellPhoneDB 计算预测**（LGALS9→TIM3/HAVCR2、CLEC2D→KLRB1），须与 dNK3/dNK1 侧的受体表达共证，而非功能验证[r1]。
- **组织层偏置**：compacta 取材会抬高 dS2/dS3 比例、压低 dS1；按层别解释群体比例时须先声明取材层[r1]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **建页粒度**：`cell_state`（dS2/dS3 合并页），`parent: fibroblast`（`CL:0000057`）；与 [[decidual_stromal_ds1_acta2_dkk1_spongiosa]] 构成蜕膜化梯度两端[r1]。
- **蜕膜化梯度**：dS1（spongiosa，未蜕膜化）→ dS2 → dS3（compacta，`PRL+ CYP11A1-hi`，蜕膜化终点）[r1]。
- **免疫调节面**：dS2/dS3 的 `LGALS9`/`CLEC2D` 与 dNK 侧 `HAVCR2`/`KLRB1` 构成抑制性回路，与 EVT 侧 `PVR`–`TIGIT`、`CLEC2D`–`KLRB1` 并列[r1]。
- **共引**：组织级先验池见 [[ventotormo2018_early_maternal_fetal_interface_atlas]]；dNK 侧见 [[decidual_nk_cell_dnk1_kir_lilrb1]]、[[decidual_nk_cell_dnk3_cd160_klrb1_ccl5]]。