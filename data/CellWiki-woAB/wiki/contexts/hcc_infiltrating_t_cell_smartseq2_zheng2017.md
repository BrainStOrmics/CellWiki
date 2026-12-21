---
id: hcc_infiltrating_t_cell_smartseq2_zheng2017
type: context
title: HCC Infiltrating T Cell Smart-Seq2 Atlas (Zheng 2017)
species: Homo sapiens
tissue: Liver
uberon_id: UBERON:0002107
aliases: [Zheng 2017 HCC T cell atlas, HCC T cell Smart-Seq2 atlas, hcc.cancer-pku.cn]
conditions: [hcc, chronic_hbv, normal_adjacent_liver, peripheral_blood]
---

# HCC Infiltrating T Cell Smart-Seq2 Atlas (Zheng 2017)

> 肝癌（HCC）浸润 T 细胞的 plate-based Smart-Seq2 图谱：6 例 treatment-naive 患者（5/6 HBV⁺）、**外周血 / 肿瘤 / 癌旁正常肝**三部位配对取样、**4,128 细胞**（post-QC）、**3,792 对 productive αβ TCR**，分出 **11 个 T 细胞簇（5 CD8⁺ + 6 CD4⁺）**。核心贡献是 **CD8 耗竭的局部肿瘤内起源**、**GZMK⁺ 过渡枢纽**、**CD4 双命运分叉（CXCL13⁺ vs GNLY⁺）**、**tumor-Treg / exhausted-CD8 共享基因程序**，以及 **LAYN** 的免疫抑制功能与 HCC 预后。

## Study Design / Assay Frame

- **Cohort**：6 例未治疗 HCC（4M/2F；26–64 岁，中位 49；stage I=3、II=1、IVB=2）；**5/6 为 HBV⁺**（仅 P1202 为 HBV⁻）；无既往化疗/放疗[r1]
- **Tissue sampling**：外周血 + 肿瘤 + 癌旁正常肝（距瘤 ≥2 cm）；**P0508 另取肿瘤–正常交界**；P1202 与 P0205 仅取肿瘤 + 血[r1]
- **Cell sorting（3 门）**：`CD3⁺CD8⁺`（CD8 T）、`CD3⁺CD4⁺CD25⁻`（辅助 T）、`CD3⁺CD4⁺CD25ʰⁱ`（top 4% 门，Treg 富集）[r1]
- **Sequencing**：Smart-Seq2（P1202 用 Tang2010 方案）；**5,063 个单细胞**，约 1.29M uniquely mapped read pairs/细胞；**质控后 4,128 细胞**（其中 4,070 来自 HBV⁺ 患者）；**4,032 细胞获得组装 TCR**，**3,792 具 ≥1 条 paired productive α–β TCR**（TraCeR）[r1]
- **Genomics**：肿瘤 bulk exome + RNA-seq（CNV 与体细胞突变；HCC 一致谱）[r1]
- **Histology / spatial**：CD3、CD4、CD8、FOXP3 IHC + **Opal 多重 IHC**（肿瘤核心 vs 外皮质）[r1]
- **Analytics**：per-patient 中心化表达 → top variable genes → **modified SC3**（Spearman 距离、Laplacian 特征向量、k-means consensus）；cell-cycle 影响以 ScLVM 评估（4 例为 4.5–13.6% 方差；P0205 为 37.7%）；**Monocle 2** 拟时序，并由 EMBEDDR、SCORPIUS、TSCAN 佐证；**克隆定义 = identical paired α–β**，expanded clone = 同一 pair 在某一 cell population 内 ≥3 细胞[r1]
- **Functional work**：健康供者 PBMC anti-CD3/anti-CD28 活化、LAYN FACS、逆转录病毒 LAYN 过表达 + IFNγ ELISA[r1]
- **Validation / resource**：**TCGA-LIHC**（SLC4A10、LAYN、PHLDA1、SNAP47、CCR8）；在线资源 `http://hcc.cancer-pku.cn`[r1]
- **Caveat（队列级）**：n=6（TCR 分析仅 5 例 HBV⁺）；P1202 为 3′ 偏倚 Tang2010、无 TCR 组装、无 bulk 外显子/转录组；Treg 为**事后转录组定义**（CD25ʰⁱ 分选不纯）；HBV⁺ 癌旁肝中 similar clones **未**富集 → 反对 HBV 抗原驱动扩增，但外周 LN 扩增/迁移未被正式排除；C4/C8/C10 的 cell-cycle 亚簇（62 细胞）已从 t-SNE/DEG 分析剔除[r1]

