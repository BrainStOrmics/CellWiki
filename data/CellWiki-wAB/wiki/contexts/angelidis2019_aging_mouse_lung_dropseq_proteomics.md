---
id: angelidis2019_aging_mouse_lung_dropseq_proteomics
type: context
title: Aging Mouse Lung Atlas — Drop-seq scRNA-seq + Bulk RNA-seq + Deep Shotgun Proteomics + QDSP Solubility Profiling (Angelidis 2019; 3-mo vs 24-mo, 14,813 cells, 30 cell types)
species: Mus musculus
tissue: Lung
uberon_id: UBERON:0002048
aliases: [LungAgingAtlas, Angelidis 2019 aging lung, Mouse Aging Lung Atlas, theislab LungAgingAtlas]
conditions: [young 3-mo, aged 24-mo, bulk validation 22-mo]
---

# Aging Mouse Lung Atlas (Angelidis 2019)

> 小鼠肺**衰老**的**双模态**图谱：3-mo（n=8）vs 24-mo（n=7）C57BL/6 全肺 Drop-seq，**14,813 cells / 36 clusters / 30 cell types**，并配两条正交验证臂 —— **bulk RNA-seq 去卷积**与**深度 shotgun 蛋白质组（含 QDSP 溶解度分级）**。全库中**「衰老转录噪声」计量方法的原始出处**[r1]。

## Spatial Compartments

- **Alveolar parenchyma**: [[at2_aged_high_cholesterol_lipid_loaded]]（衰老 AT2 态）、AT1、[[alveolar_macrophage_aged_gpnmb_spp1]]（衰老 AM 态）、肺泡毛细血管内皮 [r1]
- **Airway epithelium（proximodistal 轴）**: [[airway_ciliated_cell_cdhr3_foxj1]]、[[airway_club_cell]]、goblet —— 衰老时**纤毛:club 比值上升**（见 [[aged_airway_ciliated_club_ratio_shift]]）[r1]
- **Interstitial / perivascular mesenchyme**: 间质成纤维细胞（`Col14a1+ Dcn+`）、[[lipofibroblast_human_lung]] 的小鼠同源群（**`Col14a1`-low**）、毛细血管内皮、间皮、平滑肌 —— `Il1b` 签名**仅**在这三类中上升（见 [[lung_inflammaging_il6_il1b_tnf_ifng_axis]]）[r1]
- **Basement membrane（气道上皮下 / 血管周）**: IV 型胶原蛋白在**老年肺气道与血管周围蛋白层升高**而 mRNA 下降（见 [[collagen_iv_mrna_protein_decoupling_aging]]）[r1]
- **Pleural mesothelium**: Fraser 综合征复合物（`Fras1`/`Frem1`/`Frem2`）在成年肺**仅限间皮**，衰老时丰度降、溶解度增（见 [[aged_lung_matrisome_remodeling_32_proteins]]）[r1]

## Cell Roster

### 3-mo（young 基线，7,672 cells）
- **Epithelial**: [[at2_quiescent_wif1_hhip]]（AT2 主群）、AT1、[[airway_club_cell]]、[[airway_ciliated_cell_cdhr3_foxj1]]、goblet、[[ionocyte_pulmonary]]、基底细胞 [r1]
- **Endothelial / Stromal**: 肺泡毛细血管内皮、动脉/静脉/淋巴内皮、间质成纤维细胞、[[lipofibroblast_human_lung]]、间皮细胞、平滑肌细胞、周细胞 [r1]
- **Immune**: [[alveolar_macrophage_cd69_resident]]、[[nonclassical_monocyte_cx3cr1_homing]]（`Ly6c2−`）、经典单核（`Ly6c2+`）、树突细胞、中性粒/嗜酸粒、T（CD4/CD8）、B、NK [r1]
- **Rare**: [[megakaryocyte]]（**<1%，43 cells**，但为**组织驻留**；一个被低估的肺巨核生态位）[r1]

### 24-mo（aged，7,141 cells）
- **Aged substates（年龄获得态）**: [[at2_aged_high_cholesterol_lipid_loaded]]（121 DE genes）、[[alveolar_macrophage_aged_gpnmb_spp1]]（125 DE genes）[r1]
- **Expanded**: CD4+/CD8+ T cells、嗜酸性粒细胞、经典单核细胞（`Ly6c2+`）比例上升；**纤毛细胞相对 club 扩张** [r1]
- **Shifted programs**: 泛炎性衰老签名（`Il6`/`Il1b`/`Tnf`/`Ifng`↑、MHC-I↑、Ig genes↑、`Pparg`/`Il10`↓、线粒体 OXPHOS↓）见 [[lung_inflammaging_il6_il1b_tnf_ifng_axis]]；`Stat1` 靶基因**仅在经典单核（`Ly6c2+`）**上升，非经典（`Ly6c2−`）不升 [r1]
- **Increased transcriptional noise**: 多数细胞类型（Wilcoxon adj p<0.05；2 型肺泡上皮为范例）见 [[aging_transcriptional_noise_increase]] [r1]

