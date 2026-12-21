---
id: layn_layilin_immunosuppressive_axis_hcc
type: feature
feature_kind: gene
title: LAYN (Layilin) Immunosuppressive Axis — Shared Tumor-Treg + Exhausted-CD8 Gene; Negative Regulator of CD8 IFNγ; HCC Prognostic
aliases: [LAYN, Layilin, LAYN+ T cell, LAYN immunosuppressive axis]
modalities: [rna, protein]
key_cells: [cd4_t_treg_ctla4_tumor_enriched, cd8_t_exhausted_layn, cd4_t_peripheral_treg_ccr7_foxp3]
---

# LAYN (Layilin) Immunosuppressive Axis

> `LAYN`（Layilin）是 HCC 中**同时**高表达于**肿瘤 Treg** 与**耗竭 CD8⁺**的共享基因；蛋白在静息 PBMC 各亚群**不表达**、经 TCR 刺激后在 Treg 与 CD8⁺ 上诱导 >30%；其表达**与 LAG-3 互斥**；逆转录病毒过表达 **显著降低 CD8⁺ 的 IFNγ（p<0.05）**；TCGA-LIHC 中高 `LAYN` 对应**更短 DFS**。

## Composition / Mapping

- **受 LAYN 标记的两个细胞状态**（Zheng 2017 本队列）[r1]：
  - `C8_CD4-CTLA4`（肿瘤 Treg）→ [[cd4_t_treg_ctla4_tumor_enriched]]
  - `C4_CD8-LAYN`（耗竭 CD8⁺，TTC）→ [[cd8_t_exhausted_layn]]
- **在共享程序中定位**：`LAYN` 属于 exhaustion signature（82 基因）∩ tumor-Treg signature（401 基因）的 **22 个共享基因**之一（同列者含 `CTLA4`、`TIGIT`、`TNFRSF9`）→ [[tumor_treg_exhausted_cd8_shared_gene_program]] [r1]
- **表达特异性**：在 11 个 T 细胞簇中 `LAYN` **特异性高**于肿瘤 Treg（C8）与耗竭 CD8（C4）两簇；血与癌旁的 naive/记忆簇不表达[r1]
- **与之并列的肿瘤 Treg 标记**：`CCR8` 亦高表达于 C8，但 **CCR8 在 HCC 中不具备预后价值**（见下）——不要把 `CCR8+` 当作 `LAYN+` 的同义替代[r1]

## Cross-modal Behavior

- **RNA（Smart-Seq2 plate-based, full-length）**：`LAYN` 在 C4/C8 中高表达，是 C4 簇命名 marker[r1]
- **Protein（FACS / activation assay, 健康供者 PBMC）**：
  - **静息 PBMC 各亚群均不表达**——`CD14⁺` 髓系、B、CD4⁺、Treg、CD8⁺ 均为阴性[r1]
  - **活化诱导**：anti-CD3/anti-CD28 刺激 **2 天后** >30% 的 **Treg** 与 **CD8⁺** 呈 `LAYN+`（CD8⁺ 的时间窗为 day 1–6）；**常规 CD4⁺ 上仅极低**[r1]
  - **Treg 亚态偏好**：优先出现于 **`FOXP3⁺Helios⁺`** Treg（稳定、抑炎型）而非 `FOXP3⁺Helios⁻`[r1]
- **RNA 与蛋白的耦合是活化依赖的**：静止血内 T 细胞的 `LAYN` 转录本低，但经 TCR 刺激可迅速翻译出表面蛋白——**「静息 PBMC `LAYN` 蛋白阴性」不能读作「该细胞不是 LAYN 轴细胞」**[r1]

## Specificity & Pitfalls

- **与 LAG-3 互斥（关键门控）**：`LAYN` 蛋白出现于 **`PD-1⁺` 与 `PD-1⁻`** 细胞上，但**仅在 `LAG-3⁻` 细胞上**——即 `LAYN` 标记的是一个**独立于 `LAG3⁺` 耗竭亚群**的亚态。任何把 `LAYN` 与 `LAG3` 当同一耗竭矩阵处理的分析都会重复计数同一功能程序的两支[r1]
- **`PDCD1` 不是 `LAYN` 的替代**：`LAYN⁺` 跨越 `PD-1⁺/−`，故以 `PD-1` 门控会漏掉约一半 `LAYN⁺` 细胞[r1]
- **预后 ≠ 因果方向已在人体验证**：TCGA-LIHC（**CD3 归一化后**）高 `LAYN` → **更短 DFS**（log-rank **p=0.002**；**HR 1.62，95% CI 1.19–2.21**）[r1]
  - **必须做 CD3 归一化再解读**：`LAYN` 是 T 细胞基因，肿瘤纯度/T 浸润量本身即与预后相关；未归一化的 `LAYN` 生存关联含纯度混杂[r1]
  - **`CCR8` 在 HCC 中不具预后价值**——不要把其他癌种（如 CRC）的 `CCR8⁺` Treg 预后叙事搬到 HCC[r1]
  - **`PHLDA1` 与 `SNAP47`**（同为 C4 高表达）亦为高表达–不良预后[r1]
- **功能方向来自过表达，不是敲除**：逆转录病毒 **LAYN 过表达**使原代 CD8⁺ T 细胞的 **IFNγ 显著下降（p<0.05）** → 判为 **CD8 效应功能的负向调控者**；该结论无 CRISPR/敲低反向验证[r1]
- **样本量小**：功能验证为 **2–4 个样本/比较**（健康供者），效应量以 p 值陈述，未报告绝对值分布[r1]
- **蛋白层只在体外验证**：本队列仅对 LAYN 做了蛋白确认（另有 PD-1、LAG-3、Helios/FOXP3）；肿瘤组织原位 `LAYN` 蛋白未在本文中成像[r1]
- **本队列 n=6（TCR 分析 5 例）**，且 5/6 患者为 **HBV⁺** 背景；预后验证来自独立 TCGA-LIHC，但 TCGA-LIHC 中 HBV 状态与种族构成与本队列不同[r1]
- **不要写成 `LAYN` = Treg marker 或 = exhaustion marker**：它是**两者共享**的基因；单阳性 `LAYN⁺` 不能独立决定 CD4/Treg vs CD8/exhausted 的身份归属，须配 `+CD4/+FOXP3/+CTLA4` 或 `+CD8A/+ENTPD1/+CXCL13`[r1]

## References

- [r1] Zheng, C., Zheng, L., Yoo, J.-K., Guo, H., Zhang, Y., Guo, X., ... & Zhang, Z. (2017). Landscape of infiltrating T cells in liver cancer revealed by single-cell sequencing. Cell, 169(7), 1342-1356. 10.1016/j.cell.2017.05.035 | year: 2017 | if: 45.5 | weight: 41

## Notes

- 语境页：[[hcc_infiltrating_t_cell_smartseq2_zheng2017]]。
- 共享程序页：[[tumor_treg_exhausted_cd8_shared_gene_program]]；两个受标记细胞页：[[cd4_t_treg_ctla4_tumor_enriched]]、[[cd8_t_exhausted_layn]]。
- 预后对照：`CCR8`（HCC 中无预后价值）、`PHLDA1`、`SNAP47`（同为不良预后）[r1]。