---
id: human_fetal_lung_multiomic_atlas_he2022
type: context
title: Human Fetal Lung Multiomic Atlas (He 2022; 5–22 pcw scRNA + scATAC + Visium + HCR)
species: Homo sapiens
tissue: Lung
uberon_id: UBERON:0002048
aliases: [He 2022 fetal lung atlas, Human fetal lung cell atlas 5-22 pcw, HLCA-fetal, Fetal lung multiomic atlas]
conditions: [fetal_development_5_6pcw, fetal_development_9_11pcw, fetal_development_15_22pcw, proximal_dissection, distal_dissection]
---

# Human Fetal Lung Multiomic Atlas (He 2022)

> 人类胎肺 **5–22 post-conception weeks (pcw)** 多组学细胞图谱（~71,752 scRNA-seq 细胞、~100K scATAC-seq 细胞 / 67 簇、10x Visium、HCR/IF 原位验证），共解析 **144 个细胞类型/状态**，覆盖上皮、间质、内皮与红细胞/白细胞四大区室[r1]。图纸的组织原则是「**空间反映时间**」——见 [[fetal_lung_proximodistal_space_reflects_time_axis]]。

## Spatial Compartments

- **Distal bud tip / 肺泡前体微环境**：[[fetal_lung_tip_cell_sox9_multipotent]]（SOX9+ 多能顶端祖细胞）、[[fetal_lung_stalk_cell_sox9_low_pdpn]]（顶端–气道/肺泡之间的过渡 stalk）、[[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]]（WNT2 经典配体来源）[r1]
- **Proximal airway / 近端气道微环境**：[[fetal_lung_airway_progenitor_cytl1_pcp4]]、[[fetal_lung_proximal_basal_tp63_f3]]（9 pcw 起，近端富集）、[[fetal_lung_proximal_secretory_goblet_muc5b]]、[[fetal_lung_airway_fibroblast_agtr2_s100a4]]（邻 ASM，分泌 TGFβ3/BMP4/FGF7/18/WNT5A）、[[fetal_lung_myofibroblast_notum_wnt_inhibitor]] [r1]
- **Neuroendocrine 小生境**：[[fetal_pulmonary_neuroendocrine_grp_ascl1]]（GRP+ ASCL1+）、[[fetal_pulmonary_neuroendocrine_ghrl_neurod1]]（GHRL+ NEUROD1+）；11 pcw 时 GRP+ 细胞更靠近顶端，最老年期两类均跨越各气道层 [r1]
- **Developing air sac / 晚期肺泡区（18–22 pcw）**：[[fetal_alveolar_type1_spock2_transitional]]（SPOCK2+ SFTPC−）、AT2（SFTPC+ SFTPA+ NASPA+ ETV5+ SOX9−）、[[fetal_lung_aerocyte_ca4_low_s100a3]]（20–22 pcw 出现）、[[fetal_lung_myofibroblast_notum_wnt_inhibitor]] 的 myofibroblast 3（C7+ RSPO2+ BMPER+）[r1]
- **Vascular / adventitial**：[[fetal_arterial_ec_gria2_omd_dkk2]]（GRIA2+ GJA5+ / DKK2+ SSUH2+ / 近端 OMD+ PTGIS+）、静脉 PLVAP+ ACKR3+ HDAC9+、淋巴 PROX1+ STAB1+ UCP2-LO；adventitial fibroblast（SFRP2+ PI16+ SERPINF1+）围绕大血管 [r1]
- **Mesothelium / cartilage**：远端富集 mesothelium；近端软骨细胞（chondrocyte）与 PNS 细胞**仅在 5–6 pcw 样本回收**[r1]

## Cell Roster

### fetal_development_5_6pcw
- **Epithelial（最早分化上皮已出现）**：[[fetal_lung_tip_cell_sox9_multipotent]]（early 态）、[[fetal_lung_stalk_cell_sox9_low_pdpn]]、[[fetal_pulmonary_neuroendocrine_grp_ascl1]] [r1]
- **Mesenchymal**：early fibroblast（SFRP2+ WNT2+）、PNS、chondrocyte、ASM 前体 [r1]
- **Endothelial**：capillary（THY1+ CD24+）、[[fetal_arterial_ec_gria2_omd_dkk2]]（GRIA2+ GJA5+；动脉先于静脉特化）、lymphatic（PROX1+ STAB1+ UCP2-LO）[r1]
- **Hematopoietic**：embryonic erythrocyte、HMOX1+ erythroblast、macrophage、ILC progenitor [r1]

### fetal_development_9_11pcw
- **Epithelial**：[[fetal_lung_tip_cell_sox9_multipotent]]（mid 态）、[[fetal_lung_stalk_cell_sox9_low_pdpn]]（mid 态）、[[fetal_lung_airway_progenitor_cytl1_pcp4]]（SCGB3A2+ SCGB1A1− CYTL1+ 峰于 11 pcw）、[[fetal_lung_proximal_basal_tp63_f3]]（自 9 pcw）、[[fetal_lung_proximal_secretory_goblet_muc5b]]（proximal secretory 1/2 自 11 pcw）、ciliated（FOXJ1+ ALOX15+ 自 11 pcw）[r1]
- **Mesenchymal**：mid fibroblast（WNT2+ FGFR4-LO）、ASM（自 9 pcw）、vSMC1（NTRK3+ NTN4+ PLN−）/ vSMC2（PLN+）、pericyte（FAM162B+）[r1]
- **Endothelial**：mid/late capillary（可分化为动脉与静脉）、lymphatic [r1]
- **Immune**：macrophage、ILC、DC、NK、B（T 细胞极少/幼稚）[r1]

