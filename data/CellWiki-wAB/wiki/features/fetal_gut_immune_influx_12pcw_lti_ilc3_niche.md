---
id: fetal_gut_immune_influx_12pcw_lti_ilc3_niche
type: feature
feature_kind: spatial_niche
title: Fetal Gut Immune Influx at 12 PCW — Naive CD4+/CD8+ T, NK, ILC1, ILC3 (IL7RA+ ID2+ LTi-like, up to 30% of late immune cells); Myeloid Enrichment <10 PCW
aliases: [Fetal gut immune influx, 12 PCW immune influx, Fetal ILC3-LTi niche, ILC3–S4 fibroblast niche]
modalities: [rna, spatial]
key_cells: [fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut, ilc3_il7r_lti_like, ens_glia_colonic_gfra3_lymphoid_associated]
---

# Fetal Gut Immune Influx at 12 PCW

> 胎儿肠道免疫的**时间闸门**：**2,199 个免疫细胞 / 6 个谱系**（巨噬、单核、树突、嗜酸、适应性、ILC），**第一孕期结束前稀少**，**<10 PCW 以髓系为主**，**12 PCW 起**出现 naive CD4+/CD8+ T、NK、ILC1 与 ILC3 的**同步 influx**；`IL7RA+ ID2+` 的 **ILC3 呈 LTi 样**，在晚期样本中可达免疫细胞的 **30%**，与 S4 成纤维构成淋巴组织组织者（LTo）龛 [r1]。

## Composition / Mapping

- **区室规模**: 免疫 12 簇 / **2,199 cells**；**小肠 3–8%** vs **结肠 1–2.5%**（小肠显著更高）[r1]
- **时间轴（<10 PCW → 12 PCW → 晚期）**: 早期**髓系富集**（巨噬/单核/树突/嗜酸）→ **12 PCW** 适应性（naive CD4+/CD8+ T）+ NK + ILC1 + ILC3 同步 influx → 晚期 **ILC3 可达 30%** 免疫细胞 [r1]
- **ILC3 的 LTi 样表型**: `+IL7RA`、`+ID2`；与 [[ilc3_il7r_lti_like]] 的 LTi 样程序一致；ST/shared 数据中与 `RORC+ CXCR5+` LTi 侧对应 → 亦见 [[ilcp_lti_like_progenitor_intestine]] [r1]
- **ILC3–S4 成纤维 LTi 龛**: 三对配体–受体轴——**`VCAM1`–`ITGB7`**（黏附）、**`IL7`–`IL7R`**（存活）、**`CCL19`/`CCL21`–`CCR7`**（定位），成纤维侧为 [[fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut]]（`CCL19+ CCL21+ CXCL13+`）[r1]
- **S4 时间窗**: S4 于 **12 PCW 前缺如**、随发育升高、**小肠限制**——与免疫 influx **同窗**，构成龛的先决条件 [r1]
- **结肠侧**: [[ens_glia_colonic_gfra3_lymphoid_associated]]（`GFRA3+`，**唯一发育期来源**）在 **15 PCW** 靠近**淋巴滤泡**扩张，是结肠侧淋巴组织发生的胶质成分 [r1]
- **成人落点（ST）**: 成人黏膜下**淋巴滤泡**中 S4 + B / T / 髓系共定位，`CCR7`–`CCL19` 轴持续存在 → [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]] [r1]

## Cross-modal Behavior

- **RNA (`10x 3' scRNA-seq`)**: 6 谱系 / 12 簇的划分与 influx 时序来自 scRNA；`IL7RA`/`ID2` 是 ILC3 侧的转录门控 [r1]
- **Spatial (`ST`)**: 成人 2 例切片上淋巴滤泡的 S4+免疫共定位由**去卷积**给出（参考免疫字典为成人 Smillie 结肠），胎儿期淋巴滤泡结构在 12/19 PCW 切片中**未成形态学滤泡** [r1]
- **配体–受体**: 三轴共表达来自 scRNA 的受体–配体共现 + 邻接分布，**无**阻断实验；方向性（成纤维→ILC3）由配体在成纤维、受体在 ILC3 的表达极性推定 [r1]
- **细胞周期分层**: G2M/S 与 G1 细胞的 mRNA 检出差异已在丰度比较中校正（见 [[scrna_10x_3p_antibody_hashtag_multiplex_fetal_gut]]）[r1]

