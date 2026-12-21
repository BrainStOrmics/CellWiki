---
id: alveolar_macrophage_chromatin_atac_pparg
type: cell_identity
granularity: cell_state
title: Alveolar Macrophage Chromatin State — Lung-Exclusive, PPARG-Activity-High
aliases: [alveolar macrophage chromatin cluster, Pparg-high macrophage cluster (sci-ATAC mouse atlas), 肺泡巨噬细胞染色质簇]
cl_id: CL:0000583
parent: alveolar_macrophage_cd69_resident
confused_with: [microglia_chromatin_atac_sall1_brain_exclusive, tissue_macrophage_chromatin_atac_heart_liver_kidney_mertk, monocyte_chromatin_atac_bone_marrow]
core_signature:
  chromatin:
    motifs: [PPARG, SPI1]
  rna:
    pos: [Pparg, Siglecf, Pparg]
    neg: [Sall1, Mertk_high]
---

# Alveolar Macrophage Chromatin State — Lung-Exclusive, PPARG-Activity-High

> 小鼠 sci-ATAC 图谱的**6 个髓系染色质簇**中**唯一的肺独占者**：以 **`Pparg` activity-high** 定义。本图谱的核心发现之一是——**髓系染色质轮廓总体跨组织共享**，而**肺泡巨噬（`Pparg`）与微胶质（`Sall1`）是两个例外**；这与**内皮**（9/9 亚簇全部组织偏置，见 [[tissue_biased_endothelium_chromatin_specialization]]）形成鲜明对比[r1]

## Contexts

### Mus musculus · Lung (normal, adult 8-week male C57BL/6J)
- **Chromatin** (`sci-ATAC-seq`, combinatorial indexing): 肺泡巨噬簇为**肺独占（lung-exclusive）**，由 **`Pparg` activity-high** 定义；'sci-ATAC 的簇注释以 **gene activity score**（Cicero promoter + 协同可及 cis-元件）驱动[r1]
- **髓系 6 簇的分工（同批对照，本页为核心）**：
  - 肺泡巨噬：**lung-exclusive**，`Pparg`-hi（**本页**）
  - 微胶质：**brain-exclusive**，`Sall1`-hi（见 [[microglia_chromatin_atac_sall1_brain_exclusive]]）
  - 单核细胞：**多来自骨髓**，`Cd24a` / `Vegfa` / `Cd62`（见 [[monocyte_chromatin_atac_bone_marrow]]）
  - 组织巨噬：**心 / 肝 / 肾**，`Mertk`（见 [[tissue_macrophage_chromatin_atac_heart_liver_kidney_mertk]]）
  - 其余（DC 侧等）在本图谱中跨组织共享
- **与内皮的对照（用于判别组织特异性的尺度）**：内皮重聚类给出 **9 个亚簇**，9/9 均组织偏置（>50% 单组织），**5/9 >90%**；**脑与肾内皮完全分离**，**肺分到 2 个、肝 2 个、心 3 个**亚簇。即：**内皮 = 高度组织特化**，**髓系 = 大多组织共享（2 例外）**[r1]
- **数据规模**：104,039 核初始 → 去双胞 → **81,173** 核纳入聚类；**436,206** accessible sites；30 主簇 → 迭代 subclustering → **85 染色质 pattern**；**69/85** 已赋值（51 marker activity + 12 classifier）[r1]
- **Spatial**：无空间读出（`Pparg` activity 为染色质层推断；肺原位定位须依赖外部空间数据）[r1]

## Distinguishing

- **vs [[microglia_chromatin_atac_sall1_brain_exclusive]]**：髓系的**另一个组织独占簇**，轴为 **`Sall1`**（脑独占）；二者构成「髓系组织特化的两个例外」，且**脑独占的微胶质是 AD 遗传度最强的簇**（见下）[r1]
- **vs [[tissue_macrophage_chromatin_atac_heart_liver_kidney_mertk]]**：后者为**心/肝/肾**的 `Mertk`-可及巨噬簇，是**跨组织共享**的；本簇为**肺独占**。**不得**把 `Mertk` 与 `Pparg` 当作同一「组织巨噬」标签的两种写法[r1]
- **vs [[monocyte_chromatin_atac_bone_marrow]]**：单核簇来源以**骨髓**为主（`Cd24a`/`Vegfa`/`Cd62`）；本簇为成熟驻留肺泡巨噬程序（`Pparg`），二者在髓系 6 簇中分属不同簇[r1]
- **vs 表达层 [[alveolar_macrophage_cd69_resident]]**：表达层以 `CD69`-high 驻留签名 + 「仅从肺回收」判定，且作者自陈 `CD69` 可能为**离体（egress）诱导**；本页为**染色质层**（`Pparg` activity），两者**未经本图谱对齐验证**（sci-ATAC 无表达再读）[r1]
- **PPARG 非肺特异**：`Pparg` 亦为脂肪细胞主控 TF，且在**肝、肠上皮、肾上皮**中 **PPAR motif filter** 同样 influential —— `PPAR` 基序在本图谱中是**代谢上皮/脂肪轴的共享语法**，`Pparg` activity 单独**不足以**判肺泡巨噬[r1]

