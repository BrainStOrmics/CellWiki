---
id: otic_octant_spatial_signaling_map
type: feature
feature_kind: spatial_niche
title: Otocyst Octant Spatial Signaling Map (Notch/Shh/Fgf/Tgfβ/Wnt Domains)
aliases: [E10.5 otocyst octant map, 3D otocyst sphere projection, otic signaling octants]
modalities: [rna, spatial]
key_cells: [otocyst_cell, otic_ventromedial_prosensory_b2, otic_dorsal_b4, otic_endolymphatic_duct_wnt, otic_prosensory_precursor]
---

# Otocyst Octant Spatial Signaling Map (Notch/Shh/Fgf/Tgfβ/Wnt Domains)

> 由**表达协方差反演**得到的 E10.5 小鼠耳囊八分体（octant）空间域图谱：不依赖原位成像，用 3D 球面投影把 267 个耳囊上皮细胞（B2、B4–B6 双聚类）重新排布到背-腹 / 内-外 / 前-后三轴上，再映射五条通路的配体-受体-效应子域。

## Composition / Mapping

### 三轴的锚定基因（先决条件）

- **背侧 identity**（vs 腹侧半）：*Oc90*（9.8 倍）、*Dlx5*（3.9 倍）、*Wnt2b*（36.8 倍）[r1]。
- **腹侧 identity**：*Lfng* 几乎排他；*Sox2* 虽普遍但腹侧高 3.3 倍；腹侧细胞共表达 *Ntf3*/*Neurog1*/*Neurod1*（推定的"尚未转变"细胞）[r1]。
- **内侧 identity**：*Pax2* 内侧高 4.1 倍（p<0.0001）；*Gbx2* 内侧限制、偏背；*Lmx1a* 内侧最广（3.9 倍）[r1]。
- **锚定原则**：球面坐标系以**背侧 *Oc90*** 与**内侧 *Gbx2*** 为正交锚点，其余基因的域归属为相对投影[r1]。

### 通路域归属（域名 = 相对八分体）

- **Notch**：受体 *Notch2* 接收域 **dorso-anterior**；效应子 *Hes1*/*Hey1*/*Hey2* **ventro-anterior**；配体 *Dll1*/*Jag1* **ventro-medio-anterior**（神经原性/前感觉祖细胞所在）[r1]。
- **Shh**：耳囊自身**不表达 *Shh* 配体**；转导分子 *Ptc2*/*Gli3* **ventral**；*Gli1* **dorso-medial**；*Gli2* **anterior**[r1]。
- **Fgf**：产生者 *Fgf3*/*Fgf10* **ventro-latero-anterior**；细胞内拮抗子 *Spry1* **medial**；受体 *Fgfr1* **medio-anterior**、*Fgfr2* **dorso-medial**、*Fgfr3* **latero-anterior**[r1]。
- **Tgfβ/Bmp**：*Bmp4* **dorso-latero-anterior**；受体 *Bmpr2*/*Acvr2b* **medio-anterior**；拮抗子 *Follistatin*(*Fst*) **dorso-medio-posterior**；*Chordin*(*Chrd*) **latero-posterior**[r1]。
- **Wnt**：接收端 *Fzd1*/*Fzd6*/*Fzd7*/*Fzd10* + *Axin2* **dorso-medio-anterior**（推测接收后脑来源的 *Wnt1*/*Wnt3a*）；*Fzd2*/*Fzd8*/*Fzd9* **ventro-anterior**；配体 *Wnt2b* + *Wnt7a* **dorso-medio-posterior**（内淋巴管外突）；*Wnt7b* **dorso-medio-anterior**[r1]。
- **结构对应**：**dorso-medio-posterior** 的 *Wnt2b*+/*Wnt7a*+/*Emx2*+ 域对应**非感觉性内淋巴管外突**（→ [[otic_endolymphatic_duct_wnt]]）[r1]；**ventro-anterior** 的 Notch 配体域对应神经母细胞脱层与前感觉池（→ [[otic_prosensory_precursor]]）[r1]。

### 新颖 marker 的域偏好

- *Ap1m2* 泛耳囊、偏 medio-anterior、随成熟下降；*Fbxo2* 最高 medio-anterior；*Otol1* ventro-medio-anterior（见 [[otic_microarray_candidate_panel]]）[r1]。

## Cross-modal Behavior

- **输入模态**：单细胞微流控 qRT-PCR 的 `Log2Ex`（解离后无坐标）+ PCA（PC1+PC2 解释 35.12% 变异）→ 3D 球面投影[r1]。
- **与原位的对照**：投影结果与既往 in situ / 解剖学标志（*Oc90* 背侧、*Pax2*/*Gbx2* 内侧、*Lfng* 腹侧、内淋巴管形态）一致；但 *Emx2* 此前**未被 in situ 在耳囊中检出**，本图将其定位到 dorso-medio-posterior[r1]。
- **不可直接迁移**：该八分体坐标是**表达空间的连续反演**，不是显微坐标；换算到真实 UBERON 解剖坐标须额外原位验证（如 HCR/原位杂交）。

## Specificity & Pitfalls

- **B5 "广泛梯度"双聚类无域归属**：*Myo7a*、*Fzd2/3/5/6/9*、*Axin2*、*Dkk1*、*Chrd*、*Nog*、*Spry1/2*、*Bdnf*、*Foxg1* 等 40+ 基因在 B5 中呈梯度分布，原作者明确**警告不可用于区室分配**[r1]；本页的 Wnt/Tgfβ 域归属使用的是特异双聚类（B2/B4/B6）内的信号，不可把 B5 梯度基因当作域 marker。
- **Notch 配体 vs 受体方向性**：*Notch2*（dorso-anterior 接收）与 *Dll1/Jag1*（ventro-medio-anterior 发出）**不在同一域** —— 判读时不可把受体与配体合并成"Notch 域"[r1]。
- **"无配体"不等于"无通路"**：耳囊 *Shh* 与 Wnt 配体在耳囊内均无表达，但转导分子（*Ptc2*/*Gli1-3*、*Fzd*/*Axin2*）活跃；这是**旁分泌接收态**，与 [[neuroblast_maturation_competence_shutoff]] 里的转导关闭需分开评估[r1]。
- **腹侧共表达混杂**：腹侧细胞共表达 *Ntf3*/*Neurog1*/*Neurod1*（"尚未过渡"的细胞），会把神经母细胞程序渗入腹侧上皮域，使腹侧域的定义部分依赖于阈值[r1]。
- **相关性零下限放大**：未检出转录本置零使"共同缺失"相关被系统性抬高，可能夸大域内一致性，需以阳性比例而非仅相关系数交叉核对[r1]。

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Benner, C. W., Faridi, R., Wu, H., ... & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. 10.1016/j.cell.2014.03.036 | year: 2014 | if: 45.5 | weight: 39.5

## Notes

- 参与投影的 267 个细胞 = B2 + B4 + B5 + B6；**神经母细胞（B1/B3）不进入该球面重建**，因其已脱层、失去耳囊空间参照[r1]。
- 方法链路：[[biclustering_bipartite_spectral]] → [[scrna_high_throughput_qrtpcr]] → 3D 投影；样本上下文见 [[mouse_e10_5_otocyst_development]]。
- 该图谱是"通路域地图"级 feature（spatial_niche），服务于区室先验与配体-受体方向性判断，不替代具体细胞页的 `core_signature`。