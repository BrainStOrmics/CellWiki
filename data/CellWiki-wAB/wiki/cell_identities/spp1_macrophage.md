---
id: spp1_macrophage
type: cell_identity
granularity: cell_type
title: SPP1+ Tumor-Associated Macrophage
aliases: [SPP1+ TAM, c64_Mph_SPP1, c45_Mph_SPP1, SPP1+ macrophage, Osteopontin+ TAM, Macro-SPP1, SPP1+ TAM (pan-cancer monocyte/macrophage atlas), Spp1+ TAM (mouse)]
cl_id: CL:0000235
parent: macrophage
confused_with: [macrophage, ccl18_macrophage, apoe_macrophage]
core_signature:
  rna:
    pos: [SPP1, MMP9, MMP12, FN1, APOC1, VEGFA, LGMN]
    neg: [CD3E, MS4A1, CLEC9A, S100A8]
  protein:
    pos: [CD68, CD163, CD206]
    neg: [CD3]
  chromatin:
    motifs: [SPI1, HIF1A]
---

# SPP1+ Tumor-Associated Macrophage

> `SPP1/MMP9`-high tumor-associated macrophage enriched in CRC tumor beds; the myeloid partner of the tumor-enriched, immunosuppressive program `NMF4` and the macrophage population with a negative therapeutic index (trend).

## Contexts

### Homo sapiens · Colon (CRC / neoadjuvant anti-PD-1)
- **RNA** (`10x 3' scRNA`): +SPP1[r1], +MMP9[r1], +MMP12[r1], +FN1[r1], +APOC1[r1], +VEGFA[r1], +LGMN[r1], -S100A8[r1], -CLEC9A[r1]
- **Tissue enrichment**: **tumor-enriched**（TME 内显著高于邻近正常黏膜）[r1]
- **Response metric** (`Ti`): **negative Ti trend** —— 丰度随治疗方向与疗效呈负向关联（作者记为 trend，未达显著）[r1]
- **Program coupling** (`NMF4`, tumor-enriched / immunosuppressive): c64_Mph_SPP1 为 NMF4 高负荷簇；NMF4 在 **CR 下降、PR 上升**（CR vs PR P=0.036；PR vs SD P=0.025；ANOVA P=0.013）[r1]
- **Compartment dynamics**: myeloid 比例为 **SD 特异升高**（major-compartment 分析），SPP1+ TAM 为该区室的主要肿瘤富集亚群[r1]

### Homo sapiens · Colon (adjacent normal, normal)
- **RNA** (`10x 3' scRNA`): 正常黏膜巨噬细胞以 c65_Mph_APOE 与 c63_Mph_CCL18 为主，`SPP1` 高表达簇比例极低[r1]

### Homo sapiens · Liver (CRLM liver metastasis, treatment-naive)
- **RNA** (`10x 5' GEX + VDJ CD45+ scRNA`, 323,444 cells / 101 samples / 17 patients): 对应簇 `c54_Mph-SPP1` — +SPP1[r4], +FN1[r4], +CLEC5A[r4], +OLR1[r4], +IL1RN[r4], +MMP19[r4], +SDC2[r4], +EMP1[r4], +FBP1[r4]
- **PhenoAligner 分型**: **M-type**（表型对齐原发肿瘤 Pri.CT）[r4]
- **功能评分**: **angiogenesis 评分最高**的巨噬细胞簇[r4]
- **解剖分布（中位频率）**: **Liv.Mets ~0.22** > CRLM 原发灶 ~0.13 > 非转移性 CRC ~0.08 > **HCC ~0.01**（`p` < 0.001）—— 肝转移灶中占比最高[r4]
- **恶性肿瘤驱动判据（而非肝驻留）**: 签名在**非转移性 CRC** 中可检出（`hM13_TAM_SPP1`），但在 **HCC 巨噬细胞中基本缺失**；在**转移性 MLN 中存在而非转移性 MLN 中缺失** → 归属为 malignancy-driven 而非 liver-resident[r4]
- **Trajectory** (`RNA velocity`): 与 `c55_Mph-MKI67` → [[macro_c1qc_phagocytic]]（`c53_Mph-C1QC`）流向并行，本簇为 TAM 二元的 angiogenesis-high 极[r4]
- **Prognosis** (`bulk`): 高 SPP1 / SPP1+ TAM 签名 → **TCGA COAD/READ 更差 OS**（log-rank `p` = 0.014）；**GSE39583 更差 RFS**；签名富集于 **CMS4 / CMS1**，非 CMS2/CMS3 —— 见 [[spp1_tam_metastasis_specific_signature]][r4]
- **正交验证**: bulk RNA-seq（**GSE14297**）、**FACS**、以及 **IHC `CD68/MARCO` 共表达**（Pri.CT 与 Liv.Mets 均检出）[r4]
- **Cohort**: [[crc_liver_metastasis_multiregion_liu2022]]（17 treatment-naive CRLM；P0410 未纳入原发-转移比较）

