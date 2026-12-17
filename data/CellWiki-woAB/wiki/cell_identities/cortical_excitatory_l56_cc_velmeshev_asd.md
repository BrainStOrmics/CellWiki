---
id: cortical_excitatory_l56_cc_velmeshev_asd
type: cell_identity
granularity: cell_type
title: Cortical Layer 5/6 Corticocortical Projection Neuron (L5/6-CC; recurrently ASD-affected, converges with L2/3)
aliases: [L5/6-CC, L5/6 cortico-cortical projection neuron, L56-CC, L5/6 CC neuron, Cortico-cortical projection neuron (ASD), Upper-and-deep layer intratelencephalic-like projection neuron]
cl_id: CL:0002609
parent: cortical_excitatory_pseudolineage
confused_with: [cortical_excitatory_l56_cf_velmeshev_epilepsy, cortical_excitatory_l23_velmeshev_asd, cortical_excitatory_l5_hs3st5_pcp4, cortical_excitatory_l6_htr2c_tle4]
core_signature:
  rna:
    pos: [SLC17A7]
    neg: [GAD1, GAD2]
---

# Cortical Layer 5/6 Corticocortical Projection Neuron (L5/6-CC)

> 人类新皮层**深层（L5/6）中以皮层–皮层（cortico-cortical, CC）投射为轴的谷氨酸能神经元**。它是与 [[cortical_excitatory_l23_velmeshev_asd]] 一并**跨 ASD 患者反复受累**的群体 —— ASD 分子病理**收敛于皮层–皮层投射神经元**的核心证据；与之对照，同类深层的皮层下投射群（[[cortical_excitatory_l56_cf_velmeshev_epilepsy]]）**不被 ASD DEG 富集**。

## Contexts

### Homo sapiens · Prefrontal cortex (ASD / snRNA-seq, post-mortem)
- **RNA** (`10x snRNA-seq`, 15 ASD / 16 control，41 份标本，PFC + ACC，4–22 岁；见 [[asd_cortex_postmortem_snrna_velmeshev2019]]): +SLC17A7[r1], -GAD1[r1], -GAD2[r1]
- **跨患者反复受累（recurrently altered）**：`[r1]` 明确列出 **L2/3 兴奋性神经元 + L5/6 皮层–皮层投射神经元**为跨 ASD 患者反复受影响的群体[r1]（见 [[asd_developmental_lineage_cascade_model]]）
- **不被列为 DEG 负担 top 3**：最大的 DEG 负担分别落在 L2/3、L4 与 microglia（见 [[asd_cell_type_specific_degs_513]]）[r1] —— 「反复受累」与「DEG 数目最大」是两个独立判据，不可互换
- **收敛论**：CC 与 L2/3 的并行受累支持「ASD 病理收敛于**皮层–皮层投射**通路」；同一深层的 **corticofugal（CF）**群不参与该富集[r1]
- **不携带癫痫共病签名**：ASD 队列内的**惊厥共病相关** DEG 富集于 **CF** 群与 [[cortical_interneuron_pvalb_velmeshev_epilepsy]]，而非本页[r1]；ASD 与散发癫痫仅共享 10% 的细胞类型特异 DEG（L2/3 侧 20%）[r1]（见 [[asd_vs_sporadic_epilepsy_deg_dissociation]]）
- **谱系聚类**：ASD-vs-对照 fold change 的层次聚类把细胞类型**按发育谱系分组**，提示胎儿期基因调控扰动逐级放大为成熟胞型特异病理[r1]

### Homo sapiens · Anterior cingulate cortex (ASD / snRNA-seq, post-mortem)
- **RNA** (`10x snRNA-seq`): *inherits Prefrontal cortex (ASD / snRNA-seq, post-mortem)* —— 跨患者受累与 CC/CF 二分均在 PFC + ACC 合并分析中给出；**PFC vs ACC 的区域特异 DEG 差异**落在神经元分化/迁移程序（与 L2/3、L4、中间神经元共享该主题）[r1]

### Homo sapiens · Prefrontal cortex (sporadic epilepsy comparator, post-mortem)
- **RNA** (`10x snRNA-seq`, 8 例散发癫痫 PFC + 7 例年龄匹配对照，21,984 nuclei): 癫痫共病相关变化富集于 **[[cortical_excitatory_l56_cf_velmeshev_epilepsy]]** 与 PV 中间神经元；本页**未**被列为该富集群体[r1] —— 即本页的 ASD 信号更可能属**原发致病**而非惊厥活动后果[r1]

## Distinguishing

