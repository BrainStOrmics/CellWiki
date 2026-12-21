---
id: cortical_excitatory_l23_velmeshev_asd
type: cell_identity
granularity: cell_type
title: Cortical Layer 2/3 Excitatory Neuron (ASD snRNA-seq; largest DEG burden, synaptic/TF down-regulation, ADI-R severity predictive)
aliases: [L2/3 excitatory neuron, L2_3 Ex, Layer 2/3 excitatory neuron (ASD), ASD L2/3 excitatory neuron, ExL23 (ASD cortex), L2/3 glutamatergic neuron]
cl_id: CL:0002609
parent: cortical_excitatory_pseudolineage
confused_with: [cortical_excitatory_l4_velmeshev_asd, cortical_excitatory_l56_cc_velmeshev_asd, cortical_excitatory_l34_rorb_eya4, cortical_interneuron_vip_velmeshev_asd]
core_signature:
  rna:
    lo: [STX1A, SYN2, NRXN1, TCF25, SOX5, RBFOX3]
    pos: [SLC17A7]
    neg: [GAD1, GAD2]
---

# Cortical Layer 2/3 Excitatory Neuron (ASD)

> 人类新皮层**浅层（L2/3）谷氨酸能投射神经元**，在 15 例 ASD（无智力障碍）post-mortem PFC/ACC 核转录组中携带**全图谱最大的 ASD 差异表达负担**：突触基因 `STX1A`/`SYN2`/`NRXN1` 与转录因子 `TCF25`/`SOX5`/`RBFOX3` **一致下调**。该群与 [[microglia_asd_activated_velmeshev]] 一并是**临床严重度（ADI-R）的最佳预测群体**。

## Contexts

### Homo sapiens · Prefrontal cortex (ASD / snRNA-seq, post-mortem)
- **RNA** (`10x snRNA-seq`, 15 ASD / 16 control，41 份标本，PFC + ACC，4–22 岁；见 [[asd_cortex_postmortem_snrna_velmeshev2019]]): -STX1A[r1], -SYN2[r1], -NRXN1[r1], -TCF25[r1], -SOX5[r1], -RBFOX3[r1], +SLC17A7[r1], -GAD1[r1], -GAD2[r1]
- **DEG 负担排序第一**：以**降采样、平衡化**（downsampled, balanced）分析确定 —— L2/3 兴奋性神经元 ASD DEG 数**居 17 类细胞之首**，其后为 [[cortical_excitatory_l4_velmeshev_asd]]（第二）与 [[microglia_asd_activated_velmeshev]]（第三）[r1]
- **方向性**：**top 神经元 DEG 以「下调」为主**（L2/3 兴奋性神经元与 [[cortical_interneuron_vip_velmeshev_asd]] 同属下调主导）；与之对照，top **非神经元** DEG 为**上调**（原浆性星形胶质细胞、microglia）[r1]
- **突触程序**：`STX1A`（syntaxin-1A）、`SYN2`（synapsin-2）、`NRXN1`（neurexin-1）下调[r1]
- **转录因子程序**：`TCF25`、`SOX5`、`RBFOX3`（NeuN）下调[r1]
- **SFARI 富集**：513 个 ASD DEG 中 75 个（13%）落入 851 基因 SFARI 列表（P = 1.9 × 10⁻¹⁷）；SFARI 基因在 **L2/3 与 L4 兴奋性神经元中过表达最显著**，其次为 VIP 与 SST 中间神经元[r1]（见 [[asd_cell_type_specific_degs_513]]）
- **临床严重度**：按患者排序的 **ADI-R 综合评分**与患者层面 DEG 变化相关，**L2/3 兴奋性神经元与 microglia 最具预测性（P < 0.05）**[r1]（见 [[asd_adi_r_severity_deg_correlation]]）
- **跨患者可复现性**：L2/3 兴奋性神经元与 [[cortical_excitatory_l56_cc_velmeshev_asd]] 为**跨 ASD 患者反复受累**的群体 —— 支持 ASD 病理**收敛于皮层–皮层投射神经元**[r1]（见 [[asd_developmental_lineage_cascade_model]]）
- **区域特异（PFC vs ACC）**：L2/3、L4 与中间神经元的 PFC-ACC DEG **不同**，富集于**神经元分化与细胞迁移**程序[r1]

