---
id: cd8_t_c4_gzmk_pre_exhausted_trm_like
type: cell_identity
granularity: cell_state
title: CD8-C4-GZMK Pre-Exhausted Trm-Like T Cell — GZMK+ ITGAE(CD103)-lo PDCD1-hi; central trajectory node
aliases:
- CD8-C4-GZMK
- CD8-C4
- C4-GZMK
- CD8_C04-GZMK
- pre-exhausted CD8 C4
- GZMK+ pre-exhausted Trm-like
cl_id: CL:0000625
parent: cd8_t_gzmk_tex_transitional
confused_with:
- cd8_t_c5_znf683_pre_exhausted_trm_like
- cd8_t_c6_layn_exhausted_terminal_nsclc
- cd8_t_gzmk_tex_transitional
- cd8_t_trm_znf683
core_signature:
  rna:
    pos:
    - GZMK
    - PDCD1
    - CD8A
    lo:
    - ITGAE
    - LAYN
    - CTLA4
    - HAVCR2
    neg:
    - CD4
---

# CD8-C4-GZMK Pre-Exhausted Trm-Like T Cell (NSCLC, Guo 2018)

> 耗竭轨迹**中央节点**上的 `GZMK+` 状态：`ITGAE`(CD103)-**low** 但 `PDCD1`-**high**，耗竭评分**高于 C1/C3、低于 C6** —— 即「已进入耗竭程序但尚未终末化」的 pre-exhausted 极；与 [[cd8_t_c5_znf683_pre_exhausted_trm_like]] 构成一对**异质**的 pre-exhausted Trm-like 状态，并在 TCGA-LUAD 中属于**预后较好的 TIL 组成组 1**。

## Contexts

### Homo sapiens · Lung (NSCLC / treatment-naive; tumor, adjacent normal, peripheral blood)
- **RNA** (`plate-based full-length scRNA-seq`, 12,346 T cells / 14 treatment-naive patients — 11 LUAD, 3 SqCC): +GZMK[r1], +PDCD1[r1], +CD8A[r1], lo:ITGAE[r1]
- **Cluster label**: `CD8-C4-GZMK`（CD8 区室 7 簇之一；原标签收入 `aliases`）[r1]
- **耗竭评分**: **介于 C1/C3（naive/effector）与 C6（terminal exhausted）之间** —— C6 为该 90 基因耗竭评分的最高簇，C4 为其中间档（见 [[nsclc_90gene_exhaustion_signature_human_specific_core]]）[r1]
- **`ITGAE`(CD103) vs `PDCD1` 的组合**: 本簇为 **`ITGAE`-lo / `PDCD1`-hi**，与其姊妹 pre-exhausted 状态 [[cd8_t_c5_znf683_pre_exhausted_trm_like]]（`ITGAE`-hi / `PDCD1`-lo）**正好互换** → 两个 pre-exhausted 亚态并非同一状态的两个别名[r1]
- **轨迹位置**: Monocle v2 分支轨迹的**中央/中间节点** —— 一端连 [[t_cd8_naive_lef1]]/[[cd8_t_c3_cx3cr1_effector_migratory_nsclc]]，另一端连 [[cd8_t_c6_layn_exhausted_terminal_nsclc]]（见 [[monocle2_branched_exhaustion_trajectory_nsclc]]）[r1]
- **命运转换支持**: **9%（158/1,669）的 CD8 克隆跨越 ≥2 个簇**，提示 C4 所在的中间区段存在状态转换（见 [[paired_tcr_clonotype_sharing_inter_tissue_nsclc]]）[r1]
- **Trm 程序异质性**: `CD69`、`ITGAE`、`CXCR6`、`ITGA1` 一组 Trm marker 在肿瘤驻留 CD8 中**整体升高**，但在 C4/C5/C6 之间**异质**；C4 的驻留性由 `PDCD1`-hi/`ITGAE`-lo 组合代表[r1]
- **PCR 蛋白层验证**: 该队列以 `ITGAE`/PD-1/CTLA-4 流式验证「肿瘤驻留 CD8」的异质表型（转录组方向的蛋白层佐证）[r1]
- **预后（TCGA-LUAD，bulk 去卷积）**: C4 是 **TIL 组成组 1** 的成员（与 `TNFRSF9⁻` resting Treg、[[cd4_t_c5_eomes_bridging_helper_nsclc]] 同组），组 1 的总生存**更好**（P = 0.001）；C4/C5 : C6 比值高亦关联更好 OS（P = 0.01）（见 [[nsclc_pre_exhausted_to_exhausted_ratio_prognostic_axis]]）[r1]

### Homo sapiens · Pan-cancer (cross-cohort framing, Zheng 2021)
- **RNA** (`scRNA` 参考坐标，用于跨队列命名对齐): 本簇的 `GZMK`-high pre-exhausted 语义与 [[cd8_t_gzmk_tex_transitional]]（`GZMK+` Tex，P1 通路桥）相邻，但 [[cd8_t_gzmk_tex_transitional]] 的判别是 `+TOX/+TIGIT/+TNFRSF9/+CXCL13` 且 `lo:ENTPD1/LAYN`；本队列未报告 `TOX/CXCL13` 的簇级定量 → **跨队列的 `GZMK+` pre-exhausted/Tex 边界不可互认**[r1]

## Distinguishing

