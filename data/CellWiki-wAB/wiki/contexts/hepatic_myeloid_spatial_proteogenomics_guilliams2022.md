---
id: hepatic_myeloid_spatial_proteogenomics_guilliams2022
type: context
title: Hepatic Macrophage Niche Spatial Proteogenomics Atlas (Guilliams 2022; 185,894 mouse + 167,598 human cells, sc/snRNA-seq + CITE-seq + Visium + MICS, 7 species)
species: Mus musculus; Homo sapiens
tissue: Liver
uberon_id: UBERON:0002107
aliases:
  - Guilliams 2022 hepatic macrophage niche atlas
  - Liver Cell Atlas macrophage niche (Guilliams)
  - Hepatic myeloid spatial proteogenomics atlas
  - LAM / KC niche atlas
conditions: [normal, steatosis, nash, fibrosis]
---

# Hepatic Macrophage Niche Spatial Proteogenomics Atlas (Guilliams 2022)

> 跨物种（mouse / human / macaque / pig / hamster / chicken / zebrafish，共 **7 种**）的肝脏髓系**空间蛋白基因组学**先验池。规模：小鼠 **185,894** cells/nuclei（17 cell types）、人 **167,598** cells/nuclei（**19** 例活检 sc/snRNA-seq + **4** 张 Visium + **15** 例显微标本）[r1]。模态组合：**scRNA-seq（离体 + 体内酶解双流程）+ snRNA-seq（蔗糖梯度核制备）+ CITE-seq（小鼠 107–161-plex / 人 198-plex 抗体）+ 10x Visium（100-oligo CITE 抗体面板）+ MICS 环状多重蛋白成像（[[mics_macsima_cyclic_protein_imaging]]）+ Molecular Cartography 100-plex 空间 mRNA + RNAScope 与表面蛋白共染 + 21 色流式**；分析用 **TotalVI/scVI** 整合 + **Differential NicheNet** 预测配体–受体轴[r1]。

## Spatial Compartments

- **Sinusoid lumen（periportal–mid）**: [[kupffer_cell_vsig4_folr2_cd5l_clec4f]] — 小鼠 **periportal + mid** 带，人 **mid-zonal**（不是 periportal）[r1]；对侧为 [[lssec_clec4g_lyve1]]
- **Bile duct / portal vein 区**: [[lam_bile_duct_gpnmb_trem2_spp1]]（`Gpnmb+ Trem2+ Spp1+ Cd207−`，小鼠 cluster 8）环绕胆管[r1]；基质侧为 [[hepatic_bileduct_fibroblast_clic5_reln]]
- **Capsule 与 central vein**: [[capsule_central_vein_macrophage_cd207]]（`Cd207+ Cx3cr1+`，小鼠 cluster 7）—— 二者共聚一簇；portal vein 处罕见[r1]；CV 基质侧为 [[hepatic_cv_fibroblast_mfap4_svep1]]（`Mfap4+ Svep1+ Clic5− Reln−`）
- **Portal triad 单核细胞通道**: [[hepatic_transitioning_monocyte_ccr2_chil3]]（`Ccr2+ Chil3+`，cluster 11）同时见于 portal vein 与 central vein[r1]
- **Human portal 间质**: [[hepatic_portal_fibroblast_desmin_human]] — 仅由 [[mics_macsima_cyclic_protein_imaging]] 100-plex 蛋白成像捕获，snRNA-seq 漏检[r1]
- **门管周围（periportal）**：cDC1（`Xcr1+ Clec9a+`，CD103 仅部分）+ cDC2（`Cd209a+ Mgl2+ Clec10a+`）[r1]
- **Peri-central（steatosis）**: 人脂肪变性 Visium 簇自成一体，**CYP2E1+**；中性粒细胞与单核/单核源性细胞向 peri-central 富集[r1]
- **CD45− 基质全景**: central-vein EC / LSEC / portal-vein EC / lymphatic EC；**Myh11+ VSMC** 环绕 hepatic artery、portal vein 与 CV；capsule 限定 mesothelial cells + fibroblasts；HSC 位于 Disse 腔[[hepatic_stellate_cell]][r1]

