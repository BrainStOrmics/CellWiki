---
id: cortical_excitatory_neuron_ad_rich_ex4_lingo1
type: cell_identity
granularity: cell_state
title: AD-Rich Excitatory Neuron Subpopulation Ex4 (LINGO1+ RASGEF1B+ SLC26A3+; female-enriched)
aliases: [Ex4, Ex4 (Mathys 2019), AD-rich excitatory neuron Ex4]
cl_id: CL:0002609
parent: cortical_excitatory_neuron_ad_snrna_mathys
confused_with: [cortical_excitatory_neuron_ad_snrna_mathys, cortical_interneuron_ad_snrna_mathys]
core_signature:
  rna:
    pos: [LINGO1, RASGEF1B, SLC26A3, SLC17A7]
    neg: [GAD1]
---

# AD-Rich Excitatory Neuron Subpopulation Ex4 (LINGO1+ RASGEF1B+ SLC26A3+)

> [[cortical_excitatory_neuron_ad_snrna_mathys]] 的 13 个 subpopulation 之一，**AD 病理关联最强**的一支：与高 amyloid、Braak、CERAD、NIA-Reagan 及**认知下降**均相关；**女性富集**。`LINGO1` 上调与少突胶质共享，是本谱系最重要的跨细胞类型候选。

## Contexts

### Homo sapiens · Prefrontal cortex (AD / high-pathology, postmortem)
- **RNA** (`10x 3' v2 snRNA-seq`, 48 ROSMAP 个体；见 [[snrna_10x_3p_v2_postmortem_pfc]]): +LINGO1[r1], +RASGEF1B[r1], +SLC26A3[r1]
- **病理相关性（多轴一致）**：与 **amyloid 负荷、Braak 分期、CERAD 评分、NIA-Reagan 诊断**及**认知下降**均呈相关[r1] —— 使其成为 13 个 Ex 亚群中与 AD 病理关联最紧密者之一
- **性别组成**：**female-enriched**（女性核在该 AD 相关亚群中过代表）[r1]；其镜像为**男性富集、no-pathology 富集**的 Ex6（见 [[ad_sex_dimorphic_transcriptional_response]]）
- **myelination 主题（跨细胞类型收敛）**：`LINGO1` 是轴突存活/髓鞘/少突胶质分化的**负向调控分子**，在**兴奋性神经元与少突胶质两侧均上调**[r1]（见 [[ad_myelination_axon_glia_recurrent_module]]）——这使其成为罕见的多细胞类型「同向响应（homogeneous-response）」候选，作者据此提示其选题价值高于 cell-type-private DEG
- **同模块邻居**：`ERBB2IP`（remyelination）、`CNTNAP2`（axon-myelin adhesion）、`NEGR1`（myelin-stimulated axonal outgrowth）、`BEX1`（axon regeneration）、`NTNG1`（下调；RNAscope 在 `SLC17A7+` 神经元确认）[r1]
- **graded 分层下的位置**：AD 相关亚群的富集在**低病理负荷时已可检出**；晚期才有跨细胞类型共享的 proteostasis 上调（`HSP90AA1`, `HSPA1A`, `HSPB1`, `CRYAB`）[r1]（见 [[ad_early_late_pathology_transcriptional_two_phase]]）
- **正交验证边界**：本亚群的 marker 关联经 bulk ROSMAP（n=484）与 **RNAscope**（`NTNG1` 在 `SLC17A7+` 神经元）等支持[r1]；主类型层另有 FACS-sorted **`NeuN+`** 核的 RT-qPCR（6 个基因中 5 个确认）作为神经元身份的阳性锚定[r1]。但 `LINGO1` 在 Ex4 的**蛋白层**结果需按 IHC/原位证据等级另计，不得由 snRNA 直接推定

### Homo sapiens · Prefrontal cortex (AD / no-pathology, postmortem) · 作为组成学观察
- **丰度 vs 状态（未解）**：本数据集**无法判定 Ex4 是「AD 下新出现的 cell state」还是「差异易感性/扩张存活下来的亚群」**[r1]（见 [[cell_state_vs_subtype_abundance_confound]]）
- **女性偏向的读法**：female-enriched 与女性神经元在 amyloid 驱动下的全局下调（Ex 中位 r=−0.272）并存[r1]；作者明确**未判定**女性模式是更大负荷还是更强韧性

