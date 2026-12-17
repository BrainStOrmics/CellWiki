---
id: fetal_lung_proximodistal_space_reflects_time_axis
type: feature
feature_kind: spatial_niche
title: Proximodistal Differentiation Gradient — 'Space Reflects Time' (Fetal Lung Epithelial Axis)
aliases: [space reflects time, proximodistal gradient fetal lung, tip-stalk-airway progenitor axis, 近远轴分化梯度, WNT2 vs WNT5A/FGF microdomain]
modalities: [rna, chromatin, spatial]
key_cells: [fetal_lung_tip_cell_sox9_multipotent, fetal_lung_stalk_cell_sox9_low_pdpn, fetal_lung_airway_progenitor_cytl1_pcp4, fetal_lung_alveolar_fibroblast_wnt2_fgfr4, fetal_lung_airway_fibroblast_agtr2_s100a4]
---

# Proximodistal Differentiation Gradient — 'Space Reflects Time'

> [[human_fetal_lung_multiomic_atlas_he2022]] 的组织原则：人胎肺上皮沿**近–远（proximodistal）解剖轴**排布为 `tip → stalk → airway progenitor → 终末分化（club/secretory/basal/ciliated 或 AT1/AT2）` 的连续状态序列，且该空间序列**镜像发育时序**——最远端（tip）状态在时序上先于 stalk 与近端气道状态出现[r1]。

## Composition / Mapping

- **空间序列（远端 → 近端）**：[[fetal_lung_tip_cell_sox9_multipotent]]（SOX9+ ID2+ ETV5+ TESC+ TPPP3+ STC1+）→ [[fetal_lung_stalk_cell_sox9_low_pdpn]]（SOX9-LO/− PDPN-LO HOPX-LO，失 FOXP2/SOX9、获 PDPN 与 AGER，晚期 AQP5）→ [[fetal_lung_airway_progenitor_cytl1_pcp4]]（CYTL1-LO/+ PCP4+ SCGB3A-LO/+ CLDN4+）→ 终末分化（[[fetal_lung_proximal_secretory_goblet_muc5b]]、[[fetal_lung_proximal_basal_tp63_f3]]、ciliated / club）或经 late-stalk 转向 AT1/AT2 [r1]
- **时间窗分层（空间轴的「时相刻度」）**：早期 5–6 pcw → 中期 9–11 pcw → 晚期 15–22 pcw；tip 与 stalk 各自 resolvable 为 early/mid/late 三态，late-tip 自 15 pcw 起保留 SOX9 但共表达 SFTPC/SFTPA（人类特有，小鼠无）[r1]
- **双对抗性信号微域（mesenchymal niche 分区）**：远端肺泡侧 [[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]] 提供**经典 WNT2**（维持 tip 命运）+ VEGFD；近端气道侧 [[fetal_lung_airway_fibroblast_agtr2_s100a4]]（邻 ASM）提供 **WNT5A + FGF7/FGF18 + TGFβ3/BMP4**，并在物理上把上皮与 WNT2 源分隔开[r1]
- **Wnt 反馈层**：[[fetal_lung_myofibroblast_notum_wnt_inhibitor]]（M2，THBD-HI NOTUM+）为 Wnt 响应态（LEF1/NOTUM/NKD1）并分泌 Wnt 抑制因子，构成对远端 WNT2 梯度的局部刹车[r1]
- **regulatory motif（scATAC）**：TEAD(Yap) 富集于 mid-stalk；ZBTB7A 于 early-tip/stalk/airway progenitor；HNF1B 于 late-tip；NKX2.1 于 AT1/AT2[r1]

## Cross-modal Behavior

- **RNA（scRNA-seq，~71,752 cells）**：以 tip/stalk/airway progenitor 三段的 marker 组合建立伪时空与转录轨迹；预测轨迹为 mid-tip → mid-stalk → mid-airway progenitor → secretory 或 NE；late-tip → late-stalk → AT2/AT1，或 late airway progenitor → club[r1]
- **Chromatin（scATAC-seq，~100K cells / 67 clusters）**：为上述梯度的每个状态提供独立表观遗传佐证（motif 富集随轴变化）；scATAC 主要覆盖 12–18 pcw，早期（5–6 pcw）染色质层覆盖薄弱[r1]
- **Spatial（10x Visium）**：把 tip/stalk/气道/肺泡状态映射回组织切片，验证「空间序列 = 时间序列」的解剖落位；解剖取样为 5/6/9/11 pcw 整肺、15/18/20/22 pcw 近端–远端深解剖[r1]
- **原位（HCR / IF）**：对罕见与易漏谱系（ionocyte FOXI1+、tuft POU2F3+）做验证——二者在 scRNA-seq 中**缺席**，仅在 21–22 pcw 含软骨近端气道被 HCR 检出[r1]

## Specificity & Pitfalls

- **「空间反映时间」是相关性而非单向因果**：梯度由**解剖位置**与**孕周**共同决定，二者在整肺样本中高度共线；仅 15–22 pcw 的近端/远端深解剖才能真正分离「位置」与「时间」两轴，跨窗比较只检验时间[r1]
- **单基因不足以定位**：`SOX9` 在 tip 与 late-tip 均阳性（late-tip 加 `SFTPC/SFTPA`）；`PDPN`/`AGER` 由 stalk 起上调并延续至 AT1；判读须用**组合门控 + 年龄窗**，且必须先按时间窗对齐再比簇标签[r1]
- **跨物种不可搬运**：小鼠缺乏 late-tip（`SOX9+ SFTPC+`）状态，也缺乏 GHRL+ NE；按小鼠 tip/stalk 模型读人胎肺会漏掉人类特有的晚期肺泡过渡[r1]
- **模态敏感度差**：ionocyte 与 tuft cell 的 scRNA-seq 缺席属**检测灵敏度**问题，不得据此判为「人胎肺不存在」；罕见谱系须原位验证（参见 [[ionocyte_pulmonary]]、[[airway_tuft_cell]]）[r1]
- **近端气道壁层级未解析**：本图谱为整肺/粗解剖取样，不解析支气管壁（bronchial wall）内层结构，空间对照需成人气道壁图谱[r1]
- **阴性发现**：未检出 lipofibroblast；未检出体循环/肺循环 EC；T 细胞基本缺席——属该窗口与取样策略的阴性结果，不可外推为「人胎肺不存在」[r1]

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Zhang, Q., Sun, J., ... & Teichmann, S. A. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860.e25. https://doi.org/10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **关键功能验证（organoid 扰动）**：在远端 tip 类器官中**撤除经典 WNT 而保留 FGF**，可诱导出稳健的 basal、secretory 与 ciliated 分化——支持「WNT 维持 tip 命运、WNT 撤退 + FGF 启动近端气道程序」的解读[r1]。
- 与此配套的转录因子过表达（3 天，自更新培养基）：`ASCL1` → pulmonary NE 前体；`NEUROD1`/`NEUROG3` → GHRL+ NE 前体；`ΔNP63`（ΔNp63）→ basal 样；`ASCL1/NEUROD1/NEUROG3/RFX6` 均见自调控[r1]。
- 该 feature 页只描述**梯度程序本身**；各状态的 marker 与鉴别要点请查对应 `cell_identity` 页（见 `key_cells`）。