## Cell Roster

### normal (mouse)
- **Myeloid / 11 簇**: [[kupffer_cell_vsig4_folr2_cd5l_clec4f]]（`Vsig4+ Folr2+ Cd5l+ Cxcl13hi`，肝内唯一 bona fide KC 群）、[[lam_bile_duct_gpnmb_trem2_spp1]]（cluster 8）、[[capsule_central_vein_macrophage_cd207]]（cluster 7）、[[hepatic_transitioning_monocyte_ccr2_chil3]]（cluster 11）、Gata6+ peritoneal macrophage（cluster 6，**表面洗脱污染**）[r1]
- **cDC / 淋巴**: cDC1（`Xcr1+ Clec9a+`）、cDC2（`Cd209a+ Mgl2+ Clec10a+`）、pDC、ILC1、NK、B cell 各为离散簇[r1]
- **基质**: [[hepatic_cv_fibroblast_mfap4_svep1]]、[[hepatic_bileduct_fibroblast_clic5_reln]]、[[hepatic_stellate_cell]]、mesothelial cells[r1]
- **不存在的群**: 无第二个 Kupffer cell 群 —— 「KC2 / B cell2」经复核为 **LSEC 双胞体**，见 [[kc2_lsec_doublet_artifact_b_cell2]][r1]

### normal (human)
- **Myeloid**: [[kupffer_cell_vsig4_folr2_cd5l_clec4f]]（**mid-zonal**；用小鼠 top-25 KC 签名跨物种移植识别）、[[kupffer_cell_monocyte_derived_timd4_neg]]（**cluster 9 / TIMD4−**，近期募集的单核源性 KC）、[[lam_bile_duct_gpnmb_trem2_spp1]]（含未成熟与成熟两态，**所有患者均有**，非纤维化特异）、[[capsule_mac1_igsf21_mokc_precursor]]（**Mac1 / IGSF21+**，极低丰度，候选 moKC 前体，未证实）[r1]
- **缺失**: capsule 巨噬细胞检出不到 —— 活检标本不含 capsule[r1]
- **基质**: EC / SC / hepatocyte 亚群与小鼠保守；**DESMIN+ portal fibroblast** 仅见于 MICS，snRNA-seq 漏检[[hepatic_portal_fibroblast_desmin_human]][r1]

### steatosis / NASH (human & mouse)
- **Mouse（Western diet 24–36 wk NASH）**: ↑fibroblasts；HSC–fibroblast 转录重叠（可能轨迹，**未经 in vivo 验证**）；**`Ccl2+ Cd44+ Vcam1+`** fibroblast 在**脂肪变性区 periportal** 富集，为候选 LAM 募集微环境[[hepatic_bileduct_fibroblast_clic5_reln]][r1]
- **Mouse（WD）**: [[kupffer_cell_monocyte_derived_timd4_neg]] 沿单核→KC 连续体出现；WD 下 LAM 更成熟（↓monocyte genes、↑mac 标记）、↓*Il1b*、↓*Tnf*、↓*Il10*[r1]
- **Human（活检）**: 中性粒细胞与单核/单核源性细胞 peri-central 富集；**CTL 不升高**（活检无纤维化/NASH）；除髓系位移外整体细胞分布基本不变[r1]
- **对照网格**: 小鼠 WD-NASH 则见 ↑CTL —— 与人的负结果方向相反（见 Annotation Pitfalls）[r1]

## Annotation Pitfalls