## Spatial Compartments

- **Tumor core（肿瘤核心）**：[[cd4_t_treg_ctla4_tumor_enriched]] 被**保留**在核心，[[cd8_t_exhausted_layn]] 克隆扩增；Opal 多重 IHC 显示核心内 **CD8⁺ 细胞远少于外皮质** → CD8 浸润效率低下、核心免疫抑制（详见 [[tumor_core_cd8_exclusion_opaI_hcc]]）[r1]
- **Tumor outer cortex / 交界带（P0508）**：CD8⁺ 相对富集，是肿瘤–正常界面的浸润前缘[r1]
- **Adjacent normal liver（癌旁正常肝，≥2 cm）**：[[cd8_t_mait_klrb1]]（SLC4A10⁺ MAIT）**主导**，肿瘤内显著减少[r1]
- **Peripheral blood**：naive 极（[[t_cd8_naive_lef1]]、[[cd4_t_naive_ccr7_se11_tcf7]]）、[[cd8_t_emra_cx3cr1_blood_restricted]] 与 [[cd4_t_peripheral_treg_ccr7_foxp3]] 为主；**肿瘤内克隆扩增细胞 ~30% vs 血/癌旁 ~10%（p<0.05）**[r1]

## Cell Roster

> 11 个簇：**5 CD8⁺（C1–C5）+ 6 CD4⁺（C6–C11）**。簇名为 one-shot 命名，`id` 已去前缀，原簇标签收入各页 `aliases`[r1]。

### CD8⁺ compartment (C1–C5)

| Zheng 簇 | 身份 | 关键 marker | 组织偏倚 | 页面 |
|---|---|---|---|---|
| C1_CD8-LEF1 | Naive CD8⁺ | LEF1, CCR7 | 血主导；CD8 拟时序起点 | [[t_cd8_naive_lef1]] [r1] |
| C2_CD8-CX3CR1 | 效应记忆 CD8⁺ | CX3CR1, FCGR3A, FGFBP2 | 血富集；肿瘤 CD8 均值 7.75% | [[cd8_t_emra_cx3cr1_blood_restricted]] [r1] |
| C3_CD8-SLC4A10 | MAIT | SLC4A10, ZBTB16, RORC；semi-invariant TCRα（TRAV1-2/TRAJ33、/TRAJ20、/TRAJ12） | **癌旁正常肝主导；肿瘤内显著减少** | [[cd8_t_mait_klrb1]] [r1] |
| C4_CD8-LAYN | 终末耗竭 CD8⁺（TTC） | CTLA4, PDCD1, HAVCR2, LAYN, ENTPD1, TIGIT, TNFRSF9, CD27, PHLDA1, SNAP47, MYO7A, WARS, CXCL13, DUSP4；GZMK⁻ | 肿瘤主导；**肿瘤 CD8 最大组分（均值 42.6%）** | [[cd8_t_exhausted_layn]] [r1] |
| C5_CD8-GZMK | 过渡态（effector→exhausted） | GZMK, PDCD1, DUSP4, TIGIT（modest）；GZMB/GNLY/KLRG1 低于真 effector | 肿瘤 CD8 均值 35.17%；**过渡枢纽** | [[cd8_t_gzmk_tex_transitional]] [r1] |

