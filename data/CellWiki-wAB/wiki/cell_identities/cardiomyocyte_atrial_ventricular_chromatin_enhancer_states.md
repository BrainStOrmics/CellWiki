---
id: cardiomyocyte_atrial_ventricular_chromatin_enhancer_states
type: cell_identity
granularity: cell_state
title: Atrial and Ventricular Cardiomyocyte Chromatin States (heart-enhancer accessibility z ≈ 1.41 / 1.43; atrial-fibrillation GWAS enriched in both fetal and adult)
aliases: [cardiomyocyte chromatin clusters (Zhang 2021), adult CM chromatin state, fetal CM chromatin state, 心肌细胞染色质状态（房/室）, heart-enhancer-high cardiomyocyte cluster]
cl_id: CL:0000746
parent: cardiomyocyte
confused_with: [cardiomyocyte_chromatin_atac_heart_cluster7, atrial_cardiomyocyte, ventricular_cardiomyocyte, smooth_muscle_cell]
core_signature:
  chromatin:
    open: [heart_enhancer_module, CM_cCRE_module]
---

# Atrial and Ventricular Cardiomyocyte Chromatin States

> 人 30 组织 sci-ATAC-seq 图谱中**心肌的染色质身份**：心肌细胞在 111 个成体染色质簇中被拆为**心房（atrial）与心室（ventricular）两个簇**，胎儿臂（重处理的 15 组织整合）中同样各自存在对应簇。两簇的**心脏增强子可及性 z ≈ 1.41（心房）/ 1.43（心室）**，且**胎儿与成体的房、室心肌细胞簇全部对房颤（atrial fibrillation）GWAS 显著富集（FDR < 0.001）**——是「生命阶段保守的调控程序」的典型例子（对照：受重塑的神经元/胶质/骨骼肌）[r1]。

## Contexts

### Homo sapiens · Heart (normal, adult; 30-tissue arm)
- **Chromatin** (`sci-ATAC-seq`, 615,998 高质量核覆盖 30 个成体组织；median 2,822 unique fragments/核，mean TSS 富集 12.8 ± 3.2): 成体 111 簇中包含**两个心肌簇**——**atrial cardiomyocyte** 与 **ventricular cardiomyocyte**，为 30 个 major group 之一（through two-round clustering 到 111 簇）[r1]
- **心脏增强子模块的簇级可及性**: 两簇可及元件的主干即本基因组 `open:heart_enhancer_module`（心脏增强子元件集）与 `open:CM_cCRE_module`（心肌 cCRE 元件集）—— **z ≈ 1.41（atrial CM）** 与 **z ≈ 1.43（ventricular CM）**，即两簇在心脏增强子元件集上的可及性显著高于其余 109 个细胞类型，是可量化的**心脏特异调控读数**（本页最核心的数字，也是 `core_signature` 的来源；本图谱无 RNA/蛋白门控可录，故 `core_signature` 仅列染色质 `open:` 项）[r1]
- **Disease reading**（hypergeometric cCRE 富集，FDR < 0.1%；并旁证 **stratified LDSC**，240 GWAS → 3,220 显著 cell type–trait 关联，FDR < 0.1）：**atrial fibrillation → adult atrial + ventricular CM，FDR < 0.001** —— 即房颤信号**并不只落心房**，两个簇都检出[r1]
- **心室/心房相关的其他性状**（同为 cCRE 富集）：**coronary artery disease** 的主信号在 adult vascular smooth muscle（FDR < 0.001），其 **fetal/adult fibroblast、pericyte、endothelial** 侧为次级富集（FDR < 0.01）——**不在** CM 簇；心肌侧未见另设的 CM 特异性状[r1]
- **Coverage caveat**: 44/111 成体细胞类型（40%）与**任何 ENCODE bulk DNase-seq 生物样本均无显著相关**（median maximal tissue abundance 3.2%，36/44 = 81.8% 在任何组织中 < 10% 细胞）；心肌本身是丰度较高的主力类型，**不属于**这 44 类，但其**亚型（房/室）层面**的富集仍以细胞类型分层为前提——见 [[bulk_dnase_biosample_enatlas_coverage_gap_rare_cell_types]]、[[stratified_ldsc_celltype_trait_associations_3220_zhang2021]]
- **Assay/compute**: 每条簇注释依赖 **SnapATAC** 批校正 + **two-round hierarchical clustering**（30 major groups → 111 cell types），marker 取自 PanglaoDB，以**启动子可及性作为 gene activity 代理**；本图谱为**可及性单一模态**（无 RNA / 无组蛋白修饰 / 无甲基化 / 无 3D 构象 / 无空间读出）——见 [[sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021]]、[[two_round_hierarchical_snatac_clustering]]

