---
id: airway_goblet2_lipf_dccp
type: cell_identity
granularity: cell_type
title: Goblet-2 Cell (Lipf+ secreted gastric lipase; Dccp1-3/ZG16B ortholog bacteria-aggregating lectins)
aliases: [Goblet-2, Goblet 2 cell, goblet-2, Lipf+ goblet cell, Airway goblet-2 (Lipf/Dccp)]
cl_id: CL:0000160
parent: epithelial_cell
confused_with: [airway_goblet1_tff2_muc5b, airway_club_cell, airway_hillock_krt13_squamous, serous_cell_airway]
core_signature:
  rna:
    pos: [Lipf, Dccp1, Dccp2, Dccp3, Gp2, Foxq1, Muc5ac]
    neg: [Tff2, Scgb1a1, Foxj1, Trp63]
---

# Goblet-2 Cell (Lipf+ secreted gastric lipase; Dccp1-3/ZG16B ortholog bacteria-aggregating lectins)

> 小鼠气管上皮 goblet 的**第二个转录组亚型**：以 **`Lipf`**（分泌型胃脂肪酶）为核心判别标记，并共表达 **`Dccp1–3`** —— 后者是 **ZG16B 的同源物**，属**细菌聚集凝集素**（bacteria-aggregating lectin）家族[r1]。核心门控：`Foxq1+ Gp2+ Muc5ac+ Lipf+`[r1]。

## Contexts

### Mus musculus · Trachea (homeostasis / normal)
- **RNA** (`10x 3′ droplet scRNA`, 7,193 EpCAM+ cells, n=6 mice; 亚型判据 log2FC>0.1 且 FDR<0.001 LRT，合并 3′ 数据集): +Lipf[r1], +Dccp1[r1], +Dccp2[r1], +Dccp3[r1], +Gp2[r1], +Foxq1[r1], +Muc5ac[r1], -Tff2[r1]
- **Protein / 原位** (`immunofluorescence`): **`Lipf` 阳性经 IF 验证**（n=3 mice, 4 replicates）—— 是 goblet-2 唯一的蛋白层锚点[r1]
- **功能推断（黏膜免疫轴）**：`Dccp1–3`（ZG16B 同源凝集素）提示 goblet-2 执行**细菌聚集 / 黏液内菌群束缚**功能，被作者类比为**肠道 M 细胞样的黏膜免疫轴**[r1] —— 本页把该结论记为**基于同源基因功能的推断**，非本研究的直接功能实验[r1]
- **`Gp2`-high + `Muc5ac`+**：属泛 goblet 门控 `Foxq1/Gp2/Muc5ac`；`Gp2` 为 goblet 内**最富集**标记，但不区分 goblet-1 / goblet-2[r1]
- **谱系位置**：由 **basal 经 club 细胞中介**产生；Pulse-Seq（`Krt5-CreER/LSL-mT/mG`，day 0/30/60，n=3 mice/time point）标记速率**慢于 club 细胞**（quantile-regression β）[r1]
- **亚聚类粒度**：Pulse-Seq 簇 13（468 cells）再聚类为 **7 个 group**，含**未成熟 goblet**（`Gp2`-low）；goblet-2 与 goblet-1 是并列亚型，未成熟组独立[r1]

### Mus musculus · Trachea (distal vs proximal)
- **RNA** (`full-length plate`, FDR<0.05 LRT): 远端 club 富集 `Muc5b`、`Notch2`、`Il13ra1`（105 DEG），黏液化生倾向 distal 偏强；**本页 goblet-2 亚型的近–远端分布本文未作单独报告**（见 [[airway_proximodistal_mucous_metaplasia_gradient]]）[r1]

## Distinguishing

- **vs [[airway_goblet1_tff2_muc5b]]**: 共享 `Foxq1+ Gp2+ Muc5ac+` 与 club 中介来源；判别轴为 **`Lipf` + `Dccp1–3`（ZG16B 同源）** vs **goblet-1 的 `Tff2/Tff1/Muc5b`**[r1]。两侧 marker 无交集，故不可用 `Tff2` 阴性单独判 goblet-2（须 `Lipf` 阳性）[r1]。
- **vs [[airway_club_cell]]**: club 为 `Scgb1a1+ Nfia+`，是 goblet 的上游中介且 Pulse-Seq 标记更快[r1]；goblet-2 为 `Scgb1a1` 低/无 + `Gp2/Muc5ac/Lipf`[r1]。
- **vs [[airway_hillock_krt13_squamous]]**: hillock 为 `Krt4+ Krt13+ Ecm1+ S100a11+ Cldn3+ Lgals3+ Anxa1+` 鳞状模块，不表达 `Lipf`[r1]。
- **vs [[serous_cell_airway]]**: 人 serous 为 `LTF+ LYZ+ BPIFB1+ CCL28+` 抗菌酶型；本页为黏蛋白 + 凝集素型。**跨物种不可搬运**：`Lipf`/`Dccp` 在人类气道 goblet 中无对等记载[r1]。
- **vs 肠道/胰腺 `Lipf` 表达**: `Lipf`（gastric lipase）在消化道上皮固有表达，故 `Lipf+` **不能单独**跨组织判为气道 goblet-2；须限定为**气管上皮 + goblet 门控内**[r1]。
- **`Dccp` 命名坑点**：`Dccp1–3` 在本页按小鼠基因名书写（`Dccp` = deleted in colorectal cancer paralog，小鼠名称）；人类同源基因为 **ZG16B**。切勿把 `DCC`（netrin receptor）与本家族混淆[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Wagers, A. J., Suva, M. L., Rowe, S. M., Rajagopal, J., & Regev, A. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **上下文中枢**：本页全部小鼠数据来自 [[montoro2018_mouse_tracheal_airway_epithelium_atlas]]（气管上皮 3′ droplet + 全长板 + Pulse-Seq 整合图谱）[r1]。
- **统计口径**：亚型 marker = `log2FC>0.1` 且 **FDR<0.001 LRT**（合并 3′ 数据集）；跨平台 consensus marker 要求 **FDR<0.01 LRT 双平台同时显著**[r1]。
- **`Lipf` 是唯一有蛋白层验证的 goblet-2 marker**（IF, n=3 mice, 4 replicates）；`Dccp1–3` 仅有转录本证据，功能（细菌聚集）为同源基因推断[r1]。
- **`cl_id`**：`CL:0000160`（goblet cell，泛 goblet 锚点）；goblet-2 是本研究的小鼠亚型轴，无对应本体编号[r1]。
- **`parent` 说明**：挂 `epithelial_cell`（`CL:0000066`）；本库尚无 goblet 泛细胞页，不设中间层，避免 `parent` 指向 context 或空页[r1]。
- **取样偏置**：比例来自分选富集后的上皮组成（EpCAM+），非组织原位占比；1,873 个非上皮污染细胞与双体（>3,700 genes/cell）已剔除[r1]。
- **未验证项**：goblet-2 的**近–远端分布、IL-13 响应性、未成熟前体定位**均未在本文单独量化；人支气管中是否存在 `LIPF+` goblet 对等亚型未检验[r1]。