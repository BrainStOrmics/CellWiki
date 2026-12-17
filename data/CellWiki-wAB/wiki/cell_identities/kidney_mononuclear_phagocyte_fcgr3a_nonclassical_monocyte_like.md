---
id: kidney_mononuclear_phagocyte_fcgr3a_nonclassical_monocyte_like
type: cell_identity
granularity: cell_type
title: Kidney MNPb — FCGR3A (CD16)+ CX3CR1+ Non-Classical-Monocyte-Like Phagocyte
aliases: [MNPb, Kidney MNPb, MNP-b, kMNP-b, kidney CD16+ non-classical monocyte-like phagocyte, renal non-classical monocyte]
cl_id: CL:0000850
parent: nonclassical_monocyte_cx3cr1_homing
confused_with: [kidney_mononuclear_phagocyte_cd14_classical_monocyte_like, kidney_mononuclear_phagocyte_mnpd_cd163_m2_macrophage, kidney_cdc_thbd_xcr1_clec9a_cdc1_cd1c_cdc2, nonclassical_monocyte_cx3cr1_homing]
core_signature:
  rna:
    pos: [FCGR3A, CX3CR1, HLA-DRA, ITGAX]
    neg: [CD14, CD1C, CLEC9A, C1QC]
  protein:
    pos: [CD16, CX3CR1, HLA-DR, CD11C]
---

# Kidney MNPb — Non-Classical-Monocyte-Like Phagocyte

> 人肾单核吞噬细胞四簇之一：以 **`FCGR3A`(CD16)+** 与 **`CD14` 缺如**区别于 MNPa，同为 `CX3CR1+`；全簇 `ITGAX(CD11c)+ HLA-DRA+`（MHC-II 阳性，但非最高，MHC-II 最高者为 MNPc）[r1]。转录程序落在**防御反应（defense response）**基因集上，功能读法是**巡逻/吞噬型**单核样细胞[r1]。

## Contexts

### Homo sapiens · Kidney (normal, adult)
- **RNA** (`10x Chromium 3′ scRNA-seq`, 14 成人肾): +FCGR3A[r1], +CX3CR1[r1], +HLA-DRA[r1], +ITGAX[r1], -CD14[r1]
- **GO / programme** (`DEG 富集`): **defense response**（防御反应）基因程序[r1]
- **Protein (surface phenotype, 抗体面板)**: +CD16(FCGR3A)[r1], +CX3CR1[r1], +HLA-DR[r1], +CD11c[r1], -CD14[r1]
- **Spatial (pseudodepth)**: MNP 谱系整体向 medulla/pelvis 加深（见 [[kidney_cortico_pelvic_pseudodepth_immune_zonation]]）[r1]
- **Niche (ligand–receptor)**: `CX3CR1` ← `CX3CL1`（CNT 与肾盂上皮产生，pelvis 蛋白最高）→ 与 MNPa、cDC 一同被定位到上行性 UPEC 入侵门户（见 [[kidney_cx3cl1_cx3cr1_phagocyte_positioning_axis]]）[r1]

### Homo sapiens · Kidney (normal, adult) — 正交蛋白层面
- **Mass cytometry** (`flushed kidney`, n=3): 在**冲洗去血管内细胞**的肾上做蛋白层面确认，用以排除本簇（及 MNPa）仅代表循环单核污染的可能（方法见 [[pseudodepth_spatial_inference_kidney_biopsy]]）[r1]

## Distinguishing

