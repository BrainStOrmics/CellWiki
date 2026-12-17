---
id: otic_endolymphatic_duct_wnt
type: cell_identity
granularity: cell_type
title: Wnt-Active Endolymphatic Duct-Like Otocyst Cell (Wnt2b+ Wnt7a+ Emx2+, B6)
aliases: [B6, B6 bicluster, Wnt-active otocyst, endolymphatic duct-like otocyst cell]
cl_id: CL:0000066
parent: otocyst_cell
confused_with: [otic_dorsal_b4, otic_ventromedial_prosensory_b2]
core_signature:
  rna:
    pos: [Wnt2b, Wnt7a, Emx2, Gbx2, Fst]
    hi: [Wnt2b, Wnt7a]
    neg: [Lfng]
---

# Wnt-Active Endolymphatic Duct-Like Otocyst Cell (Wnt2b+ Wnt7a+ Emx2+, B6)

> E10.5 小鼠耳泡中唯一自主表达 Wnt 配体的一群；核心门控：`Wnt2b+ Wnt7a+ Emx2+ Gbx2+ Fst+ Inhba+`，并共表达背侧 `Oc90/Dlx5`。计算映射至背-内-后方的非感觉性内淋巴管内陷。

## Contexts

### Mus musculus · Otocyst (E10.5 development)
- **RNA** (`scRNA high-throughput qRT-PCR`, 96-gene panel, 382 cells): +Wnt2b[r1], +Wnt7a[r1], +Wnt7b[r1], +Emx2[r1], +Gbx2[r1], +Fst (Follistatin)[r1], +Inhba[r1], 伴背侧 +Oc90[r1], +Dlx5[r1]
- **Spatial** (`3D sphere reconstruction`, 267 otocyst cells): 背-内-后（dorso-medio-posterior）；`Wnt2b` + `Wnt7a` 共定位该区室，而 `Wnt7b` 落于背-内-前[r1]
- **Signaling context**: 对应 Wnt 空间图谱中的**配体侧**（对比背-内-前的 `Fzd1/6/7/10` + `Axin2` 受体侧，推测由后脑 `Wnt1/Wnt3a` 驱动）[r1]

## Distinguishing

- **vs [[otic_dorsal_b4]]**: B4 同带 `Oc90/Dlx5` 但无 Wnt 配体程序；本页 `Wnt2b/Wnt7a/Emx2/Fst/Inhba` 阳性即为区分增量[r1]。
- **vs [[otic_ventromedial_prosensory_b2]]**: B2 为 `Lfng+ Sox2-hi Pax2+` 腹内侧域、仅表达 Wnt 受体 `Fzd8`；本页为配体产生细胞且 `Lfng` 阴性程序[r1]。
- **vs [[otocyst_cell]]**: 泛耳泡门控（`Pax2`, `Sox2`, `Ap1m2`）在此保留；本页记录其 Wnt-配体特化增量[r1]。
- **`Wnt2b` 共表达伴侶**：`Wnt2b` 与 `Wnt7a` 共表达，**不与** `Wnt7b` 共表达——以 `Wnt2b+Wnt7a+`（而非 `Wnt7b+`）作本群门控[r1]。

## Annotation Pitfalls

- **Wnt 配体 ≠ Wnt 响应**：耳泡本身不表达 `Wnt1/Wnt3a`；B6 的 `Wnt2b/Wnt7a` 是配体输出，与背-内-前依赖 `Axin2`/`Fzd1/6/7/10` 的响应域互为不同细胞群，勿合并注释[r1]。
- **`Emx2` 的检测史**：`Emx2` 此前未被原位杂交在耳泡中检出；本页信号来自单细胞 qRT-PCR，注释时应视作单细胞层面首次提出的候选标志并等待原位验证[r1]。
- **n 小且无独立空间验证**：38 cells，区室归属为解离后 3D 计算投影（`Gbx2` 为内侧锚、`Oc90` 为背侧锚），非原位成像[r1]。
- **与 B5 广谱群的区分**：B5 中 `Fzd2/3/5/6/9`、`Axin2`、`Dkk1` 等 Wnt 组件呈梯度广布，不足以做区室归属[r1]。

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Waldhaus, J., Lasorella, A., Avraham, K. B., & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. | year: 2014 | if: 45.5 | weight: 39.5

## Notes

- **方法**：单细胞读出为微流控 96-gene qRT-PCR（见 [[scrna_high_throughput_qrtpcr]]），聚类由二分谱图划分得到（见 [[biclustering_bipartite_spectral]]）；三轴区室见 [[otic_octant_spatial_signaling_map]]。
- **腺体学意义**：该群对应非感觉性内淋巴管/内淋巴囊谱系的早期耳泡前体，区别于感觉性 prosensory 与神经元谱系[r1]。