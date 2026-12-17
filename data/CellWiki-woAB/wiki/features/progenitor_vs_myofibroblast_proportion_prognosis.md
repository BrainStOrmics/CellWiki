---
id: progenitor_vs_myofibroblast_proportion_prognosis
type: feature
feature_kind: program
title: "Progenitor-Fibre vs Myofibroblast-Rich Tumor State Ratio as Prognostic Axis"
aliases: [progF/myoF ratio, progF-hi myoF-lo, Progenitor-to-myofibroblast ratio, Fibroblast state ratio prognosis]
modalities: [rna]
key_cells: [fibroblast_pi16_progenitor, fibroblast_col15a1_progenitor, mycaf_lrrc15_terminal, icaf_mmp1_inflammatory_myof]
---

# Progenitor-Fibre vs Myofibroblast-Rich Tumor State Ratio as Prognostic Axis

> 肿瘤内**成纤维细胞状态构成比**（`progF` = c05-PI16 + c03-COL15A1 祖细胞；`myoF` = c04-LRRC15 等肌纤维母细胞）是独立于细胞总量的预后轴：**myoF-hi / progF-lo 显著更差**；泛癌 **HR 0.74 (0.62–0.88, p<0.001)** 指向 progF-hi/myoF-lo 的保护方向。

## Composition / Mapping

- **progF 定义**：[[fibroblast_pi16_progenitor]] (c05-PI16) + [[fibroblast_col15a1_progenitor]] (c03-COL15A1) 特征签名[r1]
- **myoF 定义**：[[mycaf_lrrc15_terminal]] (c04-LRRC15) 及 myofibroblast-like 组（c16/c09/c11/c19）[r1]
- **单签名轴**：c04-LRRC15 签名单独使用即达 **泛癌 HR 1.46 (1.25–1.71, p<0.0001)**；瘤种内 **MESO 3.0, KIRC 1.8, LUSC 1.5, BRCA/HNSC/LUAD 1.5**[r1]

### 瘤种分层（myoF-hi/progF-lo vs 反向）
| 瘤种 | p |
|---|---|
| BRCA | 0.0083 |
| KIRC | 0.026 |
| LIHC | 0.0164 |
| LUAD | 0.046 |

- **泛癌（progF-hi / myoF-lo）**: **HR 0.74 (0.62–0.88), p<0.001**[r1]

## Cross-modal Behavior

- **RNA (`10x scRNA-seq` 反卷积 + `TCGA` bulk)**：签名分数由单细胞簇签名投影到 TCGA 大块转录组后做 Cox 比例风险检验[r1]。
- **免疫治疗响应**：**c04-LRRC15 与 c19-MMP1 两个签名均在免疫治疗无应答者（non-responder）中富集**[r1]。
- **空间对应**：myoF-hi 肿瘤对应的空间表型为免疫排除（CM6 / CM7 生态位，见 [[fibroblast_cellular_module_cm6_immune_excluded]]、[[fibroblast_cellular_module_cm7_immunosuppressive]]）；progF-hi 对应血管周抗肿瘤 CM1（[[fibroblast_cellular_module_cm1_antitumor]]）[r1]。

## Specificity & Pitfalls

- **LIHC 方向反转**：c04-LRRC15 签名在 **LIHC 中呈保护方向（HR 0.6）**，与泛癌方向相反；不得把 pan-cancer HR 直接套用到单癌种[r1]。
- **比例 ≠ 绝对丰度**：本轴是**组成比**信号，非细胞总数信号；总成纤维细胞含量高的肿瘤未必 myoF-hi[r1]。
- **TCGA 临床注释不全**：Cox 模型缺少完整临床协变量（分期、治疗史等），**未充分校正**混杂，HR 应视为关联而非因果[r1]。
- **签名投影的批次风险**：单细胞→bulk 投影对平台与基因覆盖敏感；不同瘤种 TCGA 平台（RNA-seq vs 芯片）间绝对分数不可横比[r1]。
- **与既有 TME 程序可能共存**：本轴与 [[tme_program_tumor_enriched_nmf4]] 类「肿瘤富集程序」在方向上一致，但为**独立构建**（成纤维细胞状态比 vs 全细胞 NMF 载荷），不构成相互验证[r1]。
- **不能门控单细胞**：比值是样本级统计量，禁止用于单细胞级别的分群判定[r1]。

## Notes

- **临床解读**：myoF（终末 LRRC15+）扩张伴 progF（PI16+/COL15A1+）耗竭，是「基质已重塑、免疫已被排除」的替代指标；与 [[fibroblast_activation_score_gradient]] 的激活评分单调递增方向一致。
- **生物学机制候选**：myoF-hi 时相由 SPP1–myofibroblast 正反馈放大（详见 [[fibroblast_cellular_module_cm6_immune_excluded]]）；progF-hi 时相由 `CCL5–ACKR4` 招募 CD8 记忆 T 支撑。
- **机制归因未定**：本轴为观察性预后关联，**无干预实验**证明提高 progF/myoF 比可改善生存[r1]。
- 语境页：[[cross_tissue_human_fibroblast_atlas_gao2024]]；谱系来源见 [[myofibroblast_terminal_differentiation_convergence]]。

## References

- [r1] Gao, Y., et al. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8