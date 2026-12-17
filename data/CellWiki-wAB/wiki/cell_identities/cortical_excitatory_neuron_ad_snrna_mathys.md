---
id: cortical_excitatory_neuron_ad_snrna_mathys
type: cell_identity
granularity: cell_type
title: Cortical Excitatory Neuron (AD PFC snRNA-seq; NRGN+ SLC17A7+; ~75% DEGs repressed; 13 subpopulations)
aliases: [Ex, Excitatory neuron, Excitatory neuron (Ex), Ex0-Ex12, Mathys2019 Ex]
cl_id: CL:0002609
parent: cortical_excitatory_pseudolineage
confused_with: [cortical_interneuron_ad_snrna_mathys, cortical_excitatory_neuron_ad_rich_ex4_lingo1]
core_signature:
  rna:
    pos: [NRGN, SLC17A7]
    neg: [GAD1]
  protein:
    pos: [NeuN]
---

# Cortical Excitatory Neuron (AD PFC snRNA-seq; NRGN+ SLC17A7+)

> 人额前皮质（BA10）谷氨酸能投射神经元的**核转录组**身份；Mathys 2019 六大主类型之一，下含 **13 个 subpopulation（Ex0–Ex12）**。AD 病理对其的主导方向是**转录抑制**：约 **75% 的 DEG 为下调**。

## Contexts

### Homo sapiens · Prefrontal cortex (AD / no-pathology, postmortem)
- **RNA** (`10x 3' v2 snRNA-seq`, n=48 ROSMAP, 70,634 核 post-QC；见 [[snrna_10x_3p_v2_postmortem_pfc]]): +NRGN[r1], +SLC17A7[r1], -GAD1[r1]（与抑制性主类型互斥）
- **DEG 极性**：本主类型 AD 相关 DEG 中约 **75% 为下调（repressed）**[r1] —— 神经元侧的「净转录抑制」；双相结构上，**下调基因在早晚两期都保持 cell-type-specific**，而晚期才出现的**共有上调**收窄为 proteostasis/stress 模块（`HSP90AA1`, `HSPA1A`, `HSPB1`, `CRYAB`）[r1]（见 [[ad_early_late_pathology_transcriptional_two_phase]]）
- **亚群结构**：13 个 Ex subpopulation（Ex0–Ex12）构成该主类型内部粒度[r1]；其 AD-rich 代表为 [[cortical_excitatory_neuron_ad_rich_ex4_lingo1]]（`LINGO1+ RASGEF1B+ SLC26A3+`，**female-enriched**）[r1]
- **性别二态**：女性神经元在**淀粉样蛋白负荷**驱动下出现全基因组层面的整体下调，Ex 与病理的**中位相关系数 r = −0.272**，而男性约为 **−0.01**[r1]（见 [[ad_sex_dimorphic_transcriptional_response]]）
- **gene-trait 模块**：与**认知相关基因**重叠的模块 **M3** 在神经元中与病理**负相关**[r1]（见 [[ad_gene_trait_module_m7_microglia_m3_neuronal]]）
- **myelination 主题**：本主类型携带髓鞘/轴突-胶质复发模块的神经元侧成员 —— `LINGO1`（与少突胶质**共享上调**，为跨细胞类型收敛候选）、`NTNG1`（neurite outgrowth，**下调**，RNAscope 在 `SLC17A7+` 神经元中确认）[r1]（见 [[ad_myelination_axon_glia_recurrent_module]]）
- **蛋白层身份锚定**：神经元身份由 FACS-sorted **`NeuN+`** 核正交支持 —— `NeuN+` 分选后 **RT-qPCR**（6 个基因中 5 个确认）、bulk ROSMAP（n=484）、**RNAscope**、IHC[r1]
- **nuclear readout 前提**：本节所有丰度与极性均在**核内 RNA** 口径下观测（含 intron），与全细胞 scRNA 不可直接比绝对值（见 [[nuclear_vs_cellular_read_composition]]）

### Homo sapiens · Prefrontal cortex (AD / no-pathology, postmortem) · 统计与组成学限制
- **DEG 检出能力随丰度下降**：低丰度细胞类型（尤其胶质）DEG 数更少，神经元因丰度高而统计功效最强；Ex 与 Oli 的信号在 **bulk 组织中被过度代表**，微胶质在 bulk 性被低估[r1]
- **方向性不可由 bulk 回收**：opposite-direction 变化（微胶质 `APOE` 上调 vs 星形胶质 `APOE` 下调）在 bulk 中相互抵消[r1]（见 [[cell_state_vs_subtype_abundance_confound]]）
- **state vs abundance 不可分**：本数据集**无法区分 cell-state 改变与亚群丰度/易感性差异**（Ex4 究竟是「新状态」还是「扩张的存活群体」未解）[r1]

## Distinguishing

