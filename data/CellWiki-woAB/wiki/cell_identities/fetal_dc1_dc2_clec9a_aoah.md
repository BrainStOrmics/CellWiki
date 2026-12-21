---
id: fetal_dc1_dc2_clec9a_aoah
type: cell_identity
granularity: cell_type
title: Fetal Liver DC1 (CLEC9A+) and DC2 (AOAH+) (DC module CLEC11A/BATF3/ID2; sterile-environment tolerance)
aliases: [fetal DC1, fetal DC2, fetal liver cDC1, fetal liver cDC2, CLEC9A+ DC, AOAH+ DC, fetal dendritic cell (cDC)]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [cdc2_cxcr4_steady_state, pdc_lilra4, fetal_pdc_precursor_mixed_origin, fetal_neutrophil_myeloid_progenitor]
core_signature:
  rna:
    pos: [CLEC9A, AOAH, CLEC11A, BATF3, ID2]
    neg: [CD3D, MS4A1]
---

# Fetal Liver DC1 (CLEC9A+) and DC2 (AOAH+) (DC module CLEC11A/BATF3/ID2; sterile-environment tolerance)

> 胎肝经典树突状细胞的两个分支：**DC1 = `CLEC9A+`**（交叉呈递型）、**DC2 = `AOAH+`**（胎肝特征）；共享 DC 分化模块 `CLEC11A / BATF3 / ID2`，自 **7 PCW** 起在肝与非淋巴组织出现。在**无菌的胎儿环境**中的活化/程序被解释为**耐受（tolergenic/tolerogenic）**角色。

## Contexts

### Homo sapiens · Liver (fetal / 6–17 PCW)
- **RNA** (`10x 3' v2 scRNA-seq`): +CLEC9A[r1], +AOAH[r1], +CLEC11A[r1], +BATF3[r1], +ID2[r1], -CD3D[r1], -MS4A1[r1]
- **DC vs monocyte module**: DC 端 `CLEC11A`, `BATF3`, `ID2`；单核端 `S100A8/A9`, `FCGR1A/FCGR2A`, `S100A12` —— 两套程序互斥[r1]
- **DC precursor**: DC1/DC2 属自 [[fetal_liver_hsc_mpp_central_node]] 分出的**三个髓系中间体之一（DC 前体）**的下游；pDC 前体为其平行分支（[[fetal_pdc_precursor_mixed_origin]]）[r1]
- **Liver-specific DC2 marker**: **肝 DC2 = `AOAH`**（与肾 DC2 `CLEC10A`、皮肤 DC2 `CD1C/S100B/FCER1A/CD83` 相对；所有比较 p<0.0001）[r1]

### Homo sapiens · Skin (fetal / non-lymphoid tissue, NLT)
- **RNA** (`10x 3' v2 scRNA-seq`): *inherits Liver (fetal)* + +S100A4[r1]（**皮肤 DC1** 特异）; DC2 端 +CD1C[r1], +S100B[r1], +FCER1A[r1], +CD83[r1]
- **Tissue delta**: NLT 的 DC 转录组**具组织特异性**（p<0.0001），与巨噬细胞的强组织印记一致，而与 **pDC 的组织保守**相反[r1]

### Homo sapiens · Kidney (fetal / non-lymphoid tissue, NLT)
- **RNA** (`10x 3' v2 scRNA-seq`): *inherits Liver (fetal)* + +CLEC10A[r1]（**肾 DC2** 特异）[r1]

### Homo sapiens · Liver (fetal / sterile environment)
- **Functional reading**: 在**无菌的胎儿环境**中观察到 DC 活化，被解释为**tolerogenic priming（耐受性启动）**，而非病原驱动活化[r1]

## Distinguishing

- **vs [[fetal_pdc_precursor_mixed_origin]]**: pDC 前体为**混合淋巴/髓系起源**（连到早期髓系前体 + pre pro-B），且组织间转录组**无显著差异**；cDC1/cDC2 为 `CLEC9A`/`AOAH` 定义、组织间**有**显著差异[r1]。
- **vs [[cdc2_cxcr4_steady_state]]**: 成人稳态 cDC2 以 `HLA-DQB1hi CXCR4+` 与 `CD1C/FCER1A` 定义；胎肝 DC2 的判别轴为 **`AOAH`**、不携带成人 cDC2 的成熟/迁移程序[r1]。
- **vs [[pdc_lilra4]]**: pDC 为 `LILRA4/GZMB/TCF4/IL3RA` 的浆细胞样程序；本页为 `CLEC9A`(DC1)/`AOAH`(DC2) 的经典 DC 分支[r1]。
- **vs [[fetal_neutrophil_myeloid_progenitor]]**: 粒系偏向中间体为 `CD34+ SPINK2+ AZU1+ PRTN3+ ELANE+ MPO+ LYZ+`；本页 `CLEC11A/BATF3/ID2` 程序且无颗粒蛋白层[r1]。

## Annotation Pitfalls

- **DC1/DC2 与巨噬细胞共分群的陷阱**: 本数据集单细胞/双体比例显著不同（p=0.0194），巨噬细胞与红系易成双体 → DC/巨噬细胞共表达需先用 doublet 检测排除，不可把 `CD68` 阳性一并判为巨噬[r1]。
- **`AOAH` 是「肝 DC2 相对高」而非绝对肝特异**: 组织差异为**相对富集**（p<0.0001），不得写成「`AOAH` 在肾/皮肤 DC2 中不存在」[r1]。
- **「耐受」是功能解释，非功能实验**: 「tolerogenic priming」为作者基于**无菌环境 + 活化程序**的**推断**；本文未做 DC 的 T 细胞激活/抑制共培养或抗原特异耐受实验[r1]。
- **DC2 命名不可跨组织搬用**: 皮肤 DC2 以 `CD1C/S100B/FCER1A/CD83` 组合定义，肝 DC2 以 `AOAH`，肾 DC2 以 `CLEC10A` → 任一单基因不得作泛 DC2 门控[r1]。
- **DC2 与 cDC2/DC3 的本体粒度**: 胎肝的「DC2」按论文的 cluster 命名，不等同于成人 `CD1C+` cDC2 或 `C1QC+` DC3（[[cdc2_c1qa_dc3]]）；跨数据集比较须先做 marker 对齐[r1]。
- **pDC 前体的双起源与 DC1/DC2 无关**: 不要把「pDC 有双起源」推广到 cDC1/cDC2[r1]。

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **来源**: [[popescu2019_human_fetal_liver_haematopoiesis]]（14 例胎肝 6–17 PCW，10x 3' v2；比较组织 skin n=7 / kidney n=3 / yolk sac n=3）。
- **谱系挂接**: `parent: dendritic_cell`；`cl_id: CL:0000990`（conventional dendritic cell 锚点）。
- **空间验证**: 见 [[hyperion_imaging_mass_cytometry_fetal_liver]]（8 与 15 PCW；`CD1c+` DC 的蛋白层原位确认）。
- **代表性基因**: `CLEC9A`, `AOAH`, `CLEC10A`, `CD1C`, `S100B`, `FCER1A`, `CD83`, `S100A4`, `CLEC11A`, `BATF3`, `ID2`。
- 关联：[[fetal_pdc_precursor_mixed_origin]]、[[fetal_neutrophil_myeloid_progenitor]]、[[fetal_liver_hsc_mpp_central_node]]。