---
id: melanoma_malignant_mitf_high_pigmentation_state
type: cell_identity
granularity: cell_state
title: Melanoma Malignant Cell — MITF-high Pigmentation/Differentiation State (TYR+ PMEL+ MLANA+)
aliases: [MITF-high melanoma state, pigmentation/differentiated malignant state, Mel MITF-hi, MITF-program melanoma cell]
cl_id: CL:0002071
parent: null
confused_with: [melanoma_malignant_axl_high_ngfr_low_mitf, melanocyte]
core_signature:
  rna: { pos: [MITF, TYR, PMEL, MLANA], neg: [AXL, NGFR] }
  protein: { pos: [MITF], neg: [AXL, NGFR] }
---

# Melanoma Malignant Cell — MITF-high Pigmentation/Differentiation State

> 黑色素瘤恶性细胞的**MITF-high 色素/分化程序**端点：转录因子 `MITF` 驱动下游色素谱系靶基因 `TYR`、`PMEL`、`MLANA`；与 AXL-high 去分化态构成**互斥连续谱的两极**。

## Contexts

### Homo sapiens · Metastatic melanoma (treatment-naïve / pre-resistance)
- **RNA** (`10x scRNA`): +MITF[r1], +TYR[r1], +PMEL[r1], +MLANA[r1], lo:AXL[r1], lo:NGFR[r1]
- **Program anti-correlation**: MITF 程序与 AXL 程序强烈反相关（P<10⁻²⁴），且**同一肿瘤内两种状态在单细胞分辨率下共存**[r1]
- **Protein** (`IF / mIHC`): MITF 程序阳性细胞与 AXL 蛋白信号**互斥**（mutually exclusive by immunofluorescence），构成连续谱而非离散两群[r1]
- **Spatial / bulk deconvolution** (`TCGA melanoma bulk`, n=471): 该 MITF-high 程序与推断的 **CAF 丰度呈负相关**（inverse association）[r1]

### Homo sapiens · Metastatic melanoma (relapsed / RAF-inhibitor resistant)
- **RNA** (`10x scRNA`): 在 6/6 对 vemurafenib 或 dabrafenib+trametinib **复发活检配对**中，肿瘤群体**偏离** MITF-high 程序、转向 AXL-high 程序（binomial P<0.05；4/6 单个配对显著）[r1]
- **CCLE cell lines** (n=18): 高 MITF/低 AXL 端对应**对 RAF 抑制剂更敏感**的一端（AXL+ 比例与 RAF 抑制剂敏感性呈**反比**）[r1]

## Distinguishing

- **vs [[melanoma_malignant_axl_high_ngfr_low_mitf]]**: 两者共用黑色素瘤恶性细胞身份（`CL:0002071`），但由**互斥的转录极**定义 —— MITF-high 端 `+MITF +TYR +PMEL +MLANA`、`-AXL -NGFR`；AXL-high 端 `+AXL +NGFR`、`-MITF`。**禁止**按单一 marker 单向判定（应看两极程序的反相关方向）；蛋白层亦为互斥（IF）[r1]。
- **vs [[melanocyte]]**: 正常黑色素细胞同样表达 `MITF`/`TYR`/`PMEL`/`MLANA` 色素谱系基因，**转录层不可区分**；须以**推断 CNV（见 [[inferred_cnv_malignant_cell_classification]]）+ 肿瘤特异性聚类**判定其恶性身份（非恶性细胞跨肿瘤按细胞类型聚类、恶性细胞按肿瘤聚类）[r1]。
- **vs 循环/增殖状态**: 该状态是**分化/色素轴**的两极之一，独立于**增殖（cycling vs non-cycling）**轴；`KDM5B (JARID1B)+` 慢周期态（见 [[melanoma_malignant_kdm5b_slow_cycling]]）为另一独立判别轴[r1]。

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., Wadsworth, M. H., Treacy, D., Trombetta, J. J., ... & Garraway, L. A. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. 10.1126/science.aad0501 | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- **上下文归属**: 本状态的队列级上下文见 [[tirosh2016_metastatic_melanoma_scrna]]（4,645 细胞 / 19 肿瘤，CD45⁺ 与 CD45⁻ FACS 分流）。
- **共存的含义**: 「每一肿瘤（含未经治疗的 Mel79/80/81）在单细胞分辨率下同时含两种状态」——即使 bulk 分类为单一状态，也不得把该肿瘤标成「纯 MITF-high」[r1]。
- **与 CAF 丰度的关系是共关联（co-association）而非因果**：TCGA 去卷积显示 MITF-high 程序与推断 CAF 丰度反相关，但两程序（肿瘤来源 AXL 程序 vs CAF 来源 AXL 程序）为**不同基因集**，见 [[melanoma_caf_axl_mitf_bulk_correlation_axis]][r1]。