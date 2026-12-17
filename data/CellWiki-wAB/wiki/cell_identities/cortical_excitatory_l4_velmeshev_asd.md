---
id: cortical_excitatory_l4_velmeshev_asd
type: cell_identity
granularity: cell_type
title: Cortical Layer 4 Excitatory Neuron (ASD; second-largest neuronal DEG burden, subtype-specific, SFARI-enriched)
aliases: [L4 excitatory neuron, L4 Ex, Layer 4 excitatory neuron (ASD), ASD L4 excitatory neuron, ExL4 (ASD cortex), L4 granular-layer excitatory neuron]
cl_id: CL:0002609
parent: cortical_excitatory_pseudolineage
confused_with: [cortical_excitatory_l23_velmeshev_asd, cortical_excitatory_l56_cc_velmeshev_asd, cortical_excitatory_l56_cf_velmeshev_epilepsy, cortical_excitatory_l34_rorb_eya4]
core_signature:
  rna:
    lo: [STX1A, SYN2, NRXN1, TCF25, SOX5, RBFOX3]
    pos: [SLC17A7]
    neg: [GAD1, GAD2]
---

# Cortical Layer 4 Excitatory Neuron (ASD)

> 人类新皮层**第 4 层（内颗粒层）谷氨酸能神经元**，在 ASD post-mortem PFC/ACC 核转录组中携带**第二大的神经元 ASD DEG 负担**（仅次于 [[cortical_excitatory_l23_velmeshev_asd]]）。其 `STX1A`/`SYN2`/`NRXN1` 与 `TCF25`/`SOX5`/`RBFOX3` 下调与 L2/3 **极性相同但属亚型特异（subtype-specific）**的 DEG 事件。

## Contexts

### Homo sapiens · Prefrontal cortex (ASD / snRNA-seq, post-mortem)
- **RNA** (`10x snRNA-seq`, 15 ASD / 16 control，41 份标本，PFC + ACC，4–22 岁；见 [[asd_cortex_postmortem_snrna_velmeshev2019]]): -STX1A[r1], -SYN2[r1], -NRXN1[r1], -TCF25[r1], -SOX5[r1], -RBFOX3[r1], +SLC17A7[r1], -GAD1[r1], -GAD2[r1]
- **DEG 负担排序第二（神经元内）**：L2/3 兴奋性神经元居首 → **L4 兴奋性神经元次之** → microglia（非神经元首位）[r1]
- **「亚型特异」的准确含义**：`STX1A`/`SYN2`/`NRXN1` 与 `TCF25`/`SOX5`/`RBFOX3` 在 L2/3 与 L4 中**各自被判为独立的细胞类型–基因事件** —— 全图谱 **692 个差异表达事件 / 513 个唯一 DEG**，其 **79%（407/513）仅限单一细胞类型**（见 [[asd_cell_type_specific_degs_513]]）[r1] —— 即 L4 的 DEG 事件与 L2/3 **不是同一事件**，而是并行、胞型特异的命中[r1]
- **SFARI 富集（第二梯队）**：SFARI 风险基因过表达**在 L2/3 与 L4 兴奋性神经元中最显著**，其后为 VIP 与 SST 中间神经元[r1]（513 DEG 中 75 个 = 13% 命中 851 基因 SFARI 列表，P = 1.9 × 10⁻¹⁷）[r1]
- **区域特异（PFC vs ACC）**：L4 的 PFC-ACC DEG 富集于**神经元分化与细胞迁移**程序（与 L2/3、中间神经元共享同样的 GO 主题）[r1]
- **局部回路位置**：L4 为丘脑–皮层输入接收层；本页的 `STX1A`/`SYN2`/`NRXN1`（突触前/黏附）下调落在该层，属**突触信号传递程序**偏移，而非层身份丢失[r1]

### Homo sapiens · Anterior cingulate cortex (ASD / snRNA-seq, post-mortem)
- **RNA** (`10x snRNA-seq`): *inherits Prefrontal cortex (ASD / snRNA-seq, post-mortem)* —— **但须先按取脑区追踪 L4 频率**：`[r1]` 明确报告 **L4 兴奋性神经元的丰度在两皮层区间不同**（PFC vs ACC），因此 L4 的**比例/组成比较不得跨区混算**[r1]
- **区域特异 DEG**：PFC 与 ACC 的 DEG 集合**不同**，富集于神经元分化/迁移[r1]

### Homo sapiens · Prefrontal cortex (sporadic epilepsy comparator, post-mortem)
- **RNA** (`10x snRNA-seq`, 8 例散发癫痫 PFC + 7 例年龄匹配对照，21,984 nuclei): 癫痫共享 ASD 细胞类型特异 DEG 的 **10%**；L2/3 神经元的图内共享率为 **20%**[r1] —— L4 侧**未被列为**癫痫共病富集群体（该富集落在 [[cortical_excitatory_l56_cf_velmeshev_epilepsy]] 与 [[cortical_interneuron_pvalb_velmeshev_epilepsy]]）[r1]（见 [[asd_vs_sporadic_epilepsy_deg_dissociation]]）

## Distinguishing

