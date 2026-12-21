---
id: habermann2020_pulmonary_fibrosis_scrna_peripheral_lung
type: context
title: Pulmonary Fibrosis Peripheral Lung scRNA-seq Cohort (Habermann 2020)
species: Homo sapiens
tissue: Lung
uberon_id: UBERON:0002048
aliases: [Habermann 2020 PF lung, PF peripheral lung scRNA-seq, GSE135893, Banovich lab PF atlas]
conditions: [normal, pulmonary_fibrosis, IPF, cHP, NSIP, sarcoidosis, unclassifiable_ILD]
---

# Pulmonary Fibrosis Peripheral Lung scRNA-seq Cohort (Habermann 2020)

> **终末期肺纤维化（PF）外周肺**的单细胞图谱队列：10x Chromium 3′ scRNA-seq，**114,396 cells / 31 cell types & states**，来自 **20 例 PF 肺**（IPF n=12、chronic HP n=3、NSIP n=2、sarcoidosis n=2、unclassifiable ILD n=1）与 **10 例非纤维化对照肺**（被拒供者肺；**8/10 有吸烟史**）[r1]。取材限制为**胸膜下 2 cm 以内**的外周肺组织块，故本队列是**subpleural 取样口径**，不是全肺图谱 [r1]。
>
> 上皮区室分辨率最高（37,325 `EPCAM+` cells → 12 类型/状态），间充质区室很小（**5,232 cells**）[r1]。

## Spatial Compartments

- **Peripheral alveolar parenchyma（肺泡实质，<2 cm pleura）**: [[at1_cell_ager_cav1_human_lung]]、[[at2_quiescent_wif1_hhip]]、[[transitional_at2_ager_cav1_krt8_fibrotic]]、[[lipofibroblast_human_lung]]（弥漫间质/肺泡周）[r1]
- **Subpleural / immediate subpleural zone（胸膜下浅层）**: [[has1_high_subpleural_fibroblast_ipf]]（**几乎仅限即刻胸膜下**）[r1]
- **Subepithelial / airway-adjacent & cystic niche（气道上皮下、囊肿化重塑区）**: [[myofibroblast_acta2_subepithelial_pf_lung]] [r1]
- **High-collagen foci（高胶原灶）**: [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]] **紧贴高胶原灶表层分布**，并与 `SFTPC+`、`SCGB3A2+` 上皮细胞相邻（PF 中有、对照中无）[r1]
- **Airway / secretory compartment（气道上皮区室）**: [[scgb3a2_secretory_cell]]、[[muc5b_secretory_cell_airway]]、classical club（`SCGB1A1+ SCGB3A2+`）、`SFTPC−`-bearing 远端气道上皮 [r1]

## Cell Roster

### normal （对照肺，10 例被拒供者）
- **Epithelial**: [[at1_cell_ager_cav1_human_lung]]、[[at2_quiescent_wif1_hhip]]、basal（`KRT5+ TP63+`）、ciliated、[[scgb3a2_secretory_cell]]、[[muc5b_secretory_cell_airway]]、classical club（`SCGB1A1+ SCGB3A2+`）、[[transitional_at2_ager_cav1_krt8_fibrotic]]（存在但稀少）[r1]
- **Mesenchymal（5,232 cells 全体，跨组）**: [[lipofibroblast_human_lung]]、pan-fibroblast（`LUM+`）、smooth muscle cell、mesothelial cell [r1]
- **注意**: [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]] 与 [[has1_high_subpleural_fibroblast_ipf]] 在对照肺中**基本不可回收**（后者为 IPF 独有）[r1]

