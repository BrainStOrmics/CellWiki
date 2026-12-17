---
id: airway_goblet1_tff2_muc5b
type: cell_identity
granularity: cell_type
title: Goblet-1 Cell (Tff2+ Tff1+ Muc5b+ Muc5ac+; secretory regulator Lmanl1, P2rx4)
aliases: [Goblet-1, Goblet 1 cell, goblet-1, Tff2+ goblet cell, Airway goblet-1 (Tff2/Tff1)]
cl_id: CL:0000160
parent: epithelial_cell
confused_with: [airway_goblet2_lipf_dccp, airway_club_cell, airway_hillock_krt13_squamous, serous_cell_airway]
core_signature:
  rna:
    pos: [Tff2, Tff1, Muc5b, Muc5ac, Gp2, Foxq1, Lmanl1, P2rx4]
    neg: [Scgb1a1, Foxj1, Trp63, Chga]
---

# Goblet-1 Cell (Tff2+ Tff1+ Muc5b+ Muc5ac+; secretory regulator Lmanl1, P2rx4)

> 小鼠气管上皮黏液分泌细胞（goblet）的**两个转录组亚型之一**：以 `Tff2`（spasmolytic polypeptide）、`Tff1`、`Muc5b`、`Muc5ac` 为判别标记，并在黏蛋白调控 TF `Foxq1` 与泛 goblet 标记 `Gp2` 的 goblet 门控之内与 goblet-2 相对[r1]。核心门控：`Foxq1+ Gp2+ Muc5ac+ Tff2+`[r1]。

## Contexts

### Mus musculus · Trachea (homeostasis / normal)
- **RNA** (`10x 3′ droplet scRNA`, 7,193 EpCAM+ cells, n=6 mice; 亚型判据 log2FC>0.1 且 FDR<0.001 LRT，合并 3′ 数据集): +Tff2[r1], +Tff1[r1], +Muc5b[r1], +Muc5ac[r1], +Gp2[r1], +Foxq1[r1]
- **RNA** (`full-length plate scRNA`, 301 cells; consensus marker 要求 FDR<0.01 LRT 在 3′ 与全长两平台同时达显著): 支持 goblet 门控 `Foxq1`、`Gp2`、`Muc5ac`、`Tff2`[r1]
- **Protein / 原位** (`immunofluorescence`): `Tff2+` 细胞**共表达 `Muc5ac`**（n=3 mice, 4 replicates）→ 证实该亚型为「黏蛋白 + 三叶因子」共分泌型，而非独立分泌物细胞[r1]
- **分泌调控**：`Lmanl1`、`P2rx4` 作为 goblet 分泌调控基因达显著（FDR<0.1）[r1]
- **谱系位置**：goblet 经 **club 细胞中介**由 basal 产生；Pulse-Seq 标记速率**慢于 club 细胞**（`Krt5-CreER/LSL-mT/mG`，day 0/30/60，n=3 mice/time point，quantile-regression β）[r1]
- **亚聚类粒度**：Pulse-Seq 簇 13（468 cells）再聚类得 **7 个 group**，含**未成熟 goblet**（`Gp2`-low）；goblet-1 是其中之一[r1]

### Mus musculus · Trachea (distal vs proximal)
- **RNA** (`full-length plate`, 105 个 club-cell DEG，FDR<0.05 LRT): **远端富集 `Muc5b`**（与本页 goblet-1 的黏蛋白程序同向）—— 作者据此提出远端气道**更易发生黏液化生**；见 [[airway_proximodistal_mucous_metaplasia_gradient]] [r1]
- **刺激响应**: IL-13 诱导 `Muc5ac+` goblet 在 `Foxj1-GFP+` 细胞中**远端培养更强**（n=6 mice, 4 conditions, Tukey HSD）[r1] —— 注意该读数落在另一个 feature 页，本页仅作方向参照[r1]

## Distinguishing

