---
id: early_lymphoid_t_lymphocyte_gata3
type: cell_identity
granularity: cell_type
title: Early Lymphoid / T Lymphocyte (GATA3+ KLRB1+ CD3D+ CD7+ JCHAIN+ pre-thymic; TRDC→TRAC switch)
aliases:
- early lymphoid/T lymphocyte
- early lymphoid-T
- fetal early T lymphocyte
- pre-thymic T lymphoid
- ELT
- early lymphoid progenitor (fetal liver)
- t_cell_development_chromatin_atac_cluster12_5_gata3
- T-Cell Development Chromatin State — Cluster 12.5 (fewest DA sites; GATA3 motif highly influential)
- cluster 12.5
- Louvain subcluster 12.5 (sci-ATAC mouse atlas)
- T-cell development cluster 12.5
- T细胞发育染色质簇 12.5
cl_id: CL:0000827
parent: t_cell
confused_with:
- fetal_nk_ilc_precursor
- fetal_b_lineage_continuum_preprob_to_b
- cd4_t_cell
- cd8_t_cell
- cd4_treg_tnfrsf9
- nk_cell
core_signature:
  rna:
    pos:
    - GATA3
    - KLRB1
    - CD3D
    - CD7
    - JCHAIN
    neg:
    - MS4A1
    - CD79B
    - Cd8a
    - Foxp3
  chromatin:
    motifs:
    - GATA3
---

# Early Lymphoid / T Lymphocyte (GATA3+ KLRB1+ CD3D+ CD7+ JCHAIN+ pre-thymic; TRDC→TRAC switch)

> 胎肝内**胸腺定植前（pre-thymic）**的早期淋巴/T 细胞：7–8 PCW 为 `GATA3+ KLRB1+ CD3D+ CD7+ JCHAIN+`；12–14 PCW 转为 `TRDC`/`TRAC`（**无** `GZMB/PRF1`，未成熟）；**15–17 PCW `TRDC` 消失** = γδ→αβ 顺序性胸腺播种。

## Contexts

### Homo sapiens · Liver (fetal / 7–8 PCW)
- **RNA** (`10x 3' v2 scRNA-seq`): +GATA3[r1], +KLRB1[r1], +CD3D[r1], +CD7[r1], +JCHAIN[r1]
- **Composition**: 早期（7–8 PCW）簇由 `GATA3/KLRB1/CD3D/CD7/JCHAIN` 定义，判为 **pre-thymic**；作者明确注记该簇**可能包含早期胸腺祖细胞（early thymocyte progenitors）**[r1]
- **Position**: 位于 HSC/MPP → 淋巴分支的出口，与 NK/ILC 分支（[[fetal_nk_ilc_precursor]]）同层；`CD3D` 阳性将其与 NK/ILC 前体分开[r1]

### Homo sapiens · Liver (fetal / 12–14 PCW)
- **RNA** (`10x 3' v2 scRNA-seq`): *inherits Liver (fetal / 7–8 PCW)* + +TRDC[r1], +TRAC[r1], -GZMB[r1], -PRF1[r1]
- **Immature cytotoxic status**: 表达 `TRDC`/`TRAC` 但**不表达 `GZMB`/`PRF1`** → 未成熟（无完整细胞毒效应程序）[r1]
- **γδ 时窗**: `TRDC` 出现于 12–14 PCW = γδ T 细胞的胸腺播种窗口[r1]

### Homo sapiens · Liver (fetal / 15–17 PCW)
- **RNA** (`10x 3' v2 scRNA-seq`): *inherits Liver (fetal / 12–14 PCW)* + -TRDC[r1], +TRAC[r1]
- **γδ→αβ switch**: **15–17 PCW 时 `TRDC` 缺席**，与「γδ 先于 αβ 的顺序性胸腺播种（sequential thymic seeding）」一致[r1]

