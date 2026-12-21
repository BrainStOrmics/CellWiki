---
id: ilc3_il7r_lti_like
type: cell_identity
granularity: cell_state
title: ILC3-IL7R LTi-like Innate Lymphoid Cell (CCR7+ IL7R+ GPR183+ LTB+ IL23R+)
aliases: [ILC3-IL7R, ILC3_IL7R, LTi-like ILC3, LTi cell, t_ILC3-IL7R, lymphoid tissue inducer-like ILC]
cl_id: CL:0001069
parent: immune_cell
confused_with: [cd4_tfh_il6st, b_cell_bfoc_germinal_center_like, nk_cell, dendritic_cell]
core_signature:
  rna:
    pos: [CCR7, IL7R, GPR183, LTB, IL23R]
    neg: [CD3E, CD8A, CD19, CD68]
---

# ILC3-IL7R LTi-like Innate Lymphoid Cell (CCR7+ IL7R+ GPR183+ LTB+ IL23R+)

> `CCR7+ IL7R+ GPR183+ LTB+ IL23R+` 的第三群固有淋巴细胞：表现为**淋巴组织诱导（LTi）样**表型，与 [[b_cell_bfoc_germinal_center_like]] 协同扩增，是 TLS 样环路中**不依赖髓系的淋巴组织构建轴**。

## Contexts

### Homo sapiens · Breast (TNBC / anti-PD-L1 + paclitaxel)
- **RNA** (`10x 5' scRNA-seq`): +CCR7[r1], +IL7R[r1], +GPR183[r1], +LTB[r1], +IL23R[r1], -CD3E[r1], -CD8A[r1], -CD19[r1], -CD68[r1]
- **Identity reading**: `CCR7`+`IL7R`+`GPR183`+（`EBI2`）`LTB`+`IL23R`+ —— 典型 LTi 样 ILC3 程序；`LTB`（淋巴毒素 β）是其组织构建效应分子的转录标志[r1]
- **TLS / 淋巴组织组织者角色**: 被判为 TLS 样的淋巴组织组织者（lymphoid tissue organizer）群体，与 [[b_cell_bfoc_germinal_center_like]] 在**联合治疗后协同扩增**（紫杉醇单药则不扩增）[r1]
- **Correlation**: 丰度与 `Bfoc` 相关，并在联合治疗应答者中同步升高（见 [[cxcl13_t_bcell_tam_tls_circuit]]）[r1]
- **Baseline response association (Pi)**: 基线丰度高 → **两种方案（单药与联合）均**预测有利应答（与 cDC1/pDC 的「仅单药」不同）[r1]
- **Treatment dynamics**: 联合治疗后上升；与 [[cd8_t_cxcl13_exhausted_effector]] / [[cd4_t_cxcl13_th1_tfh_mixed]] / [[cdc1_cross_presenting_tnbc]] 同属联合应答者的协同扩张群[r1]
- **Niche context**: 预测的 TLS 样聚集体成员（与 Bfoc、CXCL13+ T、cDC1、proinflammatory TAM 同组）[r1]

### Homo sapiens · Breast (TNBC / other ILC clusters, for contrast)
- **RNA** (`同一 ILC 区室`): 队列另检出其他 ILC 簇 —— `ILC1-CD160`、`ILC1-ZNF683`、`ILC1-FGFBP2/IL32`、`ILC2-CNOT2`、`ILC3-AREG`；本页仅承接 `ILC3-IL7R`[r1]
- **区分点**: `ILC3-AREG`（双调蛋白型 ILC3）与本簇在 ILC3 轴上分立；`ILC2-CNOT2` 为 ILC2 谱系[r1]

## Distinguishing

- **vs [[cd4_tfh_il6st]]（Tfh）**: 两者同为 TLS 内的辅助性淋巴细胞，但 Tfh 为 `+CD3E/+CD4` 的 T 细胞；本簇 `-CD3E`，为固有淋巴细胞（可被浆/膜型 `CD3` 阴性排除）[r1]。
- **vs [[b_cell_bfoc_germinal_center_like]]**: 二者同为 TLS 结构伙伴且共扩增，但 `Bfoc` 为 `+CD19/+MS4A1`；本簇 `-CD19/-MS4A1`[r1]。
- **vs [[nk_cell]] / [[nk_cd56bright_cd16low]]**: NK 细胞以 `GZMA/GZMB/PRF1/NCR1/NCAM1` 细胞毒程序定义；本簇以 `CCR7/IL7R/GPR183/LTB/IL23R` 的结构性程序定义[r1]。
- **vs [[dendritic_cell]]**: DC 为 `+FLT3/+HLA-DRA` 且具 cDC1/2/pDC 亚型标志；本簇为 `LIN-` 的 ILC（论文以 `CD3/CD19/CD68` 等阴性排除）[r1]。
- **LTi-like ≠ 胚胎 LTi**: 「LTi-like」是**成人肿瘤内表型类比**，非胚胎淋巴组织诱导细胞本体；该类比基于 `LTB/IL23R/IL7R/CCR7/GPR183` 程序而非发育谱系证据[r1]。

## Annotation Pitfalls

- **ILC 稀缺 + 5′ dropout**: ILC 在肿瘤浸液中占比极低，簇水平统计量对少量细胞高度敏感；比例变化不等于绝对计数变化[r1]。
- **`CD3E` 阴性排除是转录层**: 部分 ILC3 可携带 `CD3` 转录本或与 T 细胞存在 ambient RNA 混淆（见 [[ambient_rna_contamination]]）；须以 `CCR7/IL7R/GPR183/LTB` 正向程序共同确认[r1]。
- **`IL23R` 低表达**: 5′ scRNA 中 `IL23R` 丰度低，阴性 call 不构成排除；本簇定义为程序而非单一基因阈值[r1]。
- **「淋巴组织组织者」是功能推断**: 论文未做 `LTB` 蛋白/共培养或体内 LTi 功能验证；TLS 判断基于转录程序与细胞共变[r1]。
- **「两方案均预测有利应答」的显著性**: Pi 为**相关系数**而非分类器 AUC；单药臂 n 较小（约 11 例），须谨慎外推[r1]。
- **共扩增 ≠ 因果**: `ILC3-IL7R` 与 `Bfoc` 的共扩增为共变统计，未做扰动或通路阻断[r1]。
- **cluster 后缀命名**: 队列簇名 `ILC3-IL7R` 以标记命名；也写作 `ILC3_IL7R`；不得与 `ILC3-AREG` 混同[r1]。
- **纵向采样限制**: 仅 baseline / 4 周 / 进展三个时间点，反应分类于 8 周；无法解析更早的动力学[r1]。

## References

- [r1] Zhang, Y., et al. (2021). Single-cell analyses reveal key immune cell subsets associated with response to PD-L1 blockade in triple-negative breast cancer. Cancer Cell. 10.1016/j.ccell.2021.09.010 | year: 2021 | if: 48.8 | weight: 46.3

## Notes

- 谱系挂接：[[immune_cell]]（`LIN-` 固有淋巴区室，未强行挂 [[nk_cell]] 谱系；`CL:0001069` 借用 ILC 本体锚点）。
- 队列语境 [[tnbc_pd_l1_paclitaxel_zhang2021]]；关联特征页 [[cxcl13_t_bcell_tam_tls_circuit]]、[[pi_ti_response_index_axis]]。
- 本页只承接 TNBC 队列的 `ILC3-IL7R` 簇；`ILC1-CD160`、`ILC1-ZNF683`、`ILC1-FGFBP2/IL32`、`ILC2-CNOT2`、`ILC3-AREG` 暂无独立页，出现时另行建页避免重复。