### Homo sapiens · Pan-cancer (tumor vs adjacent normal vs PBMC)
- **RNA** (`10x scRNA-seq` pan-cancer monocyte/macrophage atlas; 12 cancer types / 15 datasets / 135 donors / **n = 182,158 cells**; Seurat v5.0.1 + Harmony, KNN res 0.4): **SPP1 是 TAM 中表达量最高的基因**，跨癌种高于 `Gapdh`/`Actb` 等管家基因，且为本簇显著最上调、最特异的簇标志（对数倍数最大）[r5]
- **Atlas taxonomy**: 本簇即 6 个单核/巨噬谱系状态之一（`CXCL10+` / `SPP1+` / `C1QC+` / `MACRO` / `LYVE1+` / `MKI67+`；另加 `Mono-CD14`、`Mono-CD16` 两个单核区室）[r5]
- **Tissue preference** (`Ro/e` vs adjacent normal & PBMC): **tumor-enriched**（与 `CXCL10+`、`C1QC+`、`MKI67+` TAM 同列）[r5]
- **Program** (`GSVA` / `AddModuleScore`): `prog:angiogenesis`, `prog:response to hypoxia`, `prog:cell-matrix adhesion`, `prog:TGF-beta production`, `prog:negative regulation of adaptive immune response` —— 与 [r4] 的 angiogenesis-high 打分独立一致[r4,r5]
- **Inducers（实验扰动）**: 缺氧; **IL-10 → STAT3**（Stattic 阻断）; **TGF-β → SMAD3**（SIS3 阻断）; **腺苷 A2A 受体**信号（ciforadenant 抑制 TAM-SPP1）—— 见 [[spp1_tam_a2a_adenosine_signaling]][r5]
- **Clinical correlate（单细胞 + bulk）**: SPP1⁺ TAM 丰度与 **Treg 丰度正相关**、与 **CD8⁺ T 细胞共抑制评分正相关**（CRC 图谱）; **ICB 非应答 / 进展期（PD）** 患者 TAM 的 `SPP1` 更高（CRC、BRCA、RCC）; 泛癌 bulk RNA-seq 中 **16 种癌型**肿瘤 vs 正常 `SPP1` 升高（含 COAD/READ）[r5]
- **Tumor-type restriction caveat**: TAM 的 `SPP1` 在**多发性骨髓瘤及部分淋巴系肿瘤中低**，该轴在这些癌种未验证[r5]
- **Cohort**: [[pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026]]

### Mus musculus · Tumor (MC38 / LLC1 / APC-DSS, Spp1-flox × Lyz2-Cre)
- **RNA** (`10x 5' scRNA-seq`, CD45⁺ 17,659 / mix 12,298 / CD45⁻ 15,275 cells, CellRanger v6.12 / mm10): 五个巨噬簇之一（`C1qc+` / `Cxcl9+` / `Spp1+` / `Isg15+` / `Lyve1+`），本簇即 `Spp1+` 簇[r5]
- **Loss-of-function phenotype**（巨噬细胞条件敲除）: `SPP1` 缺失使 TAM 从本状态向 `Cxcl9+` 样 M1 极转移 —— +Cxcl9, +Cxcl10, +Isg15, +Nos2, +Stat1, +Irf1（见 [[spp1_ko_tam_isg_reprogramming]]）[r5]
- **Mechanism**（见 [[spp1_tam_socs1_ifng_stat1_brake_axis]]）: 胞内型 iSpp1 竞争性结合 E3 连接酶 **TRIM21**、使其脱离 **SOCS1**；SPP1 缺失 → SOCS1 泛素化降解 → p-STAT1↑ → ISG 去抑制；**分泌型/重组 Spp1 无此作用**（即非经典胞外整合素/CD44 途径）[r5]
- **TME consequence**: ↓Treg、↑IFNγ⁺ CD4⁺（Th1-like）、↑GZMB⁺ CD8⁺、↑T/NK 比例、↓髓系比例；巨噬细胞 Spp1 缺失 + anti-PD-L1 → 皮下 4/7 完全消退（见 [[spp1_tam_antibody_immune_remodeling]]）[r5]

