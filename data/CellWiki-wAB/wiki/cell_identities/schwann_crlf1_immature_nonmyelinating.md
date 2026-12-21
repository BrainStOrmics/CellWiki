---
id: schwann_crlf1_immature_nonmyelinating
type: cell_identity
granularity: cell_state
title: CRLF1+ Immature Non-Myelinating Schwann Cell (Wound-Healing/Immature)
aliases: [Schwann_CRLF1, CRLF1+ Schwann cell, Schwann-CRLF1 subgroup, Immature Schwann cell (VS), Non-myelinating Schwann cell (VS)]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_junb_gliogenic, schwann_prx_myelinating_mature, schwann_scn7a_root_state, schwann_vegfa_angiogenic, schwann_serpina3_repair_like, schwann_tgfbi_transforming]
core_signature:
  rna:
    pos: [CRLF1, COL1A1, TGFB1, FN1, MT1X, TIMP1]
    neg: [MAG, NCMAP, PRX]
---

# CRLF1+ Immature Non-Myelinating Schwann Cell (Wound-Healing/Immature)

> Vestibular-schwannoma Schwann-cell sub-state defined by `+CRLF1` together with a fibrotic/wound-healing module (`COL1A1`, `TGFB1`, `FN1`, `MT1X`, `TIMP1`), annotated as an **immature, non-myelinating** state[r1]. It is **rare in normal nerve** and concentrated in specific tumors (T1, T3, T6, T7)[r1].

## Contexts

### Homo sapiens · Vestibular Nerve (Vestibular Schwannoma / sporadic cohort)
- **RNA** (`10x Genomics 3' scRNA-seq`, 7 VS + 2 normal great auricular nerves; see [[vestibular_schwannoma_sporadic_cohort_huo2024]]): +CRLF1[r1], +COL1A1[r1], +TGFB1[r1], +FN1[r1], +MT1X[r1], +TIMP1[r1]; 谱系门控与 [[schwann_cell]] 一致[r1]
- **Distribution** (`scRNA-seq`, 7 VS + 2 正常神经): **正常神经中罕见**；在肿瘤 **T1、T3、T6、T7** 中集中出现[r1]
- **Pseudotime** (`Monocle2 v2.14.0`, root = 正常神经): 占据 **Phase 2**，与 [[schwann_prx_myelinating_mature]] 同相；Phase-2 标志基因 ATP1A1, NCMAP, KCNK12[r1]
- **Program** (`ClusterProfiler GO`): `prog:cell population proliferation`, `prog:wound healing`, `prog:response to cytokine`[r1]
- **Negative finding**: 全队列**未检出增殖期 Schwann 细胞**（MKI67⁻/TOP2A⁻）—— GO 的 "cell population proliferation" 条目不应读作实测增殖[r1]

## Distinguishing

- **vs [[schwann_serpina3_repair_like]]（SERPINA3/AP-1 修复程序）**: 二者同为"修复样"表述，但 SERPINA3 页以 `SERPINA3` + AP-1 转录因子程序为门控；本群以 `CRLF1` + 纤维化/细胞因子模块（COL1A1/TGFB1/FN1/TIMP1）定义，且来自不同队列。共有"wound healing"GO 项 ≠ 同一细胞态[r1]。
- **vs [[schwann_tgfbi_transforming]]（TGFBI 转化程序）**: 本群 GO 含 "response to cytokine" 并表达 `TGFB1`（配体），TGFBI 页以 `TGFBI`（基质细胞蛋白）为门控；本页无 `TGFBI` 门控，二者不可互指[r1]。
- **vs [[schwann_junb_gliogenic]]**: JUNB 群以 `prog:gliogenesis / myeloid cell differentiation` 为主并与巨噬细胞共定位（Dong 2025 空间证据）；本群的"wound healing + cytokine response"来自 Huo 2024 的 cluster GO，无空间共定位证据[r1]。
- **vs [[schwann_prx_myelinating_mature]]**: 二者同处 pseudotime **Phase 2**，但 PRX 群为**成熟髓鞘化**（PRX/NCMAP/MAG；正常神经中占 38%–49%），本群为**未成熟非髓鞘化**（`CRLF1/COL1A1`，`-MAG/-NCMAP/-PRX`）并在正常神经中罕见[r1]。
- **vs [[schwann_scn7a_root_state]]**: SCN7A 群为轨迹 root（Phase 1，正常神经中丰富）；本群在 Phase 2 且正常神经中罕见[r1]。
- **vs [[schwann_vegfa_angiogenic]]**: VEGFA 群为 Phase 3 终末态、缺氧驱动、fast-growing VS 富集（T4 ~80%）[r1]；本群在 T1（NF2 野生型）、T3、T6、T7 分布，**不**特异地按生长速率分层[r1]。

## Annotation Pitfalls

- **`COL1A1` 阳性 ≠ 成纤维细胞**: 本群表达 `COL1A1`/`FN1`（基质基因），仅凭此会把本群误注为 [[endoneurial_fibroblast_lama2_sox9]] 或 [[vs_fibroblast_sc_niche_stromal]]；须联合 Schwann 谱系门控（`SOX2/S100B/PMP2`，见 [[schwann_cell]]）与 `-DCN/-LUM` 排除[r1]。
- **"proliferation" GO 与事实相反**: GO 含 `prog:cell population proliferation`，但同一队列明确报告**无 MKI67⁺/TOP2A⁺ Schwann 细胞**；这是 marker 集富集条目，不可作为增殖证据[r1]。
- **队列间命名不可互换**: `Schwann_CRLF1`（Huo 2024，10x 3′）与 Dong 2025 的修复/胶质生成亚态分属不同数据集、不同平台，只有共有 marker 可对齐[r1]。
- **T1 是 NF2 野生型**: 本群集中于 T1/T3/T6/T7，其中 **T1 无 NF2 突变**（Sanger 测序 6/7 有突变）——不可将本群简单归因于 NF2 缺失[r1]。
- **无功能验证**: `prog:wound healing` 与"immature"属性均由转录本富集与 pseudotime 位置推断，**未做体内外操纵或髓鞘化功能实验**[r1]。
- **正常神经对照的解离偏倚**: "正常神经中罕见"基于 2 例离体耳大神经，可能受差异性细胞存活影响（见 [[dissociation_stress_signature]]）[r1]。

## References

- [r1] Huo, Z., et al. (2024). Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma. Neuro-Oncology, 26(3), 444-457. | year: 2024 | if: 16.4 | weight: 15.4

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0002573`；本页为前庭神经鞘瘤特异 `cell_state`，经 `parent: schwann_cell` 挂接。
- Huo 2024 队列 4 个 Schwann 亚群：[[schwann_scn7a_root_state]]（Phase 1 root）、本页 + [[schwann_prx_myelinating_mature]]（Phase 2）、[[schwann_vegfa_angiogenic]]（Phase 3 终末）。
- 队列页：[[vestibular_schwannoma_sporadic_cohort_huo2024]]；神经区室重塑见 [[nerve_compartment_spatial_reorganization_vs]]。