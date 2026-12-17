---
id: otic_ventromedial_prosensory_b2
type: cell_identity
granularity: cell_type
title: Ventro-Medial Otocyst Prosensory Domain (Lfng+ Sox2+ Pax2+, B2)
aliases: [B2, B2 bicluster, ventro-medial otocyst, otic prosensory domain, Lfng+ otocyst cell]
cl_id: CL:0000066
parent: otocyst_cell
confused_with: [otic_prosensory_precursor, otic_dorsal_b4, otic_endolymphatic_duct_wnt]
core_signature:
  rna:
    pos: [Lfng, Sox2, Pax2, Gli1, Otx2, Fbxo2]
    hi: [Lfng, Sox2]
    lo: [Oc90, Dlx5]
    neg: [Neurog1, Neurod1]
---

# Ventro-Medial Otocyst Prosensory Domain (Lfng+ Sox2+ Pax2+, B2)

> E10.5 小鼠耳泡腹内侧上皮结构域；核心门控：`Lfng+ Sox2+ Pax2+ Gli1+ Otx1/2+` 且 `Oc90-lo Dlx5-lo`。3D 球面投影中最腹侧的耳泡群，内含 pre-prosensory 的 B2a 亚群。

## Contexts

### Mus musculus · Otocyst (E10.5 development)
- **RNA** (`scRNA high-throughput qRT-PCR`, 96-gene panel, 382 cells): +Lfng (~59% 阳性)[r1], hi:Sox2[r1], +Pax2[r1], +Gli1[r1], +Hes1[r1], +Hey2[r1], +Otx1[r1], +Otx2[r1], +Ptc2[r1], +Trpm3[r1], +Otol1[r1], +Fbxo2[r1], +Fzd8[r1], +Ntf3[r1], lo:Oc90[r1], lo:Dlx5[r1]
- **Spatial** (`3D sphere reconstruction`, computational projection of 267 otocyst cells): 位于球面最腹侧区室；与 `Fzd2/Fzd8/Fzd9` 腹-前 Wnt 接收域、`Ptc2/Gli3` 腹侧 Shh 传导域重叠，Notch 效应子 `Hes1/Hey1/Hey2` 落于腹-前[r1]
- **Subpopulation** (`Girvan–Newman coexpression community`): 内含 **B2a pre-prosensory 亚群（22 cells）** → 见 [[otic_prosensory_precursor]][r1]

## Distinguishing

- **vs [[otic_prosensory_precursor]]**: B2a 为 B2 内部的共表达子社区，富集 `Hey1/Hey2/Hes1/Hes5/Dll1/Jag1/Notch2` + `Gli2/Gli3/Smo` + `Fgf3/Fgf10` 且 `Neurog1` 下调；B2 整体则为 `Lfng` 广谱阳性、读出不均一的 prosensory 结构域[r1]。
- **vs [[otic_dorsal_b4]]**: B4 为 `Oc90-hi Dlx5-hi Bmp4+ Gata2+ Fgfr3+`；B2 为 `Lfng+ Sox2-hi` 伴 `lo:Oc90`、`lo:Dlx5`。腹侧轴 `Lfng` 近乎独占、`Sox2` 腹侧高 3.3 倍；背侧轴 `Oc90` 9.8 倍、`Dlx5` 3.9 倍[r1]。
- **vs [[otic_endolymphatic_duct_wnt]]**: B6 携带 `Wnt2b/Wnt7a/Emx2/Gbx2` 并共表达背侧 `Oc90/Dlx5`；B2 无 Wnt 配体程序而主要表达 `Fzd8`（腹-前 Wnt 接收）[r1]。
- **vs [[otic_neuroblast_early]]**: B1 为 `Neurog1-hi`（93.3% 阳性）伴 `Fgf3/Fgf8/Fgf10/Hes5/Notch1`，且 `Lfng-lo`；B2 为 `Lfng+` 上皮而非 `Neurog1+` 脱离（delaminating）神经母细胞[r1]。
- **vs [[otic_neuroblast_late]]**: B3 为 `Neurod1+ Isl1+`，`Neurod1` 与 `Oc90` 近乎互斥；B2 无 `Neurod1` 程序[r1]。

## Annotation Pitfalls

- **勿将 B2a 误当作独立双聚类**：B2a 只由共表达网络社区推断（22/93 cells），缺少独立的谱系表面标志；注释时应保留为 B2 的 substate[r1]。
- **`Lfng` 阳性率仅 ~59%**：B2 内 `Lfng` 呈梯度而非全或无，阴性细胞不应据此排除为腹内侧来源；判定须联合 `Sox2` + `Pax2`[r1]。
- **腹侧 `Sox2` 全域广布**：`Sox2` 自身在耳泡各区室普遍表达（腹侧仅高 3.3 倍），不可单独作为 B2 门控[r1]。
- **空间信息为计算重建**：解离流程破坏原生空间位置；3D 球面投影以背侧 `Oc90` 与内侧 `Gbx2` 作锚点，属计算投影而非原位验证[r1]。

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Waldhaus, J., Lasorella, A., Avraham, K. B., & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. | year: 2014 | if: 45.5 | weight: 39.5

## Notes

- **方法依赖**：本页门控全部来自微流控高通量单细胞 qRT-PCR（见 [[scrna_high_throughput_qrtpcr]]）与双聚类/网络社区划分（见 [[biclustering_bipartite_spectral]]）；未检出转录本在 Pearson 相关前被 floor 为 0，会放大共缺失相关。
- **下游**：腹内侧 prosensory 结构域被推测为毛细胞与支持细胞的来源池[r1]。