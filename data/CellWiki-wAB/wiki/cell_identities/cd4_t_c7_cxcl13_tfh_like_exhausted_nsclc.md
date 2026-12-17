---
id: cd4_t_c7_cxcl13_tfh_like_exhausted_nsclc
type: cell_identity
granularity: cell_state
title: CD4-C7-CXCL13 TFH-Like Exhausted CD4+ T Cell — BCL6+ IL21+ CXCL13+ ICOS-hi CXCR5-lo PDCD1/CTLA4/HAVCR2/TIGIT-hi
aliases:
- CD4-C7-CXCL13
- CD4-C7
- C7_CD4-CXCL13
- exhausted CD4 T cell (NSCLC)
- TFH-like exhausted CD4
cl_id: CL:0002054
parent: cd4_t_cxcl13_th1_tfh_mixed
confused_with:
- cd4_t_c3_gnly_cytotoxic_effector_nsclc
- cd4_t_c9_ctla4_tumor_treg_foxp3_tnfrsf9_bimodal
- cd4_t_cxcl13_th1_tfh_mixed
- cd8_t_c6_layn_exhausted_terminal_nsclc
core_signature:
  rna:
    pos:
    - CXCL13
    - BCL6
    - IL21
    - ICOS
    - PDCD1
    - CTLA4
    - HAVCR2
    - TIGIT
    lo:
    - CXCR5
    neg:
    - FOXP3
    - CD8A
    - CD8B
---

# CD4-C7-CXCL13 TFH-Like Exhausted CD4+ T Cell — BCL6+ IL21+ CXCL13+ ICOS-hi CXCR5-lo PDCD1/CTLA4/HAVCR2/TIGIT-hi

> Guo 2018 NSCLC 的 **CD4-C7-CXCL13**：**肿瘤富集**的**耗竭 CD4⁺**，同时带 **TFH 样**特征 —— `BCL6+ IL21+ CXCL13+ ICOS-hi`，但 **`CXCR5`-low**；抑制性受体 `PDCD1/CTLA4/HAVCR2/TIGIT` 高。它是预后 **group 2** TIL 组成成分之一，也是 `PDCD1` 高表达（免疫检查点靶点）的 CD4 节点[r1]。

## Contexts

### Homo sapiens · Lung (NSCLC / treatment-naive; tumor, adjacent normal, peripheral blood)
- **RNA** (`plate-based deep full-length scRNA-seq` + paired αβ TCR, 12,346 T cells / 14 treatment-naive patients — 11 LUAD + 3 SqCC; 16 clusters): +CXCL13[r1], +BCL6[r1], +IL21[r1], +ICOS[r1] (hi), +PDCD1[r1], +CTLA4[r1], +HAVCR2[r1], +TIGIT[r1], lo:CXCR5[r1], -FOXP3[r1], -CD8A[r1], -CD8B[r1]
- **Cluster label**: `CD4-C7-CXCL13` —— 9 个 CD4 簇之一（含 2 个 Treg 簇）；原簇字符串收入 `aliases`[r1]
- **Tissue distribution**: **肿瘤富集**（observed/expected 方向）；与 [[cd4_t_c3_gnly_cytotoxic_effector_nsclc]] 的「血/癌旁富集」极性相反 —— CD4 区室的两极[r1]
- **TFH 样特征 + `CXCR5`-low**: 该簇同时携带 `BCL6/IL21/CXCL13/ICOS`（滤泡辅助样程序）与 `PDCD1/CTLA4/HAVCR2/TIGIT`（耗竭程序），但 **`CXCR5` 低** —— 即「TFH 样但不定位滤泡」的转录表型；作者未做 CXCR5 蛋白染色[r1]
- **耗竭分子读出**（Fig 4e,f 的检查点图谱）: `PDCD1` 高表达的三个簇之一是本簇（另两个为 CD8-C6-LAYN 与 CD4-C5-EOMES）；`CTLA4` 高见于肿瘤 Treg 与耗竭 CD8；`LAG3` **几乎局限于 CD8**（本簇 `LAG3` 低）→ 见 [[nsclc_checkpoint_expression_state_selectivity_pdcd1_ctla4_lag3_cd27]][r1]
- **预后分层归属（TCGA-LUAD 去卷积）**: 本簇属于 **group 2 肿瘤 TIL 组成**（与 CD8-C6-LAYN、TNFRSF9⁺ 激活 Treg 同组），该组 **OS 更差**（group 1 更好，P=0.001）→ 见 [[nsclc_pre_exhausted_to_exhausted_ratio_prognostic_axis]][r1]
- **CD4 分支轨迹**: CD4 侧轨迹的两个分量分别近似「细胞毒」与「耗竭」；本簇位于**耗竭侧**，与 CD8 轨迹的耗竭臂平行（分量方向在 CD8 与 CD4 之间恰好相反）[r1]
- **TCR / 克隆关系**: 与 C3-GNLY 及 C9 肿瘤 Treg 的克隆共享**有限**；本簇的克隆扩增弱于 CD8 耗竭簇与肿瘤 Treg（本队列克隆性极值集中在 CD8-C3 与 CD4-C3）[r1]
- **与 CD8 耗竭簇的关系**: 本簇与 [[cd8_t_c6_layn_exhausted_terminal_nsclc]] 在**耗竭程序上相邻**（`PDCD1/CTLA4/HAVCR2/TIGIT` 共有），但 `CXCL13` 阳性 CD4 与 `CXCL13` 阳性 CD8 的**谱系身份不同**（`+CD4/-CD8A/-CD8B` vs `+CD8A/+CD8B`）[r1]