## Distinguishing

- **vs [[cortical_excitatory_neuron_ad_snrna_mathys]]（本页 parent）**：parent 是主类型层（`+NRGN/+SLC17A7`，13 Ex 亚群之总）；本页为其中一支**cell_state 层**，判别完全依赖 `+LINGO1/+RASGEF1B/+SLC26A3` 三联与 **AD 病理相关/female-enriched** 两个组成学属性。禁止把 Ex4 三联当作泛兴奋性门控。
- **vs Ex6（同主类型的 no-pathology, male-enriched 亚群）**：两者是**镜像组成学对**——Ex4 = AD-rich/female-enriched，Ex6 = no-pathology/male-enriched[r1]；判读 AD 相关富集时必须同时看对照轴，不能只看 Ex4 的绝对比例。
- **vs [[cortical_interneuron_ad_snrna_mathys]]**：抑制性主类型为 `+GAD1`，且其 AD-rich 亚群为 **In0**（protein folding/stability markers），与本页的 myelination 主题不同轴。
- **vs [[oligodendrocyte_ad_stress_oli0_cryab_qdpr]]**：Oli0 是 AD-rich/female-enriched 的少突胶质状态（`+CADM2/+QDPR/+NLGN1/+CRYAB`）；两者**共享 `LINGO1` 上调**但细胞身份完全不同（`LINGO1` 是跨类型共享项，不具身份判别力）[r1]。

## Annotation Pitfalls

- **`LINGO1` 不可作身份 marker**：它在 Ex 与 Oli 两侧都上调[r1] —— 用它判别 Ex4 会与少突胶质侧混淆；Ex4 身份须用 `LINGO1` + `RASGEF1B` + `SLC26A3` 组合，并在主类型层先确认 `+SLC17A7/+NRGN`、`-GAD1`。
- **state vs abundance（首要）**：AD-rich 亚群的存在本身就落在这个不可辨识点上[r1]；任何「AD 诱导 Ex4 状态」的表述都必须改写成「Ex4 富集于 AD」。
- **女性富集 ≠ 女性特异**：female-enrichment 是**组成比例**偏移[r1]，不是该亚群在男性中不存在；也不得据此推断性激素机制（未做）。
- **「AD-rich」是相关性，不是因果**：所有病理轴关联（amyloid/Braak/CERAD/NIA-Reagan/认知）均为相关性证据[r1]；作者亦声明任一模态的因果方向（保护 vs 致病）未解决。
- **核内 dropout 与低深度**：核数据为低深度、intron 富集口径（见 [[nuclear_vs_cellular_read_composition]]）；`SLC26A3`/`RASGEF1B` 等中低表达基因的单核阴性不作排除依据，需 cluster-level 判读。
- **单篇簇名不可跨图谱搬运**：`Ex4` 是 Mathys 2019 的编号，与其他图谱的 Ex 编号（如 Ex0–Ex12 之外体系）不通用；本库以规范 id 命名、簇标签入 `aliases`。
- **不与他人 bulk 结论互套**：本亚群在 bulk 组织中的信号被 Ex/Oli 的总体表达主导（微胶质被低估）[r1]，bulk 层面无法单独验证该亚群。

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **粒度**：`cell_state`（AD 相关亚群，非独立谱系）；`parent` 指向主类型 [[cortical_excitatory_neuron_ad_snrna_mathys]]，后者再挂 [[cortical_excitatory_pseudolineage]]。
- **上下文页**：[[mathys2019_ad_pfc_snrna_rosmap]]；测序手册：[[snrna_10x_3p_v2_postmortem_pfc]]。
- **`cl_id` 借用**：`CL:0002609`（cortical projection neuron）仅作本体层级锚定，本页分子状态不等价于该本体类。
- **翻译学论点（作者立场）**：作者主张**跨细胞类型同向响应基因（如 `LINGO1`）**比 cell-type-private DEG 更具治疗候选价值，因其命中多细胞类型的同一调控通路（myelin integrity 维持）[r1]。这是**假设**，非验证结论。
- **待补**：Ex4 与其他 12 个 Ex 亚群的完整 marker 表；`LINGO1` 蛋白层验证（IHC/RNAscope）；层定位（laminar）归属；mouse 对应亚群。