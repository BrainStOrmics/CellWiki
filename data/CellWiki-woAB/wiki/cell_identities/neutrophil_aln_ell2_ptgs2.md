---
id: neutrophil_aln_ell2_ptgs2
type: cell_identity
granularity: cell_state
title: Adjacent-Liver Neutrophil States (Neu_05_ELL2, Neu_06_PTGS2)
aliases: [Neu_05_ELL2, Neu_06_PTGS2, ALN neutrophil states, Adjacent-liver neutrophil (ALN), Neu_05, Neu_06]
cl_id: CL:0000775
parent: neutrophil
confused_with: [neutrophil_pbn_s100a12_isg15_txnip, neutrophil_tan_spp1, neutrophil_tan_apoa2_lipid]
core_signature:
  rna:
    pos: [ELL2, PTGS2, CXCL8, S100A8, S100A9]
    neg: [CD3E, MS4A1, HLA-DRA]
  protein:
    pos: [CD66B, CD16B]
    neg: [CD3]
  chromatin:
    motifs: [NFE2L2, CREM]
---

# Adjacent-Liver Neutrophil States (Neu_05_ELL2, Neu_06_PTGS2)

> 肝肿瘤队列中**癌旁肝（ALN，距瘤 ≥ 2 cm）富集**的两簇中性粒细胞，位于 **PBN → ALN → TAN** 有序轨迹的**中间区室**；以 **NFE2L2 与 CREM** 调控子活跃为特征，既非循环池也非肿瘤重编程终末态。

## Contexts

### Homo sapiens · Liver (adjacent non-tumour, PLC; ≥2 cm from tumour)
- **RNA** (`10x 3' scRNA`, unsorted, 34,307 neutrophils / 11 subsets): 簇标签 `Neu_05_ELL2`、`Neu_06_PTGS2`；两簇为 **ALN-enriched**（Ro/e > 1，observed/expected 口径）[r1]
- **Trajectory position**: 有序轨迹的**中间段**——上游为 PBN 三簇（[[neutrophil_pbn_s100a12_isg15_txnip]]），下游为 TAN 六簇（`Neu_01_MMP8`、`Neu_07_APOA2`、`Neu_08_CD74`、`Neu_09_IFIT1`、`Neu_10_SPP1`、`Neu_11_CCL4`）；完整轴见 [[neutrophil_pbn_aln_tan_trajectory]][r1]
- **Regulon**: **NFE2L2 与 CREM 在 ALN + TAN 段活跃**（PBN 段以 SPI1-high 为主）；TAN 段在此基础上再叠加 `MAFG/BHLHE40/HES4`（见 [[tan_tf_regulon_reprogramming]]）[r1]
- **Chromatin** (`scATAC`, FACS-sorted patient neutrophils): PBN/ALN/TAN 三段匹配的可及性谱支持上述调控子分段（SPI1 → NFE2L2/CREM → MAFG/BHLHE40/HES4）[r1]
- **Frequency**: ALN 取自与 PB 配对的 **14 例患者**（AL ≥ 2 cm 距瘤）；ALN 组的比例估计限于该子集[r1]
- **亚型归属**: 本组两簇与 `Neu_01_MMP8`、PBN 三簇同被列入**低频共享簇**，**排除**在主导 cellular module 之外——不参与 TIME 亚型呼叫（见 [[time_subtype_cellular_modules_cm1_cm5]]）[r1]
- **In vitro TAN 诱导的对照面**: 人外周血中性粒细胞与 HepG2 / HCCLM3 / MHCC97H 共培养后，**PBN/ALN 亚群下调**而多数 TAN 亚群上调——ALN 状态被视为被肿瘤信号"替换"的一侧[r1]

### Mus musculus · Liver (pTMC / pTMK, Trp53-cKO 肝癌模型)
- **RNA** (`10x 3' scRNA`, 17,780 neutrophils / 12 clusters): 小鼠亦为**组织特异簇 + 有序轨迹**；跨物种整合提示中性粒细胞状态总体保守（人 `Neu_09/10/11` ↔ 小鼠 `mNeu_10/11/12`）；小鼠侧**未给出与 ALN 组一对一的对应簇号**[r1]

