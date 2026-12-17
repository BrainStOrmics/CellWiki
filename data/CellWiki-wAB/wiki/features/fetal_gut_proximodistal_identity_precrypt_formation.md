---
id: fetal_gut_proximodistal_identity_precrypt_formation
type: feature
feature_kind: program
title: Proximodistal (SI vs Colon) Identity Established Before Crypt Formation
aliases: [Proximodistal identity precedes morphogenesis, Pre-crypt regional identity, SI vs colon program, CCL25/APOE regional axis]
modalities: [rna, spatial]
key_cells: [fetal_intestinal_stem_progenitor_vtn_onecut2_gata4, fibroblast_col15a1_progenitor, colon_best4_enterocyte_otop2_otop3_ca7]
---

# Proximodistal (SI vs Colon) Identity Established Before Crypt Formation

> 胎儿肠道的**近–远轴（小肠 vs 结肠）身份**在**绒毛/隐窝形态发生之前**即已转录层面确立：由近端 `CCL25` / 远端 `APOE` 标记，成纤维细胞区室（S2）即有 **885 个 TI-vs-结肠 DEG**；远端 `LEFTY1` vs 近端 `FOXD1`/`F3` 程序分立 [r1]。

## Composition / Mapping

- **上皮层标记**: 近端（小肠，SI）`+CCL25`；远端（结肠）`+APOE`——两者在**绒毛/隐窝尚未形成的 <12 PCW 时期即可区分**，说明区域身份**先于形态** [r1]
- **干性细胞层**: 小肠限制的干性/祖细胞态（`VTN-hi`、`LGR5-low`、`ONECUT2+`、`GATA4+`）在 12 PCW 后丢失 `GATA4`，是**区域 × 时间双门控**的状态 → [[fetal_intestinal_stem_progenitor_vtn_onecut2_gata4]] [r1]
- **成纤维（S2）层**: **885 DEG**（末端回肠 TI vs 结肠）——**结肠** `POSTN+`、**末端回肠** `PDGFRA+`；早期结肠另有 `BMP3+ POSTN` 信号；区域差异在 S2 周隐窝 telocyte 中已确立（对应 [[fibroblast_col15a1_progenitor]]）[r1]
- **TF 程序**: 远端 `+LEFTY1`、近端 `+FOXD1` / `+F3`；`FOXD1` 亦被列为**位置相关 TF 模块**之一（44 个 location-varying 模块中的末端回肠代表）[r1]
- **预测神经互作**: 远端 `LEFTY1` → `ACVR2B`（抑制性运动神经元侧受体）——**配体–受体预测**，非功能验证 [r1]
- **吸收谱系**: [[colon_best4_enterocyte_otop2_otop3_ca7]] 在**最早时间点**即存在，且频率**不随隐窝–绒毛单位**变化 → 其身份不由隐窝形成驱动 [r1]

## Cross-modal Behavior

- **RNA (`10x 3' scRNA-seq`)**: 区域身份读出以成纤维区室最强（885 DEG），上皮区室以 `CCL25`/`APOE` 二极最简洁 [r1]
- **Spatial (`ST`, 12/19 PCW + adult)**: 近–远轴在切片上可被定位；上皮 Hedgehog 模块（`IHH`/`LRP5`）贴管腔，与区域轴**正交**——见 [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]] [r1]
- **IHC**: `F3` hillock 随绒毛抬升（11/15/20 PCW）→ 形态发生时序与区域身份时序**可分辨** [r1]
- **TF 模块 (`AUC`)**: 306 个时间相关 + 44 个位置相关模块分离「时间轴」与「位置轴」——区域身份属**位置轴** [r1]

## Specificity & Pitfalls

- **「先于」的证据层级**: 「区域身份 precedes 形态发生」是基于**时间窗共现**（<12 PCW 即可区分 + 该期无隐窝）的**相关性推断**，本文**无**谱系示踪或异位移植实验；不得写成「区域身份指定形态」的因果结论 [r1]
- **`POSTN`/`PDGFRA` 不可跨区室搬运**: 这两者是**成纤维 S2 内**的 TI-vs-结肠判别基因，不是上皮门控；反之 `CCL25`/`APOE` 是**上皮**轴——两轴不可互换 [r1]
- **`APOE` 多义性**: `APOE` 在多种基质/巨噬细胞中亦高表达（见 [[ens_glia_eln_tfap2a_type2]] 的 3 型 `APOE+`），单凭 `APOE+` 定「远端上皮」会与间质混杂；须与上皮身份共标 [r1]
- **`CCL25`–`CCR9` 的发育期限定**: 本文以 `CCL25` 作为**区域标记**；该趋化轴在免疫细胞上的受体侧建立需另看 [[fetal_gut_immune_influx_12pcw_lti_ilc3_niche]]，不可用同一数据同时断言「趋化功能已生效」 [r1]
- **`LEFTY1`→`ACVR2B` 为预测**: NicheNet 类配体–受体推断，**无**阻断实验；且 `ACVR2B` 在神经侧的表达为转录层读出 [r1]
- **结肠发育滞后混淆**: 结肠肌层本身**滞后**于近端（见 [[muscularis_smooth_muscle_progenitor_plpp2]]）；跨区室比较时，部分「远端差异」可能来自**发育阶段差**而非区域身份——须按 PCW 匹配后重算 [r1]
- **与本图谱前的成人体系不可混用**: Kinchen S1–S4 命名来自**成人**基质参考；胎儿 S2 区域差异（885 DEG）与成人结肠/回肠基质差异不可直接换算 [r1]

## References

- [r1] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., Ashley, N., Khamis, D., Fowler, C., Morrissey, E., Cunningham, C., Johnson, P. R. V., Koohy, H., & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **主图谱页**: [[fawknercorbett2021_human_fetal_intestine_atlas]]；空间层: [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]]。
- **为何建 feature 页**：这是「区域身份 vs 形态发生」的**时序关系**结论，跨上皮与成纤维两个区室、跨 scRNA 与 ST 两个模态，无法归到任一单个 `cell_identity` 页。
- **数值锚点**：S2（周隐窝 telocyte）TI-vs-结肠 **885 DEG**；区域 TF 模块 `FOXD1`（末端回肠）属 **44 个 location-varying** 模块之一 [r1]
- **相关页**: [[fibroblast_col15a1_progenitor]]、[[fetal_intestinal_stem_progenitor_vtn_onecut2_gata4]]、[[colon_best4_enterocyte_otop2_otop3_ca7]]。
- **待补**：按 PCW 匹配的区域 DEG 重算（排除发育滞后）；`CCL25`/`APOE` 蛋白层共标；`LEFTY1`–`ACVR2B` 的扰动实验；小鼠肠的区域轴对照。