---
id: macro_inhba_angiogenic
type: cell_identity
granularity: cell_state
title: "INHBA+ Pro-Angiogenic TAM (GI Cancers: STAD, ESCA)"
aliases: [INHBA+ TAM, INHBA hi TAM, SPP1-compensatory GI angiogenesis TAM]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_vcan_angiogenic, macro_fn1_angiogenic, macro_c1qc_phagocytic]
core_signature:
  rna:
    pos: [INHBA, SPP1]
    neg: [C1QC, VCAN]
  chromatin:
    motifs: [MAFB]
---

# INHBA+ Pro-Angiogenic TAM (GI Cancers: STAD, ESCA)

> 在 SPP1⁺ TAM 缺席语境下补位的**代偿性促血管生成 TAM**；`INHBA^hi`，按簇分布热图（1F）呈**癌型限制性**：ESCA、STAD（及 THCA）[r1]。

## Contexts

### Human · Pan-cancer (tumor, treatment-naive) — STAD / ESCA
- **RNA** (`10x 5' scRNA-seq`): +INHBA[r1], +SPP1[r1]; 血管生成签名**高**、吞噬签名**低**（angiogenesis-high / phagocytosis-low 轴）[r1]
- **Distribution**：癌型限制性簇（热图 1F 中仅 ESCA、STAD、THCA 出现），消化道肿瘤中构成 SPP1⁺ 缺席处的主要促血管生成 TAM [r1]
- **Chromatin / Regulon** (`SCENIC`): motif:MAFB[r1]（泛巨噬核心调控；无独立亚型特异 TF 支持）[r1]
- **Spatial**：本图谱未对该簇做原位 IHC/IF 定位 [r1]

### Human · Pan-cancer (adjacent non-cancer tissue)
- **RNA** (`10x 5' scRNA-seq`): *inherits Pan-cancer (tumor, treatment-naive)* + 血管生成相关基因在配对健康组织中远低（HCL, Han 2020）→ 提示 TME 诱导 [r1]

## Distinguishing

- **vs [[macro_vcan_angiogenic]]**：同样为 SPP1 代偿性促血管生成 TAM，但 VCAN⁺ 见于 BRCA/SKCM；本簇由 `INHBA` 定义且限定于 ESCA/STAD(THCA) [r1]。
- **vs [[macro_fn1_angiogenic]]**：FN1⁺ CD52⁺ 为 KIDNEY 特异、CD52^hi（IHC 验证）；本簇无 CD52 高位点 [r1]。
- **vs [[macro_c1qc_phagocytic]]**：C1QC⁺ TAM 是 phagocytosis-high、`INHBA` 阴性；本簇相反 [r1]。
- **vs SPP1⁺ TAM**：本簇与 SPP1 轴功能等价但标记互补 — 在同一癌型中同时存在时不能合并注释 [r1]。
- **谱系门控**：巨噬谱系本底为 `CD68/C1QA/B/C` 与 `S100A8/A9/FCN1` 低，可排除单核来源误判 [r1]。

## References

- [r1] Cheng, S., Li, Z., Gao, R., Xing, B., Gao, Y., Yang, Y., ... & Zhang, Z. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell, 184(3), 792-809. | year: 2021 | if: 45.5 | weight: 43

## Notes

- **癌型限制性**：热图 1F 中仅 ESCA/STAD/THCA 出现；跨癌套用本簇名称会造成假阳性（无通用 TAM 簇的前提下）[r1]。
- **INHBA 语义**：INHBA（activin A 亚基）属于 TGF-β 超家族，与基质/血管生成程序一致，但本图谱未见针对该簇的功能扰动验证 [r1]。
- **轴归属**：见 [[tam_angiogenesis_vs_phagocytosis_axis]]；M1/M2 分型不适用于本簇，见 [[m1_m2_coexpression_caveat]] [r1]。
- **上游语境**：见 [[pan_cancer_myeloid_atlas_cheng2021]]。