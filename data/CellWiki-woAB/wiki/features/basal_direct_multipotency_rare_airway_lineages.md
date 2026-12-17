---
id: basal_direct_multipotency_rare_airway_lineages
type: feature
feature_kind: program
title: Basal Direct Multipotency — Comparable-Rate Production of Club, Tuft (1 & 2), Neuroendocrine and Ionocyte Lineages
aliases: [Basal direct multipotency, Revised airway hierarchy, Basal-to-rare-lineage flux, Krt5-CreER Pulse-Seq hierarchy]
modalities: [rna]
key_cells: [basal_cell_proximal_airway, airway_club_cell, airway_tuft_cell, airway_tuft1_pou2f3_gng13, airway_tuft2_alox5ap_gfi1b_spib, airway_neuroendocrine_cell, ionocyte_pulmonary]
---

# Basal Direct Multipotency — Comparable-Rate Production of Club, Tuft (1 & 2), Neuroendocrine and Ionocyte Lineages

> 程序/层级级 feature：本文修订的核心主张 —— 气道 **basal 细胞（`Trp63+ Krt5+`）是 club、tuft-1、tuft-2、neuroendocrine 与 ionocyte 的直接母细胞，且各谱系产出速率可比**；`Scgb1a1-CreER` 的 club 谱系对稀有谱系的贡献则**极小**[r1]。方法学支点是 **Pulse-Seq**（`Krt5-CreER/LSL-mT/mG`，66,265 个 mG+/mT+ profile，day 0/30/60，n=3 小鼠/时间点）上的**量化回归 β 斜率（Wald 检验）**读数[r1]。

## Composition / Mapping

### 直接多能产出（`Krt5-CreER` 谱系）
- **可比速率产出**: [[airway_club_cell]]、[[airway_tuft_cell]]、[[airway_neuroendocrine_cell]]、[[ionocyte_pulmonary]] —— β 量化回归斜率在**同一量级**（Wald 检验）[r1]
- **tuft 亚型亦为 basal 直接衍生**: [[airway_tuft1_pou2f3_gng13]] 与 [[airway_tuft2_alox5ap_gfi1b_spib]] 产出速率相近（Extended Data Fig 8g）[r1]
- **定量锚点**: basal 谱系 tuft 细胞 **day 0 = 0% → day 30 = 22.9%**（95% CI 0.17–0.30；LRT）[r1]
- **自我更新**: basal 自身的标记比例在 60 天时程内**基本不变** → 自我更新与分化并行[r1]

### 对照臂（`Scgb1a1-CreER` club 谱系）
- **稀有谱系贡献极小**: tuft **0.6% → 6.3%**（day 0→30）；ionocyte **2.9%**；neuroendocrine **2.5% → 2.6%**[r1]
- **但 club 仍是近端 ciliated / goblet 的主要来源**（标记较慢）—— 见 [[airway_ciliated_cell_cdhr3_foxj1]]、[[airway_goblet1_tff2_muc5b]]、[[airway_goblet2_lipf_dccp]][r1]
- **稳态无 basal→ciliated 轨迹**: 稳态下 ciliated 由 club 生成；本结论不排除损伤语境[r1]

### 层级修订要点
- 旧图式（`basal → club → ciliated/goblet` 单线）被替换为**双源模型**：basal 直供稀有谱系，club 供近端 ciliated/goblet[r1]
- basal 亦为 **hillock** 层的起点（`Trp63+ Krt13+` basal） → 见 [[airway_hillock_squamous_turnover_program]][r1]

## Cross-modal Behavior

- **RNA（Pulse-Seq，mG+/mT+ 报告）**: 谱系归属由 Pulse-Seq 报告的 mG（膜 GFP）信号判定；速率读数为量化回归斜率[r1]
- **RNA（3′ droplet / 全长板法）**: 稀有谱系的身份以 cell-type-enriched 检验（FDR<0.01 LRT，双平台共识）锚定，与谱系归属正交[r1]
- **Protein / 形态学**: 稀有群以 `Atp6v0d2`（ionocyte）、`Alox5ap`/`Gng13`（tuft 亚型）、`Chga`（NE）、`Krt13`（hillock）免疫染色验证；ionocyte 用 `Foxi1-GFP` 报告基因分选[r1]
- **组织学**: EdU 共染显示 hillock 区室内增殖更高（7.7% vs 2.4%）——与 λ 更高的 basal→club 通量一致[r1]

## Specificity & Pitfalls

- **「可比速率」是统计量级判断，不是等值证明**：β 斜率的 Wald 检验给出「可比」而非「完全相等」；引用时应保留 **β + Wald + n=3 小鼠/时间点** 的完整口径[r1]。
- **低标记率的尾部难判**：稀有谱系在早期时间点（day 0）百分比极低（tuft 0%；NE 2.5%），置信区间宽；不得据 day 0 数值否定其存在[r1]。
- **`Krt5` 之外无第二驱动**：本层级以 `Krt5-CreER` 单一驱动 + `Scgb1a1-CreER` 对照；两者之外的潜在来源（如其他上皮祖细胞）未被排除[r1]。
- **稳态 vs 损伤不可互推**：本层级为稳态数据；损伤修复语境下的可塑性（如 club→ciliated 之外的去分化）未经检验[r1]。
- **未见 basal→ciliated 轨迹为阴性证据**：阴性不能反证任何诱导条件下的缺失[r1]。
- **「直接」的含义受限**：Pulse-Seq 读出的是**标记跨越时间**，非单细胞实时谱系；跨越多个时间点的高标记率不能区分「直接产生」与「经短暂中间态」[r1]。
- **采样偏置**: [[airway_neuroendocrine_cell]] 仅在近端样本回收 → 其「basal 来源」的结论带区域采样限制[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **上游页面**: [[basal_cell_proximal_airway]]（母细胞身份）、[[montoro2018_mouse_tracheal_airway_epithelium_atlas]]（context）；本层级与 [[pulmonary_ionocyte_cftr_dominance_axis]] 共用 ionocyte 支。
- **Pulse-Seq β 读数的方法学定位**: β = 量化回归斜率（Wald 检验），是「谱系通量」的**定量读出**而非终点比例；见 [[montoro2018_mouse_tracheal_airway_epithelium_atlas]] 的 Annotation Pitfalls 同条目[r1]。
- **「club 亦可少量直供稀有谱系」的非零性**: 6.3%（tuft）/ 2.9%（ionocyte）虽低，但**非零**；不得把本页写成「club 不产生稀有谱系」[r1]。