---
id: aizarani2019_human_liver_atlas
type: context
title: Human Liver Cell Atlas — Non-Diseased Liver mCEL-Seq2 (Aizarani 2019; 10,372 cells, 9 donors)
species: Homo sapiens
tissue: Liver
uberon_id: UBERON:0002107
aliases: [Aizarani 2019 Human Liver Cell Atlas, Human Liver Cell Atlas mCEL-Seq2, HLC atlas]
conditions: [normal, hcc, frg_humanized_mouse]
---

# Human Liver Cell Atlas (Aizarani 2019)

> 人类**非患病**肝组织的单细胞先验池：9 例供体（结直肠癌/胆管癌切除边缘，无慢性肝病）共 **10,372 个 QC 通过细胞**，plate-based **mCEL-Seq2**（~150–200k reads/cell）[r1]。附两个扰动臂：**HCC**（3 例患者，CD45⁺/CD45⁻ 分选，1,282 cells）与 **FRG 人源化小鼠**（Fah⁻/⁻Rag2⁻/⁻Il2rg⁻/⁻，Ad-uPA；311 cells）[r1]。

## Spatial Compartments

- **Portal triad（门管区）**: portal vein, hepatic artery, bile duct —— 微解剖参考轴起点 [r1]
- **Periportal zone**: 氧与营养最高；[[hepatocyte]] 在此为 ALB/PCK1/CPS1 高 [r1]；[[cholangiocyte_epcam_krt19_high]] 的胆管/管道结构位于此 [r1]
- **Midzonal / Central zone**: [[hepatocyte]] CYP1A2/CYP2E1（中央限定 GLUL），[[lssec_clec4g_lyve1]] FCN3/CLEC4G [r1]；二者构成 co-zonated scavenger-uptake 模块，见 [[hepatocyte_lsec_cozonation_scavenger_module]]
- **Sinusoid lumen / space of Disse**: [[lssec_clec4g_lyve1]] 与 [[kupffer_cell_cd163_vsig4]]；星状细胞 [[hepatic_stellate_cell]] 位于 Disse 腔 [r1]
- **Hilar / large vessels**: [[mavec_cd34_aqp1]]（CD34⁺ PECAM1^high AQP1⁺）[r1]
- **EPCAM⁺ ductular interface**: [[epcam_trop2int_bipotent_progenitor]]（TROP2 梯度中段）— 见 [[epcam_trop2_gradient_bifurcation_fateid]]

## Cell Roster

### normal
- **Parenchymal**: [[hepatocyte]]（占非免疫主流；41% 表达基因呈 zonation）[r1]
- **EPCAM⁺ / biliary continuum（需富集分选）**: [[cholangiocyte_epcam_krt19_high]]、[[epcam_trop2int_bipotent_progenitor]]（clusters 1,2,5,6,7）、[[epcam_trop2low_hepatocyte_biased]]、[[cholangiocyte_cxcl8_mmp7_subset]] [r1]
- **Endothelial（需富集分选）**: [[lssec_clec4g_lyve1]]、[[mavec_cd34_aqp1]] [r1]
- **Stromal**: [[hepatic_stellate_cell]] [r1]
- **Myeloid**: [[kupffer_cell_cd163_vsig4]]（异质亚群，与内皮共享部分基因程序）[r1]
- **Lymphoid**: [[b_cell_liver_resident_mzb1]]（MZB1⁺ DERL3⁺ SSR4⁺ IGHG4⁺ vs 循环 MS4A1⁺ CD37⁺）、[[nk_nkt_cd56_cd8a_liver]]（CD56⁺ NK c5 / CD56⁻ c3 / CD56⁺CD8A⁺ NKT c1；c12/c18 为 heat-shock-high）[r1]

### HCC / tumor
- **Emergent**: [[hepatocellular_carcinoma_cell_akr1b10_il32]]（AKR1B10⁺ IL32⁺；丢失 CYP2E1/CYP2C8/CPS1，获得 WNT+Hedgehog）[r1]
- **Remodeled**: 肿瘤内皮向 MaVEC 样（CD34⁺ PLVAP⁺ PECAM1⁺ AQP1⁺，**丢 CLEC4G**）迁移，见 [[mavec_cd34_aqp1]] [r1]

### FRG humanized mouse (model arm)
- **Engrafted**: 人 [[hepatocyte]]（ALB/PCK1）与内皮（CLEC4G/PECAM1/CD34）保留核心身份，但上调 AKR1B10、下调 hemostasis、上调 WNT/Hedgehog 与细胞周期——与 HCC 及 organoid 共享的适应程序 [r1]

## Annotation Pitfalls

- **分选偏置（最致命）**：*无偏分选*几乎只回收 [[hepatocyte]] + 免疫细胞；[[lssec_clec4g_lyve1]] / [[mavec_cd34_aqp1]] 与所有 EPCAM⁺ 群**必须富集分选**才能回收，故「比例」不可直接解读为组织丰度 [r1]。
- **成熟胆管细胞被系统低估**：成熟胆管细胞需要**较剧烈消化**才能解离，本文分离倾向富集 **TROP2^int KRT19^low/−（未成熟管道表型）**；真实 KRT19^high 组织占比应更高，勿以本图谱的簇比例外推胆管组成 [r1]。
- **新鲜 vs 冷冻共聚**：新鲜与冻存悬液**共聚为一簇**、未见显著差异签名，因此不设批次轴校正假设 [r1]。
- **跨数据集比较为 DGE 而非联合嵌入**：HCC 与 FRG 臂样本量小（1,282 / 311 cells），**单独聚类后按 DGE 比对**，不构成统一流形空间 [r1]。
- **mCEL-Seq2 为 plate-based 全转录本**：深度高于 10x 3′，但通量低（10,372 cells / 9 donors）；稀有群细胞数小，簇比例置信区间宽 [r1]。

## Notes

- **分析工具链**：RaceID3 聚类；diffusion pseudotime + SOM 做 zonation；**StemID2** 谱系树；**FateID** 命运偏好（bias）[r1]。
- **核心组织原则**：(i) zonation 普遍且跨谱系耦合（hepatocyte 41% / LSEC 67% 基因 zonated）；(ii) TROP2 分级的 EPCAM⁺ 祖细胞连续体锚定在 TROP2^int 的无偏双潜能分叉点 [r1]。
- **HCC 与 organoid / FRG 的收敛**：肿瘤程序与模型适应程序都收敛到正常 EPCAM⁺ progenitor 的 WNT/Hedgehog 状态——PDX/organoid 研究须考虑此 caveat [r1]。
- 非患病对照取自肿瘤切除边缘（结直肠癌 / 胆管癌），**均无慢性肝病**；无纤维化/肝硬化臂（纤维化/肝硬化上下文**尚未录入**）。
- **Conflict status**：本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- 相关特征页：[[hepatocyte_lsec_cozonation_scavenger_module]]、[[epcam_trop2_gradient_bifurcation_fateid]]。

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., Pessaux, P., Baumert, T. F., & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. | year: 2019 | if: 50.5 | weight: 47