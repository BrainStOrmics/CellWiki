---
id: kidney_collecting_duct_transitional_cell
type: cell_identity
granularity: cell_type
title: Collecting-Duct Transitional Cell (CD-Trans; Aqp2+ Atp6v1b1+ double-positive; Syt7+ Parm1+ Sec23b+) — NOVEL
aliases: [CD-Trans, Transitional cell (collecting duct), CD transitional cell, Cluster 8 (Park 2018), Aqp2+ Atp6v1b1+ double-positive cell]
cl_id: null
parent: kidney_collecting_duct_cell
confused_with: [kidney_principal_cell_aqp2, kidney_intercalated_cell_atp6v1b1]
core_signature:
  rna:
    pos: [Aqp2, Atp6v1b1, Syt7, Parm1, Sec23b]
    neg: [Slc12a3, Slc34a1, Nphs2, Kdr]
---

# Collecting-Duct Transitional Cell (CD-Trans; Aqp2+ Atp6v1b1+ double-positive) — NOVEL

> **本文最大的新细胞类型发现**（cluster 8）[r1]：集合管中的**双阳**群 —— 同时表达 PC 的水通道 `Aqp2` **与** IC 的 V-ATPase 亚基 `Atp6v1b1`，并以 `Syt7`、`Parm1`、`Sec23b` 作为自身判别标记[r1]。它不是「背景双联体/污染」，而是在**全部 7 个批次中均出现**、**应激与细胞周期基因均低**的稳定群，且在 Monocle 伪时序上位于 **IC 与 PC 之间**，并由谱系追踪证明**可以转换**（见 [[collecting_duct_ic_pc_interconversion_plasticity]]）。

## Contexts

### Mus musculus · Kidney (healthy adult, normal — whole-kidney droplet scRNA-seq)
- **RNA** (`scRNA`, 10x droplet, whole kidney; 7 male mice, 43,745 post-QC cells): **+Aqp2[r1], +Atp6v1b1[r1]**（**双阳** = 本簇的定义性特征）+Syt7[r1], +Parm1[r1], +Sec23b[r1]
- **Reproducibility across batches**: 该簇**在全部 7 个批次中均有贡献**（与本文对「簇必须保留 >4/7 批次贡献」的要求一致）—— 排除了单批次伪影[r1]
- **QC: not an artifact** (two directed analyses): ① 细胞周期基因**不高**（对照：clusters 9 与 16 是本文中**唯一**细胞周期高表达的两个簇）[r1]；② **应激基因不高** —— 故本簇既非增殖性中间体，也非应激/死亡细胞聚集体[r1]
- **Pseudotime** (`Monocle`, clusters 6–8): 过渡细胞位于 **IC 与 PC 两端之间**，即集合管是一条单一相互转换的连续谱（A-IC vs B-IC 与 PC vs 连接小管段分别位于两端附近）[r1] —— 见 [[kidney_principal_cell_aqp2]]、[[kidney_intercalated_cell_atp6v1b1]]
- **Lineage tracing** (`Cre-mTmG`, adult): **`Aqp2Cre`（PC 起点）→ 61.6% AQP2⁺ / 29.2% ATP6V1B1⁺ / 9.2% double-positive**；**`Atp6Cre`（IC 起点）→ 双阳过渡细胞 + ATP6V1B1⁻ 的 PC**[r1] —— 双向均有体内证据
- **Proliferation excluded**: 集合管簇无细胞周期基因富集 → 转换**不由增殖驱动**[r1]
- **Lineage origin**: **输尿管芽来源**的集合管簇群（clusters 6–8）[r1] —— 见 [[kidney_collecting_duct_cell]]、[[park2018_mouse_kidney_scrna_atlas]]
- **Notch context**: 该轴为 `Jag1`（[[kidney_intercalated_cell_atp6v1b1]] 发送）→ `Notch2`/`Hes1`（[[kidney_principal_cell_aqp2]] 接收）；**NICD 增益功能使 IC→PC 偏移**（↑AQP2⁺ 新 PC 共表达 `Aqp3`/`Hsd11b2`，↓ATP6V1B1⁺、↓ADGRF5⁺）[r1] —— 见 [[notch_jag1_hes1_intercalated_to_principal_axis]]
- **Disease relevance**: 叶酸性（folic-acid）小鼠 CKD 中 IC/PC **交替排列格局消失**、↑AQP2⁺/↓ATP6V1B1⁺/ADGRF5⁺，血总 CO₂ 下降；人 CKD 活检（n=91）PC/IC 比值升高 + ↑`HES1` + 更差纤维化评分[r1] —— 见 [[ckd_ic_to_pc_shift_metabolic_acidosis]]

