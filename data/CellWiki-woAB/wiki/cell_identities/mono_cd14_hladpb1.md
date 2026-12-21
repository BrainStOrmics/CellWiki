---
id: mono_cd14_hladpb1
type: cell_identity
granularity: cell_state
title: HLA-DPB1+ CD14+ Monocyte
aliases: [Mono_c2-CD14-HLA-DPB1, Mono_c2, CD14-HLA-DPB1 monocyte, MHC-IIhi CD14 monocyte]
cl_id: CL:0000576
parent: monocyte
confused_with: [mono_cd14_il1b_cytokine_storm, mono_cd14_vcan, dendritic_cell]
core_signature:
  rna:
    pos: [HLA-DPB1, CD14, IL10, IL16]
    neg: [CCL3, VCAN, CD3E]
  protein:
    pos: [CD14, HLA-DR]
    neg: [CD3]
---

# HLA-DPB1+ CD14+ Monocyte

> 以 MHC-II（`HLA-DPB1`）高表达为定义特征的 CD14+ 单核细胞状态；在 COVID-19 中同为双炎症评分阳性亚型，但富集模式偏向**年长恢复期**患者。

## Contexts

### Homo sapiens · PBMC (COVID-19 / convalescence)
- **RNA** (`scRNA`): hi:HLA-DPB1[r1], +CD14[r1], +IL10[r1], +IL16[r1], -CCL3[r1], -VCAN[r1]
- **Module score** (`Seurat AddModuleScore`): prog:cytokine_score+[r1], prog:inflammatory_score+[r1]（双阳性，p < 0.0001；见 [[covid_cytokine_storm_scores]]）[r1]
- **Δ abundance**: 全病程**广泛分布**（broadly distributed）；恢复期重度患者比例为中等（medium）[r1]
- **Age association**: 恢复期该簇比例随年龄升高（p < 2×10⁻⁵）[r1]

### Homo sapiens · BALF (COVID-19 / severe)
- **RNA** (`scRNA`): *inherits PBMC (COVID-19 / convalescence)* + hi:HLA-DPB1[r1]
- **Module score**: 肺部 5 个双阳性亚型之一（双 score 均 p < 0.0001）[r1]
- **Interaction**: 作为 `IL10` / `IL16` 配体供体指向 [[megakaryocyte]] 侧受体 `KCNA3` / `ADRB2`（重症新获相互作用）[r1]

## Distinguishing

- **vs [[mono_cd14_il1b_cytokine_storm]]**：该状态 `hi:CCL3/hi:TNF/hi:IL1RN`，本状态以 `hi:HLA-DPB1` + `IL10/IL16` 为主，`CCL3` 低[r1]。
- **vs [[mono_cd14_vcan]]**：`Mono_c3` 为 `hi:VCAN`；本状态不依赖 `VCAN`，以 MHC-II 程序区分[r1]。
- **vs [[dendritic_cell]]**：虽同为 MHC-II 高，但本状态保留 `+CD14`、缺 `FLT3` 与 DC 专属门控（`CLEC9A` / `CD1C` / `LILRA4` / `LAMP3`），且不表达 DC 的 `IRF8` 依赖程序[r1]。
- **免疫调节而非纯促炎**：`+IL10` 使本状态同时具备免疫抑制性配体输出，不可仅凭双炎症评分阳性等同为促炎效应细胞[r1]。

## Annotation Pitfalls

- **HLA-II 高 ≠ DC**：单核细胞中 MHC-II 可诱导上调，注释须保留 `CD14/FCN1/S100A8-A9` 系谱门控[r1]。
- **年龄混杂**：该簇比例与年龄强相关（恢复期 p < 2×10⁻⁵），跨严重度比较若年龄失衡会产生假阳性富集；该数据集仅在年龄校正后解读（Mann-Whitney / ANOVA 协变量校正）[r1]。
- **`IL16` 广泛表达的旁分泌陷阱**：`IL16` 在多个免疫簇均有本底表达，配体–受体方向须借 CSOmap 伪空间评分判定，而非单基因表达量[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Cao, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. 10.1016/j.cell.2021.01.053 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **`IL10–IL10RA/RB` 轴**：与 [[mono_cd14_vcan]] 一同构成重症新获的 `IL10` 供体，指向单核/巨噬自身受体，为负反馈/失控并存的双面信号[r1]。
- **与 Mega 的双向轴**：本状态输出 `IL16` → Mega `KCNA3/ADRB2`；Mega 反向输出 `IL1B` → 单核 `IL1R2`[r1]。
- 与 `Mono_c1`/`Mono_c3` 共享 `IL1R2` 自分泌/旁分泌相互作用评分（5.0–8.0）[r1]。
- 同一 `CL:0000576` 下的状态特异性记于本页；`granularity` 记为 `cell_state`（疾病与年龄依赖的状态富集）。