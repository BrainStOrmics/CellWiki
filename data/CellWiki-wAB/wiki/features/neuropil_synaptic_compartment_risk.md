---
id: neuropil_synaptic_compartment_risk
type: feature
feature_kind: spatial_niche
title: Neuropil Synaptic Compartment Risk Enrichment (near-synapse-terminal transcripts; absent from nuclear atlases)
aliases: [Neuropil synaptic risk, Synaptic-terminal compartment of psychiatric risk, Neuropil sampling gap, Synapse compartment risk enrichment]
modalities: [spatial, rna]
key_cells: [dlpfc_laminar_excitatory_layer_gradient]
---

# Neuropil Synaptic Compartment Risk Enrichment

> 一个**采样缺口**的论证：Visium 定义的**神经纤维网（neuropil）spot**（占 spot **9.7%**，全片均值 3.3 细胞/spot）**富集突触末梢偏好基因**；结合临床基因集的层向富集（L2/L5 的 SCZD 与 ASD 风险），可推出**基于细胞核的数据集系统性欠采样了突触相关精神疾病风险基因实际运作的亚细胞区室**。本页只记录这一“区室 × 风险”的证据结构，不引入新的一手统计[r1]。

## Composition / Mapping

- **被欠采样的区室**：9.7% 的 spot 无细胞体，突触末梢偏好基因评分在其中有显著富集（ρ=0.38, p=1.9×10⁻³⁰），详见 [[visium_neuropil_spot_synaptic_enrichment]][r1]
- **风险基因的层向落点**：SFARI ASD 风险基因 L2（OR=2.74, p=6.0×10⁻²¹）/ L5（OR=2.1）/ L6（OR=2.7）；de novo ASD L2/L5；ASD-dominant-trait L5（OR=4.9）；NDD L2（OR=4.5）；SCZD 遗传力与风险 L2/L5 —— 详见 [[asd_sczd_gene_set_laminar_enrichment]][r1]
- **区室-层耦合**：**L1 是全片 neuropil spot 与线粒体信号最富集的层**（33.4% 零细胞 spot、21.7% 单细胞 spot）；**WM 最致密**（3.9% 零细胞 spot）[r1]
- **核图谱的盲区**：snRNA-seq 制备丢弃胞浆与突起，**突触末梢转录本结构性地不在核内**；而 Visium 83.3% exon 比对（成熟胞浆 mRNA 富集）恰好捕获这一侧，见 [[nuclear_vs_cellular_read_composition]][r1]

## Cross-modal Behavior

- **Spatial（[[visium_spatial]]）**: 唯一能给出 neuropil 区室定量信号的模态（捕获式 barcoding，无脂褐素自发荧光干扰）[r1]。
- **RNA（snRNA-seq 全库）**: 本库多数人脑图谱为**核图谱**（Hodge MTG、Mathys BA10、Velmeshev ASD、本队列自产 DLPFC snRNA 5,231 nuclei）；这些数据集的**层注册**可完成，但**neuropil 成分不可见** —— 注册时被系统丢弃，见 [[snrna_spatial_registration_enrichment_model]][r1]。
- **遗传学（GWAS / de novo）**: 风险基因集是**独立证据轴**（不来自本 cohort 的病例样本）；本页的推论依赖“层向富集 × neuropil 富集”的**交集**，而非同一批 spot 的联合检验[r1]。
- **死后 DEG 的反向**：SCZD 死后 DEG 在 L1–L3 升高、L4–L6 与 WM 降低；ASD 死后 DEG 在 WM（p=1.9×10⁻²⁹）与 L1（p=4.5×10⁻⁶¹）升高、L3–L6 降低 —— **方向与风险基因层富集相反**，这与“L1/WM 是 cell-body 稀疏的区室”一同提示组成效应须一并考虑[r1]。

## Specificity & Pitfalls

- **这是推论而非直接证据**：本页的核心命题（“核数据集欠采样突触风险所在区室”）是把**neuropil 富集**与**风险基因层富集**两条统计并置得到的**结构性论证**，未做“同一批 spot 内风险基因 vs neuropil 评分”的联合检验[r1]。
- **相关 ≠ 定位**：ρ=0.38 是 neuropil spot 与突触末梢基因评分的相关；不能推断某个具体风险基因（如 `SYNGAP1`、`GRIN2B`、`SCN2A`）在突触末梢**转录本层面**可检出 —— 树突/轴突 mRNA 的定位证据需要独立方法（原位定位、突起分级）。
- **L1 的两重富集不宜混读**：L1 同时是 neuropil 最富与**线粒体信号最富**的层；高 MT% 在这里不是“细胞受损”的证据[r1]。
- **不要把核图谱的阴性当否证**：net 结论是**采样范围**（compartment coverage）问题，不是核图谱的 marker 错误；禁止用核图谱“未检出”去反驳 neuropil 富集[r1]。
- **区室混杂污染风险**：Visium spot 同样捕获混入的血细胞（`HBB`）与免疫球蛋白（`IGKC`）等非层向 SVG，见 [[spatially_variable_genes_and_layer_clustering_benchmark]]；neuropil 富集需与这类混杂区分。
- **仅 neurotypical 供体 + 仅 BA46**：本 cohort 无疾病样本，也仅覆盖 DLPFC；跨脑区突触区室的普适性未验证[r1]。
- **spot 混合体天花板**：55 µm 均值 3.3 细胞/spot（15.0% 单细胞 spot），见 [[spatial_spot_mixture_caveat]]；区室级结论不可降级为细胞类型级结论。

## References

- [r1] Maynard, K. R., Collado-Torres, L., Weber, L. M., Uytingco, C., Barry, B. K., Williams, S. R., ... & Jaffe, A. E. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. Nature Neuroscience, 24(3), 425-436. 10.1038/s41593-020-00787-0 | year: 2021 | if: 21.2 | weight: 18.7

## Notes

- **所属上下文**：[[maynard2021_dlpfc_visium_spatial_libd]]；**证据来源**：[[visium_neuropil_spot_synaptic_enrichment]]、[[asd_sczd_gene_set_laminar_enrichment]]、[[nuclear_vs_cellular_read_composition]]。
- **实践含义**：设计精神疾病队列时，若目标是突触相关风险，需要**保留胞浆/突起转录本**的模态（捕获式空间或细胞体+突起）与核图谱并用，而不是只扩样本量。
- **待补**：树突/轴突 mRNA 定位（如 `SYNGAP1`/`GRIN2B` 的原位突起定位）与“风险基因 × neuropil 评分”的 spot 级联合富集检验尚未建立。