### Homo sapiens · Liver (fetal / PID gene density)
- **IUIS inborn-error-of-immunity (PID) reference**: 全数据集检出 **315/354 个 IUIS PID 基因**，而**早期淋巴/T 淋巴细胞簇的信息密度最高**（作为儿童免疫缺陷的参考蓝图）[r1]

<!-- merged from t_cell_development_chromatin_atac_cluster12_5_gata3 -->
### Mus musculus · Thymus / lymphoid samples (normal, adult 8-week male C57BL/6J)
- **Chromatin** (`sci-ATAC-seq`, combinatorial indexing): **簇 12.5 判为 T-cell development**；判别依据 = **DA 位点最少（359）** + **GATA3 motif highly influential**[r2]
- **「DA 位点最少」的读法**：本图谱 89% 的 436,206 个位点在 ≥1 簇中 DA（FDR 1%），39%（167,981）为簇限制性，其中 55% 限于单一簇 —— 12.5 的 **359** 是全 85 簇中**DA 位点最少的簇**，即其**染色质轮廓与其余簇的差异度最小**（更接近「未分化/共用」的基线态）[r2]
- **GATA3 motif 的语境**：Basset CNN 每簇独立训练（600 first-layer filter；278 个经 TomTom 匹配已知 motif；filter ablation + per-cell aggregate motif score）；**GATA3 filter 在本簇高度 influential**[r2]
- **同簇 12 的姊妹簇**：**12.2 = regulatory T cells**（见 [[cd4_treg_tnfrsf9]]）；**12.3 = NK cells**（见 [[nk_cell]]）——同批 site/gene specificity 切分[r2]
- **Thymus 采样参数（本簇相关）**：胸腺的 per-cell minimum unique reads 是 13 组织中的**最高（1,734）**；即胸腺样本的准入深度阈值最严[r2]
- **Spatial**：无空间读出[r2]

### Mus musculus · Bone marrow · pseudotime context
- **Monocle 2 伪时序（根 + 5 分支 F1–F5）**：**淋系增集子富集到 F2**；**T 细胞的推测性分支归属为 F3**（B=F2、erythroid=F4、monocyte=F5）；`Cd3e` 活性在**根 ≈0**、仅在**单一分支**上升（与 `Cd19`、`Hbb-b1`、`Itgam` 同型）；**`Cd34` 根高、末端 ≈0（F1 除外）**——即 T 程序是**单分支上升**的[r2]
- **中性粒细胞缺如的 caveat**：`Elane+` 细胞（预计 ~37% 骨髓）未识别，疑为 FACS 中**脆弱核丢失** → 骨髓谱系覆盖率不完整[r2]

## Distinguishing

- **vs [[fetal_nk_ilc_precursor]]**: NK/ILC 前体为 `KIT+ IL7R+ RORC+` 的 ILC 端与 `NCAM1+ IL2RB+ CD7+` 的 NK 端，`CD3D` 阴性；本簇 `+CD3D`、`+JCHAIN`[r1]。
- **vs [[fetal_b_lineage_continuum_preprob_to_b]]**: B 谱系连续体为 `CD34+ SPINK2+ IGLL1+`（pre pro-B）→ `MS4A1+ CD79B+ DNTT+`（pro-B/pre-B）；本簇 `-MS4A1/-CD79B`，且 B 端 `JCHAIN` 在 pro-B/pre-B 阶段**下调**（本簇反而 `+JCHAIN`）[r1]。
- **vs 成熟 [[cd4_t_cell]] / [[cd8_t_cell]]**: 成熟 T 具完整 `CD3D/CD3E/CD3G/TRAC` + `CD4` 或 `CD8A/CD8B` 与效应/记忆程序；本簇为**胎肝前胸腺/早期**状态，无成熟亚型程序，且 12–14 PCW 时 `-GZMB/-PRF1`[r1]。

