---
id: enteric_excitatory_motor_neuron_bnc2
type: cell_identity
granularity: cell_type
title: Immature Enteric Excitatory Motor Neuron (Branch B; BNC2+; B1 NXPH4+/NDUFA4L2+, B2 PENK+; ENC1–3-like)
aliases: [Branch B neuroblast, BNC2+ enteric neuron, B1 neuroblast, B2 neuroblast, Immature excitatory motor neuron, ENC1-ENC3-like neuron]
cl_id: CL:0000151
parent: enteric_neuron
confused_with: [enteric_inhibitory_motor_neuron_etv1_scgn, enteric_interneuron_neurod6, enteric_neural_crest_progenitor, ens_glia]
core_signature:
  rna:
    pos: [BNC2, ELAVL3, SNAP25, NXPH4, PENK]
    neg: [ETV1, SCGN, SOX10, PLP1]
---

# Immature Enteric Excitatory Motor Neuron (Branch B, BNC2+)

> 人胎肠神经母细胞的 **B 支**，以 **`BNC2+`** 门控、与 `ETV1+` A 支互为互斥；含 **B1（`NXPH4+ NDUFA4L2+`）** 与 **B2（`PENK+`）** 两个亚支，整体对应成人肌间神经元 **ENC1–3** 样簇，被判为**未成熟（immature）兴奋性运动神经元**[r1]。

## Contexts

### Homo sapiens · Intestine (fetal, 12–17 PCW)
- **RNA** (`10x Chromium scRNA-seq`, 胎儿肠 12–17 PCW): +BNC2[r1]（**B 支共通门控**）, +ELAVL3[r1], +SNAP25[r1]（泛神经元）, -ETV1[r1]（A 支门控，互斥）, -SCGN[r1]（A1 特有）
- **B1 亚支**: +NXPH4[r1], +NDUFA4L2[r1]
- **B2 亚支**: +PENK[r1]（前脑啡肽）
- **原位验证** (`smFISH`, 15 PCW 回肠，n=2 标本): `BNC2` 与 `SCGN`/`GRP` 的**互斥表达**经 smFISH 证实，B 支与 A 支的空间分离为**直接观测**而非仅聚类推断[r1]
- **分化位置**: 由 [[enteric_neural_crest_progenitor]]（ENCC，`SOX10+ FOXD3+`，6.5 PCW 起）产生；**早期（6–11 PCW）神经母细胞占优，晚期（12–17 PCW）glia 比例上升**[r1]

### Homo sapiens · Intestine (adult, 29–69 y)
- **RNA** (`10x Chromium scRNA-seq`): 与成人肌间神经丛 **ENC1–3** 转录相似；作者据此把 B 支全程判为**兴奋性运动神经元的未成熟阶段**[r1]
- **发育解读**: 「immature」指**转录态成熟度**，不指标本年龄——成年 ENC1–3 样簇与胎儿 B 支共享该程序[r1]

## Distinguishing

- **vs [[enteric_inhibitory_motor_neuron_etv1_scgn]]（A1）**: A1 = `ETV1+ SCGN+ GAL+ NOS1+ VIP+`；本页 = `BNC2+ -SCGN -ETV1`。`BNC2` 与 `SCGN` 的互斥已由 15 PCW 回肠 smFISH 直接验证[r1]。
- **vs [[enteric_interneuron_neurod6]]（A4）**: A4 = `ETV1+ NEUROD6+`；本页 `BNC2+ NEUROD6−`（按支定义）[r1]。
- **vs [[enteric_neural_crest_progenitor]]**: ENCC 为 `SOX10+ FOXD3+` 未分化态；本页已 `-SOX10`、退出神经母细胞前体态[r1]。
- **vs [[ens_glia]]**: 全部肠胶质 `-RET`/`+SOX10 +PLP1 +MPZ`、`-SNAP25`；本页为泛神经元程序阳性[r1]。

## Annotation Pitfalls

- **`RET` 极性陷阱（Hirschsprung 相关）**: 在本文的胎儿肠神经数据中，**`RET` 在 A 支高表达，但在 B 支不高**。解读 Hirschsprung 病（HSCR）相关基因时**不得**把 `RET` 当作泛肠神经元/泛神经母细胞门控：`RET-low/−` 的 B 支细胞并不因此被排除为肠神经元。HSCR 基因在**多个分化态广泛分布**，而非集中于单一亚支[r1]。
- **HSCR 基因的区段差异可能反映发育滞后**: `ZEB2`/`EDNRB` 在结肠更高，作者提示这可能**反映大肠的发育时相滞后**，而非区域特异的功能分化；不要据此推断结肠神经元身份不同[r1]。
- **配体来源不在本细胞**: `GDNF`/`NRTN`/`EDN3` 等 RET/EDNRB 通路的配体由**间皮、平滑肌与 ICC（Cajal 间质细胞）** 提供——`RET` 的解读必须与配体来源分开记账[r1]。
- **B 支的「兴奋性」是谱系程序推断**: 本页递质判定依据的是**与成人 ENC1–3 的转录对应**，本文未在 B1/B2 上做 `Chat`/`Slc17a6` 的蛋白层或功能验证[r1]。
- **分支数 ≠ 菌群/区域比较口径**: A/B 支与 B1/B2 的划分来自 **10x scRNA-seq + 分支内重聚类**，与小鼠 ENT/ENC 命名体系不可直接对齐[r1]。

## References

- [r1] Elmentaite, R., Kumasaka, N., Roberts, N., Fleming, A., Zeitouni, R., Marini, L., ... & Teichmann, S. A. (2021). Cells of the human intestinal tract mapped across space and time. Nature, 597(7875), 250-256. 10.1038/s41586-021-03852-1 | year: 2021 | if: 50.5 | weight: 48

## Notes

- **主图谱页**: [[elmentaite2021_human_intestine_space_time_atlas]]。
- **`parent` 选型**: 挂 `enteric_neuron`（`CL:0000151`）作泛肠神经元身份借用，**不表示**与小鼠 ENT1–9 编号体系的一一对应。
- **B3 不在本页**: B 支的第 3 亚支为 **`DLX3+ ANO2+ NOG+ NTRK3+ CALB2+ SST+` 的 IPAN（intrinsic primary afferent neuron）**程序，与本页（运动神经元程序）不同，未并入本页；如需建页建议单建 `cell_state` 并挂 `parent: enteric_neuron`。
- **待补**: B1/B2 的递质蛋白层验证（ChAT/VGLUT2/NOS1）；`RET` 在 B 支低表达的蛋白层（IHC）复核；B 支与成人 ENC1–3 的克隆/谱系追踪。