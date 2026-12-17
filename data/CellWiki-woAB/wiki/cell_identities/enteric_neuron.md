---
id: enteric_neuron
type: cell_identity
granularity: cell_type
title: Enteric Myenteric Neuron
aliases: [Enteric neuron, Myenteric neuron, Enteric nervous system neuron, ENT1-9, Nitrergic enteric neuron, Cholinergic enteric neuron]
cl_id: CL:0000151
parent: neuron
confused_with: [sympathetic_neuron, sensory_neuron_drg, ens_glia]
core_signature:
  rna:
    pos: [Nos1, Chat, Slc5a7, Gal, Vip, Slc17a6, Uchl1, Phox2b]
    neg: [Dbh, Prph]
  chromatin:
    motifs: [PHOX2B]
---

# Enteric Myenteric Neuron

> 神经嵴来源的肠道肌间神经丛（Auerbach）神经元，Zeisel 2018 共 **9 型（ENT1–9）**：**ENT1–3 为 nitrergic（`+Nos1`，`Slc5a7` 阳性但 `Chat` 极低）**，**ENT4–9 为 cholinergic（`Chat+ Slc5a7+`）**，其中 **ENT7/ENT8 共表达 `Slc17a6`(VGLUT2)**。

## Contexts

### Mus musculus · Small Intestine (normal / myenteric plexus, P12–30)
- **RNA** (`10x Chromium scRNA-seq`, Zeisel 2018；`Wnt1-Cre;R26Tomato` 神经嵴报告鼠富集 PNS/肠神经细胞)[r1]
  - **泛肠神经元**：+Uchl1(PGP9.5)[r1], +Phox2b[r1], +Snap25[r1], -Dbh[r1], -Slc6a2[r1]（与 [[sympathetic_neuron]] 去甲肾上腺素能三联互为排除）[r1]
  - **Nitrergic 支（ENT1–3）**：+Nos1[nNOS][r1], +Slc5a7[CHT1][r1], lo:Chat[r1], +Gal[r1]（**关键陷阱**：`Slc5a7+` 不必然 `Chat+`）[r1]
  - **Cholinergic 支（ENT4–9）**：+Chat[r1], +Slc5a7[r1], -Nos1[r1], +Vip[r1]
  - **递质共释放**：**ENT7 / ENT8 共表达 `Slc17a6`(VGLUT2)**，构成 cholinergic + glutamatergic 共释放型[r1]
  - **神经肽谱**：`Gal`、`Cartpt`、`Nmu`、`Vip`、`Cck`、`Tac1` 在 9 型间组合使用，用于区分亚型（本页不逐一绑定簇→肽，原文以簇为单位报告）[r1]
  - **Hox code**：肠神经的 Hox 表达指示 **迷走（vagal，主要）+ 胸段（thoracic，次要）** 双重来源[r1]
- **配对胶质**：[[ens_glia]]（ENTG1–7，占肠神经样本细胞的 91%，其中 ENTG1 为 `Top2a+` 增殖/前体样；部分表达 `Slc18a2/VMAT2`）为肠内主要细胞群，神经元仅占小比例，注释时必须按 `Uchl1/Snap25` 与 `Sox10` 分开[r1]

## Distinguishing

- **vs [[ens_glia]]**：肠胶质 `+Sox10`、`+Sox9`、`-Snap25`、`-Uchl1`；本页为泛神经元 `+Snap25/+Uchl1`[r1]。**91% 的肠细胞是 ENTG，不是神经元**，池化比例最易误判[r1]。
- **vs [[sympathetic_neuron]]**：交感神经元 `+Dbh/+Slc18a2/+Slc6a2/+Th`、优先 HoxC；肠神经元 `-Dbh`、-Slc6a2，Hox code 为 vagal+thoracic[r1]。
- **vs [[sensory_neuron_drg]]**：DRG 感觉神经元 `+Prph`、`+Ntrk1/Mrgprd/Nefh` 三支划分、`-Nos1`；肠神经 `+Nos1` 或 `+Chat` 的递质二分[r1]。
- **vs CNS 神经元**：PNS（神经嵴）与 CNS（神经管）在 Zeisel 2018 顶层分类中分离；肠神经属前者[r1]。

## Annotation Pitfalls

- **`Slc5a7+` ≠ cholinergic 功能**：ENT1–3 为 nitrergic 却保留 `Slc5a7`，判定胆碱能必须看 `Chat`；判定 nitrergic 必须看 `Nos1`[r1]。
- **`Slc17a6` 不是 CNS 专属**：ENT7/ENT8 的 VGLUT2 共表达说明「谷氨酸能」不排除外周身份；但注意在 CNS 顶层分类中 VGLUT1/VGLUT2 有区域过渡律，肠神经不适用该规则（见 [[vglut1_vglut2_regional_transition]]）[r1]。
- **取材范围极窄**：本文肠神经**仅取自小肠肌间神经丛（myenteric plexus）**，不含黏膜下（submucosal）丛，也不含结肠/胃；任何「全肠神经」推断均越界[r1]。
- **`Wnt1-Cre` 富集带来的比例失真**：报告鼠策略用于标记神经嵴来源，可能改变肠内神经元/胶质相对比例[r1]。

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, H., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 主图谱页：[[mouse_nervous_system_cell_atlas_zeisel2018]]。
- 肠神经的 **9 型（ENT1–9）** 命名沿用 Zeisel 2018 簇标签；如需拆页，建议按 nitrergic / cholinergic / cholinergic+VGLUT2 三个 `cell_state` 派生子页并挂 `parent: enteric_neuron`。
- 待补：黏膜下丛神经元、结肠与胃部肠神经、ChAT/NOS1 蛋白共染验证。