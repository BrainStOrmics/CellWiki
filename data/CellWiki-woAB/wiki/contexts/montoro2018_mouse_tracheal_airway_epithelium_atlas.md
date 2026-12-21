---
id: montoro2018_mouse_tracheal_airway_epithelium_atlas
type: context
title: Mouse Tracheal Airway Epithelium scRNA-seq + Pulse-Seq Lineage-Tracing Atlas (Montoro 2018)
species: Mus musculus
tissue: Trachea
uberon_id: UBERON:0003126
aliases: [Montoro 2018 tracheal atlas, Mouse tracheal epithelial atlas, Airway epithelial revised hierarchy, Pulse-Seq tracheal atlas]
conditions: [normal, lineage-tracing, IL-13 stimulation]
---

# Mouse Tracheal Airway Epithelium scRNA-seq + Pulse-Seq Lineage-Tracing Atlas (Montoro 2018)

> 成体小鼠**气管上皮**的近–远端整合图谱：3′ droplet（7,193 `EpCAM+` 细胞，n=6 小鼠）+ 全长板法（301 细胞）联合定共识 marker，叠加 **Pulse-Seq 谱系示踪**（`Krt5-CreER/LSL-mT/mG`，day 0/30/60，66,265 个 mG+/mT+ profile，n=3 小鼠/时间点）定量「谁生了谁」[r1]。核心结论是**修订版气道上皮层级**：**basal 细胞是 club、tuft（两个亚型）、neuroendocrine 与 ionocyte 的直接多能母细胞**，club 细胞是近端 ciliated 与 goblet 细胞的主要来源；并首次描述表达气道绝大部分 `Cftr` 的**肺 ionocyte**[r1]。旁证覆盖小鼠**黏膜下腺（SMG）**、**鼻呼吸上皮与嗅神经上皮**、**人支气管**（78,217 个人支气管 profile，n=1）与**雪貂** basal-cell ALI 培养[r1]。

## Spatial Compartments

- **Tracheal lumen / luminal layer（近端–远端连续带）**: [[airway_ciliated_cell_cdhr3_foxj1]]（纤毛刷状缘，无 hillock 覆盖）、[[airway_club_cell]]、[[airway_goblet1_tff2_muc5b]]、[[airway_goblet2_lipf_dccp]]、[[airway_tuft_cell]]、[[airway_neuroendocrine_cell]]、[[ionocyte_pulmonary]] [r1]
- **Basal layer（基底，`Trp63+ Krt5+`，占总上皮 53.5%）**: [[basal_cell_proximal_airway]]；含 **hillock 亚态** = `Trp63+ Krt13+` 基底细胞 [r1]
- **Hillock（隆起，连续分层的 `Krt4+ Krt13+` 细胞群）**: [[airway_hillock_krt13_squamous]] —— 分层结构中**缺乏腔面 ciliated 细胞**；`Trp63+ Krt13+` basal → `Scgb1a1+ Krt13+` luminal club 的层状构造 [r1]
- **Submucosal gland（SMG，黏膜下腺）**: [[ionocyte_pulmonary]] 亦见于 SMG、鼻呼吸上皮与嗅神经上皮（跨解剖位点验证）[r1]
- **Region 采样轴**: 近端 vs 远端气管片段分别取材（NE 细胞仅在近端样本回收 → 区域采样偏置 caveat）[r1]

## Cell Roster

### normal （成体小鼠气管上皮，稳态）
- **Basal / progenitor**: [[basal_cell_proximal_airway]]（53.5%，`Trp63+ Krt5+`；Pulse-Seq 标记比例随时间平坦 = 自我更新）[r1]
- **Secretory / luminal**: [[airway_club_cell]]（`Scgb1a1+ Nfia+`，Pulse-Seq 标记最快）、[[airway_goblet1_tff2_muc5b]]、[[airway_goblet2_lipf_dccp]]、[[airway_hillock_krt13_squamous]]（`Krt4+ Krt13+`）[r1]
- **Ciliated**: [[airway_ciliated_cell_cdhr3_foxj1]]（`Foxj1+ Cdhr3+`；仅占 1.5% 的 `Cftr` 转录本）[r1]
- **Rare / specialized**: [[ionocyte_pulmonary]]（0.39–0.42%，约 1,038±501 个/气管；表达 54.4% 的 `Cftr` 转录本）、[[airway_tuft_cell]]（892 细胞，n=15 小鼠）、[[airway_tuft1_pou2f3_gng13]]、[[airway_tuft2_alox5ap_gfi1b_spib]]、[[airway_neuroendocrine_cell]]（`Ascl1+`，CD81 可分选，近端限制）[r1]
- **Non-epithelial（已剔除）**: 1,873 个污染的非上皮细胞被移除；双体按 >3,700 genes/cell 阈值排除 [r1]

