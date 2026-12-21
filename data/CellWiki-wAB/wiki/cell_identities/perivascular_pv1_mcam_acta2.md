---
id: perivascular_pv1_mcam_acta2
type: cell_identity
granularity: cell_state
title: Decidual Perivascular Cell PV1 — MGP+ MCAM-high ACTA2/TAGLN+ (Spiral-Artery Smooth Muscle Media)
aliases: [PV1, PV-1, Decidual perivascular cell 1, Perivascular PV1, Decidual perivascular PV1]
cl_id: CL:0000192
parent: smooth_muscle_cell
confused_with: [perivascular_pv2_mmp11_acta2, pericyte, decidual_stromal_ds1_acta2_dkk1_spongiosa, smooth_muscle_cell, endothelial_cell]
core_signature:
  rna:
    pos: [MCAM, MGP, ACTA2, TAGLN, ANGPT1, VEGFA]
    neg: [PECAM1, EPCAM, PTPRC]
  protein:
    pos: [ACTA2, TAGLN, MCAM]
    neg: [CD31, CD45]
---

# Decidual Perivascular Cell PV1 — MGP+ MCAM-high ACTA2/TAGLN+

> 蜕膜螺旋动脉中膜的平滑肌/血管周细胞状态；与 PV2 共用 `MGP+ ACTA2+ TAGLN+` 骨架，以 **`MCAM` high**（vs PV2 的 `MMP11` high）区分。

## Contexts

### Homo sapiens · Decidua (early pregnancy, 6–14 gw)
- **RNA** (`10x Chromium 3′ scRNA-seq`, 11 decidua; decidua compacta / spongiosa / basalis): +MGP[r1], +MCAM[r1], +ACTA2[r1], +TAGLN[r1], -PECAM1[r1], -EPCAM[r1], -PTPRC[r1]
- **RNA** (`Smart-seq2`, full-length, 同一批蜕膜标本): 边界簇校验 +MCAM[r1]，与 [[perivascular_pv2_mmp11_acta2]] 以 `MCAM` vs `MMP11` 分离[r1]
- **Spatial** (`IHC / multiplex smFISH` on serial decidua parietalis + basalis sections): 定位 **螺旋动脉中膜 (smooth-muscle media)**；`ACTA2` 蛋白层阳性[r1]
- **Niche 输出** (`CellPhoneDB` 计算预测): PV1(+PV2) 为 **ANGPT1** 与 **VEGFA** 来源，作用于**同源内皮受体**（见 [[cellphonedb_ligand_receptor_interaction]]）[r1]

### Homo sapiens · Decidua (early pregnancy) — minimal gating note
- **无独立状态间门控**：PV1 与 [[perivascular_pv2_mmp11_acta2]] 在 `MGP/ACTA2/TAGLN` 上不可分；判别须落在 `MCAM`（PV1-high）与 `MMP11`（PV2-high）这一对轴上[r1]

## Distinguishing

- **vs [[perivascular_pv2_mmp11_acta2]]**: 同源（共享 `MGP+ ACTA2+ TAGLN+`）且同解剖位置（两者均 IHC/smFISH 定位至螺旋动脉中膜）；本页 = **`MCAM` high**，PV2 = **`MMP11` high**。两者为同一轨迹上相邻的 mural 状态，不应视为两个谱系[r1]。
- **vs [[pericyte]]**: 经典 pericyte 为 `RGS5+ PDGFRB+ NOTCH3+ ABCC9+ KCNJ8+` 且 `ACTA2`-low；本群是 **`ACTA2/TAGLN`+ 的动脉中膜肌层**，而非毛细血管周壁细胞[r1]。
- **vs [[smooth_muscle_cell]] (泛谱系)**: 本页为蜕膜螺旋动脉的**组织特化状态**（`parent: smooth_muscle_cell`）；泛 SMC 的 `MYH11/CNN1/MYL9` 成熟收缩模块在蜕膜血管重塑期是否完整保留，原论文未做逐细胞定量，**不可据泛 SMC 门控直接判 PV1**。
- **vs [[decidual_stromal_ds1_acta2_dkk1_spongiosa]]**: dS1 同样 `ACTA2+ TAGLN+`，但 dS1 为 `DKK1+ PRL− IGFBP1−` 的**腺体间基质**（decidua spongiosa），而 PV1 为 `MGP+ MCAM+` 的**血管壁**细胞；判别靠形态定位 + `MCAM/MGP`，不靠 `ACTA2`[r1]。
- **vs [[endothelial_cell]]**: `MGP/MCAM` 信号易与内皮共染混淆，但本群严格 `-PECAM1`（蛋白 `-CD31`）[r1]。

## Annotation Pitfalls

- **`ACTA2+ TAGLN+` 在蜕膜中有三重归属**：[[perivascular_pv1_mcam_acta2]] / [[perivascular_pv2_mmp11_acta2]]（螺旋动脉中膜）与 [[decidual_stromal_ds1_acta2_dkk1_spongiosa]]（ACT/肌成纤维样基质）**全部阳性** —— 单个 `ACTA2+` 簇不得直接签为血管周细胞，须叠加 `MGP/MCAM` 与解剖位置证据[r1]。
- **`MGP`（MGP/PMGP）是 PV1 与 PV2 的共有骨架**，不能用于二者互分；同样不可用 `MGP` 作 mural 细胞的唯一门控[r1]。
- **计算预测层**：ANGPT1/VEGFA → 内皮受体的配对来自 CellPhoneDB 的置换显著性，属**计算预测**，需功能验证，勿读作已证实的旁分泌作用[r1]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **体系来源**：PV1/PV2 是 Vento-Tormo 2018 蜕膜血管周区室的两簇命名，本库以 `cell_state` 粒度建页、`parent: smooth_muscle_cell`（`CL:0000192`）；两簇共享 `MGP+ ACTA2+ TAGLN+` 起点，仅以 `MCAM`（PV1）/`MMP11`（PV2）分开[r1]。
- **功能读法**：PV1/PV2 被读作**螺旋动脉重塑期的血管稳定/血管生成因子源**（ANGPT1、VEGFA），对应蜕膜螺旋动脉的管壁重塑窗口（6–14 gw）[r1]。
- **解剖轴**：decidua basalis（母胎接触面）与 parietalis/basalis 取材层的 PV1 比例差异原论文未按层定量，勿以层别作门控。
- **共引用**：所属组织先验池见 [[ventotormo2018_early_maternal_fetal_interface_atlas]]。