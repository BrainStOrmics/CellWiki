---
id: pelka2021_crc_spatial_immune_hubs_atlas
type: context
title: Human Colorectal Cancer Spatially Organized Multicellular Immune Hubs Atlas (Pelka 2021; 371,223 cells, 34 MMRd + 28 MMRp patients)
species: Homo sapiens
tissue: Colorectum
uberon_id: UBERON:0001155
aliases: [Pelka 2021 CRC atlas, CRC immune hubs atlas, CRC multicellular hubs atlas, Colorectal Cancer Spatially Organized Multicellular Immune Hubs, Pelka CRC MMRd MMRp atlas]
conditions: [normal_colon, crc_mmrd, crc_mmrp]
---

# Human Colorectal Cancer Spatially Organized Multicellular Immune Hubs Atlas

> 人类结直肠癌（CRC）**空间可定位的多细胞免疫枢纽（multicellular immune hub）**图谱：**371,223 个高质量单细胞**（10x 3′ droplet scRNA-seq，新鲜未治疗原发 CRC + 癌旁正常结肠），**34 例 MMRd + 28 例 MMRp**；解析 **88 个细胞亚群**（簇前缀 `c`）与 **204 个 consensus-NMF 基因表达程序**（前缀 `p`），并把程序活动**跨患者共变（co-variation）**聚类为 **7 个（MMRd）/ 9 个（MMRp）多细胞枢纽**；GeoMx DSP + 原位杂交/免疫荧光提供空间定位[r1]。

## Spatial Compartments

- **Colonic lumen / luminal margin（腔面）**: **扩张血管（dilated vessels）+ 炎症性 CAF [[crc_caf_mmp3_cxcl8_icaf_luminal_vessel]]（pS13: MMP2/MMP3/CXCL8/CXCL1）**；中性粒细胞 + **IL1B⁺/CXCL1⁺** 细胞聚集于**恶性—腔面界面（malignant–lumen interface）**，尤其在坏死富集位点（**7/8 标本**）[r1] → [[crc_multicellular_hub3_inflammatory_luminal_recruitment]]
- **Tumor body / 上皮下基质带（stromal bands extending into the tumor body）**: **GREM1⁺ RSPO3⁺ 干细胞生态位 CAF [[crc_caf_grem1_rspo3_niche_redistribution]]** —— 正常时被限制于隐窝底部/黏膜肌下方，肿瘤中形成**深入瘤体的基质带**；在 **MMRd** 中这些细胞**占据本应由 CXCL14⁺ BMP-expressing 成纤维细胞占据的解剖位置**[r1]
- **Epithelium-lining（上皮贴附层）**: **CXCL14⁺ BMP-expressing telocyte-like CAF [[crc_caf_cxcl14_bmp_epithelial_lining]]**（cS27；PDGFRA-high 等价物）在**正常与肿瘤**中均贴附排列上皮；通过 BMPs + FRZB 抑 WNT[r1]
- **Tumor center（瘤体中央，非 TLS）**: **CXCL13⁺ 常规 CD4⁺/CD8⁺ T 细胞 [[crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center]]** 在 MMRd 瘤内**广泛分布、位于 TLS 之外**，紧邻癌细胞；**CXCL10/CXCL11⁺ 灶（foci）**在此富集 `CXCL13⁺`/`IFNG⁺`/`CD3E⁺` 细胞，形成 **IFNγ–CXCR3 正反馈枢纽**（Hub 6，**无生发中心**，与 TLS 拓扑不同）[r1] → [[crc_multicellular_hub6_ifng_cxcr3_positive_feedback]]
- **Invasive border（侵袭前沿，TLS 所在地）**: **三级淋巴结构（TLS）** 位于此；**TLS 内的 `CXCL13` 主要来自 `CD3E⁺` 阴性网状细胞（基质/FDC 样）而非 T 细胞** —— 与本图的其他 CXCL13 来源必须分开记账[r1]
- **Whole-section imaging（9 例标本）**: 覆盖全部肿瘤区域，用于补足 scRNA-seq 未取到的侵袭前沿；8 例用于腔面染色分析[r1]

