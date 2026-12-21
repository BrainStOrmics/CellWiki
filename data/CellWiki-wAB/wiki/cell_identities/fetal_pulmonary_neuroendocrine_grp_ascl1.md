---
id: fetal_pulmonary_neuroendocrine_grp_ascl1
type: cell_identity
granularity: cell_type
title: Pulmonary Neuroendocrine Cell — GRP+ ASCL1+ Subtype (CHGA+ SYP+ TCF4/ID motifs; A-type SCLC-like signature; precursor states)
aliases: [Pulmonary NE cell, PNEC, GRP+ NE, Neuroendocrine (GRP+), Pulmonary neuroendocrine cell, NE (A-type), GRP+ neuroendocrine cell]
cl_id: CL:0000710
parent: epithelial_cell
confused_with: [fetal_pulmonary_neuroendocrine_ghrl_neurod1, tuft_cell, club_cell]
core_signature:
  rna:
    pos: [GRP, ASCL1, CHGA, SYP]
    neg: [GHRL, NEUROD1, RFX6]
  chromatin:
    motifs: [ASCL1, TCF4, ID]
    open: [GRP_locus]
  spatial:
    niche: distal_airway_near_tip
---

# Pulmonary Neuroendocrine Cell — GRP+ ASCL1+ Subtype

> 胎肺**两种神经内分泌（NE）细胞亚型**之一：`GRP+`、`ASCL1+`、`CHGA+`、`SYP+`，含 **precursor 状态**；转录程序对应 **A 型 SCLC-like** 签名，并带 `TCF4`/`ID` motif 富集[r1]。是**最早出现**的分化上皮细胞之一（5 pcw）[r1]。

## Contexts

### Homo sapiens · Lung (fetal / 5 pcw, earliest differentiated epithelium)
- **RNA** (`10x 3′ scRNA-seq`): +GRP[r1], +ASCL1[r1], +CHGA[r1], +SYP[r1]
- **时序**：**最早分化的上皮细胞在 5 pcw 已出现**；NE 两大类之一是其中最早的一群[r1]
- **Chromatin** (`scATAC-seq`): motif:ASCL1、motif:TCF4、motif:ID 富集；`GRP` locus 附近有 **NE 亚型特异的开放染色质**（与 GHRL⁺ 亚型不同）[r1]

### Homo sapiens · Lung (fetal / 11 pcw, distal)
- **Spatial** (`HCR` / `10x Visium`): **GRP⁺ 细胞在 11 pcw 更靠近 tip（distal）**；到最老样本时两种 NE 类型**在各级气道均可检出**[r1]
- **定位梯度**：NE 的分布随周龄沿 proximal–distal 轴扩展，与 [[fetal_lung_proximodistal_space_reflects_time_axis]] 一致[r1]

### Homo sapiens · Lung (fetal / organoid TF overexpression, 3d self-renewing medium)
- **功能扰动**：**ASCL1 过表达 → pulmonary NE precursors**；同类实验中 `NEUROD1`/`NEUROG3` 过表达则生成 GHRL⁺ NE precursor（对应另一亚型，见 [[fetal_pulmonary_neuroendocrine_ghrl_neurod1]]）[r1]
- **自调控**：ASCL1 存在**自我调控（autoregulation）**，与 `NEUROD1`/`NEUROG3`/`RFX6` 一并被记录[r1]
- **无效 TF**（过表达后无预测进展）：`RFX6`、`TFAP2A`、`PAX9`、`PROX1`、`NKX2-2` —— 即这些因子单独不足以驱动 NE 命运[NB: 见 caveat][r1]

### Homo sapiens · Lung (SCLC reference, signature comparison)
- **程序映射**：本亚型的转录程序对应 **A 型 SCLC-like（`ASCL1` 驱动型）**签名；另一亚型对应 **N 型（`NEUROD1` 驱动型）** —— 见 [[fetal_pulmonary_neuroendocrine_ghrl_neurod1]][r1]
- **caveat**：该对应为**转录程序签名层面的类比**，非肿瘤发生或细胞来源的证据，不得写作「NE 是 SCLC 的起源细胞」[r1]

## Distinguishing

