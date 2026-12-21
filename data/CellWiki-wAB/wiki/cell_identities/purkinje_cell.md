---
id: purkinje_cell
type: cell_identity
granularity: cell_type
title: Cerebellar Purkinje Cell
aliases: [Purkinje neuron, Purkinje cell, Cerebellar Purkinje neuron, CBINH1, Cerebellar inhibitory interneuron CBINH1]
cl_id: CL:0000121
parent: neuron
confused_with: [neuroblast_postnatal, csf_contacting_neuron, sensory_neuron_drg]
core_signature:
  rna:
    pos: [Pcp2, Calb1, Itpr1, Grid2, Cbln1, Gad1, Slc1a6]
    neg: [Slc17a7, Slc17a6, Gfap, Sox10]
  protein:
    pos: [CALBINDIN]
    neg: [NEUN-low, GFAP]
  chromatin:
    motifs: [PCP2, ASCL1]
---

# Cerebellar Purkinje Cell

> 小脑皮质的 GABA 能投射神经元，小脑特异转录组中最难捕获的群体之一。Zeisel 2018 的小脑（cerebellum）共 **6 型**：Purkinje、颗粒细胞（granule）、颗粒层中间神经元、分子层中间神经元 **CBINH1**，以及颗粒神经元前体（granular neuroblasts）等。

## Contexts

### Mus musculus · Cerebellum (normal / P12–30)
- **RNA** (`10x Chromium scRNA-seq`, Zeisel 2018)[r1]
  - **Purkinje 型**：+Pcp2[r1], +Calb1[r1], +Itpr1[r1], +Grid2[r1], +Cbln1[r1], +Gad1[r1], -Slc17a7[r1]（GABA 能、`Slc1a6` 高、无谷氨酸能身份）[r1]
  - **颗粒细胞（granule）型**：+Gabra6[r1], +Cerebellin[r1], +Slc17a6(VGLUT2)[r1]（本区兴奋性递质为 VGLUT2 而非 VGLUT1）[r1]
  - **颗粒层中间神经元型**：GABA 能 +Gad1[r1], +Gad2[r1]
  - **分子层中间神经元 CBINH1 型**：分子层抑制性中间神经元（GABA 能）程序[r1]，与下文的 MEINH1 分子上不可区分
  - **Granular neuroblasts（颗粒神经元前体）**：分化中的颗粒前体簇，对应小脑出生后颗粒细胞生成（见 [[neuroblast_postnatal]]）[r1]
  - **递质逻辑**：GABA 与谷氨酸互斥；本区抑制性为 `Gad1/Gad2+`，兴奋性为 `Slc17a6+`[r1]

### Mus musculus · Midbrain (normal / P12–30)
- **RNA** (`10x Chromium scRNA-seq`)[r1]：**MEINH1**（中脑抑制性神经元型）与 **CBINH1**（小脑分子层中间神经元型）**分子上不可区分**——本文指出这是**唯一一个在两个相距甚远的区域中分子身份重合的神经元类型**；注释时不得把 MEINH1 拆成独立类型，也不得据区域把它当作 CBINH1 的同源物做功能断言[r1]

## Distinguishing

- **vs 颗粒细胞**：颗粒细胞为 `+Slc17a6(Slc17a6)` 兴奋性、`+Gabra6`，Purkinje 为 `+Gad1/+Pcp2/+Calb1` GABA 能[r1]。
- **vs 小脑其他抑制性中间神经元**：`Pcp2/Calb1/Itpr1/Grid2` 是 Purkinje 强门控；中间神经元缺 `Pcp2`、`Grid2`[r1]。
- **vs [[csf_contacting_neuron]] 等脊髓抑制性神经元**：脊髓 22 型中的 GABA/glycinergic 型位于中央管/脊髓灰质，表达 `Pkd1l2/Pkd2l1/Espn`（CSF 接触）或 `Slc6a5`（甘氨酸能），不表达 `Pcp2`[r1]。
- **vs [[neuroblast_postnatal]]**：颗粒前体（granular neuroblasts）属未成熟神经元程序，`Eomes`/`Igfbpl1` 类标志与成熟 Purkinje 互斥；切勿把前体簇标成 Purkinje[r1]。

## Annotation Pitfalls

- **Purkinje 被严重欠采样（作者自陈 caveat）**：Purkinje 胞体与小脑神经元体积大，10x 液滴法解离/反转录效率低，故簇内细胞数少、比例被低估；**不可据簇比例推断体内丰度**[r1]。
- **`Slc17a6`/VGLUT2 ≠ 谷氨酸能 Purkinje**：小脑兴奋性递质是 VGLUT2（`Slc17a6`），VGLUT1 主导端脑；区域过渡律见 [[vglut1_vglut2_regional_transition]] [r1]。
- **小脑只有 6 型**：本文小脑解析度低于其它区域（如中脑/下丘 17 型兴奋性 + GABA 型），故「小脑 6 型」是**采样与聚类粒度**的结果，不是小脑细胞类型的完备清单[r1]。
- **MEINH1/CBINH1 重合**：跨区域注释须保留双名并标注同一分子身份；任何一页都不得把二者当作两个独立类型计数[r1]。

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, H., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 主图谱页：[[mouse_nervous_system_cell_atlas_zeisel2018]]。
- 本文（Zeisel 2018）未做亚聚类、无直接电生理或形态学验证；Purkinje 的 zebrin（Aldoc）条带分区未在本文解析，需专门小脑图谱补录。
- 相关：[[astrocyte]]（小脑 Bergmann glia `Gdf10+`，同一区域的 astrocyte 类型）。