## Cell Roster

> 本图把 88 个细胞亚群与 204 个程序按 **7 大谱系**组织：T/NK/ILC、B、浆细胞、肥大细胞、髓系、基质/内皮、上皮（恶性 + 非恶性）。下列 `[[...]]` 为本批在本工作区建立的、与本图直接对应的实体页；泛谱系锚点见 [[t_cell]]、[[cd8_t_cell]]、[[nk_cell]]、[[fibroblast]]、[[endothelial_cell]]、[[immune_cell]]。

### normal_colon（癌旁正常结肠）

- **Up / retained in normal**: IgA 浆细胞、B 细胞、`IL7R⁺` T 细胞、γδ 样 T 细胞、**pTNI08（innate T-cell 程序，`PLZF/ZBTB16⁺` T 与 NK/ILC3）** —— 全部为**肿瘤耗竭（tumor-depleted）**方向[r1]
- **Fibroblast / CAF 正常侧**: **5 个 normality-predominant 成纤维细胞亚群**（与 6 个 tumor-predominant 相对）[r1]；[[crc_caf_cxcl14_bmp_epithelial_lining]]（上皮贴附、BMP/WNT 抑制）[r1]；**RSPO3/GREM1** 被限制于隐窝底部/黏膜肌下方[r1]
- **Endothelium**: 正常侧以**淋巴管内皮比例高**为特征（肿瘤侧此比例下降）[r1]

### crc_mmrd（MMRd / dMMR 肿瘤）

- **Expanded / enriched（MMRd > MMRp）**:
  - **T/NK/ILC**: [[crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center]]（pTNI18: `CXCL13/PDCD1/TOX`）、[[crc_pdcd1_gamma_delta_like_t_cell_mmrd]]（PDCD1⁺ γδ 样 T）[r1]
  - **Malignant programs**: **pEpi34**（3.4×，见 [[malignant_pepi34_isg_mhcii_mmrd_immune_evasion]]）、**pEpi30**（1.6×，见 [[malignant_pepi30_typei_ifn_isg_mhci_program]]）、**pEpi06**（1.6×，见 [[malignant_epi06_cxcl1_cxcl2_cxcl3_ccl20_chemokine_program]]）—— 共 **10 个程序 MMRd > MMRp、6 个更低**，并在 **3 个外部数据集**中验证[r1]
  - **Myeloid programs (MMRd-higher)**: **pM03**（glycolysis）、**pM16**（alarmins `S100A8/9/12`）、**pM20**（monocyte/neutrophil-attracting chemokines）[r1]
  - **T/NK programs (MMRd-higher)**: **pTNI18**（`CXCL13/PDCD1/TOX`，TCRαβ 高、γδ 样中等）、**pTNI06**（MHCII/`IFNG`/`LAG3`）、**pTNI16**（cytotoxicity，CD8⁺/γδ 样/PLZF⁺ T/NK 共享）[r1]
  - **Stromal**: **pS13** 活性更高（[[crc_caf_mmp3_cxcl8_icaf_luminal_vessel]]）；**CXCL14⁺ CAF 比例降低**（[[crc_caf_cxcl14_bmp_epithelial_lining]]）[r1]
- **Depleted / 减低**: **pTNI08 innate T-cell 程序**（[[crc_plzf_zbtb16_innate_like_t_nk_ilc3]]）在 **MMRd 与 MMRp 中均低于正常**[r1]

### crc_mmrp（MMRp / pMMR 肿瘤）