- **Tumor CD8 composition（均值）**：exhausted **42.6%** · GZMK **35.17%** · CX3CR1 effector **7.75%**[r1]
- **CD8⁺FOXP3⁺ "regulatory-like"**：罕见、仅见于肿瘤的耗竭-TTC 亚群（FOXP3/CTLA4/TNFRSF18/9 **且** PRF1/GZMA/NKG7），与 FOXP3⁻ exhausted CD8⁺ **共享 TCR**，血与癌旁缺失，IHC 验证 → [[cd8_t_foxp3_regulatory_like_exhausted]] [r1]
- **Exhaustion signature**：**82 基因**（exhausted vs non-exhausted TTC）；其中 **22 个**与 tumor-Treg 共享（含 CTLA4、TIGIT）→ [[tumor_treg_exhausted_cd8_shared_gene_program]] [r1]

### CD4⁺ compartment (C6–C11)

| Zheng 簇 | 身份 | 关键 marker | 组织偏倚 / 命运 | 页面 |
|---|---|---|---|---|
| C6_CD4-CCR7 | Naive CD4⁺ | SELL, TCF7, CCR7 | 血主导；CD4 拟时序主干一端 | [[cd4_t_naive_ccr7_se11_tcf7]] [r1] |
| C7_CD4-FOXP3 | 外周 Treg（PTR） | FOXP3 | 主要来自 CD4⁺CD25ʰⁱ 血内 Treg；**克隆富集弱** | [[cd4_t_peripheral_treg_ccr7_foxp3]] [r1] |
| C8_CD4-CTLA4 | 肿瘤 Treg（TTR） | FOXP3, CTLA4（更高）, TNFRSF9/18/4, TIGIT, CCR8, LAYN, RGS1, STAT3, PTPN22 | 肿瘤富集；**克隆富集** | [[cd4_t_treg_ctla4_tumor_enriched]] [r1] |
| C9_CD4-GZMA | Th1 样辅助 | GZMA, CCL5, CXCR6, TBX21, CXCR3 | CD4 拟时序主干；与 C10、C11 共享 TCR | [[cd4_t_gzma_th1_like_helper]] [r1] |
| C10_CD4-CXCL13 | 耗竭 CD4⁺ | CXCL13, PDCD1, CTLA4, TIGIT | 与 C9 共享 TCR，与 C8 少量共享 | [[cd4_t_cxcl13_th1_tfh_mixed]] [r1] |
| C11_CD4-GNLY | 细胞毒 CD4⁺ | NKG7, GNLY, GZMB | 与 C10 **无共享 TCR** → 独立分叉命运 | [[cd4_t_temra_gnly]] [r1] |

- **Tumor Treg signature**：**401 基因**（limma moderated t，adj. p<0.01，FC≥2）—— FOXP3、CTLA4、TNFRSF18、TNFRSF4、CCR8；与已发表 melanoma/breast/colon/lung Treg signature 重叠 **p<2e-85**，31/33 shared genes 被恢复，**146 个数据集独有基因**（RGS1、STAT3、PTPN22）[r1]
- **Treg 为数字定义**：因 CD25ʰⁱ 分选不纯，Treg 事后按 signature 判定 —— 这是该数据集的**注释硬约束**（见 Annotation Pitfalls）[r1]

## Lineage / Clonal Structure (TCR-based)

- **CD8 轨迹**：C1_LEF1（naive）→ C2_CX3CR1（Tem）→ **C5_GZMK** → C4_LAYN（exhausted，拟时序最晚）[r1]
- **TCR 共享（61 个跨簇 pair）**：**30 对 C2↔C5**、**20 对 C5↔C4**，其余 ≤5 → **C5_GZMK 为过渡枢纽**（C2 的 18% TCR 与 C5 共享；C4 的 31% 与 C5 共享）[r1]
- **耗竭 TTC 克隆起源**：**37%** 的 C4 clone 与其他 CD8 簇共享、**31%** 与 C5 → 提示**肿瘤局部驻留起源**，而非外周招募[r1]
- **CD4 轨迹**：C6（naive）与 C9（Th1 样）构成主干；**C10_CXCL13 与 C11_GNLY 各自独立分叉**（二者无共享 TCR）[r1]
- **Tumor Treg 个体发生**：**82%（71/87）** 的肿瘤特异性 Treg clone 为唯一克隆；与 C10_CXCL13 的 TCR 共享有限 → 大部分独立发生；少量共享克隆提示 **exhausted-CD4 → iTreg 转换**的可能[r1]
- **克隆扩增**：肿瘤 CD8⁺ 约 **30%** clonal vs 血/癌旁约 **10%**（p<0.05）；non-unique clone 比例为 2–4(−5) 倍；**TTR clonal enrichment > PTR**；辅助 CD4 无同等富集；**高 clonality（>4 cells/clone）富集 exhausted cell（p<0.01）**[r1]
- **分期关联**：exhausted fraction 在晚期更高（p=0.03；exhaustion-signature 分期关联 p=0.02）[r1]

