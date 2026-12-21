---
id: schwann_prx_myelinating_mature
type: cell_identity
granularity: cell_state
title: PRX+ Mature/Metabolically Active Schwann Cell (NCMAP+ MAG+)
aliases: [PRX+ Schwann cell, PRX+ SC, Schwann-PRX, Mature Schwann cell, PRX+ NCMAP+ MAG+ Schwann cell, Schwann_PRX, Schwann-PRX subgroup]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_abca8_myelinating, schwann_pmp2_biosynthetic, schwann_junb_gliogenic, schwann_vegfa_angiogenic, vs_fibroblast_sc_niche_stromal]
core_signature:
  rna:
    pos: [PRX, NCMAP, MAG]
    neg: [SAMHD1, GFRA3, VGLL3]
---

# PRX+ Mature/Metabolically Active Schwann Cell (NCMAP+ MAG+)

> The most differentiated Schwann cell state of vestibular schwannoma: a myelinating, **metabolically active** pole (`PRX+` expressing mature myelin genes `NCMAP` and `MAG`) with **lower neoplastic potential** than the other Schwann cell sub-states, whose spatial distribution is best predicted by **fibroblast density**.

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma)
- **RNA** (`BD Rhapsody microwell scRNA-seq`, VS1–VS3; 见 [[bd_rhapsody_scrnaseq]]): +NCMAP[r1], +MAG[r1], +PRX[r1]; 谱系门控与 [[schwann_cell]] 一致（`+S100B/+SOX2/+PMP2/+NRXN1/+RELN`）[r1]
- **GO enrichment** (`cluster marker` 富集): ribose phosphate metabolic process、aerobic respiration、ATP metabolic process、actin cytoskeleton organization、generation of precursor metabolites and energy — 即**成熟髓鞘化 + 高能量代谢/生物合成**双重特征[r1]
- **Spatial distribution** (`Visium` 反卷积 + **MISTy** 多视图建模, 见 [[misty_multiview_spatial_dependency_sc_niche]]): 本亚态的丰度**在最宽空间尺度（para view）上被成纤维细胞密度最好地预测**，提示其占据成纤维细胞表达区域的外周/周边[r1]
- **Spatial context**: 表达区呈"**环绕** fibroblast-dominant 区域"的分布，而非与之重叠[r1]
- **Niche module**: 属于 4 个 SC 亚态邻域模块中的 **PRX+ – [[vs_fibroblast_sc_niche_stromal]] – neutrophil – T cell** 模块（另三模块为 Macrophage–PMP2+–JUNB+、Mast–NOVhi–VEGFA+、Endothelial–VSMC）[r1]
- **Communication** (`CellChat V2`, VS_S2): 与成纤维细胞的 **PSAP/GPR37L1**、**SPP1/CD44** 轴共定位（多重免疫荧光，20/50 µm 标尺；见 [[fibroblast_schwann_cellchat_psap_spp1_axis]]）[r1]
- **Neoplastic potential**: 既往 VS 队列定义的**新生物潜能标志** `SAMHD1`、`GFRA3`、`VGLL3` 在**本亚态之外的** Schwann 亚群中升高，本亚态相对低（见 [[neoplastic_schwann_cell_marker_signature]]）[r1]

### Homo sapiens · Vestibular Nerve (Vestibular Schwannoma / normal nerve baseline)
- **RNA** (`10x Genomics 3' scRNA-seq`, 7 VS + 2 normal great auricular nerves; see [[vestibular_schwannoma_sporadic_cohort_huo2024]]): 本群对应 **Schwann_PRX** 亚群（14,222 个 Schwann 细胞、4 个亚群之一）；marker +PRX, +NCMAP, +MAG, +MPZ, +FGFBP2, +KCNK12[r3]
- **RNA** (`scRNA-seq`, 正常耳大神经对照): 是**正常神经基线的主体**——N1 占 Schwann 细胞的 **49%**、N2 占 **38%**；与肿瘤中扩张的 [[schwann_vegfa_angiogenic]] 形成对照[r3]
- **Program** (`ClusterProfiler GO`): `prog:ensheathment of neurons`, `prog:cell adhesion`, `prog:membrane organization`, `prog:Schwann cell development`[r3]
- **Pseudotime** (`Monocle2 v2.14.0`, root = 正常神经): 占据 **Phase-2** 状态（Phase-2 标志基因 ATP1A1, NCMAP, KCNK12），与 [[schwann_crlf1_immature_nonmyelinating]] 同处 Phase 2；上游 root 为 [[schwann_scn7a_root_state]]，下游 Phase 3 为 [[schwann_vegfa_angiogenic]][r3]

## Distinguishing

