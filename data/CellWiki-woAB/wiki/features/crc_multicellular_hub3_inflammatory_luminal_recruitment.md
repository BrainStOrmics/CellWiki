---
id: crc_multicellular_hub3_inflammatory_luminal_recruitment
type: feature
feature_kind: spatial_niche
title: Hub 3 — Inflammatory Myeloid/Neutrophil Recruitment Hub at the Malignant–Luminal Interface (CXCL1/2/3/5/6/8 – CXCR1/2; shared MMRd & MMRp)
aliases: [CRC Hub 3, Hub3, hub 3 inflammatory recruitment hub, CRC neutrophil recruitment hub, malignant-luminal interface hub, CXCL1-CXCR2 hub]
modalities: [rna, spatial, protein]
key_cells: [crc_caf_mmp3_cxcl8_icaf_luminal_vessel, crc_il17_t_cell_mmrp_enriched, crc_caf_grem1_rspo3_niche_redistribution]
---

# Hub 3 — Inflammatory Myeloid/Neutrophil Recruitment Hub (Malignant–Luminal Interface)

> CRC 中**跨 MMRd 与 MMRp 共享**的多细胞枢纽：**炎症性恶性程序 + 单核细胞程序**与**中性粒细胞程序**跨患者共变，并附加 **Treg** 与 **`IL17⁺` T 细胞**程序；空间上落在**恶性—腔面界面**，尤以**坏死富集位点**为甚（7/8 标本）。趋化轴为 **CXCL1/2/3/5/6/8 → CXCR1/2**。被解读为**创伤愈合/肉芽组织样（wound-healing / granulation-tissue-like）**程序[r1]。

## Composition / Mapping

- **枢纽成员（程序级）**：炎症性**恶性**程序 + **单核细胞**程序 + **中性粒细胞**程序，跨患者共变；另加 **Treg** 程序与 **`IL17⁺` T 细胞**程序（后者是 MMRp 侧富集簇，见 [[crc_il17_t_cell_mmrp_enriched]]）[r1]。
- **基质成员的挂接方式（推断性）**：**pS13**（`GREM1⁺`/`MMP3⁺` CAF，见 [[crc_caf_mmp3_cxcl8_icaf_luminal_vessel]]）**未进入共变统计**（基质细胞被排除在 co-variation 分析之外），而是按**共享基因 + TF 预测（`NF-κB`、`CEBPB`）**挂接到枢纽上 —— 属**推断性成员**，不是共变统计的直接读数[r1]。
- **趋化轴**：**`CXCL1`/`CXCL2`/`CXCL3`/`CXCL5`/`CXCL6`/`CXCL8`** 从**恶性细胞、`GREM1⁺`/`MMP3⁺` CAF、单核细胞、中性粒细胞**协同产出，吸引 **`CXCR1⁺`/`CXCR2⁺` 中性粒细胞**[r1]。
- **恶性侧程序**：中性粒/免疫吸引趋化因子程序 **pEpi06**（`CXCL1`/`CXCL2`/`CXCL3`/`CCL20`，MMRd 中 1.6× 更高，两状态均高于正常）→ [[malignant_epi06_cxcl1_cxcl2_cxcl3_ccl20_chemokine_program]][r1]。
- **髓系侧程序**：**pM10**（`CCL2`/`CCL7`，髓系招募）、**pM20**（单核/中性粒吸引趋化因子，MMRd-higher）、**pM02**（`MMP12`/`MMP9` 炎症放大）、**pM16**（alarmins `S100A8/9/12`，MMRd-higher）[r1]。
- **负向/调节伙伴**：**Treg** 程序与 **`IL17⁺`** 程序同处该枢纽 —— 炎症招募与免疫抑制/IL-17 轴在此**共变而非互斥**[r1]。

## Cross-modal Behavior

- **In vivo 定位（imaging, 9 标本 / 8 例腔面染色）**：**中性粒细胞 + `IL1B⁺`/`CXCL1⁺` 细胞**聚集于**恶性—腔面界面**，**特别是坏死富集位点**（**7/8 标本**）；luminal surface 见**扩张血管**[r1]。
- **`CXCL1` 的非髓系/非上皮来源**：强 `CXCL1` 信号出现在**非髓系非上皮**细胞上，作者**预测为 `MMP3⁺` CAF**（与 pS13 一致）[r1]。
- **体外扰动（因果验证）**：**IL1B** 刺激 CRC 来源成纤维细胞 与 CRC 恶性细胞系 **SNU-407（MMRd）** → **上调上述趋化因子** ⇒ 「IL1B → CXCL1/2/3/5/6/8」诱导回路在体外成立[r1]。
- **基质-上皮一致方向**：`MMP3`/`COL1A1` 在腔面边缘由 IF/ISH 确认，**MMRd 与 MMRp 两侧均见**[r1]。
- **复现性**：枢纽在 **MMRd 与 MMRp 中共享**（不是某侧独有），并在 **Lee et al. 2020** 外部 scRNA-seq 数据中**复现**[r1]。
- **程序层面的状态差**：pS13 活性在 **MMRd 更高**；但**枢纽本身的成员结构跨 MMR 状态共享** —— 「活性强度」与「成员拓扑」是两条不同口径的陈述[r1]。

