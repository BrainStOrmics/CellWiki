---
id: fawknercorbett2021_human_fetal_intestine_atlas
type: context
title: Human Fetal Intestinal Spatiotemporal Atlas (Fawkner-Corbett 2021)
species: Homo sapiens
tissue: Intestine
uberon_id: UBERON:0000160
aliases: [Fawkner-Corbett 2021 fetal gut atlas, Human fetal intestinal development atlas, STAR-FINDer, fetal gut spatiotemporal atlas]
conditions: [fetal, normal]
---

# Human Fetal Intestinal Spatiotemporal Atlas (Fawkner-Corbett 2021)

> 人类**肠道发育**的首张**时空单细胞图谱**：**8–22 PCW**、**17 个胚胎 / 77 份肠样本 / 76,592 个细胞**（droplet scRNA-seq，**全层肠壁**而非黏膜活检），解析 **9 个区室 / 101 个簇**，并以 **8 张切片 / 5 份样本**的空间转录组（ST）锚定组织架构。本页是本批 Fawkner-Corbett 2021 衍生 cell_identity / feature 页的**父级上下文**。

## Spatial Compartments

- **上皮（Epithelial，17,622 cells）**: 吸收系（[[intestinal_enterocyte]]、[[colon_best4_enterocyte_otop2_otop3_ca7]]）、分泌系（[[intestinal_enteroendocrine_cell]]、goblet、secretory progenitor）、未分化（近端/远端 TA）与干性（近端/远端 ISC，含 [[fetal_intestinal_stem_progenitor_vtn_onecut2_gata4]]）[r1]
- **固有层 / 黏膜下成纤维（Fibroblast，24,081 cells，最大区室，16 簇）**: 按 Kinchen S1–S4 命名组织，含 [[fibroblast_col15a1_progenitor]]（S2 周隐窝 telocyte 对应）、[[fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche]]（S3 血管龛细胞）、[[fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut]]（S4 淋巴组织相关）[r1]
- **周隐窝 telocyte 带（S2）**: `F3+ NPY+ FOXL1+`，随绒毛抬升形成 **F3 hillock**（IHC 11/15/20 PCW 验证）[r1]
- **肌成纤维细胞（Myofibroblast，4 簇）**: 成熟肌成纤维细胞 **16 PCW** 出现（`RSPO2`），其前体自成纤维细胞与周细胞形成梯度谱[**r1**]
- **血管（Endothelial，12 簇；Pericyte，8 簇）**: 静脉/动脉/淋巴 EC；小血管→大血管随时间过渡（`HEY1`/`SOX13`）；[[pericyte_angpt2_tie1_ec_crosstalk_fetal_gut]]（`PRRX1+ THBS4+ ANGPT2+` 促血管生成）[r1]
- **肠神经系统（Neural，13 簇）**: 5 个胶质簇 + 7 个神经元簇，**最早时间点即已存在**；颗粒状排列的**肌间神经丛**以 ST 的 `RET` 信号确认；[[ens_glia_colonic_gfra3_lymphoid_associated]] 为结肠特异、15 PCW 靠近淋巴滤泡扩张 [r1]
- **肌层（Muscularis，11 簇）**: 环形肌（IM）与纵行肌（OM）**10 PCW 均已存在**；含 [[muscularis_smooth_muscle_progenitor_plpp2]]、`PDGFRA+` 间质细胞与 Cajal 间质细胞；TF：`KLF7`（肌）、`TWIST2`（间质/OM）、`FOXF2`（IM 特异）[r1]
- **间皮（Mesothelium，2 簇）**: 前肌成纤维细胞 `WNT2B` 来源；`RSPO3` 由间皮/肌层向 `LGR5` ISC 传递（见 [[fetal_gut_moving_morphogen_gradient_rspo3_wnt2b]]）[r1]
- **免疫龛**: 12 个免疫簇共 **2,199 cells**；ILC3 与 S4 成纤维构成 **LTi 龛**（见 [[fetal_gut_immune_influx_12pcw_lti_ilc3_niche]]）[r1]

## Cell Roster

### fetal (8–22 PCW; 全层肠壁, 17 embryos / 77 samples)
- **Epithelial**: [[fetal_intestinal_stem_progenitor_vtn_onecut2_gata4]]（<12 PCW，SI 限制）、[[intestinal_stem_cell_lgr5]]（`LGR5` 弥散 → 12 PCW 后定位于隐窝底）、transit-amplifying（近端/远端）、[[intestinal_enterocyte]]、[[colon_best4_enterocyte_otop2_otop3_ca7]]（最早时间点即存在）、[[intestinal_goblet_cell]]、`NEUROG3+` EEC 前体、[[intestinal_enteroendocrine_cell]]（A/M、D、肠嗜铬 I/L/N）、早期 SI Paneth、secretory progenitor [r1]
- **Fibroblast**: S1 黏膜下结构细胞、[[fibroblast_col15a1_progenitor]]（S2 对应）、[[fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche]]、[[fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut]] [r1]
- **Myofibroblast**: 前体（自成纤维/周细胞的梯度谱）、成熟肌成纤维细胞（`RSPO2`，16 PCW 起）[r1]
- **Endothelial / Pericyte**: 静脉、动脉、淋巴 EC；[[pericyte_angpt2_tie1_ec_crosstalk_fetal_gut]]（含早期 cycling 前体与 `WNT6+` 增殖–分化波）[r1]
- **Neural (ENS)**: 神经元与胶质前体（13 簇）、[[ens_glia]][[ens_glia_colonic_gfra3_lymphoid_associated]]（结肠特异 `GFRA3` 原始来源）[r1]
- **Muscularis**: [[muscularis_smooth_muscle_progenitor_plpp2]]（`PLPP2+` → `ACTA2+`）、`PDGFRA+` 间质细胞、Cajal 间质细胞 [r1]
- **Immune**: 巨噬、单核、树突、嗜酸、适应性、ILC 六谱系；<10 PCW 以髓系为主，**12 PCW 后**出现 naive CD4+/CD8+ T、NK、ILC1、ILC3（`IL7RA+ ID2+`，LTi 样，晚期可达免疫细胞 30%）[r1]

