---
id: sympathetic_neuron
type: cell_identity
granularity: cell_type
title: Sympathetic Ganglion Neuron
aliases: [Sympathetic neuron, Sympathetic ganglion cell, Noradrenergic sympathetic neuron, Cholinergic sympathetic neuron, Sympathoadrenal-lineage neuron]
cl_id: CL:0000107
parent: neuron
confused_with: [sensory_neuron_drg, enteric_neuron, satellite_glia]
core_signature:
  rna:
    pos: [Dbh, Th, Slc18a2, Slc6a2, Phox2b, Hoxc6, Chat, Ret]
    neg: [Prph, Calca, Nos1]
  protein:
    pos: [TYROSINE-HYDROXYLASE, DOPAMINE-BETA-HYDROXYLASE]
    neg: [PERIPHERIN, CHAT]
  chromatin:
    motifs: [PHOX2B, ASCL1]
---

# Sympathetic Ganglion Neuron

> 神经嵴来源的 PNS 传出（节后自主）神经元，Zeisel 2018 中分为 **2 个胆碱能型 + 5 个去甲肾上腺素能型（共 7 型）**；转录组与 Furlan et al. 2016 的交感神经节图谱一致，且**优先表达 HoxC-cluster** 基因。

## Contexts

### Mus musculus · Sympathetic Ganglion (normal / P12–30)
- **RNA** (`10x Chromium scRNA-seq`, Zeisel 2018；含 `Wnt1-Cre;R26Tomato` 神经嵴报告鼠标记 PNS 细胞)[r1]
  - **泛交感神经元**：+Phox2b[r1], +Dbh[r1], +Th[r1], +Slc18a2(VMAT2)[r1], +Slc6a2(Net)[r1], -Prph[r1], -Calca[r1]（与 [[sensory_neuron_drg]] 的三支互为排除）[r1]
  - **Noradrenergic 支（5 型）**：hi:Dbh[r1], +Th[r1], +Slc18a2[r1], +Slc6a2[r1]（去甲肾上腺素合成/装载/再摄取三联）[r1]
  - **Cholinergic 支（2 型）**：+Chat[r1], +Slc5a7(CHT1)[r1], lo:Dbh[r1], 保留 +Th 但去甲肾上腺素能效应程序下调（对应汗腺/血管胆碱能交感神经元型）[r1]
  - **Hox code**：**优先表达 HoxC-cluster 基因**（不同于 DRG 的跨 cluster 分级 Hox 模式）[r1]
  - **与既有图谱的一致性**：Zeisel 2018 的交感簇与 Furlan et al. 2016 的 7 型交感神经元划分对应（本文以随机森林/SVM 标签转移与 139 个既往簇比对，总一致率 98%）[r1]
- **配对胶质**：同一样本中的卫星胶质 [[satellite_glia]]（SATG1 增殖型 / SATG2 非增殖型；`Slc7a2+ Slc43a3+ Slc27a1+`）与交感神经元伴行，注释时须分开[r1]
- **Spatial** (`RNAscope` / 原位验证)：本文的空间验证主体为脑与脊髓；交感神经节以外周取材+簇水平 marker 判定为主[r1]

## Distinguishing

- **vs [[sensory_neuron_drg]]**：感觉神经元 `+Prph`、`+Calca`、`+Ntrk1/Mrgprd/Nefh` 三支划分、`-Dbh`、`-Slc18a2`；交感神经元 `+Dbh/+Th/+Slc18a2/+Slc6a2/+Phox2b`、`-Prph`[r1]。
- **vs [[enteric_neuron]]**：肠肌间神经元以 `Nos1`（nitrergic）或 `Chat/Slc5a7`（cholinergic）为递质身份，并可见 `Slc17a6`(VGLUT2) 共表达（ENT7/8）；一般不表达 `Dbh/Slc6a2`，也无 `Phox2b` 依赖的去甲肾上腺素能三联[r1]。
- **vs CNS 神经元（[[neuron]] 谱系）**：Zeisel 2018 在最高层级把 **PNS（神经嵴）与 CNS（神经管）神经元分开**；交感簇缺少 CNS 的 `Slc17a7`/`Slc17a6` 谷氨酸能程序与 `Gad1/Gad2` GABA 能程序[r1]。
- **vs [[satellite_glia]] / [[schwann_cell]]**：胶质 `+Sox10`、`-Phox2b`、`-Dbh`；卫星胶质在交感与 DRG 样本中均为高比例伴行群体[r1]。

## Annotation Pitfalls

- **胆碱能 vs 去甲肾上腺素能不是「有/无 Th」**：两型均可保留 `Th`，判别应联合 `Chat/Slc5a7` 与 `Dbh/Slc18a2/Slc6a2` 的**极性对比**，而非单一 `Th` 阳性[r1]。
- **HoxC 不可外推为泛 PNS 特征**：只有交感簇优先 HoxC-cluster；DRG 为跨 cluster 分级、肠神经为迷走（主）+ 胸段（次）来源的 Hox code[r1]。
- **未纳入交感觉节**：Zeisel 2018 明确省略 parasympathetic 神经节，故本页不代表副交感 PNS 传出神经元[r1]。
- **大直径神经元捕获偏置**：10x 液滴法对交感神经元（胞体较大）存在效率偏置，簇比例不等于体内比例[r1]。

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, H., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 主图谱页：[[mouse_nervous_system_cell_atlas_zeisel2018]]。
- 本文的簇标签经由 random forest（82% precision/recall）分配、major class 由 SVM 判定，并与此前 139 个簇做一致性比对（84% 完全一致 / 14% 近似 / 2% 不一致）[r1]。
- 待补：交感神经系统在体投射亚型（如支配特定靶器官的簇）与电生理验证。