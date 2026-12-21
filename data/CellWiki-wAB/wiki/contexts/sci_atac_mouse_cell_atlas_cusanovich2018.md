---
id: sci_atac_mouse_cell_atlas_cusanovich2018
type: context
title: Mouse In Vivo Chromatin Accessibility Atlas — sci-ATAC-seq (Cusanovich 2018; 81,173 nuclei, 13 tissues, 85 chromatin patterns)
species: Mus musculus
tissue: Pan-tissue
aliases:
- Cusanovich 2018 mouse chromatin atlas
- sci-ATAC mouse cell atlas
- mouse in vivo chromatin accessibility atlas
- Mouse ATAC Atlas
- atlas.gs.washington.edu/mouse-atac
uberon_id: null
conditions:
- normal
- adult_8wk_male
---

# Mouse In Vivo Chromatin Accessibility Atlas — sci-ATAC-seq (Cusanovich 2018)

> 首个**哺乳动物成体全器官级 in vivo 染色质可及性图谱**：以 [[sci_atac_seq_polyploid_nucleus_workflow]]（single-cell combinatorial indexing ATAC-seq, sci-ATAC-seq）对 **13 个成体小鼠组织 / 17 个样本**采样，**81,173 个核**（104,039 初始 → ~12% 双细胞/碰撞剔除）经 **436,206 个可及位点**聚类得到 **30 个主 Louvain 簇 → 迭代再聚类 → 85 个染色质可及性模式**，其中 **69/85 被指派为细胞类型**（51 个靠 marker activity score，12 个靠基于 marker 关联细胞训练的 classifier），7 个疑为碰撞/混合，9 个未知[r1]。
>
> **核心主张**：染色质可及性同时承载 ①**细胞身份**、②**空间/位置（zonation/laminar）**、③**发育轨迹** 三层信息；因此可做跨图谱标签转移（→ scRNA-seq）与**人类 GWAS 的细胞类型分辨遗传力富集**（见 [[ldsc_cell_type_heritability_enrichment_gwas_lift]]）。本页是全部 Cusanovich 2018 衍生染色质状态实体的**锚定 context**。

## Study Design & Sampling

| 维度 | 参数 |
|---|---|
| 物种/动物 | 小鼠 *Mus musculus*，**8 周龄雄性 C57BL/6J**；4 个组织在第二只小鼠中重复（复现）[r1] |
| 组织/样本 | **13 个成体组织 / 17 个样本**（含肺、心、肝、肾、脑前额叶皮层、小脑、睾丸、骨髓、胸腺、脾、肠等）[r1] |
| 测序产出 | ~3.9B read pairs → **436,206 个 master peak list 可及位点**[r1] |
| 过滤后核数 | 每组织 **2,278（cerebellum）– 9,996（lung）**；总 **81,173**[r1] |
| 每细胞深度 | 最小 unique reads **656（骨髓重复）– 1,734（胸腺）**；中位 **8,743（小脑）– 23,456（前额叶皮层）**[r1] |
| QC | **FFT 核小体带宽评分**剔除 6,140 细胞（~6%），其中 **~48%（2,918）来自睾丸**（多为 X-only 或 Y-only，即精子/精原）；见 [[fft_nucleosomal_banding_qc_sciatac]][r1] |
| 聚类 | 30 主 Louvain 簇 → 迭代 subclustering → **85 个 chromatin pattern**；**89%** 的位点在 ≥1 簇中 DA（FDR 1%），**39%（167,981）** 簇限制，其中 **55%** 仅限单一簇[r1] |
| 注释 | **69/85 指派**（51 marker activity + 12 classifier）；7 碰撞/混合、9 未知[r1] |
| 端口 | `atlas.gs.washington.edu/mouse-atac`[r1] |

- **三个方法学支柱**（各自独立建页）：
  1. **Cicero 共可及性 + gene activity score** → [[cicero_coaccessibility_gene_activity_atac]]（4.4M 连接；64% 远端位点连到 ≥1 启动子）
  2. **Basset CNN per-cluster 转录因子 motif "grammar"** → [[basset_cnn_tf_motif_filter_grammar_per_cluster]]（600 filters；278 个 motif 指派）
  3. **Sci-ATAC → scRNA-seq KNN 标签转移** → [[scatac_scrna_knn_label_transfer_integration]]
- **下游疾病遗传学**：436,206 个鼠 peak 提升（lift）到人直系同源 → **LDSC 分层遗传力富集** → [[ldsc_cell_type_heritability_enrichment_gwas_lift]]（32 curated traits；405 UK Biobank traits）[r1]

## Spatial Compartments

> 本图集**无空间组学模态**（纯 sci-ATAC），以下"区室"为**染色质聚类沿空间/位置轴的组织**，即作者主张的第二层读出（chromatin zonality）[r1]。

