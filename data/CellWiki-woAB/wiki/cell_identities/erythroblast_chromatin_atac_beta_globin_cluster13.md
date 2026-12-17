---
id: erythroblast_chromatin_atac_beta_globin_cluster13
type: cell_identity
granularity: cell_state
title: Erythroblast Chromatin State — β-Globin Promoter-Accessible Cluster 13.1
aliases:
- cluster 13.1
- Louvain subcluster 13.1 (sci-ATAC mouse atlas)
- erythroid cluster 13.1
- 红系母细胞染色质簇 13.1
cl_id: CL:0000765
parent: erythroblast_fetal_haemoglobin_switch
confused_with:
- memp_megakaryocyte_erythroid_mast_progenitor
- hepatocyte
core_signature:
  chromatin:
    motifs:
    - GATA1
    - KLF1
  rna:
    pos:
    - Hbb-b1
    - Hbb-b2
    neg:
    - Cd34
    - Elane
---

# Erythroblast Chromatin State — β-Globin Promoter-Accessible Cluster 13.1

> 小鼠 sci-ATAC 图谱中**成体红细胞生成**的染色质状态：以 **`Hbb-b1` / `Hbb-b2` 启动子可及性**识别（不是表达再读）。本簇是**成体（adult）球蛋白**染色质态，正是 β-globin LCR（HS1–6）沿骨髓伪时序分支 **F4** 建立 Cicero 连接的终点（见 [[beta_globin_lcr_developmental_enhancer_wiring]]）[r1]。

## Contexts

### Mus musculus · Bone marrow (normal, adult 8-week male C57BL/6J)
- **Chromatin** (`sci-ATAC-seq`, combinatorial indexing): 簇 13.1 由 **`Hbb-b1` / `Hbb-b2` 启动子可及性**判定为**红系母细胞**；这是 69/85 个已注释簇的 51 个 marker-activity 注释路径之一[r1]
- **LCR 布线（本簇的核心染色质特征）**：Cicero 共可及连接沿**红系分支 F4** 逐步增强，连接 **HS1–6 → 成体 `Hbb-b1`/`Hbb-b2`**，并涉及 **3′HS1** 与 **−62/60**、**−85** 高敏位点[r1]
- **发育阶段特异性（关键阴性）**：**胎儿/胚胎型球蛋白（`Hbb-y`/`Hbb-bh1` 类）未被连接**——即 LCR 布线在本图谱中**只连成体型**球蛋白[r1]
- **非红系侧（对照）**：**淋巴与髓系簇中出现弱 LCR 连接**——作者将其读作 LCR 区域在非红系谱系的**弱基线可及**，而非红系布线；这一弱信号**不得**用于判定红系身份[r1]
- **伪时序语境** (`Monocle 2`，骨髓细胞根 + 5 分支 F1–F5)：红系增集子富集到 **F4**；`Hbb-b1` 活性在**根 ≈0**、仅在单一分支上升（与 `Cd3e`、`Cd19`、`Itgam` 同向的「单分支上升」模式）；祖细胞标志 **`Cd34` 在根高、在末端 ≈0（F1 除外）**[r1]
- **骨髓采样的显式缺口**：**中性粒细胞未识别**（`Elane+`，预计占骨髓 ~37%）——疑为 FACS 分选时**脆弱核丢失**；因此骨髓谱系覆盖率**不完整**，红系侧的相对占比因此被抬高[r1]
- **Spatial**：无空间读出[r1]

### Mus musculus · Testis (QC caveat, cross-tissue)
- **FFT 核小体条带 QC**：~6%（6,140）细胞被判为条带质量差而剔除；其中 **~48%（2,918）来自睾丸**（精子/祖细胞，常见 X- 或 Y-only）——睾丸样本的生殖系细胞**不进入**本次 81,173 核聚类，红系簇不来自该组织[r1]

## Distinguishing