### Homo sapiens · Heart (normal, fetal; reprocessed 15-tissue arm)
- **Chromatin** (`sci-ATAC-seq`, 胎儿臂=Domcke 2020 数据以**同一 QC/聚类/注释管线**重处理，~707,000 整合核): 胎儿 111 个细胞类型中同样存在**atrial 与 ventricular CM 对应簇**——成体+胎儿合计 **222 cell types**、**1,154,611 cCREs**（占人基因组 14.8%）[r1]
- **生命阶段保守性（本页核心读法）**: 以 1,154,611 个 cCRE 的**归一化可及性**跨 222 个细胞类型求相关，**心肌与免疫（lymphoid/myeloid）、内皮同属「胎儿–成体高相关」的一组**（其胎儿簇在聚类上与成体对应簇相邻），与** neuron、glial cell、skeletal myocyte 的低相关 / 广泛重塑**形成对照——见 [[fetal_vs_adult_chromatin_remodeling_divergence_axiscode]][r1]
- **DA 的负面读法**: 全图谱共 **72,648 个胎儿-vs-成体差异可及性（DA）cCRE**，其**主体贡献来自 neuron / glia / skeletal myocyte 三个重塑谱系**；心肌不属于主要贡献者[r1]
- **Disease reading（胎儿侧）**: **atrial fibrillation → fetal atrial + fetal ventricular CM，FDR < 0.001**（与成体一致）；**birth weight → fetal fibroblast（FDR < 0.01）而不在 adult fibroblast** —— 说明「生命阶段特异性遗传信号」并非普遍，心脏的房颤信号恰是**跨阶段保守**的那一类[r1]
- **cCRE 词典规模**: 成体-only 联合 890,130 非重叠 cCRE（含 **420,152 个此前未注释元件**）；胎儿+成体联合为 1,154,611 cCRE，其间 **435,142** 为 entropy 定义的**细胞类型限制性 cCRE**、聚成 **150 个 cis-regulatory modules (CRMs)**——见 [[cell_type_restricted_ccre_entropy_framework]][r1]

### Homo sapiens · Heart (both life stages) · TF motif 与调控语法
- **Motif 词典规模**: **1,565 个人 TF motif** 被测量以推断 master regulator；**SP1** 为最广谱（Module 1，所有细胞类型中最强，P = 1e-9180）；谱系树按 motif 富集 cCRE 将大谱系分为独立分支——见 [[tf_motif_module_master_regulator_dictionary_zhang2021]][r1]
- **心肌侧的读法限定**: 本图谱的 cell-type 特异 master-regulator 词典中，**肌肉模块的显著项属于骨骼肌（fetal → MRF 家族；adult → MEF 家族 P = 1e-424 与 AP-1/FOSL1 P = 1e-274）**，**未见**独立的「atrial vs ventricular CM」专属 motif 模块声明——因此**不得**把骨架肌的 MRF/MEF/AP-1 模块搬作本页心肌簇的判别门控[r1]

## Distinguishing