- **Prefrontal cortex — 分层梯度**：兴奋性神经元构成一条轴，`Cux2` 关联元件在一极（**layers II–IV**）可及、`Foxp2` 在另一极（**layer VI**）可及 → 详见 [[pfc_excitatory_laminar_chromatin_gradient_cux2_foxp2]]；interneuron 中 `Slc32a1` 共享，但仅一亚群带 `MafB`/`Lhx5`（MGE 来源身份）[r1]
- **Kidney — 肾小球 → 集合管轴**：染色质簇沿**glomerulus → collecting duct**轴排布，镜像空间 scRNA-seq 分区（Der 2017；Park 2018）；单细胞类型的肾基因只在单一簇可及 → 详见 [[kidney_glomerulus_collecting_duct_chromatin_axis]][r1]
- **Bone marrow — 造血伪时序轨迹**：Monocle 2 给出 root + **5 条分支（F1–F5）**，红系 enhancer 富集于 **F4**、淋巴系于 **F2**、髓系于 **F5**（兼 F1/F3）→ 详见 [[pseudotime_enhancer_branch_hematopoiesis_f1_f5]][r1]
- **Endothelium — 组织偏好特化轴**：内皮再聚类得 **9 个组织偏好亚簇（9/9 >50% 单一组织；5/9 >90%）**；brain 与 kidney 内皮清晰分离，lung/liver 各跨 2 簇、heart 跨 3 簇 → 详见 [[tissue_biased_endothelium_chromatin_specialization]]；动脉–静脉轴（`Heyl`/Notch-downstream ↔ `Flt4`/`EphB4`）贯穿各簇 → [[arterial_venous_endothelial_chromatin_axis_atac]][r1]
- **Cerebellum / Testes**：小脑为最浅测序组织（中位 8,743 reads）；睾丸贡献 48% 的 FFT 失败细胞（X-/Y-only），是**最脆弱的一类核来源**[r1]

## Cell Roster

> 先验池按**染色质模式（cluster）**组织；`[[id]]` 均为本批新建的染色质状态页。此处**只列身份与来源组织偏向**，不抄写 marker 表。

### normal（成体稳态）
- **心肌 / 肝实质 / 红系（组织排他簇）**: [[cardiomyocyte_chromatin_atac_heart_cluster7]]（97% 心脏来源，占心脏细胞 53%）；[[hepatocyte]]（99% 肝来源，占肝细胞 91%）；[[erythroblast_chromatin_atac_beta_globin_cluster13]]（cluster 13.1，`Hbb-b1`/`Hbb-b2` 启动子可及）[r1]
- **淋巴（T/NK cluster 12 的再分）**: [[cd4_treg_tnfrsf9]]（12.2）；[[nk_cell]]（12.3）；[[early_lymphoid_t_lymphocyte_gata3]]（12.5，DA 位点最少 359，`GATA3` motif 高影响）[r1]
- **髓系（6 个簇，总体 tissue-shared）**: [[alveolar_macrophage_chromatin_atac_pparg]]（肺排他、`Pparg`-hi）；[[microglia_chromatin_atac_sall1_brain_exclusive]]（脑排他、`Sall1`-hi）；[[monocyte_chromatin_atac_bone_marrow]]（以骨髓来源为主）；[[tissue_macrophage_chromatin_atac_heart_liver_kidney_mertk]]（心/肝/肾，`Mertk` 可及）[r1]
- **内皮**: [[arterial_venous_endothelial_chromatin_axis_atac]]（9 个组织偏好亚簇 + 动静脉轴）；[[liver_endothelial_chromatin_cluster25_3_heart_attack]]（cluster 25.3）[r1]
- **肾小管**: [[proximal_tubule_chromatin_cluster_gout_atac]]（近端小管；沿肾小球→集合管轴）[r1]
- **未指派 / 待定**: 9 个未知簇 + 7 个推定碰撞/混合簇**不建实体页**，在此仅作数字记账（69/85 已指派）[r1]

### adult_8wk_male（UK Biobank GWAS 层）
- **心脏事件（heart attack）**：仅 [[liver_endothelial_chromatin_cluster25_3_heart_attack]] 一个簇呈现遗传力富集 —— **肝内皮而非心肌**的归属，作者未给机制，属待追线索[r1]
- **痛风（gout）**：富集于 [[proximal_tubule_chromatin_cluster_gout_atac]]（肾近端小管）[r1]
- **哮喘 / 过敏性鼻炎**：富集于 T 细胞亚簇 **12.1 / 12.2**（12.2 = [[cd4_treg_tnfrsf9]]）[r1]
- **BMI / body size**：富集于**脑细胞类型**[r1]
- **脂质（LDL/HDL/甘油三酯）**：富集最强于 [[hepatocyte]][r1]

## Annotation Pitfalls

