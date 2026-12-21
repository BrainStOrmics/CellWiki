---
id: fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut
type: cell_identity
granularity: cell_state
title: Fetal Intestinal S4 Lymphoid-Associated Fibroblast (CCL19+ CCL21+ CXCL13+; POSTN+ F3+ PDGFRA+ BMP5+; sole intestinal RANKL/TNFSF11 source)
aliases: [S4 fibroblast, S4 stromal cell, ccl19_ccl21_cxcl13_fibroblast, fetal gut S4 mesenchymal lymphoid organizer, Fetal intestinal LTo-like fibroblast, S4-LAiF]
cl_id: CL:0000057
parent: mlto_cxcl13_mesenchymal_lymphoid_organizer
confused_with: [mlto_cxcl13_mesenchymal_lymphoid_organizer, fibroblast_col15a1_progenitor, fibroblast_adamdec1_lamina_propria, fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche, colon_fibroblast_rspo3_isc_niche_wnt2b]
core_signature:
  rna:
    pos: [CCL19, CCL21, CXCL13, TNFSF11, POSTN, F3, PDGFRA, BMP5]
    neg: [EPCAM, PTPRC, PECAM1, HAND1]
---

# Fetal Intestinal S4 Lymphoid-Associated Fibroblast

> 人胎肠**固有层 S4 成纤维细胞**——按 Kinchen S1–S4 命名法划定的第四类间充质态；核心门控 `CCL19+ CCL21+ CXCL13+`（淋巴趋化因子三联）+ 保留 `POSTN+ F3+ PDGFRA+ BMP5+` 的 S2 样基质签名，并被报道为**全肠道唯一的 RANKL（`TNFSF11`）来源**[r1]。是 `IL7RA+ ID2+` LTi 样 ILC3 的**间充质侧生态位配体方**[r1]。

## Contexts

### Homo sapiens · Small intestine (fetal, 12–22 PCW)
- **RNA** (`10x 3' droplet scRNA-seq`, 76,592 cells / 77 samples / 17 embryos): +CCL19[r1], +CCL21[r1], +CXCL13[r1], +TNFSF11(RANKL)[r1], +POSTN[r1], +F3[r1], +PDGFRA[r1], +BMP5[r1], +VCAM1[r1], +IL7[r1], -EPCAM[r1], -PTPRC[r1], -PECAM1[r1]
- **时间轴**: **12 PCW 之前缺失 (absent pre-12 PCW)**，随发育**比例递增**[r1]——与免疫区室在 12 PCW 的 influx 同相位（见 [[fetal_gut_immune_influx_12pcw_lti_ilc3_niche]]）
- **解剖限制**: **小肠 (SI) 限制**；结肠中未回收对应簇[r1]
- **簇粒度**: S4 由 **2 个簇**构成（同属 `CCL19/CCL21/CXCL13` 三联程序）；论文共解析 16 个成纤维簇 + 4 个肌成纤维簇[r1]
- **配体–受体对（预测）**: S4 → [[ilc3_il7r_lti_like]]（`IL7RA+ ID2+` LTi 样 ILC3）经 **`VCAM1`–`ITGB7`**（黏附）、**`IL7`–`IL7R`**（存活）与 **`CCL19/CCL21`–`CCR7`**（趋化招募）三轴[r1]
- **RANKL 独占性**: S4 是**本文数据中唯一表达 `TNFSF11`（RANKL）的肠道细胞群**——`TNFSF11` 因此可用作 S4 的单向识别门控[r1]
- **Mesenchymal ranking**: 间充质/固有层成纤维为**最大区室（24,081 cells，占全图谱最大宗）**，S4 是其中最小但最具免疫组织功能的簇之一[r1]