### lineage-tracing （Krt5-CreER Pulse-Seq，day 0/30/60）
- **Basal 谱系产出**: [[airway_club_cell]]、[[airway_tuft_cell]]（day 0 0% → day 30 **22.9%**，95% CI 0.17–0.30）、[[airway_neuroendocrine_cell]]、[[ionocyte_pulmonary]] —— 于**可比速率**直接产生[r1]
- **Club 谱系（对照臂）**: `Scgb1a1-CreER` 对稀有谱系贡献极小（tuft 0.6% → 6.3%；ionocyte 2.9%；NE 2.5% → 2.6%）；club 是近端 ciliated / goblet 的**主要**来源（标记较慢）[r1]
- **Hillock 内的加速 turnover**: `Krt13+` 区室内 basal→club 通量更快（量化回归斜率秩检验）[r1]

### IL-13 stimulation （ALI 培养，近端 vs 远端）
- **黏液化生梯度**: 远端 club 高表达 `Muc5b`、`Notch2`、`Il13ra1`；IL-13 刺激下远端 ALI 的 `Muc5ac+` goblet 分化强于近端（`Foxj1-GFP+` 门内计数，n=6 小鼠，4 条件，Tukey HSD）[r1]

### 跨物种 / 跨位点验证（人、雪貂、SMG、鼻上皮）
- **人支气管**: `FOXI1+ ASCL3+ CFTR+` 细胞占气道上皮 **0.5–1.5%**（FDR<1e-10）；RNA FISH 共定位（3 例人支气管）；78,217 细胞人支气管 scRNA-seq（n=1）确认 ionocyte 为 CFTR 主源 → 接 [[human_lung_cell_atlas_travaglini2020]] 的人侧先验池[r1]
- **雪貂**: basal-cell ALI 中 `dCas9-VP64/p65` `Foxi1-TA` 诱导 ionocyte 基因并产生 CFTR 抑制剂敏感 ΔIsc（n=6 vs mock n=5）[r1]

## Annotation Pitfalls

- **稀有类型整簇丢失**：ionocyte 仅 0.42% 细胞数（在 301 细胞全长数据中仅 17 个），**在一个 WT 重复中完全缺失**；「未检出 ≠ 不存在」，需 `Foxi1-GFP` / `Foxj1-GFP` 定向分选或超采样相关性缩放（7,193 中 288 个稀有细胞）才能做统计[r1]。
- **区域采样偏置**：[[airway_neuroendocrine_cell]] 仅在**近端**气管片段回收 —— 属于采样限制而非生物学分布结论[r1]。
- **共识 marker 的双平台门槛**：本图谱要求 marker 在 3′ droplet 与全长板法**两侧**均达 FDR<0.01（LRT）才记为 consensus；单平台显著性不可直接跨平台搬运[r1]。
- **平台混合**：3′ droplet 与全长板法（301 细胞）细胞数极不对称；比例陈述必须标注平台口径（见 [[scrna_10x_3p]]）[r1]。
- **Pulse-Seq 标记率 ≠ 分化速率**：速率读数是量化回归（β，Wald 检验）的**斜率**而非终点百分比；报告任何「谁生了谁」必须同时给时间点与检验[r1]。
- **hillock 与 canonical basal→club 分支不可混用**：扩散映射上 `DC1/2`（canonical，k=555）与 `DC2/3`（hillock，k=1,908）为**两条路径**；`Krt8/Krt2` 无法区分二者[r1]。
- **未见 basal→ciliated 轨迹**：稳态下 ciliated 由 club 生成；「无轨迹」为阴性证据，不等于任何损伤语境下不成立[r1]。
- **人侧 n=1**：人支气管 scRNA-seq 仅 1 例，不能替代人群级验证[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **实验规模**：3′ droplet 7,193 `EpCAM+` 气管上皮细胞（n=6 小鼠）；全长板法 301 细胞（近端/远端）；Pulse-Seq 66,265 个 mG+/mT+ profile（`Krt5-CreER/LSL-mT/mG`，day 0/30/60，n=3/时间点）；1,873 个污染非上皮细胞剔除，双体按 >3,700 genes/cell 排除 [r1]。
- **配套 feature 页**：[[pulmonary_ionocyte_cftr_dominance_axis]]、[[airway_proximodistal_mucous_metaplasia_gradient]]、[[airway_hillock_squamous_turnover_program]]、[[basal_direct_multipotency_rare_airway_lineages]] [r1]。
- **疾病相关基因–细胞类型映射（哮喘 GWAS）**：`Cdhr3`（鼻病毒 C 受体，重度儿童加重）→ [[airway_ciliated_cell_cdhr3_foxj1]]；`Rgs13` → [[airway_tuft_cell]]；`Cftr` → [[ionocyte_pulmonary]]（三者均 cell-type-enriched，FDR<0.01 LRT）[r1]。
- **批次稳健性**：6 个重复间无显著批次效应（均贡献到全部簇），log2(TPM+1) 相关性高 [r1]。
- **未解决/待跟进**：真实 CF 患者中的单细胞 `CFTR` 分布模式未定；`CFTRinh-172` 敏感的 ΔIeq 可能**低估**真实抑制剂敏感电流（未达稳态平台）[r1]。
- **跨物种**：小鼠侧以本页为锚；人侧先验池见 [[human_lung_cell_atlas_travaglini2020]]（`FOXI1+ ASCL3+ CFTR+` 命名可对齐）。