- **vs [[cortical_excitatory_l56_cf_velmeshev_epilepsy]]**：同处 L5/6、同属谷氨酸能投射神经元，**判别轴是投射靶向（CC vs CF）**：本页 CC = ASD DEG 反复受累侧；CF = **不被 ASD DEG 富集**、而富集**癫痫共病**相关 DEG[r1]。这是本库 ASD-vs-癫痫解离的细胞学基础。
- **vs [[cortical_excitatory_l23_velmeshev_asd]]**：L2/3 携带**最大 DEG 负担**且为 ADI-R 严重度预测群体（P < 0.05）；本页与 L2/3 的**共同点**是跨患者反复受累[r1]。两者在**层**与**负担/严重度**两个轴上均不同，不可互替。
- **vs [[cortical_excitatory_l5_hs3st5_pcp4]] / [[cortical_excitatory_l6_htr2c_tle4]]**：后两者为成人 snDrop-seq 图的**层内 marker 轴**（`HS3ST5`↔`PCP4`；`HTR2C`/`TLE4`）[r2]；`[r1]` 的分层逻辑是**投射靶向（CC vs CF）**而非 `HS3ST5`/`PCP4`/`HTR2C`/`TLE4` 极性 —— 两套体系**不得互相回填**（[r2] 页亦已注明其未作 CC/CF 划分）。
- **vs [[cortical_excitatory_l4_velmeshev_asd]]**：L4 的 DEG 负担居神经元第二但不在「反复受累」名单中，也不进入 CC/CF 二分[r1]。
- **vs 抑制性亚型**：本页 `-GAD1/-GAD2`；`GAD1` 为抑制性神经元泛门控[r1]。

## Annotation Pitfalls

- **CC vs CF 不是 marker 轴**：`[r1]` 用**投射靶向**（皮层–皮层 vs 皮层下）区分 L5/6 的两半，页面**不得**补写 `FEZF2`/`BCL11B`/`SATB2` 等常见投射类 TF 门控 —— 这些基因在 `[r1]` 中未报告极性（本页 `core_signature` 因此仅收录 `+SLC17A7` 与抑制性排除项）。
- **「反复受累」≠「DEG 最多」**：本页**不在** DEG 负担排序的 top 3（L2/3 → L4 → microglia）[r1]；把「反复受累」写成「最大的 DEG 负担」是常见误引。
- **不得据「收敛」推断细胞数变化**：`[r1]` 的组成学只有**原浆性星形胶质细胞密度升高（ISH 验证）**；L5/6-CC 的结论是**分子层面**的跨患者复现性，非比例变化[r1]。
- **核内 dropout**：核数据 DEG 效应量系统小于 bulk，作者归因于 snRNA-seq dropout[r1]（见 [[nuclear_cytoplasmic_asd_deg_concordance]]）—— 单核阴性不构成排除证据，按簇级聚合判读。
- **17% 法则**：仅 17% 的 DEG 是经典细胞类型 marker[r1] —— ASD 的 L5/6-CC 信号来源是泛表达基因的疾病态扰动，不是层身份丢失。
- **DEG 数 ≠ 深度**：DEG 数与每类细胞表达基因数无相关（r = 0.27, P = 0.3），且 ASD 与对照的 per-cell-type 基因数一致[r1]。
- **惊厥共病的归因方向**：约 50% ASD 患者有惊厥史；本页被判「非癫痫共病富集」依赖 `[r1]` 的散发癫痫对照 —— 引用时必须同时给出该对照，否则「原发致病」的措辞无依据[r1]。
- **分层体系未对接**：`[r1]` 未报告 `RORB`/`HS3ST5`/`PCP4`/`HTR2C`/`TLE4` 等分层 marker 极性；本页与 [r2] 的 `ExL56` 表观组名称相近但**无对齐证据**，禁止互套。

## References

- [r1] Velmeshev, D., Schirmer, L., Jung, D., Haeussler, M., Perez, Y., Mayer, S., ... & Kriegstein, A. R. (2019). Single-cell genomics identifies cell type–specific molecular changes in autism. Science, 364(6441), 685-689. 10.1126/science.aav8130 | year: 2019 | if: 44.7 | weight: 41.2
- [r2] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[asd_cortex_postmortem_snrna_velmeshev2019]]；`parent = cortical_excitatory_pseudolineage`（谱系层级借用）。
- **本体借用**：`cl_id = CL:0002609`（cortical projection neuron）仅作本体层级锚定；[r1] 的名称 `L5/6-CC` 已收入 `aliases`。
- **`core_signature` 极简的原因**：`[r1]` 只给出投射靶向的群名与泛谷氨酸能程序，未给出 CC 特异的 marker 极性 —— 遵循「严禁脱离文献常识外推补全」的铁律，本页不补写 `FEZF2`/`BCL11B`。
- **与 CF 页成对**：本页与 [[cortical_excitatory_l56_cf_velmeshev_epilepsy]] 是**同一深层分裂出的两个互补页**；ASD 反复受累（CC）与癫痫共病富集（CF）**并行保留**，两页各引 [r1]，不构成矛盾（对照轴为「投射靶向 × 惊厥共病」）。
- 待补：CC/CF 的分子 marker 极性（需要能区分两群的 DEG 或原位探针）；L5/6-CC 的 DEG 具体名单（`[r1]` 中未逐基因列出，Data S4 可查）；L5/6-CC 与 [[asd_developmental_lineage_cascade_model]] 归cluster 的对应节点。