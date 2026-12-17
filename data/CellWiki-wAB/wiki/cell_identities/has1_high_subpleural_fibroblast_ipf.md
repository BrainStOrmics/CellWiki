---
id: has1_high_subpleural_fibroblast_ipf
type: cell_identity
granularity: cell_state
title: HAS1hi Subpleural Fibroblast (IPF-exclusive; COL1A1+; IL4/IL13 signaling, TWIST/SNAI1 EMT; deep subpleural invasion)
aliases: [HAS1-hi fibroblast, HAS1-high fibroblast, HAS1hi subpleural fibroblast, IPF HAS1-hi fibroblast, Subpleural HAS1hi fibroblast]
cl_id: null
parent: fibroblast
confused_with: [myofibroblast_acta2_subepithelial_pf_lung, lipofibroblast_human_lung, fibroblast, alveolar_fibroblast_spint2_gpc3]
core_signature:
  rna:
    pos: [HAS1, COL1A1, TWIST1, SNAI1]
    neg: [EPCAM, PTPRC, PECAM1]
---

# HAS1hi Subpleural Fibroblast (IPF-exclusive; COL1A1+)

> **IPF 专属**的成纤维细胞状态：在 Habermann 2020 的 20 例肺纤维化 + 10 例对照大队列中**仅自 IPF 肺回收**（对照肺与其它 ILD 亚型未见）[r1]。核心门控 `HAS1hi COL1A1+`，富集**细胞应激**、**IL4/IL13 信号**与 **EMT 程序（`TWIST`, `SNAI1`）**；空间上**几乎只限于紧邻胸膜下区（immediate subpleural）**，且 PF 中**自胸膜起算的最大深度增大**，提示**潜在侵袭性表型**[r1]。

## Contexts

### Homo sapiens · Lung (IPF)  <!-- 仅 IPF；本状态在对照肺与其它 ILD 亚型未回收 -->
- **RNA** (`10x Chromium 3′ scRNA-seq`, 114,396 cells / 5,232 间充质细胞, 20 PF + 10 control): +HAS1[r1], +COL1A1[r1], +TWIST1[r1], +SNAI1[r1]
- **队列归属**：间充质区室（5,232 cells）中与 `ACTA2+` 肌成纤维细胞、`PLIN2+` lipofibroblast-like、`LUM+` pan-fibroblast 并列的四个成纤维细胞亚型之一；**成纤维细胞总体在 PF 扩张**[r1]
- **独有性**：**exclusively from IPF lungs** —— 本页是「IPF 特异性」而非「PF 泛用」状态；不得把其它纤维化 ILD（cHP/NSIP/sarcoidosis）当作其来源[r1]
- **富集通路**：**cellular stress**（细胞应激）+ **IL4/IL13 signaling** + **EMT programs**（`TWIST`、`SNAI1`）[r1]
- **Spatial** (`subpleural depth quantification`): 几乎**专限于紧邻胸膜下区**；PF 中**距胸膜的最大深度（maximum depth from pleura）显著大于对照** → 判为**可能的侵袭性（invasive）表型**[r1]
- **互作组排除**：本状态被**排除在 iTALK ligand–receptor 互作组之外**（理由：**空间上与其他区室隔离**，非表达缺失）—— 见 [[pf_matrix_epithelial_integrin_axis_itgb6]] [r1]

### Homo sapiens · Lung (control, nonfibrotic)  <!-- 阴性对照语境 -->
- **RNA** (`10x 3′ scRNA-seq`): **未回收**本簇（对照组无对应群体）；因此本状态在该数据集中**无法做对照差异表达富集**（与 `PLIN2+`、`KRT5−/KRT17+` 同类的「对照侧细胞数不足」问题）[r1]

## Distinguishing

