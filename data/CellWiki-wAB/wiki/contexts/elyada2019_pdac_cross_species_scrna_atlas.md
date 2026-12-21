---
id: elyada2019_pdac_cross_species_scrna_atlas
type: context
title: PDAC Cross-Species Single-Cell Atlas (Human Primary PDAC + KPC Mouse Tumors, Elyada 2019)
species: Homo sapiens; Mus musculus
tissue: Pancreas
uberon_id: UBERON:0001264
aliases: [Elyada 2019 PDAC atlas, PDAC cross-species TME atlas, KPC + human PDAC 10x atlas]
conditions: [pdac, adjacent_normal_pancreas, kpc_mouse]
---

# PDAC Cross-Species Single-Cell Atlas (Human Primary PDAC + KPC Mouse Tumors, Elyada 2019)

> 跨物种胰腺导管腺癌（PDAC）肿瘤微环境（TME）先验池：6 例未治疗人原发 PDAC + 2 例癌旁正常胰腺，4 例 KPC 小鼠肿瘤（10x Chromium v2 droplet scRNA-seq，~50,000 reads/细胞，CellRanger v1.3，hg19/mm10，BH t-SNE 上 DBSCAN 聚类）。**人 21,200 活细胞 / 15 簇；鼠 11,260 活细胞 / 12 簇**[r1]。
> 核心产出：**apCAF（抗原呈递型 CAF）**——表达 MHC-II 但缺共刺激分子的成纤维细胞亚群[r1]。

## Spatial Compartments

- **Peritumoral / contiguous-to-cancer-cell niche**: [[pdac_caf_mycaf_acta2_tagln_mmp11]] 紧邻癌细胞、myofibroblastic 收缩/ECM 程序[r1]
- **Desmoplastic stroma, distant from cancer cells**: [[pdac_caf_icaf_il6_cxcl12_has1_agtr1]] 炎症/趋化因子/HA 合成，IL-1/JAK-STAT3 驱动[r1]
- **Fibroblast–immune interface**: [[pdac_caf_apcaf_mhc2_cd74_slpi]]（MHC-II+，与 CD4+ T 细胞对话位点）[r1]
- **Pancreatic ductal parenchyma**: [[pdac_malignant_ductal_classical_tff1_tff2_lyz]] 与 [[pdac_normal_ductal_lipid_apoa1_fabp1]]（后者仅癌旁正常）[r1]
- **Myeloid-rich stroma**: [[pdac_macrophage_alt_activated_spp1_marco]]（肿瘤独占）、[[pdac_cdc1_clec9a_batf3_ido1]][r1]
- **Lymphoid infiltrate**: [[pdac_exhausted_cd8_lag3_eomes_ifng]]（肿瘤独占）[r1]

## Cell Roster

### PDAC (Human, untreated primary)

- **Stromal / CAF**: [[pdac_caf_mycaf_acta2_tagln_mmp11]], [[pdac_caf_icaf_il6_cxcl12_has1_agtr1]], [[pdac_caf_apcaf_mhc2_cd74_slpi]]（人侧**非独立簇**，混入 iCAF 内）[r1]
- **Epithelial / malignant**: [[pdac_malignant_ductal_classical_tff1_tff2_lyz]]（人导管 4 亚簇中的 1/4 亚簇；basal-like **未检出**）[r1]
- **Myeloid**: [[pdac_macrophage_alt_activated_spp1_marco]]（肿瘤独占）、[[pdac_cdc1_clec9a_batf3_ido1]]；另见 CD1A+CD207+ Langerhans-like DC 与 S100A8/S100A9/G0S2+ 中性粒样亚簇[r1]
- **Lymphoid**: [[pdac_exhausted_cd8_lag3_eomes_ifng]]（肿瘤独占）、肿瘤独占 Treg（CTLA4/TIGIT）、NK（NKG7+，GZMB/PRF1/IFNG 保留）、NKT（NK 亚群 + CD3D/CD8A）[r1]

### Adjacent-normal pancreas (Human)

- **Epithelial**: [[pdac_normal_ductal_lipid_apoa1_fabp1]]（仅癌旁正常，脂代谢/neuroendocrine-like）[r1]
- **CAF 占比**: 人总活细胞中成纤维细胞仅 **1.75%**（簇 7，多数来自肿瘤），需专门的成纤维富集分选（得 962 个成纤维细胞 → iCAF / myCAF 两亚簇）[r1]

