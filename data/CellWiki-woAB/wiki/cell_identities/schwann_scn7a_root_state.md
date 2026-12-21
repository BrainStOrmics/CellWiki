---
id: schwann_scn7a_root_state
type: cell_identity
granularity: cell_state
title: SCN7A+ Na+/K+ Homeostasis Schwann Cell (Pseudotime Root State)
aliases: [Schwann_SCN7A, SCN7A+ Schwann cell, Schwann-SCN7A subgroup, Pseudotime root Schwann cell, Na+/K+ homeostasis Schwann cell]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_prx_myelinating_mature, schwann_crlf1_immature_nonmyelinating, schwann_vegfa_angiogenic, schwann_abca8_myelinating]
core_signature:
  rna:
    pos: [SCN7A, TGFBR2, NRXN1, NCAM1, XKR4, SAMHD1]
    neg: [VEGFA, CRLF1]
---

# SCN7A+ Na+/K+ Homeostasis Schwann Cell (Pseudotime Root State)

> Vestibular-schwannoma Schwann-cell sub-state defined by `+SCN7A` plus `TGFBR2/NRXN1/NCAM1/XKR4/SAMHD1`, whose GO profile is **biological adhesion + cellular Na⁺/K⁺ ion homeostasis**[r1]. It is abundant in **both normal nerve and tumor**, and is set as the **ROOT of the Monocle2 pseudotime tree** with normal nerve as the trajectory origin[r1].

## Contexts

### Homo sapiens · Vestibular Nerve (Vestibular Schwannoma / sporadic cohort)
- **RNA** (`10x Genomics 3' scRNA-seq`, 7 VS + 2 normal great auricular nerves; see [[vestibular_schwannoma_sporadic_cohort_huo2024]]): +SCN7A[r1], +TGFBR2[r1], +NRXN1[r1], +NCAM1[r1], +XKR4[r1], +SAMHD1[r1]; 谱系门控与 [[schwann_cell]] 一致（`+S100B/+SOX2/+PMP2`）[r1]
- **Distribution** (`scRNA-seq`, 正常神经 vs VS): 在**正常耳大神经与 VS 中均丰富** —— 是四个 Schwann 亚群中唯一同时在两侧高丰度存在的群[r1]
- **Pseudotime** (`Monocle2 v2.14.0`, root = 正常神经): 被设为**轨迹 root**，占据 **Phase 1**；Phase-1 标志基因 ITGA6, CADM2, VGLL3[r1]
- **Program** (`ClusterProfiler GO`): `prog:biological adhesion`, `prog:cellular Na+/K+ ion homeostasis`[r1]
- **Growth association**: 作为 3 个生长相关 cluster 之一（与 [[schwann_vegfa_angiogenic]]、[[macro_cxcl3_cxcl2_cxcl8_inflammatory]] 并列）纳入 bulk RNA-seq 去卷积模型（选择规则：cluster >3,000 cells 且 fast/slow 细胞数比 >5；见 [[vs_growth_rate_bulk_deconvolution_signature]]）[r1]
- **Nomenclature note**: 既往 VS 队列表述中的"假定正常髓鞘鞘支持态"与 Huo 2024 的 `Schwann_SCN7A` root 相对应[r1]

## Distinguishing

- **vs [[schwann_prx_myelinating_mature]]**: PRX/NCMAP/MAG 群占正常神经 Schwann 细胞的 38%–49%[r1]，而本群为**轨迹起点**（Phase 1）并以 `+SCN7A/+TGFBR2` + Na⁺/K⁺ 稳态为定义；PRX 群居 Phase 2（ATP1A1/NCMAP/KCNK12）[r1]。
- **vs [[schwann_crlf1_immature_nonmyelinating]]**: CRLF1 群为**伤口愈合/未成熟非髓鞘化**（CRLF1/COL1A1/TGFB1/FN1），在正常神经中罕见且在 T1/T3/T6/T7 聚集；本群在正常神经中即丰富，且不表达 `CRLF1`[r1]。
- **vs [[schwann_vegfa_angiogenic]]**: VEGFA 群位于**轨迹终末 Phase 3**、正常神经中罕见、fast-growing VS 中富集（T4 ~80%）[r1]；本群为**上游 root**、在 fast/slow 两侧都存在，其"生长相关"属性来自 cluster 层面的扩张而非单侧富集[r1]。
- **vs [[schwann_abca8_myelinating]]（PDAC 成髓鞘态）**: 后者以 `ABCA8/EGR2/MPZ/MBP` 定义，未把 `SCN7A` 列为门控；本页定义来自 VS 队列的 cluster marker + GO[r1]。
- **vs pan-[[schwann_cell]]**: 泛 Schwann 门控（`SOX2/PMP2/S100B/NRXN1/RELN`）一致；本群在其上叠加 `+SCN7A/+TGFBR2/+XKR4`，`NRXN1` 与 `NCAM1` 在本群高表达[r1]。

## Annotation Pitfalls

- **"root"是轨迹设定，不是分化方向证明**: 以正常神经为 origin 是把对照放到 pseudotime 起点（Monocle2 root setting），属**建模假设**而非谱系追踪证据；不得读作"SCHWANN 细胞由本态向肿瘤态分化"的因果声明[r1]。
- **正常神经对照的解离偏倚**: 离体正常耳大神经在酶解中细胞存活率异于肿瘤组织，本群"两侧均丰富"的比例结论可能受此影响（见 [[dissociation_stress_signature]]）[r1]。
- **`SAMHD1` 极性跨队列冲突**: Huo 2024 将 `SAMHD1` 列为本群 marker[r1]，而 Dong 2025 把 `SAMHD1` 作为 [[schwann_prx_myelinating_mature]] 的**阴性门控**（新生物潜能标志在 PRX 群外升高）[r1 的跨队列对照，见 contradictions.md] —— 单凭 `SAMHD1` 不能作鉴别门控。
- **GO 结论为转录本富集推断**: `prog:cellular Na+/K+ ion homeostasis` 来自 marker 集的 GO 富集，**未做离子通道电生理或 Na⁺/K⁺ 通量实验**，不宜读作实测离子稳态表型[r1]。
- **cluster 体积门槛**: 本群纳入 bulk 模型时的 >3,000 cells 门槛提示这是大 cluster；小 cluster（如单患者驱动的 Macrophage_CXCL10）不可套用同一 deconvolution 流程[r1]。

## References

- [r1] Huo, Z., et al. (2024). Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma. Neuro-Oncology, 26(3), 444-457. | year: 2024 | if: 16.4 | weight: 15.4

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0002573`；本页为前庭神经鞘瘤特异 `cell_state`，经 `parent: schwann_cell` 挂接。
- Huo 2024 队列 4 个 Schwann 亚群的轨迹排列：本页（Phase 1 root）→ [[schwann_prx_myelinating_mature]] + [[schwann_crlf1_immature_nonmyelinating]]（Phase 2）→ [[schwann_vegfa_angiogenic]]（Phase 3 终末）。
- 队列页：[[vestibular_schwannoma_sporadic_cohort_huo2024]]；bulk 生长模型见 [[vs_growth_rate_bulk_deconvolution_signature]]。