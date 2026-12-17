---
id: at2_quiescent_wif1_hhip
type: cell_identity
granularity: cell_state
title: Quiescent Alveolar Type 2 Cell (WIF1+ HHIP+ CA2+ CDKN1A+; SFTPA1/SFTPC/ETV5-high)
aliases: [AT2, AT2-quiescent, Quiescent AT2, Alveolar type 2 cell, AT2 (WIF1+ HHIP+), AEC2, ATII]
cl_id: CL:0002063
parent: epithelial_cell
confused_with: [at2_signaling_wnt_wnt5a, club_cell, at1_cell]
core_signature:
  rna:
    pos: [WIF1, HHIP, CA2, CDKN1A, SFTPA1, SFTPC, ETV5]
    neg: [WNT5A, LRP5, CTNNBIP1]
  protein:
    pos: [SFTPC, SFTPA]
    neg: [CD45, CD31]
---

# Quiescent Alveolar Type 2 Cell (WIF1+ HHIP+ CA2+ CDKN1A+)

> **主导性 AT2 状态**（人类肺泡上皮中 AT2 的主体），以 **Wnt/Hedgehog 抑制剂**（`WIF1`、`HHIP`）与**细胞周期抑制因子**（`CDKN1A`/p21）为标志，同时保留表面活性物质程序（`SFTPA1`、`SFTPC`）与 `ETV5`[r1]。与 [[at2_signaling_wnt_wnt5a]] **在肺泡上皮中互混（intermingled）**[r1]。

## Contexts

### Homo sapiens · Lung (normal, alveolar parenchyma)
- **RNA** (`10x 3′ scRNA` + `Smart-seq2`): +WIF1[r1], +HHIP[r1], +CA2[r1], +CDKN1A[r1], +SFTPA1[r1], +SFTPC[r1], +ETV5[r1], lo:WNT5A[r1]
- **通路极性**：`WIF1`（Wnt 抑制因子）与 `HHIP`（Hedgehog 相互作用蛋白）= **Wnt/Hedgehog 抑制**表型；`CDKN1A` = **细胞周期抑制**，与「静息」定性一致[r1]
- **表面活性物质程序**：`hi:SFTPA1`、`hi:SFTPC`（AT2 身份内核），`+ETV5`（AT2 谱系 TF）[r1]
- **两个 AT2 簇的关系**：AT2 细胞构成**两个互混的肺泡簇**——本页的**静息 AT2** 与 10 倍稀少的 [[at2_signaling_wnt_wnt5a]]；二者**同处肺泡实质、互混而非分区隔离**[r1]
- **COPD / 肺气肿基因定位**：`SERPINA1` 与 `HHIP` 在人类**选择性表达于 AT2**；本页 `+HHIP` 是 COPD/emphysema 候选 culprit 细胞定位的直接载体[r1]

### Homo sapiens · Lung (viral receptor mapping)
- **Virus receptors**: `ACE2`（SARS/COVID-19 受体）与 `DPP4`（MERS 受体）**均落在 AT2**，本页与 [[at2_signaling_wnt_wnt5a]] 共担该定位 —— 见 [[lung_respiratory_virus_receptor_mapping]] [r1]

### Homo sapiens · Lung (disease-gene mapping)
- **Culprit nomination**: AT2 为 **COPD** 的**新候选 culprit 细胞**（`HHIP`、`SERPINA1`）[r1]

## Distinguishing

- **vs [[at2_signaling_wnt_wnt5a]] (AT2-s)**: AT2-s 是 **10 倍稀少**的伴生状态，以 `+WNT5A` `+LRP5` `+CTNNBIP1` `+TCF4/+TCF7L2`（Wnt 通路机器）与解毒基因 `+CP` `+GSTA1` `+CYP4B1` 定义；本页则以 `WIF1/HHIP`（**抑制** Wnt/Hedgehog）+ `CDKN1A`（周期抑制）为标志[r1]。**两态在肺泡上皮中互混**，故不可按空间位置切分，须用上述分子极性[r1]。
- **vs [[at1_cell]]**: AT1 为 `AGER+ CAV1+ HOPX+` 扁平型；注意 **人类 `HOPX` 在 AT1 与 AT2 中均表达**（小鼠为 AT1 限制），故 `HOPX` **不能**用于人肺 AT1/AT2 拆分；AT1 主控候选为 `MYRF`[r1]。
- **vs club cell (`SCGB1A1+`)**: club 为气道上皮，`SFTPC` 阴性[r1]。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., Chang, S., Conley, S. D., Mori, Y., Seita, J., Berry, G. J., Shrager, J. B., Metzger, R. J., Kuo, C. S., Neff, N., & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **身份定位**：本页为 **cell_state 粒度**——AT2 细胞（`CL:0002063`）的**主导/静息态**；AT2 共同身份内核由 `SFTPC/SFTPA1/ETV5` 承担，与 [[at2_signaling_wnt_wnt5a]] 共享。`parent` 指向 `epithelial_cell`（谱系祖先），AT2-s 页以本页为 `parent`[r1]。
- **为何是「主导」态**：AT2-s 丰度约为本页的 1/10（10x 层面），故注释 AT2 时**默认先落本页**，仅在 `WNT5A/LRP5/CTNNBIP1` 阳性时改判 AT2-s[r1]。
- **跨物种坑点**：`SERPINA1`、`PGC`、`WIF1`、`LYZ` 等 AT2 基因在人–鼠间表达模式分歧极大（≥20 倍差，p<0.05），且 `SERPINA1`/`HHIP` 在鼠侧是**从 AT2 切换到肺泡基质**的「表达切换（Type 3）」类 —— 见 [[human_lung_types_mouse_evolution_divergence]] [r1]
- **平台**：10x Chromium 3′ 通量 + Smart-seq2 深度；本图谱**不做批次校正**（跨供体比较限同一供体内）；解离诱导基因、核糖体/线粒体与 ambient RNA 被屏蔽 —— 见 [[human_lung_cell_atlas_travaglini2020]]、[[scrna_10x_3p]] [r1]。
- **本体**：`CL:0002063`（type II pneumocyte）[r1]。