## Distinguishing

- **vs c65_Mph_APOE ([[apoe_macrophage]])**: APOE+ 巨噬细胞属 `NMF1` 负荷簇、偏稳态/脂代谢；SPP1+ TAM 属 [[tme_program_tumor_enriched_nmf4]]，并以 `+SPP1/+MMP9/+APOC1/-APOE` 与 NMF 归属双重拆开[r1]。
- **vs c63_Mph_CCL18**: CCL18+ 巨噬细胞以 `+CCL18/+CCL13/+FN1` 的免疫调节/趋化表型为主，SPP1+ 簇为 `+SPP1/+MMP9` 的基质重塑表型；两者部分共变，本文未做交集验证[r1]。
- **vs [[macrophage]] (泛门控)**: 泛巨噬细胞 `+CD68/+C1QA/B/C/+APOE/+MRC1` 仍成立；SPP1+ 为叠加了 `+SPP1/+MMP9/+VEGFA` 的激活态，不能当作独立谱系[r1,r2]。
- **vs [[lamp3_dendritic_cell]]**: 两者同属 NMF4，但 mregDC 保留 `+FLT3/+CD11C+/-C1QA`；SPP1+ TAM 为 `+C1QA/+CD163/+CD68`、`-CLEC9A/-FLT3`[r1,r2]。
- **vs [[macro_c1qc_phagocytic]]（`c53_Mph-C1QC`）**: CRLM 图谱中的 TAM 二元对极 —— 本簇为 **angiogenesis-high / `+SPP1/+FN1/+CLEC5A/+OLR1`**，C1QC+ TAM 为 **phagocytosis-high / `+C1Q/+CXCL9/+CXCL10`**，且两者均划为 M-type；同队列中 `SPP1` 与 `C1QC` 在 C1QC+ 簇中互斥[r4]。
- **vs [[cdc2_timp1_antiinflammatory]]（`c40_cDC2-TIMP1`）**: 两者均富集于 Liv.Mets 且带 `VEGFA` 血管生成倾向，但本簇为巨噬侧 `+CD68/+CD163`，后者为 `+CD1C`、`-CD68/-CD163` 的 cDC2[r4]。
- **vs HCC 巨噬细胞 / 肝驻留巨噬细胞**（`c51_Mph-PLTP`、`c52_Mph-CXCL12`、`c48_Mph-FCN1`，N-type）：本簇在 HCC 中几乎不可检出，且 N-type 肝驻留簇以 `PLTP/LYVE1/CD5L/CETP` 定义；跨肿瘤类型频率差异（0.22 vs 0.01）是其"恶性驱动而非肝生态位"的关键证据[r4]。
- **vs [[macro_cxcl10_tumor_restricted]]（`CXCL10+` TAM）**: 泛癌 6 状态分类中两者并列（`SPP1+` vs `CXCL10+`），但方向相反 —— 本簇以 `+SPP1` 定义为免疫抑制/血管生成极，`CXCL10+` 为 IFN 相关 M1-like 极；`SPP1` 与 `CXCL10` 在六标志轴（`CXCL10/SPP1/C1QC/MACRO/LYVE1/MKI67`）上互斥[r5]。
- **vs [[macro_lyve1_resident]]（`LYVE1+`）**: 小鼠 5 簇（`C1qc+/Cxcl9+/Spp1+/Isg15+/Lyve1+`）与人类 6 状态均把两者分列；`LYVE1+` 为驻留/稳态极（`-SPP1`），本簇为肿瘤富集激活态[r1,r5]。
- **vs [[macro_c1qc_phagocytic]]（`C1QC+`）**: 泛癌 6 状态框架再次确认二者是并列的独立状态，且同属 Ro/e 肿瘤富集簇 —— 即"肿瘤富集"不能区分这对极性，须用 `SPP1`/`C1QC` 互斥拆分[r5]。

