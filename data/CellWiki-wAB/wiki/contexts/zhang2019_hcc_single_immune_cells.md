---
id: zhang2019_hcc_single_immune_cells
type: context
title: Hepatocellular Carcinoma Single Immune Cell Landscape — 5-Site CD45+ Atlas (Zhang 2019)
species: Homo sapiens
tissue: Liver
uberon_id: UBERON:0002107
aliases:
- Zhang 2019 HCC immune atlas
- HCC 5-site CD45+ atlas
- HCC single immune cell landscape
- Zhang 2019 liver cancer immune landscape
conditions:
- hcc
- icc
- adjacent_liver
- hepatic_lymph_node
- peripheral_blood
- ascites
- treatment_naive
---

# Hepatocellular Carcinoma Single Immune Cell Landscape — 5-Site CD45+ Atlas (Zhang 2019)

> 肝癌 **CD45⁺ 免疫细胞**五部位图谱：16 例未治疗患者（**15 HCC + 1 ICC**）、配对取 **tumor / adjacent liver / hepatic lymph node（common hepatic artery LN）/ blood / ascites**，其中 3 例另取 **tumor-core vs tumor-edge**；**10x droplet（66,187 细胞）+ SMART-seq2（11,134 测序，7,099 保留）**，Harmony 整合后 **>75,000 CD45⁺ 细胞 → 37 个整合簇**，次轮再聚类为 **T 14 / NK 9 / myeloid 14** 簇。核心贡献是 **LAMP3⁺ DC 作为成熟、淋巴结迁移型的肿瘤免疫抑制 hub**、**M4-c1-THBS1 与 M4-c2-C1QA 两个肿瘤富集巨噬状态**、以及**腹水髓系细胞主要来自肿瘤（而非血液）**的来源不对称。

## Study Design / Assay Frame

- **Cohort**：16 例**未治疗**肝癌患者（**15 HCC + 1 ICC `DSD15`**）；13 男 / 3 女；中位年龄 55；**12/16 HBV⁺**[r1]
- **Tissue sampling（5 部位 + 2 亚部位）**：**tumor**、**adjacent liver**、**hepatic lymph node**（common hepatic artery LN）、**blood**、**ascites**；**DEJ08 / DEJ10 / DEJ16** 三例另取 **tumor-core 与 tumor-edge**[r1]
- **Sorting / inclusion**：**CD45⁺ 免疫细胞**（非上皮/肿瘤细胞）[r1]
- **Sequencing**：**10x Chromium droplet（66,187 细胞）** + **SMART-seq2 plate-based（11,134 测序，7,099 质控保留）**；跨平台 **Harmony 整合 → 37 个整合簇**覆盖 **>75,000 细胞** —— 见 [[harmony_sc_sn_integration_cd45_hcc_zhang2019]] [r1]
- **Second-round subclustering**：T = **14 簇**、NK = **9 簇**、myeloid = **14 簇**（2 monocyte · 4 DC · 6 macrophage · 2 mast）[r1]
- **Analytics**：**RNA velocity**（velocyto / scVelo）、**PAGA**、**线粒体突变谱系追踪（mitochondrial-mutation lineage tracing）**、**Ro/e 组织偏好**、**配体–受体（ligand–receptor）推断**、**TraCeR TCR 重建**[r1]
- **Orthogonal validation**：**多重 IHC**（PD-1 / PD-L1 / CD80 / LAMP3 / CD68 / S100A8 / SLC40A1）、**流式**（CD11C⁺LAMP3⁺）、**Transwell 迁移**、**THP-1 CRISPR-Cas9 敲除**、**体外 DC 刺激 scRNA-seq**、**体外腹水上清孵育**[r1]
- **External validation**：**TCGA-LIHC（n=366）** bulk signature 相关与生存（Cox）；跨癌种比对（肺癌 "activated DC"、乳腺癌 DC signature）[r1]
- **Caveat（队列级）**：16 例中含 **1 例 ICC**，非纯 HCC 队列；**3 例才有 core/edge 配对**；HBV⁺ 背景为主；多平台混用的表达量**不可直接比较**（见下）[r1]

## Spatial Compartments

