---
id: fetal_neutrophil_myeloid_progenitor
type: cell_identity
granularity: cell_type
title: Fetal Neutrophil-Myeloid Progenitor (CD34+ SPINK2+ AZU1+ PRTN3+ ELANE+ MPO+ LYZ+)
aliases: [neutrophil-myeloid progenitor, neutrophil-myeloid intermediate, fetal myeloid progenitor (granulocytic branch), NMP, granulocyte-myeloid precursor (fetal liver)]
cl_id: CL:0000837
parent: fetal_liver_hsc_mpp_central_node
confused_with: [fetal_pdc_precursor_mixed_origin, fetal_dc1_dc2_clec9a_aoah, monocyte, neutrophil]
core_signature:
  rna:
    pos: [AZU1, PRTN3, ELANE, MPO, LYZ, SPINK2, CD34]
    neg: [MS4A1, CD3D]
---

# Fetal Neutrophil-Myeloid Progenitor (CD34+ SPINK2+ AZU1+ PRTN3+ ELANE+ MPO+ LYZ+)

> 自 [[fetal_liver_hsc_mpp_central_node]] 分出的**三个中间体之一**（另两个为单核前体与 DC 前体），携带完整**初级颗粒/嗜天青颗粒蛋白**程序 `AZU1+ PRTN3+ ELANE+ MPO+ LYZ+`；但其**成熟粒细胞在胎肝中缺席**。

## Contexts

### Homo sapiens · Liver (fetal / 6–17 PCW)
- **RNA** (`10x 3' v2 scRNA-seq`): +CD34[r1], +SPINK2[r1], +AZU1[r1], +PRTN3[r1], +ELANE[r1], +MPO[r1], +LYZ[r1], -MS4A1[r1], -CD3D[r1]
- **Three intermediates**: 髓系侧由 HSC/MPP 分出**三个中间体**——(i) **neutrophil-myeloid progenitor（本页）**、(ii) 单核前体、(iii) DC 前体（→ [[fetal_dc1_dc2_clec9a_aoah]] / [[fetal_pdc_precursor_mixed_origin]]）[r1]
- **DC vs monocyte module contrast**: 单核端 `S100A8/A9`, `FCGR1A/FCGR2A`, `S100A12`；DC 端 `CLEC11A`, `BATF3`, `ID2` —— 本页**不携带**这两套终末程序，停留于颗粒蛋白前体层[r1]
- **Myeloid presence from 7 PCW**: 髓系前体、单核、巨噬、DC1/DC2 自 **7 PCW** 起在肝与非淋巴组织均存在[r1]

### Homo sapiens · Liver (fetal / mature granulocyte absence)
- **Sampling/biological caveat**: **成熟粒细胞谱系（中性粒、嗜碱、嗜酸）在胎肝中缺席**，与「颗粒细胞生成在随后**胎肝之后/胎骨髓**阶段完成」一致（胎骨髓定植 ~11 PCW，~20 PCW 后骨髓主导）[r1]
- **Reading**: 本页是**前体**层面的记录，不得读作「胎肝已完成粒细胞生成」[r1]

## Distinguishing

- **vs 成熟 [[neutrophil]]**: 成熟中性粒以 `S100A8/S100A9/S100A12`、`FCGR3B`、`CXCR2` 等终末程序定义；本页 `CD34+ SPINK2+` 且仍处 `AZU1/PRTN3/ELANE/MPO` 颗粒蛋白前体层，**终末程序未建立**[r1]。
- **vs [[monocyte]]**: 单核以 `S100A8/A9`, `FCGR1A/FCGR2A`, `S100A12` 定义；本页为颗粒蛋白程序，`CD34` 保留[r1]。
- **vs [[fetal_dc1_dc2_clec9a_aoah]] / [[fetal_pdc_precursor_mixed_origin]]**: DC 端以 `CLEC11A/BATF3/ID2` 模块与 `CLEC9A`（DC1）/`AOAH`（DC2）区分；本页为**平行**的粒系偏向中间体[r1]。
- **vs [[fetal_liver_hsc_mpp_central_node]]**: HSC/MPP 中央节点以 `CLEC9A`+`HLA-DRA`+ 最高 `MLLT3` 的 FDG 底座为 LT-HSC-like 参照，并保留多向（erythroid/myeloid/lymphoid primed）亚簇；本页为**单向下游中间体**，`CD34` 保留但不再具 LT-HSC 程序[r1]。

## Annotation Pitfalls

- **前体 ≠ 成熟细胞**: 本页所有颗粒蛋白（`AZU1/PRTN3/ELANE/MPO/LYZ`）均为**前体层**读出——不得据此在胎肝数据中断言存在中性粒细胞（见 [[fetal_liver_granulocyte_absence_caveat]]）[r1]。
- **`SPINK2` 不具粒系特异性**: `SPINK2` 亦在 **pre pro-B（[[fetal_b_lineage_continuum_preprob_to_b]]）** 中阳性并被用作其门控 → 不得用 `SPINK2+` 单独判髓系身份，须与 `AZU1/PRTN3/ELANE/MPO` 联用[r1]。
- **「缺席」是生物学的，另一处缺陷是技术的**: 粒细胞缺席属**生物学**（后续胎骨髓阶段完成）；而同篇论文中**肝细胞在液滴 scRNA-seq 中被低估**属**技术**（脆弱、线粒体基因负荷高）。两者不得混为一谈[r1]。
- **`LYZ` 高表达可能来自单核/巨噬的 ambient RNA**；簇级 `LYZ` 阳性本身不构成粒系特异证据，须回看 `ELANE/PRTN3` 共表达[r1]。
- **`CD34` 保留不排除定向**: 该中间体仍 `+CD34` 但已定向至粒系，不可用「CD34 阴性」作为分化完成的门控[r1]。

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **来源**: [[popescu2019_human_fetal_liver_haematopoiesis]]（14 例胎肝 6–17 PCW，10x 3' v2；比较组织 skin n=7 / kidney n=3 / yolk sac n=3）。
- **谱系挂接**: `parent: fetal_liver_hsc_mpp_central_node`；`cl_id: CL:0000837`（骨髓系祖细胞/granulocyte progenitor 锚点，借用本体层级，不表示与该本体词条完全等价）。
- **发育窗**: 6–17 PCW 胎肝；胎骨髓定植 ~11 PCW，骨髓主导 ~20 PCW 之后。
- **代表性基因**: `CD34`, `SPINK2`, `AZU1`, `PRTN3`, `ELANE`, `MPO`, `LYZ`。
- 关联：[[fetal_liver_granulocyte_absence_caveat]]、[[hsc_mpp_gestational_potency_switch_trilineage_decline]]、[[fetal_pdc_precursor_mixed_origin]]。