## Annotation Pitfalls

- **c64 vs c45 双标签**：本文图例中 `c64_Mph_SPP1` 与 `c45_Mph_SPP1` 分别出现在髓系与 B 谱系区段（作者图例排版不一致），为同一 SPP1+ TAM 表型的重复编号；入库时统一至本页，勿建两个兄弟页[r1]。
- **`SPP1` 的跨细胞类型污染**：`SPP1` 在成纤维细胞（c70_Fibro_FAP 等）与上皮细胞中亦高表达，存在 ambient 混淆（见 [[ambient_rna_contamination]]）；须以 `+CD68/+CD163/+C1QA` 共控[r1]。
- **负 Ti 仅为 trend**：本文 SD 组仅 n=3，且 `Ti` 为相关性指标（作者自陈），"negative Ti trend" 不应被写作显著的疗效预测因子[r1]。
- **功能归因未验证**：SPP1+ TAM 的促基质/免疫抑制功能来自 NMF4 共变与 CellChat 推断，缺乏实验扰动（作者 caveat）[r1]。
- **簇编号跨队列不通用**：`c54_Mph-SPP1`（CRLM 图谱[r4]）与本页的 `c64_Mph_SPP1` / `c45_Mph_SPP1`[r1] 是**不同聚类编号体系下的同源状态**，不可互用编号做身份锚定；三个标签均收入 `aliases`。
- **"Angiogenesis 评分最高"是签名打分（GSVA 类）**，非血管生成功能实验；CRLM 图谱[r4]未做内皮共培养/体内验证。
- **恶性肿瘤驱动结论依赖跨癌种比较**：`~0.01` 的 HCC 中位频率来自 SciBet 整合后参考集（16 患者 / 51 样本），整合批次效应与肿瘤微环境差异均可影响该比值，故 0.22 vs 0.01 应读作**关联证据**而非定量效应量。
- **"转移性 MLN 有此群、非转移 MLN 无"是计数级比较**（淋巴结样本量有限），作者未给出相应的频率统计模型[r4]。
- **IHC `CD68/MARCO` 是替代性双标**：`MARCO` 并非 `SPP1` 的直接替代物，`SPP1` 蛋白未做原位验证；且 `SPP1` 在成纤维/上皮中的高表达（见上条 r1 污染陷阱）在组化层面同样存在解释风险[r4]。
- **预后关联为 bulk 去卷积**（TCGA COAD/READ OS、GSE39583 RFS），不是单细胞生存模型；CMS4/CMS1 富集提示可能反映 consensus subtype 混杂[r4]。
- **"SPP1+ TAM 是转移特异性"的说法范围有限**：本页仍是非转移性 CRC 中可检出的巨噬状态（`hM13_TAM_SPP1`）；"metastasis-specific" 只适用于其**在肝转移灶中频率最高**这一层含义，不应写成"仅见于转移灶"[r1,r4]。
- **"SPP1 是 TAM 中表达最高基因"依赖归一化与背景**：该结论来自 `n = 182,158` 细胞的整合表达排名（Seurat v5 + Harmony）；`SPP1` 亦为成纤维/上皮高表达基因，ambient 混入可抬高髓系 compartment 的整体读数（见 [[ambient_rna_contamination]]），故"基因表达排名"不能替代 `+CD68` 门控的簇身份[r1,r5]。
- **跨癌种体外/体内扰动证据仅限小鼠模型**：IL-10-STAT3、TGF-β-SMAD3、A2A 三条上游通路与 iSpp1–TRIM21–SOCS1 机制均在 MC38 / LLC1 / APC-DSS 小鼠模型与 BMDM 中验证，人 TAM 只做表达相关性;不能直接外推至人类疗效[r5]。
- **SPP1 的中枢功能是胞内而非胞外**：本项目以 3XFlag-iSpp1（去信号肽的胞内异构体）vs sSpp1（分泌型）mRNA 转染做交互蛋白鉴定，**分泌型/重组 Spp1 未复现** TRIM21 结合与 ISG 抑制；抗胞外 SPP1 的抗体策略在本体系中失败，故不可将本页功能归因与经典胞外整合素/CD44 机制混写[r5]。
- **ICB 非应答关联为非干预性观察**：CRC/BRCA/RCC 的"非应答/PD 中 `SPP1` 更高"来自患者分层关联，未在该文做疗效因果验证；且与 [r1] 的 negative Ti **trend**（未达显著，SD n=3）方向一致但强度不同——两者应并读为"方向一致的弱-中证据"[r1,r5]。
- **`SPP1` 在浆细胞/淋巴系肿瘤中低**：骨髓瘤与部分淋巴系肿瘤中 TAM 的 `SPP1` 表达低，故本簇的泛癌普适性在此类癌种不成立，勿据本页注释此类样本[r5]。
- **小鼠 `Spp1+` 簇与人类 `SPP1+` TAM 非 1:1 映射**：小鼠 5 簇（`C1qc+/Cxcl9+/Spp1+/Isg15+/Lyve1+`）与人 6 状态的裂分粒度不同（人另有 `MACRO` 与 `MKI67+`），跨物种比较应以程序（ISG/血管生成）而非簇编号对齐[r5]。
- **scRNA-seq 对 MDSC/中性粒漏检**：小鼠模型 scRNA-seq 低估 MDSC 与中性粒细胞，且 **SPP1⁺ 中性粒几乎不可检出**（与泛癌 TAN 图谱中 `Neu_10_SPP1` 为独立 TAN 状态矛盾）—— 不可据此断言 `SPP1` 只在巨噬细胞中起作用[r5]。

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8
- [r5] Sun, L., et al. (2026). An SPP1-SOCS1 pathway constrains interferon responses in tumor-associated macrophages and shapes an immunosuppressive tumor microenvironment. Immunity. 10.1016/j.immuni.2026.04.001 | year: 2026 | if: 25.5 | weight: 25.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`[r3]。
- 关联程序页：[[tme_program_tumor_enriched_nmf4]]（对立：[[tme_program_tissue_reconstruction_nmf5]]）。
- 转移相关签名页：[[spp1_tam_metastasis_specific_signature]]（[r4] 的 `FindAllMarkers` 签名：`SPP1/FN1/CLEC5A/OLR1/IL1RN/MMP19/SDC2/EMP1/FBP1`）；seed/soil 归属见 [[seed_soil_malignant_associated_immune_module]]，图谱语境见 [[crc_liver_metastasis_multiregion_liu2022]]。
- 两条独立证据链对同一极性结论一致：NMF4 程序负荷（[r1]）与跨癌种频率 + 生存 + IHC（[r4]）都指向"肿瘤/转移灶富集、预后差"；但 [r1] 的疗效方向仅为 negative Ti **trend**（SD n=3），[r4] 队列未做治疗反应分层 —— 不可把 [r4] 的生存关联外推为免疫治疗疗效预测。
- **第三条证据链（[r5]，功能扰动级）**：泛癌图谱（135 donors / n=182,158）确认本簇为 Ro/e 肿瘤富集、`SPP1` 为 TAM 最高表达基因；小鼠巨噬细胞条件敲除进一步给出**因果**证据 —— 失去 SPP1 后 TAM 转为 `Cxcl9+` ISG-high 表型、Treg 下降、IFNγ⁺ CD4⁺/GZMB⁺ CD8⁺ 上升、抗 PD-L1 协同增效。机制页 [[spp1_tam_socs1_ifng_stat1_brake_axis]]、重编程页 [[spp1_ko_tam_isg_reprogramming]]、免疫重塑页 [[spp1_tam_antibody_immune_remodeling]]。
- **KB 内特异性表述的更新**：由于 [r5] 显示 SPP1+ TAM 在 12 种癌型中被系统解析且为泛癌 TAM 最高表达基因，本页的"转移特异性"提法（源自 [r4]）仅保留其频率含义；签名页见 [[spp1_tam_metastasis_specific_signature]]。
- **上游诱导通路**：缺氧、IL-10–STAT3、TGF-β–SMAD3、腺苷 A2A 受体（[[spp1_tam_a2a_adenosine_signaling]]）；图谱语境 [[pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026]]。