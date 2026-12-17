---
id: ens_glia_dhh_rxrg_type1
type: cell_identity
granularity: cell_type
title: Enteric Glia Type 1 (DHH+ RXRG+ NTRK2+ MBP+; colonic form carries posterior HOX + TFAP2B)
aliases: [ENS glia type 1, glia-1, DHH+ enteric glia, RXRG+ enteric glia, Myenteric glia type 1]
cl_id: CL:0000255
parent: ens_glia
confused_with: [ens_glia_eln_tfap2a_type2, enteric_neural_crest_progenitor, schwann_cell]
core_signature:
  rna:
    pos: [DHH, RXRG, NTRK2, MBP, SOX10, PLP1]
    neg: [RET, ELN, TFAP2A, BCAN, SNAP25]
---

# Enteric Glia Type 1 (DHH+ RXRG+ NTRK2+ MBP+)

> 人肠神经胶质的 **type 1** 亚型，以 **`DHH+ RXRG+ NTRK2+ MBP+`** 判别；在**结肠**形态中携带**后部 HOX 编码 + `TFAP2B`**，提示其后部（骶/躯干）来源[r1]。

## Contexts

### Homo sapiens · Intestine (fetal, 12–17 PCW)
- **RNA** (`10x Chromium scRNA-seq`): +DHH[r1], +RXRG[r1], +NTRK2[r1], +MBP[r1]（本型判别组合）
- **泛肠胶质门控**（**三类 glia 共享**）: +FOXD3[r1], +MPZ[r1], +CDH19[r1], +PLP1[r1], +SOX10[r1], +S100B[r1], +ERBB3[r1]
- **`-RET`**：**全部**肠胶质在本文中为 `RET` 阴性——不能把 `RET+` 细胞注释为肠胶质[r1]
- **时间动力学**: 晚期（**12–17 PCW**）肠神经样本**glia 比例显著上升**（早期 6–11 PCW 以神经母细胞为主）[r1]
- **解剖定位**: `DHH+` glia 在**肠系膜（mesentery）与肌间神经丛（myenteric plexus）** 中检出[r1]
- **结肠形式**: 结肠 glia-1 携带**后部 HOX 编码**与 **`TFAP2B`**，作者据此推断其为**骶/躯干来源**（与迷走来源的肠神经主体相对）[r1]

### Homo sapiens · Intestine (adult, 29–69 y)
- **RNA** (`10x Chromium scRNA-seq`): glia-1 程序在成人肠胶质中延续；成人与胎儿 glia 共享上述泛胶质门控[r1]

## Distinguishing

- **vs [[ens_glia_eln_tfap2a_type2]]（glia-2 / glia-3）**: glia-2 = `ELN+ TFAP2A+ SOX8+ BMP8B+`；glia-3 = `BCAN+ APOE+ CALCA+ HES5+ FRZB+`；glia-1 = `DHH+ RXRG+ NTRK2+ MBP+`。三者**同属 `SOX10+ PLP1+` 泛胶质**，判别必须用亚型组合，不可用泛胶质基因[r1]。
- **vs [[enteric_neural_crest_progenitor]]**: ENCC 为 `SOX10+ FOXD3+` 但**尚未表达** `MPZ/PLP1/MBP` 成熟胶质程序；本页已进入分化胶质态[r1]。**`COL20A1+` 被作者用作「分化中胶质（differentiating glia）」的标记**，介于 ENCC 与本页成熟 glia 之间[r1]。
- **vs [[schwann_cell]]**: 两者同为 `SOX10+ SOX9+`；肠胶质为肠壁限制、`-RET`、并以 `DHH/RXRG/NTRK2` 等分型；施万细胞具备有髓/无髓程序。**跨器官不可混用**：本页的 `MBP+` 需在肠胶质语境下读作胶质程序，不能单独据此判为施万细胞[r1]。

## Annotation Pitfalls

- **`MBP+` 不等于「有髓鞘」**: 肠胶质表达 `MBP`，但肠神经系统在生理上不作髓鞘化；把 `MBP+` 读作「髓鞘化少突/施万身份」是跨系统的误读[r1]。
- **`RET` 阴性是硬约束**: Hirschsprung 相关通路中 `RET` 是神经元侧受体；**本文全部肠胶质 `RET−`**，因此 `RET` 不能用来在胶质与神经元之间「双阳性」地注释[r1]。
- **HOX/TFAP2B 只在结肠形式**: 后部 HOX + `TFAP2B` 的签名见于**结肠** glia-1；**不得**把它外推到小肠 glia-1。该签名是**来源推断（骶/躯干）**，非功能分层证据[r1]。
- **组织定位 ≠ 亚型定义**: `DHH+` 在**肠系膜与肌间丛**均有检出；肠系膜的 `DHH+` 细胞与肌间丛的 glia-1 是否同一类型，本文未做直接比对[r1]。

## References

- [r1] Elmentaite, R., Kumasaka, N., Roberts, N., Fleming, A., Zeitouni, R., Marini, L., ... & Teichmann, S. A. (2021). Cells of the human intestinal tract mapped across space and time. Nature, 597(7875), 250-256. 10.1038/s41586-021-03852-1 | year: 2021 | if: 50.5 | weight: 48


## Notes

- **主图谱页**: [[elmentaite2021_human_intestine_space_time_atlas]]。
- **与小鼠图谱不合并**: `parent` 挂 `ens_glia`（小鼠侧 `ENTG1–7`，Zeisel 2018）；本文的 glia-1/2/3 是**人胎肠**三级划分，**与 ENTG 编号无一一对应**，故不写入 ENTG aliases。
- **`RET−` 的统一约束**: 本条约束对 [[ens_glia_eln_tfap2a_type2]]、[[ens_glia]] 同样适用。
- **待补**: glia-1 的 `DHH`/`NTRK2` 蛋白层验证；结肠 vs 小肠 glia-1 的直接转录对比；肠系膜 `DHH+` 细胞与肌间丛 glia-1 的同型性检验。