- **vs [[cardiomyocyte_chromatin_atac_heart_cluster7]]**: 同属「心肌染色质簇」语义，但**物种与图谱不同**——cluster 7 来自**小鼠 13 组织** sci-ATAC 图谱（97% 心来源、占心脏 53%、**MEF2 filter influential**、**未做亚聚类**故只有单一心肌簇）；本页为**人 30 组织**图谱，心肌被**拆为房/室两簇**并给出**心脏增强子 z 值**。**禁止**把小图的「单一簇 7」当作「心肌染色质无腔室分化」的证据（簇 7 未亚聚类是粒度限制），也**禁止**把本页房/室两簇等同于小鼠簇 7[r1]
- **vs [[atrial_cardiomyocyte]] / [[ventricular_cardiomyocyte]]**: 后两者是**表达层（snRNA）腔室身份页**（心房 `ALDH1A2+ ROR2+ SYNPR+`；心室 `MYL2+ HEY2+ IRX3/5/6+`）及其 aCM1–aCM5 / vCM1–vCM5 状态；本页是**染色质层腔室状态**，来自**不同队列、不同模态、不同分期**（本图谱无 RNA 再读，两者**未做跨数据集簇级对齐**）。**不得互相否证**，也不得把 snRNA 的十态细分并入本页[r1]
- **vs [[smooth_muscle_cell]]**: 肌节/收缩程序的 `ACTA2`-类共享使肌源性簇易混；本图谱是**可及性单一模态**，判别只能靠**簇级可及元件组合**（心脏增强子模块）与簇的**组织来源**，不能靠 RNA 门控。任何用表达层 `TTN/MYBPC3/TNNT2` 直接读本页的做法属跨模态搬运[r1]
- **vs [[ventricular_cardiomyocyte_vcm3_smc_like_stress]] 等 snRNA 应激态**: 本图谱**未**分辨出 SMC-like/应激、线粒体高负荷、类传导等**功能状态**；111 个染色质簇是**细胞类型**分辨率，**无**对应子簇。缺簇 ≠ 不存在[r1]
- **房颤富集的正确读法**: 房颤（**心房颤动**字面器官=心房）在本图谱中**同时**富集于 **atrial 与 ventricular CM（成体与胎儿两侧皆然）**——临床名词不能当作细胞归属；反之也**不得**用「心室也显著」去否证心房侧信号。两簇各自的 z（1.41 / 1.43）几乎相等，与「房/室对称的信号」一致[r1]
- **遗传度富集 ≠ 致病细胞**: 上述 cCRE 富集是**遗传度在该簇可及染色质上的集中**（locus-level），不是「房颤由心肌细胞引起」的因果证据，也无功能验证[r1]

## Annotation Pitfalls

- **可及性单一模态（内部 caveat）**: 本图谱**只有染色质可及性**——无 RNA、无组蛋白修饰、无 DNA 甲基化、无 3D 构象、无 TF 占位、无空间读出。因此本页的「身份」是**可及元件语法层**的身份，不与表达层、蛋白层互为验证；把它写成「已验证的心肌细胞类型」属过度声明[r1]
- **两个离散生命阶段**: 只有 **adult（30 组织）与 fetal（15 组织）** 两个时点；「胎儿–成体保守/重塑」的二分是**两个快照之差**，中间发育轨迹未被采样，故不得读作连续发育动力学[r1]
- **z 值的量纲**: 心脏增强子可及性 z ≈ 1.41 / 1.43 是**簇级可及性 z 分数**（相对其余细胞类型），**不是**效应量（log2FC）也不是遗传度富集度；与 LDSC 的 Z 值、FDR 不可混用[r1]
- **器官系统采样不完整**: 尽管覆盖 30 个成体组织与 15 个胎儿组织，器官系统采样仍不完整，且**供体排除转移癌与 2 年内化疗**、组织为**死后（GTEx/ENTEx）快照**——心肌的取样位点（心房 vs 心室是否同供体、几个供体）在成体臂未按腔室逐一给出，故**不得**据本页房/室比例做人群结论[r1]
- **核解离偏置**: 心肌细胞核大而多倍体（2–8n），sci-ATAC 依赖**保留多倍体核**的流程（见 [[sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021]]）；核提取效率、FFT 条带过滤与双胞去除共同影响占比——本页不使用任何「占比」结论
- **注释标签是 resolution-dependent 的**: 111 簇来自 two-round 聚类，major group → cell type 的分辨率由作者设定；心肌的**房/室两分**是本图谱能达到的最细粒度，**不可**反推为「心肌内无更细结构」[r1]
- **与 bulk 参照的联系**: 本图谱的细胞类型分层富集优于 bulk 参照（在 290 个共有性状中 **74.8%（217/290）** 以本图谱富集最强，并新解锁 160 个性状，对照 bulk EpiMap 的 457 个可捕获 GWAS）——但这是**方法学比较**，不是心肌簇的特异声明[r1]

