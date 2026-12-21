---
id: macro_fn1_angiogenic
type: cell_identity
granularity: cell_state
title: FN1+ CD52+ Pro-Angiogenic TAM (KIDNEY)
aliases: [FN1+ TAM, FN1 hi TAM, CD52+ TAM, KIDNEY angiogenesis TAM]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_vcan_angiogenic, macro_inhba_angiogenic, macro_c1qc_phagocytic]
core_signature:
  rna:
    pos: [FN1, CD52, SPP1]
    neg: [C1QC, VCAN, INHBA]
  protein:
    pos: [CD68, CD52]
  chromatin:
    motifs: [MAFB]
---

# FN1+ CD52+ Pro-Angiogenic TAM (KIDNEY)

> **KIDNEY 特异**的 angiogenesis-high TAM 状态；`FN1^hi CD52^hi`，多色 IHC（CD68/SPP1/CD52）与 FACS 验证；高 `FN1` 与 KIDNEY 不良预后相关 [r1]。

## Contexts

### Human · KIDNEY (tumor, treatment-naive)
- **RNA** (`10x 5' scRNA-seq`): +FN1[r1], +CD52[r1], +SPP1[r1]; 血管生成签名**高**、吞噬签名**低**（angiogenesis-high / phagocytosis-low 轴）[r1]
- **Protein** (`multi-color IHC`): +CD68[r1], +CD52[r1], +SPP1[r1] — 三色 IHC 组合（CD68/SPP1/CD52）用于原位确认该簇 [r1]
- **Protein / Sorting** (`FACS`): CD45⁺7AAD⁻ 分选后经 10x 5′ V3 建库，本簇在 KIDNEY 样本中可稳定检出 [r1]
- **Distribution**：KIDNEY 限制性（在泛癌聚类热图 1F 中仅 KIDNEY 显著），构成该癌型 SPP1 之外的促血管生成 TAM 载体 [r1]
- **Prognosis** (`TCGA Cox`): 高 `FN1` 表达 → **KIDNEY 更差生存**（与 SPP1、VCAN 的泛癌/SKCM 不良效应一致）[r1]

### Human · KIDNEY (adjacent non-cancer tissue)
- **RNA** (`10x 5' scRNA-seq`): *inherits KIDNEY (tumor, treatment-naive)* + 配对健康组织中血管生成相关基因显著更低（HCL, Han 2020）→ TME 诱导程序 [r1]

## Distinguishing

- **vs [[macro_vcan_angiogenic]]**：VCAN⁺ 为 BRCA/SKCM 的 SPP1 代偿簇；本簇以 `FN1` + `CD52^hi` 定义且限 KIDNEY [r1]。
- **vs [[macro_inhba_angiogenic]]**：INHBA⁺ 限于 ESCA/STAD(THCA)；本簇无 `INHBA` 高位点 [r1]。
- **vs [[macro_c1qc_phagocytic]]**：C1QC⁺ TAM 吞噬高、`FN1` 阴性；本簇相反 [r1]。
- **vs SPP1⁺ TAM**：二者同属 angiogenesis-high / phagocytosis-low 轴；本簇在 KIDNEY 中与 SPP1 共现，注释时须以 `CD52/FN1` 区分 [r1]。
- **CD52 陷阱**：`CD52` 亦见于 mast cell 与部分淋巴细胞（本图谱 UCEC mast cell 肿瘤富集 DEG 列表中含 `CD52`）→ 不可单凭 CD52 判为 TAM，须联合 `CD68` 蛋白 [r1]。

## References

- [r1] Cheng, S., Li, Z., Gao, R., Xing, B., Gao, Y., Yang, Y., ... & Zhang, Z. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell, 184(3), 792-809. | year: 2021 | if: 45.5 | weight: 43

## Notes

- **证据等级**：本簇是少数由多色 IHC（CD68/SPP1/CD52）原位支持的 TAM 亚群之一，其余 TAM 簇多依赖转录组聚类 [r1]。
- **癌型限制性警告**：泛癌无通用 TAM 簇，`FN1^hi` 状态在 KIDNEY 外不宜直接套用名称 [r1]。
- **轴归属**：见 [[tam_angiogenesis_vs_phagocytosis_axis]]；M1/M2 打分对本簇不可靠，见 [[m1_m2_coexpression_caveat]] [r1]。
- **上游语境**：见 [[pan_cancer_myeloid_atlas_cheng2021]]。