- **vs [[schwann_abca8_myelinating]]（PDAC 成髓鞘态）**: 两者同为髓鞘化极点，但本亚态以 `PRX/NCMAP/MAG` 为定义并带**有氧呼吸/ATP 代谢**的代谢高活特征，且来自 VS 组织；ABCA8+ 状态的 `ABCA8/EGR2/MPZ/MBP` 组合出自胰腺肿瘤相关神经，`PRX` 与 `NCMAP` 未在该页作为门控[r1]。
- **vs [[schwann_pmp2_biosynthetic]]**: PMP2+ 状态为**翻译高活**（cytoplasmic translation、RNP biogenesis）且空间上由**巨噬细胞**存在预测；本亚态由**成纤维细胞**密度预测、以 `NCMAP/MAG` 成熟髓鞘程序为核心[r1]。
- **vs [[schwann_junb_gliogenic]]**: JUNB+ 状态为胶质生成/髓系分化调节表型、与巨噬细胞共定位；本亚态为终末分化、代谢活跃，且位于成纤维细胞表达区外周[r1]。
- **vs [[schwann_vegfa_angiogenic]]**: VEGFA+ 状态位于肿瘤核心、拥有最粗的 outgoing CellChat 边、**与任何非 Schwann 组分的空间组分无显著相关**；本亚态与之相反，其分布可被成纤维细胞密度解释[r1]。
- **vs [[vs_fibroblast_sc_niche_stromal]]**: 成纤维细胞为 `+DCN/+LUM/+CYP1B1/+OGN` 且 `-SOX10`；本亚态保留 Schwann 谱系门控（见 [[schwann_cell]]）[r1]。

## Annotation Pitfalls

- **"成熟髓鞘化"不等于"非肿瘤细胞"**: 本亚态仍属肿瘤细胞的 Schwann 亚群之一；其 neoplastic-potential 特征**较低**是相对排序（相对其他 SC 亚群），并非正常细胞对照下的证据——本队列**无正常前庭神经对照**[r1]。
- **`PRX` 为空间预测而非标记独有**: 本亚态的定义来自 cluster marker + GO；`PRX`/`MAG`/`NCMAP` 并非本数据集排他，跨组织注释须与 `SOX10/PLP1` 谱系门控联用[r1]。
- **代谢结论来自转录本富集**: "metabolically active" 由 GO 的 ribose phosphate / aerobic respiration / ATP 代谢条目推断，**未做代谢通量或线粒体功能实验**；不宜读作实测代谢表型[r1]。
- **空间"环绕"为统计关系**: MISTy 预测方向是"成纤维细胞密度 → 本亚态丰度"的模型拟合，不是谱系追踪；"surrounds fibroblast expression regions" 属共定位/邻域统计（见 [[misty_multiview_spatial_dependency_sc_niche]]）[r1]。
- **样本量与非配对设计**: scRNA-seq 与 Visium 来自**不同患者**（VS1–VS3 vs VS_S1/VS_S2），且 n=3 / n=2；本例未做标准化*配对*验证，空间结论仅限于 VS_S1/VS_S2 两张切片[r1]。
- **无功能验证**: 本亚态未做体内/体外功能操纵，其"低肿瘤潜能"由标志基因相对排序推断[r1]。
- **正常神经对照改变了"成熟"的解读**: Huo 2024 以 2 例**正常耳大神经**为对照，本群在正常神经中即占 Schwann 细胞的 38%–49%[r3]，即本亚态可视为**正常髓鞘化基线的保留态**而非肿瘤新生态——这与 Dong 2025 无正常对照、"相对低新生物潜能"的排序解读[r1]相互补充，但后者不可读作"正常细胞"。
- **平台/队列不等价**: `Schwann_PRX`（10x 3′，marker 含 MPZ/FGFBP2/KCNK12）[r3] 与 Dong 2025 的 PRX⁺ 亚态（BD Rhapsody，GO 带 ribose phosphate/ATP 代谢条目）[r1] 为**不同队列**的独立定义，仅共有 `PRX/NCMAP/MAG`，跨队列合并需保留各自 marker 集。
- **`SAMHD1` 极性冲突提示**: Huo 2024 将 `SAMHD1` 列在 **[[schwann_scn7a_root_state]]** 的 marker 中[r3]，而本页把 `SAMHD1` 作为**本亚态的阴性门控**（据 Dong 2025 新生物潜能排序）[r1] —— 两条陈述各自保留，跨队列鉴别不可单凭 `SAMHD1` 一项（见 contradictions.md）。

## References

- [r1] Dong, W., et al. (2025). Integrating single-cell and spatial transcriptomics reveals the cellular heterogeneity of vestibular schwannoma. npj Precision Oncology. 10.1038/s41698-025-01028-y | year: 2025 | if: 6.8 | weight: 6.3
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r3] Huo, Z., et al. (2024). Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma. Neuro-Oncology, 26(3), 444-457. | year: 2024 | if: 16.4 | weight: 15.4

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0002573`[r2]；本页为前庭神经鞘瘤组织特异的 `cell_state`，经 `parent: schwann_cell` 挂接。
- 与 [[schwann_vegfa_angiogenic]]（肿瘤核心、血管新生组织者）、[[schwann_novhi_axonogenic]]、[[schwann_junb_gliogenic]]、[[schwann_pmp2_biosynthetic]] 共同构成该肿瘤 Schwann 谱系的**五态连续谱**（生物合成/神经发育 → 修复/微环境调节 → 血管新生 → 终末成熟髓鞘化）[r1]。
- 队列页：[[vestibular_schwannoma_scrnaseq_spatial_dong2025]]；相关空间生态位见 [[spatial_ecotype_antoni_a_axonogenic_cc3]]、[[spatial_ecotype_antoni_b_ecm_cc4]]。
- Huo 2024 队列页：[[vestibular_schwannoma_sporadic_cohort_huo2024]]；同队列 Schwann 四态为 [[schwann_scn7a_root_state]]（root）、本页与 [[schwann_crlf1_immature_nonmyelinating]]（Phase 2）、[[schwann_vegfa_angiogenic]]（Phase 3 终末）[r3]。