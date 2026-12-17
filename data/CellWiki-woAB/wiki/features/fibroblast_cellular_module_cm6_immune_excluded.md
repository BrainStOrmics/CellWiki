---
id: fibroblast_cellular_module_cm6_immune_excluded
type: feature
feature_kind: spatial_niche
title: "Cellular Module CM6: c04-LRRC15 Myofibroblast + SPP1+ Macrophage Immune-Excluded Niche"
aliases: [CM6, CM6 immune-excluded niche, LRRC15-SPP1 niche, Myofibroblast-SPP1 TAM module]
modalities: [rna, spatial, protein]
key_cells: [mycaf_lrrc15_terminal, spp1_macrophage, fibroblast_stmn1_proliferative, mycaf_sfrp2_intermediate]
---

# Cellular Module CM6: c04-LRRC15 Myofibroblast + SPP1+ Macrophage Immune-Excluded Niche

> 跨组织图谱中通过**细胞–细胞通讯模块化**得到的基质-髓系免疫排除生态位：**[[mycaf_lrrc15_terminal]] (c04-LRRC15) + [[spp1_macrophage]] + [[fibroblast_stmn1_proliferative]] (c17-STMN1) + 肿瘤细胞**。基质重塑、M2 极化、T/B 细胞显著减少、**预后最差**。

## Composition / Mapping

- **成员**：c04-LRRC15 肌纤维母细胞、SPP1+ 巨噬细胞、c17-STMN1 增殖型成纤维细胞、癌细胞[r1]
- **评分方向**：基质重塑（matrix remodeling）+ M2 巨噬细胞程序富集；T 细胞与 B 细胞模块**显著减少** → **immune-excluded**[r1]
- **预后**：CM6 高评分与**最差预后**相关[r1]

### 配体–受体对（NicheNet / CellChat）
| 轴 | 配体（来源） | 受体（靶） |
|---|---|---|
| 胶原–整合素 | **COL1A1** | ITGA5 |
| 纤连蛋白 | **FN1** | SDC2 |
| 金属蛋白酶 | **ADAM12** | ITGB1 / SDC4 |
| 骨桥蛋白 | **SPP1** | ITGAV / ITGB1 |
| 软骨寡聚基质 | **COMP** | CD36 |
| 生长因子 | **CSF1** | CSF3R |
| 吞噬/存活 | **GAS6** | MERTK |
| 迁移/抑制 | **MIF** | CD44 |
| 趋化 | **RARRES2** | CMKLR1 |
| 纤维化核心 | **TGFB1 / TGFB3** | TGFBR1 / TGFBR2 |

## Cross-modal Behavior

- **RNA (`10x scRNA-seq`)**: CM 由跨组织配体–靶基因推断（NicheNet）与模块共变结构定义，无单一 marker[r1]。
- **Spatial (`10x Visium`)**: c04-LRRC15 与 SPP1+ 巨噬细胞**空间最邻近**；CM6 占据肿瘤核心的促纤维增生（desmoplastic）区[r1]。
- **Protein in situ (`mIHC`)**: LRRC15+ 成纤维细胞与 SPP1+ TAM 是**距离最近的一对**，与本模块的通讯预测一致[r1]。
- **正反馈回路**：**巨噬细胞 SPP1 → 成纤维细胞激活 → 胶原分泌 → 进一步巨噬细胞招募/极化**（自放大循环）[r1]。

## Specificity & Pitfalls

- **免疫排除 ≠ 免疫沙漠**：CM6 是「T/B 细胞被排除在基质外」而非整体免疫浸润缺失；判读须结合空间定位而非仅看浸润量[r1]。
- **LRRC15 非 CM6 专属**：[[mycaf_lrrc15_terminal]] 在 c11-HOPX 等中间态也部分共表达 myofibroblast 基因；LRRC15+ 门控须与 `FAP/COL10A1/ADAM12` 组合[r1]。
- **SPP1 巨噬细胞来源多样**：SPP1 亦由成纤维细胞与其他髓系分泌；「SPP1 由巨噬细胞提供」来自 NicheNet 配体–靶推断与其配比统计，非谱系特异敲除验证[r1]。
- **LR 对为计算预测**：所有配体–受体对（除 mIHC 邻近性支持外）未做阻断实验；`SPP1–ITGAV/ITGB1` 的因果性应视为高置信假说[r1]。
- **CM6 与 CM7 的体素共现**：CM6（免疫排除-基质型）与 [[fibroblast_cellular_module_cm7_immunosuppressive]]（免疫排除-髓系抑制型）可在同一肿瘤内共现，模块分数**不可相加**为单一「免疫排除评分」[r1]。
- **模块定义依赖 K 值**：细胞模块划分为算法（共变聚类）产物，K 的选择影响成员边界[r1]。

## Notes

- **上游谱系**：c04-LRRC15 的终末化有双前体流（祖细胞 + 周细胞），见 [[myofibroblast_terminal_differentiation_convergence]]。
- **临床关联**：CM6 与 c04-LRRC15 签名在**免疫治疗无应答者**中富集，且单签名泛癌 HR 1.46；见 [[progenitor_vs_myofibroblast_proportion_prognosis]]。
- **配对生态位**：抗肿瘤的对照模块为 [[fibroblast_cellular_module_cm1_antitumor]]（血管周、progF 主导、预后良好）。
- 语境页：[[cross_tissue_human_fibroblast_atlas_gao2024]]。

## References

- [r1] Gao, Y., et al. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8