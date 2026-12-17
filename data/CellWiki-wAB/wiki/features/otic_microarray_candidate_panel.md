---
id: otic_microarray_candidate_panel
type: feature
feature_kind: program
title: Microarray-Derived Otic-Enriched Candidate Panel (Ap1m2, Brip1, Fbxo2, Myo7a, Otol1, Trpm3)
aliases: [otic-enriched six-gene panel, E9.5 otocyst microarray candidates, Ap1m2/Brip1/Fbxo2/Myo7a/Otol1/Trpm3 panel]
modalities: [rna]
key_cells: [otocyst_cell, otic_ventromedial_prosensory_b2, otic_prosensory_precursor, otic_neuroblast_early]
---

# Microarray-Derived Otic-Enriched Candidate Panel (Ap1m2, Brip1, Fbxo2, Myo7a, Otol1, Trpm3)

> 六个由 E9.5 全转录组芯片筛选得到的**耳囊富集候选转录本**，在该研究中被放入 96 基因单细胞 qRT-PCR 面板并获得单细胞分辨率验证；用于给 `Pax2+` 耳囊上皮提供**非经典**辅助 marker，而非单独定类依据。

## Composition / Mapping

- **Panel 来源**：E9.5 小鼠耳囊（otic vesicle）全转录组芯片 vs 非耳组织的差异筛选，得到 *Ap1m2*、*Brip1*、*Fbxo2*、*Myo7a*、*Otol1*、*Trpm3* 六个耳囊富集候选，随后纳入单细胞 [[scrna_high_throughput_qrtpcr]] 面板进行单细胞层面验证[r1]。
- **Ap1m2**（adaptor-related protein complex 1 subunit mu 2）：在耳囊上皮中**近乎普遍表达**（泛耳囊），但呈**medio-anterior 偏向**；沿神经母细胞成熟向量**递减**（早期 > 晚期），故不可用作"早期神经母细胞特异"标志[r1]。
- **Fbxo2**（F-box protein 2 / OCP1）：信号最强的**medio-anterior** 富集，最高于 [[otic_ventromedial_prosensory_b2]]（B2 双聚类，含 [[otic_prosensory_precursor]] 所在的 B2a 社区）[r1]。
- **Otol1**（otolin-1）：**ventro-medio-anterior** 富集，与 *Trpm3*、*Fbxo2*、*Lfng* 在同一次级区室内共富集[r1]。
- **Trpm3**（TRP melastatin 3 通道）：与 *Lfng* 同落于腹内侧前感觉区（B2）[r1]。
- **Myo7a**：在 B5 等"广泛/梯度表达"双聚类中呈现**广泛表达**而非尖锐区室限制，提示其在 E10.5 耳囊尚未形成成熟毛细胞特异的读出[r1]。
- **Brip1**：同批芯片候选之一，本单细胞面板中未形成可用的区室化判别信号，仅作为候选集合成员记录[r1]。

## Cross-modal Behavior

- **qRT-PCR（单细胞微流控芯片）**：该面板的读出为 `Log2Ex`（−Cp 的 log2 变换），未检出转录本在相关性分析中**下限定为 0**[r1]；因此"低/阴性"与"未检出"在低表达梯度基因（如 *Brip1*）上不可区分。
- **bulk 芯片 vs 单细胞**：芯片只给出"耳囊 vs 非耳组织"的组织级富集倍数，**不提供区室内定位**；区室偏向（medio/ventro-anterior）完全来自单细胞拷贝数相关性与 3D 投影[r1]。
- **与常规 scRNA-seq 的差异**：本面板基因多为**靶向引物**定量，动态范围宽于 10x 3' 短读长的 dropout 上限；反之，本方案无法回填未纳入面板的基因[r1]。

## Specificity & Pitfalls

- **禁止用面板基因单独定类**：*Ap1m2* 是**泛耳囊**基因，若把"Ap1m2+ = 前感觉/神经母细胞"会在 [[otocyst_cell]] 全球（含 [[otic_dorsal_b4]]、[[otic_endolymphatic_duct_wnt]]）产生大面积假阳性[r1]。
- **阳性极性的"下降"最易误读**：*Ap1m2* 在 [[otic_neuroblast_early]]→[[otic_neuroblast_late]] 下降是**成熟化伴随的相对下调**，不代表神经母细胞"失去耳囊身份"[r1]。
- **区室轴依赖计算机重建**：*Fbxo2*/*Otol1* 的 medio-anterior、ventro-medio-anterior 定位来自 **3D 球面投影**（锚定基因：背侧 *Oc90*、内侧 *Gbx2*），而非原位成像；该投影本身依赖解离前组织的解剖先验[r1]。
- **解离抹除空间信息**：本实验为解离后单细胞 qRT-PCR，**没有任何原位坐标**；所有区室归属均为表达协方差反演（见 [[otic_octant_spatial_signaling_map]]）[r1]。
- **梯度基因（B5 类）不可用于区室分配**：*Myo7a* 类广泛梯度基因被原作者明确警告"过于广泛，不足以做区室归属"[r1]。

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Benner, C. W., Faridi, R., Wu, H., ... & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. 10.1016/j.cell.2014.03.036 | year: 2014 | if: 45.5 | weight: 39.5

## Notes

- 本页是**候选面板集合**级别的 feature 页（多基因 program），用于解释"芯片候选 → 单细胞验证 → 区室偏向"的映射链，不替代具体细胞页的 `core_signature`。
- 面板纳入的 96 个基因中，参考/阴性对照（*Actb*、*Gapdh*、*Egfp*、*Pax6*）不计入特征；92 个信息基因用于相关性聚类，85 个用于 biclustering[r1]。
- 相关页面：[[scrna_high_throughput_qrtpcr]]（读出与 QC）、[[biclustering_bipartite_spectral]]（区室划分方法）、[[mouse_e10_5_otocyst_development]]（样本上下文）。