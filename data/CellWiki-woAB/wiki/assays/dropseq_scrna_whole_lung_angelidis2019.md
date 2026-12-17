---
id: dropseq_scrna_whole_lung_angelidis2019
type: assay
title: Drop-seq Whole-Lung Single-Cell RNA-seq Workflow (consensus HVG >4 mice, ICA 30 comps, tSNE+Louvain; ambient-barcode filtering)
modality: rna
aliases: [Drop-seq lung aging workflow, Angelidis Drop-seq pipeline, LungAgingAtlas Drop-seq]
---

# Drop-seq Whole-Lung Single-Cell RNA-seq Workflow (Angelidis 2019)

> 整肺悬液的 **Drop-seq** 衰老图谱工作流：细胞周期基因回归 → **共识高变基因（>4 只小鼠）** → **ICA（30 comps）** → tSNE + Louvain → 36 clusters。含 **空 bead ambient 过滤**与 **matchSCore / ImmGen / xCell 三重注释校核**[r1]。

## Detection Biases

- **Drop-seq（3′ 端、UMI）低深度**：低丰度转录本与 TF 呈高 zero-inflation；因此上游调控用 **IPA**（`|z|>2`, overlap p<0.05 量级）推断而非直接读表达[r1]。
- **整肺悬液 = 强 ambient soup**：空 bead barcode 检出 **153 个 ambient genes**（~10 UMI 尾部），`Scgb1a1` 出现在**约 100% 细胞**中 —— 见 [[ambient_scgb1a1_soup_filtering_protocol]]、[[ambient_rna_contamination]] [r1]
- **体积/脆性偏置**：AT1 等大而脆的细胞在整肺酶解中易丢失（**snRNA-seq 口径抵消**，见 [[snrna_seq]]）[r1]
- **细胞周期**：细胞周期基因被**回归**，故增殖簇不能靠周期基因单独定义；增殖簇在 young 更多（p<0.001）[r1]

## QC & Artifact Signals

- **细胞 QC 后 14,813 cells（7,672 young / 7,141 old）**，**36 clusters → 30 cell types** [r1]
- **跨鼠 silhouette = −0.074**：小鼠间分离极弱 —— 簇边界基本由年龄无关的细胞类型轴决定（**身份注释可靠、同类型内亚聚类受限**）[r1]
- **两个「单鼠簇」（single-mouse clusters）被判为批次伪影并剔除** [r1]
- **增殖簇为 composition，而非 lineage**：落到 T 细胞 / type-2 pneumocytes / 肺泡巨噬 [r1]
- **稀有细胞**：肺巨核细胞 **<1%（43 cells）** 但为**组织驻留**，需显式保留在 roster 中（见 [[megakaryocyte]]）[r1]

## Cross-modal Alignment

- **matchSCore vs Mouse Cell Atlas**：肺组织匹配好、**血液匹配弱**；以**红细胞作为刻意设置的阳性对照**验证低分不是流程失效[r1]
- **ImmGen / xCell Fisher 富集**做免疫区室注释校核[r1]
- **流式分选 bulk RNA-seq（AM + AT2，n=4/age）** 独立确认 scRNA 的 DE 基因 —— 即 mRNA 层最靠得住的验证来自**分选后 bulk**而非原位[r1]
- **蛋白层验证**（唯一拿到蛋白读出的基因）：`Epcam+` 细胞 MHC-I 流式（[[aging_mhc1_upregulation_epithelial_flow_validated]]）、`proSP-C+` AT2 的 LipidTox、`CD45−` FSC-hi/lo 的 Nile-red、`Foxj1`/`CC10` 免疫染色（[[aged_airway_ciliated_club_ratio_shift]]）[r1]
- **与蛋白质组对齐**：整体 2D annotation enrichment 显示转录组–蛋白组**强正相关**，例外见 [[collagen_iv_mrna_protein_decoupling_aging]] [r1]

## References

- [r1] Angelidis, I., Simon, L. M., Fernandez, I. E., Strunz, M., Mayr, C. H., Greiffo, F. R., ... & Schiller, H. B. (2019). An atlas of the aging lung mapped by single cell transcriptomics and deep tissue proteomics. Nature Communications, 10, 963. 10.1038/s41467-019-08831-9 | year: 2019 | if: 14.7 | weight: 11.2

## Notes

- **参数卡**：共识 HVG 需在 **>4 只小鼠**中出现；**ICA 30 components**；tSNE + **Louvain**（Seurat 默认分辨率）；上游调控 = **IPA**；去卷积 = [[bulk_deconvolution_dirichlet_mds]] [r1]
- **样本**：3-mo（n=8）vs 24-mo（n=7）C57BL/6 整肺；bulk 验证臂为 3-mo vs 22-mo（n=3）[r1]
- **下游 context**：[[angelidis2019_aging_mouse_lung_dropseq_proteomics]]；代码/数据 `theislab.github.io/LungAgingAtlas`；蛋白臂 PRIDE **PXD012307** [r1]
- **与 [[scrna_10x_3p]] 的差异**：同为 3′ UMI 液滴法，但 Drop-seq 深度更低、**无 CITE-seq 蛋白通道**，故所有蛋白层结论必须来自外部流式/IF/MS [r1]