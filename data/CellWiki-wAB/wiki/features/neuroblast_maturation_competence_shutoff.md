---
id: neuroblast_maturation_competence_shutoff
type: feature
feature_kind: program
title: "Neuroblast Maturation Program — Progression & Loss of Shh/Wnt/Fgf/Notch Competence"
aliases: [otic neuroblast maturation vector, PC1 neuroblast trajectory, competence shutoff program, C1-C3 maturation communities]
modalities: [rna]
key_cells: [otic_neuroblast_early, otic_neuroblast_late, otic_prosensory_precursor]
---

# Neuroblast Maturation Program: Progression & Loss of Shh/Wnt/Fgf/Notch Competence

> E10.5 小鼠耳囊神经母细胞的**一维成熟程序**：以 PC1（22.28% 变异）为时间轴、以共表达网络社区 C1→C2→C3 为阶段，从 *Neurog1*-high 脱层祖细胞走向 *Neurod1*+/*Isl1*+ 迁移神经母细胞；伴随 Shh / Wnt / Notch / Fgf 四条通路**响应能力（competence）的顺序关闭**，而非通路本身的消失。

## Composition / Mapping

### 成熟轴的建立

- **载体**：以 92 个信息基因（参考与阴性对照已剔除）的 `Log2Ex` 计算**两两 Pearson 相关**，经二分谱图划分 + 单链层次聚类得到双聚类；PCA 的 **PC1 单独解释 22.28%** 变异（PC1+PC2 = 35.12%），在 115 个神经母细胞（B1+B3）中按成熟时序排列[r1]。
- **社区阶段**：Girvan–Newman 共表达网络社区给出 **C1（纯早期 B1）→ C2（过渡态）→ C3（纯晚期 B3）**，与 PC1 向量一致[r1]。
- **早端（→ [[otic_neuroblast_early]]）**：*Neurog1* 阳性率 93.3%，伴 *Fgf3*/*Fgf8*/*Fgf10*、*Hes5*、*Notch1*、*Six1*、*Acvr2a*，以及 *Bdnf*/*Ntf3*[r1]。
- **晚端（→ [[otic_neuroblast_late]]）**：*Neurod1*、*Isl1*（C3 相对 C1 **上升约 20 倍**）、*Eya2*、*Neurog2*、*Fzd10*、*Jag2*；*Neurod1* 与 *Oc90* 近乎互斥[r1]。
- **渐变刻度**：*Neurog1* 阳性率沿 C1→C3 下降约 3 倍（93.3% → 65.9% → 50.0%）；前感觉基因 *Lfng*（下降最快）、*Jag1*、*Sox2* 进行性下调；*Ntf3*/*Bdnf* 在早端出现、晚端丢失[r1]。

### 四通路 competence 关闭（本程序的核心读出）

- **Shh 转导关闭**：耳囊与神经母细胞**均不表达 *Shh* 配体**，但 *Smo*、*Ptc2*、*Gli3* 在晚期神经母细胞中下降 → 晚期细胞为 **Shh-**不响应** 状态[r1]。
- **Wnt 响应关闭**：不表达 Wnt 配体；*Frizzled* 家族与 *Axin2* 随成熟下降 → 允许性的 Wnt 响应丧失（与 *Shh*−/− 表型相容的解读）[r1]。
- **Notch 组件关闭**：*Dll1*、*Jag1*、*Notch2*、*Hes1*、*Hes5*、*Hey2* 下降；仅 *Jag2*/*Hey1* 在晚端小幅上升[r1]。
- **Fgf 信号重排**：从"配体高 / 拮抗子低"转变为完全关闭 —— *Spry2* 上升、*Fgfr1* 下降（配体 *Fgf3/8/10* 早端高）[r1]。
- **Tgfβ 轴重排**：*Noggin* 早期→晚期**崩塌**、*Acvr2b* 下降、*Bmpr2* 上升（受体亚基切换）[r1]。

## Cross-modal Behavior

- **读出 modality 单一**：全部结论来自单细胞微流控 qRT-PCR 的 `Log2Ex`（见 [[scrna_high_throughput_qrtpcr]]）；无蛋白/染色质/空间模态，无原位验证[r1]。
- **"时空"为计算反演**：解离抹除空间信息，PC1 轴的"时间"语义来自 marker 梯度的重排与成熟的解剖学先后（脱层 E9.5–E11），不是真实时间序列采样[r1]。
- **零下限效应**：未检出置零使"共同缺失"相关升高；competence 关闭信号（*Smo*/*Ptc2*/*Gli3*、*Fzd*/*Axin2* 下行）在一定程度上会被共缺失相关性放大，须以阳性细胞比例复核[r1]。

## Specificity & Pitfalls

- **PC1 ≠ 纯时间**：原作者明确提示 PC1 混入**可能的谱系分歧**（前庭 vs 螺旋神经节）；晚端 *Foxg1*/*Jag2* 的分裂提示早期前庭/螺旋差异，作者标注为**推测性**，不可当定论[r1]。
- **"competence 关闭"不是"通路不表达"**：关闭的是**转导/效应组件**（*Smo*/*Ptc2*/*Gli3*、*Fzd*/*Axin2*、Notch 受体与效应子）；处在前感觉池（[[otic_prosensory_precursor]]）的上皮细胞仍活跃维持 Notch 侧向诱导与 Shh 转导，两者不可混为一谈[r1]。
- **阴性判定陷阱**：耳囊内 *Shh* 与 Wnt 配体**本就不表达**，因此"检测不到配体"不能作为该轴关闭的证据；只有转导分子下行才算[r1]。
- **晚期 vs 早期辨别的首选**：用 *Neurog1*（早）vs *Isl1*/*Neurod1*/*Fzd10*/*Jag2*（晚）；*Neurod1* 在两端**均高**（不能单独区分阶段），只能用于排除 *Oc90*+ 耳囊上皮[r1]。
- **早期标志不能跨区室外推**：*Fgf8*/*Fgf10*/*Hes5* 亦高表达于前感觉池（B2a）；用它们判"早期神经母细胞"须同时要求 *Neurog1*+ 与 *Oc90*/*Lfng* 低[r1]。
- **连续轴 vs 离散双聚类**：C1/C2/C3 是相关网络的离散切分，PC1 是连续量；把 C2 视作"独立细胞类型"会重复计入过渡细胞[r1]。

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Benner, C. W., Faridi, R., Wu, H., ... & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. 10.1016/j.cell.2014.03.036 | year: 2014 | if: 45.5 | weight: 39.5

## Notes

- 分析链路：[[scrna_high_throughput_qrtpcr]] → [[biclustering_bipartite_spectral]]（A1/A2 与 B1–B6）→ 社区 C1–C3 → PC1 成熟向量。
- 上下文：[[mouse_e10_5_otocyst_development]]；区室先验：[[otic_octant_spatial_signaling_map]]。
- 该程序是**状态/轨迹级** feature（program），用于阶段判别与 competence 判读，不替代 [[otic_neuroblast_early]] / [[otic_neuroblast_late]] 页的门控定义。