---
id: th_cytokine_isc_differentiation_lineage_skew
type: feature
feature_kind: program
title: Th Cytokine-Driven ISC Differentiation & Lineage Skewing
aliases: [Th1/Th2/Th17 ISC differentiation programs, cytokine-driven IEC lineage skew, Th cytokine–ISC differentiation axis]
modalities: [rna, protein]
key_cells: [intestinal_stem_cell_lgr5, transit_amplifying_cell, intestinal_paneth_cell, intestinal_tuft_cell, intestinal_goblet_cell, intestinal_enterocyte]
---

# Th Cytokine-Driven ISC Differentiation & Lineage Skewing

> 三类促炎 Th 细胞因子**共同**把 ISC 从自我更新推向分化（**↓ISC、↑TA、pseudotime 偏向分化端**），但**各自偏斜到不同谱系终端**：**Th1/IFNγ → Paneth 基因 + IEC MHCII**；**Th2/IL-13 → tuft↑ / Paneth·goblet↓ / clonogenicity↓**；**IL-17A → ↓ISC、↑TA**[r1]。

## Composition / Mapping

- **Th1 / IFNγ**：↑**Paneth 特异性基因**；↑**IEC MHCII**（前馈到 [[isc_mhcii_antigen_presentation_th_activation]]）；↓ISC 池、↑TA[r1]
- **Th2 / IL-13**：↑**tuft**（[[intestinal_tuft_cell]]）；↓**Paneth / goblet**；**↓clonogenicity**；↓ISC、↑TA[r1]
- **Th17 / IL-17A**：**↓ISC、↑TA**（谱系终端偏斜在本文中最弱，主要是干性下降）[r1]
- **受体先验（IEC/ISC 表达）**：`Ifngr`、`Il4ra`、`Il13ra1`、`Il17ra`、`Il10rb`、`Il22ra`；`Il10ra` 低（仅 bulk qPCR）[r1]
- **体外极化共培养**：极化的 Th1 / Th2 / Th17 / Treg 与类器官共培养，方向与重组细胞因子一致（见 [[organoid_cytokine_clonogenicity_assay]]）[r1]

## Cross-modal Behavior

- **RNA (`10x 3' scRNA`, 类器官 + IEC)**：读数为 ISC 比例、TA 比例、各谱系基因模块与 **pseudotime 位置**（[[isc_pseudotime_isc1_isc2_isc3_diffusion_map]]）[r1]
- **Protein (`FACS` / 原位)**：`Lgr5`/`Olfm4` 原位验证 ISC 池变化；MHCII 流式/原位读数用于 Th1 臂[r1]
- **In vivo 对应**：*Salmonella*（Th1）→ ↑Paneth；*H. polygyrus*（Th2）→ ↑tuft（见 [[salmonella_hpolygyrus_isc_state_shift]]）[r1]
- **表型终点**：organoid **clonogenicity**（reseed 后 day-3，n=6/组）——IL-13 降低、IL-10 升高[r1]

## Specificity & Pitfalls

- **低剂量 IFNγ 单独不足以诱导 IEC MHCII**：0.5 U/mL IFNγ 不够；MHCII 上调需更强/组合信号 —— 不要把「Th1 → ↑MHCII」写成 IFNγ 单因子剂量应答[r1]。
- **ex vivo Th 极化不完美**：极化 Th2 中 `IL-4`/`IL-13` 阳性 **<20%**；共培养臂的**阴性**结果效力弱，阳性/谱系结论应以**重组细胞因子**臂为锚[r1]。
- **类器官不能完全分化出 goblet/Paneth 谱系**：体外「Paneth/goblet ↓」以体内 scRNA-seq 为主证据[r1]。
- **细胞因子共存于体内**：把 Th1/Th2/Th17 写成互斥开关不成立；本系统是**单因子/单极化**解剖，体内是**混合**信号[r1]。
- **`Il10ra` 只在 bulk qPCR 层面低**：受体亚基的单细胞检出弱，「无受体」不等于「不响应」[r1]。
- **IL-22 单独归类**：IL-22 ↑enterocyte 与类器官生长，**与 IL-10 不同向也不同于 Th1/Th2/Th17 的促分化臂** —— 见 [[treg_il10_isc_selfrenewal_feedback_axis]][r1]。
- **不能读作「Th 细胞因子直接作用于 ISC」的全部证据**：受体表达 + 体外为直接证据；体内还存在经 DC/macrophage 的间接路径[r1]。

## References

- [r1] Biton, M., Haber, A. L., Rogel, N., Burgin, G., Beyaz, S., Schnell, A., Ashenberg, O., Su, C.-W., Smillie, C., Shekhar, K., Chen, Z., Wu, C., Ordovas-Montanes, J., Alvarez, D., Herbst, R. H., Graham, D. B., Yu, M., Regev, A., & Xavier, R. J. (2018). T helper cell cytokines modulate intestinal stem cell renewal and differentiation. Cell, 175(5), 1307-1320.e22. 10.1016/j.cell.2018.10.008 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **系统语境**：[[biton2018_th_cytokine_isc_organoid_coculture]]。
- **模型**：作者提出 **ISC–Th/MHCII 轴「滴定」腔内炎症信号**，Treg/IL-10 为负反馈，共同决定 self-renewal ↔ differentiation 的位置[r1]。
- **感染映照**：Th1（Salmonella）与 Th2（*H. polygyrus*）**沿同一 stem-state 轴**推动（↓ISC-I、↑ISC-II/III、↑MHCII），差异只在谱系终端（Paneth vs tuft）[r1]。