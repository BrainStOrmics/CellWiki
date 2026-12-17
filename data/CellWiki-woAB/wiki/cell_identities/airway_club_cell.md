---
id: airway_club_cell
type: cell_identity
granularity: cell_type
title: Airway Club (Secretory) Cell (Scgb1a1+ Nfia+; Krt13+ hillock subset) — Proximodistal Heterogeneity
aliases: [Club cell, Club cell (airway), Secretory cell (airway), Scgb1a1+ cell, Clara cell, CCSP+ cell]
cl_id: CL:0000152
parent: epithelial_cell
confused_with: [airway_goblet1_tff2_muc5b, airway_goblet2_lipf_dccp, airway_hillock_krt13_squamous, airway_ciliated_cell_cdhr3_foxj1, serous_cell_airway]
core_signature:
  rna:
    pos: [Scgb1a1, Nfia, Muc5b, Notch2, Il13ra1]
    neg: [Trp63, Krt5, Foxj1, Chga, Foxi1]
  protein:
    pos: [SCGB1A1]
    neg: [CD45, CD31]
---

# Airway Club (Secretory) Cell (Scgb1a1+ Nfia+; Krt13+ hillock subset) — Proximodistal Heterogeneity

> 小鼠气管上皮的**分泌细胞主体**（`Scgb1a1+`），在稳态下是 **ciliated 与 goblet 细胞的直接 proximal 来源**；Pulse-Seq 标记速率**最快**（quantile-regression β），也是 basal → luminal 通量的主通道[r1]。本页同时记录其**近–远端异质性**（105 DEG）与 **`Krt13+` hillock 亚群**[r1]。核心门控：`Scgb1a1+ Nfia+`，`-Trp63 -Krt5 -Foxj1 -Chga -Foxi1`[r1]。

## Contexts

### Mus musculus · Trachea (homeostasis / normal)
- **RNA** (`10x 3′ droplet scRNA`, 7,193 EpCAM+ cells, n=6 mice; FDR<0.01 LRT): +Scgb1a1[r1], +Nfia[r1]
- **RNA** (`full-length plate scRNA`, 301 cells; consensus marker 需双平台 FDR<0.01 LRT): 支持 `Scgb1a1`、`Nfia` 的 club 归属[r1]
- **谱系追踪** (`Pulse-Seq`, `Krt5-CreER/LSL-mT/mG`, day 0/30/60, n=3 mice/time point): club 的标记率**在所有上皮类型中最高**（quantile-regression β，Wald test）；**17,700** 个 Pulse-Seq club cells 用于 PCA[r1]
  - **PC-1** = **basal → club 分化轴**（新标记的 club 细胞携带更高 basal signature，Mann-Whitney U）[r1]
  - **PC-2** = **近–远端异质性 + hillock 基因模块** 共载（两者在同一主成分上无法分离）[r1]
- **转录因子**：**`Nfia`** 是本图谱发现的**第一个 club 富集 TF**（FDR<0.01 LRT），受 **Notch** 通路调控[r1]
- **子代产出**：稳态下 club 生成 **ciliated**（`Foxj1+`，见 [[airway_ciliated_cell_cdhr3_foxj1]]）与 **goblet**（`Foxq1+ Gp2+`，见 [[airway_goblet1_tff2_muc5b]] / [[airway_goblet2_lipf_dccp]]）；goblet 经 club 中介产生，标记速率慢于 club[r1]
- **对稀有谱系的次要贡献**（`Scgb1a1-CreER`，day 0 → day 30）：tuft **0.6% → 6.3%**；ionocyte **2.9%**；neuroendocrine **2.5% → 2.6%**（即**基本不来自 club**）—— 见 [[basal_direct_multipotency_rare_airway_lineages]] [r1]
- **Hillock 亚群**：`Scgb1a1+ Krt13+` luminal club 细胞位于 hillock 上层（其下为 `Trp63+ Krt13+` basal 层）；**hillock 内 basal → club 周转更快**（quantile-regression 斜率的秩检验）—— 见 [[airway_hillock_squamous_turnover_program]] [r1]

### Mus musculus · Trachea (distal vs proximal)
- **RNA** (`full-length plate`, **105 个 DEG**, FDR<0.05 LRT): **远端富集 `Muc5b`、`Notch2`、`Il13ra1`**（黏液/黏液化生中介基因）[r1]
- **功能后果** (`ALI culture` + IL-13, n=6 mice, 4 conditions, Tukey HSD): 远端培养中 IL-13 诱导的 `Muc5ac+` goblet 比例**高于近端** → 远端气道**黏液化生倾向更强**（见 [[airway_proximodistal_mucous_metaplasia_gradient]]）[r1]
- **轨迹 hint**：`Krt8/Krt2` 标记**不能**区分 canonical 分支（DC1/2，k=555）与 hillock 分支（DC2/3，k=1,908）→ 近–远端/鳞状轴不能用简单角蛋白组合判读[r1]

