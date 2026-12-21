---
id: treg_il10_isc_selfrenewal_feedback_axis
type: feature
feature_kind: program
title: Treg–IL-10 ISC Self-Renewal Feedback Axis
aliases: [Treg–IL-10–ISC axis, IL-10 ISC niche feedback, Treg negative feedback on ISC differentiation]
modalities: [rna, protein]
key_cells: [cd4_treg, intestinal_stem_cell_lgr5, isc_mhcii_neg_quiescent_isc1]
---

# Treg–IL-10 ISC Self-Renewal Feedback Axis

> **LP `CD45+` 单细胞图谱把 Treg 定为 `Il10` 的主导来源**；IL-10 作用于 ISC，**扩张 ISC 池、把 pseudotime 拉向 stem-like 端（ISC-I）、并提高 clonogenicity**。这是对抗 Th1/Th2/Th17 促分化信号的**负反馈臂**[r1]。

## Composition / Mapping

- **配体来源**：`CD45+` LP 24,649 cells 中，**[[cd4_treg]] 是 `Il10` 的主导产出者**（其余免疫簇贡献低）[r1]。
- **受体臂**：IEC/ISC 表达 `Il10rb`（`Il10ra` 低，仅 bulk qPCR 可测）[r1]。
- **细胞结局**：IL-10 处理类器官 → **ISC 扩张**、pseudotime **向 stem-like（ISC-I）端偏移**、**clonogenicity ↑** —— 见 [[organoid_cytokine_clonogenicity_assay]] 与 [[isc_pseudotime_isc1_isc2_isc3_diffusion_map]][r1]。
- **反向臂（对照）**：**IFNγ（Th1）、IL-13（Th2）、IL-17A（Th17）** → **↓ISC 池、↑TA、pseudotime 向分化端**（见 [[th_cytokine_isc_differentiation_lineage_skew]]）[r1]。
- **独立臂**：**IL-22** → ↑enterocyte 数目 + ↑类器官生长，**与 IL-10 不同向**，不可合并为「抗炎 IL」[r1]。

## Cross-modal Behavior

- **RNA (`10x 3' scRNA`, `CD45+` LP)**：`Il10` 的簇间分布是**唯一**把 Treg 认成主导来源的证据层级 —— 属**表达相关性**，非分泌蛋白定量[r1]。
- **RNA (`10x 3' scRNA`, `EPCAM+` IEC + 类器官)**：细胞因子处理后的 IEC 状态分布移位（ISC 比例、pseudotime 位置）是本轴的读出[r1]。
- **Phenotype (`organoid clonogenicity`，reseed 后 day-3，n=6/组)**：功能性干性读数（克隆形成能力）[r1]。
- **In vivo 检验**：Treg 缺失（Foxp3-DTR）→ ISC 池下降、ISC-I ↓ / ISC-II·III ↑ —— 与本轴的**预测方向一致**（见 [[foxp3_dtr_treg_depletion_aberrant_iec_differentiation]]）[r1]。

## Specificity & Pitfalls

- **`Il10` 转录 ≠ IL-10 蛋白分泌**：LP scRNA-seq 只给转录本；「Treg 是主导来源」缺蛋白层（ELISA/胞内染色）验证[r1]。
- **IL-10 与 IL-22 不可互替**：两者同属「抗炎/屏障」语汇但表型不同向（IL-10 → 干性；IL-22 → enterocyte 与类器官生长）[r1]。
- **类器官 ≠ 体内生态位**：体外 IL-10 直接作用于上皮；体内 IL-10 还可能经 DC/macrophage 间接作用（本系统未拆解）[r1]。
- **`Il10ra` 低表达只见于 bulk qPCR**：受体亚基的单细胞层面检出弱，故「ISC 直接感受 IL-10」的受体证据强度有限[r1]。
- **Treg 缺失表型的混杂**：Foxp3-DTR 同时引起 `CD4+` T 细胞在 MLN/LP/隐窝旁增多（含促炎 Th），因此 ISC 池变化不能全部归因于「IL-10 减少」[r1]。
- **不写「Treg 直接接触 ISC」**：本轴的证据是**可溶性因子 + 类器官**，无 Treg–ISC 的直接接触/突触证据[r1]。

## References

- [r1] Biton, M., Haber, A. L., Rogel, N., Burgin, G., Beyaz, S., Schnell, A., Ashenberg, O., Su, C.-W., Smillie, C., Shekhar, K., Chen, Z., Wu, C., Ordovas-Montanes, J., Alvarez, D., Herbst, R. H., Graham, D. B., Yu, M., Regev, A., & Xavier, R. J. (2018). T helper cell cytokines modulate intestinal stem cell renewal and differentiation. Cell, 175(5), 1307-1320.e22. 10.1016/j.cell.2018.10.008 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **系统语境**：[[biton2018_th_cytokine_isc_organoid_coculture]]（`CD45+` LP scRNA-seq、极化的 Th1/Th2/Th17/Treg 共培养、重组 IL-10/IL-22/IL-13/IL-17A/IFNγ 类器官处理）。
- **模型陈述**（作者原文口径）：**ISC–Th/MHCII 轴「滴定」腔内炎症信号，Treg 作为负反馈补回 ISC 池**[r1]。
- **与 T 细胞缺陷的对读**：T 细胞全缺（nude / TCRβ-KO）→ **ISC 池扩张**（[[tcell_deficiency_isc_expansion_nude_tcrb_ko]]），说明稳态下 T 细胞总体对 ISC 是**净负向**；Treg 臂是其中的**正反馈分支**——两者方向相反但不矛盾，属分层效应[r1]。