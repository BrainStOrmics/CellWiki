---
id: cardiomyocyte_chromatin_atac_heart_cluster7
type: cell_identity
granularity: cell_state
title: Cardiomyocyte Chromatin State — Heart-Exclusive Cluster 7 (97% heart-derived; MEF2-filter-influential)
aliases:
- cluster 7
- Louvain cluster 7 (sci-ATAC mouse atlas)
- heart cluster 7
- 心肌细胞染色质簇 7
cl_id: CL:0000746
parent: cardiomyocyte
confused_with:
- cardiac_fibroblast_fb3_nox4_igf1
- smooth_muscle_cell
core_signature:
  rna:
    pos:
    - Tnnt2
    - Myh7
    - Actc1
    neg:
    - Dcn
    - Pecam1
    - Ptprc
  chromatin:
    motifs:
    - MEF2
---

# Cardiomyocyte Chromatin State — Heart-Exclusive Cluster 7

> 小鼠 13 组织 sci-ATAC 图谱中**最大的心肌染色质簇**：**97% 的细胞来自心脏**，占心脏样本回收细胞的 **53%**，由**基因活性分数（marker activity）**而非启动子可及性单独判定为心肌细胞。该簇的 Basset CNN 过滤器归因显示 **MEF2 基序过滤器高度 influential**——即心肌身份的转录因子「语法」在染色质层被读出[r1]。

## Contexts

### Mus musculus · Heart (normal, adult 8-week male C57BL/6J)
- **Chromatin** (`sci-ATAC-seq`, combinatorial indexing): 簇 7 为心脏样本的主体（**53%** of heart cells），**97% 的成员源自心脏**，故为 tissue-exclusive cluster[r1]
- **Identity 判据**：**marker activity score**（Cicero gene activity score，启动子 + 协同可及 cis-元件）→ cluster annotation；本簇在 69/85 个已注释簇之中行此路径（51 个由 marker activity，12 个由 marker-associated cells 训练的 classifier）[r1]
- **TF 语法** (`Basset CNN`，每簇独立训练；600 个 first-layer filter，278 个经 TomTom 匹配到已知 motif；filter ablation + per-cell aggregate motif score): **MEF2 filter influential** [r1]
- **MEF2 的跨簇复用（关键 caveat）**：同一 MEF2 filter **亦在神经元与造血祖细胞中 influential** —— MEF2 过滤器**不是心肌特异判别器**，只能作为「肌肉/神经元共享的 MEF2 依赖增强子语法」读法[r1]
- **组织覆盖与产出**：13 个成体组织 / 17 个样本（8 周龄雄性 C57BL/6J；4 个组织做了第二只小鼠重复）；104,039 核初始 → 去双胞后 **81,173** 核纳入聚类[r1]
- **Depth / QC 语境**：per-cell minimum unique reads 由 **656（骨髓重复）到 1,734（胸腺）**；每细胞 median unique reads 由 **8,743（小脑）到 23,456（前额叶皮层）**——心肌簇所在的心脏样本读数深度介于两者之间；FFT 核小体条带质量过滤剔除 6,140 细胞（6%），其中 ~48%（2,918）来自**睾丸**[r1]
- **Spatial**：本图谱**未**做原位验证（sci-ATAC 无空间读出；空间/位置信息只能从簇内可及性梯度间接读出）[r1]

### Mus musculus · Heart · GWAS heritability context
- **LDSC on mouse→human ortholog lifts**（436,206 peaks 提升到人类同源位点，分层遗传度）：**UK Biobank 405 性状扫描**中 **74/85 簇**对 ≥1 性状富集，**273 性状**在 ≥1 细胞类型富集[r1]
- **本簇的阴性读法 caveat**：**心梗（heart attack）遗传度富集**在全库 85 簇中仅落于**肝内皮簇 25.3**（见 [[liver_endothelial_chromatin_cluster25_3_heart_attack]]），**不在**心肌簇 7 —— 因此**不得**把「心脏相关性状富集」默认归到本簇；心肌簇的 heritability 贡献须逐性状查表[r1]

## Distinguishing

