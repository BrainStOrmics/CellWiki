---
id: kidney_mononuclear_phagocyte_mnpd_cd163_m2_macrophage
type: cell_identity
granularity: cell_type
title: Kidney MNPd — CD14+ HLA-DR+ CD206/CD163+ M2-Skewed Macrophage (C1QC, MRC1, MAF, RUNX1hi; CX3CR1-low; poor UPEC phagocytosis)
aliases: [MNPd, Kidney MNPd, MNP-d, kMNP-d, kidney CD163+ M2 macrophage, renal M2-skewed macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [kidney_mononuclear_phagocyte_cd14_classical_monocyte_like, kidney_mononuclear_phagocyte_fcgr3a_nonclassical_monocyte_like, kidney_cdc_thbd_xcr1_clec9a_cdc1_cd1c_cdc2, macrophage]
core_signature:
  rna:
    pos: [C1QC, MRC1, CD163, MAF, RUNX1, CD14, HLA-DRA]
    lo: [CX3CR1]
    neg: [CD1C, CLEC9A, XCR1]
  protein:
    pos: [CD206, CD163, CD14, HLA-DR, CD11C]
---

# Kidney MNPd — CD206/CD163+ M2-Skewed Macrophage

> 人肾单核吞噬细胞四簇之一：`CD14+ HLA-DR+`，以 **`CD206`(MRC1)/`CD163`+ M2 偏向**为表面门控，转录程序为 `C1QC`、`MRC1`、`MAF`、`RUNX1`hi，且 **`CX3CR1` 低/缺如**；对 FITC-UPEC 的吞噬显著低于 MNPa（p<0.05）[r1]。本簇与**胎儿 MPhage1**（`F4/80`hi、卵黄囊巨噬细胞样）转录相似，提示该 M2 状态可能是**个体发育保守的驻留程序**而非单纯成体炎症极化[r1]。

## Contexts

### Homo sapiens · Kidney (normal, adult)
- **RNA** (`10x Chromium 3′ scRNA-seq`, 14 成人肾): +C1QC[r1], +MRC1[r1], +CD163[r1], +MAF[r1], +RUNX1(hi)[r1], +CD14[r1], +HLA-DRA[r1], +ITGAX[r1], **lo/neg:CX3CR1**[r1]
- **Protein (surface phenotype, 抗体面板)**: +CD206(MRC1)[r1], +CD163[r1], +CD14[r1], +HLA-DR[r1], +CD11c[r1]
- **Function** (`ex vivo FITC-UPEC phagocytosis assay`): **弱吞噬**；显著低于 [[kidney_mononuclear_phagocyte_cd14_classical_monocyte_like]]（p<0.05）[r1]
- **Spatial (pseudodepth)**: **cortex 富集**，medulla/pelvis 稀少 —— 是 MNP 谱系中**唯一不随深度加深而增多**的簇（见 [[kidney_cortico_pelvic_pseudodepth_immune_zonation]]）[r1]
- **Niche (ligand–receptor)**: **不被 CX3CL1 轴招募**（`CX3CR1` 低/缺如）→ 缺席于肾盂 UPEC 入口的哨兵位置（见 [[kidney_cx3cl1_cx3cr1_phagocyte_positioning_axis]]）[r1]

### Homo sapiens · Kidney (fetal, 7–16 PCW) — 发育对应态
- **RNA** (`10x scRNA-seq`, 6 胎儿肾，27,203 QC'd cells): 成人 MNPd 与**胎儿 MPhage1**（M2 偏向、`F4/80`hi、卵黄囊巨噬细胞样）**转录相似**；MPhage1 在 **7–10 PCW 占优势**，MPhage2（促炎）则在孕后期增多（见 [[fetal_kidney_immune_emergence_clock]]）[r1]
- **Caveat（作者自陈）**: MNP1/MNP2 之分究竟反映**不同个体发育来源（卵黄囊 vs 胎肝）**还是**组织刺激重编程**，**未做命运追踪**，属未决问题[r1]

### Homo sapiens · Kidney (normal, adult) — 正交蛋白层面
- **Mass cytometry** (`flushed kidney`, n=3): 冲洗去血管内细胞后蛋白层面复现 MNP 分簇，确认 CD163/CD206 门控（方法见 [[pseudodepth_spatial_inference_kidney_biopsy]]）[r1]

## Distinguishing

- **vs [[kidney_mononuclear_phagocyte_cd14_classical_monocyte_like]] (MNPa)**: 二者**共享 `CD14+ HLA-DR+ CD11c+`**，因此该泛 MNP 门控**不能**区分；判别轴是 `C1QC/MRC1(CD206)/CD163/MAF/RUNX1hi` + **`CX3CR1` 低/缺如**（MNPa 为 `S100A8/A9+ IL1B+ LYZ+ CX3CR1+`）[r1]。
- **vs [[kidney_mononuclear_phagocyte_fcgr3a_nonclassical_monocyte_like]] (MNPb)**: MNPb 为 `FCGR3A`(CD16)+ `CX3CR1+`、`CD14−`；MNPd 为 `CD14+`、`CX3CR1-lo/neg`[r1]。
- **vs [[kidney_cdc_thbd_xcr1_clec9a_cdc1_cd1c_cdc2]] (MNPc)**: MNPc 为 `CD14− HLA-DRhi` 且带 `THBD/XCR1/CLEC9A` 或 `CD1C`；MNPd 为 `CD14+`、`HLA-DR` 非最高，带巨噬细胞 `C1QC/MRC1` 程序[r1]。
- **vs [[macrophage]]（泛谱系页）**: 本页是肾内四簇框架下的 M2 偏向组织簇；泛巨噬门控（`CD68/C1QA/B/C/APOE/MRC1`）在 MNPd 上阳性，故**不适合**作为簇间判别，只能用 `MAF/RUNX1hi` + `CX3CR1-lo` + 空间（cortex 富集）组合[r1]。

## Annotation Pitfalls

- **「M2」是转录表型速记，不是功能极化测量**：`MRC1(CD206)`/`CD163` 为经典 M2 相关表面蛋白，本簇以此 + `MAF`/`C1QC` 程序判读；作者未做细胞因子刺激极化实验[r1]。
- **`CD163`/`CD206` 非肾特异**：两者在多种组织巨噬细胞（如肝 [[hepatic_stellate_cell]] 邻近的 Kupffer 类巨噬、肿瘤相关巨噬）均阳性；跨器官等同须谨慎。
- **`RUNX1hi` 的力度**：`RUNX1`hi 为簇级相对定量表述，非绝对高表达检查；不宜单用 `RUNX1` 判型[r1]。
- **`CX3CR1` 的阴性不可过度解读**：`CX3CR1` 属低捕获基因，「lo/neg」可能是真实低表达 + dropout 的混合；本页因此把「不被 CX3CL1 轴招募」表述为**簇级观测（低/缺如）**，不写「已证明不迁移」[r1]。
- **成人 vs 胎儿相似性 ≠ 同一细胞**：MNPd ↔ MPhage1 的相似性是**转录相似性**，既无 fate mapping 也无跨时期整合比对；因此本页保留作者的「yolk-sac vs reprogramming」二择未决 caveat，且**禁止**把 `F4/80`hi 当作人细胞门控（`F4/80` 属小鼠 `Adgre1` 命名）[r1]。
- **吞噬结果的方向性**：弱吞噬仅在对 MNPd vs MNPa 的 FITC-UPEC 实验中有统计支持（p<0.05）；不得外推为「MNPd 无吞噬能力」或「MNPd 免疫抑制」[r1]。
- **pseudodepth 为推断值**：cortex 富集来自取样深度代理，不是物理坐标（见 [[pseudodepth_spatial_inference_kidney_biopsy]]）[r1]。

## References

- [r1] Stewart, B. J., Ferdinand, J. R., Young, M. D., Mitchell, T. J., Loudon, K. W., Riding, A. M., ... & Clatworthy, M. R. (2019). Spatiotemporal immune zonation of the human kidney. Science, 365(6460), 1461-1466. 10.1126/science.aat5031 | year: 2019 | if: 44.7 | weight: 41.2

## Notes

- **主图谱 context**: [[stewart2019_human_kidney_immune_zonation]]。
- **CL 锚定说明**：`cl_id: CL:0000235` 借用巨噬细胞 CL 术语；`granularity` 记为 `cell_type`、`parent: macrophage`（谱系借用）。
- **空间-功能耦合**：本簇的「cortex 富集 + 弱 UPEC 吞噬 + `CX3CR1` 低」三者一致地指向一个**驻留/稳态**角色，而非肾盂入口的抗菌哨兵；哨兵角色由 MNPa/MNPb/cDC（`CX3CR1+`）与 [[kidney_pelvic_epithelium_antimicrobial_sentinel]] 承担[r1]。
- **发育语境**：胎儿期免疫细胞功能不成熟（如单核 M1 评分偏低）见 [[fetal_immune_functional_immaturity_kidney]]；此处 MPhage1 的 M2 偏向与该「不成熟」叙述并存，但二者是**不同的读轴**（极化倾向 vs 功能成熟度）[r1]。
- **未做的验证**：无命运追踪（胚胎 vs 成体）、无 `Adgre1`/`MAF`/`RUNX1` 蛋白层定量、无体外极化或杀菌实验。