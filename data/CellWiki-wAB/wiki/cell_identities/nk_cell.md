---
id: nk_cell
type: cell_identity
granularity: cell_type
title: Natural Killer (NK) Cell
aliases:
- NK cell
- Natural killer lymphocyte
- nk_cell_chromatin_atac_cluster12_3
- NK Cell Chromatin State — T/NK Cluster 12.3 (site/gene specificity scores)
- cluster 12.3
- Louvain subcluster 12.3 (sci-ATAC mouse atlas)
- NK cluster 12.3
- NK细胞染色质簇 12.3
cl_id: CL:0000623
parent: immune_cell
confused_with:
- cd8_t_cell
- t_cell
- cd4_treg_tnfrsf9
- early_lymphoid_t_lymphocyte_gata3
core_signature:
  rna:
    pos:
    - GNLY
    - NKG7
    - KLRD1
    - KLRF1
    - NCR1
    - NCAM1
    - Klrb1c
    neg:
    - CD3D
    - CD3E
    - TRAC
    - Foxp3
  protein:
    pos:
    - CD56
    - CD16
    neg:
    - CD3
  chromatin:
    motifs:
    - EOMES
    - TBX21
---

# Natural Killer (NK) Cell

> Innate cytotoxic lymphoid cell (`CD3- CD56+`) mediating MHC-unrestricted killing via perforin/granzymes and Fc-receptor (`CD16`) ADCC.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +GNLY[r1], +NKG7[r1], +KLRD1[r1], +KLRF1[r1], +NCR1[r1], +NCAM1[r1], +FCGR3A[r1], -CD3D[r1], -CD3E[r1], -TRAC[r1]
- **Protein** (`CITE-seq/mIHC`): +CD56[r2], +CD16[r2], -CD3[r2]
- **Chromatin** (`scATAC`): motif:EOMES[r1], motif:TBX21[r1]

<!-- merged from nk_cell_chromatin_atac_cluster12_3 -->
### Mus musculus · Spleen / lymphoid-rich samples (normal, adult 8-week male C57BL/6J)
- **Chromatin** (`sci-ATAC-seq`, combinatorial indexing): 簇 **12.3 判为 NK cells**，判别依据为 **site/gene specificity scores**[r4]
- **姊妹簇对照（同一簇 12 内）**：**12.2 = regulatory T cells**（见 [[cd4_treg_tnfrsf9]]）；**12.5 = T 细胞发育**（DA 位点最少 = **359**；**GATA3 motif** 高度 influential，见 [[early_lymphoid_t_lymphocyte_gata3]]）——三者在同一迭代 subclustering 体系下分离[r4]
- **簇 12 的解剖学分母（caveat）**：簇 12 是从**全部 13 组织 81,173 核**混合聚类后迭代细分得到；本图谱**未按组织拆分淋巴亚簇**（与内皮 9/9 组织偏置形成对照），因此 12.3 的「组织来源」不是该簇的判别维度[r4]
- **遗传度富集语境**：**自身免疫（lupus、celiac、Crohn's）→ leukocytes**；**IgA deficiency → T 细胞簇**；**哮喘/过敏性鼻炎 → 12.1/12.2**（**未**报到 12.3）——即 NK 簇在本图谱的 405 性状扫描中**未被点为富集簇**[r4]
- **数据稀疏性**：全部分析基于**簇级 pseudo-bulk**（per-cell unique reads 中位数 8,743–23,456）；**仅有常见细胞类型有统计效力**，罕见类型 power 不足[r4]
- **Spatial**：无空间读出[r4]

## Distinguishing

- vs cytotoxic [[cd8_t_cell]]: strictly `-CD3D/-CD3E/-TRAC` (protein `-CD3`) while expressing `+KLRF1/+NCR1/+NCAM1(CD56)/+FCGR3A(CD16)`[r1,r2].
- Major subsets: `CD56bright CD16-` cytokine-producing vs `CD56dim CD16+` (`FCGR3A+ FGFBP2+`) cytotoxic NK[r2].