- **MMRp-enriched**: [[crc_il17_t_cell_mmrp_enriched]]（`IL17⁺` T 细胞）—— 与 MMRd 侧的 CXCL13⁺/PDCD1⁺ γδ 样 T 呈**镜像方向**[r1]
- **Shared MMRd + MMRp**: **Hub 3**（炎症性髓系/中性粒招募枢纽）在 **MMRd 与 MMRp 中共享**，并在 **Lee et al. 2020** 外部数据中复现 → [[crc_multicellular_hub3_inflammatory_luminal_recruitment]][r1]
- **MMRp 中未派生 / 连接更弱**: **Hub 6** 并非在 MMRp 中独立派生；把该枢纽**投影到 MMRp 上时连接性更弱/降低** → [[crc_multicellular_hub6_ifng_cxcr3_positive_feedback]][r1]
- **例外个体**: MMRp 患者 **C107** 亦呈**高 T 细胞活性 + CXCL14⁺ CAF 比例降低** → 「MMR 状态」不等于「T 细胞活性」，两者为**两条独立对照轴**[r1]

### crc（共享 / 泛 CRC 重塑，与 MMR 状态无关）

- **Tumor-enriched（37/43 免疫簇在肿瘤 vs 正常间丰度不同）**: Treg、单核细胞、巨噬细胞、中性粒细胞；**tumor-depleted**: IgA 浆细胞、B 细胞、`IL7R⁺` T、γδ 样 T[r1]
- **Tumor-specific monocyte/macrophage 程序**: **pM02**（`MMP12/MMP9`，炎症放大）、**pM10**（`CCL2/CCL7`，髓系招募）、**pM14**（`VEGFA/EREG`，生长）、**pM06**（`APOE`，炎症消退）[r1]
- **Fibroblast / CAF**: [[crc_caf_mycaf_acta2_contractile_cs26]]（cS26，pS03 `ACTA2` + pS01 平滑肌程序）、[[crc_caf_mmp3_cxcl8_icaf_luminal_vessel]]（cS28/cS29，pS13）、[[crc_caf_grem1_rspo3_niche_redistribution]]（RSPO3/GREM1）、[[crc_caf_cxcl14_bmp_epithelial_lining]]（cS27）—— 共 **11 个成纤维细胞亚群（6 tumor-predominant + 5 normal）**[r1]
- **Endothelium**: **8 个 tumor-specific 内皮簇 + 1 个共享**；**无显著 MMRd vs MMRp 差异**；动脉/静脉极性改变，并含**新颖的 tip 簇与增殖簇（`HIF1A⁺ CSF3⁺`）**；**pS10 全部 tumor-specific 簇升高**、**pS05（ISG/抗原呈递）受抑** → [[crc_endothelial_ps10_tip_angiogenic_proliferating]][r1]
- **Malignant 基线**: 恶性细胞**按患者分组**；**43 个 `pEpi*` 程序非患者特异**，按与正常结肠上皮亚型的相似度分类；恶性细胞多为 **stem/TA-like**，成熟 enterocyte 程序减少、增殖程序增加[r1]

## Annotation Pitfalls