<!-- merged from t_cell_development_chromatin_atac_cluster12_5_gata3 -->
- **vs [[cd4_treg_tnfrsf9]]**：Treg 以 `Foxp3`/`Il2ra` 程序 + site/gene specificity 判别；12.5 以**最少 DA 位点 + GATA3 motif** 判别 —— **GATA3 主导不等于 Treg**，也不得用本页作 `Foxp3` 证据[r2]
- **vs [[nk_cell]]**：NK 侧为细胞毒/`Ncr1` 程序；12.5 为未成熟 T 程序，两者在同一簇 12 内被 site/gene specificity 分开[r2]
- **vs [[early_lymphoid_t_lymphocyte_gata3]]（表达层）**：表达层的胎肝前胸腺 T 以 `GATA3+ KLRB1+ CD3D+ CD7+ JCHAIN+`（7–8 PCW）→ `TRDC`/`TRAC`（12–14 PCW）→ `TRDC` 消失（15–17 PCW）刻画；本页为**成年小鼠染色质层**的 GATA3-motif 主导态。**两者仅共享 GATA3 轴**，物种、发育阶段、模态均不同，不得互证[r2]
- **vs 成熟 [[cd4_t_cell]] / [[cd8_t_cell]]**：成熟 T 具完整 `CD3D/E/G` + `TRAC` 与效应/记忆程序；本簇是**未成熟**的染色质态，且**未做成熟亚型拆分**[r2]

## Annotation Pitfalls

- **pre-thymic ≠ 已定型 T**: 7–8 PCW 簇被作者标注为**可能混有早期胸腺祖细胞**，不得据此断言「全部为胎肝原位 T 分化」；胸腺已在 ~7–8 PCW 后被播种，胎肝中的该簇可能部分为循环中的胸腺定植者[r1]。
- **`TRDC` 缺席是时窗问题，不是「γδ 不存在」**: 15–17 PCW `TRDC` 阴性只反映**该孕周窗口**的胎肝样本中 γδ 已迁出/被 αβ 取代；不可外推为整个胎儿期无 γδ T[r1]。
- **`JCHAIN` 的极性陷阱**: `JCHAIN`（IgJ）常被当作浆细胞/B 谱系标志；本簇 `+JCHAIN` 且 `-MS4A1/-CD79B`，且 B 谱系在 pro-B/pre-B 阶段 `JCHAIN` 是**下调**的 → 不得用 `JCHAIN` 单独判 B/rhabdoid 身份[r1]。
- **未成熟 ≠ 非 T**: 12–14 PCW 无 `GZMB/PRF1` 不应作为 T 细胞排除门控；该窗口的 T 本即为 immature[r1]。
- **`GATA3`/`KLRB1` 不具 T 特异性**: 二者亦见于 ILC 前体与 ILC3；判型须以 `CD3D/CD7` 与 ILC 端的 `KIT/IL7R/RORC` 对比[r1]。
- **细胞数低 + 孕周异质**: 该簇在不同孕周的组成高度不同（7–8 vs 12–14 vs 15–17），跨孕周合并统计会掩盖时窗结构[r1]。