### KPC mouse tumor (Mus musculus, Kras^G12D; Trp53^R172H; Pdx1-Cre)

- **Stromal / CAF**: [[pdac_caf_mycaf_acta2_tagln_mmp11]]（PDPN+ CAF 的 45.3%）、[[pdac_caf_icaf_il6_cxcl12_has1_agtr1]]（44.4%）、[[pdac_caf_apcaf_mhc2_cd74_slpi]]（**10.3%**，独立簇）、[[pdac_lipofibroblast_fabp4_car3]]（簇 7，鼠特有）[r1]
- **Myeloid-dominant**: 小鼠活细胞 **~87% 髓系**（巨噬细胞 + 中性粒细胞）[r1]
- **Lymphoid depletion**: 小鼠 B/T 淋巴细胞**显著少于**人，与 T 细胞排斥表型一致；单只小鼠来源的 EMT-like 簇（簇 12）[r1]

### 跨物种对照

- **CAF 转录组**: iCAF 与 myCAF 签名在人–鼠间**一致**；apCAF 在鼠为**离散簇**，在人则表现为 **iCAF 内混入特征**（20.9% 人 CAF 共表达 HLA-DRA + CD74）[r1]

## Annotation Pitfalls

- **成纤维细胞产率极低**：无富集分选时成纤维细胞 <2%，CAF 亚型无法分辨；须用 CD45−/CD31−/EpCAM−/E-Cadherin− → PDPN+ 富集，再在 PDPN+ 内以 **Ly6C+ = iCAF、MHCII+ = apCAF、MHCII/Ly6C 双阴 = myCAF** 分型（见 [[pdac_tme_immune_bias_low_fibroblast_yield]]）[r1]
- **免疫偏倚的活细胞分数**：人 ~89% 免疫、鼠 ~87% 髓系；免疫组成为**解离/活细胞门控**的读数，不可直接当组织比例[r1]
- **人侧 apCAF 不可按独立簇检索**：人 apCAF 混在 iCAF 内，须以 HLA-DRA/HLA-DPA1/HLA-DQA1/CD74 共表达与 ARACNe/VIPER master regulator 反推[r1]
- **apCAF 标记共享引出的伪 EMT 误判**：鼠 apCAF 表达 Msln、Clu、Krt19（与导管癌基因共享），但 Kras^G12D/Trp53^R172H 基因分型在**全部 CAF 亚型阴性**、在 EpCAM+ 恶性细胞阳性 → 间充质来源（见 [[caf_mesenchymal_not_emt_origin_genotyping]]）[r1]
- **PDPN 为 pan-CAF 表面标记**（PanIN 与 PDAC 的 IHC 验证，KPC + 原位类器官模型），不能用于区分三个 CAF 亚型[r1]

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **模型与验证体系**：KPC（Kras^LSL-G12D; Trp53^LSL-R172H; Pdx1-Cre）、MHCII-EGFP（H2-Ab1^tm1Hpl）报告鼠、OTII（B6.Cg-Tg(TcraTcrb)425Cbn/J）CD4+ T 细胞、原位 KPC 类器官移植；验证手段含 RNA ISH、IHC（CD74+PDPN；PDGFRβ+HLA-DR/DP/DQ）、Imaging Mass Cytometry（Collagen I+CD74+HLA-DR+、CD45−/epithelial−）[r1]
- **调控推断参数**：ARACNe 200 bootstraps → VIPER/msVIPER master regulator；silhouette 阈值 >0.36（人）/ >0.3（鼠）[r1]
- **数据可得性**：鼠 GEO GSE129455；人 dbGaP[r1]
- **治疗学线索**：iCAF 的 AGTR1（氯沙坦 target）+ HAS1/HAS2 透明质酸合成 → 固体应力；iCAF 为氯沙坦细胞靶点候选[r1]
- **相关特征页**：[[apcaf_antigen_presentation_without_costimulation]]、[[icaf_mycaf_opposing_inducers_il1_stat3_vs_tgfb_smad23]]、[[apcaf_to_mycaf_2d_culture_plasticity]]、[[caf_mesenchymal_not_emt_origin_genotyping]]、[[pdac_tme_immune_bias_low_fibroblast_yield]]