- **scRNA-seq 未取到侵袭前沿**：为安全/纯度考虑，取样**未穿行侵袭前沿**。因此「某细胞类型在 border 缺失」是**采样缺口，不是阴性结论**；TLS（位于侵袭前沿）、`CXCL14⁺` CAF 的边界分布、恶性—腔面坏死界面的定量均以 **imaging（9 例标本）** 为主要证据层[r1]。
- **基质细胞被排除在共变分析之外**：因每患者基质细胞数不足，** stromal 簇未进入 co-variation 计算**，所以「枢纽」定义**锚定在上皮/免疫程序**上；**pS13（GREM1⁺/MMP3⁺ CAF）是事后按共享基因/TF 预测（`NF-κB`/`CEBPB`）挂接的** —— 属**推断性成员**，不得读成共变统计的直接结果[r1]。
- **MMRd/MMRp 是分析分层，不是量纲**：co-variation 图**在 MMRd 与 MMRp 中分别计算**（7 vs 9 个枢纽），两套枢纽**不是同一图的两份拷贝**；跨状态比较枢纽成员必须声明所用侧[r1]。
- **`CXCL13` 的两个来源不可混淆**：**肿瘤中央的 `CXCL13` 来自常规 CD4⁺/CD8⁺ T 细胞**（[[crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center]]），**TLS 内的 `CXCL13` 主要来自 `CD3E⁺` 阴性的网状细胞**。`CXCL13⁺` 单基因阳性不能判为 T 细胞，也不能判为 TLS[r1]。
- **`CXCL14` 的内皮/上皮交叉**: 恶性细胞**极少**表达 CXCL14（~1.5% MMRd、~9.2% MMRp；1.25 倍）；因此 `CXCL14⁺` 信号主要读作 CAF 来源，但**上调的少量恶性细胞**不可忽略（比例差异本身在两个 MMR 状态间方向相反）[r1]。
- **hub 图与 TLS 是两件事**：Hub 6 位于**瘤体中央、无生发中心**，与侵袭前沿的 TLS **拓扑分离**；肿瘤相对正常结肠是 **B 细胞耗竭**的，不要因见到 `CXCL13⁺` 细胞就假设存在 TLS[r1]。
- **程序 ≠ 基因**：本图身份判别以 **consensus-NMF 程序（`pEpi*`/`pM*`/`pTNI*`/`pS*`）** 为口径，程序可**跨细胞类型共享**、可为**细胞类型特异**、也可为**簇内/簇间连续梯度**；不要把程序名直接等同于簇名或单一 marker[r1]。
- **`PLZF`/`ZBTB16` 不是肿瘤特异**：`pTNI08` 由 `PLZF⁺` T 与 NK/ILC3 **共享**，并且在肿瘤中**下降**（见 [[crc_plzf_zbtb16_innate_like_t_nk_ilc3]]）—— 「肿瘤富集」的直觉在此方向相反[r1]。
- **`pM*` 程序注释依赖簇归属**: 髓系程序以单核/巨噬簇为表达载体，「MMRd-higher」（pM03/pM16/pM20）是**程序活动**差异，非细胞比例差异；两者不可互换[r1]。
- **外部验证的定义**：`pEpi34`/`pEpi30`/`pEpi06` 的 MMRd 偏倚在 **TCGA、Jorissen、Marisa（bulk）+ Lee et al. 2020（scRNA）** 共 **3 个外部数据集**中验证；bulk 与 scRNA 层的验证是**签名层**的复现，不等同单细胞簇级复现[r1]。
- **随访时间有限**：队列中位随访约 **2 年** —— 生存/预后方向的陈述受此窗口限制；本图的主线是**空间组织与枢纽结构**，非预后模型[r1]。
- **2 例事后剔除**：C108（骨髓纤维化/AML）与 C117（多发性骨髓瘤）因合并血液肿瘤被事后排除；跨患者聚合前须确认清理后的样本集[r1]。
- **胞质/平台 caveat**：10x droplet 3′ 对低丰度转录本（`CXCL13`/`IL17A`/`IFNG`）dropout 高（见 [[scrna_10x_3p]]）；程序级聚合比单基因判断稳健[r1]。

## References