- **vs [[cortical_interneuron_ad_snrna_mathys]]**：本页 `+SLC17A7/+NRGN`、`-GAD1`；抑制性侧为 `+GAD1`。两者在同一 PFC 核数据集中分属两个主类型，且**抑制性侧的下调比例更极端（~95% vs ~75%）**[r1]。
- **vs [[cortical_excitatory_pseudolineage]]（本页 parent）**：parent 页锚定**发育期** `Emx1 → Eomes → Tbr1 → Satb2` 时序级联与 `-Dlx2/-Gad1/-Gad2`；本页是其在**成人 AD 病理语境**下的主类型实例，判别轴改为**疾病极性**（~75% DEG 下调）与**亚群结构**（13 Ex）——不得用本页的 `NRGN/SLC17A7` 反向替换 parent 的发育时相门控，也不得用 `Emx1/Eomes`（胚胎 TF，成人核内高度 dropout）替代主类型门控[r1]。
- **vs [[cortical_excitatory_neuron_ad_rich_ex4_lingo1]]（本页子页）**：Ex4 是 13 个 Ex subpopulation 之一、AD 病理关联最强的一支；本页为主类型层，不承载 Ex4 的 `LINGO1/RASGEF1B/SLC26A3` 判别。
- **vs 其他脑区/其他图谱兴奋性神经元**：`SLC17A7` 是**泛兴奋性**（VGLUT1）门控，在小脑颗粒细胞等也被并入同一泛 Ex 程序（见 [[vglut1_vglut2_regional_transition]]）——`+SLC17A7` 单独**不具 PFC 或层特异性**，需结合 `NRGN` 与样本来源（BA10）[r1]。

## Annotation Pitfalls

- **`~75% down` 不是「神经元失活」的因果结论**：该比例只是 DEG 的**方向性统计**；作者明确声明**任何基因模块的因果方向（神经保护 vs 致病、响应 vs 驱动）均未解决**[r1]。
- **state vs abundance（本页首要解释性限制）**：snRNA-seq 组成学**无法区分** cell-state 改变与亚型丰度/易感性差异[r1]。凡本页/子页提及「AD-rich 亚群」时，必须显式保留这两说并存的表述。
- **核内 dropout 与深度**：核数据每核检出的基因数约为全细胞的一半、且大量含 intron 读段[r1]，`NRGN`/`SLC17A7` 在单核层面的缺失**不作排除依据**，须以 cluste-level 聚合判定。
- **女性全局下调的解释歧义**：女性神经元的强下调既可读作**更大的转录负荷**，也可读作**更强的韧性/代偿**——作者未判定[r1]，不得单向解读。
- **「AD-rich」不等于「AD 驱动」**：与 amyloid/Braak/CERAD/NIA-Reagan/认知下降的相关性为**相关性证据**（含 bulk 与 PET/MRI 外部关联），非功能实验。
- **缺失的 `GAD1` 是主类型边界而非亚群判据**：主类型层面 `-GAD1` 用以切分抑制性侧；不可用其判定单核质量。
- **跨物种/跨图谱迁移**：本页的 13-亚群 Ex 编号（Ex0–Ex12）是 **Mathys 2019 单篇簇名**，不得与他图谱的 Ex 编号互套；规范名入 `id`，单篇簇标签入 `aliases`。

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **来源与规模**：48 例 ROSMAP 个体（24 AD-pathology vs 24 no-pathology，性别平衡 12F/12M，年龄匹配 ~86–87 y），80,660 核上机 → 70,634 核过 QC；六大主类型 + 40 subpopulation（13 Ex, 12 In, 4 Ast, 5 Oli, 3 Opc, 4 Mic, End, Per）[r1]。主 context 页见 [[mathys2019_ad_pfc_snrna_rosmap]]。
- **`cl_id` 借用**：`CL:0002609`（cortical projection neuron）仅作本体层级锚定，不表示与 parent 页的胚胎发育程序分子等价。
- **两极结构（本页最重要结构性事实）**：AD 病理驱动**神经元侧的连贯 loss-of-function 程序**与**胶质侧的连贯 gain/activation 程序**；graded 队列设计显示该轴在**低病理负荷时已存在**[r1]。
- **graded 分层**：early-pathology（amyloid 主导、tangle/认知损害轻）vs late-pathology（高 amyloid + tangle + 全局病理 + 认知损害）——这一分层是区分「早期 cell-type-private」与「晚期共享 proteostasis 崩溃」的关键设计[r1]（见 [[ad_early_late_pathology_transcriptional_two_phase]]）。
- **DEG 全库尺度**：跨主类型共 **1,031 个 unique DEG**，约 **95% 为 cell-type-specific**[r1] —— 这既是「单细胞扰动多为 cell-type-private」的证据，也正是 bulk 组织局限的反面。
- **阴性对照**：**PMI 与 age-at-death** 基因集与临床测量的 AD 病理模块**正交**[r1]，支持这些模块追踪疾病而非死后间隔。
- **待补**：层特异性（laminar）亚群解析、Ex0–Ex12 逐亚群的 marker 表、以及 Ex 亚群与 mouse 皮层兴奋性亚型的跨物种对应。