## Distinguishing

- **vs [[kidney_principal_cell_aqp2]]**: PC 为 `Aqp2+` 且 **`Atp6v1b1-`**。判型必须**同时**检查 `Atp6v1b1` 与 `Aqp2`：`Aqp2+ Atp6v1b1+` → 本簇，不是 PC[r1]。
- **vs [[kidney_intercalated_cell_atp6v1b1]]**: IC 为 `Atp6v1b1+` 且 **`Aqp2-`**、`Jag1+`。本簇的 `Atp6v1b1` 单阳阈值下**不可**判为 IC。
- **不能判为双联体/环境 RNA（本文已排除）**: ① 在全部 7 批次出现；② 有**自身的判别标记**（`Syt7`/`Parm1`/`Sec23b`），非 `Aqp2`+`Atp6v1b1` 的线性叠加；③ 应激与细胞周期基因低；④ 伪时序居中 + 谱系追踪的双向证据[r1]。凡在**其他数据集**中遇到 `Aqp2+ Atp6v1b1+` 事件，仍须自行走这套排除流程，**不得**直接沿用本页结论。
- **vs [[kidney_dct_slc12a3_wnk]] / [[kidney_proximal_tubule_s1_s2_s3]]**: 本簇 `-Slc12a3`、`-Slc34a1`，且属**输尿管芽来源**集合管谱系[r1]。
- **非足细胞/非内皮排除**: 本簇属输尿管芽来源集合管簇群（clusters 6–8），与肾小球足细胞（`Nphs2`，见 [[kidney_podocyte_nphs1_nphs2]]）和内皮（`Kdr`，见 [[kidney_renal_endothelial_kdr]]）在本文谱系几何上分开，故 `-Nphs2`、`-Kdr`[r1]。
- **本体编号缺失**：本簇**无对应 CL 术语**（`cl_id: null`）—— 它是本文基于单细胞数据**新命名**的群体；不得强行借用 PC 或 IC 的 CL 编号。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., Mak, M., Knecht, A. L., Polak, L., Debnath, J., Gross, B., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- **粒度选择**: 本文把 cluster 8 作为**独立细胞类型**（21 个细胞类型之一）而非 PC/IC 的亚状态发布，并给出自身判别基因与谱系追踪证据 —— 故本页为 `granularity: cell_type`、`parent: kidney_collecting_duct_cell`。若后续文献证明它只是连续谱上的**任意切点**（参见本库其他「连续 vs 离散」矛盾的处理方式），应改挂 `cell_state`。
- **忠实度声明**：`core_signature` 的 5 项（`Aqp2`、`Atp6v1b1`、`Syt7`、`Parm1`、`Sec23b`）全部来自本文；`neg` 项由本图集的簇间分离（非集合管标记缺失）推出。
- **9.2% 数字的读法**：9.2% 是 **`Aqp2Cre` 追踪**后落在双阳态的比例（per traced cells），不是稳态下 cluster 8 的丰度，也不是「转换速率」——本文未做时间动力学定量[r1]。
- **技术 caveat**：7 只雄性小鼠；Monocle 伪时序为**相关性/排序**证据，方向性依赖 `Aqp2Cre`/`Atp6Cre` 两端追踪与 NICD 增益功能实验；NICD 为成人小管可诱导的**增益功能**（充分性）证据，不代表内源 Notch 通量[r1]。