---
id: covid19_sc4_single_cell_atlas_ren2021
type: context
title: SC4 COVID-19 Single-Cell Atlas (Ren 2021)
species: Homo sapiens
tissue: PBMC
uberon_id: null
aliases:
- SC4 COVID-19 Atlas
- Ren 2021 COVID-19 atlas
- Single Cell Consortium for COVID-19 in China
- HRA001149
conditions:
- normal
- COVID-19 mild/moderate
- COVID-19 severe/critical
- convalescence
---

# SC4 COVID-19 Single-Cell Atlas (Ren 2021)

> Single Cell Consortium for COVID-19 in China (SC4) 构建的 COVID-19 多组织单细胞图谱：284 份样本 / 196 人（171 COVID-19 + 25 健康对照）/ **1,462,702 高质细胞** / 64 个细胞簇。样本构成：249 PBMC（部分含 B 或 T 分选）、12 BALF、22 sputum、1 PFMC；7 例患者有配对 BALF+PBMC。平台：10x Genomics 5′（GEX + TCR/BCR）与部分 3′；GEX 用 kallisto/bustools，V(D)J 用 CellRanger；数据号 **HRA001149**。本页是所有 viral-RNA、hyper-inflammatory、lung–blood crosstalk 实体的宿主上下文。

## Spatial Compartments

- **Peripheral blood / PBMC**（249 样本，主阵地）: [[mono_cd14_il1b_cytokine_storm]], [[mono_cd14_hladpb1]], [[mono_cd14_vcan]], [[megakaryocyte]], [[b_plasma_mzb1_xbp1]], [[b_plasmablast_mki67]], [[b_memory_cd27_aim2]], [[pdc_lilra4]], [[neutrophil_cst7]], [[t_cd8_tnf_ifng]], [[mait_cell_trav1_2_slc4a10_gzmk]], [[t_cd8_naive_lef1]], [[t_cd8_proliferative_mki67_gzmk]], [[t_cd4_anxa2]] [r1]
- **Lower respiratory tract / BALF**（12 样本）: 病毒 RNA+ 上皮（ciliated / secretory / squamous）与病毒 RNA+ 免疫细胞（neutrophil、macrophage、plasma B、T、NK）共处；[[neutrophil_cst7]]、[[mono_cd14_il1b_cytokine_storm]] 的 BALF 对应状态为炎症焦点 [r1]
- **Upper/mixed respiratory tract / sputum**（22 样本）: 与 BALF 类似的上皮–髓系界面，病毒 RNA 检出率更低 [r1]
- **Pleural fluid / PFMC**（1 样本）: 未检出病毒 RNA，未纳入主要分析 [r1]

## Cell Roster

### normal (healthy control, PBMC)
- **Myeloid**: [[monocyte]]（CD14+ 三态 [[mono_cd14_il1b_cytokine_storm]] / [[mono_cd14_hladpb1]] / [[mono_cd14_vcan]] 均存在但比例低）, [[dendritic_cell]]（含 [[pdc_lilra4]]）, [[neutrophil_cst7]] [r1]
- **B lineage**: [[b_cell]]（含 [[b_memory_cd27_aim2]]）, [[plasma_cell]]（[[b_plasma_mzb1_xbp1]], [[b_plasmablast_mki67]] 稀少） [r1]
- **T / NK**: [[cd8_t_cell]]（[[t_cd8_naive_lef1]] 为主）, [[cd4_t_cell]]（含 [[t_cd4_anxa2]]）, [[nk_cell]] [r1]
- **Platelet lineage**: [[megakaryocyte]]（低丰度基线） [r1]

### COVID-19 (mild/moderate → severe/critical, PBMC)
- **Expanded in severe progression**: [[megakaryocyte]]（中位 ~2%，最高 ~15%）, [[mono_cd14_il1b_cytokine_storm]], [[b_plasma_mzb1_xbp1]]（可达 PBMC 的 15%，其他患者 <3%）, [[b_plasmablast_mki67]], [[b_memory_cd27_aim2]], [[neutrophil_cst7]], [[t_cd8_tnf_ifng]], [[t_cd8_proliferative_mki67_gzmk]]（尤以恢复期）, [[mait_cell_trav1_2_slc4a10_gzmk]]（见 Annotation Pitfalls） [r1]
- **Expanded in convalescence**: [[mono_cd14_vcan]]（进展期 + 恢复期均升）, [[mono_cd14_hladpb1]]（老年恢复期）, [[t_cd8_proliferative_mki67_gzmk]] [r1]
- **Depleted (lymphopenia)**: [[pdc_lilra4]]（进展期 + 恢复期均降，DC 整体下降）, [[t_cd8_naive_lef1]]（naive CD8）, [[t_cd4_anxa2]], γδ T（TRDV2+ 簇） [r1]
- **Unchanged / weak**: [[nk_cell]] 总体无显著变化；B 细胞总体升、T 与 DC 总体降 [r1]