- [r1] Pelka, K., Hofree, M., Chen, J. H., Sarkizova, S., Pirl, J. D., Jorgji, V., Bejnood, A., Dionne, D., Ge, W. H., Xu, K., Chao, S. X., Zollinger, D. R., Lieb, D. J., Reeves, J. W., Fuhrman, C. A., Hoang, M. L., Delorey, T., Nguyen, L. T., Waldman, J., Klapholz, M., Wakiro, I., Cohen, O., Albers, J., Smillie, C. S., Cuoco, M. S., Wu, J., Su, M.-J., Yeung, J., Vijaykumar, B., Slyper, M., Waldman, J., Dionne, D., Nguyen, L. T., Villani, A.-C., Hofree, M., ... & Regev, A. (2021). Spatially organized multicellular immune hubs in human colorectal cancer. Cell, 184(18), 4734-4752. 10.1016/j.cell.2021.08.003 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **队列规模**：371,223 高质量细胞（**187,094 免疫 / 168,672 上皮 / 15,457 基质**）；34 MMRd + 28 MMRp 患者；36 例有癌旁正常；2 例事后排除（C108、C117）[r1]。
- **分析框架**：consensus NMF（程序定义）→ PAGA（簇相似度/谱系拓扑，用于内皮与成纤维细胞）→ **跨患者程序活动两两相关**（MMRd 与 MMRp 分开）→ 图聚类得 7 / 9 个枢纽；枢纽内容含 **22 个髓系程序、21 个 T/NK/ILC 程序**，以及恶性 `EpiTd*`/`EpiTp*` 程序[r1]。
- **空间与影像层**：**GeoMx DSP**（45 ROI/切片，上皮 vs 非上皮分割，3 例高 CXCL13 T 细胞程序活性的肿瘤）见 [[geomx_dsp_segmented_roi_program_correlation]]；**全切片影像**（RNA ISH：`CXCL13`/`CD3E`；IF/ISH：`MMP3`+`COL1A1`、`CXCL14`、`RSPO3`、`GREM1`、`IL1B`、`CXCL1`、中性粒细胞、`CXCL10`/`CXCL11`、`IFNG`、`CD3E`）在 9 例标本中完成[r1]。
- **体外扰动**：CRC 来源成纤维细胞 + CRC 恶性细胞系 **SNU-407（MMRd）** 经枢纽 3 细胞因子（**IL1B**）刺激 → 趋化因子上调，验证了「IL1B → CXCL1/2/3/5/6/8」的诱导回路[r1]。
- **外部验证队列**：TCGA、Jorissen、Marisa（bulk）、**Lee et al. 2020**（scRNA-seq）[r1]。
- **本图引出的实体页**：枢纽 [[crc_multicellular_hub3_inflammatory_luminal_recruitment]]、[[crc_multicellular_hub6_ifng_cxcr3_positive_feedback]]；恶性程序 [[malignant_pepi34_isg_mhcii_mmrd_immune_evasion]]、[[malignant_pepi30_typei_ifn_isg_mhci_program]]、[[malignant_epi06_cxcl1_cxcl2_cxcl3_ccl20_chemokine_program]]；T 细胞 [[crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center]]、[[crc_pdcd1_gamma_delta_like_t_cell_mmrd]]、[[crc_il17_t_cell_mmrp_enriched]]、[[crc_plzf_zbtb16_innate_like_t_nk_ilc3]]；基质 [[crc_caf_cxcl14_bmp_epithelial_lining]]、[[crc_caf_grem1_rspo3_niche_redistribution]]、[[crc_caf_mmp3_cxcl8_icaf_luminal_vessel]]、[[crc_caf_mycaf_acta2_contractile_cs26]]；内皮 [[crc_endothelial_ps10_tip_angiogenic_proliferating]]；方法 [[geomx_dsp_segmented_roi_program_correlation]]。
- **命名口径**：本图以 `cS*`（stromal）、`pS*`（stromal program）、`pTNI*`（T/NK/ILC program）、`pM*`（myeloid program）、`pEpi*`（epithelial program）为原始标签，收入各实体页 `aliases`；本工作区页面一律使用规范化生物学名，不复用簇编号作 id。
- **生态位重分布总览**：正常结肠（C1-like 状态）中 `CXCL14⁺` BMP 成纤维细胞贴附上皮、BMP/FRZB 抑 WNT；RSPO3/GREM1 限于隐窝底部。肿瘤中：① CAF 空间重分布把 RSPO3/GREM1 推入瘤体；② 炎症性 CAF 生态位围绕**腔面扩张血管**形成；③ **髓系/中性粒招募枢纽**形成于腔面界面；④ **CXCR3 配体⁺ 灶**在瘤内围绕 `CXCL13⁺` 活化/耗竭 T 细胞组织[r1]。