- **「KC2」是双胞体伪影，不是第二个 KC 状态**：既往文献的两个簇共表达 `CD206/ESAM/CD26/CD31/CD38`（**全部为 LSEC 标记**）且**无任何 unique DEG** ⇒ LSEC 双胞体。肝内**只有一个 bona fide Kupffer 群**（`VSIG4+ FOLR2+ CD5L+ CXCL13+`）[r1]。详见 [[kc2_lsec_doublet_artifact_b_cell2]]。**注意与 Ramachandran 2019 的 `KC(2)`（`TIMD4− MARCO+`）区分** —— 后者是**另一个数据集里的真实 KC 亚群**[[kupffer_cell_timd4_marco_fibrosis_loss]]，命名撞车而非同一实体（已登记 `contradictions.md`）[r1]
- **酶解 vs  nuclei**：snRNA-seq 每细胞基因数更少，但**最能重现体内真实细胞比例**；酶解（尤其体内灌流消化）会偏置髓系组分并诱导一套独立 dissociation-stress 签名[[snrna_seq]][r1]
- **T 细胞亚型必须靠蛋白层**：T 细胞转录组在病理状态下高度重叠，须用 CITE-seq **DEP（ADT 派生）** 才能分开 naive CD4/CD8、Treg、TH1、CTL、TH17 —— 这是对纯 scRNA 肝脏免疫研究的普适教训[r1]
- **跨物种 marker 移植要换受体**：KC 定位 chemokine 轴在人是 **CCR1**（管配体 peri-central），小鼠用其他 chemokine；不可搬运[[human_kc_localization_ccr1_ccl23_ccl14_ccl16]][r1]
- **人 LC 谱系的表面标记缺失**：人 stromal cells 只从 snRNA-seq 回收 ⇒ **无 CITE-seq 表面标记**，小成纤维亚群被欠采样；人 stellate cell 无表位可用 —— 自陈关键局限[r1]
- **cDC 无可靠共聚焦表面标记**：`CD103` 不足以分开 cDC；mRNA puncta + 树突形态使 cDC2 与巨噬细胞的单细胞判定模糊，须以 **RNAScope + 蛋白共检** 解决[r1]
- **capsule 巨噬细胞的检出依赖解剖**：健康肝经手术分离后 capsule 常缺失 ⇒ 人活检检不出 capsule 巨噬细胞不构成阴性证据[r1]
- **样本量局限**：人 n = 19 例 sc/snRNA-seq + 4 Visium + 15 显微 ⇒ 患者异质性大，需大队列复核[r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **跨物种臂**：mouse / human / macaque / pig / hamster / chicken / zebrafish（7 种）—— [[alk1_bmp9_bmp10_kc_maintenance_axis]] 在 7 种中预测保守[r1]
- **核心再解释（三条）**：(i) 「KC2」= LSEC 双胞体，肝内 **只有一个** bona fide Kupffer 群；(ii) 成人人肝 KC 池是**胚胎源 + 单核源性混合**（cluster 9 TIMD4−）；(iii) ALK1–BMP9/10 轴在 7 种中保守且为 KC 发育与终身维持所必需[r1]
- **概念结论**：肝巨噬细胞微环境**不是无分化的单核细胞池** —— KC 需要一条**强制性 stromal BMP9/10–ALK1 信号**来完成早期建立与终身维持；niche 按空间分区（periportal/mid、bile-duct、capsule/CV）结构化[r1]
- **未解**：bile-duct LAM 的功能角色待定；HSC→fibroblast 轨迹未经体内验证；Mac1 是否为 moKC 真前体未确认[r1]
- 与本库既有肝页的关系：非患病肝图谱 [[aizarani2019_human_liver_atlas]] 把 Kupffer 记为「异质亚群、无命名亚分类」；本 atlas 提供 **命名亚群 + 空间定位 + 跨物种守恒 + 蛋白层面**，但二者平台（mCEL-Seq2 vs 10x/CITE-seq）与取样语境不同，比例不可互读[r1]
- 相关特征页：[[alk1_bmp9_bmp10_kc_maintenance_axis]]、[[lam_lipid_driven_induction_acetylated_ldl]]、[[human_kc_localization_ccr1_ccl23_ccl14_ccl16]]、[[hepatic_lsec_kc_notch_crosstalk_homeostatic]]、[[kc2_lsec_doublet_artifact_b_cell2]]
- 相关 assay：[[mics_macsima_cyclic_protein_imaging]]、[[snrna_seq]]
- **Conflict status**：本批为单篇文献入库，与既有 `[r1]..[rK]` 原则上无 marker 极性冲突；但「KC2」命名与 Ramachandran 2019 的 `KC(2)` 撞车、以及 WD-NASH 与 human steatosis 的 CTL 方向相反已登记 `contradictions.md`[r1]