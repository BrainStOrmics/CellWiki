---
id: neuroblast_postnatal
type: cell_identity
granularity: cell_state
title: Postnatal Migrating Neuroblast
aliases: [Postnatal neuroblast, Migrating neuroblast, SZNBL, OBNBL1, OBNBL2, OBNBL3, DGNBL1, DGNBL2, CBNBL, SEPNBL]
cl_id: CL:0000233
parent: neuron
confused_with: [purkinje_cell, ependymal_cell, astrocyte]
core_signature:
  rna:
    pos: [Igfbpl1, Eomes, Slc17a7, Dcx, Tubb3, Sox11]
    neg: [Gfap, Aqp4, Foxj1, Rgs5]
  chromatin:
    motifs: [EOMES, NEUROD1]
---

# Postnatal Migrating Neuroblast

> 出生后（P12–30）仍在迁移/分化的未成熟神经元群体，覆盖三个生发区来源的 8 个簇：**SZNBL**（SVZ 来源）、**OBNBL1/2/3**（嗅球）、**DGNBL1/2**（齿状回）、**CBNBL**（小脑）与 **SEPNBL**（隔区）。按转录程序分两类：**`Igfbpl1+`（GABAergic/未定）** 与 **`Eomes`(Tbr2)`+`/`Slc17a7`+` 谷氨酸能**，两者部分重叠提示为**同一成熟序列的先后阶段**。

## Contexts

### Mus musculus · Telencephalon (normal / postnatal neurogenic niches, P12–30)
- **RNA** (`10x Chromium scRNA-seq`, Zeisel 2018)[r1]
  - **SVZ 轴**：`RGSZ`（radial glia-like stem，+Riiad1[r1], +Urah[r1]）→ `SZNBL`（cycling intermediate，+Dcx[r1], +Igfbpl1[r1]）→ `OB NBL3`（向嗅球流动）[r1]
  - **DG 轴**：`RGDG`（+Tfap2c[r1]）→ `NBDG` → `DGNBL1` / `DGNBL2` → `DGGC`（齿状回颗粒细胞）[r1]
  - **两类程序**：`Igfbpl1+`（GABAergic / 未定）[r1] vs `Eomes`(Tbr2)`+` + `Slc17a7`(VGLUT1)`+` 谷氨酸能（`OBNBL1/2`、`CBNBL`、`SEPNBL`）[r1]；**两类在簇间部分重叠，作者解读为同一成熟序列的连续阶段**，而非两个谱系[r1]
  - **OBNBL1**：+Tbx21[r1]，被注释为**推测的未成熟 mitral/tufted 细胞**（嗅球投射神经元前体）[r1]
  - **CBNBL**：小脑颗粒神经元前体（granular neuroblasts），与 [[purkinje_cell]] 页的小脑 6 型中同名簇一致[r1]
  - **分化标志**：+Dcx[r1], +Tubb3[r1], +Sox11[r1], -Aqp4[r1], -Foxj1[r1]
- **前体与室管膜的关系**：radial glia-like stem 细胞（RGSZ/RGDG）**更接近 [[astrocyte]] 转录程序**（+Gfap 低、+Aqp4 阴、+Slc1a3 样），且 `Riiad1` 与 [[ependymal_cell]] 共享[r1]

## Distinguishing

- **vs [[purkinje_cell]] / 成熟神经元**：成熟神经元（含小脑 Purkinje、颗粒细胞）表达终末标志（`Pcp2/Calb1/Gabra6`）而 `Igfbpl1/Dcx/Sox11` 下调；本页簇保留 `Dcx/Sox11` 与 `Igfbpl1` 或 `Eomes`[r1]。
- **vs [[ependymal_cell]]**：室管膜为 `+Foxj1`（运动纤毛）、`+Riiad1`（与 RGSZ 共享）；本页 `-Foxj1`、`+Dcx`。**`Riiad1` 阳性不可单独判为室管膜**——它同时出现在 radial glia-like stem[r1]。
- **vs [[astrocyte]]**：radial glia-like stem 与星形胶质更近（作者自陈），但激活的星形胶质不表达 `Dcx/Eomes/Igfbpl1`，胶质为 `+Aqp4/+Gfap`[r1]。
- **vs 免疫/血管**：`-Rgs5`（周细胞）、`-Ptpcr`（免疫）[r1]。

## Annotation Pitfalls

- **两类程序不是两个谱系**：`Igfbpl1+` 与 `Eomes+/Slc17a7+` 的重叠被作者解释为成熟序列的先后阶段；不可据此建两个平行 `cell_type` 页[r1]。
- **谷氨酸能标志出现在神经节细胞而非成熟投射神经元**：`Slc17a7`(VGLUT1) 在端脑占优（区域律见 [[vglut1_vglut2_regional_transition]]），因此该阳性在本页属**早期命运指定**，不可用于反向排除前体身份[r1]。
- **区域命名不可迁移**：`SEPNBL` 属隔区（septum）、`CBNBL` 属小脑、`DGNBL` 属齿状回；这些是先储备与位置记忆，不能把 `SEPNBL` 当小脑/嗅球前体[r1]。
- **本文不做拟时序（no subclustering / no velocity）**：作者明确未做亚聚类；SVZ/DG 两条轴向是**基于簇名的路径描述**而非轨迹推断结论[r1]。

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, H., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 主图谱页：[[mouse_nervous_system_cell_atlas_zeisel2018]]。
- 本文年龄为 **P12–30**（青春期），故「出生后神经发生」在此指青春期仍在进行的 SVZ/DG 神经发生窗口，而非新生儿期。
- 待补：与 `Igfbpl1` 蛋白共染、`Tfap2c` 与 `Riiad1` 的原位验证。