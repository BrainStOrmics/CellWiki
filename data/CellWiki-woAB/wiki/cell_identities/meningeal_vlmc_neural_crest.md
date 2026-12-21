---
id: meningeal_vlmc_neural_crest
type: cell_identity
granularity: cell_type
title: Meningeal VLMC / Brain Fibroblast-Like Lineage (cranial neural crest-derived; pia and arachnoid, E8-E16)
aliases: [Meningeal VLMC, Brain fibroblast-like cell, BLB, Meningeal fibroblast, Pia-arachnoid cell, Meningeal neural-crest lineage]
cl_id: CL:0000057
parent: vlmc_meningeal_fibroblast
confused_with: [vlmc_meningeal_fibroblast, brain_fibroblast_like_ecm_collagen, brain_fibroblast_like_transport_slc38a2, pericyte, endothelial_cell]
core_signature:
  rna:
    pos: [Col1a1, Dcn, Lum, Pdgfra]
    neg: [Sox10, Pecam1, Rgs5, Aqp4]
---

# Meningeal VLMC / Brain Fibroblast-Like Lineage

> **颅神经嵴（cranial neural crest）来源**的脑膜成纤维谱系：E8–E10 出现、E10–E16 分化，最终形成**两层脑膜（pia 与 arachnoid）**。对应成人 VLMC / brain fibroblast-like 家族的胚胎发育来源。

## Contexts

### Mus musculus · Brain (meninges, embryonic, E8–E16)
- **RNA** (`10x Chromium 3' scRNA-seq`, E7–E18): +Col1a1[r1], +Dcn[r1], +Lum[r1], +Pdgfra[r1], -Sox10[r1], -Pecam1[r1], -Rgs5[r1], -Aqp4[r1]
- **起源与时序**：**E8–E10** 出现（神经嵴来源），**E10–E16** 分化，形成 **pia 与 arachnoid 两层脑膜**[r1]
- **伪谱系定位**：以早期 neuroepithelium 为根的 **RNN geodesic tree** 重建出 **pia/arachnoid 自颅神经嵴下降** 的路径[r1]
- **非神经上皮「孤岛」**：在 tSNE 嵌入中，脑膜/成纤维与 microglia、红细胞（原始 vs 定型红系为两个独立孤岛）、血管细胞同属**disconnected non-neuroepithelial islets** —— 非神经谱系，**不应**并入 neuroepithelial 流形[r1]
- **红细胞技术陷阱**：红细胞呈极端 UMI-per-gene 偏斜（UMI 极高、基因数极低）[r1]，跨簇比较须先剔除
- **Spatial** (`HybISS` 119-gene in situ, E10.5): 空间锚定见 [[hybiss_in_situ_sequencing]][r1]

## Distinguishing

- **vs [[vlmc_meningeal_fibroblast]]**（成人/Zeisel 2018 家族，P12–30）：同一成年家族的**胚胎发育起源页**；本页锚定 **E8–E16** 的时间窗与**颅神经嵴**来源。成人侧 `VLMC1`(`Il33+`)/`VLMC2`(`Ptgds+`)/`ABC`(`Abcg2+ Abcb1b+ Slc47a1+`, `-Lum`)/`ENMFB` 亚型不在本文的胚胎命名范围内[r1]。
- **vs [[brain_fibroblast_like_ecm_collagen]] / [[brain_fibroblast_like_transport_slc38a2]]**：这两个亚型来自成体脑区的 fibroblast-like 分型（ECM 型 Col4a1/Col4a2/Col15a1 vs 转运型 Slc38a2/Camk2a/Atp1b1），是**成年区域分型轴**；不可把胚胎脑膜的两层（pia/arachnoid）结构轴与之互套[r1]。
- **vs [[pericyte]]**：`-Rgs5`、`-Pdgfrb`-high 壁细胞特征；脑膜为 `Pdgfra+` 基质细胞[r1]。
- **vs [[endothelial_cell]]**：`-Pecam1`（虽然同属非神经上皮孤岛，且血管细胞在 GBM 对比中另有胚胎型证据 — 见 [[aneuploid_embryonic_euploid_adult_tumor_reference_mapping]]）[r1]。
- **vs 神经嵴其他衍生物**：脑膜虽为神经嵴来源，但 **`-Sox10`**（胶质/黑色素谱系程序已关闭）；不要仅凭「神经嵴来源」把它并入 Schwann/胶质谱系[r1]。

## Annotation Pitfalls

- **「神经嵴来源」需限定时相**：E8–E10 的起源与 E10–E16 的分化为**时间轴陈述**，不是逐细胞谱系追踪；RNN geodesic 重建为转录邻近的**有向推断**，非遗传标记实验[r1]。
- **非神经上皮孤岛不可与 neuroepithelial 流形合并**：microglia、红细胞、血管/脑膜细胞在 tSNE 中与神经上皮断开，是**技术性分离（disconnected islets）**而非生物学断亲；作者建议按 islet 分区处理[r1]。
- **红细胞是 QC 干扰源**：极低基因数 + 极高 UMI 的细胞必须识别为红细胞并在比例分析中剔除；原图亦**移除了血污染簇**[r1]。
- **`Lum` 不是通用门控**：在成年图谱中 `ABC`（arachnoid barrier cell）为 `Lum` 阴性（见 [[vlmc_meningeal_fibroblast]]）；用 `Lum+` 门控脑膜细胞会漏掉屏障亚群。本文的胚胎脑膜簇未按 `Lum` 极性逐簇拆解，跨发育期套用 `Lum` 门控前须先核对来源图谱[r1]。
- **伪谱系的根不是谱系树根**：RNN tree 以**早期 neuroepithelium** 为统一根只是为了图结构统一；脑膜起源为颅神经嵴，**不可**因此写成 neuroepithelial 来源[r1]。
- **自动注释下限**：Cytograph trinarization 规则驱动注释（每簇 2–3 marker 的 +/-），无人工亚聚类[r1]。

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- 主图谱页：[[mouse_embryonic_brain_development_lamanno2021]]；`parent = vlmc_meningeal_fibroblast`（成年家族）。
- **本体借用**：`cl_id = CL:0000057`（fibroblast）；`parent` 指向成年 VLMC 家族页，表示**同一家族的发育起源**，不表示与成人各亚型（`VLMC1/2`, `ABC`, `ENMFB`）分子等价。
- **待决冲突**：本文的「颅神经嵴来源脑膜」与部分文献的「中胚层/神经嵴混合来源」不一致；已在 `contradictions.md` 登记（见 [[meningeal_vlmc_neural_crest]] 条目）。
- 待补：pia vs arachnoid 各自的分子判别 marker（本文只给「两层成型」的结构层级陈述，未逐一列举判别基因）。