---
id: terekhanova2023_pancancer_snatac_11_tumor_atlas
type: context
title: Pan-Cancer snATAC-seq Chromatin Atlas — 11 Tumour Types, 225 Samples, 1,019,175 Nuclei (Terekhanova 2023)
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases:
- Terekhanova 2023 pan-cancer snATAC atlas
- Pan-cancer chromatin accessibility atlas (11 tumour types)
- PCAWG-snATAC
- Cancer Transition snATAC cohort
conditions:
- primary
- metastatic
- normal_adjacent
- brca_basal
- brca_non_basal
---

# Pan-Cancer snATAC-seq Chromatin Atlas — 11 Tumour Types (Terekhanova 2023)

> 人类首个跨 11 种肿瘤的 **snATAC-seq 队列级先验池**：201 患者的 225 个样本（158 原发 / 52 转移 / 15 癌旁）× 1,019,175 个核。本页只记**队列构成、样本层分区与细胞类群先验池**；染色质层面的派生资源（56,001 DACR、258 regulon、等位特异 TERT 启动子）另见 [[terekhanova2023_pancancer_snatac_atlas_dacr_resource]]。

## Spatial Compartments

本队列**无 spatial 模态**（仅 snATAC / snRNA / 同核 multiome / bulk WES）[r1]。下表的「Compartment」指**组织取材层分区**，由样本元数据而非空间转录组定义。

- **Primary tumour compartment**（158 样本）: 癌上皮成分为主，伴 [[t_cell]]/[[macrophage]]/[[b_cell]] 免疫浸润与 [[fibroblast]] 基质 [r1]
- **Metastatic compartment**（52 样本）: 肝/淋巴结/腹膜等转移灶；与原发相比染色质重塑集中在 EMT 与细胞黏附轴（见 [[tumour_metastasis_chromatin_dacr_itga4_vs_oe9_1_fib_axis]]）[r1]
- **Normal-adjacent (NAT) compartment**（15 样本）: 提供 [[normal_epithelial_cell]] 与 [[closest_normal_cell_cnc_dacr_baseline_assignment]] 的参照端；注意 NAT 数**远不足以覆盖 11 个癌种**，多数癌种的正常端来自**外部/既往数据集** [r1]
- **Cancer-cell compartment**（588,895 核）: 占比最大，覆盖 11 种癌的恶性上皮/浆细胞样/胶质样状态 [r1]

## Cell Roster

注释核总数 1,019,175：[r1] **250,222 免疫** / **69,684 基质** / **69,506 正常上皮** / **588,895 癌细胞**。

### Pan-cancer / primary + metastatic (all tumour types)

- **Cancer cells (588,895 nuclei)**: 恶性上皮及其状态（癌种特异状态见下）；染色质层面统一以 [[closest_normal_cell_cnc_dacr_baseline_assignment]] 为差减基线 [r1]
- **Immune (250,222 nuclei)**: [[t_cell]], [[cd8_t_cell]], [[cd4_t_cell]], [[b_cell]], [[plasma_cell]], [[macrophage]], [[monocyte]] [r1]
- **Stromal (69,684 nuclei)**: [[fibroblast]], [[cancer_associated_fibroblast]], [[endothelial_cell]], [[pericyte]] [r1]
- **Normal epithelium (69,506 nuclei)**: [[normal_epithelial_cell]]（各癌种 CNC 的样本内来源；见下条 caveat）[r1]

### Tumour-type-specific compartments