## Annotation Pitfalls

- **簇名不可跨队列搬运**：`C4_CD8-LAYN` / `C8_CD4-CTLA4` 等为 Zheng 2017 内部标签，须与 `cd8_t_exhausted_layn`、`cd4_t_treg_ctla4_tumor_enriched` 等规范 id 区分；同一 biological identity 在别处叫 `c23_CD8_Tex_LAYN`、`CD8-Tex-CXCL13` 等[r1]
- **Treg 不是「分选得到」的**：CD25ʰⁱ 门（top 4%）不纯，`C7_CD4-FOXP3` 与 `C8_CD4-CTLA4` 的划分**基于事后 signature**；任何以「CD25ʰⁱ = Treg」为前提交的本队列比例结论都需回检[r1]
- **细胞周期亚簇已剔除**：C4/C8/C10 的 cell-cycle 亚簇（共 62 细胞）被排除于 t-SNE 与 DEG 分析，故「增殖态」在该页面上结构性缺失（对比 [[cd8_t_tex_proliferative]]）[r1]
- **cell-cycle 混杂不均**：ScLVM 显示 4 例细胞周期占 4.5–13.6% 方差，而 **P0205 达 37.7%** —— 跨患者比较（尤其 P0205）须注明[r1]
- **P1202 平台不一致**：Tang2010 建库（3′ 偏倚）+ **无 TCR 组装** + 无 bulk 外显子/RNA-seq；TCR 相关统计仅用 5 例 HBV⁺[r1]
- **蛋白层验证有限**：多数表面 marker 为**转录组推断**；蛋白确认仅覆盖 **LAYN、PD-1、LAG-3、Helios/FOXP3**[r1]
- **`CD4`/`CXCL13` 等低检出风险**：分选虽富集 CD4，但 plate 数据的基因检出仍受 Smart-Seq2 深度影响；`CXCL13` 低丰度需 panel 级判定[r1]
- **癌旁 = 相对正常但有 HBV 背景**：5/6 患者的癌旁肝为 **HBV⁺ 肝炎背景**，不能当作「健康肝」对照；MAIT 减少与 exhausted 富集都需在该背景下解读[r1]
- **exhaustion signature 的口径**（详见 [[cd8_t_exhausted_layn]]）：82 基因 signature 定义为 exhausted vs non-exhausted TTC，非跨队列通用量表[r1]

## References

- [r1] Zheng, C., Zheng, L., Yoo, J.-K., Guo, H., Zhang, Y., Guo, X., ... & Zhang, Z. (2017). Landscape of infiltrating T cells in liver cancer revealed by single-cell sequencing. Cell, 169(7), 1342-1356. 10.1016/j.cell.2017.05.035 | year: 2017 | if: 45.5 | weight: 41

## Notes

- 图谱资源：`http://hcc.cancer-pku.cn`；TCGA-LIHC 为外部预后验证队列（LAYN、SLC4A10、PHLDA1、SNAP47、CCR8）[r1]
- 关联特征页：[[layn_layilin_immunosuppressive_axis_hcc]]、[[tumor_treg_exhausted_cd8_shared_gene_program]]、[[tumor_core_cd8_exclusion_opaI_hcc]]
- 与既往「Smart-Seq2 plate-based + paired TCR」图谱（如 [[crc_t_cell_lineage_tracking_zhang2018]]）方法学同源，但**癌种、分选门、患者数**不同，克隆指标不可直接比较[r1]