## Distinguishing

- **vs [[airway_ciliated_cell_cdhr3_foxj1]]**: ciliated 为 `Foxj1+ Cdhr3+`、club 为 `Scgb1a1+ Foxj1-`；Pulse-Seq 中**未检出 basal → ciliated 轨迹**，ciliated 由 club 产生[r1]。
- **vs [[airway_goblet1_tff2_muc5b]] / [[airway_goblet2_lipf_dccp]]**: goblet 为 `Foxq1+ Gp2+ Muc5ac+`（+ `Tff2/Tff1/Muc5b` 或 `Lipf/Dccp1–3`）；club 为 `Scgb1a1+ Nfia+` 且标记更快（上游中介）[r1]。
- **vs [[airway_hillock_krt13_squamous]]**: hillock 是 `Krt4+ Krt13+ Ecm1+ S100a11+ Cldn3+ Lgals3+ Anxa1+` 的**鳞状/过渡结构**；**`Scgb1a1+ Krt13+` 细胞**是 hillock 内的 club 上层（本页）—— 判型须看 `Krt4/Krt13` 模块 + 分层位置，不能只看 `Krt13`[r1]。
- **vs [[basal_cell_proximal_airway]]**: basal 为 `Trp63+ Krt5+`（占 3′ 数据 **53.5%**），标记率在 60 天内**持平**（自我更新）；club 为 `Scgb1a1+` 且标记率最高[r1]。
- **vs [[airway_neuroendocrine_cell]]**: NE 为 `Ascl1+ Chga+`（CD81 可分选）；club trace 对 NE 的贡献仅 2.5% → 2.6%（**day 0 → day 30 基本不变**）→ 不可把 NE 归因于 club[r1]。
- **vs [[ionocyte_pulmonary]]**: ionocyte 为 `Foxi1+ Ascl3+ Cftr+ Atp6v0d2+`，占上皮 0.39–0.42%，由 basal 直接补充（club trace 仅 2.9%）[r1]。
- **vs [[serous_cell_airway]]**: 人 serous 为 `LTF+ LYZ+ BPIFB1+ CCL28+` 抗菌酶型（跨物种，不可与小鼠 `Scgb1a1+` club 互套）[r1]。
- **`Scgb1a1+` 不等于 club 唯一性**：`Scgb1a1+ Krt13+`（hillock 上层）与 `Scgb1a1+ Muc5b-hi`（远端富集）是**同一 club 身份内的状态**，不应另建兄弟页[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Wagers, A. J., Suva, M. L., Rowe, S. M., Rajagopal, J., & Regev, A. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **上下文中枢**：本页小鼠数据来自 [[montoro2018_mouse_tracheal_airway_epithelium_atlas]]（3′ droplet 7,193 EpCAM+ cells, n=6 mice + 全长板 301 cells + Pulse-Seq 66,265 profiles）[r1]。
- **统计口径**：club 富集 TF/marker 判据 **FDR<0.01 LRT**；近–远端 DEG 判据 **FDR<0.05 LRT**（全长板）；谱系通量以 **quantile-regression β 斜率 + Wald 检验**量化，组间斜率比较用秩检验[r1]。
- **「标记最快」的准确含义**：是**相对标记率**（`Krt5-CreER` 驱动的 mG 阳性比例随时间的斜率），不是绝对增殖率；basal 的比例在 60 天内**持平**，故差异反映**通量**而非增殖[r1]。
- **`cl_id`**：`CL:0000152`（club cell / Clara cell）；`parent: epithelial_cell`（`CL:0000066`）[r1]。
- **跨物种注意**：小鼠 club 为气道分泌细胞主体；人类气道上皮以 goblet/serous 为主的分泌谱（见 [[serous_cell_airway]]），且人类 goblet 与小鼠 **club** 的转录相关性略高于与小鼠 goblet —— 见 [[human_lung_types_mouse_evolution_divergence]]；跨物种套用 `Scgb1a1` 门控需谨慎[r1]。
- **未验证项**：`Nfia` 仅有转录本 + Notch 调控的关联（无 KO/过表达功能实验）；`Notch2`/`Il13ra1` 的远端富集未见蛋白层验证[r1]。
- **`Muc5b` 双归属坑点**：`Muc5b` 同时是 goblet-1 的判别 marker 与**远端 club 的富集基因**；跨细胞类型引用 `Muc5b` 时必须写明所指的是 club 的 distant 状态还是 goblet-1 亚型[r1]。