### Homo sapiens · Lung (NSCLC / treatment-naive)
- **表型 panel caveat**: 本队列**未报告** `TOX2`/`BHLHE40`，也没有 `CXCR5`⁺ 的定量 —— 因此「混合 Th1/Tfh」的判定只到 `BCL6/IL21/ICOS` 层，不外延到其他队列的 Th1/Tfh 混合定义[r1]

## Distinguishing

- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]（父页，HCC `C10_CD4-CXCL13` + TNBC CD4-CXCL13）**: 父页以 `CXCL13 TIGIT ICOS CTLA4 PDCD1`（HCC）或 `+CXCR5/+TOX2/+BHLHE40`（TNBC）定义；本页在 NSCLC 中明确报告 **`BCL6/IL21` + `CXCR5`-low** 的 TFH 样组合。三者为**不同队列、不同定义深度**的 `CXCL13+` CD4 状态，**簇名不可互认、`CXCR5` 极性相反**（TNBC `CXCR5+` vs 本页 `CXCR5-lo`）[r1]。
- **vs [[cd4_t_c3_gnly_cytotoxic_effector_nsclc]]（C3）**: C3 为 `TBX21-hi GNLY+ PRF1+` 且耗竭低、**血/癌旁富集**、克隆扩增最高；本页耗竭分子高、**肿瘤富集**、克隆扩增弱 —— 同一 CD4 区室的两极[r1]。
- **vs [[cd4_t_c9_ctla4_tumor_treg_foxp3_tnfrsf9_bimodal]]（C9）**: Treg 为 `FOXP3+`（本页 `-FOXP3`），且 Treg 的 `CTLA4` 更高、`TNFRSF9` 双峰 —— 二者共享 `CTLA4/TIGIT/ICOS` 但分别是常规 CD4 与 Treg 谱系[r1]。
- **vs [[cd8_t_c6_layn_exhausted_terminal_nsclc]]（CD8-C6）**: 共享耗竭 panel（`PDCD1/CTLA4/HAVCR2/TIGIT`），但 C6 为 `+CD8A/+CD8B/+ITGAE/LAG3-hi`，本页 `LAG3` 低（本队列 LAG3 几乎限于 CD8）[r1]。
- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]（小鼠/肺 Th1-like CXCL13+ CD4）**: 该页以 `IFNG/TBX21` 定义纯 Th1-like；本页是**人 NSCLC** 队列、且明确配置 TFH 样模块（`BCL6/IL21/ICOS`）── 不同物种/队列，不可互替[r1]。
- **vs [[cd4_tfh_il6st]]（经典 Tfh）**: 经典 Tfh 以 `BCL6` 主导且**无耗竭程序**，本页叠加 `PDCD1/CTLA4/HAVCR2/TIGIT` 且 `CXCR5`-low[r1]。