- **vs [[erythroblast_fetal_haemoglobin_switch]]**：表达层的胎儿肝红系连续体以**球蛋白时序切换**为发育时钟（Gower 1/2 `HBZ`/`HBE1` → 胎儿型 `HBA1`/`HBG2`）；本页为**成年小鼠骨髓**染色质态，读的是 **`Hbb-b1`/`Hbb-b2` 启动子可及 + LCR 连接**，且**胎儿型球蛋白在连接层缺如**。两者**均为 CL:0000765 锚点下的不同层**（表达层 vs 染色质层），不得互相否证[r1]
- **vs [[memp_megakaryocyte_erythroid_mast_progenitor]]**：MEMP 为未进入球蛋白程序的祖态（`TAL1/KLF1`、`F11R/PBX1/MEIS1`、`HES1`）；本簇以球蛋白启动子可及 + `Cd34` 跌落为特征（`Cd34` 根高→末端 ≈0）[r1]
- **vs [[hepatocyte]]**：同为「单一簇吸收组织大部分细胞」的超大簇，但肝簇由**脂代谢 GO + PPAR filter** 定，本簇由**球蛋白启动子可及**定；两者是不同组织的 marker-activity 注释范例[r1]
- **不得以 LCR 弱连接判红系**：淋巴/髓系簇的弱 LCR 连接是本图谱自陈的**背景**，非身份信号[r1]

## Annotation Pitfalls

- **染色质层无法分辨 β-globin 之外的球蛋白**：sci-ATAC 只给可及性；「成体 vs 胎儿球蛋白」的判定在本图谱中是**连接对象的有无**（LCR 连到 `Hbb-b1`/`Hbb-b2` 而不连到胚胎型），不是**定量表达差**。迁移到人类语境须以表达层（如 [[erythroblast_fetal_haemoglobin_switch]] 的 `HBZ`/`HBE1` → `HBA1`/`HBG2`）为准[r1]
- **Cicero 连接是相关性而非因果**：LCR–启动子连接是**跨细胞共可及的相关**，需要可及性存在变异才能检出；作者未做功能验证（无 CRISPR/3C 正交）[r1]
- **29% 的 promoter 只在单一簇被连接**：即「簇特异布线」本身是稀疏的——**连接缺失不能读作该元件在其余簇不可及**[r1]
- **「未识别中性粒细胞」的伪影方向**：骨髓中 `Elane+` 中性粒细胞缺如，会使**任何以骨髓为分母的比例**（含红系）**被系统性抬高**；跨数据集比较比例时须先核对这一缺失[r1]
- **标签为「可能的」细胞类型**：作者明确声明 85 簇注释标签为 **preliminary / resolution-dependent**；7 个簇被标为 probable collisions/mixtures，9 个为 unknown[r1]

## References

- [r1] Cusanovich, D. A., Hill, A. J., Aghamirzaie, D., Daza, R. M., Pliner, H. A., Berletch, J. B., ... & Trapnell, C. (2018). A single-cell atlas of in vivo mammalian chromatin accessibility. Cell, 174(5), 1309-1324. | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **Context page**：[[sci_atac_mouse_cell_atlas_cusanovich2018]]。
- **Assay backbone**：[[sci_atac_seq_polyploid_nucleus_workflow]]（split-pool combinatorial indexing）。
- **核心数字**：簇 13.1 = `Hbb-b1`/`Hbb-b2` promoter-accessible · 红系增集子 → **F4** · Cicero 4.4M connections（median 39,502/cluster；50% distal–distal）· 骨髓根 + **5 分支 F1–F5**（B=F2、T=F3、erythroid=F4、monocyte=F5 为**推测性**归属）[r1]
- **粒度**：`granularity: cell_state` —— 记录**成体红系染色质态**；`parent: erythroblast_fetal_haemoglobin_switch` 借用 `CL:0000765`（erythroblast）本体锚点，**不表示**与胎儿肝红系连续体等价；本页描述的是**成年骨髓**而非胎肝。
- **Conflict status**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[beta_globin_lcr_developmental_enhancer_wiring]], [[pseudotime_enhancer_branch_hematopoiesis_f1_f5]], [[erythroblast_fetal_haemoglobin_switch]], [[memp_megakaryocyte_erythroid_mast_progenitor]], [[cicero_coaccessibility_gene_activity_atac]], [[fft_nucleosomal_banding_qc_sciatac]]