### Homo sapiens · Intestine (adult, spatial)
- **Spatial** (`10x Visium`, 8 sections / 5 samples; deconvolved vs Kinchen 2018 stromal reference): S4 与 **B 细胞、T 细胞、髓系**在**黏膜下淋巴滤泡**中共定位；同处可见 `CCR7`/`CCL19` 表达[r1]
- **Interpretation**: 该共定位把 S4 与**成人肠道黏膜下淋巴滤泡的基质支架**直接钉在一起，而非仅由 fetal scRNA 的转录相似性推断[r1]
- **Caveat**: 成人侧为**去卷积**结果（非原位影像或单细胞原位验证）[r1]

### Homo sapiens · Intestine (fetal, spatial)
- **Spatial** (`10x Visium`, 12 PCW n=5 / 19 PCW n=1): S4 与免疫群体在空间模块中的共定位信号随发育增强；同时 13 个空间共定位 morphogen 模块中 S4 不携带 mesothelial/muscularis 的 WNT/RSPO 模块（见 [[fetal_gut_moving_morphogen_gradient_rspo3_wnt2b]]）[r1]

## Distinguishing

- **vs [[fibroblast_col15a1_progenitor]]（S2 / peri-cryptal telocyte）**: S2 为 `F3+ NPY+ FOXL1+`、**上皮周/隐窝周**定位、表达 `BMP2/4/5` 与 `WNT5A/5B`；S4 **保留** `POSTN+ F3+ PDGFRA+ BMP5+` 签名但**另加 `CCL19/CCL21/CXCL13` 趋化因子三联 + `TNFSF11`**，且定位转向**淋巴滤泡**而非隐窝。二者共享 `F3/POSTN` 不足以互认[r1]。
- **vs [[mlto_cxcl13_mesenchymal_lymphoid_organizer]]（mLTo，胎儿 mLN/ileum 12–17 PCW）**: 两者**共享 `CCL19/CCL21/CXCL13` 三联与 `TNFSF11`**。差异在**签名其余部分与取材**：mLTo 以 `UBD+ CLSTN3+ SLC22A3+ APLNR+` 定义、取自**肠系膜淋巴结并可解剖分离**；S4 以 `POSTN+ F3+ PDGFRA+ BMP5+`（S2 样签名）定义、取自**肠壁全层**。**本页 `parent` 挂 mLTo 系谱系借用，不等于两者为同一实体**[r1]。
- **vs [[fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche]]（S3）**: S3 为 `HAND1+ WNT4+ DLK1+`、增殖富集、**血管周生态位**（近大血管）；S4 为 `-HAND1`、`CCL19/CCL21/CXCL13+`、**淋巴滤泡生态位**。S3 是宫内数量占优的原始间充质，S4 是小而晚出的免疫组织者态[r1]。
- **vs [[fibroblast_adamdec1_lamina_propria]]（ADAMDEC1+ 固有层成纤维）**: 后者为成人固有层结构成纤维、`-CCL19/-CCL21/-CXCL13`；S4 带趋化因子三联并指向淋巴聚集物[r1]。
- **vs [[colon_fibroblast_rspo3_isc_niche_wnt2b]]（RSPO3+ 隐窝生态位成纤维）**: 后者以 `RSPO3/WNT2B` 支持 `LGR5+` ISC（WNT 生态位）；S4 为**免疫**生态位（趋化 + RANKL + IL7），二者功能轴不同[r1]。

## Annotation Pitfalls