## Specificity & Pitfalls

- **「influx」是相关性时段，不是迁移实验**: 12 PCW 的免疫细胞出现是**共现时间窗**推断，本文**无**谱系示踪、无归巢实验；不得写成「细胞在 12 PCW 迁入」的机制陈述 [r1]
- **30% 是晚期样本内的比例，不是解剖学占比**: 晚期样本的分母是全免疫区室（2,199 cells 全库）；且该比例受**样本组成与解离回收**影响，非组织绝对占比 [r1]
- **免疫含量整体很低**: 2,199/76,592 细胞 ≈ 2.9%；小肠 3–8% vs 结肠 1–2.5% 的差异**未做协变量分层**（PCW 未匹配、无个体重复），只能作为**方向性描述** [r1]
- **`IL7RA+ ID2+` 非 ILC3 专属**: LTi 样程序与 [[ilcp_lti_like_progenitor_intestine]] 共享；单凭 `IL7RA+ ID2+` 不能定「成熟 ILC3」，需联合 `RORC`/`KIT` 与谱系阴性门控 [r1]
- **`TNFSF11`(RANKL) 两侧出现**: S4 是**肠道唯一 RANKL 来源**（见 [[fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut]]），而 `NCR+ ILC3` 在其他数据中被报道亦表达 `TNFSF11`/`TNFRSF11A`（见 [[mlto_cxcl13_mesenchymal_lymphoid_organizer]] 的同类 caveat）——**不可单凭 `TNFSF11+` 判细胞类型** [r1]
- **与 Elmentaite 2021 的时间窗不同**: [[elmentaite2021_human_intestine_space_time_atlas]] 的胎儿免疫为 6–17 PCW 且含 `NCR+ ILC3` 与 `ILC2`；本文为 8–22 PCW 且以 `IL7RA+ ID2+` LTi 样 ILC3 为主——**两者不可互为否证**，取交集前须先做 PCW 匹配 [r1]
- **结肠 < 小肠 不等于肠道免疫只在小肠发育**: 结肠侧另有 `GFRA3+` 胶质–滤泡轴；两区室的淋巴组织发生机制**不同**，不可用一侧缺如推断另一侧 [r1]

## References

- [r1] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., Ashley, N., Khamis, D., Fowler, C., Morrissey, E., Cunningham, C., Johnson, P. R. V., Koohy, H., & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **主图谱页**: [[fawknercorbett2021_human_fetal_intestine_atlas]]；空间层: [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]]。
- **为何建 feature 页**：influx 时序 + ILC3–S4 龛是一个**跨细胞类型的空间生态位**，横跨免疫与成纤维两个区室及 scRNA/ST 两模态。
- **数值锚点**：2,199 免疫细胞 / 6 谱系 / 小肠 3–8% vs 结肠 1–2.5% / ILC3 晚期 ≤30%；S4 于 12 PCW 前缺如 [r1]
- **相关页**: [[fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut]]、[[ilc3_il7r_lti_like]]、[[ens_glia_colonic_gfra3_lymphoid_associated]]、[[human_lymphoid_organogenesis_mlto_lec2_lti_niche]]。
- **待补**：按 PCW 匹配的小肠/结肠免疫比例重算（含个体重复）；`VCAM1`–`ITGB7` / `IL7`–`IL7R` 的阻断实验；胎儿期淋巴聚集体的原位（smFISH/IHC）确认；与 mLN 时间窗（~12 PCW 出现）的联合建模。