- **vs [[kidney_mononuclear_phagocyte_cd14_classical_monocyte_like]] (MNPa)**: 唯一稳定的判别轴是 **`FCGR3A`(CD16) 阳性 / `CD14` 阴性**（MNPa 为 `CD14+ FCGR3A-lo/-`）；两者**共享 `CX3CR1+`**，因此 `CX3CR1` 不能用于区分这两个簇，也说明二者处于**同一 CX3CL1 定位轴**上[r1]。
- **vs [[kidney_mononuclear_phagocyte_mnpd_cd163_m2_macrophage]] (MNPd)**: MNPd 为 `C1QC+ MRC1(CD206)+ MAF+ RUNX1hi` M2 偏向巨噬细胞且 **`CX3CR1` 低/缺如**；MNPb 为 `FCGR3A+ CX3CR1+` 且无 C1Q/MRC1 巨噬程序[r1]。
- **vs [[kidney_cdc_thbd_xcr1_clec9a_cdc1_cd1c_cdc2]] (MNPc)**: MNPc 为 `CD14−` 但以 **HLA-DRhi（MHC-II 全 MNP 最高）** 加 `THBD/XCR1/CLEC9A`（cDC1 样）或 `CD1C`（cDC2 样）定型，并带抗原加工呈递/T 细胞共刺激 GO；MNPb 不以这些 cDC 门控阳性[r1]。
- **vs [[nonclassical_monocyte_cx3cr1_homing]]（肺图谱同源簇）**: 两簇同为 `CX3CR1+` 非经典单核样，但**器官与注释体系不同**（人肺图谱 vs 人肾图谱），判别基因集与配体来源（肺：内皮/气道上皮；肾：CNT/肾盂上皮）互不通用；不得跨器官等同[r1]。

## Annotation Pitfalls

- **`CD14` 阴性在 10x 3′ 上不稳**：`CD14` 属中等捕获基因，dropout 可造成「假阴性 MNPb」；判型应结合 `FCGR3A` 阳性方向与簇级节目，而非单看 `CD14` 缺失[r1]。
- **`FCGR3A` 的捕获偏低**：`FCGR3A` 在 3′ 端计数普遍偏低，MNPa/MNPb 的边界因此偏软；本页的 CD16 门控在**蛋白层面（质量流式）**更可靠[r1]。
- **`CD16` ≠ 中性粒细胞**：中性粒细胞的 CD16 由 `FCGR3B` 编码并伴 `CSF3R/CXCR2/FCGR3B` 程序；本簇是 `HLA-DRA+ ITGAX+` 的 MNP，不得与 [[neutrophil]] 混淆[r1]。
- **「non-classical」是转录相似性命名**：作者写 `non-classical-monocyte-like`，未做命运追踪，不能据此断言其在体为循环非经典单核来源[r1]。
- **`CX3CR1` 无定型力**：`CX3CR1+` 见于 MNPa/MNPb/cDC 三者，只提供**空间定位**语义；且 CX3CL1–CX3CR1 归位基于配体–受体表达 + reporter 小鼠蛋白定位，**未做体内趋化/阻断实验**[r1]。
- **pseudodepth 为推断值**：空间读法来自活检取样深度代理，不是物理坐标（见 [[pseudodepth_spatial_inference_kidney_biopsy]]）[r1]。

## References

- [r1] Stewart, B. J., Ferdinand, J. R., Young, M. D., Mitchell, T. J., Loudon, K. W., Riding, A. M., ... & Clatworthy, M. R. (2019). Spatiotemporal immune zonation of the human kidney. Science, 365(6460), 1461-1466. 10.1126/science.aat5031 | year: 2019 | if: 44.7 | weight: 41.2

## Notes

- **主图谱 context**: [[stewart2019_human_kidney_immune_zonation]]。
- **CL 锚定说明**：`cl_id: CL:0000850` 借用非经典单核的 CL 术语；`parent` 挂 [[nonclassical_monocyte_cx3cr1_homing]]（同为 `CX3CR1+` 非经典单核样），仅为谱系借用，**不表示**跨器官同簇等价。
- **三者共用 `CX3CR1` 的分工**：MNPa（吞噬强、`S100A8/A9+ IL1B+`）／MNPb（`FCGR3A+`、防御反应程序）／cDC（`CD14− HLA-DRhi` 呈递）都在 CX3CL1 梯度上被招募，而 **MNPd 因 `CX3CR1` 低/缺如被排除在该轴外**[r1]。
- **未做的验证**：无体内趋化/阻断、无命运追踪；MNPb 的功能层（除 defense-response 程序外）在本文中不及 MNPa 的 FITC-UPEC 吞噬实验明确[r1]。