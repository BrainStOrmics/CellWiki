---
id: sensory_neuron_drg
type: cell_identity
granularity: cell_type
title: Dorsal Root Ganglion Sensory Neuron
aliases: [DRG sensory neuron, DRG neuron, Dorsal root ganglion neuron, DRGS, Peptidergic nociceptor, Non-peptidergic nociceptor, Neurofilament sensory neuron]
cl_id: CL:0000101
parent: neuron
confused_with: [sympathetic_neuron, satellite_glia, enteric_neuron]
core_signature:
  rna:
    pos: [Ntrk1, Mrgprd, Nefh, Prph, Calca, POU4F1, Sstr2]
    neg: [Chat, Slc18a2, Slc17a6]
  protein:
    pos: [PERIPHERIN, NEUROFILAMENT]
    neg: [CHAT]
---

# Dorsal Root Ganglion Sensory Neuron

> 神经嵴（neural crest）来源的 PNS 初级传入神经元，为 Zeisel 2018 中三类外周神经元之一（另两类为 [[sympathetic_neuron]] 与 [[enteric_neuron]]）；按转录组分为 **peptidergic（8 型）、non-peptidergic（6 型）、neurofilament（3 型）** 三大支。

## Contexts

### Mus musculus · Dorsal Root Ganglion (normal / P12–30)
- **RNA** (`10x Chromium scRNA-seq`, Zeisel 2018 神经系统图谱；CD-1/Swiss 及 `Wnt1-Cre;R26Tomato` 神经嵴报告鼠)[r1]
  - **泛 DRG 感觉神经元**：+POU4F1(Brn3a)[r1], +Prph(peripherin)[r1], +Nefh[r1], +Ntrk1[r1], -Chat[r1], -Slc18a2[r1]；与 CNS 神经元相比 +Slc17a6(VGLUT2) 缺失、且缺乏经典前脑递质程序[r1]
  - **Peptidergic 支（8 型）**：+Calca(CGRP)[r1], +Calcb[r1], +Tac1[r1], +Sstr2[r1], +Ntrk1[r1], +P2rx3[r1]
  - **Non-peptidergic 支（6 型）**：+Mrgprd[r1], +Mrgpra3[r1], +P2rx3[r1], +Ret[r1], lo:Calca[r1]（`Calca-lo` 与 peptidergic 支互为排除门控）[r1]
  - **Neurofilament 支（3 型）**：hi:Nefh[r1], +Nefm[r1], +Nefl[r1], +Prph[r1], 低/无 Calca 与 Mrgprd[r1]（对应本体感受/低阈值机械感觉型，本文未做电生理验证）[r1]
  - **Hox code**：Hox 基因沿头尾轴（rostrocaudal）在 DRG 各水平呈分级表达，保留神经管/神经嵴来源的位置记忆[r1]
- **Spatial** (`RNAscope multiplex ISH`)：用于在组织切片上确认 DRG 神经元分支定位的存在性验证（本文空间验证主体为脑与脊髓，DRG 以外周取材为主）[r1]
- **配对胶质**：卫星胶质 [[satellite_glia]]（SATG1 增殖型 / SATG2 非增殖型）为同一样本中的伴行细胞，须在注释时按 `Slc7a2+/Slc43a3+` 与神经元分开[r1]

## Distinguishing

- **vs [[sympathetic_neuron]]**：交感神经元为 `+Chat` 或 `+Dbh/Slc18a2`（胆碱能/去甲肾上腺素能），DRG 感觉神经元为 `-Slc18a2`、`-Chat`、`+Prph`、`+Pou4f1` 且以 `Ntrk1/Mrgprd/Nefh` 三联划分支[r1]；两者虽同属 PNS（均表达 Hox），但 Hox 谱不同（交感优先 HoxC-cluster）[r1]。
- **vs [[enteric_neuron]]**：肠肌间神经元 `+Slc5a7(Chat 或 Nos1)`、`+Nos1`（nitrergic）或 `+Slc17a6`（ENT7/8）；本页 `-Nos1`、`-Chat`、`-Slc17a6`[r1]。
- **vs CNS 神经元（[[neuron]] 谱系）**：Zeisel 2018 明确把 **PNS（神经嵴来源）与 CNS（神经管来源）神经元在最高层级分开**；DRG 感觉神经元与 CNS 神经元共享泛神经元程序（`Snap25/Syt1`）但缺少后者的 `Slc17a7`/`Gad1`/`Gad2` 分区化递质身份[r1]。
- **vs [[satellite_glia]] / [[schwann_cell]]**：胶质为 `+Sox10`、`-Pou4f1`、`-Prph`，且 DRG 簇中卫星胶质占细胞数比例高，易与小型神经元混淆[r1]。

## Annotation Pitfalls

- **分支命名非单簇对单型**：本页 8 + 6 + 3 = 17 个簇分属三支，引用时必须写明「peptidergic/non-peptidergic/neurofilament」支名，不可只写「DRG 神经元」[r1]。
- **Hox 不可作为感觉/交感判别门控**：两群均有 Hox 表达，仅浓度与 cluster 偏好不同（交感偏向 HoxC）[r1]。
- **外周取材偏置**：Zeisel 2018 未纳入视网膜、嗅上皮、犁鼻器、内耳与前交感（parasympathetic）神经节，因此本页不代表全部 PNS 传入；PNS 神经元总数亦受 10x 液滴法对大直径神经元反转录效率限制[r1]。

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, H., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 数据集：19 个解剖区域、133 个样本、10x Chromium 液滴 scRNA-seq，509,876 个细胞 → 质控后 492,949 → cytograph 保守聚类 **265 簇 / 160,796 个入选细胞**；本文 93% 的簇可用 2 个基因唯一识别、无一需要超过 3 个[r1]。
- 主图谱页：[[mouse_nervous_system_cell_atlas_zeisel2018]]。
- 本页仅记录 Zeisel 2018 的转录组定义；DRG 分支的**电生理/形态学**（C 纤维 vs Aδ/Aβ）对应关系本文未验证，须等待专门 DRG 图谱补录。