- **`CXCL13` 单标记歧义**: `CXCL13` 亦是 FDC 与多种淋巴组织组织者基质的标志；**单凭 `CXCL13+` 不足以判 S4**，须联合 `CCL19+ CCL21+`（+ `TNFSF11`/`POSTN`）[r1]。同类坑点在 [[mlto_cxcl13_mesenchymal_lymphoid_organizer]] 已登记。
- **`TNFSF11`(RANKL) 的方向**: 本文把 S4 定为**肠道唯一 RANKL 来源**；但 RANKL 的**受体侧** `TNFRSF11A`(RANK) 由 ILC3/髓系一侧读取，因此「配体–受体轴在生态位两侧分别表达」的读法仍需保留（另见 mLTo 页同一坑点）。`TNFSF11+` 是**配体判据**，不是受体判据[r1]。
- **时间窗互斥**: S4 **pre-12 PCW 缺失**；在 <12 PCW 样本中未检出 S4 **不等于**该样本无淋巴组织化，仅说明该态尚未出现或被采样深度漏掉[r1]。
- **SI 限制**: S4 的 **结肠缺席**是本文 SI vs colon 对比的结论；`CCL19/CCL21/CXCL13` 在其他组织（如 mLN）**另有** mLTo 实体。不得据此宣称「结肠无淋巴组织组织者」——只能说**本数据中结肠未回收 S4 簇**[r1]。
- **成人滤泡共定位为去卷积**: 黏膜下淋巴滤泡的 S4+B/T/myeloid 共定位来自 Visium **去卷积**（对 Kinchen 2018 成人基质参考），非原位单细胞影像[r1]。
- **配体–受体为计算预测**: `VCAM1–ITGB7`、`IL7–IL7R`、`CCL19/CCL21–CCR7` 三对为**转录层共表达/互作预测**，本文**未做**阻断或共培养功能实验[r1]。
- **2 簇不代表 2 种细胞型**: S4 的两个簇共享三联程序，属**同一 cell_state 内的细分**，不宜各建页[r1]。
- **`POSTN/F3/PDGFRA/BMP5` 的 S2 继承性**: S4 保留 S2 样签名说明其可能源于 S2/间充质流；这是**转录相似性**（无谱系示踪），且与「S3 → S1/2/4 分支点（NR2F1 驱动）」的轨迹模型一致但不等于证明（见 [[fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche]]）[r1]。

## References

- [r1] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., ... & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **主图谱页**: [[fawknercorbett2021_human_fetal_intestine_atlas]]；空间子图谱 [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]]。
- **生态位页**: [[fetal_gut_immune_influx_12pcw_lti_ilc3_niche]]（12 PCW 免疫 influx + S4–LTi 生态位）。
- **`cl_id` 说明**: `CL:0000057`（成纤维细胞）为**间充质借用**；本文未给 S4 专用 CO 编号。`parent` 挂 [[mlto_cxcl13_mesenchymal_lymphoid_organizer]] 是**谱系/签名借用**（同样的 `CCL19/CCL21/CXCL13` 三联与 `TNFSF11`），**不表示**两者在组织来源（肠壁全层 vs mLN）或其余签名（`POSTN/F3/PDGFRA/BMP5` vs `UBD/CLSTN3/SLC22A3/APLNR`）上等同——见 Distinguishing。
- **命名坑点**: 本文 S1–S4 沿用 **Kinchen 2018 成人肠道基质命名**（S1 黏膜下结构、S2 隐窝周 telocyte、S3 原始间充质、S4 淋巴组织）；跨数据集比较前须核对命名体系与组织来源[r1]。
- **S4 与 S2 的 885 DEG 背景**: terminal ileum vs colon 的 S2 比较检出 **885 个 DEG**（colon `POSTN`、TI `PDGFRA`），说明**位置身份先于隐窝/绒毛形成** → 见 [[fetal_gut_proximodistal_identity_precrypt_formation]]。S4 的 SI 限制属于同一位置轴的下游表现[r1]。
- **跨文献接续**: 与 Elmentaite 2021 的 mLTo 生态位（[[elmentaite2021_human_intestine_space_time_atlas]]）构成「胎儿肠道-淋巴组织组织者」的双数据集互证；两页**不合并**（不同取样、不同签名补充），仅共享趋化因子三联。
- **待补**: S4 的 `CCL19/CCL21/CXCL13` 与 `TNFSF11` 蛋白层原位验证；S4–ILC3 互作的功能阻断实验；成体肠道中是否存在 S4 等价簇（本文成人侧仅去卷积）。