- **vs [[hepatocyte]]**：同为「单组织主导的超大染色质簇」（肝簇 3 = 99% 肝来源、91% 的肝细胞），但 TF 语法轴不同——肝侧 **PPAR filter** influential，心侧 **MEF2 filter** influential；两簇分别是各自组织的**唯一主峰**（心脏 53% / 肝 91%）[r1]
- **vs [[cardiac_endocardial_ec_bmx_npr3_ecs2]] / [[endothelial_cell]] 内皮轴**：内皮簇按**组织偏置**切成 9 个 subcluster（见 [[arterial_venous_endothelial_chromatin_axis_atac]] 与 [[tissue_biased_endothelium_chromatin_specialization]]），心脏内皮被拆到 3 个亚簇；心肌侧则**不被拆**——单一簇 7 吸收过半心脏细胞[r1]
- **vs [[alveolar_macrophage_chromatin_atac_pparg]] / [[microglia_chromatin_atac_sall1_brain_exclusive]]**：髓系簇总体**跨组织共享**（仅肺泡巨噬 `Pparg`、微胶质 `Sall1` 例外），而心肌是**组织独占**（97% 心来源）——本库中「组织特化」程度的最强一端[r1]
- **与 snRNA 心肌识别互不可替代**：本页门控为**染色质层**（gene activity + MEF2 motif），来自 [[cardiomyocyte]] 的 `TTN/MYBPC3/TNNT2/RYR2/PLN/SLC8A1` 是**表达层**门控，二者**未经本图谱对齐验证**（本图谱无表达再读）[r1]
- **簇 7 未做亚聚类**：本次聚类止于 Louvain 主簇 + 迭代 subclustering 的 85 个 pattern，心跳/传导亚型（如 [[ventricular_cardiomyocyte_vcm1_lv_enriched]] 类状态）在本图谱中**未被分辨**——簇 7 的「单一簇」是粒度限制而非生物学同质性证据[r1]

## Annotation Pitfalls

- **「53% of heart cells」不是比例claim**：sci-ATAC 的细胞占比受**核提取效率、FFT 条带过滤、双胞去除**三重影响；作者自陈数据稀疏（per-cell unique reads 中位数 8.7k–23.5k）→ 全部分析基于**簇级 pseudo-bulk**，只有**常见细胞类型有统计效力**，罕见类型 power 不足[r1]
- **标签为「可能的」细胞类型**：原文对簇 7 的表述为「likely cardiomyocytes」（marker activity 支持），作者明确声明注释标签为 **preliminary / resolution-dependent**[r1]
- **MEF2 非特异**：MEF2 filter 在**神经元**与**造血祖细胞**中同样 influential；不得以「MEF2 高」单独判心肌[r1]
- **MEF2 活性 ≠ MEF2 表达**：Basset per-cell aggregate motif score 衡量的是**可及序列的基序负荷**，不是 TF 转录本丰度；二者解耦时不得互相否证[r1]
- **未覆盖心肌/骨骼肌混淆控制**：本图谱**胰腺与骨骼肌的分离方案不稳健**（isolation protocol not robust for pancreas and skeletal muscle），故「心肌独占」是由细胞来源组织（97% heart）判定，而非由心肌 vs 骨骼肌特异可及位点判定[r1]
- **组织覆盖缺口**：肠道仅回收少量预期生物学变异（仅约一个 enterocyte 簇）；**中性粒细胞未在骨髓中识别**（`Elane+`，预期 ~37% 骨髓细胞）——疑为 FACS 分选过程中**脆弱核丢失**[r1]

## References

- [r1] Cusanovich, D. A., Hill, A. J., Aghamirzaie, D., Daza, R. M., Pliner, H. A., Berletch, J. B., ... & Trapnell, C. (2018). A single-cell atlas of in vivo mammalian chromatin accessibility. Cell, 174(5), 1309-1324. | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **Context page**：[[sci_atac_mouse_cell_atlas_cusanovich2018]]（13 组织 / 17 样本 / 81,173 核 / 436,206 accessible sites / 85 chromatin patterns）。
- **Assay backbone**：复用既有 [[sci_atac_seq_polyploid_nucleus_workflow]]（split-pool combinatorial indexing；本图谱为该协议在**成体小鼠全生物体**规模上的首次应用）。
- **核心数字**：簇 7 = 97% 心来源 · 53% of heart cells · MEF2 filter influential · 89% of 436,206 sites DA (FDR 1%) in ≥1 cluster · 39% (167,981) cluster-restricted · 55% of those 单簇独占。
- **方法论读法**：Cicero 共可及（**4.4M** connections，median 39,502/cluster；50% distal–distal / 37% distal–proximal / 11% proximal–proximal；64% 的 distal sites 与 ≥1 启动子相连；**29% 只与一个簇的启动子相连**）后的 **gene activity score 比启动子可及性单独更贴合表达**——这是本图谱以 activity 而非 promoter 判簇的依据[r1]
- **粒度**：`granularity: cell_state` —— 本页记录的是**染色质状态**层（可及性 + motif 语法），`parent: cardiomyocyte` 借用 `CL:0000746` 本体锚点，**不表示**与 snRNA 心肌状态（vCM1–vCM5 / aCM1–aCM5）等价。
- **Conflict status**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[cardiomyocyte]], [[hepatocyte]], [[alveolar_macrophage_chromatin_atac_pparg]], [[microglia_chromatin_atac_sall1_brain_exclusive]], [[arterial_venous_endothelial_chromatin_axis_atac]], [[liver_endothelial_chromatin_cluster25_3_heart_attack]], [[basset_cnn_tf_motif_filter_grammar_per_cluster]], [[cicero_coaccessibility_gene_activity_atac]]