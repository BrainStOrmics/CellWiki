---
id: cortical_excitatory_l56_cf_velmeshev_epilepsy
type: cell_identity
granularity: cell_type
title: Cortical Layer 5/6 Corticofugal Projection Neuron (L5/6-CF; NOT enriched for ASD DEGs, enriched for epilepsy-comorbidity DEGs)
aliases: [L5/6-CF, L5/6 corticofugal projection neuron, L56-CF, L5/6 CF neuron, Corticofugal projection neuron (epilepsy-comorbidity enriched), Subcerebral-projection neuron]
cl_id: CL:0002609
parent: cortical_excitatory_pseudolineage
confused_with: [cortical_excitatory_l56_cc_velmeshev_asd, cortical_excitatory_l5_hs3st5_pcp4, cortical_excitatory_l6_htr2c_tle4, cortical_excitatory_l23_velmeshev_asd]
core_signature:
  rna:
    pos: [SLC17A7]
    neg: [GAD1, GAD2]
---

# Cortical Layer 5/6 Corticofugal Projection Neuron (L5/6-CF)

> 人类新皮层**深层（L5/6）中以皮层下（corticofugal, CF）靶向为轴的谷氨酸能投射神经元**。它是 ASD 队列中**唯一被明确排除在 ASD DEG 反复富集之外**的兴奋性群体：**不被 ASD DEG 富集**，反而富集**惊厥共病（seizure-comorbidity）相关** DEG —— 与 [[cortical_interneuron_pvalb_velmeshev_epilepsy]] 共同构成 ASD 与散发癫痫的**分子解离**基础。

## Contexts

### Homo sapiens · Prefrontal cortex (ASD / snRNA-seq, post-mortem)
- **RNA** (`10x snRNA-seq`, 15 ASD / 16 control，41 份标本，PFC + ACC，4–22 岁；见 [[asd_cortex_postmortem_snrna_velmeshev2019]]): +SLC17A7[r1], -GAD1[r1], -GAD2[r1]
- **不被 ASD DEG 富集**：跨 ASD 患者反复受累的是 **L2/3 + [[cortical_excitatory_l56_cc_velmeshev_asd]]**；**L5/6-CF 明确不在其列**[r1]（见 [[asd_developmental_lineage_cascade_model]]）
- **被惊厥共病富集**：ASD 队列内的**癫痫/惊厥共病相关** DEG 富集于**本页与 [[cortical_interneuron_pvalb_velmeshev_epilepsy]]**[r1] —— 这是「ASD 分子改变主要是原发致病、而非惊厥活动伪影」这一结论的**反向对照臂**[r1]
- **解离的定量口径**：ASD 与散发癫痫（8 例 PFC + 7 例年龄匹配对照，21,984 nuclei）只共享 **10%** 的细胞类型特异 DEG，L2/3 神经元侧为 **20%**[r1]；**ASD-only DEG** 富集于突触传递、axon guidance 与脑发育[r1]（见 [[asd_vs_sporadic_epilepsy_deg_dissociation]]）
- **共病负担是队列级混杂**：约 **50%** 的 ASD 患者有惊厥史 —— 若不设该对照臂，CF 侧的 DEG 会被一并误读为 ASD 主程序[r1]

### Homo sapiens · Anterior cingulate cortex (ASD / snRNA-seq, post-mortem)
- **RNA** (`10x snRNA-seq`): *inherits Prefrontal cortex (ASD / snRNA-seq, post-mortem)* —— CC/CF 二分在 PFC + ACC 合并分析中给出；**PFC vs ACC 区域特异 DEG 差异**富集于神经元分化/迁移（与 L2/3、L4、中间神经元同主题）[r1]

### Homo sapiens · Prefrontal cortex (sporadic epilepsy comparator, post-mortem)
- **RNA** (`10x snRNA-seq`, 散发癫痫 8 例 + 年龄匹配对照 7 例，21,984 nuclei): 散发癫痫**自身**的细胞类型特异 DEG 与本页富集的「ASD 队列内惊厥共病签名」在同一解剖群体（L5/6-CF + PV 中间神经元）上重叠[r1] —— 即本页读出的是**共病轴**而非 ASD 主程序轴[r1]

## Distinguishing

