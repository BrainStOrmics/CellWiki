---
id: airway_tuft1_pou2f3_gng13
type: cell_identity
granularity: cell_type
title: Tuft-1 Cell — Taste-Transduction Subtype (Pou2f3+ Gng13+ Trpm5+)
aliases: [Tuft-1, Tuft1, Tuft-1 cell, Pou2f3+ tuft, Gng13+ tuft, Taste-transduction tuft]
cl_id: null
parent: airway_tuft_cell
confused_with: [airway_tuft2_alox5ap_gfi1b_spib, airway_neuroendocrine_cell]
core_signature:
  rna:
    pos: [Pou2f3, Gng13, Trpm5, Gnat3, Il25]
    neg: [Alox5ap, Ptprc, Chga]
  protein:
    pos: [GNG13]
    neg: [CD45]
---

# Tuft-1 Cell — Taste-Transduction Subtype (Pou2f3+ Gng13+ Trpm5+)

> [[airway_tuft_cell]] 的**味觉传导（taste-transduction）**亚型：转录因子 **`Pou2f3`** 主导，携带 **Type I / Type II 味觉受体**与其下游 `Gng13`；与 tuft-2 的分野是**味觉信号模块 vs 白三烯模块**[r1]。

## Contexts

### Mus musculus · Trachea (normal)
- **RNA** (`10x 3′ droplet` + 全长 plate): +Pou2f3[r1], +Gng13[r1], +Trpm5[r1], +Gnat3[r1], +Il25[r1]
- **谱系归属**：属 **892 个 tuft 细胞**（n=15 小鼠）的 sub-cluster[r1]
- **富集统计**：**味觉传导（taste-transduction）基因集超几何检验 p=2.07×10⁻¹⁴** —— 该亚型的定义性证据[r1]
- **核心 TF**：**`Pou2f3`**（taste-transduction 谱系的 master TF）[r1]
- **判别 marker**：**`Gng13`** —— 已由 **IF 在小鼠体内验证（n=3 小鼠，4 次重复）**[r1]
- **味觉受体库**：Type I 与 Type II 味觉受体（全长 plate，FDR<0.05）；GPCR 总体高表达（FDR<0.001 LRT）[r1]
- **形态**：与 pan-tuft 一致 —— 顶端簇 + 侧向胞质延伸[r1]

### Mus musculus · Trachea (lineage / Pulse-Seq)
- **直接由 basal 生成**，速率与 [[airway_tuft2_alox5ap_gfi1b_spib]] 相近（Extended Data Fig 8g）[r1]
- **谱系骨架**：basal 谱系来源 tuft 总体 **0%（day 0）→ 22.9%（95% CI 0.17–0.30）day 30**；`Scgb1a1-CreER` club 贡献极小（0.6%→6.3%）[r1]
- **Feature**: 见 [[basal_direct_multipotency_rare_airway_lineages]]

## Distinguishing

- **vs [[airway_tuft_cell]]（pan-tuft）**: pan-tuft 标志 `Trpm5/Gnat3/Il25/Tslp` 在 tuft-1 与 tuft-2 **均阳**，**不能用于分亚型**；tuft-1 须以 `Pou2f3` + 味觉传导模块（`Gng13`）判别[r1]。
- **vs [[airway_tuft2_alox5ap_gfi1b_spib]]**: tuft-2 为 `Alox5ap`/FLAP+（白三烯合成，p=3.13×10⁻⁴）＋ TFs `Gfi1b/Spib/Sox9`，并可呈部分 `Ptprc`/CD45 阳性（FDR=0.064）；tuft-1 走味觉传导且**不携带白三烯模块**[r1]。
- **vs [[airway_neuroendocrine_cell]]**: NE 为 `Ascl1+ Chga+`（FDR<0.0001 LRT）；tuft-1 为 `Pou2f3+ Gng13+`，两者同由 basal 直接产出但标志与功能轴（味觉感受 vs 神经分泌）不重叠[r1]。
- **「味觉受体阳性」不等于 taste bud 细胞**: 气道 tuft-1 表达味觉传导元件，但位于**气管上皮**而非舌味蕾；判型须以气道语境 + `Trpm5/Pou2f3` 上皮门控，不得据味觉受体单独归入 taste receptor cell[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **粒度说明**：本页 `granularity: cell_type`，`parent: airway_tuft_cell` —— 作为 tuft 细胞内的**亚型**（sub-cluster）建页；若后续文献将其降级为同一 tuft 细胞的**状态**，应改为 `cell_state` 并保留现 `parent`。
- **`cl_id` 说明**：本文未给出 Cell Ontology 编号，记 `null`；本体层归属经 `parent` 继承[[airway_tuft_cell]]（`CL:0002204`）。
- **`Gng13` 的验证级别**：**IF 体内验证**（n=3 小鼠，4 重复）—— 高于纯序列表述，可直接作判型 marker[r1]。
- **统计口径**：亚型定义来自对 892 个 tuft 细胞的再聚类 + 基因集**超几何检验**（味觉传导 p=2.07×10⁻¹⁴），而非单基因 DEG 阈值；报告中应同时给出基因集与单基因（`Pou2f3`、`Gng13`）两层证据[r1]。
- **平台偏置**：味觉受体（Type I/II）仅在**全长 plate** 平台达 FDR<0.05，3′ droplet 短读长下受体库易被低估 —— 低覆盖数据里「受体阴性」不可作为排除依据[r1]。