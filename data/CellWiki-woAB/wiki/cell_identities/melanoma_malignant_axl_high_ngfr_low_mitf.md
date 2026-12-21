---
id: melanoma_malignant_axl_high_ngfr_low_mitf
type: cell_identity
granularity: cell_state
title: Melanoma Malignant Cell — AXL-high / NGFR+ (p75NTR) MITF-low Dedifferentiated State
aliases: [AXL-high melanoma state, MITF-low dedifferentiated malignant state, AXL+ NGFR+ melanoma cell]
cl_id: CL:0002071
parent: null
confused_with: [melanoma_malignant_mitf_high_pigmentation_state, melanoma_malignant_kdm5b_slow_cycling]
core_signature:
  rna: { pos: [AXL, NGFR], neg: [MITF, TYR, PMEL, MLANA] }
  protein: { pos: [AXL, NGFR], neg: [MITF] }
---

# Melanoma Malignant Cell — AXL-high / NGFR+ (p75NTR) MITF-low Dedifferentiated State

> 黑色素瘤恶性细胞的**AXL-high / MITF-low 去分化端点**：`AXL` 与 `NGFR`（p75NTR）共表达，**与 MITF 色素程序负相关**（P<10⁻²⁴），在 RAF 抑制剂复发灶中系统性富集。

## Contexts

### Homo sapiens · Metastatic melanoma (treatment-naïve)
- **RNA** (`10x scRNA`): +AXL[r1], +NGFR[r1], lo:MITF[r1], lo:TYR[r1], lo:PMEL[r1], lo:MLANA[r1]
- **Program anti-correlation**: 与 MITF 程序强反相关（P<10⁻²⁴）；与 [[melanoma_malignant_mitf_high_pigmentation_state]] 在**每一肿瘤内单细胞分辨率下共存**[r1]
- **Protein** (`IF`): AXL 蛋白与 MITF 程序信号**互斥**，两态构成连续谱[r1]
- **Bulk deconvolution** (`TCGA melanoma`, n=471): 该程序与推断的 **CAF 丰度正相关**（对应 MITF-high 端为负相关）[r1]

### Homo sapiens · Metastatic melanoma (RAF-inhibitor relapsed)
- **RNA** (`10x scRNA`, 配对复发活检): 6/6 对 vemurafenib 或 dabrafenib+trametinib 复发活检中群体**转向** AXL-high 程序（binomial P<0.05；4/6 单个配对显著）[r1]
- **Co-upregulated**: `PDGFRB` 随 AXL-high 程序共同上调[r1]
- **Distinct resistant subset**: `MET`-high 为**另一独立**耐药亚群（不等同于 AXL-high 态）[r1]

### Homo sapiens · Melanoma cell lines (CCLE, n=18)
- **AXL⁺ fraction**: 各细胞系 AXL⁺ 细胞比例跨度 **<1%–99%**，与 `AXL` mRNA 相关，且与 **RAF 抑制剂敏感性呈反比**[r1]
- **Drug-induced shift**: 药物处理使 **6/10** 细胞系的 AXL⁺ 比例上升，并伴随 **pERK 快速下降**[r1]

## Distinguishing

- **vs [[melanoma_malignant_mitf_high_pigmentation_state]]**: 同一恶性身份的**相反转录极**；AXL-high 端 `+AXL +NGFR`、`-MITF -TYR -PMEL -MLANA`。蛋白层互斥（IF）；**禁止**用单一 marker 单向判断，须看两程序的反相关方向[r1]。
- **vs [[melanoma_malignant_kdm5b_slow_cycling]]**: KDM5B⁺ 态是**增殖/慢周期轴**的判别（与 Ki67 互斥），与 AXL-high 的去分化轴为**不同判别轴**，不应互为同义[r1]。
- **vs 肿瘤来源 AXL 程序 vs CAF 来源 AXL 程序**: AXL 亦在 CAF 中被报告；黑色素瘤来源与 CAF 来源的 AXL 程序为**不同基因集**，两者都只是与推断 CAF 丰度**共关联**，不得读作共享调控因子，见 [[melanoma_caf_axl_mitf_bulk_correlation_axis]][r1]。
- **vs [[melanocyte]]**: 正常黑色素细胞为色素谱系（`+MITF +TYR +PMEL +MLANA`），与本态的 `-MITF` 相反；恶性身份须以推断 CNV（见 [[inferred_cnv_malignant_cell_classification]]）判定[r1]。

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., Wadsworth, M. H., Treacy, D., Trombetta, J. J., ... & Garraway, L. A. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. 10.1126/science.aad0501 | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- **上下文归属**: 队列级上下文见 [[tirosh2016_metastatic_melanoma_scrna]]。
- **抗原命名**: `NGFR` = p75NTR（神经生长因子受体），为人类基因符号；小鼠同源为 `Ngfr`。
- **耐药亚群不可合并**: `MET`-high 耐药亚群与 AXL-high 亚群是两个**独立的**耐药程序，不应把全部耐药细胞归入 AXL-high[r1]。
- **未治疗肿瘤中该态已存在**（含 Mel79/80/81）—— 该态非治疗诱导产生，而是治疗前已存在的两极之一，治疗只是使其比例上升[r1]。