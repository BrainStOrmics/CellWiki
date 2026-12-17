---
id: cortical_interneuron_ad_snrna_mathys
type: cell_identity
granularity: cell_type
title: Cortical Inhibitory Neuron (AD PFC snRNA-seq; GAD1+; ~95% DEGs repressed; 12 subpopulations)
aliases: [In, Inhibitory neuron, Inhibitory neuron (In), In0-In11, GABAergic cortical neuron, Mathys2019 In]
cl_id: CL:0000118
parent: forebrain_gabaergic_lineage
confused_with: [cortical_excitatory_neuron_ad_snrna_mathys, cortical_excitatory_neuron_ad_rich_ex4_lingo1]
core_signature:
  rna:
    pos: [GAD1]
    neg: [SLC17A7]
  protein:
    pos: [NeuN]
---

# Cortical Inhibitory Neuron (AD PFC snRNA-seq; GAD1+)

> 人额前皮质（BA10）GABA 能神经元的**核转录组**身份；Mathys 2019 六大主类型之一，下含 **12 个 subpopulation（In0–In11）**。AD 病理对其的主导方向是**压倒性转录抑制**：约 **95% 的 DEG 为下调** —— 为全部主类型中最强者。

## Contexts

### Homo sapiens · Prefrontal cortex (AD / no-pathology, postmortem)
- **RNA** (`10x 3' v2 snRNA-seq`, n=48 ROSMAP, 70,634 核 post-QC；见 [[snrna_10x_3p_v2_postmortem_pfc]]): +GAD1[r1], -SLC17A7[r1]（与兴奋性主类型互斥）
- **DEG 极性（本页最显著特征）**：本主类型 AD 相关 DEG 中约 **95% 为下调**，是六大主类型中**受抑制最强者**（对照：兴奋性神经元约 75%）[r1]
- **晚期共享上调**：与所有主类型一致，晚期才出现的共有上调为 proteostasis/stress 模块（`HSP90AA1`, `HSPA1A`, `HSPB1`, `CRYAB`）；**下调基因在早晚两期都保持 cell-type-specific**[r1]（见 [[ad_early_late_pathology_transcriptional_two_phase]]）
- **AD-rich 亚群 In0**：12 个 In subpopulation 中的 AD-rich 一支，以**蛋白折叠/稳定性（protein folding / stability）marker**为特征[r1] —— 与晚期 proteostasis 主题在亚群层面呼应
- **性别二态**：女性神经元在 amyloid 驱动下整体下调，In 中位相关系数 **r = −0.225**，**强于兴奋性神经元之外的任何主类型**（对照男性接近 0）[r1]（见 [[ad_sex_dimorphic_transcriptional_response]]）
- **阴性富集镜像**：**In2** 为 **no-pathology, male-enriched** 亚群[r1]（与 AD-rich 的 In0 构成对照轴两端）
- **gene-trait 模块**：与认知基因重叠的模块 **M3** 在神经元中与病理**负相关**[r1]（见 [[ad_gene_trait_module_m7_microglia_m3_neuronal]]）
- **正交验证**：FACS-sorted `NeuN+` 核 **RT-qPCR**（6 个基因中 5 个确认）、bulk ROSMAP（n=484）、RNAscope、IHC[r1]
- **nuclear readout 前提**：**GAD1/GAD2** 等长内含子基因在核文库中定量口径含 intron，与全细胞 scRNA 不可直接比绝对值[r1]（见 [[nuclear_vs_cellular_read_composition]]）

### Homo sapiens · Prefrontal cortex (AD / no-pathology, postmortem) · 组成学与统计限制
- **state vs abundance 不可分**：**In0 究竟是「新状态」还是「扩张/存活的亚群」无法从本数据判定**[r1]（见 [[cell_state_vs_subtype_abundance_confound]]）
- **bulk 无法回收方向性**：抑制性神经元信号在 bulk 中与 Ex/Oli 混合，opposite-direction 变化不可见[r1]

## Distinguishing

