---
id: macro_vcan_marco_ascites_pole
type: cell_identity
granularity: cell_state
title: Ascites-Enriched Macrophage Poles — M4-c5-VCAN and M4-c6-MARCO
aliases: [M4-c5-VCAN, M4-c6-MARCO, ascites macrophage, ascites-associated macrophage (HCC), VCAN+ macrophage, MARCO+ macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_thbs1_s100a_vcan_mdsc_like, macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like, monocyte]
core_signature:
  rna:
    pos: [VCAN, MARCO, S100A8, S100A9]
    neg: [C1QA, TREM2]
---

# Ascites-Enriched Macrophage Poles (M4-c5-VCAN / M4-c6-MARCO)

> 两个以**腹水为富集位点**的 HCC 巨噬细胞状态 `M4-c5-VCAN`（p=0.046）与 `M4-c6-MARCO`（p<0.001）；其腹水来源**以肿瘤为主**（myeloid 79.5% tumor-like），且**体外腹水上清孵育无法**把巨噬细胞诱导入该状态。

## Contexts

### Homo sapiens · Ascites (HCC, treatment-naive / malignant ascites)  <!-- Primary: HCC with malignant ascites; Substate: ascites-enriched pole -->
- **RNA** (`10x 3' scRNA + SMART-seq2`, Harmony-integrated): +VCAN (M4-c5)[r1], +MARCO (M4-c6)[r1], +S100A8/S100A9 (M4-c5 侧)[r1]
- **Tissue preference** (`Ro/e`, ascites vs tumor / adjacent liver / LN / blood): M4-c5-VCAN **p=0.046**；M4-c6-MARCO **p<0.001**（均为**腹水富集**）[r1]
- **Trajectory** (`PAGA`, 10x): 提示 **M4-c1-THBS1 → M4-c5-VCAN** 的转移方向[r1]（见 [[macro_thbs1_s100a_vcan_mdsc_like]]）
- **Origin mapping**: 腹水髓系细胞 **79.5% 为 tumor-like**（2,613 / 3,286 细胞），与腹水淋巴细胞以 blood-like 为主（50.2% blood / 24.9% tumor / 20.8% adjacent liver，6,603 细胞）形成**不对称**（见 [[ascites_lymphocyte_blood_myeloid_tumor_origin_asymmetry]]）[r1]
- **Negative result** (`in vitro` 腹水上清孵育): 腹水上清**未**提高巨噬细胞对腹水巨噬细胞状态的相似度 → 反对「局部腹水微环境驱动状态转换」的假说（见 [[ascites_supernatant_macrophage_state_negative_result]]）[r1]

## Distinguishing

- **vs [[macro_thbs1_s100a_vcan_mdsc_like]]**: 二者共享 `VCAN`，但 M4-c1-THBS1 是**肿瘤/血液富集**的 MDSC-like 状态、**HLA-low**，而腹水极 M4-c5-VCAN 是 **Ro/e 腹水富集**（p=0.046）且 PAGA 位于其下游；**禁止**仅凭 `VCAN+` 在二者间互判 —— 必须叠加**组织来源（腹水 vs 肿瘤）** 与 `THBS1`/`S100A12` 的组合[r1]。
- **vs [[macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like]]**: 肿瘤驻留的 M4-c2-C1QA 为 `+C1QA/+C1QB/+APOE/+TREM2/+SLC40A1/+GPNMB`，属 C1QA 端；腹水两极为 `C1QA− / TREM2−`[r1]。
- **vs [[monocyte]]**: `VCAN`/`S100A8/A9` 本身即是单核–MDSC 侧标志，**不能**单独作为腹水巨噬状态的判据[r1]。
- **M4-c5 vs M4-c6 内部**: 判别轴为 `VCAN`（c5）对 `MARCO`（c6）；二者富集显著性不同（p=0.046 vs p<0.001）[r1]。

## References

- [r1] Zhang, Q., He, Y., Luo, N., Patel, S. J., Han, Y., Gao, R., ... & Zhang, Z. (2019). Landscape and Dynamics of Single Immune Cells in Hepatocellular Carcinoma. Cell, 179(4), 829-845.e20. 10.1016/j.cell.2019.10.003 | year: 2019 | if: 45.5 | weight: 42

## Notes

- **状态粒度**: 本页按 `cell_state` 记账，把两个**同一组织极向**（腹水）的相邻 M4 簇合并为一页；`parent: macrophage`。
- **来源解读的正确方向**: 「腹水富集」≠「腹水原位诱导」。Origin mapping（79.5% tumor-like）与**腹水上清孵育阴性结果**共同支持**肿瘤来源、随腹水积聚**的读法；引用时须写全两侧证据，单一侧不足以定性[r1]。
- **物种/取材限制**: 腹水仅取自部分 HCC 患者（本文 5 位点采样之一），腹水极的细胞数少于肿瘤/血液；`Ro/e` 的 OR 显著性可能受**腹水样本细胞数偏低**影响，M4-c5 的 p=0.046（临界）尤其如此[r1]。
- **跨模态**: 无蛋白层或原位验证；`MARCO`、`VCAN` 在 [[scrna_10x_3p]] 的检出受 dropout 限制，阴性不构成排除证据。