- **vs [[airway_goblet2_lipf_dccp]]**: 两者共享 goblet 门控（`Foxq1+ Gp2+ Muc5ac+`）且均经 club 中介产生；判别轴是 **goblet-1 = `Tff2/Tff1/Muc5b`** vs **goblet-2 = `Lipf`（分泌型胃脂肪酶）+ `Dccp1–3`（ZG16B 同源细菌聚集凝集素）**[r1]。二者不是「成熟 vs 未成熟」而是两条亚型轴（未成熟 goblet 以 `Gp2`-low 单独成组）[r1]。
- **vs [[airway_club_cell]]**: club 为 `Scgb1a1+ Nfia+` 且是 goblet 的**上游中介**（Pulse-Seq 标记更快）[r1]；goblet-1 为 `Scgb1a1` 低/无 + `Foxq1/Gp2/Muc5ac/Tff2`[r1]。`Krt13+` 的 club 亚群属 [[airway_hillock_krt13_squamous]] 模块，与本页黏蛋白型不同[r1]。
- **vs [[airway_hillock_krt13_squamous]]**: hillock 为 `Krt4+ Krt13+ Ecm1+ S100a11+ Cldn3+ Lgals3+ Anxa1+` 的鳞状/过渡模块，无黏蛋白主导程序[r1]。
- **vs [[serous_cell_airway]]**: 人 serous 为 `LTF+ LYZ+ BPIFB1+ CCL28+` 抗菌酶分泌型；本页为黏蛋白 + 三叶因子型（跨物种比较须谨慎，`Tff2` 标记未见人类 goblet 页对应记载）[r1]。
- **`Tff2+` 不可单独判为 goblet-1**：`Tff2` 亦见于 submucosal gland（SMG）上皮与胃黏膜化生微环境；须与 `Foxq1/Gp2/Muc5ac` 联用[r1]。
- **`Gp2` 是 goblet 内最富集标记**，但**不区分 goblet-1 / goblet-2**：判亚型必须用 `Tff2/Tff1/Muc5b`（1）vs `Lipf/Dccp1-3`（2）[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Wagers, A. J., Suva, M. L., Rowe, S. M., Rajagopal, J., & Regev, A. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **上下文中枢**：本页所有小鼠数据来自 [[montoro2018_mouse_tracheal_airway_epithelium_atlas]]（气管上皮 3′ droplet + 全长板 + Pulse-Seq 谱系追踪整合图谱）[r1]。
- **统计口径**：亚型 marker 判据为 `log2FC>0.1` 且 **FDR<0.001 LRT**（3′ 数据集合并）；跨平台 consensus marker 要求 **FDR<0.01 LRT 在两平台同时显著**；`Lmanl1/P2rx4` 的分泌调控地位以 **FDR<0.1** 记录（宽松阈值，勿当作高强度证据）[r1]。
- **成熟度分层**：maturity 打分用 top-20 marker 评分（basal 与 club 下采样至 1,000 cells 做比较）；`Gp2`-low 组被判为**未成熟 goblet**，不得与 goblet-1/2 亚型轴混用[r1]。
- **`cl_id` 说明**：`CL:0000160`（goblet cell）为**泛 goblet** 本体锚点；goblet-1 / goblet-2 划分是本图谱的小鼠亚型轴，尚无关对应本体编号[r1]。
- **`parent` 说明**：本页挂 `epithelial_cell`（`CL:0000066`）作为上皮谱系归属；**goblet 泛细胞页尚未在本库建页**，故不设 goblet 中间层（避免 `parent` 指向 context 或空页）；若后续建 `goblet_cell` 页，应改挂为 parent 而非新建兄弟页[r1]。
- **取样偏置**：goblet 亚型比例来自**分选富集后的上皮组成**（EpCAM+ / 会厌-气管解离），不等于组织原位占比；1,873 个污染非上皮细胞已剔除、双体（>3,700 genes/cell）已剔除[r1]。
- **未验证项**：`Tff2/Muc5ac` 共染已做（n=3 mice, 4 replicates）；`Tff1` 与 `Muc5b` 无独立蛋白层验证；人支气管中是否存在 `TFF2+TFF1+` goblet-1 对等亚型，本文未报告（人侧仅做 `FOXI1/CFTR` RNAscope）[r1]。