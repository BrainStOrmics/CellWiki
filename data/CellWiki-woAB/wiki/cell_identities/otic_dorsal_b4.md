---
id: otic_dorsal_b4
type: cell_identity
granularity: cell_type
title: Dorsal Otocyst Cell (Bmp4+ Dlx5+ Gata2+ Oc90+, B4)
aliases: [B4, B4 bicluster, dorsal otocyst, Oc90+ otocyst cell]
cl_id: CL:0000066
parent: otocyst_cell
confused_with: [otic_ventromedial_prosensory_b2, otic_endolymphatic_duct_wnt, otic_neuroblast_late]
core_signature:
  rna:
    pos: [Oc90, Dlx5, Gata2, Bmp4, Fgfr3]
    hi: [Oc90, Dlx5]
    neg: [Neurod1, Lfng]
---

# Dorsal Otocyst Cell (Bmp4+ Dlx5+ Gata2+ Oc90+, B4)

> E10.5 小鼠耳泡背侧上皮结构域；核心门控：`Oc90-hi Dlx5-hi Gata2+ Bmp4+ Fgfr3+`，且缺失腹侧与神经母细胞程序（`-Lfng`、`-Neurod1`）。`Oc90` 是 3D 球面重建的背侧锚定基因。

## Contexts

### Mus musculus · Otocyst (E10.5 development)
- **RNA** (`scRNA high-throughput qRT-PCR`, 96-gene panel, 382 cells): hi:Oc90[r1], hi:Dlx5[r1], +Gata2[r1], +Bmp4[r1], +Fgfr3[r1]; 缺失腹侧/神经母细胞标志[r1]
- **Spatial** (`3D sphere reconstruction`, 267 otocyst cells, 背侧锚点 = `Oc90`): 背侧八分体（octant）；背-腹轴 `Oc90` 9.8 倍、`Dlx5` 3.9 倍；`Bmp4` 落于背-外-前、`Fgfr3` 落于外-前[r1]
- **Axis mapping**: 背侧身份轴（`Oc90` / `Dlx5`）与腹侧身份轴（`Lfng` / `Sox2` 3.3 倍腹高）互补；`Gbx2` 为内侧限制、偏背[r1]

## Distinguishing

- **vs [[otic_ventromedial_prosensory_b2]]**: B2 为 `Lfng+ Sox2-hi Pax2+ Gli1+` 伴 `lo:Oc90`、`lo:Dlx5`；B4 极性完全相反（`hi:Oc90`、`hi:Dlx5`）[r1]。
- **vs [[otic_endolymphatic_duct_wnt]]**: B6 亦带背侧 `Oc90/Dlx5`，但额外表达 `Wnt2b/Wnt7a/Emx2/Gbx2/Fst/Inhba` 并映射至背-内-后的内淋巴管内陷；B4 为不含 Wnt 配体程序的广谱背侧群[r1]。
- **vs [[otic_neuroblast_late]]**: `Gata2` 与 `Neurod1` 近乎互斥——B3 的 `Neurod1+` 迁移神经母细胞不应判为背侧上皮；`Oc90+` 细胞基本为 `Lfng-`，同样排除 [[otic_neuroblast_early]][r1]。
- **vs [[otocyst_cell]]**: 泛耳泡门控 `Pax2/Sox2/Otol1/Ap1m2/Fbxo2` 在背侧群仍共用；本页仅记录背侧特异增量[r1]。

## Annotation Pitfalls

- **`Oc90+` 不等于背侧全程**：`Oc90` 阳性细胞「largely `Lfng-`」提示背侧/腹侧是互补而非互斥的连续梯度，边界细胞可同时低水平检出，勿用硬阈值二分[r1]。
- **`Gata2` 作为背侧–神经母细胞互斥探针**：用于剔除 B3 污染最稳健；`Gata2+` 与 `Neurod1+` 共现即提示双细胞或混合信号[r1]。
- **解离破坏空间信息**：背侧归属来自以 `Oc90`、`Gbx2` 为锚的 3D 球面计算投影，未做原位空间验证[r1]。

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Waldhaus, J., Lasorella, A., Avraham, K. B., & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. | year: 2014 | if: 45.5 | weight: 39.5

## Notes

- **方法**：通路读出依赖 96-gene 预算的定向 panel（见 [[scrna_high_throughput_qrtpcr]]）；八分体分区来自 3D 球面重建（见 [[otic_octant_spatial_signaling_map]]）。
- **背景**：B5 广谱群基因呈梯度表达（`Eya1`, `Pax8`, `Prox1`, `Gata3`, `Tbx2` 等），常与背侧程序重叠但不足以做区室归属，需与本页门控区分[r1]。