- **CRC**: 癌细胞 + 远端干样 CNC 参照（见 [[closest_normal_cell_cnc_dacr_baseline_assignment]]）；basal-like AT2 与 WNT+ 黏液富集态见 [[cancer_cell_type_of_origin_plasticity_goblet_like_crc]] [r1]
- **PDAC**: 癌细胞；CRFS（chromatin-remodelling / fibrosis / squamous）亚态见 [[cancer_cell_type_of_origin_plasticity_goblet_like_crc]] [r1]
- **SKCM / GBM**: 癌细胞；两者分别富集 C250T / C228T 启动子突变的**等位特异开放**（见 [[tert_promoter_mutation_allele_specific_chromatin_accessibility]]）[r1]
- **UCEC / OV**: 癌细胞（两者共享子宫内膜样 CNC 参照，故 cross-tumour DACR 共享度高）[r1]
- **BRCA (basal vs non-basal 分开处理)**: 因 CNC 不同而作为**两个独立癌种**分析（basal → 管腔祖细胞；non-basal → 成熟管腔细胞）[r1]
- **HNSCC / CESC**: 癌细胞；共享 `KRT6A` 启动子定义的鳞状程序（CESC 非鳞状样本被重注释为 CEAD）[r1]
- **ccRCC**: 癌细胞；`EGFR` 基因体增强子开放度升高且**无 7 号染色体拷贝数升高**（见 [[single_normal_epithelial_enhancer_element_cancer_vs_cnc_gene_linkage_candidates]]）[r1]
- **MM**: 恶性浆细胞；CNC = 多克隆浆细胞 [r1]

### Depleted / remodeled relative to CNC

- [[normal_epithelial_cell]] 群体在大多数癌种中被癌细胞挤压（differential accessibility 以 CNC 为对照，**不是**以患者配对 NAT 为对照）[r1]
- 分期/分状态差异（原发 vs 转移、basal vs non-basal、SD/MD/PD）只能**在癌种内**解读，跨癌种比较被样本来源异质性混淆 [r1]

## Annotation Pitfalls

- **队列不是同质的**：ccRCC 与 GBM 的部分 snATAC/snRNA 来自既往研究与 CPTAC；MM scRNA（n=14）、PDAC snRNA（n=10）、GBM snRNA（n=14）复用既往数据 → 跨癌种的 DACR/regulon 对比**混有 chemistry、测序深度与 batch 差异**，不可直接读作生物学差异 [r1]
- **BRCA basal / non-basal 必须分开**：合并会使 CNC 归属失效并稀释 DACR（两者 CNC 分别为管腔祖细胞与成熟管腔细胞）[r1]
- **NAT 仅有 15 个样本**：癌种级的「cancer vs normal」不可一律用患者配对 NAT 支撑；改用 [[closest_normal_cell_cnc_dacr_baseline_assignment]]（cross-dataset CNC）[r1]
- **同核 multiome 只覆盖 129/225 样本**：无权把全队列的 ACR–gene 链接都当作同核证据（见 [[same_cell_snmultiome_linking_enhancers_to_genes]]）[r1]
- **拷贝数不是染色质变化的解释**：肿瘤特有的 accessibility 需经 [[tumour_denoising_remove_scree_normalization_projection_framework]] 的去拷贝数加权，否则会把 CNV 读成调控改变 [r1]

## References

- [r1] Terekhanova, N. V., Karpova, A., Atta, L., et al. (2023). Epigenetic regulation during cancer transitions across 11 tumour types. Nature, 623(7986), 432-441. 10.1038/s41586-023-06682-5 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **模态配置**：snATAC-seq 225 样本（1,019,175 核）· 配对 sc/snRNA-seq 206 样本（1,157,955 细胞）· **同核 snMultiome 129 样本** · bulk WES 195 样本（176 个进入体细胞突变分析）[r1]
- **基础统计**：每样本约 126,196 个 ACR；组织/癌细胞特异 DACR 共 56,001 个 [r1]
- 派生资源页（DACR/regulon/TERT 等位特异）见 [[terekhanova2023_pancancer_snatac_atlas_dacr_resource]]；测序与处理流程见 [[scatac_seq]]、[[archr_pancancer_snatac_epigenome_processing]]
- **定位判断**：本页为**调控层 atlas**，不提出新的细胞分类学；它给已有癌种框架加了一层染色质解释（见 [[cancer_cell_type_of_origin_plasticity_goblet_like_crc]]）[r1]
- 临床关联（PITX3 / KLF6 / E2F8 / BACH2 与生存，HPV+ HNSCC 的 KLF4 下调）统一记在 [[tissue_vs_cancer_specific_tf_regulon_178_chip_validated]]，本页不重复 marker 表 [r1]