## References

- [r1] Zhang, K., Wu, J., Zhang, Y., Wang, L., Li, Y., Wang, Z., ... & Ren, B. (2021). A single-cell atlas of chromatin accessibility in the human genome. Cell, 184(24), 5985-6001. 10.1016/j.cell.2021.10.024 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **粒度与父子关系**: `granularity: cell_state`，`parent: cardiomyocyte`；`cl_id: CL:0000746` 借用父系（心肌细胞）本体锚点作为占位，**不表示**存在「心房/心室染色质状态」的独立 CL 术语。
- **本页与 snRNA 腔室页并存**: [[atrial_cardiomyocyte]] / [[ventricular_cardiomyocyte]] 是表达层腔室身份（snRNA-seq，363,213 核，14 供体）；本页是**人 30+15 组织 sci-ATAC** 的染色质层腔室状态（成体 615,998 高质量核 + 胎儿 ~707,000 核，合计 1,323,041 核 / 222 cell types / 1,154,611 cCREs）。两页各自为自己的模态真相源，**互不替代**。
- **核心数字速查**: 房/室心脏增强子可及性 **z ≈ 1.41 / 1.43**；房颤 GWAS 在 **adult atrial + adult ventricular + fetal atrial + fetal ventricular CM** 均 **FDR < 0.001**；全图谱 **72,648** 个 fetal-vs-adult DA cCRE（主要来自 neuron/glia/skeletal myocyte）；**435,142** 细胞类型限制性 cCRE；**150** CRM；**1,565** TF motif；80.94% 的 cCRE 距 TSS > 2 kb。
- **未建页的关联条目**: 本批尚有 [[adult_30_tissue_sciatac_atlas_zhang2021]]（成体 30 组织 context）、[[fetal_15_tissue_reprocessed_atac_integration_zhang2021]]（胎儿 15 组织 context）、[[abc_activity_by_contact_promoter_capture_hic_linkage]]（ABC：5,723,307 条 distal cCRE–gene 连锁，15 个成体组织）、[[rs16940186_irf8_ulcerative_colitis_gut_epithelial_enhancer]]、[[rs75621460_tgfb1_osteoarthritis_immune_ccre_erg1]] 等——均为软链接。
- **Conflict status**: 本批为单篇文献入库；与既有页面（[[ventricular_cardiomyocyte]] 等由 Hocker 2021 提供的 cell-type-stratified LDSC 房颤富集、Litviňuková 2020 的 MAGMA 房颤富集）**方向一致而无相反极性**——房颤在两篇均在心室侧检出、在本页为房/室双向显著。**未在 `contradictions.md` 登记新条目**；若后续批次对「房颤归属心房 vs 心室」的**强权重**给出相反方向，应按台账规则双保留并登记。
- **Related**: [[cardiomyocyte]], [[atrial_cardiomyocyte]], [[ventricular_cardiomyocyte]], [[cardiomyocyte_chromatin_atac_heart_cluster7]], [[fetal_vs_adult_chromatin_remodeling_divergence_axiscode]], [[cell_type_restricted_ccre_entropy_framework]], [[stratified_ldsc_celltype_trait_associations_3220_zhang2021]], [[tf_motif_module_master_regulator_dictionary_zhang2021]], [[two_round_hierarchical_snatac_clustering]], [[sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021]], [[sci_atac_seq_polyploid_nucleus_workflow]]