- **vs [[cortical_excitatory_neuron_ad_snrna_mathys]]**：本页 `+GAD1`、`-SLC17A7`；兴奋性侧 `+NRGN/+SLC17A7`、`-GAD1`。两者在 PFC 核数据中为互斥主类型，且**下调比例不同（~95% vs ~75%）**[r1]。
- **vs [[forebrain_gabaergic_lineage]]（本页 parent）**：parent 页锚定**发育期** `Dlx2 → Gad1/Gad2` 谱系与 `-Nhlh1`（泛神经母细胞程序的例外）；本页为成人 AD 语境下的主类型实例，判别轴是**疾病极性与亚群结构**（12 In），而非 `Dlx2/-Nhlh1`。成人核内 `Dlx2` 与 `Nhlh1` 高度 dropout，**不得用此发育门控替代成人主类型判别**[r1]。
- **vs `PVALB`/`SST`/`VIP` 亚型面板**（see [[forebrain_gabaergic_lineage]] 记录的人侧亚型词汇）：本页的 12 个 In subpopulation 是该主类型的内部分层，**不是**与 parent 平行的独立谱系；但 In0–In11 的编号是 Mathys 2019 单篇体系，**不与他图谱的 `PVALB`/`SST`/`VIP` 词汇互套**（两套体系未对齐）。
- **vs [[cortical_excitatory_neuron_ad_rich_ex4_lingo1]]**：Ex4 是兴奋性侧的 AD-rich 亚群、主题为 myelination（`LINGO1`）；抑制性侧的 AD-rich 亚群为 **In0**、主题为 **protein folding/stability** —— 两侧的 AD-rich 亚群并不共享同一分子主题[r1]。

## Annotation Pitfalls

- **`~95% down` 不是「抑制性神经元丢失」**：这是 DEG **方向性**统计，不是细胞死亡的证据；且 **snRNA-seq 无法区分 cell-state 改变与亚群丰度/易感性差异**[r1]。
- **极端下调可能部分反映统计/组成效应**：主类型层面的 DEG 方向由该簇内差异表达统计给出；在低病理负荷下即可检出，说明是分子应答而非晚期组织崩解[r1]。
- **核内深度与 dropout**：核数据每核基因数约为全细胞一半、且 intron 富集[r1]；`GAD1` 单核阴性**不作身份排除**，须 cluster-level 判定。
- **`-SLC17A7` 弱判据**：`SLC17A7` 为泛兴奋性门控（见 [[vglut1_vglut2_regional_transition]]），其缺失在核数据中可能为 dropout；主类型切分应以 `+GAD1` 的阳性证据为主、阴性为辅。
- **女性下调的解释歧义**：In 的 amyloid 相关下调（r=−0.225）既可读作更大疾病负荷，也可读作韧性/代偿，**作者未判定**[r1]。
- **「AD-rich」是相关性**：In0 的蛋白折叠/稳定性特征与病理轴关联为相关性证据；因果方向（神经保护 vs 致病）未解[r1]。
- **In0–In11 是单篇编号**：不得与他图谱的 In 编号或 `PVALB`/`SST`/`VIP` 类别作一对一互换。

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **`cl_id` 借用**：`CL:0000118`（GABAergic neuron）仅作本体层级锚定；本页是成人 AD 病理语境的主类型实例，不表示与 parent 页的胚胎发育程序分子等价。
- **`parent`** = [[forebrain_gabaergic_lineage]]（它本身 `parent = neuron`）。若未来按 `PVALB`/`SST`/`VIP` 建独立 `cell_type` 页，应与本页并列挂同一 parent，不得新建平行谱系页。
- **临床/病理关联**：女性**白质高信号（WMH）体积**与更差认知显著相关（MRI，n=505），**男性未观察到此关联**[r1] —— 这是性别二态外部临床面（见 [[ad_sex_dimorphic_transcriptional_response]]）。
- **阴性对照**：**PMI 与 age-at-death** 基因集与 AD 病理模块正交[r1]，说明下调并非死后间隔的人工产物。
- **待补**：In0–In11 逐亚群 marker（尤其 In0 的 protein folding/stability 基因清单）；层/区亚型归属；与 mouse 抑制性亚型的跨物种对应。