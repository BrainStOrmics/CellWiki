---
id: enteric_interneuron_neurod6
type: cell_identity
granularity: cell_type
title: Enteric Interneuron (Branch A4; NEUROD6+; adult ENC10-like)
aliases: [Enteric interneuron, Branch A4 neuroblast, NEUROD6+ enteric neuron, A4 interneuron, ENC10-like interneuron, ENS interneuron]
cl_id: CL:0000151
parent: enteric_neuron
confused_with: [enteric_inhibitory_motor_neuron_etv1_scgn, enteric_excitatory_motor_neuron_bnc2, ens_glia, enteric_neural_crest_progenitor]
core_signature:
  rna:
    pos: [NEUROD6, ETV1, ELAVL3, SNAP25]
    neg: [SCGN, BNC2, SOX10, PLP1]
---

# Enteric Interneuron (Branch A4, NEUROD6+)

> 人胎肠神经 `ETV1+` **A 支**的第 4 个亚支（**A4**），以 **`NEUROD6+`** 判别，转录组对应成人肌间神经丛 **ENC10** 样神经元；在 Elmentaite 2021 的人类肠道时空图谱中被定义为**中间神经元（interneuron）**身份候选[r1]。

## Contexts

### Homo sapiens · Intestine (fetal, 12–17 PCW)
- **RNA** (`10x Chromium scRNA-seq`, 胎儿肠 12–17 PCW；与 V(D)J 配对): +NEUROD6[r1]（本支的核心判别基因）, +ETV1[r1]（**A 支共通门控**，与 B 支 `BNC2+` 相对）, +ELAVL3[r1], +SNAP25[r1]（泛神经元门控）
- **支内相对极性**: **`-SCGN`**（A1 抑制性运动神经元所特有）、**`-BNC2`**（B 支门控）——A4 与同支 A1 的分离不是靠递质酶，而是靠 `SCGN` 阴性与 `NEUROD6` 阳性[r1]
- **谱系上下文**: 起自 [[enteric_neural_crest_progenitor]]（ENCC，`SOX10+ FOXD3+`，6.5 PCW 起）→ 神经母细胞（neuroblast-dominated，6–11 PCW）→ A/B 双支；**A4 出现在神经母细胞向神经元分化之后**，与 A1（SCGN）为**同支兄弟**而非上下游[r1]
- **原位验证**: 分支层面（`BNC2` vs `SCGN`/`GRP`）经 **smFISH 在 15 PCW 回肠（n=2 标本）** 验证；**A4 的 `NEUROD6` 判别本身未单独做原位验证**[r1]

### Homo sapiens · Intestine (adult, 29–69 y)
- **RNA** (`10x Chromium scRNA-seq`): 成年肌间神经丛中的对应簇被注释为 **ENC10-like**，与本页 A4 状态在同一转录轴上[r1]
- **跨时期对应**: 该匹配是**跨发育阶段的转录相似性**（胎 12–17 PCW ↔ 成人 29–69 y），不是同一细胞在时间上的追踪[r1]

## Distinguishing

- **vs [[enteric_inhibitory_motor_neuron_etv1_scgn]]（A1）**: 同属 `ETV1+` A 支，但 A1 = **`SCGN+ GAL+ NOS1+ VIP+`**（抑制性运动神经元程序）；A4 = **`NEUROD6+ -SCGN`**。`SCGN` 与 `NEUROD6` 是这两支的互斥判别轴[r1]。
- **vs [[enteric_excitatory_motor_neuron_bnc2]]（B 支）**: B 支以 **`BNC2+`** 门控（B1 `NXPH4/NDUFA4L2`，B2 `PENK+`），且**不共享 `ETV1` 支程序**；A4 为 `ETV1+ BNC2−`[r1]。
- **vs [[ens_glia]]**: 肠胶质 `+SOX10 +PLP1 +MPZ`、`-SNAP25`、`-ELAVL3`，且**全部 `RET` 阴性**；本页为泛神经元 `+SNAP25 +ELAVL3`[r1]。
- **vs [[enteric_neural_crest_progenitor]]**: ENCC 为 `SOX10+ FOXD3+` 的未分化态；A4 已退出神经母细胞态（`-SOX10`）[r1]。

## Annotation Pitfalls

- **取样缺口不得读作「不存在」**: A 支的 **A2（`GRP+ NTNG1/NXPH2`，混合 IPAN/中间神经元）与 A3（`GRP+`，成人 PIN3/PSN3 样）在 12–17 PCW 未被回收**。作者自陈该缺席**可能是取样式（glia 在肠神经样本中数量远超神经元，神经元亚支被稀释）**，而非发育时相上真正缺如[r1]。**禁止**据「A2/A3 缺席」推断这两个亚支在人类胎儿期不存在。
- **`NEUROD6` 不是 CNS 专属**: `NEUROD6` 常被当作 CNS 兴奋性神经元标志；本页是人肠神经元的判别基因。跨器官套用该基因的「兴奋性」语义是越界的[r1]。
- **A4 ≠ 递质定型**: 本页身份由 `NEUROD6` 判别，**未**在本文中给出 A4 的递质表型（胆碱能/硝能）直接证据；不得由 `ETV1+` 支归属反推其为抑制性[r1]。
- **A1/A4 与 A2/A3 的层次不同**: A1/A4 是由胎 12–17 PCW 数据直接观测到的支，A2/A3 的命名来自支内程序（`GRP`）的预期与成人对应的移植；把四支视为**同等证据级别**的并列实体是过度解读[r1]。

## References

- [r1] Elmentaite, R., Kumasaka, N., Roberts, N., Fleming, A., Zeitouni, R., Marini, L., ... & Teichmann, S. A. (2021). Cells of the human intestinal tract mapped across space and time. Nature, 597(7875), 250-256. 10.1038/s41586-021-03852-1 | year: 2021 | if: 50.5 | weight: 48

## Notes

- **主图谱页**: [[elmentaite2021_human_intestine_space_time_atlas]]（~428,000 细胞 / 133 细胞类型；胎 6–17 PCW → 成人 29–69 y）。
- **`parent` 选型**: 借挂 `enteric_neuron`（`CL:0000151`），表示其为泛肠神经元身份，**不表示与小鼠 ENT1–9 的 `CL:0000151` 编号体系存在一一对应**。
- **命名对应**: 本文用**分支编号（A1–A4 / B1–B3）**描述**胎儿**神经母细胞，用 **ENC1–ENC10** 描述**成人**肌间神经元簇；A4 ↔ ENC10-like 的映射是作者给出的转录相似性对应，非克隆追踪。
- **待补**: A4 的递质/神经肽表型（如是否共表达 `Chat`/`Nos1`）；A2/A3 在更大样本或更长期胎儿队列中的回收；`NEUROD6` 蛋白层（IHC/RNAscope）验证。