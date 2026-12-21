---
id: fetal_pdc_precursor_mixed_origin
type: cell_identity
granularity: cell_type
title: Fetal pDC Precursor (mixed lymphoid/myeloid origin; branches from early myeloid precursor and pre pro-B)
aliases: [pDC precursor, fetal pDC precursor, pDC progenitor, plasmacytoid DC precursor (fetal liver), DC precursor — pDC branch]
cl_id: CL:0000784
parent: dendritic_cell
confused_with: [pdc_lilra4, fetal_dc1_dc2_clec9a_aoah, fetal_b_lineage_continuum_preprob_to_b, fetal_neutrophil_myeloid_progenitor]
core_signature:
  rna:
    pos: [IRF8, TCF4, IL3RA, GZMB]
    neg: [MS4A1, CD3D]
---

# Fetal pDC Precursor (mixed lymphoid/myeloid origin; branches from early myeloid precursor and pre pro-B)

> 胎肝中浆细胞样树突状细胞（pDC）前体：轨迹（PAGA）显示其**同时自早期髓系前体与 pre pro-B 双向分支** → 混合淋巴/髓系起源；且**组织间 pDC 转录组无显著差异**。

## Contexts

### Homo sapiens · Liver (fetal / 6–17 PCW)
- **RNA** (`10x 3' v2 scRNA-seq`): +IRF8[r1], +TCF4[r1], +IL3RA[r1], +GZMB[r1], -MS4A1[r1], -CD3D[r1]
- **Dual origin (trajectory)**: **PAGA 与轨迹分析**把 pDC 前体连到**两条上游分支**——(i) 早期髓系前体（[[fetal_neutrophil_myeloid_progenitor]] 所在中间体系），(ii) **pre pro-B**（[[fetal_b_lineage_continuum_preprob_to_b]]）[r1]
- **Three HSC/MPP intermediates**: 髓系侧自 [[fetal_liver_hsc_mpp_central_node]] 分出三个中间体（(i) 中性粒-髓系前体、(ii) 单核前体、(iii) **DC 前体**）；pDC 前体为 DC 前体分支的延续[r1]
- **DC 分化模块**: DC 端以 `CLEC11A`、`BATF3`、`ID2` 与单核端 `S100A8/A9`、`FCGR1A/FCGR2A`、`S100A12` 相对立[r1]

### Homo sapiens · Skin (fetal / NLT)
- **RNA** (`10x 3' v2 scRNA-seq`): *inherits Liver (fetal)* + **pDC transcriptome not significantly different vs liver**[r1]
- **Present from 7 PCW**: 髓系前体、单核、巨噬、DC1/DC2 与 pDC 在**肝与非淋巴组织自 7 PCW 起即存在**[r1]

### Homo sapiens · Kidney (fetal / NLT)
- **RNA** (`10x 3' v2 scRNA-seq`): *inherits Liver (fetal)* + **pDC transcriptome not significantly different vs liver**[r1]
- **Contrast with macrophages**: 巨噬细胞转录组**高度组织特异**（肝 Kupffer `VCAM1`+`CD68`；皮肤 `F13A1`+`CD163`+`RNASE1`；肾 `CD14`+）→ **pDC 是组织间保守的例外**，不得以巨噬细胞的组织印记逻辑套用于 pDC[r1]

## Distinguishing

- **vs [[pdc_lilra4]]**: 成人 `LILRA4+` pDC 为终末成熟态（`LILRA4/GZMB/TCF4/IL3RA` + 成熟 IFN 产生程序）；本页为**胎肝前体**，`cl_id` 共用 `CL:0000784` 锚点但**不表示等价**；本页的判别轴是**双起源轨迹关系**而非成熟 pDC 表面程序[r1]。
- **vs [[fetal_dc1_dc2_clec9a_aoah]]**: cDC1（`CLEC9A`）与 cDC2（`AOAH`）携带 DC 模块 `CLEC11A/BATF3/ID2` 且组织间有差异；pDC 前体为独立分支，且**组织间无显著差异**[r1]。
- **vs [[fetal_b_lineage_continuum_preprob_to_b]]**: pre pro-B 为 `CD34+ SPINK2+ IGLL1+`；pDC 前体虽**起源学上连到 pre pro-B**，但自身 `-MS4A1/-CD79B` 且不具 B 程序[r1]。
- **vs [[fetal_neutrophil_myeloid_progenitor]]**: 后者为 `CD34+ SPINK2+ AZU1+ PRTN3+ ELANE+ MPO+ LYZ+` 的粒系偏向中间体；pDC 前体为其**平行**分支，不携带粒系颗粒蛋白程序[r1]。

## Annotation Pitfalls

- **「双起源」是轨迹推断，非克隆证据**: 双分支连接由 **PAGA/轨迹**给出（计算推断）；本文未做克隆条形码、过继转移或体外双向分化验证 → 不得写成已证明的**双向潜能**实验结论[r1]。
- **`GZMB` 不是排除项**: pDC 前体 `+GZMB`（pDC 特征性丝氨酸蛋白酶），而同一数据集中 12–14 PCW 的早期 T 簇为 `-GZMB` → `GZMB` 在本语境下**不能**用于判 T 细胞成熟度[r1]。
- **「组织间无差异」是阴性结果**: pDC 转录组跨肝/皮肤/肾**未达显著差异**，等于**未能检出差异**，不等于证明完全同质；样本量（皮肤 n=7、肾 n=3）限制检验效能[r1]。
- **与巨噬细胞的对照易被误读**: 巨噬细胞高度组织特异是**真实**观察，而 pDC 保守亦为观察；两者并置是「DC 与巨噬细胞组织印记程度不同」的论证，不可互相推翻[r1]。
- **pDC 前体 ≠ 全部 DC 前体**: DC 前体还产生 cDC1/cDC2（见 [[fetal_dc1_dc2_clec9a_aoah]]）；勿把「DC precursor」等同于 pDC[r1]。

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **来源**: [[popescu2019_human_fetal_liver_haematopoiesis]]（14 例胎肝 6–17 PCW；比较组织 skin n=7 / kidney n=3 / yolk sac n=3）。
- **谱系挂接**: `parent: dendritic_cell`；`cl_id: CL:0000784`（plasmacytoid dendritic cell）。
- **计算证据**: PAGA + 力导向图（FDG）+ diffusion map；Harmony 跨 4 个孕周区间校正。
- **代表性基因**: `IRF8`, `TCF4`, `IL3RA`, `GZMB`, `CLEC11A`, `BATF3`, `ID2`；对照基因 `S100A8`, `S100A9`, `S100A12`, `FCGR1A`, `FCGR2A`。
- 关联：[[fetal_liver_hsc_mpp_central_node]]、[[fetal_neutrophil_myeloid_progenitor]]、[[fetal_dc1_dc2_clec9a_aoah]]。