- **vs [[myofibroblast_acta2_subepithelial_pf_lung]]**: 后者 `ACTA2+ αSMA+ LUM+ COL1A1+`、**subepithelial / 大气道旁 + 囊性重塑区**；本页 `HAS1hi`、**紧邻胸膜下**。二者**空间分区互斥**（subepithelial vs subpleural），是 PF 基质异质性的两条主轴 —— 见 [[pf_fibroblast_subtype_spatial_zoning]] [r1]。
- **vs [[lipofibroblast_human_lung]]**: 后者 `PLIN2+ APOE+`、**弥散（diffuse）间质/肺泡周**分布；本页为**胸膜下局灶**+ `HAS1hi`[r1]。
- **vs [[fibroblast]]（`LUM+` pan-fibroblast）**: pan-fibroblast 是共享的基质身份内核（`LUM+`、`COL1A1+`）；本页在其之上叠加 `HAS1hi` + EMT/应激程序，属 `cell_state` 而非独立谱系[r1]。
- **vs [[alveolar_fibroblast_spint2_gpc3]]**: 后者 `SPINT2+ FGFR4+ GPC3+`，**正常肺泡实质**型；本页以 `HAS1` 高表达 + IPF 限制 + 胸膜下定位判别，两者不可互套[r1]。
- **`HAS1` 的读法**：`HAS1`（hyaluronan synthase 1）在此作为**簇判别基因（cluster-defining）**使用，本文未在蛋白/透明质酸（HA）沉积层面验证本簇的 HA 合成活性 —— 不得把 `HAS1hi` 直接写成「HA 高合成细胞」[r1]。

## Annotation Pitfalls

- **「IPF-exclusive」的样本语境**：本页的「exclusive」限定于**本队列的 20 例 PF / 10 例对照**、且采样限于**胸膜下 2 cm 内**的外植肺组织；且为**终末期 explant 疾病**。因此**不是因为离胸膜更深处有、而是本队列没采到**的可能性不能被排除 —— 措辞一律「在本队列中仅自 IPF 回收」[r1]。
- **对照侧细胞数不足 → DE 排除**：与 [[lipofibroblast_human_lung]]、`KRT5−/KRT17+` 上皮同源的问题：对照中缺该簇 → 无法进入差异表达富集/互作组分析。**未进入 iTALK ≠ 不参与信号**，只表示**未纳入计算**[r1]。
- **深度指标 ≠ 侵袭性证明**：「距胸膜最大深度增大」是**空间统计量**，作者以「possible invasive phenotype」措辞；无谱系示踪、无体外侵袭实验 —— 不得写成已证明的侵袭机制[r1]。
- **EMT 程序的是转录层读出**：`TWIST`/`SNAI1` 富集为**通路富集（TFBS/程序评分）**，本页仍为 `EPCAM−` 间充质（`COL1A1+`），不是上皮–间充质混合簇；不得据此把本簇读作上皮来源[r1]。
- **`HAS1` 的核对**：`HAS1` 在成纤维细胞中并非本簇专有（其他基质类型亦可低表达）——「**hi**」的门控语义（高表达阈值）必须保留，不可简化为 `HAS1+`[r1]。
- **`cl_id: null`**：本文未给本簇可用的 Cell Ontology 映射；`parent: fibroblast`（`CL:0000057`）仅作谱系归属[r1]。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Alcorn, L. T., Yang, Y., Shih, A. R., Miller, R., ... & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- **主图谱 context**：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]（PF 外周肺 scRNA-seq 队列；GEO GSE135893；20 PF + 10 control）。
- **空间分区框架**：本页是 [[pf_fibroblast_subtype_spatial_zoning]] 的三个 PF 扩张成纤维状态之一（**胸膜下 HAS1hi** vs **上皮下 ACTA2+ 肌成纤维** vs **弥散 PLIN2+**），三者共同覆盖在 `LUM+` pan-fibroblast 之上[r1]。
- **在 iTALK 互作组中的缺席**：见 [[pf_matrix_epithelial_integrin_axis_itgb6]] —— 该轴的成纤维侧主伙伴是 [[myofibroblast_acta2_subepithelial_pf_lung]]，本页因空间隔离被排除[r1]。
- **assay 语境**：[[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]（外周肺 explant 解离 + 10x 3′ + SCTransform）。
- **待补**：`HAS1` 的蛋白层（IHC/IF）与 HA（透明质酸）沉积共标；胸膜下深度的定量阈值与统计；外部队列（GSE122960 / GSE128033）中的可回收性（本文以 Seurat Transfer Anchors 验证的是关键新状态，本簇的跨队列重现性需单独核对）[r1]。