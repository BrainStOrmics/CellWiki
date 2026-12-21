---
id: fawknercorbett2021_fetal_gut_spatial_transcriptomics
type: context
title: Fetal Gut Spatial Transcriptomics Sub-Atlas (Fawkner-Corbett 2021)
species: Homo sapiens
tissue: Intestine
uberon_id: UBERON:0000160
aliases: [Fawkner-Corbett 2021 gut ST sub-atlas, Fetal gut spatial sub-atlas, Fetal gut Visium subset]
conditions: [fetal, adult, normal]
---

# Fetal Gut Spatial Transcriptomics Sub-Atlas (Fawkner-Corbett 2021)

> 上述胎儿肠图谱的**空间转录组子图谱**：**8 张组织切片 / 5 份样本**（**12 PCW n=5；19 PCW n=1；成人 n=2**），用于把 scRNA-seq 的 101 个簇**按组织层位锚定**。ST 点的细胞身份并非直接测序所得，而是**对照成人参考集去卷积**得到——上皮（Parikh 2019 / Wang 2020）、基质（Kinchen 2018）、免疫（Smillie 2019）[r1]。本页是 [[fawknercorbett2021_human_fetal_intestine_atlas]] 的空间层扩展。

## Spatial Compartments

- **管腔侧上皮带**: 上皮 Hedgehog 模块（`IHH`、`LRP5`）贴近**管腔**；近–远轴身份在绒毛/隐窝形成**之前**即已确立 → [[fetal_gut_proximodistal_identity_precrypt_formation]] [r1]
- **黏膜下 S1 区**: 大块黏膜下结构成纤维（**H&E 验证**），去卷积信号占黏膜下层主体 [r1]
- **周隐窝 S2 带（`F3` hillock）**: 周隐窝 telocyte 的 `F3` 信号随绒毛抬升形成 hillock（对应 [[fibroblast_col15a1_progenitor]]，IHC 11/15/20 PCW 验证）[r1]
- **深部血管周围 S3**: [[fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche]] 在 ST 中**紧邻血管**；成人样本中该簇**围绕大血管**聚拢，被解释为「血管龛细胞」[r1]
- **肌间神经丛**: 呈**颗粒状排列**的 `RET` 信号，与 [[ens_glia]] / 神经元簇的空间位置一致（`RET` 亦为 Hirschsprung 疾病基因，见 [[fetal_gut_hpo_disease_gene_mapping]]）[r1]
- **成人黏膜下淋巴滤泡**: [[fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut]] 与 **B / T / 髓系**细胞共定位，配对 `CCR7`–`CCL19` 趋化轴 [r1]
- **深部空间模块 3**: EC / 周细胞 / 成纤维共定位的 morphogen 模块位于**深层**；对比上皮 Hedgehog 模块的管腔侧定位 → [[fetal_gut_moving_morphogen_gradient_rspo3_wnt2b]] [r1]

## Cell Roster

### fetal (12 PCW n=5; 19 PCW n=1)
- **Epithelial**: [[fetal_intestinal_stem_progenitor_vtn_onecut2_gata4]]（12 PCW 前的弥散干性态）、[[colon_best4_enterocyte_otop2_otop3_ca7]]（隐窝–绒毛形成前后均存在，频率不随绒毛单位变化）、[[intestinal_enterocyte]]、EEC 亚群 [r1]
- **Fibroblast**: [[fibroblast_col15a1_progenitor]]（S2 `F3` hillock）、[[fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche]]（血管旁）、[[fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut]]（12 PCW 前**缺如**）[r1]
- **Mesothelium / Muscularis / Myofibroblast**: 间皮 `WNT2B` 源（`RSPO3` 于 12 PCW 前高、随深度衰减）；肌间神经丛 `RET+`；成熟肌成纤维细胞 16 PCW 起 → [[muscularis_smooth_muscle_progenitor_plpp2]] [r1]
- **Vascular**: 小血管散布 → 大血管成簇；[[pericyte_angpt2_tie1_ec_crosstalk_fetal_gut]] 在成人样本中围绕大血管聚集 [r1]
- **Neural (ENS)**: [[ens_glia]]、[[ens_glia_colonic_gfra3_lymphoid_associated]]（15 PCW 起靠近淋巴滤泡）[r1]
- **Immune**: 12 PCW 后 influx 的 naive T / NK / ILC1 / ILC3（见 [[fetal_gut_immune_influx_12pcw_lti_ilc3_niche]]），空间上与 S4 成纤维相邻 [r1]