- **vs [[fetal_pulmonary_neuroendocrine_ghrl_neurod1]]**: GHRL⁺ 亚型为 `GHRL+ TTR+ NEUROD1+ RFX6+ NKX2.2+ PROX1+`，`GRP`/`ASCL1` 极性低；本页 `+GRP +ASCL1` 且 `-GHRL -NEUROD1 -RFX6`。判别轴是 **`GRP/ASCL1` vs `GHRL/NEUROD1`** 的双极，而非染色质开放位点的单点差异[r1]。
- **中间态（可能过渡）**：存在**小的 `NEUROG3+` 中间 NE 亚群**，**共表达 `ASCL1`/`NEUROD1`**，作者判为 **putative transition toward GHRL⁺ NE**；判型时遇到共表达簇应优先落在该中间群而非硬分两类[r1]。
- **vs [[tuft_cell]]**: 两者共享部分 "NE/簇细胞" 标志语义（如 `ASCL1`-family vs `POU2F3` 程序）；本文中**tuft cell 在 scRNA-seq 中缺失、仅 HCR 检出 `POU2F3+`**（21–22 pcw 近端软骨气道，2/4 肺），故 10x 层面两者不会混淆，但 HCR 判型须以 `POU2F3` vs `GRP`/`ASCL1` 明确区分[r1]。
- **vs [[club_cell]] / 其他分化上皮**: NE 为 `CHGA+ SYP+` 内分泌颗粒程序；club/secretory 为 `SCGB1A1/SCGB3A2+ SFTPC−`，无 `CHGA/SYP`[r1]。
- **物种**：小鼠**缺 Ghrl⁺ NE**；成人人 `GHRL⁺` 细胞稀少，**可能落在 tuft cluster 内** —— 故成人样本中不得据 `GHRL+` 判为 NE 亚型[r1]。

## Annotation Pitfalls

- **NE 亚型不是只靠一个基因**：`GRP` 在 10x 3′ 上可 dropout，且 GRP⁺ 细胞量少；须与 `ASCL1`、`CHGA`、`SYP` 联合，并在 scATAC 层用 `GRP` locus 开放性与 `ASCL1`/`TCF4`/`ID` motif 交叉确认[r1]。
- **组织周龄覆盖不均**：本 atlas 的 144 个类型以**周龄为第一驱动**；NE 类型在两个年龄窗口（early/mid vs late）中的比例不可直接合并比较[r1]。
- **「precursor 状态」的读法**：本文把 NE 内的 precursor 状态作为**同一亚型内的状态**记录（`granularity` 层面未拆分）；注释时宜记 `prog:`/状态而非新建另一细胞类型[r1]。
- **modality 敏感性（重要）**：**ionocyte 与 tuft 在 scRNA-seq 中完全缺失**，只能靠 HCR 在 21–22 pcw 近端软骨气道检出 —— 这是本文明确列出的 modality-sensitivity caveat；对 NE 侧亦应理解为"scRNA 检出下限"而非无此细胞[r1]。
- **TF 过表达的边界**：ASCL1 过表达生成的是 **pulmonary NE precursors**（非成熟 NE），且实验为 3 天、自更新培养基 —— 不可外推为完整分化级联；同理「RFX6/TFAP2A/PAX9/PROX1/NKX2-2 过表达无进展」是**阴性结果**，不足以否证其在 NE 身份维持中的作用[r1]。
- **不可写「A 型 SCLC 起源」**：A/N 型 SCLC-like 只是**表达程序类比**；本文未做谱系追踪或致瘤实验[r1]。

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Jeng, Q., Polanski, K., Dong, Z., Bolt, L., Richardson, L., Mamanova, L., Madissoon, E., Dwaraka, N. E., Williams, S., Lawrence, J. E. G., Wendisch, D., Du, P., Huang, N., Zhou, J., Rawlins, E. L., ... & Meyer, K. B. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860. 10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **主干 context**：[[human_fetal_lung_multiomic_atlas_he2022]]；梯度原则见 [[fetal_lung_proximodistal_space_reflects_time_axis]]。
- **`parent` 语义**：`epithelial_cell`（谱系祖先）。本页是 NE 谱系的**主干页**（`CL:0000710`，pulmonary neuroendocrine cell），GHRL⁺ 亚型页以本页为 `parent` —— 该 `parent` 表达的是「同谱系、不同分子亚型」，**不**表示 GHRL⁺ NE 由 GRP⁺ NE 分化而来（中间 `NEUROG3+` 群才是候选过渡）[r1]。
- **`cl_id`**：`CL:0000710`（pulmonary neuroendocrine cell）由两亚型共用，属**借用锚点**，非亚型特异本体。
- **待补**：`GRP`/`ASCL1` 蛋白层（IF/HCR 已做部分）在 5 pcw 的定量；`NEUROG3+` 中间群的克隆/velocity 证据以证实其过渡方向；`GRP` vs `GHRL` 位点开放染色质的具体 cis 元件定位。