- **Tumor core（肿瘤核心）**：[[cdc2_cd1c_fcer1a_clec10a_hcc_tumor]]、[[cdc1_clec9a_xcr1_cadm1_hcc_tumor_resident]] 与 [[macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like]] 富集；**PD-1⁺ T 细胞与 PD-L1⁺（CD80⁺）[[lamp3_dendritic_cell]] 物理并置**（多重 IHC）[r1]
- **Tumor core / 巨噬互斥格局**：IHC 上 **CD68⁺S100A8⁺**（[[macro_thbs1_s100a_vcan_mdsc_like]] 样）与 **CD68⁺SLC40A1⁺**（[[macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like]] 样）在肿瘤内**互斥分布**[r1]
- **Tumor-edge / 交界带**（3 例配对）：core 与 edge 的免疫组成差异被 Ro/e 检出；edge 可能改变 DC/巨噬亚群比例的解读[r1]
- **Hepatic lymph node（common hepatic artery LN）**：[[lamp3_dendritic_cell]] 存在于 LN；**tumor↔LN 共享线粒体突变谱系**支持组织迁移[r1]
- **Adjacent liver**：较肿瘤更接近稳定态；仍是 **HBV⁺ 炎症背景**，非健康肝对照[r1]
- **Peripheral blood**：髓系与淋巴系组成基线；**ascites 淋巴细胞主要与 blood 相似**（见 [[ascites_lymphocyte_blood_myeloid_tumor_origin_asymmetry]]）[r1]
- **Ascites（腹水）**：髓系极性由 [[macro_vcan_marco_ascites_pole]]（M4-c5-VCAN / M4-c6-MARCO）+ [[macro_thbs1_s100a_vcan_mdsc_like]]（腹水累积累积最高，p<0.001, OR=0.63）+ [[t_cd8_proliferative_mki67_gzmk]]（腹水累积，p<0.001, OR=4.63）主导[r1]

## Cell Roster

### Myeloid — DC compartment (4 簇)

| 簇 | 身份 | 关键 marker | 组织偏倚 | 页面 |
|---|---|---|---|---|
| DC-c1-CD1C | cDC2 | CD1C, FCER1A, CLEC10A | 肿瘤富集 | [[cdc2_cd1c_fcer1a_clec10a_hcc_tumor]] [r1] |
| DC-c3-CLEC9A | cDC1 | CLEC9A, XCR1, CADM1 | **肿瘤驻留**；**不**进入腹水 | [[cdc1_clec9a_xcr1_cadm1_hcc_tumor_resident]] [r1] |
| DC-c4-LAMP3 | 成熟淋巴结迁移型 DC | LAMP3, CCR7, CD80, CD83, CCL19, CCL22, CD274, PDCD1LG2, NECTIN2；ZBTB46（SMART-seq2） | **肿瘤富集 + LN**；血与腹水阴性 | [[lamp3_dendritic_cell]] [r1] |
| DCc2-FCER1A | 腹水富集 DC | FCER1A | **腹水富集** | 见 myeloid 14 簇体系 [r1] |

- **DC 侧功能读数**：DC 为**优势配体发送者**（LAMP3⁺ DC **114** 配体基因；cDC2 **82**；cDC1 **82**）；三群 DC 均经 `CD86–CD28/CTLA4`、`ICOSLG–CD28/ICOSLG–CTLA4`、`IL-15–IL-2RB/IL-2RG` 对接 Tex / 增殖 T / Treg；LAMP3⁺ DC 另有 `CD274/PDCD1LG2–PDCD1`、`CCL19–CCR7`、`CCL22–CCR4`[r1]
- **DC 与 NK 的双向轴**：`NECTIN2–CD226`（活化 cNK）vs `NECTIN2–TIGIT`（抑制 lrNK）[r1]

### Myeloid — Monocyte / Macrophage compartment (2 monocyte + 6 macrophage)

| 簇 | 身份 | 关键 marker | 组织偏倚 / 定量 | 页面 |
|---|---|---|---|---|
| M4-c1-THBS1 | MDSC-like 状态 | S100A8/A9/A12, FCN1, VCAN；**HLA-low**；TF BCL3, NR4A1, RXRA, TCF25 | 肿瘤富集；**腹水累积最高（p<0.001, OR=0.63）** | [[macro_thbs1_s100a_vcan_mdsc_like]] [r1] |
| M4-c2-C1QA | TAM-like 状态 | APOE, C1QA, C1QB, **TREM2**, **SLC40A1**, **GPNMB**；同携 M1/M2/TAM signature；TF ID3, MITF, RUNX2, MAF | **肿瘤持续存在（p<0.001, OR=0.38）** | [[macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like]] [r1] |
| M4-c5-VCAN | 腹水极性 | VCAN | **腹水富集（p=0.046）** | [[macro_vcan_marco_ascites_pole]] [r1] |
| M4-c6-MARCO | 腹水极性 | MARCO | **腹水富集（p<0.001）** | [[macro_vcan_marco_ascites_pole]] [r1] |