- **vs [[cd8_t_c5_znf683_pre_exhausted_trm_like]]**: 同队列的两个 pre-exhausted Trm-like 状态，判别轴是 **`ITGAE` × `PDCD1` 的互换**（C4 = `ITGAE-lo PDCD1-hi`；C5 = `ITGAE-hi PDCD1-lo`，并以 `ZNF683` 为标志）；且两者在 TCGA-LUAD 中分属**不同 prognosis 组的内含物**时须回到比值口径（C4/C5 : C6）[r1]。
- **vs [[cd8_t_c6_layn_exhausted_terminal_nsclc]]**: C6 为 `LAYN+ ITGAE-hi PDCD1/CTLA4/HAVCR2/LAG3/TIGIT`-high 的**终末**状态，耗竭评分最高；C4 保留 `GZMK` 并 `lo:ITGAE/lo:LAYN/lo:CTLA4/lo:HAVCR2`[r1]。
- **vs [[cd8_t_gzmk_tex_transitional]]**: 该跨队列页为 `GZMK+` Tex 桥（`+PDCD1/+CXCL13/+TOX/+TIGIT/+TNFRSF9`）；本簇的**证据集只有 `GZMK/PDCD1/ITGAE`**（`CXCL13`/`TOX`/`TNFRSF9` 未在该队列报告）→ 共用 `GZMK+PDCD1+` 语义，**不可互换簇名**[r1]。
- **vs [[cd8_t_trm_znf683]] / Trm（`ZNF683+CXCR6+`）**: 经典 Trm 以 `+ZNF683/+CXCR6/+ITGAE` 为门控且**与 terminal Tex 负相关**；本簇 `ITGAE`-**lo**、`PDCD1`-**hi**，处在耗竭路径上（不是 Trm 基线页的等价复现）[r1]。
- **vs [[cd8_t_c3_cx3cr1_effector_migratory_nsclc]]**: 细胞毒效应/游走状态（`CX3CR1`-hi、抑制性受体 low、血/癌旁富集）；C4 是耗竭路径上的中间档并肿瘤内生[r1]。
- **vs naive [[t_cd8_naive_lef1]]**: naive 为轨迹起点、`LEF1+`、血主导、几乎无克隆扩增；C4 位于其中间节点一侧且带 `PDCD1`[r1]。

## Annotation Pitfalls

- **「pre-exhausted」是轨迹/评分口径，不是表型门控**：C4 的定义来自**耗竭评分中间档 + 轨迹中间位置**，不是某个专属 marker；跨队列复现须重算评分（本队列为 90 基因签名）[r1]
- **`PDCD1` 单基因不可作为耗竭判定**：plate-based 全长数据虽灵敏度较高，但 `PDCD1` 仍可受活化状态影响；须与耗竭评分和 `LAYN/CTLA4/HAVCR2` 面板联合[r1]
- **`ITGAE`(CD103) 阴性 ≠ 非驻留**：Trm 程序在肿瘤驻留 CD8 中整体升高但**在 C4/C5/C6 内异质**；用 `ITGAE` 单基因排除驻留会把 C4 误判为非驻留（蛋白层 `ITGAE/PD-1/CTLA-4` 流式才给出驻留的异质性）[r1]
- **C4 与 C5 的 `ITGAE`/`PDCD1` 极性来自簇级平均表达**：两者是两个**簇**，不是单细胞层面的二分阈值；不得据此对单细胞打硬门[r1]
- **生存关联为 TCGA-LUAD bulk 去卷积（CIBERSORT）**：C4/C5/C6 的丰度是用本队列的簇签名对 bulk 反卷积得到，**不是**单细胞层面的因果，也不是患者层面的预后模型；同口径在 SqCC 中**未见**该关联[r1]
- **队列规模与分选**：14 例治疗初治患者（11 LUAD/3 SqCC）、FACS 分选 CD3/CD4/CD8/CD25 门；`CD8-C4` 是本队列内部标签，跨队列须以 marker panel 比对[r1]
- **细胞周期未单独处理**：C4 的簇级定义不排除循环细胞，扩增/克隆指标与增殖状态可能部分混杂[r1]

## References

- [r1] Guo, X., Zhang, Y., Zheng, L., Zheng, C., Song, J., Zhang, Q., ... & Zhang, Z. (2018). Global characterization of T cells in non-small-cell lung cancer by single-cell sequencing. Nature Medicine, 24(7), 978-985. 10.1038/s41591-018-0045-3 | year: 2018 | if: 58.7 | weight: 54.7

## Notes

- 父页：[[cd8_t_gzmk_tex_transitional]]（`GZMK+` 过渡/桥接语义的跨队列母状态）；本页为 **NSCLC C4 簇**的口径，二者面板不可互换。
- 队列语境：[[guo2018_nsclc_t_cell_scrnaseq_atlas]]；轨迹：[[monocle2_branched_exhaustion_trajectory_nsclc]]；克隆学：[[paired_tcr_clonotype_sharing_inter_tissue_nsclc]]。
- 关联特征页：[[nsclc_pre_exhausted_to_exhausted_ratio_prognostic_axis]]（C4/C5 : C6 比值预后轴）、[[nsclc_90gene_exhaustion_signature_human_specific_core]]、[[nsclc_checkpoint_expression_state_selectivity_pdcd1_ctla4_lag3_cd27]]。
- 同队列 CD8 兄弟状态：[[t_cd8_naive_lef1]]、[[cd8_t_c3_cx3cr1_effector_migratory_nsclc]]、[[cd8_t_c5_znf683_pre_exhausted_trm_like]]、[[cd8_t_c6_layn_exhausted_terminal_nsclc]]、[[mait_cell_trav1_2_slc4a10_gzmk]]。