### Global delta（沿 8–22 PCW）
- **区室占比**: 间充质为肠壁**最异质、最大**区室（非上皮 78/101 簇：16 成纤维 + 4 肌成纤维 + 2 间皮 + 12 EC + 8 周细胞 + 13 神经 + 12 免疫 + 11 肌）[r1]
- **形态发生时序**: 近–远轴身份**早于**绒毛/隐窝形态发生确立（见 [[fetal_gut_proximodistal_identity_precrypt_formation]]）；成熟吸收/分泌细胞在 12 PCW 前稀少，其后组成趋于成人样 [r1]
- **近–远滞后**: 结肠肌层发育**滞后**于近端；分化肌层（MM/OM/IM）多在 12 PCW 之后 [r1]
- **免疫含量**: 小肠 3–8% vs 结肠 1–2.5%；第一孕期结束前稀少 [r1]

## Annotation Pitfalls

- **胎儿比例 ≠ 成人比例**：`LGR5` 在 12 PCW 前**低且弥散**，不能套用成人隐窝底门控；19 PCW 后 ISC 仍占上皮 18–22%（成人 3–4%），`ASCL2` 模块随时间上升 [r1]
- **周细胞滞后于 EC**：早期 cycling 前体兼具成纤维细胞与原始 `ACTA2+` 细胞特征，判为**成纤维→周细胞过渡**，不可按成体 `-ACTA2` 判读 [r1]
- **cycle 状态影响 mRNA 检出**：G2M/S 期与 G1 期细胞的检出数不同，丰度比较已对此校正；直接比较簇比例须先核对周期分层 [r1]
- **multiplet / negative 比例**：多路复用后有少量 doublet 与阴性细胞，低占比簇的判读需先过 QC [r1]
- **无个体样本重复 / 无随机化盲法 / 无预设样本量**：全部结论为**观察性描述**，非因果；样本量按胚胎数（17）而非供体队列计算 [r1]
- **全层解离的回收偏置**：肌层/神经元等大体积细胞在酶解中系统性流失，肌间神经丛与肌层比例不应读作组织丰度 [r1]

## References

- [r1] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., Ashley, N., Khamis, D., Fowler, C., Morrissey, E., Cunningham, C., Johnson, P. R. V., Koohy, H., & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **建页锚点**：本页为 Fawkner-Corbett 2021 衍生 cell_identity / feature 页的父级上下文；各 `cell_identity` 的 `parent` 一律指向生物学谱系页（如 [[fibroblast]]、[[pericyte]]、[[ens_glia]]、[[smooth_muscle_cell]]），**不指向本页**。
- **数据规模与设计**：76,592 cells / 17 embryos / 77 samples / 8–22 PCW；**全层（full-thickness）**肠壁消化；9 个区室 / 101 个簇；scRNA-seq 覆盖上皮 17,622 cells、成纤维 24,081 cells、免疫 2,199 cells [r1]
- **空间层**：ST 8 张切片 / 5 份样本（12 PCW n=5；19 PCW n=1；成人 n=2），对照成人参考集去卷积（上皮 Parikh 2019 / Wang 2020；基质 Kinchen 2018；免疫 Smillie 2019）——见 [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]] [r1]
- **调控网络层**：**464 个 TF 模块**，其中 **306 个随时间变化、44 个随位置变化**；代表调控子 `ARID3A`（上皮）、`TCF21`（成纤维）、`PAX4`（EEC）、`FOXD1`（末端回肠）[r1]
- **形态发生建模**：**11 个细胞类型特异 + 13 个空间共定位**的 morphogen 模块（EGFR / FGF / Hedgehog / HIPPO / NOTCH / RTK / TGF-β / WNT）→ [[fetal_gut_moving_morphogen_gradient_rspo3_wnt2b]] [r1]
- **疾病基因层**：**749 个 HPO 收录疾病基因**映射到本图谱（`SPINT2`/`DGAT1` 先天性腹泻；`SOX10`/`RET` Hirschsprung AUC 0.814；`HMGA2` 肠旋转不良；`NXN` 脐膨出）→ [[fetal_gut_hpo_disease_gene_mapping]] [r1]
- **方法与门户**：10x 3' scRNA-seq + 寡核苷酸标签抗体多路复用（TotalSeq + 自研 hashtag；早期妊娠样本必须使用自研标签）；Monocle + RNA velocity 轨迹；TF 模块以 AUC 评分——见 [[scrna_10x_3p_antibody_hashtag_multiplex_fetal_gut]]；交互门户 **STAR-FINDer** [r1]
- **跨文献对照**：同为人胎肠图谱，本页与 [[elmentaite2021_human_intestine_space_time_atlas]] 在**取材方式**（全层肠壁 vs 黏膜/解剖区）、**时间窗**（8–22 PCW vs 6–17 PCW 胎儿 + 儿童/成人）与**簇命名**（Kinchen S1–S4 vs `Stromal-1/2/3/4`）上不同，**禁止直接等同簇身份**；两份图谱的胎儿免疫比例与基质命名可互为交叉核对，不互为覆盖。
- **待补**：22 PCW 之后向出生后的延续；黏膜下神经丛的系统取样；单样本层面的重复与独立队列验证。