- **两态间的连续谱**：**diffusion map** 将 M4-c1-THBS1 与 M4-c2-C1QA 连为一条连续谱；IHC 上二者在肿瘤内互斥[r1]
- **PAGA 方向**：**M4-c1-THBS1 → M4-c5-VCAN**（腹水极性来源推断）[r1]
- **功能锚点（CRISPR-KO，THP-1）**：`GPNMB`-KO → **TNFα 降低**（LPS+IFNγ、Pam3CSK4）；`SLC40A1`-KO → **IL-23 / IL-6 / IL-12p40 降低但 IL-1β 升高** —— 见 [[gpnmb_slc40a1_tam_functional_axis_cytokine_control]] [r1]
- **预后**：M4-c2-C1QA signature 与**总生存差**相关（TCGA-LIHC，**p=0.01，Cox**）；`SLC40A1`（**p=0.033**）与 `GPNMB`（**p=0.006**）各自独立预后[r1]
- **腹水髓系为肿瘤来源**：myeloid **79.5%（2,613/3,286）** 映射至 tumor-like（vs 淋巴系 50.2% 血样）—— 见 [[ascites_lymphocyte_blood_myeloid_tumor_origin_asymmetry]] [r1]
- **腹水上清阴性结果**：体外腹水上清孵育**未**提高巨噬细胞与腹水巨噬状态的相似度 —— 见 [[ascites_supernatant_macrophage_state_negative_result]] [r1]

### Lymphoid — T cell compartment (14 簇)

| 簇 | 身份 | 关键 marker | 组织偏倚 / 定量 | 页面 |
|---|---|---|---|---|
| CD8-c1-MKI67 | 增殖型肿瘤富集 T | GZMK, GZMA, IFNG, TNF + 细胞周期 | 肿瘤富集；**腹水累积 p<0.001, OR=4.63**；TCR 克隆型与肿瘤共享 | [[t_cd8_proliferative_mki67_gzmk]] [r1] |
| CD4-c5-CXCL13 | 肿瘤滞留 CD4 T | CXCL13 | **腹水远离（OR=0.35）**；**83** 个受体基因 | [[cd4_t_cxcl13_ascites_distant]] [r1] |
| CD8-c7-PDCD1 | 耗竭 CD8（Tex） | PDCD1 + 耗竭程序 | **肿瘤富集 / 持续** | 见 T 14 簇体系 [r1] |
| CD4-c6-FOXP3 | Treg | FOXP3, IL2RA | 肿瘤富集（OR=0.47） | 见 T 14 簇体系 [r1] |
| CD4-c3-IL-7R / CD4-c4-TCF7 | 中央记忆 CD4 | IL7R / TCF7 | LAMP3⁺ DC 的 CCL19–CCR7 受者 | 见 T 14 簇体系 [r1] |
| CD8-c4-SELL / CD8-c5-GZMK / CD8-c3-CX3CR1 | 效应记忆 CD8 | SELL / GZMK / CX3CR1 | LAMP3⁺ DC 配体受者 | 见 T 14 簇体系 [r1] |

- **T 侧为优势受体表达者**：Tex **83**、CD4-c5-CXCL13 **83**、Treg **79**、增殖 T **65** 个受体基因[r1]
- **Velocity 方向**：**增殖 T → Tex**（proliferation-to-exhaustion flow）[r1]
- **Type-3 ILC**：**仅由 10x 捕获**（SMART-seq2 未捕获）[r1]

### Lymphoid — NK compartment (9 簇)

- **cNK 极**：`NK-c3-IFNG` / `NK-c4-IFNG-HSPA1A` —— **FCGR3A, CX3CR1, TBX21-hi**；受 `NECTIN2–CD226` **活化**[r1]
- **lrNK 极**：`NK-c7-CD160` / `NK-c8-CD160-HSPA1A` —— **CXCR6, EOMES-hi**；受 `NECTIN2–TIGIT` **抑制**[r1]
- **`NK-c9-MKI67`**：腹水与肿瘤**相似**（不偏向二者之一）[r1]
- **IL-15 轴**：LAMP3⁺ DC 经 `IL15` 信号对接 NK[r1]

## Annotation Pitfalls