### adult (n=2; 去卷积参考语境)
- **Lymphoid follicle**: [[fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut]] + B / T / 髓系共定位，`CCR7`/`CCL19` 轴 [r1]
- **Large vessels**: [[fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche]] 样信号围绕大血管 [r1]

## Annotation Pitfalls

- **ST 点身份是去卷积结果，非直接观测**：上皮/基质/免疫三套成人参考（Parikh 2019、Wang 2020、Kinchen 2018、Smillie 2019）被用于把 ST spot 解析为细胞类型；**参考集是成人成体组织**，套用到胎儿组织存在**发育期签名缺失**的系统偏差，低置信点不得作为阴性证据 [r1]
- **样本量极小且有缺失**：12 PCW n=5、19 PCW n=1、成人 n=2——**19 PCW 与成人亚组各仅 1–2 例**，任何跨时间点的空间差异都是**描述性**的，无统计功效 [r1]
- **空间模块共定位 ≠ 因果**：13 个「空间共定位模块」由模块评分在切片上的相关给出，**不证明**配体–受体方向或信号传递；方向性仅来自 scRNA 层面的表达与文献先验 [r1]
- **`RET` 颗粒状信号**：肌间神经丛的 `RET` 定位同时是疾病基因信号，缺如/减弱**不能**直读为 Hirschsprung 表型（本文为正常胎儿组织）[r1]
- **hillock 计数以 IHC 为准**：`F3` hillock 的时序（11/15/20 PCW）由 IHC 给出，**ST 层面**的同一结论受斑点分辨率限制 [r1]
- **与 adult-ST 的时间轴混淆**：成人 2 例被用作去卷积的落点参考，其滤泡/大血管定位不可回推为「胎儿期已如此」 [r1]

## References

- [r1] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., Ashley, N., Khamis, D., Fowler, C., Morrissey, E., Cunningham, C., Johnson, P. R. V., Koohy, H., & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **层位角色**：本页只承载**空间锚定**（哪些细胞在哪个组织层、哪些模块与谁共定位）；细胞身份门控与 marker 一律回到各自的 `cell_identity` 页，本页**不抄写 scalar marker 表**。
- **切片构成**：8 sections / 5 samples —— 12 PCW n=5、19 PCW n=1、成人 n=2；空间转录组平台为 array-based ST（点阵式），与 [[fawknercorbett2021_human_fetal_intestine_atlas]] 的 droplet scRNA-seq 非同平台 [r1]
- **去卷积参考**：上皮 Parikh 2019（barrier tissue cells）/Wang 2020、基质 Kinchen 2018（S1–S4 体系）、免疫 Smillie 2019（UC 结肠免疫）——三套成人参考构成 ST 点身份字典 [r1]
- **空间模块**：13 个「空间共定位」+ 11 个「细胞类型特异」morphogen 模块（EGF/FGF/Hedgehog/HIPPO/NOTCH/RTK/TGF-β/WNT）→ [[fetal_gut_moving_morphogen_gradient_rspo3_wnt2b]] [r1]
- **门户与下游**：配套交互式检验平台 **STAR-FINDer**；TF 模块（464 个中 306 时间相关、44 位置相关）以 AUC 评分被映射到空间位点 [r1]
- **待补**：19 PCW 与成人亚组的样本扩增；原位（smFISH/IHC）对去卷积结果的逐层验证；空间配体–受体分析（本文以共定位替代）。