- **vs [[cortical_excitatory_l56_cc_velmeshev_asd]]**：同处 L5/6、同属谷氨酸能投射神经元，**判别轴是投射靶向（CF vs CC）**。CC = 跨 ASD 患者反复受累侧；**本页 CF = 不被 ASD DEG 富集、而富集惊厥共病 DEG**[r1]。两页并列即「ASD 主程序 vs 惊厥共病程序」的细胞学二分。
- **vs [[cortical_excitatory_l23_velmeshev_asd]] / [[cortical_excitatory_l4_velmeshev_asd]]**：L2/3 与 L4 为 DEG 负担 top 2（下调主导，`STX1A`/`SYN2`/`NRXN1` + `TCF25`/`SOX5`/`RBFOX3`）；本页**未**进入该负担排序[r1]。
- **vs [[cortical_interneuron_pvalb_velmeshev_epilepsy]]**：PV 中间神经元与本页**同为**惊厥共病富集群体，但为 `GAD1/GAD2+` 抑制性；本页 `-GAD1/-GAD2`[r1]。二者合起来才是完整的共病签名（兴奋性 + 抑制性各一支）。
- **vs [[cortical_excitatory_l5_hs3st5_pcp4]] / [[cortical_excitatory_l6_htr2c_tle4]]**：后两者是成人 snDrop-seq 图的层内 marker 轴（`HS3ST5`↔`PCP4`；`HTR2C`/`TLE4`）[r2]，且已明记**未作 intratelencephalic vs corticofugal 划分**；本页的 CF/CC 轴与 `HS3ST5`/`PCP4`/`HTR2C`/`TLE4` **无对齐证据**，不得互相回填。

## Annotation Pitfalls

- **本页的核心陷阱：把 CF 的 DEG 当作 ASD 主程序**。`[r1]` 明确 L5/6-CF **不被 ASD DEG 富集**；其富集的是**惊厥共病**轴[r1]。任何「L5/6-CF 在 ASD 中显著改变」的表述都必须附「(惊厥共病相关)」限定。
- **CF vs CC 不是 marker 轴**：`[r1]` 以**投射靶向**而非 marker 极性区分两群 —— 页面不得补写 `FEZF2`/`BCL11B`/`SATB2`/`CRYM` 等常见投射类 TF 门控（`core_signature` 因此仅收录 `+SLC17A7` 与抑制性排除项）。
- **惊厥共病不是「伪影」而是「可分离轴」**：结论的正确形式是「约 50% 患者有惊厥史，但 ASD-only DEG（突触传递/axon guidance/脑发育）在共享率 10% 之外仍成立」，即**多数 ASD 分子改变是原发致病**；不可简写为「惊厥解释了 CF 的信号，所以 CF 与 ASD 无关」[r1]。
- **共病富集的统计口径**：共病映射是「**ASD 队列内**按惊厥史分层的 DEG 富集」，与「ASD vs 散发癫痫队列的 DEG 共享率（10% / L2/3 20%）」是两个不同指标 —— 引用时须注明所用口径[r1]。
- **核内 dropout**：核数据 DEG 效应量系统小于 bulk，作者归因于 snRNA-seq dropout[r1]（见 [[nuclear_cytoplasmic_asd_deg_concordance]]）—— 单核阴性不构成排除证据。
- **17% 法则与 DEG 数 ≠ 深度**：仅 17% 的 DEG 是经典细胞类型 marker；DEG 数与每类细胞表达基因数无相关（r = 0.27, P = 0.3），且 ASD 与对照的 per-cell-type 基因数一致[r1]。
- **细胞数/比例不随本结论变化**：`[r1]` 的组成学显著项只有原浆性星形胶质细胞密度升高（ISH 验证）[r1] —— 不得据「CF 富集共病」推断 L5/6-CF 的比例变化。
- **命名一致性**：不同文献对 corticofugal 群会用 subcerebral / pyramidal-tract / L5B 等名；页面一律以 `[r1]` 的 `L5/6-CF` 为准，禁止与 [r2] 的 `Ex5a/Ex5b` 互换。

## References

- [r1] Velmeshev, D., Schirmer, L., Jung, D., Haeussler, M., Perez, Y., Mayer, S., ... & Kriegstein, A. R. (2019). Single-cell genomics identifies cell type–specific molecular changes in autism. Science, 364(6441), 685-689. 10.1126/science.aav8130 | year: 2019 | if: 44.7 | weight: 41.2
- [r2] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[asd_cortex_postmortem_snrna_velmeshev2019]]；`parent = cortical_excitatory_pseudolineage`（谱系层级借用）。
- **本体借用**：`cl_id = CL:0002609`（cortical projection neuron）仅作本体层级锚定；`[r1]` 的群名 `L5/6-CF` 已收入 `aliases`。
- **`id` 后缀说明**：本页 `id` 以 `velmeshev_epilepsy` 结尾，因该群的**唯一定位信号是惊厥共病富集**（ASD 侧为阴性富集）—— 与 [[cortical_excitatory_l56_cc_velmeshev_asd]] 的 `asd` 后缀构成对照。
- **`core_signature` 极简的原因**：`[r1]` 只给出投射靶向的群名与泛谷氨酸能程序，未给出 CF 特异的 marker 极性 —— 遵循「严禁脱离文献常识外推补全」，不补写 `FEZF2`/`BCL11B`。
- **与 CC 页成对（非矛盾）**：ASD 反复受累（CC）与惊厥共病富集（CF）是**两个互补对照臂**，两页各引 [r1] 并行保留；已在 `contradictions.md` 记录该「对照轴差异」说明。
- 待补：CF 群的惊厥共病 DEG 具体名单（Data S4 可查）；CF/CC 的分子 marker 极性；本页与 [[asd_vs_sporadic_epilepsy_deg_dissociation]] 中 10%/20% 共享率的逐基因复算。