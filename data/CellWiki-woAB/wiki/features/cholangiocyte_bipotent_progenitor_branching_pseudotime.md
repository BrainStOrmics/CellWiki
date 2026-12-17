---
id: cholangiocyte_bipotent_progenitor_branching_pseudotime
type: feature
feature_kind: program
title: Chol-1 Bipotent Progenitor Branching Trajectory to Cholangiocyte and Hepatocyte Fates (Slingshot / diffusion maps; bile-duct-localized by Visium + IHC)
aliases: [Chol-1 branching trajectory, Human liver bipotent progenitor bifurcation, ANPEP CD133 NOTCH2 progenitor module, Chol-1 to cholangiocyte and hepatocyte fates]
modalities: [rna, spatial]
key_cells: [cholangiocyte_bipotent_progenitor_anpep_notch2, hepatic_progenitor_chol2_chol6_proliferative, cholangiocyte_epcam_krt19_high, hepatocyte]
---

# Chol-1 Bipotent Progenitor Branching Trajectory

> 人肝配对 sc/sn 图谱用 **Slingshot 与 diffusion maps** 给出：**Chol-1 双潜能祖细胞（ANPEP/CD133+ FGFR3+ SOX9+ POU5F1+ FOXO3+ GATA6+ RUNX2+ SOX6+）向胆管细胞与肝细胞两个命运分叉**[r1]。此前该祖细胞状态**仅在体外**（organoid / 体外诱导）被观察到，本图谱把它提出为**原位候选生态位**[r1]。

## Composition / Mapping

- **Chol-1（起点）**: `+ANPEP`(CD133)[r1], `+FGFR3`[r1], `+SOX9`[r1], `+POU5F1`[r1], `+FOXO3`[r1], `+GATA6`[r1], `+RUNX2`[r1], `+SOX6`[r1]；**缺成熟胆管细胞 marker**（不表达 `AQP1/DEFB1/PIGR` 等 Chol-4 门控）[r1]
- **NOTCH2 信号模块（判别特征）**: `NOTCH2`, `RBPJ`, `MAML2/MAML3/MAML4` 在 Chol-1 enriched；并伴 endoderm 与 cell-cycle 通路[r1]
- **胆管侧分支**: [[cholangiocyte_epcam_krt19_high]]（Chol-4，`AQP1/KRT7/KRT8/KRT18/DEFB1/CD24/PIGR/ANXA4/SPP1`）及其中间的 [[hepatic_progenitor_chol2_chol6_proliferative]]（Chol-2 非增殖 / Chol-6 增殖；`KRT7 SOX9 CD24 HNF4A FOXA2 PROX1 ONECUT1/2 FGFR3 HES1 JAG1`）[r1]
- **肝细胞样侧分支**: [[cholangiocyte_cv_hepatocyte_like_cyp3a4]]（Chol-3，`CYP3A4 GPC6 AOX1 HNF4A` + 胆汁代谢转运体 `ABCA8/ABCA6/HAO1/ABCA1/SLC27A2`）→ [[hepatocyte]] 方向[r1]
- **Spatial 定位**: Chol-1 的 marker 表达经 **Visium + Human Protein Atlas IHC** 定位于**胆管（bile duct）** → 祖细胞生态位在胆管处，而非肝细胞索[r1]

## Cross-modal Behavior

- **模态偏好（强）**：Chol-1 为**核侧主导**（**621 nuclei vs 134 cells**）→ 该祖细胞状态在 scRNA-seq 中**大幅欠采样**，必须用 snRNA-seq 才能定出[r1]。
- **参考投影失配**：把该图谱 `scmap-cell` 投影到**既往健康肝 scRNA-seq 参考**时**只回收 Chol-4 与 Chol-1**，Chol-2/3/5/6 全部丢失 → 中间亚群**只有 sc+sn 合并图谱**才能解析[r1]。
- **供体一致性**：所有 Chol-1..6 亚簇在**4 例供体均存在**（非供体伪影）→ trajectory 不是单例假象[r1]。
- **空间层可验证性**：CV/PP/IZ zonation 之外，胆管定位是本页唯一有原位证据的"祖细胞 niche"陈述[r1]。

## Specificity & Pitfalls

- **"此前只在体外"是核心限定**：Chol-1 的原位状态主张基于 **Visium + IHC 的 marker 定位**（即"marker 在胆管"），**不是**功能性的谱系追踪 —— 不得写成"已证明人肝存在双潜能祖细胞"[r1]。
- **trajectory ≠ 分化方向**：Slingshot / diffusion maps 给出的是**伪时序相关性**，无 RNA velocity / 谱系条码 / 克隆证据支持方向性[r1]。
- **与 Aizarani 2019 的 TROP2^int 祖细胞不是同一实体**：[[epcam_trop2int_bipotent_progenitor]]（[Aizarani 2019]，TROP2 梯度中段、`+HES1 +PROX1 +SFRP5 +FGFR2 +FGFR3`）与本页 Chol-1（`ANPEP/CD133` + NOTCH2 模块）来自**不同数据集、不同判型体系**，且本图谱无 TROP2 框架；不得互相当作同一簇（详见 `contradictions.md`）[r1]。
- **ANPEP/CD133 的门控语境**：`ANPEP` 是分选常用表面标记（CD133），在此是**转录本**阳性；IHC 支持其胆管定位，但"CD133+ 即祖细胞"在跨器官语境中并不成立[r1]。
- **增殖臂须分开**：Chol-6 是同一祖细胞对的**增殖**成员（附加 cell-cycle 基因）；不要把整个 Chol-2/Chol-6 群当作单一"增殖祖细胞"[r1]。
- **低丰度**：Chol-1 绝对计数小（621 nuclei）→ 比例置信区间宽；其"原位丰度"未由原位定量确认[r1]。

## References

- [r1] Andrews, T. S., Atif, J., Liu, J. C., Perciani, C. T., Ma, X. Z., Thippard, C., MacParland, S. A., et al. (2022). Single-cell, single-nucleus, and spatial RNA sequencing of the human liver identifies cholangiocyte and mesenchymal heterogeneity. Hepatology Communications, 6(4), 821-840. 10.1002/hep4.1854 | year: 2022 | if: na | weight: 1

## Notes

- **与 NOTCH2 的关系**：Chol-1 富集 NOTCH2 模块（`NOTCH2/RBPJ/MAML2-4`），而胆管分支的中间态亦带 `HES1/JAG1`（NOTCH 靶基因与配体）→ 提示 NOTCH2 是分叉的候选驱动，但本页仅有**表达相关性**[r1]。
- **相关页**：[[cholangiocyte_bipotent_progenitor_anpep_notch2]]、[[hepatic_progenitor_chol2_chol6_proliferative]]、[[cholangiocyte_cv_hepatocyte_like_cyp3a4]]、[[snrna_vs_scrna_cell_recovery_modality_stratification]]、[[andrews2022_human_liver_paired_sc_sn_rna_atlas]]。
- **与小鼠的对照缺口**：本页的 ALB+ 中间带肝细胞簇**无小鼠 zonation 对应**（见 [[hepatocyte_zonation_technology_discordance_interzonal]]），因此人–鼠祖细胞身份的一一对应同样未建立。