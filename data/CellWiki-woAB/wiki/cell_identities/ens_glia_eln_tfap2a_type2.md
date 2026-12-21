---
id: ens_glia_eln_tfap2a_type2
type: cell_identity
granularity: cell_type
title: Enteric Glia Type 2 (ELN+ TFAP2A+ SOX8+ BMP8B+) and Type 3 (BCAN+ APOE+ CALCA+ HES5+ FRZB+)
aliases: [ENS glia type 2, ENS glia type 3, glia-2, glia-3, ELN+ enteric glia, BCAN+ enteric glia]
cl_id: CL:0000255
parent: ens_glia
confused_with: [ens_glia_dhh_rxrg_type1, enteric_neural_crest_progenitor, schwann_cell]
core_signature:
  rna:
    pos: [ELN, TFAP2A, SOX8, BMP8B, BCAN, APOE, HES5, FRZB]
    neg: [RET, DHH, RXRG, NTRK2, SNAP25]
---

# Enteric Glia Type 2 and Type 3

> 人肠神经胶质的另外两个亚型：**glia-2（`ELN+ TFAP2A+ SOX8+ BMP8B+`）** 与 **glia-3（`BCAN+ APOE+ CALCA+ HES5+ FRZB+`）**。二者与 [[ens_glia_dhh_rxrg_type1]]（glia-1）共同构成人胎肠胶质的**三级划分**，并共享泛肠胶质门控[r1]。

## Contexts

### Homo sapiens · Intestine (fetal, 12–17 PCW)
- **RNA** (`10x Chromium scRNA-seq`, 胎儿肠 12–17 PCW): 
  - **glia-2**: +ELN[r1], +TFAP2A[r1], +SOX8[r1], +BMP8B[r1]
  - **glia-3**: +BCAN[r1], +APOE[r1], +CALCA[r1], +HES5[r1], +FRZB[r1]
- **泛肠胶质门控（三类 glia 共享，本页两型同样适用）**: +FOXD3[r1], +MPZ[r1], +CDH19[r1], +PLP1[r1], +SOX10[r1], +S100B[r1], +ERBB3[r1]
- **`-RET`（硬约束）**: **全部肠胶质 `RET` 阴性**；`RET` 为神经元侧（A 支）高表达，不可用于胶质注释[r1]
- **时间动力学**: 晚期（12–17 PCW）肠神经样本中 **glia 比例上升**，早期（6–11 PCW）以神经母细胞为主[r1]
- **分化中间态**: **`COL20A1+` = 分化中胶质（differentiating glia）**，作者将其单列为介于 [[enteric_neural_crest_progenitor]] 与成熟 glia（本页三型）之间的状态[r1]

### Homo sapiens · Intestine (adult, 29–69 y)
- **RNA** (`10x Chromium scRNA-seq`): glia-2/glia-3 程序在成人肠胶质中延续；与胎儿共享泛胶质门控[r1]

## Distinguishing

- **vs [[ens_glia_dhh_rxrg_type1]]（glia-1）**: glia-1 = `DHH+ RXRG+ NTRK2+ MBP+`（结肠形式另带后部 HOX + `TFAP2B`）；本页两型**均不表达** glia-1 组合，并以 `ELN/TFAP2A/SOX8`（glia-2）与 `BCAN/APOE/HES5`（glia-3）分型[r1]。
- **glia-2 vs glia-3（本页内部）**: glia-2 以**弹性纤维/转录因子轴**（`ELN`、`TFAP2A`、`SOX8`、`BMP8B`）定义；glia-3 以**蛋白聚糖/Notch-拮抗轴**（`BCAN`、`APOE`、`HES5`、`FRZB`）定义。判别须用各自组合，泛胶质基因（`SOX10/PLP1/S100B/ERBB3`）无判别力[r1]。
- **vs [[enteric_neural_crest_progenitor]]**: ENCC 为 `SOX10+ FOXD3+` 但**未**表达 `MPZ/PLP1` 成熟胶质程序；本页两型已分化。`COL20A1+` 分化中胶质是二者之间的过渡状态，不应并入本页两型[r1]。
- **vs [[schwann_cell]]**: 同 `SOX10+ SOX9+`；肠胶质为肠壁限制、`-RET`。`MPZ` 在肠胶质中阳性（泛胶质门控之一），故**`MPZ+` 不可作为施万细胞判据**[r1]。

## Annotation Pitfalls

- **`RET` 阴性是硬约束**: Hirschsprung 病相关 `RET` 为神经元侧（A 支高、**B 支不高**）；**全部肠胶质 `RET−`**。任何把 `RET+` 细胞归为肠胶质、或把 `RET−` 肠胶质排除的注释都是错误的[r1]。
- **`CALCA+` ≠ 神经元**: glia-3 表达神经肽基因 `CALCA`；在肠道语境下不得据此判为神经元，须依 `SNAP25/ELAVL3` 阴性与 `SOX10/PLP1` 阳性分开[r1]。
- **`APOE`/`BCAN` 不是「反应性」证据**: 本文的 glia-3 为**发育期亚型**定义，**未**含任何疾病/损伤对照；不得据此把 `APOE+` 读成反应性胶质（如 CNS 的反应性星形胶质语境）[r1]。
- **`ELN` 的「弹性纤维生成」联想是注释性**: 本文仅报告 `ELN` 转录，无蛋白层或功能实验；`ELN+` 只能作分型标记，不能作为 glia-2 的基质合成功能结论[r1]。
- **两类 glia 未做原位验证**: 分支互斥（`BNC2` vs `SCGN/GRP`）经 smFISH 验证，但 glia-2/glia-3 的判别组合**未见原位确认**[r1]。

## References

- [r1] Elmentaite, R., Kumasaka, N., Roberts, N., Fleming, A., Zeitouni, R., Marini, L., ... & Teichmann, S. A. (2021). Cells of the human intestinal tract mapped across space and time. Nature, 597(7875), 250-256. 10.1038/s41586-021-03852-1 | year: 2021 | if: 50.5 | weight: 48

## Notes

- **主图谱页**: [[elmentaite2021_human_intestine_space_time_atlas]]。
- **一页两型（临时合并）**: glia-2 与 glia-3 按 manifest 合并于一页；若二者被后续文献补足蛋白层与功能证据，建议拆为两个 `cell_type` 子页并各自 `parent: ens_glia`。
- **与小鼠图谱不合并**: `parent` 挂 `ens_glia`（小鼠 `ENTG1–7`，Zeisel 2018）；本文 glia-1/2/3 与 ENTG 编号**无一一对应**，故不写入 aliases。
- **待补**: glia-2/glia-3 的 `ELN`/`BCAN`/`CALCA` 蛋白层验证；`COL20A1+` 分化中胶质的去向追踪（是否通向 glia-1/2/3 中某一型）。