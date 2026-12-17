---
id: decidual_stromal_ds1_acta2_dkk1_spongiosa
type: cell_identity
granularity: cell_state
title: Decidual Stromal Cell dS1 — ACTA2+ TAGLN+ DKK1+ PRL− IGFBP1−; Gland-Adjacent in Decidua Spongiosa
aliases: [dS1, dS-1, Decidual stromal cell 1, Decidual stromal cell dS1, ACTA2+ decidual stromal cell]
cl_id: CL:0000057
parent: fibroblast
confused_with: [decidual_stromal_ds2_ds3_dkk1_igfbp1_prl, perivascular_pv1_mcam_acta2, perivascular_pv2_mmp11_acta2, fibroblast, smooth_muscle_cell]
core_signature:
  rna:
    pos: [DKK1, ACTA2, TAGLN]
    neg: [PRL, IGFBP1, PECAM1, PTPRC]
  protein:
    pos: [ACTA2]
    neg: [CD45, CD31]
---

# Decidual Stromal Cell dS1 — ACTA2+ TAGLN+ DKK1+ PRL− IGFBP1−

> 蜕膜基质的非蜕膜化臂：`DKK1+` 但 **`PRL− IGFBP1−`**，保留 `ACTA2/TAGLN` 肌成纤维样张力，解剖上位于 **decidua spongiosa 的腺体之间**。

## Contexts

### Homo sapiens · Decidua (early pregnancy, 6–14 gw)
- **RNA** (`10x Chromium 3′ scRNA-seq`, 11 decidua: compacta / spongiosa / basalis): +DKK1[r1], +ACTA2[r1], +TAGLN[r1], -PRL[r1], -IGFBP1[r1], -PECAM1[r1], -PTPRC[r1]
- **Spatial** (`multiplex smFISH` on serial decidua sections + `IHC`): 定位 **between glands in the decidua spongiosa**（腺体间的疏松层）[r1]
- **Composition** (`CellPhoneDB` 计算预测): DKK1 作为 WNT 拮抗剂参与局部 WNT 张力，与 [[decidual_stromal_ds2_ds3_dkk1_igfbp1_prl]] 共同构成蜕膜基质的 anti-Wnt tone[r1]

## Distinguishing

- **vs [[decidual_stromal_ds2_ds3_dkk1_igfbp1_prl]]**: 决定性判别是 **`PRL`/`IGFBP1` 阴性**（dS1）vs **`IGFBP1+`、部分 `PRL+`**（dS2/dS3）；两者**共有 `DKK1`**，故 `DKK1+` 不能互分[r1]。
- **vs [[perivascular_pv1_mcam_acta2]] / [[perivascular_pv2_mmp11_acta2]]**: dS1 与 PV1/PV2 同 `ACTA2+ TAGLN+`，但 dS1 为**腺体间基质**、不表达 mural 骨架 `MGP` 与 `MCAM`/`MMP11`，而 PV 细胞定位螺旋动脉中膜[r1]。
- **vs [[fibroblast]] (泛谱系)**: dS1 为蜕膜特化状态（`parent: fibroblast`, `CL:0000057`）；`ACTA2+` 提示肌成纤维样张力，但不得据此改判为 [[smooth_muscle_cell]]（缺 `MYH11/CNN1` 成熟收缩模块证据）[r1]。
- **定位优先**：dS1 的鉴别证据是**解剖位置**（decidua spongiosa 腺体间）+ `PRL− IGFBP1−`，不是单一 marker；原论文未给出 dS1 独有的单基因门控[r1]。

## Annotation Pitfalls

- **`DKK1` 是全体蜕膜基质共有**（"all stromal clusters express DKK1"）——用 `DKK1+` 判别任一基质簇均为无效门控[r1]。
- **`ACTA2+ TAGLN+` 在蜕膜内跨三类**（PV1、PV2、dS1）——单凭 `ACTA2` 判 dS1 会把两个血管周簇一并误纳[r1]。
- **`PRL−/IGFBP1−` 可能是蜕膜化梯度而非独立类型**：dS1 → dS2/dS3 沿蜕膜化（decidualization）方向递进，dS1 读作**未蜕膜化/基质侧端点**，按 `cell_state` 记账[r1]。
- **取材层偏置**：dS1 富集于 decidua spongiosa；以 compacta 为主取材的样本会系统性低估 dS1[r1]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **建页粒度**：`cell_state`，`parent: fibroblast`（`CL:0000057`）；与 [[decidual_stromal_ds2_ds3_dkk1_igfbp1_prl]] 构成同一蜕膜化轴的两端[r1]。
- **共引**：组织级先验池见 [[ventotormo2018_early_maternal_fetal_interface_atlas]]；蜕膜 NK 侧的对应受体面见 [[decidual_nk_cell_dnk1_kir_lilrb1]]。
- **未定项**：dS1 是否有独立分泌输出（如 WNT 拮抗之外的基质性因子）在原论文中未与其他基质簇分开报告。