<!-- merged from nk_cell_chromatin_atac_cluster12_3 -->
- **vs [[cd4_treg_tnfrsf9]]**（姊妹簇）：同属簇 12；Treg 侧为 `Foxp3`/`Il2ra` 程序，NK 侧为细胞毒/`Ncr1`-类程序。**本图谱未发布两簇的 marker 基因表**，故本页不得作为 `NCR1/NKG7` 表达证据[r4]
- **vs [[early_lymphoid_t_lymphocyte_gata3]]**：12.5 以 **GATA3 motif influential + 最少 DA 位点（359）** 定义为未成熟/胸腺 T 程序；NK 侧的判别不含 GATA3 主导[r4]
- **vs [[nk_cell]]（表达层）**：表达层门控为 `+GNLY +NKG7 +KLRD1 +KLRF1 +NCR1 +NCAM1`、`-CD3D/-CD3E/-TRAC`（蛋白 `-CD3`）；本页为**染色质层**（site/gene specificity），两者**未经本图谱对齐验证**（sci-ATAC 无表达再读）[r4]
- **vs [[cd8_t_cell]]**：细胞毒基因（`NKG7`/`GNLY`）在 CD8+ T 与 NK 间共享，判别须依 `CD3` 轴；本图谱中 T/NK 同处簇 12，说明**染色质层也把二者放在同一大簇内**，靠亚簇分开[r4]

## Annotation Pitfalls

- **粗粒度大簇 + 亚簇判别的双重不确定**：85 簇来自「30 个 Louvain 主簇 → 迭代 subclustering」；**12.3 是「簇 12 的第三次切分」结果**，其稳定性依赖 subclustering 的 resolution 选择——作者明确声明注释为 **preliminary / resolution-dependent**[r4]
- **69/85 有限赋值**：51 个由 marker activity，12 个由 classifier（在 marker-associated cells 上训练）；**7 个 probable collisions/mixtures**、**9 个 unknown** —— 簇 12 的亚簇是否全部落在 69 之内，须逐簇核对
- **纯染色质模态 = 无表达校验**：不存在 ambient RNA 问题，但**启动子可及性 dropout** 真实存在；单个位点不可及 ≠ 该基因在 NK 中失活[r4]
- **「未富集」不等于「无遗传度」**：12.3 未出现在本图谱的 405 性状富集名单中；作者自陈稀疏数据下**罕见类型 power 不足**，且 LDSC 是**簇级可及染色质**的遗传度集中度，非细胞水平的因果[r4]
- **组织维度缺失**：与内皮（9/9 subcluster 组织偏置）不同，淋巴侧在本图谱中**未按组织拆分**，故 12.3 **不能**提供「NK 的组织特异性染色质」结论[r4]

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Cusanovich, D. A., Hill, A. J., Aghamirzaie, D., Daza, R. M., Pliner, H. A., Berletch, J. B., ... & Trapnell, C. (2018). A single-cell atlas of in vivo mammalian chromatin accessibility. Cell, 174(5), 1309-1324. | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000623`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: nk_cell`.

<!-- merged from nk_cell_chromatin_atac_cluster12_3 -->
- **Context page**：[[sci_atac_mouse_cell_atlas_cusanovich2018]]；**Assay**：[[sci_atac_seq_polyploid_nucleus_workflow]]。
- **跨图谱接口**：**PCA on combined scRNA-seq expression + sci-ATAC gene activity scores** + **KNN label transfer**（scRNA 参考：Han et al. 2018；Tabula Muris）——见 [[scatac_scrna_knn_label_transfer_integration]]；**类失衡组织（如胸腺）上不可靠**，且**跨研究细胞比例不一致**（肾一致，肺与脑差）[r4]
- **簇 12 的判据口径**：site/gene specificity scores（本图谱对淋巴亚簇的专属切分准则）；簇 12.5 的 **359** 个 DA 位点是全 85 簇中**最少**者。
- **粒度**：`granularity: cell_state` —— `parent: nk_cell` 借用 `CL:0000623` 本体锚点；本页为**染色质状态**层，**不表示**与表达层 NK 亚型（`CD56bright CD16-` vs `CD56dim CD16+`）等价。
- **Conflict status**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[nk_cell]], [[cd4_treg_tnfrsf9]], [[early_lymphoid_t_lymphocyte_gata3]], [[cd8_t_cell]], [[scatac_scrna_knn_label_transfer_integration]]
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `nk_cell_chromatin_atac_cluster12_3` (`NK Cell Chromatin State — T/NK Cluster 12.3 (site/gene specificity scores)`) into `nk_cell` with lossless `[rN]` preservation.