- **标签数为「分辨率依赖、初步适用」**：69/85 指派中 12 个来自 classifier 而非直接 marker activity；作者明确说明标签为 preliminary、分辨率-dependent。**7 个簇疑为碰撞/混合**（cells 同时可及两套不兼容染色质程序）——任何由此图集外推到「新细胞类型」的断言都须回查该簇是否为混合[r1]。
- **单细胞数据稀疏 → 全部分析基于 pseudo-bulk per cell type**：因此**只有常见细胞类型有功效**，稀有类型（ionocyte、罕见内分泌、稀有神经元亚型）功效不足；「未见富集」不等于「无遗传度」[r1]。
- **组织隔离方案不稳健者**：**pancreas 与 skeletal muscle** 的分离方案不 robust；**intestinal** sci-ATAC 只回收了很少的预期生物学变异（仅一个疑似 enterocyte 簇）——这三个组织的 roster **不得**当作完整细胞清单使用[r1]。
- **中性粒细胞（`Elane+`）缺失**：骨髓中预期 ~37% 的骨髓细胞应为中性粒细胞，但**未被识别**；作者记为可能是 **FACS 分选过程中脆性核丢失**（见 [[fft_nucleosomal_banding_qc_sciatac]]）。属技术性缺失，不是「鼠骨髓无中性粒」[r1]。
- **睾丸 / 精子核的特殊性**：~48% 的 FFT 低质量细胞来自睾丸，多为 X-only 或 Y-only（精子、精原细胞）——这类核在常染色体 peak 上信息极少，聚类中被剔除属合理，但**不得**据此说「睾丸染色质图谱缺精子」[r1]。
- **动静脉内皮 marker 的特异性 caveat（作者自陈）**：`Flt4`/`EphB4` **也可能标记成体毛细血管**（Partanen 2000；Taylor 2007）——故静脉样判读不可与毛细血管直接等同，见 [[arterial_venous_endothelial_chromatin_axis_atac]][r1]。
- **Pseudo-bulk 峰集与 bulk 组织峰集不可互换**：本图集的遗传力富集在 **bulk 组织 peak set 中大多消失**，即「cell-resolution cCRE」是信号成立的前提；任何用 bulk ATAC 复算的阴性结果不构成否证[r1]。
- **跨图谱比例不一致**：细胞类型比例在 **kidney 上与 scRNA 一致，但在 lung 与 brain 上差**（即便两个 scRNA 研究之间亦不一致）——比例比较前须声明平台与分选口径（见 [[scatac_scrna_knn_label_transfer_integration]]）[r1]。
- **单一雄性 + 8 周龄**：无雌性、无年龄序列、无品系对照；任何性别/年龄相关染色质差异均不可由此图集推断[r1]。
- **Org-wide peak list 的「可达性 vs 活性」混淆**：本图集的可及位点来自 master peak list 的定量，**不是**组蛋白修饰或 TF 结合的直接测量；motif/activity 均为**计算推断**（gene activity score、Basset filter ablation），须与蛋白层正交验证（见 [[cicero_coaccessibility_gene_activity_atac]]、[[basset_cnn_tf_motif_filter_grammar_per_cluster]]）[r1]。

## References

- [r1] Cusanovich, D. A., Hill, A. J., Aghamirzaie, D., Daza, R. M., Pliner, H. A., Berletch, J. B., ... & Trapnell, C. (2018). A Single-Cell Atlas of In Vivo Mammalian Chromatin Accessibility. Cell, 174(5), 1309-1324. 10.1016/j.cell.2018.06.052 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **与既有 assay 页的关系**：本图集复用 [[sci_atac_seq_polyploid_nucleus_workflow]]（split-pool 组合索引流程）；该 assay 页记录的是 **人心/胰腺** 的落地参数（≥1,000 unique fragments、TSS ≥7、2–8n 多倍体耐受），而本页是**同一流程的器官级应用**，其深度口径显著更浅（最小 656 unique reads / 中位 8,743）——引用比例/深度结论时必须写清是哪一个项目的口径。
- **与既有跨模态 benchmarking 页的关系**：本图集的 ATAC→RNA 转移是 **PCA 合并「scRNA 表达 + sci-ATAC gene activity score」后做 KNN 标签转移**（scRNA 参照 Han 2018、Tabula Muris 2017），与 [[snrna_scrna_identity_concordance_benchmark]]、[[pseudo_unpaired_benchmark_paradigm]] 同属跨模态一致性议题但**不是同一方法**（前者是同模态/近模态一致性基准，后者是伪配对范式）。
- **与 TF grammar 页的关系**：见 [[transcription_factor_grammar_136_tf_atlas_entanglement]]（表达层 TF grammar）↔ 本图集的 [[basset_cnn_tf_motif_filter_grammar_per_cluster]]（motif 层 filter grammar）。
- **同型 LDSC 参考**：[[cell_type_stratified_ldsc_gwas_enrichment]]（人心脏 snATAC，Hocker 2021）与 [[t1d_gwas_ccre_cell_type_enrichment_lymphocyte]] 提供了「cell-type-stratified LDSC」在先例；本图集把它搬到**跨 13 组织的 85 个鼠染色质簇（提升为人直系同源）**上。
- **相关 context**：[[human_heart_sci_atac_snrna_hocker2021]]（人心 sci-ATAC + snRNA 配对）。本页为 **pan-tissue 鼠** context，两者互补但不互为替代。
- **未录入**：胎儿/胚胎期 sci-ATAC（本图集仅成体 8 周）；雌性；衰老序列；糖尿病/肿瘤等疾病臂（UK Biobank 层为**人类 GWAS × 鼠染色质**的跨物种映射，非鼠疾病模型）。
- 本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，亦无内部矛盾，故未在 `contradictions.md` 登记新条目。