- **vs [[cortical_excitatory_l23_velmeshev_asd]]**：**同一套下调轴**（`STX1A`/`SYN2`/`NRXN1` + `TCF25`/`SOX5`/`RBFOX3`）、**同极性**；判别只能靠**层归属**（L2/3 vs L4）与 DEG 负担（第一 vs 第二）[r1]。**不可**用 marker 面板把二者分开 —— `[r1]` 未给出层特异 marker 的差异极性。
- **vs [[cortical_excitatory_l56_cc_velmeshev_asd]] / [[cortical_excitatory_l56_cf_velmeshev_epilepsy]]**：L5/6 侧被**二分为**皮层–皮层（CC）与皮层下（CF）投射群；CC 与 L2/3 同为跨患者反复受累，CF 则富集**癫痫共病** DEG[r1]。L4 **未进入**该 CC/CF 二分，也无癫痫共病的富集记载。
- **vs [[cortical_excitatory_l34_rorb_eya4]]**：后者为成人 snDrop-seq 图（BA17 + BA6/9/10）中 `RORB+` 的 L3/4 层内亚型（Ex3b `+PCP4` / Ex3c `+NEFM^hi` / Ex3d `+PHACTR2+EYA4`，其中 `EYA4+ Ex3d` **仅视皮层**）[r2]；本页为 ASD 队列的**层组级**注释，`[r1]` **未报告** `RORB`/`PCP4`/`EYA4` 极性 —— 两套体系**不得互相回填**，亦不得用 `EYA4` 作本页门控。
- **vs [[cortical_interneuron_vip_velmeshev_asd]]**：VIP 中间神经元同属 top（下调主导）神经元 DEG 群体且 SFARI 富集，但为 `GAD1/GAD2+`；本页 `-GAD1/-GAD2`[r1]。

## Annotation Pitfalls

- **区域频率差异是本页的第一号陷阱**：**L4 兴奋性神经元的比例在 PFC 与 ACC 之间不同**[r1] —— 任何 L4 的「比例/组成变化」陈述都必须先按脑区分层；把两区并池会把取样差异读成疾病效应。
- **「亚型特异 DEG」不是「L4 独有基因」**：`STX1A`/`SYN2`/`NRXN1`/`TCF25`/`SOX5`/`RBFOX3` 在 L2/3 与 L4 **同时**下调，只是各自计为**不同的细胞类型–基因事件**[r1] —— 不可写成「这些基因仅在 L4 改变」。
- **17% 法则 —— DEG 多为非经典 marker**：仅 **17% 的 DEG 是经典细胞类型 marker**[r1]；上述基因属**泛表达**基因的疾病态扰动，不可当作 L4 身份门控（本页 `core_signature` 记为 `lo:` 而非 `neg:`）。
- **核内 dropout**：核数据 DEG 效应量**系统性小于 bulk**，作者归因于 snRNA-seq dropout[r1]（见 [[nuclear_cytoplasmic_asd_deg_concordance]]）—— 单核层面 `-STX1A`/`-NRXN1` 不构成非 L4 证据，须簇级聚合判读。
- **DEG 数 ≠ 深度**：DEG 数与每类细胞表达基因数**无相关**（r = 0.27, P = 0.3），且 ASD 与对照的 per-cell-type 表达基因数**一致**[r1] —— L4 的高负担不是深度伪影。
- **「第二」是神经系统内排序**：非神经元中负担首位为 [[protoplasmic_astrocyte_asd_activated]]（上调主导）与 [[microglia_asd_activated_velmeshev]]（第三）；跨神经/非神经比 DEG 数时须记住**方向性相反**（神经元下调主导、胶质上调主导）[r1]。
- **L4 未被列为严重度预测型**：ADI-R 严重度最预测群体为 L2/3 兴奋性神经元与 microglia（P < 0.05）[r1] —— 不得据「L4 DEG 负担第二」推断其预测临床严重度（见 [[asd_adi_r_severity_deg_correlation]]）。
- **层标记体系缺位**：`[r1]` 未报告 `RORB`/`PCP4`/`EYA4`/`SLC17A7` 等分层 marker 的极性比较；本页与 `[r2]` 的 `ExL4` 表观组名称相近但**无对齐证据**，禁止互套。
- **癫痫对照的判读前提**：约 50% ASD 患者有惊厥史；L4 侧未进入癫痫共病富集名单，此判读依赖 `[r1]` 的散发癫痫对照设计[r1]。

## References

- [r1] Velmeshev, D., Schirmer, L., Jung, D., Haeussler, M., Perez, Y., Mayer, S., ... & Kriegstein, A. R. (2019). Single-cell genomics identifies cell type–specific molecular changes in autism. Science, 364(6441), 685-689. 10.1126/science.aav8130 | year: 2019 | if: 44.7 | weight: 41.2
- [r2] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[asd_cortex_postmortem_snrna_velmeshev2019]]；`parent = cortical_excitatory_pseudolineage`（谱系层级借用）。
- **本体借用**：`cl_id = CL:0002609`（cortical projection neuron）仅作本体层级锚定。
- **命名约定**：`[r1]` 为层组级注释（L4 excitatory neuron），无亚型细分；`id` 以「层 + 队列」组织，非单篇聚类编号。
- **与 L2/3 页的分工**：两页共享同一 `core_signature`（同轴同极性），差异全在**层归属、DEG 负担排序、区域频率行为**三项；若未来出现可判别的 L4 marker 极性，应在两页同步改写并解除本节限制。
- 待补：L4 的丘脑–皮层输入通路（`SLC17A7` 之外）在 `[r1]` 中无专项分析；`RORB`/`EYA4` 等层标记在 ASD 队列中的可检出性；L4 频率的 PFC/ACC 具体数值未在 `[r1]` 正文给出。