---
id: at2_signaling_wnt_wnt5a
type: cell_identity
granularity: cell_state
title: AT2-Signaling (AT2-s) — Wnt-Active Alveolar Type 2 State (WNT5A+ LRP5+ CTNNBIP+ TCF4/TCF7L2; CP+ GSTA1+ CYP4B1+)
aliases: [AT2-s, AT2-signaling, AT2-s-WNT5A, Wnt-active AT2, Alveolar type 2 cell (signaling), AT2stem-like (human provisional)]
cl_id: CL:0002063
parent: at2_quiescent_wif1_hhip
confused_with: [at2_quiescent_wif1_hhip, club_cell, at1_cell]
core_signature:
  rna:
    pos: [WNT5A, LRP5, CTNNBIP1, TCF4, TCF7L2, CP, GSTA1, CYP4B1]
    neg: [WIF1, HHIP]
  protein:
    pos: [SFTPC]
    neg: [CD45, CD31]
---

# AT2-Signaling (AT2-s) — Wnt-Active Alveolar Type 2 State

> AT2 的**少见伴生态**（10x 层面丰度为静息 AT2 的 **1/10**），以 **Wnt 通路机器**（`WNT5A`、`LRP5`、`CTNNBIP1`、`TCF4`/`TCF7L2`）+ **解毒代谢基因**（`CP`、`GSTA1`、`CYP4B1`）为标志；被提为**小鼠 AT2stem（肺泡干细胞）的暂定人类同源物**[r1]。与 [[at2_quiescent_wif1_hhip]] **在肺泡上皮中互混**[r1]。

## Contexts

### Homo sapiens · Lung (normal, alveolar parenchyma)
- **RNA** (`10x 3′ scRNA`): +WNT5A[r1], +LRP5[r1], +CTNNBIP1[r1], +TCF4[r1], +TCF7L2[r1], +CP[r1], +GSTA1[r1], +CYP4B1[r1]
- **Wnt 程序**：`WNT5A`（非经典 Wnt 配体）+ `LRP5`（Wnt 共受体）+ `CTNNBIP1`（β-catenin 互作抑制因子）+ `TCF4`/`TCF7L2`（Wnt 下游 TCF TF）——**一整套 Wnt 机器的正向配置**，与静息 AT2 的 `WIF1`/`HHIP` 抑制态**极性相反**[r1]
- **解毒/代谢程序**：`+CP`（铜蓝蛋白）、`+GSTA1`（谷胱甘肽 S-转移酶）、`+CYP4B1`（细胞色素 P450）[r1]
- **丰度**：**比静息 AT2 少 10 倍**（10x 层面）[r1]
- **谱系定位**：`SFTPC+` 等 AT2 身份内核保留；被作者表述为**小鼠 AT2stem 肺泡干细胞的暂定人类同源物**（provisional）——即**祖细胞状态签名**，不是独立谱系[r1]
- **两个 AT2 簇的关系**：AT2 细胞构成**两个互混的肺泡簇**（静息 AT2 与 AT2-s），**同处肺泡实质、互混而非分区**[r1]

### Homo sapiens · Lung (viral receptor mapping)
- **Virus receptors**: `ACE2`（SARS/COVID-19）与 `DPP4`（MERS）**在 AT2 细胞中**；本状态与静息 AT2 共担该 AT2 层面的定位 —— 见 [[lung_respiratory_virus_receptor_mapping]] [r1]

## Distinguishing

- **vs [[at2_quiescent_wif1_hhip]]**: 静息 AT2 以 `WIF1`+`HHIP`（Wnt/Hedgehog **抑制**）+ `CDKN1A`（周期抑制）为标志；本页为 `WNT5A/LRP5/CTNNBIP1/TCF4/TCF7L2` **正向 Wnt 机器** + `CP/GSTA1/CYP4B1` 解毒谱[r1]。**二者互混于肺泡上皮**，故只能按分子极性、不能按位置判分[r1]。
- **vs [[at1_cell]]**: AT1 为 `AGER+ CAV1+`；注意人类 `HOPX` 在 AT1 与 AT2 **均表达**（小鼠为 AT1 限制），`HOPX` 不可作人肺 AT1/AT2 判据；AT1 主控候选 `MYRF`[r1]。
- **vs club cell**: club 为气道上皮 `SCGB1A1+`，`SFTPC−`[r1]。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., Chang, S., Conley, S. D., Mori, Y., Seita, J., Berry, G. J., Shrager, J. B., Metzger, R. J., Kuo, C. S., Neff, N., & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **身份定位**：本页为 **cell_state 粒度**，`parent: at2_quiescent_wif1_hhip`（AT2 主导态），表示这是 AT2 的**伴生状态**而非独立类型；AT2 共同身份内核（`SFTPC/SFTPA1/ETV5`）与静息页共享[r1]。
- **「AT2stem 同源物」的表述强度**：作者用 **provisional human homologue**（暂定同源物）措辞——**不得**写成「人类 AT2 干细胞已被确认」；该定性基于 `Wnt` 活跃 + 解毒程序的**祖细胞状态签名**，缺少人侧的功能谱系示踪证据[r1]。
- **丰度坑点**：10x 层面 1/10 的稀少度意味着**浅测序样本中可能整簇丢失**；若未见 AT2-s，不可据以断言其不存在，应先查测序深度与细胞数[r1]。
- **平台**：10x Chromium 3′ + Smart-seq2；本图谱**不做批次校正**，解离诱导基因、核糖体/线粒体与 ambient RNA 被屏蔽 —— 见 [[human_lung_cell_atlas_travaglini2020]]、[[scrna_10x_3p]] [r1]。
- **跨物种**：`WIF1` 等 AT2 基因在人–鼠间 ≥20 倍分歧（p<0.05）；AT2 侧的人–鼠分歧见 [[human_lung_types_mouse_evolution_divergence]] [r1]。
- **本体**：`CL:0002063`（type II pneumocyte）[r1]。