<!-- merged from t_cell_development_chromatin_atac_cluster12_5_gata3 -->
- **「DA 位点最少」是解释歧义，不是身份标志**：359 个 DA 位点既可读作「未成熟/共用基线」，也可读作**该簇细胞数少 → 统计效力低 → DA 检出少**。作者自陈 data 稀疏、**罕见类型 power 不足**，且分析为**簇级 pseudo-bulk** —— 故「最少 DA」不能单独支撑「发育早期」的解读[r2]
- **GATA3 非 T 特异**：GATA3 motif 亦为 NK/ILC 与 Th2 程序的轴；且在表达层 [[early_lymphoid_t_lymphocyte_gata3]] 的说明中，`GATA3`/`KLRB1` 亦见于 ILC3 —— 单以 GATA3 不得判 T[r2]
- **Basset motif score ≠ TF 表达**：per-cell aggregate motif score 衡量**可及序列的基序负荷**，不是 `Gata3` 转录本丰度；与表达层不一致时不得互相否证[r2]
- **簇编号不可跨数据集搬运**：`12.5` 是 Cusanovich 2018 迭代 subclustering 的**体系内编号**；任何跨图谱引用（含 Tabula Muris 胸腺簇 0/3/4）**必须写全体系名**[r2]
- **标签为 preliminary**：作者明确 85 簇注释为 **preliminary / resolution-dependent**；7 簇 probable collisions、9 簇 unknown[r2]
- **类失衡组织上的跨图谱转移不可靠**：ATAC→RNA 的 KNN label transfer 在**胸腺这类类失衡组织**上明确不可靠（见 [[scatac_scrna_knn_label_transfer_integration]]）——本簇与胸腺表达图谱的对应须谨慎[r2]

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47
- [r2] Cusanovich, D. A., Hill, A. J., Aghamirzaie, D., Daza, R. M., Pliner, H. A., Berletch, J. B., ... & Trapnell, C. (2018). A single-cell atlas of in vivo mammalian chromatin accessibility. Cell, 174(5), 1309-1324. | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **来源**: [[popescu2019_human_fetal_liver_haematopoiesis]]（14 例胎肝 6–17 PCW，10x 3' v2；SMART-seq2 1,206 板选细胞用于全长/形态验证）。
- **谱系挂接**: `parent: t_cell`（胸腺依赖 T 谱系的胎肝早期前体；`CL:0000827` = pro-T cell 锚点）。
- **代表性基因**: `GATA3`, `KLRB1`, `CD3D`, `CD7`, `JCHAIN`, `TRDC`, `TRAC`；阴性判据 `GZMB`, `PRF1`（12–14 PCW 时窗）。
- **转化意义**: 该簇为 **IUIS PID 基因信息密度最高**的细胞状态 → 儿童原发性免疫缺陷的白血病/免疫缺陷参照。
- 关联：[[fetal_nk_ilc_precursor]]、[[fetal_b_lineage_continuum_preprob_to_b]]、[[fetal_liver_hsc_mpp_central_node]]。

<!-- merged from t_cell_development_chromatin_atac_cluster12_5_gata3 -->
- **Context page**：[[sci_atac_mouse_cell_atlas_cusanovich2018]]；**Assay**：[[sci_atac_seq_polyploid_nucleus_workflow]]。
- **核心数字**：簇 12.5 = **359 DA sites（85 簇最少）** · **GATA3 motif highly influential** · 胸腺 per-cell min unique reads **1,734（最高）** · 淋系增集子 → **F2**，T 分支推测为 **F3**。
- **粒度**：`granularity: cell_state` —— `parent: early_lymphoid_t_lymphocyte_gata3` 借用 `CL:0000827`（pro-T）本体锚点；本页记录**染色质状态**，**不表示**与胎儿胎肝前胸腺表达态等价。
- **汇聚点（待验证）**：GATA3 轴与 [[early_lymphoid_t_lymphocyte_gata3]] 汇聚，但**模态/物种/发育期三重不同**；与 Tabula Muris 胸腺簇的收敛须先经 label transfer 校验（且胸腺为类失衡组织，转移可靠性弱）[r2]
- **Conflict status**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[early_lymphoid_t_lymphocyte_gata3]], [[cd4_treg_tnfrsf9]], [[nk_cell]], [[pseudotime_enhancer_branch_hematopoiesis_f1_f5]], [[basset_cnn_tf_motif_filter_grammar_per_cluster]], [[scatac_scrna_knn_label_transfer_integration]]
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `t_cell_development_chromatin_atac_cluster12_5_gata3` (`T-Cell Development Chromatin State — Cluster 12.5 (fewest DA sites; GATA3 motif highly influential)`) into `early_lymphoid_t_lymphocyte_gata3` with lossless `[rN]` preservation.