## Specificity & Pitfalls

- **不是 TLS，也不是 Hub 6**：本枢纽位于**腔面/恶性—腔面界面**（坏死富集），而 **Hub 6** 位于**瘤体中央、围绕 CXCL13⁺ T 细胞**，与 TLS 拓扑分离 → [[crc_multicellular_hub6_ifng_cxcr3_positive_feedback]]。
- **`CXCL1⁺` 不能判为髓系**：`CXCL1` 的高信号主要见于**预测的 `MMP3⁺` CAF** 与恶性细胞；`CXCL1` 单基因阳性不是中性粒细胞/髓系的门控[r1]。
- **基质成员是事后挂接**：`pS13` 进入枢纽的路径是**共享基因/TF 预测**（`NF-κB`、`CEBPB`），**不是**跨患者共变相关；引用「Hub 3 含 pS13」必须标注这一证据层差异[r1]。
- **`IL17⁺` T 细胞是 MMRp 富集簇**：其在枢纽中的成员地位属**程序共变**层结论，与「簇在 MMRp 更丰」是两条独立陈述，不可互替（见 [[crc_il17_t_cell_mmrp_enriched]]）[r1]。
- **体外 IL1B 刺激 ≠ 体内触发因子已定**：作者把触发解释为**腔面损伤**（微生物配体、死细胞信号），并提出小鼠先例的「IL-1 诱导 `GREM1⁺` 间质中 `RSPO3`」可能联系（→ [[crc_caf_grem1_rspo3_niche_redistribution]]），但**体内因果未验证**[r1]。
- **坏死界面的取样缺口**：scRNA-seq **未穿行侵袭前沿**，腔面坏死界面信息主要来自 imaging；不得用 scRNA 的缺失判「该处无枢纽」[r1]。
- **`CCL20` 的共出现**：`CCL20` 出现在 pEpi06 中但**其受体（CCR6）侧证据未在本枢纽内单独建立**，不要把 pEpi06 整体读作单一 CXCR1/2 轴[r1]。
- **「wound-healing-like」是解释性类比**，不是已验证的机制分类；引用时须标注为作者解读[r1]。

## References

- [r1] Pelka, K., Hofree, M., Chen, J. H., Sarkizova, S., Pirl, J. D., Jorgji, V., Bejnood, A., Dionne, D., Ge, W. H., Xu, K., Chao, S. X., Zollinger, D. R., Lieb, D. J., Reeves, J. W., Fuhrman, C. A., Hoang, M. L., Delorey, T., Nguyen, L. T., Waldman, J., Klapholz, M., Wakiro, I., Cohen, O., Albers, J., Smillie, C. S., Cuoco, M. S., Wu, J., Su, M.-J., Yeung, J., Vijaykumar, B., Slyper, M., ... & Regev, A. (2021). Spatially organized multicellular immune hubs in human colorectal cancer. Cell, 184(18), 4734-4752. 10.1016/j.cell.2021.08.003 | year: 2021 | if: 45.5 | weight: 43

## Notes

- 语境页：[[pelka2021_crc_spatial_immune_hubs_atlas]]。
- 成员实体页：[[crc_caf_mmp3_cxcl8_icaf_luminal_vessel]]（pS13）、[[crc_il17_t_cell_mmrp_enriched]]、[[crc_caf_grem1_rspo3_niche_redistribution]]（`GREM1⁺` 间质，提及的 IL-1→RSPO3 小鼠先例）；恶性侧 [[malignant_epi06_cxcl1_cxcl2_cxcl3_ccl20_chemokine_program]]。
- **共享 vs 专属**：Hub 3 是**跨 MMRd/MMRp 共享**枢纽；MMRd 专属的是 [[crc_multicellular_hub6_ifng_cxcr3_positive_feedback]]。
- **证据层清单**：① 跨患者程序共变（上皮/免疫，非基质）；② imaging 定位（9 标本，8 例腔面染色）；③ 体外 IL1B 刺激（成纤维细胞 + SNU-407）；④ 外部 Lee 2020 复现。
- **`pS13` 定义**：`MMP2`/`MMP3`/`CXCL8`/`CXCL1`，iCAF-like（cS28/cS29），在 MMRd 中活性更高，围绕**腔面扩张血管**富集[r1]。