- **跨平台表达量不可直接比较**：**20 个 SMART-seq2 细胞的基因捕获 ≈ 1,000 个 10x 细胞**；SMART-seq2 给出 **29× 更多 DEG**、**45 vs 17 个富集 GO term（p=1.12e-7）** —— 见 [[harmony_sc_sn_integration_cd45_hcc_zhang2019]] [r1]
- **稀有群体只有 10x 能救回**：整合簇 **16 / 29 / 33 / 34 / 35 / 36** 仅由 10x 捕获；以 SMART-seq2 单独建库会**系统性丢失**这些簇（含 Type-3 ILC）[r1]
- **整合前 10x 存在 CD4/CD8 混簇**：仅在 Harmony 整合后分离 —— 不要用整合前的簇名做 CD4/CD8 比例结论[r1]
- **`CLEC9A⁺` 门控会高估 cDC1**：**129 个 10x CLEC9A⁺ 细胞在整合后被重新指派为 LAMP3⁺ DC**，本身就是 cDC1→LAMP3⁺ 过渡的 droplet 证据[r1]
- **`ZBTB46` 仅在 SMART-seq2 可检**：droplet UMI 中该 TF 缺失，不可用作 DC 门控（见 [[lamp3_dendritic_cell]]）[r1]
- **组织偏好统计（Ro/e）是比值而非绝对值**：`p` 值与 OR 陈述的是**相对偏好**，不可读作细胞绝对数；腹水相关 OR（0.63 / 4.63 / 0.35）均在该框架下[r1]
- **来源映射（origin mapping）是相似度分类**：腹水髓系「79.5% tumor-like」是**转录组相似度指派**（借鉴参考来源类别），**不是**谱系追踪；与 PAGA 方向、线粒体突变谱系共同构成间接证据链[r1]
- **腹水阴性结果不证伪「局部塑造」**：腹水上清孵育为**阴性**（未提高腹水样状态相似度），但体外单因素实验不能排除体内多因子/基质-细胞接触贡献 —— 见 [[ascites_supernatant_macrophage_state_negative_result]] [r1]
- **velocity 方向无谱系验证**：`cDC1/cDC2 → LAMP3⁺ DC`、`增殖 T → Tex`、`M4-c1-THBS1 → M4-c5-VCAN` 均为 RNA velocity / PAGA 推断；LAMP3⁺ DC 的 T→LN 方向另有**线粒体突变谱系 + Transwell** 佐证[r1]
- **混合癌种**：队列含 1 例 **ICC**；ICC 与 HCC 的免疫微环境不同，「HCC 图谱」实为「原发性肝癌图谱」[r1]
- **core/edge 仅 3 例**：任何「core vs edge」结论都基于 n=3 配对[r1]
- **HBV⁺ 背景**：12/16 HBV⁺，adjacent liver **不是健康肝对照**[r1]
- **DC 亚群命名与 10x/SMART-seq2 双体系**：`DC-c1/CD1C`、`DC-c3/CLEC9A`、`DC-c4/LAMP3` 为本文标签，须与规范 id（[[cdc2_cd1c_fcer1a_clec10a_hcc_tumor]]、[[cdc1_clec9a_xcr1_cadm1_hcc_tumor_resident]]、[[lamp3_dendritic_cell]]）区分[r1]

## References

- [r1] Zhang, Q., He, Y., Luo, N., Patel, S. J., Han, Y., Gao, R., ... & Zhang, Z. (2019). Landscape and dynamics of single immune cells in hepatocellular carcinoma. Cell, 179(4), 829-845. 10.1016/j.cell.2019.10.003 | year: 2019 | if: 45.5 | weight: 42

## Notes

- 临床期相关 T 细胞图谱（同为 HCC、同为 treatment-naive、但 plate-based Smart-seq2 + 分选门）：[[hcc_infiltrating_t_cell_smartseq2_zheng2017]]（Zheng 2017）；本页为**无偏 CD45⁺ 全免疫 + 五部位**版本。
- 技术页：[[harmony_sc_sn_integration_cd45_hcc_zhang2019]]（10x × SMART-seq2 整合、稀有簇救援、129 个 CLEC9A⁺ 重指派）。
- 特征页：[[lamp3_dc_pd1_tim3_immune_hub_hcc]]（DC–T hub）、[[nectin2_cd226_tigit_nk_differential_axis]]（NK 双向）、[[gpnmb_slc40a1_tam_functional_axis_cytokine_control]]（TAM 功能锚点）、[[ascites_lymphocyte_blood_myeloid_tumor_origin_asymmetry]]（腹水来源不对称）、[[ascites_supernatant_macrophage_state_negative_result]]（阴性结果）、[[dc_maturation_migration_invitro_axis]]（体外成熟路径）。
- 本批仅覆盖上述 **context + 8 个 feature/assay** 页面；DC / 巨噬 / T / NK 各 `cell_identity` 页由同批其它页面承载，簇名已在本页 Roster 中与其双链对齐。