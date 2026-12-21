---
id: alveolar_fibroblast_spint2_gpc3
type: cell_identity
granularity: cell_type
title: Alveolar Fibroblast (SPINT2+ FGFR4+ GPC3+; SCN7A+ GRIA1+; complement + immune recruitment)
aliases: [Alveolar fibroblast, AFib, SPINT2+ FGFR4+ GPC3+ fibroblast, Human alveolar fibroblast, 肺泡成纤维细胞]
cl_id: CL:0000057
parent: fibroblast
confused_with: [adventitial_fibroblast_serpinf1_sfrp2, lipofibroblast_human_lung, myofibroblast_alveolar_duct_human, fibromyocyte_human]
core_signature:
  rna:
    pos: [SPINT2, FGFR4, GPC3, SCN7A, GRIA1, IL1RL1, C3]
    neg: [SERPINF1, PI16, MYH11, EPCAM, PTPRC, PECAM1]
---

# Alveolar Fibroblast (SPINT2+ FGFR4+ GPC3+)

> 肺泡区室**基质**主群（Travaglini 2020 基质 9 型之一）。核心门控：`SPINT2+ FGFR4+ GPC3+`（定位肺泡）+ `SCN7A+ GRIA1+`（兴奋性/谷氨酸能节目）+ 补体与免疫招募节目（`IL1RL1`、`IL32`、`CXCL2`、MHC-II；`C2/C3/C7/CFI/CFD/CFH/CFB`）。**在小鼠中无对应类型**（缺失的是人特有节目元素，而非整个"成纤维"泛类）[r1]。

## Contexts

### Homo sapiens · Lung (normal, alveolar parenchyma)
- **RNA** (`10x Chromium 3' scRNA-seq`, 3 donors, lobectomy normal lung): +SPINT2[r1], +FGFR4[r1], +GPC3[r1], +SCN7A[r1], +GRIA1[r1], +IL1RL1[r1], +IL32[r1], +CXCL2[r1]；MHC-II 类基因（`HLA-DRA`/`HLA-DRB1` 等）阳性[r1]；补体：+C2[r1], +C3[r1], +C7[r1], +CFI[r1], +CFD[r1], +CFH[r1], +CFB[r1]
- **RNA** (`Smart-seq2` 全长板式): 与 10x 簇互证（同 3 供体、同区室分选）[r1]
- **Spatial** (`multiplexed smFISH`): 定位于**肺泡间隔**；≥2 名与测序不同供体、≥10 视野定量[r1]
- **谱系排除（RNA）**: `-EPCAM`（上皮）、`-PTPRC`（CD45）、`-PECAM1`（CD31）——基质分选为 `EPCAM− CD31− CD45−` 三阴[r1]
- **区室注释**: 属 9 个基质类型之一（9 endothelial / 9 stromal / 15 epithelial / 25 immune = 58 populations）[r1]

### Homo sapiens · Lung (normal)  <!-- 与其他基质型的边界 -->
- **邻居关系**: 与 [[lipofibroblast_human_lung]]（`PLIN2+ APOE+`）共同占据肺泡间质；与 [[myofibroblast_alveolar_duct_human]]（`ACTA2+ ASPN+ FGF18+ WIF1+`）在**肺泡管**界面上相邻；[[adventitial_fibroblast_serpinf1_sfrp2]]（`SERPINF1+ SFRP2+ PI16+`）则围绕血管与邻近气道[r1]
- **收缩型排除**: 不表达 `MYH11/CNN1/TAGLN` 收缩节目 → 与 [[fibromyocyte_human]] 分属两型[r1]

### Mus musculus · Lung (normal)  <!-- 缺失对照 -->
- **RNA** (`cross-species comparison`): **小鼠缺 58 型中的 17 型（29%）**，其中 12/14 新类型（86%）在鼠中无对应；本型的 `SPINT2/GPC3` 肺泡成纤维转录组无鼠对应簇 → 见 [[human_lung_types_mouse_evolution_divergence]] [r1]

