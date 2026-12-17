---
id: macro_vcan_angiogenic
type: cell_identity
granularity: cell_state
title: VCAN+ Pro-Angiogenic TAM (SPP1-Compensatory; BRCA, SKCM)
aliases: [VCAN+ TAM, VCAN hi TAM, SPP1-compensatory angiogenesis TAM]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_c1qc_phagocytic, macro_inhba_angiogenic, macro_fn1_angiogenic]
core_signature:
  rna:
    pos: [VCAN, SPP1, CD52]
    neg: [C1QC, FCN1]
  chromatin:
    motifs: [MAFB, HIF1A]
---

# VCAN+ Pro-Angiogenic TAM (SPP1-Compensatory; BRCA, SKCM)

> 在 **SPP1⁺ TAM 缺席的癌型**（BRCA、MEL/SKCM）中承担 angiogenesis-high / phagocytosis-low 功能的代偿性促血管生成 TAM；`VCAN^hi`，且高 VCAN 与 SKCM 不良预后相关 [r1]。

## Contexts

### Human · Pan-cancer (tumor, treatment-naive) — BRCA / SKCM
- **RNA** (`10x 5' scRNA-seq`): +VCAN[r1], +SPP1[r1]（阳性见于部分簇）, +CD52[r1]; 血管生成签名**高**、吞噬签名**低**（GSVA）[r1]
- **Distribution**：肿瘤富集；在 SPP1⁺ TAM 型缺失的癌型中成为血管生成程序的主要载体（即"compensatory pro-angiogenic TAM"）[r1]
- **Prognosis** (`TCGA Cox`): 高 `VCAN` 表达 → **SKCM 生存劣势**（不良 OS）[r1]
- **Chromatin / Regulon** (`SCENIC`): motif:MAFB[r1], motif:HIF1A[r1]（缺氧-血管生成轴关联，计算推断）[r1]
- **谱系排除项**：`-FCN1`（区别于单核来源 `FCN1^hi` 群体与 DC 谱系的 [[cdc2_fcn1_blood]]）[r1]

### Human · Pan-cancer (MEL / SKCM, post-ICI reanalysis)
- **Abundance** (`SciBet` deconvolution of Sade-Feldman MEL cohort): 在 **ICI 应答者中比例更低** → 血管生成相关 TAM 与免疫治疗应答的差异相关（关联性，非因果）[r1]

### Human · Pan-cancer (adjacent non-cancer tissue)
- **RNA** (`10x 5' scRNA-seq`): *inherits Pan-cancer (tumor, treatment-naive)* + 配对健康组织（HCL, Han 2020）中血管生成相关基因远低于肿瘤 → 该程序为 **TME 诱导** 而非组织固有 [r1]

## Distinguishing

- **vs [[macro_c1qc_phagocytic]]**：C1QC⁺ TAM 为 phagocytosis-high、经典 M2 反而低；本簇 phagocytosis-low、angiogenesis-high [r1]。
- **vs [[macro_inhba_angiogenic]]**：INHBA⁺ TAM 主要在消化道肿瘤（STAD/ESCA，热图 1F 另含 THCA）；本簇主要标记 BRCA/黑色素瘤谱系 [r1]。
- **vs [[macro_fn1_angiogenic]]**：FN1⁺ CD52⁺ TAM 为 KIDNEY 特异；本簇以 `VCAN` 而非 `FN1` 为核心标记 [r1]。
- **vs SPP1⁺ TAM（同轴但不同癌型）**：SPP1⁺ TAM 见于 8 种癌型（BRCA、PAAD、LUNG、CRC、UCEC、NPC、OV-FTC、THCA）；本簇在 SPP1⁺ 缺失处补位 — 二者是**功能等价位点、标记不同**，不可混淆为同一细胞 [r1]。
- **vs [[cdc2_il1b_proinflammatory]]**：DC 谱系（`CD1C/CD1E/FCER1A`）；本簇为巨噬谱系（`CD68/C1QA` 背景，`CD1C` 阴性）[r1]。

## References

- [r1] Cheng, S., Li, Z., Gao, R., Xing, B., Gao, Y., Yang, Y., ... & Zhang, Z. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell, 184(3), 792-809. | year: 2021 | if: 45.5 | weight: 43

## Notes

- **互补原则**：泛癌 TAM 分型应理解为"angiogenesis-high / phagocytosis-low 轴"上的占据者随癌型更换标记（SPP1 → VCAN / INHBA / FN1），见 [[tam_angiogenesis_vs_phagocytosis_axis]] [r1]。
- **ICI 相关性**：应答者中下降的是本簇（血管生成型），而 [[macro_c1qc_phagocytic]] 不变 → 支持"促血管生成 TAM 模块影响免疫治疗应答"的假设，但属回顾性重分析 [r1]。
- **待消解**：本簇与 SPP1⁺ TAM 在部分癌型共存时的比例分配与"谁主导"缺少统一量化口径，解释需回到原图 [r1]。
- **上游语境**：见 [[pan_cancer_myeloid_atlas_cheng2021]]。