### COVID-19 (BALF / sputum)
- **Viral-RNA+ epithelial**: ciliated、secretory、squamous 三型上皮均可检出 SARS-CoV-2 RNA（见 [[covid_viral_rna_cell_detection]]） [r1]
- **Viral-RNA+ immune**: [[neutrophil_cst7]]、macrophage、[[b_plasma_mzb1_xbp1]]、T、NK；免疫细胞携带的病毒 RNA 序列数**多于**上皮细胞 [r1]
- **Hyper-inflammatory (BALF 双阳性 5 类)**: Macro_c2-CCL3L1、[[mono_cd14_il1b_cytokine_storm]]、[[mono_cd14_hladpb1]]、[[mono_cd14_vcan]]、[[neutrophil_cst7]]；**BALF 的 T 细胞与上皮细胞炎症评分 ~0** [r1]
- **Not detectable**: 肺泡 II 型细胞（AT2）在 BALF 中极稀少，未检出 SARS-CoV-2 RNA [r1]

## Annotation Pitfalls

- **病毒检出率低且高度平台依赖**：最高仅 ~6%（N 基因），阴性结果**不能**排除感染；详见 [[covid_viral_rna_cell_detection]][r1]。
- **新鲜 vs 冻存批次效应**：冻存对照的基线簇频率高于新鲜样本（~8.2% vs ~5.8%）；跨批次比较须在批次内进行（原文 Fig S3D–G）[r1]。
- **采样天数混杂**：校正技术协变量后大部分与发病天数的相关性不再显著（仅 `B_c05-MZB1-XBP1` 名义 R=−0.28, p=0.0011，未过 ANOVA）[r1]。
- **簇比例方向在同一论文内不一致**：`Mono_c1`/`Mega`/`T_CD8_c09`/`T_CD8_c06`/`Mono_c3` 在进展期-重型中富集，但 `Mega` 与 `T_CD4_c08` 在组成表中为低；`T_CD8_c10-MKI67-GZMK` 同时出现在「重型升高」与「进展-重型降低」两处表述。引用时须指明所用对照轴（progression-severe vs convalescence-severe），已登记于工作区根 `contradictions.md`，并见本页 Notes [r1]。
- **分区膨胀导致的系统性伪影**：`S100A8/S100A9` 在重型进展期几乎所有 BALF 与 PBMC 簇（含 T、B、NK、DC）都显著上调，主要由 [[megakaryocyte]] 与 [[monocyte]] 提供，不能据此把这些 T/B 簇误判为 S100A8+ 亚型 [r1]。
- **性别/年龄是强协变量**：`T_CD8_c01-LEF1` 百分比与年龄负相关（Spearman R=−0.52, p=8.678×10⁻¹²；TCR 多样性 R=−0.50, p=8.2×10⁻¹¹）；`T_CD8_c09-SLC4A10` TCR 多样性 R=−0.54, p=1.26×10⁻¹² [r1]。
- **AT2 缺失**：BALF 中 AT2 稀少，本图谱无法确认 AT2 是否为感染位点 [r1]。
- **相关性方法学**：BSG/TFRC 与病毒载量的 Pearson 回归剔除了 dropout 零点，可能高估相关强度 [r1]。
- **STARTRAC 仅对 >5 细胞的克隆计算**，多样性比较存在细胞数截断 [r1]。

## Cross-compartment Summary

- **病毒 RNA 仅见于呼吸道**：全部 3,085 个 viral-RNA+ 细胞来自 BALF（6/12 样本）与 sputum（2/22 样本），**PBMC 与 PFMC 从未检出** [r1]。
- **肺–血细胞因子对话枢纽**: `CCL3`、`IL1B`、`CXCL16`、`IL1R2`、`CCR5`、`CCL3L1`；PBMC 内部互作远低于 BALF，例外是 [[megakaryocyte]] IL1B → [[mono_cd14_il1b_cytokine_storm]] / macrophage IL1R2（得分 9.2–25.0，最高）[r1]。
- **血浆蛋白验证**（19 例配对患者）：重型者 IL1B、TNF、IL-6、CCL3 升高，与 scRNA 一致；TNF 60→90 pg/mL，IFNG 20→32→52→55 pg/mL [r1]。
- **超炎患者分层**：按 `Mono_c1` 与 `Mega` 富集（>0.5 scaled ratio）分层——两者皆无 42.1%、仅 Mono 34.2%、两者皆有 15.8%、仅 Mega 7.9%；"both"/"Mono" 组细胞因子与炎症评分显著更高（见 [[covid_cytokine_storm_scores]]）[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Zhang, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913.e19. | year: 2021 | if: 45.5 | weight: 43

## Notes

- **统计口径**：协变量校正 ANOVA（新鲜/冻存、发病天数）；两组比较用双侧非配对 Wilcoxon；性别差异用单侧 Wilcoxon；各亚型 vs 其余细胞的超炎判定用单尾 Mann-Whitney；组织/组别偏好用 RO/E；细胞互作用 CSOmap 2D 伪空间；TCR/BCR 状态转换用 STARTRAC；B 细胞轨迹用 RNA velocity。
- **簇颗粒度**：原文共 64 个簇，命名形如 `Mono_c1-CD14-CCL3`、`T_CD8_c09-SLC4A10`；逐簇 marker 表**不**在本 context 页复制，请查对应 `cell_identity` 页。
- 本页仅登记宿主拓扑与群体变化 Delta；具体门控与鉴别逻辑见各细胞页。