### Homo sapiens · Anterior cingulate cortex (ASD / snRNA-seq, post-mortem)
- **RNA** (`10x snRNA-seq`): *inherits Prefrontal cortex (ASD / snRNA-seq, post-mortem)* —— 同群同轴；**PFC vs ACC 的差异仅在区域特异 DEG 层面**（见上），`STX1A`/`SYN2`/`NRXN1` + `TCF25`/`SOX5`/`RBFOX3` 为该群体轴，跨两区共享[r1]

### Homo sapiens · Prefrontal cortex (sporadic epilepsy comparator, post-mortem)
- **RNA** (`10x snRNA-seq`, 8 例散发癫痫 PFC + 7 例年龄匹配对照，21,984  nuclei): 癫痫仅共享 ASD 细胞类型特异 DEG 的 **10%**，以及 **L2/3 神经元 DEG 的 20%**[r1] —— 即 L2/3 的 ASD 程序**大部分不可由癫痫活动解释**；癫痫共病相关变化转而富集于 [[cortical_excitatory_l56_cf_velmeshev_epilepsy]] 与 [[cortical_interneuron_pvalb_velmeshev_epilepsy]][r1]（见 [[asd_vs_sporadic_epilepsy_deg_dissociation]]）

## Distinguishing

- **vs [[cortical_excitatory_l4_velmeshev_asd]]**：二者共享同一下调程序（`STX1A`/`SYN2`/`NRXN1` + `TCF25`/`SOX5`/`RBFOX3`），**层归属是唯一判别轴**；本页 DEG 负担**居首**、L4 居次[r1]。**L4 的频率在两皮层区间不同**，故 L2/3 vs L4 的比例比较必须按取脑区追踪（见 [[cortical_excitatory_l4_velmeshev_asd]]）[r1]。
- **vs [[cortical_excitatory_l56_cc_velmeshev_asd]]**：L5/6-CC 为**跨患者 Recurrently affected 的另一极**，与 L2/3 共同构成皮层–皮层投射收敛证据；但 L5/6-CC **不在 DEG 负担排序的 top 3**，也不被列为 ADI-R 严重度预测群体[r1]。
- **vs [[cortical_excitatory_l56_cf_velmeshev_epilepsy]]**：L5/6 皮层下（corticofugal）投射神经元**未被 ASD DEG 富集**，其富集的是**癫痫共病相关** DEG[r1] —— 兴奋性谱系内部即已分化为「ASD 主程序（L2/3-CC 侧）」与「癫痫共病程序（CF 侧）」两极。
- **vs [[cortical_excitatory_l34_rorb_eya4]] / [[cortical_excitatory_l5_hs3st5_pcp4]]**：后两者是成人 snDrop-seq 图（BA17 + BA6/9/10）的**层内 marker 轴**（`RORB` / `HS3ST5`↔`PCP4`）[r2]；本页为 ASD 队列的**层组级**注释，`[r1]` **未报告** `RORB`/`HS3ST5`/`PCP4` 极性 —— 两套层标记体系**不得互相回填**。
- **vs [[cortical_interneuron_vip_velmeshev_asd]]**：VIP 中间神经元亦为下调主导的 top 神经元 DEG 群体且 SFARI 富集（排在 L2/3 与 L4 之后），但为 `GAD1/GAD2+`；本页 `-GAD1/-GAD2`[r1]。

## Annotation Pitfalls