## Distinguishing

- **vs [[neutrophil_pbn_s100a12_isg15_txnip]]（PBN 三簇）**: PBN 组 `SPI1` 调控子最高、带 `S100A12` / `ISG15` / `TXNIP` 与抗病原体/分泌性囊泡程序；ALN 组以 `NFE2L2` + `CREM` 与 `ELL2` / `PTGS2` 区分[r1]。
- **vs [[neutrophil_tan_spp1]] / [[neutrophil_tan_ifit1_pdl1]] / [[neutrophil_tan_ccl4_chemokine]]（TAN 三联体）**: 三联体为**肿瘤内**富集、额外激活 `MAFG/BHLHE40/HES4`，并携带 PD-L1 / CCL4 / SPP1 等效应轴；ALN 组缺此段调控子与效应程序[r1]。
- **vs [[neutrophil_tan_apoa2_lipid]]（`Neu_07_APOA2`）**: `Neu_07` 归**肿瘤内**（TAN 段）且带肝脂代谢签名、预后有利、anti-Ly6G 后保留/扩张；ALN 组不属被耗竭的 TAN 侧，也不带该脂代谢轴[r1]。
- **vs [[neutrophil]]（泛门控）**: 保留 `+CSF3R/+FCGR3B/+CXCR2/+S100A8/+S100A9`、`HLA-DRA-`；本页是叠加组织区室与调控子状态的 `cell_state`，非独立谱系[r1]。

## Annotation Pitfalls

- **"Adjacent liver" 的取样定义很关键**: 本文癌旁肝定义为**距瘤 ≥ 2 cm**；若他数据集把 1–2 cm 的瘤周带也作 "adjacent"，ALN/TAN 边界会混（本页结论仅在 ≥ 2 cm 定义下成立）[r1]。
- **ALN 不是"正常肝中性粒细胞"的同义语**: 癌旁肝仍有肿瘤场效应（field effect）；本页只记录"距原发灶 ≥ 2 cm 的富集态"，不得外推为健康肝常模[r1]。
- **低转录计数参数**: 须用 **100–6,000 genes**（常规 500–6,000）、500 HVGs 上 resolution 0.8，并**剔除 1,514 个技术基因**（线粒体/HSP/核糖体/解离基因）；否则该区室易被过度过滤（见 [[low_transcript_immune_cell_clustering_parameters]]）[r1]。
- **未做抗体富集 + 温和解离**: unsorted、无富集、解离 < 1 h、置冰；跨数据集复现须核对流程[r1]。
- **两簇合页的边界**: `Neu_05_ELL2` 与 `Neu_06_PTGS2` 因**同一组织区室（ALN）+ 同一调控子段（NFE2L2/CREM）+ 同在模块判定中被排除**而合页；**不等于**两簇等价，簇标签本身即 distinguishing marker，记录时不得省略[r1]。
- **轨迹是计算推断**: 有序轨迹由表达/可及性相似性推断，**未做谱系追踪或体外时间序列验证**；"中间态"应写作计算推断而非已证实的发育路径[r1]。
- **Ro/e 口径**: ALN 富集为 observed/expected，>1 记富集；ALN 仅覆盖 14 例患者，勿作人群常模外推[r1]。
- **`PTGS2`(COX-2) 的蛋白/功能未验证**: 本页 `PTGS2` 仅为转录层簇标签，本文未做蛋白或前列腺素功能实验（不排除炎性髓系的普遍上调）[r1]。

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000775`；谱系门控见 [[neutrophil]]。
- 语境页：[[liver_cancer_time_timelaser_xue2022]]；轨迹见 [[neutrophil_pbn_aln_tan_trajectory]]；上游区室 [[neutrophil_pbn_s100a12_isg15_txnip]]。
- 本组**不参与** TIME 亚型呼叫与三联体预后统计（被列为低频共享簇）[r1]。
- 调控子分段（SPI1 → NFE2L2/CREM → MAFG/BHLHE40/HES4）的跨模态证据见 [[tan_tf_regulon_reprogramming]]。