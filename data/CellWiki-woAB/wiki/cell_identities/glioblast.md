---
id: glioblast
type: cell_identity
granularity: cell_type
title: Glioblast (glial-committed progenitor; Tnc+ Egfr+ Olig1+ Olig2+ Aqp4+ Stat3+, ~6,000 genes enriched vs radial glia)
aliases: [Glioblast, Glioblasts, Glial progenitor, Glial-committed progenitor]
cl_id: CL:0002086
parent: radial_glia_neurogenic
confused_with: [radial_glia_neurogenic, pre_opc_early_gliogenic, astrocyte, opc_oligodendrocyte_precursor]
core_signature:
  rna:
    pos: [Tnc, Egfr, Olig1, Olig2, Aqp4, Stat3]
    neg: [Neurog2, Dlx2, Nhlh1]
---

# Glioblast

> 胶质命运已定（glial-committed）的胚胎脑前体，占据 E12–E16 的神经发生→胶质发生切换窗口。核心门控：`Tnc+ Egfr+ Olig1+ Olig2+ Aqp4+ Stat3+`，同时携带**谷氨酸与 GABA 受体基因**。

## Contexts

### Mus musculus · Brain (embryonic, E12–E16)
- **RNA** (`10x Chromium 3' scRNA-seq`, 96 samples / 292,495 cells / 942 clusters): +Tnc[r1], +Egfr[r1], +Olig1[r1], +Olig2[r1], +Aqp4[r1], +Stat3[r1], -Neurog2[r1], -Dlx2[r1], -Nhlh1[r1]
- **神经递质受体**：胶质母细胞同时富集**谷氨酸受体与 GABA 受体基因**[r1] — 胚胎期胶质已具备受体表达（可能用于接收发育中的神经活动信号），不可据此判为神经元污染[r1]
- **与 [[radial_glia_neurogenic]] 的分岔是胚胎脑最大的一次转变**：glioblast vs neurogenic radial glia 对比中约 **6,000 个基因**差异表达[r1]（见 [[glioblast_radial_glia_transition_program]]）
- **区域偏向**：**端脑偏向的 glioblast** 支持**星形胶质谱系**；**非端脑 glioblast / OPC** 呈前脑–中脑–后脑**混合来源**[r1]
- **下续状态**：最早的胶质发生态为 **Pre-OPC**（E12–E13，`Egfr+ Dll1/Dll3/Dll4+ Olig1/2+ Crlf1+`）→ [[pre_opc_early_gliogenic]][r1]
- **星形胶质细胞**于 ~E15 首次出现：`Gfap+ Agt+ Aqp4+`[r1]（见 [[astrocyte]]）
- **区域身份的不对称**：神经发生期 radial glia **保留**区域特异的离散簇，而 OPC/少突谱系一旦 committed 即**丢失**区域身份；但以 glioblast/OPC 训练的 TF 区域分类器仍能回收低水平 region-defining 基因，说明区域身份是**衰减而非被抹除**[r1]
- **Spatial** (`HybISS` 119-gene in situ, E10.5): 组织原位验证（见 [[hybiss_in_situ_sequencing]]）[r1]

### Homo sapiens · Brain (glioblastoma — reference mapping)
- **Reference-mapping**（5 GBM + 1 anaplastic astrocytoma vs 942 developmental + 265 adolescent clusters）：**非整倍体增殖性肿瘤前体**回投到**胚胎**类型（radial glia、neuroblast），**非整倍体分化肿瘤细胞**回投到**成人星形胶质**（表型上仍接近胚胎前体）[r1]
- 详见 [[aneuploid_embryonic_euploid_adult_tumor_reference_mapping]]

## Distinguishing

- **vs [[radial_glia_neurogenic]]**：radial glia 为 `Neurog2+ Dlx2+`、富集 600+ 细胞周期基因中的 ~89%，且**保留**区域特异的离散簇；glioblast 为 `Tnc+ Egfr+ Olig1+ Olig2+ Aqp4+ Stat3+`，丢失神经发生程序[r1]。这是胚胎脑最大的一次转录转变（~6,000 基因）[r1]。
- **vs [[pre_opc_early_gliogenic]]**：Pre-OPC 是最早的胶质发生态（E12–E13），以 `Dll1/Dll3/Dll4`（Notch 配体）+ 高 `Olig1/Olig2` + `Crlf1`（可溶性 Cntfr 通路）判别，紧邻 OPC；glioblast 是更上游的胶质已定前体，不含该 Notch-配体/Crlf1 组合[r1]。
- **vs [[astrocyte]]**：星形胶质 ~E15 起才出现并表达 `Gfap/Agt/Aqp4`；glioblast 以 `Tnc/Egfr/Stat3` + `Olig1/Olig2` 共表达区别于成熟星形胶质[r1]。
- **vs [[oligodendrocyte]] / OPC**：glioblast 仍保留双能（astrocyte 与 oligodendrocyte）特征（`Tnc/Egfr` + `Olig1/Olig2` 并存）；OPC 一旦 committed 区域身份即衰减[r1]。

## Annotation Pitfalls

- **受体基因不是污染信号**：glioblast 携带谷氨酸/GABA 受体基因是**胶质细胞的真实特征**[r1]；不可因为检出 `Grin*/Gabr*` 类转录本就把胶质簇判为神经元双胞（注：原图注释用 Cytograph trinarization 规则做自动注释[r1]）。
- **`Olig1/Olig2` 阳性 ≠ OPC**：glioblast 同时阳性 `Tnc/Egfr/Aqp4/Stat3`，是**胶质已定前体**而非已 committed 的 OPC[r1]。
- **区域身份读取须带谱系语境**：`Neurog2/Dlx2` 等神经发生 TF 的缺失是**转变**而非 dropout；反向地，OPC 侧 region-defining 基因的低信号应读作**衰减**，不得据此把 OPC 判为无区域来源[r1]。
- **RNA 含量随发育龄下降**：除最成熟神经元簇外，每细胞 RNA 含量随年龄下降；且**分裂后（postmitotic）细胞未剪接 RNA 比例升高**[r1] — 跨 E7–E18 比较 glioblast 丰度/深度时必须先按年龄校正。
- **自动注释的下限**：本图谱注释为**规则驱动**（Cytograph trinarization，每个簇 2–3 个 marker 的 +/- 定义），无人工亚聚类；`glioblast` 作为概括性 `cell_type` 不应被当作单一精细簇[r1]。

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- 主图谱页：[[mouse_embryonic_brain_development_lamanno2021]]；谱系上游：[[radial_glia_neurogenic]]。
- **本体借用**：`cl_id = CL:0002086`（glioblast）；`parent = radial_glia_neurogenic` 为发育层级借用，不表示分子等价。
- **两种区域偏向必须并行记录**：端脑偏向 glioblast → 星形胶质谱系；非端脑 glioblast / OPC → 前脑/中脑/后脑混合来源[r1]。因此「端脑 glioblast」不可作为所有 glioblast 的代表。
- **与成人图谱的接口**：成人星形胶质（[[astrocyte]]，Zeisel 2018）的 7 个区域型与胚胎 glioblast 的区域偏向属**不同层级**的分区轴，禁止直接对齐。
- 待补：glioblast 的 `Tnc/Egfr` 蛋白层面验证；单细胞层面的区域分类器重算（当前为 TF-based classifier 的定性陈述）。