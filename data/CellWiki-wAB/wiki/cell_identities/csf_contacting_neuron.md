---
id: csf_contacting_neuron
type: cell_identity
granularity: cell_type
title: Spinal Cord CSF-Contacting Neuron
aliases: [CSF-contacting neuron, Cerebrospinal fluid-contacting neuron, SCINH11, Spinal cord inhibitory neuron 11, Central canal CSF-contacting neuron]
cl_id: CL:0002286
parent: neuron
confused_with: [ependymal_cell, purkinje_cell, neuroblast_postnatal]
core_signature:
  rna:
    pos: [Gata2, Gata3, Pkd1l2, Pkd2l1, Espn, Gad1]
    neg: [Foxj1, Ttr, Slc17a6, Pcp2]
  protein:
    pos: [PKD2L1]
    neg: [FOXJ1]
  chromatin:
    motifs: [GATA2, GATA3]
---

# Spinal Cord CSF-Contacting Neuron

> 位于脊髓中央管（central canal）内表面的接触脑脊液（CSF-contacting）神经元，Zeisel 2018 脊髓 **22 型**神经元中的 **SCINH11**；以 `Gata2+ Gata3+ Pkd1l2+ Pkd2l1+ Espn+` 为门控，表达多囊蛋白（polycystin）机械感觉复合体与 actin 成束蛋白 Espn，被认为参与**脑脊液流动/成分检测**。

## Contexts

### Mus musculus · Spinal Cord (normal / P12–30)
- **RNA** (`10x Chromium scRNA-seq`, Zeisel 2018；脊髓为 22 个神经元类型之一)[r1]
  - **本型（SCINH11）**：+Gata2[r1], +Gata3[r1], +Pkd1l2[r1], +Pkd2l1[r1], +Espn[r1], +Gad1[r1], -Foxj1[r1]
  - **功能解析**：`Pkd1l2`/`Pkd2l1` 组成多囊蛋白机械感觉复合体（流体剪切/流动检测的经典分子装置），`Espn`（espin，actin 成束）支持接触面的微绒毛样突起——二者共同构成**中央管内的流体感受器**假说[r1]
  - **递质身份**：属脊髓抑制性（GABA 能/glycinergic）一侧，与谷氨酸能 `Slc17a6`(VGLUT2) 型互斥；脊髓兴奋性神经元统一使用 VGLUT2[r1]
  - **解剖定位**：细胞体位于中央管室管膜层内或紧邻其下，向管腔面伸出突起[r1]
- **脊髓 22 型背景**：脊髓神经元由 **GABAergic/glycinergic 抑制性** 与 **glutamatergic（VGLUT2+）兴奋性** 两大阵营构成，SCINH11 属前者[r1]
- **Spatial**：中央管区域的在体定位由本文的观察性簇定位与脑/脊髓空间验证（osmFISH + Allen ISH 体相关）支持；本型的原位探针级验证待补[r1]

## Distinguishing

- **vs [[ependymal_cell]]（EPSC）**：脊髓室管膜细胞 `+Foxj1`（运动纤毛）、有/无 `Gad1`、缺乏 `Pkd1l2/Pkd2l1/Espn` 感觉复合体；本型 `-Foxj1`、`+Gata2/+Gata3`。**二者相邻且都衬覆中央管，是最易混淆的一组**[r1]。
- **vs [[purkinje_cell]] 等其它 GABA 能神经元**：`Pcp2/Calb1/Grid2` 为小脑 Purkinje 门控，本型全阴[r1]。
- **vs 脊髓谷氨酸能神经元**：后者 `+Slc17a6`(VGLUT2)；本型属抑制性并 `-Slc17a6`[r1]。
- **vs 一般 hypendymal/脉络丛（`Sspo+` HYPEN / `Ttr+` CHOR）**：这两者均为非神经元、`Foxj1/Sox10` 轴上的室管膜谱系，缺乏神经元泛标志 `Snap25/Uchl1`[r1]。

## Annotation Pitfalls

- **`Gata3` 陷阱**：`Gata3` 在多种非神经组织（如内耳、免疫细胞）都是大 marker；在本页它只是与 `Gata2`、`Pkd2l1` 组合的中央管 CSF 接触神经元门控，不可跨组织套用[r1]。
- **与室管膜细胞的边界**：室管膜细胞（EPSC）是胶质/上皮谱系，`Foxj1+` 是运动纤毛门控；若把 `Foxj1` 当作「神经元阴性门控」会与室管膜混淆——判神经元须先看泛神经元 `Snap25/Syp`[r1]。
- **脊髓是区域解析度最高的实体**（22 型），而小脑只有 6 型；切勿以脊髓的 granularity 反推其它区域存在对应类型[r1]。
- **未含电生理/形态验证**：本文无直接电生理记录，CSF 接触的突起形态是小鼠组织学 + 转录组证据的推断[r1]。

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, H., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 主图谱页：[[mouse_nervous_system_cell_atlas_zeisel2018]]。
- 相关：[[ependymal_cell]]（中央管衬覆、Foxj1+）、[[vglut1_vglut2_regional_transition]]（脊髓兴奋性统一为 VGLUT2）。
- 待补：本型的人体同源（`PKD2L1+` CSF-contacting neuron）与中央管实验验证（流动刺激/钙成像）。