## Annotation Pitfalls

- **`CXCR5` 的「低」是转录层读数**: 该队列为 plate-based 全长测序但仍未做 CXCR5 蛋白共染；`CXCR5-lo` 与「非滤泡定位」之间没有空间/蛋白证据 —— 不得写成「本簇不在三级淋巴结构内」[r1]。
- **「TFH 样」不等于 Tfh 谱系**: `BCL6/IL21/CXCL13/ICOS` 是**共表达观察**；无 `Bcl6` 谱系追踪、无 TCR 依赖性生发中心功能验证[r1]。
- **`CXCL13` 低丰度易 dropout**: 单细胞 `CXCL13-` 不能排除本簇；须以 `PDCD1/CTLA4/HAVCR2/TIGIT` + `ICOS/BCL6` 的集合 panel 判定（见 [[nsclc_checkpoint_expression_state_selectivity_pdcd1_ctla4_lag3_cd27]]）[r1]。
- **预后归属是「组成型」而非「细胞型」证据**: group 2（本簇 + CD8-C6 + TNFRSF9⁺ Treg）与更差 OS 的关联来自 **TCGA-LUAD bulk 去卷积**（CIBERSORT），不是单细胞层面的因果；且该关联**在 SqCC 中不出现**[r1]。
- **`LAG3` 在本队列几乎限于 CD8**: 因此不得用 `LAG3` 判读本簇；`LAG3` 的极性在跨队列间有冲突记录（见 [[cd8_t_exhausted_layn]] 与 `contradictions.md`）[r1]。
- **`CD4` dropout + 需反向门控**: 以 `+CD3D/+CD3E` + `-CD8A/-CD8B` + `-FOXP3` 确认常规 CD4 身份[r1]。
- **cluster 名不可跨队列搬运**: `CD4-C7-CXCL13` 是 Guo 2018 内部标签；HCC 的 `C10_CD4-CXCL13`、CRC 的 `c24_CD4_Th1-CXCL13` 与其它队列的 `CD4-CXCL13` 各自独立[r1]。
- **CD4 侧轨迹的两个分量与 CD8 侧相反**: 引用「耗竭分量」时必须注明是 CD4 还是 CD8 的轨迹读数，不可混用（见 [[monocle2_branched_exhaustion_trajectory_nsclc]]）[r1]。
- **`PDCD1`-hi 不等于「对 PD-1 阻断有反应」**: 本队列是 treatment-naive、无疗效随访的单细胞图谱；`PDCD1` 表达只是**靶点可及性**的转录证据[r1]。
- **样本量与患者构成**: 14 例（11 LUAD / 3 SqCC）—— 亚组（SqCC n=3）不足以做独立簇频统计[r1]。

## References

- [r1] Guo, X., et al. (2018). Global characterization of T cells in non-small-cell lung cancer by single-cell sequencing. Nature Medicine. 10.1038/s41591-018-0045-3 | year: 2018 | if: 58.7 | weight: 54.7

## Notes

- 队列语境：[[guo2018_nsclc_t_cell_scrnaseq_atlas]]；检查点表达图谱见 [[nsclc_checkpoint_expression_state_selectivity_pdcd1_ctla4_lag3_cd27]]。
- 预后组成轴见 [[nsclc_pre_exhausted_to_exhausted_ratio_prognostic_axis]]（本簇属 group 2）。
- 同区室伙伴：[[cd4_t_c3_gnly_cytotoxic_effector_nsclc]]、[[cd4_t_c9_ctla4_tumor_treg_foxp3_tnfrsf9_bimodal]]；CD8 侧耗竭对照：[[cd8_t_c6_layn_exhausted_terminal_nsclc]]。
- 父页 [[cd4_t_cxcl13_th1_tfh_mixed]] 保留既往队列（HCC/TNBC）的 `CXCL13+` CD4 记录；本页为其 NSCLC treatment-naive 的 `CXCR5-lo` TFH-like 耗竭记录的**并列页**。