## Annotation Pitfalls

- **「lung-exclusive」= 来源组织占比，不是功能独占 claim**：本簇的肺独占性由**细胞来源组织统计**判定（与内皮 subcluster 的「>50%/>90% 单组织」同一口径）；它**不等于**该簇的染色质程序在其他器官完全不可及[r1]
- **髓系「组织共享」的结论限定于 6 个髓系簇**：作者表述为 myeloid profiles are **largely tissue-shared EXCEPT** 肺泡巨噬（`Pparg`）与微胶质（`Sall1`）；**不得**外推为「髓系完全不组织特化」[r1]
- **Basset motif score ≠ TF 表达**：`Pparg` activity / PPAR filter 权重衡量**可及序列的基序负荷**，不是 `Pparg` 转录本丰度；与表达层不一致不得互相否证[r1]
- **数据稀疏 → 簇级 pseudo-bulk**：只有**常见细胞类型有统计效力**；罕见髓系群（如 DC 亚群）在 85 簇体系下的分辨受限；作者声明标签 **preliminary / resolution-dependent**[r1]
- **7 簇 probable collisions/mixtures**：本图谱有 7 个簇被判为**可能的混样/碰撞**、9 个 unknown —— 髓系内部尤其须核对是否属此类（DC/巨噬边界、双胞混入）[r1]
- **纯染色质模态无 ambient RNA 问题，但有启动子 dropout**：单个位点不可及 ≠ 基因失活[r1]
- **遗传度富集是簇级可及染色质的集中度**：**AD 遗传度最强在微胶质、NOT 神经元**；哮喘/过敏性鼻炎 → T 细胞亚簇 12.1/12.2（**未**报到本簇）；「无富集 ≠ 无遗传度」[r1]

## References

- [r1] Cusanovich, D. A., Hill, A. J., Aghamirzaie, D., Daza, R. M., Pliner, H. A., Berletch, J. B., ... & Trapnell, C. (2018). A single-cell atlas of in vivo mammalian chromatin accessibility. Cell, 174(5), 1309-1324. | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **Context page**：[[sci_atac_mouse_cell_atlas_cusanovich2018]]；**Assay**：[[sci_atac_seq_polyploid_nucleus_workflow]]（split-pool combinatorial indexing）。
- **肺样本深度语境**：13 组织 per-cell min unique reads 为 **656（骨髓）–1,734（胸腺）**；median 为 **8,743（小脑）–23,456（前额叶皮层）**；post-filtering 细胞产出 **2,278（小脑）–9,996（肺）** —— 肺是本图谱**产出最高的组织**[r1]
- **组织特异性对照轴（本页的引用价值）**：内皮的 **9/9 亚簇组织偏置** vs 髓系的 **2/6 例外（本簇 + 微胶质）** 是本图谱中**唯一**能直接对比「同一图谱、同一分析口径」下两种组织特化程度的evidence pair → 见 [[tissue_biased_endothelium_chromatin_specialization]]。
- **粒度**：`granularity: cell_state` —— `parent: alveolar_macrophage_cd69_resident` 借用 `CL:0000583`（alveolar macrophage）本体锚点；本页为**染色质状态**层，**不表示**与表达层 CD69-high 驻留签名等价。
- **Conflict status**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[alveolar_macrophage_cd69_resident]], [[microglia_chromatin_atac_sall1_brain_exclusive]], [[tissue_macrophage_chromatin_atac_heart_liver_kidney_mertk]], [[monocyte_chromatin_atac_bone_marrow]], [[tissue_biased_endothelium_chromatin_specialization]], [[basset_cnn_tf_motif_filter_grammar_per_cluster]]