---
id: mouse_e10_5_otocyst_development
type: context
title: E10.5 Mouse Otocyst & Delaminating Neuroblast Developmental Window (Pax2-Cre mEGFP Reporter)
species: Mus musculus
tissue: Inner ear otocyst (otic vesicle)
uberon_id: UBERON:0002105
aliases: [E10.5 mouse otocyst, mouse otic vesicle E10.5, Pax2-Cre otocyst reporter context]
conditions: [embryonic_e10_5, delamination_window_e9_5_e11]
---

# E10.5 Mouse Otocyst & Delaminating Neuroblast Developmental Window (Pax2-Cre mEGFP Reporter)

> 小鼠胚胎 **E10.5** 内耳原基（耳囊/otic vesicle）及其**邻近脱层神经母细胞带**的多组学先验池。样本为 *Pax2-Cre/+;Gt(ROSA)26Sor(mtdTomato,mEGFP)* 报告胚胎的 FACS 分选细胞：取 **mEGFP(+)/mTomato(−)**（Pax2 谱系 otic）群体，排除 mTomato-high/mEGFP-low 非耳组织细胞；共 382 个单细胞 × 96 基因面板（约 36,800 次 qRT-PCR 测量）[r1]。

## Spatial Compartments

- **Dorsal otocyst domain**（*Oc90*、*Dlx5*、*Gata2*、*Fgfr3*；背侧轴以 *Oc90* 9.8 倍锚定）: [[otic_dorsal_b4]] [r1]
- **Ventro-medial prosensory domain**（前感觉/感觉上皮原基；腹侧轴以 *Lfng*、*Sox2* 3.3 倍锚定）: [[otic_ventromedial_prosensory_b2]]，内含 ventro-anterior 的预前感觉子池 [[otic_prosensory_precursor]] [r1]
- **Dorso-medio-posterior endolymphatic duct out-pocketing**（*Wnt2b*、*Wnt7a*、*Emx2*、*Gbx2*）: [[otic_endolymphatic_duct_wnt]] [r1]
- **Ventro-anterior delamination zone**（脱层神经母细胞，位于耳囊腹前缘外侧）: [[otic_neuroblast_early]] → [[otic_neuroblast_late]] [r1]
- **Median axis anchor**：*Pax2* 沿内侧轴高 4.1 倍（p<0.0001）、*Gbx2* 内侧限制——耳囊上皮的**泛群体** [[otocyst_cell]] [r1]

## Cell Roster

### embryonic_e10_5 (otocyst + adjacent neuroblast zone)

- **Otocyst epithelium（Pax2+ 谱系，非神经母细胞）**: [[otocyst_cell]]（泛耳囊，含 B5 广泛梯度双聚类：40+ 基因呈梯度，不宜做域归属）、[[otic_ventromedial_prosensory_b2]]、[[otic_prosensory_precursor]]、[[otic_dorsal_b4]]、[[otic_endolymphatic_duct_wnt]] [r1]
- **Delaminating / migrating neuroblasts**: [[otic_neuroblast_early]]（*Neurog1*-high，B1，50 细胞）、[[otic_neuroblast_late]]（*Neurod1*+/*Isl1*+，B3，65 细胞）[r1]

### 群体比例 Delta（B1–B6 双聚类构成）

- **A1（神经母细胞，110 细胞）vs A2（耳囊上皮，272 细胞）**；细分 B1 = 50（早期神经母细胞）、B2 = 93（腹内侧前感觉，含 B2a 22 细胞的 [[otic_prosensory_precursor]]）、B3 = 65（晚期神经母细胞）、B4 = 70（背侧）、B5 = 66（广泛/杂类耳囊）、B6 = 38（Wnt 活跃内淋巴管样）[r1]
- **腹侧共表达过渡细胞**：腹侧域细胞与 *Ntf3*/*Neurog1*/*Neurod1* 共表达，提示**尚未完成过渡**的中间群体仍位于上皮内，而不在已脱层神经母细胞池中[r1]

### delamination_window_e9_5_e11（发育时间窗）

- **脱层节奏**：E9.5–E11 为 otocyst → cochleo-vestibular ganglion 的脱层窗口；E10.5 处于该窗口中部，故本上下文中**早期与晚期神经母细胞同时存在**[r1]
- **后续分流**：E12 前后出现前庭 vs 螺旋神经节分化；本研究仅给出 *Foxg1*/*Jag2* 的**推测性**早端信号，尚不能在此上下文内定论[r1]
- **成熟程序**：见 [[neuroblast_maturation_competence_shutoff]]（PC1 = 22.28% 变异；社区 C1→C2→C3）[r1]

## Annotation Pitfalls

- **报告基因门控偏倚**：仅 FACS 选取 mEGFP(+)/mTomato(−) 细胞，**未标记的非 Pax2 谱系细胞（如周围间充质、血管、外胚层）全部缺失**；本上下文不可用于评估耳囊周围间质的细胞构成[r1]。
- **非耳对照的解读**：*Pax6* 作为非耳阴性对照基因纳入面板；*Actb*/*Gapdh*/*Egfp* 为参考基因，均不计入生物信息（92 个信息基因；85 个用于 biclustering，另 8 个仅 <5 细胞检出被剔除）[r1]。
- **解离破坏空间**：单细胞 qRT-PCR 无原位坐标；本上下文的"域"全部由表达协方差反演（见 [[otic_octant_spatial_signaling_map]]），3D 球面重建只用 267 个耳囊上皮细胞，**神经母细胞不入投影**[r1]。
- **"无配体"陷阱**：耳囊内无 *Shh*、无 Wnt 配体表达，但转导分子（*Ptc2*/*Gli1-3*、*Fzd*/*Axin2*）活跃；不要据"配体阴性"判定通路关闭[r1]。
- **B5 广泛梯度基因**：*Myo7a*、*Fzd2/3/5/6/9*、*Axin2*、*Dkk1*、*Chrd*、*Nog*、*Spry1/2* 等 40+ 基因呈梯度，原作者明确警告**不得用于区室分配**[r1]。
- **方法学对照**：读出与 QC 见 [[scrna_high_throughput_qrtpcr]]；聚类与投影方法见 [[biclustering_bipartite_spectral]]；芯片候选基因见 [[otic_microarray_candidate_panel]]。

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Benner, C. W., Faridi, R., Wu, H., ... & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. 10.1016/j.cell.2014.03.036 | year: 2014 | if: 45.5 | weight: 39.5

## Notes

- 本页只记录**空间分区、先验池与群体 Delta**；各细胞类型的 marker 门控以其 `cell_identity` 页为唯一真相源。
- 本上下文为**胚胎发育窗口**（非成体稳态、非疾病态）；成体小鼠内耳与人类内耳尚未录入。
- 待补：E12 前庭/螺旋神经节分流、毛细胞与支持细胞成熟谱系、原位成像（HCR/ISH）空间验证。