- **核内阴性不得作排除**：snRNA-seq 的 DEG 效应量**系统性小于 bulk RNA-seq**，作者归因于**核捕获 dropout**[r1]（见 [[nuclear_cytoplasmic_asd_deg_concordance]]）。单核层面 `-STX1A`/`-SYN2`/`-NRXN1` 不构成「非 L2/3」证据，须按**簇级聚合**判读。
- **DEG 数 ≠ 细胞类型深度**：DEG 数与「每类细胞表达的基因数」**无相关**（r = 0.27, P = 0.3）[r1] —— 不得把 L2/3 的最大 DEG 负担解释成测序深度或捕获杂质产物。且**各类细胞 ASD vs 对照的表达基因数一致**（per-cell-type expressed-gene counts uniform）[r1]。
- **「最大负担」来自平衡化分析**：负担排序以**降采样 + 平衡**后的比较为据[r1]；未平衡的原始细胞数比较受群体大小影响，不可替代该结论。
- **17% 法则 —— DEG 多为非经典 marker**：仅 **17% 的 DEG 是经典细胞类型 marker**[r1] —— `STX1A`/`SYN2`/`NRXN1`/`TCF25`/`SOX5`/`RBFOX3` 属**泛表达基因**的疾病态扰动，不可当作 L2/3 的身份门控（本页 `core_signature` 因此把它们记为 `lo:` 而非 `neg:`）。
- **「下调」不是发育程序缺失**：`SOX5`/`RBFOX3` 等发育 TF 在 ASD 中下调，属**成人期的疾病态转录程序偏移**，不得反推为 L2/3 身份丢失或谱系转换[r1]。
- **严重度 ≠ 幅度**：与 ADI-R 相关的基因**不是** top-magnitude 的 ASD DEG[r1] —— 不可用「DEG 幅度排序」替代临床严重度关联分析（见 [[asd_adi_r_severity_deg_correlation]]）。
- **癫痫共病混杂（约 50% 患者有惊厥史）**：本页重点判读须以 `[r1]` 的散发癫痫对照（共享仅 20% 的 L2/3 DEG）为前提；未做该对照时不得把 L2/3 的突触基因下调归因于惊厥活动[r1]。
- **区域必须记录**：L2/3 DEG 的 **PFC vs ACC 差异**集中于神经元分化/迁移程序；把两区合并成单一「皮层 ASD 签名」会冲淡这些区域特异项[r1]。
- **细胞类型比例 ≠ 结论**：本页为**分子**改变陈述；`[r1]` 的组成学显著项只有**原浆性星形胶质细胞密度升高（ISH 验证）**[r1] —— 不得据 DEG 负担推断 L2/3 细胞数量增减。

## References

- [r1] Velmeshev, D., Schirmer, L., Jung, D., Haeussler, M., Perez, Y., Mayer, S., ... & Kriegstein, A. R. (2019). Single-cell genomics identifies cell type–specific molecular changes in autism. Science, 364(6441), 685-689. 10.1126/science.aav8130 | year: 2019 | if: 44.7 | weight: 41.2
- [r2] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[asd_cortex_postmortem_snrna_velmeshev2019]]；`parent = cortical_excitatory_pseudolineage`（谱系层级借用）。
- **本体借用**：`cl_id = CL:0002609`（cortical projection neuron）仅作本体层级锚定，不表示与其它来源的 L2/3 亚型分子等价。
- **命名约定**：`[r1]` 的层组级注释（L2/3 excitatory neuron）为 **cell type 级**，无亚型细分；`id` 用「层 + 队列」后缀组织（ASD 队列的 17 类分类），非单篇聚类编号。
- **层标记体系未对接**：[r1] 未报告 `RORB`/`HS3ST5`/`PCP4`/`CUX2`/`SATB2` 等层标记；[r2] 的成人 snDrop-seq `ExL23` 层级与本页层组可能相关但**未被任何文献对齐** —— 不得合并，仅作并行参照。
- 待补：L2/3 内亚型（intratelencephalic vs 亚层）的 DEG 分布；`STX1A`/`SYN2`/`NRXN1` 下调的蛋白层验证；与 [[asd_developmental_lineage_cascade_model]] 中「胎儿谱系 → 成熟期病理」级联的对应节点。