### pulmonary_fibrosis （IPF n=12 / cHP n=3 / NSIP n=2 / sarcoidosis n=2 / unclassifiable n=1）
- **PF-expanded / emergent**: [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]（PF 近乎独有，NSIP 中罕见；**跨所有组织病理学表型**均可检出）、[[scgb3a2_secretory_cell]]（比例↑）、[[muc5b_secretory_cell_airway]]（`MUC5B+` 细胞↑，scRNA-seq + ISH 双证）、basal（`KRT5+ TP63+` 比例显著↑）、proliferating epithelial cluster [r1]
- **PF-expanded stromal**: [[has1_high_subpleural_fibroblast_ipf]]（**仅来自 IPF 肺**）、[[myofibroblast_acta2_subepithelial_pf_lung]]、[[lipofibroblast_human_lung]]（PLIN2+ 状态↑）、`LUM+` pan-fibroblast↑ [r1]
- **PF-reduced / remodeled**: [[at1_cell_ager_cav1_human_lung]] 比例显著↓；AT2（`SFTPC+ NKX2-1+`）经 ISH 定量**减少**；重塑/囊肿化上皮呈**斑片状的近乎单一分泌表型区域**（patchy、单分泌表型区域）[r1]
- **Intermediate state**: [[transitional_at2_ager_cav1_krt8_fibrotic]]（`SFTPC+/AGER+`，ISH 在对照与 PF 中均可确认）[r1]

### early_disease （无症状家族性 IPF 亲属，轻度 CT 改变）
- **信号**: [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]] 在该**尚无症状**的家族性 IPF 亲属肺中即可检出 → 判为**早期疾病标志**，而非终末期附带现象 [r1]

## Annotation Pitfalls

- **病肺中的标记特异性陷阱**：`HOPX`（常被称作 AT1 marker）在**病肺**特异性差；`VIM` 与 `S100A4` 在**间充质 vs 免疫**之间区分力差 —— 会同时污染**基于组织学的共定位判读**与**基于 marker 的注释**，详见 [[diseased_lung_marker_specificity_caveat]] [r1]
- **取样口径**：仅**胸膜下 ≤2 cm** 组织块，**不含近端大气道/中央肺**；因此本队列的「气道相关」结构（如 [[myofibroblast_acta2_subepithelial_pf_lung]] 的 large-airway 定位）来自外周可及的气道结构，不能外推为全肺气道比例 [r1]
- **对照组并不「干净」**：10 例对照中 **8/10 有吸烟史**（被拒供者肺），吸烟相关转录程序可能压缩 PF vs control 的差异检出 [r1]
- **终末期偏置**：PF 侧全部为**移植/终末期 explant 肺**，不能代表早期/可逆阶段（除上述 1 例无症状亲属外）[r1]
- **簇比例 ≠ 组织丰度**：解离后单细胞悬液组成受酶解与细胞脆弱性影响；重要丰度结论（AT2↓、MUC5B+↑、SCGB3A2+ `SFTPC` 共表达 5.4%→13.7%）均由 **in situ hybridization** 正交确认 [r1]
- **对照细胞不足导致的下游排除**：[[lipofibroblast_human_lung]] 与 [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]] 因**对照侧细胞数不足**被排除在差异表达富集分析之外（见 [[pf_matrix_epithelial_integrin_axis_itgb6]]）[r1]

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Bui, L. T., Yahn, S. L., Winters, N. I., Calvi, C. L., ... & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- **数据与代码**：GEO **GSE135893**；分析代码 `github.com/tgen/banovichlab`[r1]。
- **流程**：见 [[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]（外周肺 explant 解离 + 10x 3′ + SCTransform）[r1]。
- **外部验证**：Seurat **Transfer Anchors** 将本图谱标签投射到 **GSE122960（Reyfman）** 与 **GSE128033（Morse）**，可**回收本队列的新状态**（含 KRT5−/KRT17+ 与 transitional AT2）[r1]。
- **下游 feature 页**：[[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]]（AT2/SCGB3A2+ → transitional AT2 → KRT5−/KRT17+）、[[pf_fibroblast_subtype_spatial_zoning]]（三类 PF 扩张成纤维细胞的空间分区）、[[pf_matrix_epithelial_integrin_axis_itgb6]]（iTALK 基质–整合素轴）、[[diseased_lung_marker_specificity_caveat]] [r1]。
- **与本库既有肺图谱的分工**：[[human_lung_cell_atlas_travaglini2020]] 为**正常全肺**（近端→远端三区带）基线；本页为**病肺、胸膜下**口径的疾病队列，两者比例与簇名**不可直接对齐**。
- **待补**：本队列不提供近端大气道与中央肺；免疫区室未在本批建页；`has1_high` 与 `KRT5−/KRT17+` 的蛋白层（IHC/mIF）原位定量待补。