### 增殖性群体（compositional，非独立谱系）
- 一个增殖簇在 **young 中更常见（p<0.001）**，并落到 T 细胞、type-2 pneumocytes 与肺泡巨噬上 —— 读作**年轻肺的更新（turnover）**而非独立 lineage（细胞周期基因已回归）[r1]

## Annotation Pitfalls

- **Ambient soup 已量化并过滤**：空 bead barcode 检出 **153 个 ambient genes**（~10 UMI 尾部）；`Scgb1a1` 在**约 100% 细胞**中检出，为典型 soup 转录本；过滤后 **112 个基因保留**进入差异检验 —— 见 [[ambient_scgb1a1_soup_filtering_protocol]]、[[ambient_rna_contamination]] [r1]
- **两个「单鼠簇」被作为批次伪影剔除**；跨鼠 silhouette 仅 **−0.074**，说明**簇结构主要由年龄无关的细胞类型轴决定** —— 对身份注释是好事，但**限制同类型内亚聚类**[r1]
- **组成变化是 bulk 差异表达的混杂因子（作者自陈）**：isoMDS 可把 3-mo vs 22-mo 分开（**p<0.005**），故 bulk age-DE 不得直接读作细胞内在变化 —— 见 [[bulk_deconvolution_dirichlet_mds]] [r1]
- **RNA–蛋白不一致是真实且特异的**：整体 2D annotation enrichment 呈强正相关，但 [[collagen_iv_mrna_protein_decoupling_aging]] 是明确的例外（mRNA↓ / 蛋白↑）[r1]
- **蛋白层验证覆盖有限**：121–125 个 DE 基因中只有少数拿到蛋白层验证（`Epcam+` MHC-I 流式、`proSP-C+` LipidTox、`CD45−` Nile-red、`Foxj1`/`CC10` 免疫染色）[r1]
- **跨物种坑点**：本 context 为**小鼠**；AT2/AM 的人–鼠同源命名与 marker 差异见 [[human_lung_types_mouse_evolution_divergence]]、[[human_lung_cell_atlas_travaglini2020]] [r1]

## References

- [r1] Angelidis, I., Simon, L. M., Fernandez, I. E., Strunz, M., Mayr, C. H., Greiffo, F. R., ... & Schiller, H. B. (2019). An atlas of the aging lung mapped by single cell transcriptomics and deep tissue proteomics. Nature Communications, 10, 963. 10.1038/s41467-019-08831-9 | year: 2019 | if: 14.7 | weight: 11.2

## Notes

- **规模**：Drop-seq 14,813 cells（7,672 young / 7,141 old）、36 clusters → **30 cell types**；bulk 验证臂 3-mo vs 22-mo（n=3），另有流式分选 **AM + AT2 bulk RNA-seq（n=4/age）** 确认 scRNA DE 基因 [r1]
- **蛋白臂**：Q-Exactive shotgun MS，MaxQuant 1.4.3.20，**5,212–5,138 proteins**，**213 regulated（FDR<10%）**，其中 **32 matrisome proteins** 改变 —— PRIDE **PXD012307**；溶解度臂为 [[qdsp_detergent_solubility_proteomics]]（74 个溶解度改变蛋白，8 个 ECM）[r1]
- **单细胞工作流**：见 [[dropseq_scrna_whole_lung_angelidis2019]]（共识 HVG >4 mice、ICA 30 comps、tSNE+Louvain、IPA 上游调控 `|z|>2`、matchSCore vs Mouse Cell Atlas）[r1]
- **代码/数据**：`theislab.github.io/LungAgingAtlas` [r1]
- **本页派生 feature 索引**：[[aging_transcriptional_noise_increase]]、[[lung_inflammaging_il6_il1b_tnf_ifng_axis]]、[[aged_at2_metabolic_remodeling_cholesterol_srebp_insig1]]、[[aging_mhc1_upregulation_epithelial_flow_validated]]、[[aged_alveolar_macrophage_gpnmb_spp1_ear_loss]]、[[at2_lipofibroblast_cholesterol_coaging_axis]]、[[collagen_iv_mrna_protein_decoupling_aging]]、[[aged_lung_matrisome_remodeling_32_proteins]]、[[aged_airway_ciliated_club_ratio_shift]] [r1]
- **待补**：人鼠年龄轴对照（24-mo 小鼠 ≈ 人类老年）、QDSP 与 shotgun 蛋白量的联合建模、`megakaryocyte` 肺驻留的蛋白层确认 [r1]