---
id: pf_fibroblast_subtype_spatial_zoning
type: feature
feature_kind: spatial_niche
title: PF Fibroblast Spatial Zoning — Subepithelial Myofibroblast / Subpleural HAS1hi / Diffuse PLIN2+ / Pan-LUM+
aliases: [PF fibroblast spatial zoning, 肺纤维化成纤维细胞空间分区, subpleural vs subepithelial fibroblast]
modalities: [rna, spatial]
key_cells: [myofibroblast_acta2_subepithelial_pf_lung, has1_high_subpleural_fibroblast_ipf, lipofibroblast_human_lung, fibroblast]
---

# PF Fibroblast Spatial Zoning — Subepithelial / Subpleural / Diffuse

> 肺纤维化（PF）间充质区室（本队列仅 **5,232 cells**）可解析为**三个空间上互相分离的 PF 扩张状态**，共同铺在一层 **`LUM+` pan-fibroblast** 之上：① [[myofibroblast_acta2_subepithelial_pf_lung]]（**气道上皮下**、囊肿化重塑区）、② [[has1_high_subpleural_fibroblast_ipf]]（IPF 独有、**即刻胸膜下**）、③ [[lipofibroblast_human_lung]]（**弥漫间质/肺泡周**）[r1]。三者**各有独特签名**，但共享一部分失调基因[r1]。

## Composition / Mapping

- **共享底座 — `LUM+` pan-fibroblast**：PF 中扩张；作为上覆三态的公共参照层[r1]。
- **① [[myofibroblast_acta2_subepithelial_pf_lung]]（`ACTA2+` / αSMA+）**：`αSMA+ LUM+ COL1A1+`；**↑ in PF**；**空间：大肠周围的气道上皮下（subepithelial around large airways）+ 囊肿化重塑区**[r1]。
- **② [[has1_high_subpleural_fibroblast_ipf]]（novel）**：**仅来自 IPF 肺**；`HAS1-hi COL1A1+`；富集**细胞应激**、**IL4/IL13 信号**、**EMT 程序（`TWIST`、`SNAI1`）**；**空间：几乎仅限即刻胸膜下（immediate subpleural）**；PF 中自胸膜起算的**最大深度增加** → 提示**侵袭性表型**[r1]。
- **③ [[lipofibroblast_human_lung]]（PLIN2+，lipofibroblast-like）**：**↑ in PF**；**空间：弥漫间质 / 肺泡周（diffuse interstitial / perialveolar）**[r1]。
- **并存的其他间充质**：**smooth muscle cells**、**mesothelial cells**[r1]。
- **扩张方向**：纤维化中成纤维细胞**总体↑**（三态皆扩张，但空间互不重叠）[r1]。

## Cross-modal Behavior

- **RNA（10x 3′ scRNA-seq）**：三态以**各自的独特签名**分离，而非一条连续轴；共享失调基因不构成合并依据[r1]。
- **Spatial（组织学定位 + in situ）**：定位描述来自组织学分区判读（上皮下/胸膜下/弥漫）与胸膜起算深度的定量；**胸膜下深度**是把 `HAS1-hi` 与另两态分开的关键度量[r1]。
- **互作组（iTALK）中的可用性**：`HAS1-hi` 因**空间上分离（胸膜下）**被排除在互作组的成纤维–上皮轴之外；`PLIN2+` 因**对照细胞不足**被排除在差异表达富集之外 —— 见 [[pf_matrix_epithelial_integrin_axis_itgb6]] [r1]。
- **marker 特异性警告**：`VIM`/`S100A4` 在病肺中**间充质 vs 免疫区分力差**，不可作为本区分区的判据（见 [[diseased_lung_marker_specificity_caveat]]）[r1]。

## Specificity & Pitfalls

- **`ACTA2+` 不等于「所有活化成纤维细胞」**：本队列中 `ACTA2+` 肌成纤维细胞是**空间受限（气道上皮下/囊肿周）**的一个状态；与之并列的 `HAS1-hi`（胸膜下）与 `PLIN2+`（弥漫）同样在 PF 中扩张 —— 把 `ACTA2` 当作 PF 肌成纤维化的**唯一或全局**读数会漏掉后两态[r1]。
- **`HAS1-hi` 的「IPF 独有」是队列内结论**：非 IPF 的 PF 类型（cHP/NSIP/sarcoidosis）**未回收**该簇；不可读作「其他 ILD 中不存在」（受各亚型样本量限制）[r1]。
- **「侵袭性」是深度推断**：侵袭表型由「自胸膜起算的最大深度增加」**推断**，无功能/谱系示踪实验[r1]。
- **空间术语必须写全**：`subepithelial around large airways` 指**外周可及的大气道**（本队列取样限于胸膜下 ≤2 cm），不要外推为全肺中央气道[r1]。
- **对照细胞不足带来的偏倚**：`PLIN2+` 被排除于 DE 富集 → 该态的「PF 扩张」结论依赖比例统计与独立验证，不来自 DE 富集[r1]。
- **`LUM+` pan-fibroblast 是底座而非对照**：它在 PF 中同样扩张，因此不得将其当作「未激活」的对照态[r1]。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Bui, L. T., Yahn, S. L., Winters, N. I., Calvi, C. L., ... & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- **队列页**：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]；**assay**：[[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]。
- **与上皮轨迹的配对**：上皮侧的 [[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]] 终点细胞（`KRT5−/KRT17+`）**紧贴高胶原灶** —— 描述「基质–上皮共定位」时须指明**哪一态成纤维细胞**（本页的分区是必要限定）[r1]。
- **与正常肺图谱的对应风险**：[[human_lung_cell_atlas_travaglini2020]] 的正常肺基质 9 型中含 lipofibroblast/肌成纤维细胞；跨语境对应前须按 marker 而非名称对齐（`PLIN2+ APOE+` 见 [[lipofibroblast_human_lung]]）。
- 待补：三态的多重 IF 原位共染定量（`ACTA2`/`HAS1`/`PLIN2` + `COL1A1`）；胸膜下深度的空间统计（MICS/Visium）。