## Distinguishing

- **vs [[adventitial_fibroblast_serpinf1_sfrp2]]**: 后者 `SERPINF1+ SFRP2+ PI16+`、包绕**血管与邻近气道**；本型 `SPINT2+ FGFR4+ GPC3+` 且 smFISH 定位于**肺泡**[r1]。
- **vs [[lipofibroblast_human_lung]]**: 后者以 `PLIN2+ APOE+` 脂质处理节目为特征，且被判定为**人特异**基质型；本型不以此节目为门控[r1]。
- **vs [[myofibroblast_alveolar_duct_human]]**: 后者 `ACTA2+ ASPN+ FGF18+ WIF1+`、定位于**肺泡管**；本型为肺泡间质、以 `SPINT2/GPC3` 门控[r1]。
- **vs [[fibromyocyte_human]]**: 后者 `ACTA2+ MYH11+ CNN1+ TAGLN+` 高度收缩、偏向近端并与气道平滑肌混杂；本型不含收缩机器[r1]。
- **vs 内皮/上皮**: 常规三重排除 `-EPCAM -PTPRC -PECAM1`；`GPC3` 为膜表面蛋白、可作分选候选但**非唯一**[r1]。

## Annotation Pitfalls

- **"成纤维"不是身份**：本型是**肺泡间质**亚型，不得与 [[fibroblast]] 泛类或与其他组织成纤维页混用 `SPINT2/GPC3` 门控。
- **`SCN7A`/`GRIA1` 不是"神经元"证据**：作者把它读作肺泡成纤维的**兴奋性/谷氨酸能样节目**（excitable/glutamatergic signature），是**转录层节目**而非电生理或神经来源身份；`SCN7A` 亦见于其他组织的基质/上皮，不可作神经门控[r1]。
- **补体节目归属**：`C2/C3/C7/CFI/CFD/CFH/CFB` 属本型**自身**表达，不是巨噬细胞污染；但该节目是否构成补体功能贡献需蛋白层验证。
- **MHC-II 阳性 ≠ 抗原呈递细胞**：基质 MHC-II 节目在肺泡成纤维中记录为**免疫招募/互作**的一部分，不能据此归入 [[dendritic_cell]] 或 [[macrophage]][r1]。
- **阴性门控的 assay 依赖**：常规 `10x 3'` 上 `GPC3`/`FGFR4` 可 dropout，注释宜用 `SPINT2`+ 定位（肺泡）而非单一基因；Smart-seq2 更深、可作为 10x 阴性结果的仲裁[r1]。
- **无批次校正**：本文**故意不做 batch correction**，故跨供体比较只能走「同一供体内」比较；本型的丰度陈述不跨供体合并[r1]。
- **`cl_id` 借用**：`CL:0000057`（fibroblast）是**宽带锚点**，非本型特异本体；本型在小鼠无对应，本体层级仅作借用。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- 主图谱 context：[[human_lung_cell_atlas_travaglini2020]]；跨物种节目对照：[[human_lung_types_mouse_evolution_divergence]]。
- **设计要点**：3 名供体、分选区室为 `EPCAM+`（上皮）/ `CD31+ CD45+`（内皮+免疫）/ `EPCAM− CD31− CD45−`（基质）；含 2 例配对**外周血**作为血液 vs 组织仲裁，另有 21 类 bulk RNA-seq + ~5,000 血细胞 scRNA 参考[r1]。
- **人特有**：本型的缺失方向被计入「17/58 人型缺席于小鼠」清单；但**"缺席"按转录组可比性判定**，不等价于小鼠无该解剖位点的成纤维细胞[r1]。
- 待补：`IL1RL1`（ST2）/`IL32`/`CXCL2` 的蛋白层定量与功能扰动；`SCN7A`/`GRIA1` 的膜电位是否具电生理意义。