### fetal_development_15_22pcw
- **Epithelial（肺泡谱系成熟）**：[[fetal_lung_tip_cell_sox9_multipotent]]（late 态，SOX9 保留 + SFTPC/SFTPA 共表达）、AT2（自 15 pcw，22 pcw 显著）、[[fetal_alveolar_type1_spock2_transitional]]（18–20 pcw 分化、21–22 pcw 显著）、[[fetal_lung_proximal_secretory_goblet_muc5b]]（proximal secretory 3 与 SMG secretory 自 15 pcw）、club（SCGB3A2+ SCGB1A1+ SPDEF− MUC16−，scRNA 自 15 pcw）、deuterosomal（FOXJ1+ CDC20B+）、MUC16+ ciliated [r1]
- **Mesenchymal**：[[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]]、[[fetal_lung_airway_fibroblast_agtr2_s100a4]]、[[fetal_lung_myofibroblast_notum_wnt_inhibitor]]（M2 = THBD-HI NOTUM+；M3 自 15 pcw，位于发育中气腔周围）、myofibroblast 1 [r1]
- **Endothelial**：[[fetal_lung_aerocyte_ca4_low_s100a3]]（20–22 pcw）、late capillary、[[fetal_arterial_ec_gria2_omd_dkk2]]、venous、SCG3+ lymphatic EC（valve-like）[r1]
- **Delta（vs 9–11 pcw）**：AT1/AT2 与新微血管同期登场；细胞类型总数上升至 144；proximal vs distal 解剖取样在此时间窗内实施（15/18/20/22 pcw）[r1]

### proximal_dissection
- 富集：[[fetal_lung_proximal_basal_tp63_f3]]、[[fetal_lung_proximal_secretory_goblet_muc5b]]（proximal secretory 1/2/3）、SMG secretory、MUC16+ ciliated、[[fetal_lung_airway_fibroblast_agtr2_s100a4]]、chondrocyte、[[fetal_arterial_ec_gria2_omd_dkk2]]（OMD+ 近端动脉）[r1]

### distal_dissection
- 富集：[[fetal_lung_tip_cell_sox9_multipotent]]、[[fetal_lung_stalk_cell_sox9_low_pdpn]]、[[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]]、mesothelium、[[fetal_lung_aerocyte_ca4_low_s100a3]]（20–22 pcw）[r1]

## Annotation Pitfalls

- **年龄是聚类的主导变量**：91K 上皮分析中早期（5–6）/ 中期（9–11）/ 晚期（15–22 pcw）三窗主导分群；**跨年龄窗直接比较簇标签会把同一身份误读为不同细胞类型**，必须先按时间窗对齐再看 proximodistal 轴[r1]
- **scATAC 覆盖的时代偏置**：scATAC 图谱集中于 12–18 pcw，故 5–6 pcw 的早期状态在染色质层覆盖不足；早期调控推断需回退到 scRNA[r1]
- **Ionocyte / tuft cell 在 scRNA-seq 中缺席**：scRNA-seq 未回收；HCR 在 21–22 pcw 含软骨的近端气道中检出 FOXI1+  putative ionocyte（4/4 肺）与 POU2F3+ putative tuft（2/4 肺）。**单细胞缺席 ≠ 细胞不存在**，罕见气道谱系须原位验证（参见 [[ionocyte_pulmonary]]、[[airway_tuft_cell]]）[r1]
- **PNS 与软骨细胞仅在 5–6 pcw 回收**：晚期样本缺失属取样/消化限制，不可读作发育消失[r1]
- **人类特异状态**：late-tip（`SOX9+ SFTPC/SFTPA+`，自 15 pcw）与 GHRL+ NE 在小鼠无对应物；跨物种搬运 tip/NE 注释会系统性错配[r1]
- **阴性发现**：未检出**脂肪成纤维细胞（lipofibroblast）**、未检出体循环/肺循环 EC、T 细胞基本缺席——均为该窗口与采样策略下的阴性结果（对照成人 [[lipofibroblast_human_lung]] 的存在，属发育窗口差异而非否证）[r1]
- **解剖学层级限制**：本 Atlas 为整肺/粗解剖取样，**不解析支气管壁（bronchial wall）层级**，不得用其替代成人气道壁图谱做空间对照[r1]

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Zhang, Q., Sun, J., ... & Teichmann, S. A. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860.e25. https://doi.org/10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- 平台组合：10x scRNA-seq（~71,752 cells）+ 10x scATAC-seq（~100K cells / 67 clusters）+ 10x Visium + HCR/IF。重复本图谱的基因面板时应同时查 [[snrna_seq]] 与 [[scrna_10x_3p]] 的模态偏置说明。
- 取样策略：5/6/9/11 pcw 为整肺，15/18/20/22 pcw 为**近端–远端深解剖**——因此「近端 vs 远端」的差异只在 15–22 pcw 窗口内被直接检验，跨窗比较只检验时间。
- 关键调控因子（scATAC motif）：TEAD(Yap) 于 mid-stalk；HNF1B 于 late-tip；ZBTB7A 于 early-tip/stalk/airway progenitor；NKX2.1 于 AT1/AT2；KLF 于 secretory + AT1/AT2；TP63 于 basal。