---
id: perivascular_pv2_mmp11_acta2
type: cell_identity
granularity: cell_state
title: Decidual Perivascular Cell PV2 — MGP+ MMP11-high ACTA2/TAGLN+ (Spiral-Artery Smooth Muscle Media)
aliases: [PV2, PV-2, Decidual perivascular cell 2, Perivascular PV2, Decidual perivascular PV2]
cl_id: CL:0000192
parent: smooth_muscle_cell
confused_with: [perivascular_pv1_mcam_acta2, pericyte, decidual_stromal_ds1_acta2_dkk1_spongiosa, smooth_muscle_cell]
core_signature:
  rna:
    pos: [MMP11, MGP, ACTA2, TAGLN, ANGPT1, VEGFA]
    neg: [PECAM1, EPCAM, PTPRC]
  protein:
    pos: [ACTA2, TAGLN]
    neg: [CD31, CD45]
---

# Decidual Perivascular Cell PV2 — MGP+ MMP11-high ACTA2/TAGLN+

> 蜕膜螺旋动脉中膜的第二个血管周状态；与 [[perivascular_pv1_mcam_acta2]] 共用 `MGP+ ACTA2+ TAGLN+` 骨架，以 **`MMP11` high**（vs PV1 的 `MCAM` high）区分。

## Contexts

### Homo sapiens · Decidua (early pregnancy, 6–14 gw)
- **RNA** (`10x Chromium 3′ scRNA-seq`, 11 decidua; decidua compacta / spongiosa / basalis): +MGP[r1], +MMP11[r1], +ACTA2[r1], +TAGLN[r1], -PECAM1[r1], -EPCAM[r1], -PTPRC[r1]
- **RNA** (`Smart-seq2`, full-length): 边界簇校验，`MMP11` 高而 `MCAM` 低于 PV1[r1]
- **Spatial** (`IHC / multiplex smFISH` on serial decidua sections): 与 PV1 同域，定位 **螺旋动脉中膜 (smooth-muscle media)**[r1]
- **Niche 输出** (`CellPhoneDB` 计算预测): PV2 为 **ANGPT1** 与 **VEGFA** 来源，作用于同源内皮受体（见 [[cellphonedb_ligand_receptor_interaction]]）[r1]

## Distinguishing

- **vs [[perivascular_pv1_mcam_acta2]]**: 唯一稳定的判别轴是 **`MMP11` high（PV2）vs `MCAM` high（PV1）**；`MGP`、`ACTA2`、`TAGLN` 在两者间**共有**，不可用作互分[r1]。
- **vs [[pericyte]]**: 本群为 `ACTA2/TAGLN` 阳性的**动脉中膜肌层**状态，而非 `RGS5+ NOTCH3+ ABCC9+ KCNJ8+` 的毛细血管周壁细胞[r1]。
- **vs [[decidual_stromal_ds1_acta2_dkk1_spongiosa]]**: 两者均 `ACTA2+ TAGLN+`；dS1 属 `DKK1+ PRL− IGFBP1−` 的腺体间基质（decidua spongiosa），本群为 `MGP+ MMP11+` 的血管壁细胞[r1]。
- **`MMP11` 的语义边界**：`MMP11`（stromelysin-3）在此仅为**簇判别转录本**，原论文未做蛋白层定量或酶活验证，**不得**据此推断 PV2 具基质降解活性[r1]。

## Annotation Pitfalls

- **PV1/PV2 不是两个谱系**：二者共享 `MGP+ ACTA2+ TAGLN+` 与同一定位（螺旋动脉中膜），读作同一 mural 轨迹上的相邻状态；以 `MCAM`/`MMP11` 作二分时须承认这是**簇级相对高低**而非绝对开关[r1]。
- **`ACTA2+` 三义**：蜕膜中 `ACTA2+ TAGLN+` 覆盖 [[perivascular_pv1_mcam_acta2]]、[[perivascular_pv2_mmp11_acta2]] 与 [[decidual_stromal_ds1_acta2_dkk1_spongiosa]] 三簇，单基因门控必然误纳[r1]。
- **命名注意**：manifest 中 "PMGP shared with PV1" 指两簇共有的 `MGP` 骨架，**不是**一个独立基因 `PMGP`；引用时统一写 `MGP`[r1]。
- **预测层**：ANGPT1/VEGFA–内皮受体轴为 CellPhoneDB 置换检验的**计算预测**，未经功能验证[r1]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **建页粒度**：本页为 `cell_state`（非独立 `cell_type`），`parent: smooth_muscle_cell`（`CL:0000192`），与 [[perivascular_pv1_mcam_acta2]] 并行挂接[r1]。
- **共引**：组织级先验池见 [[ventotormo2018_early_maternal_fetal_interface_atlas]]。
- **未定项**：PV2 相对 PV1 在 decidua basalis vs parietalis 的丰度差、以及 `MMP11` 的蛋白层检出，原论文均未报告。