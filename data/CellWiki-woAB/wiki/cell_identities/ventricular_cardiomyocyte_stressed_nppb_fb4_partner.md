---
id: ventricular_cardiomyocyte_stressed_nppb_fb4_partner
type: cell_identity
granularity: cell_state
title: Stressed Ventricular Cardiomyocyte vCM3_stressed (NPPB/BNP, LMCD1, XIRP2, ACTA1, PFKP; IL6R/TNFRSF12A/IL1R1-high)
aliases: [vCM3_stressed, vCM3 stressed, Stressed vCM, NPPB+ stressed ventricular cardiomyocyte, vCM3 (stress)]
cl_id: CL:0000746
parent: ventricular_cardiomyocyte
confused_with: [ventricular_cardiomyocyte_vcm3_smc_like_stress, ventricular_cardiomyocyte, cardiac_activated_fibroblast_fb4_postn, cardiac_purkinje_fiber_cell_gja5_irx3]
core_signature:
  rna:
    pos: [NPPB, LMCD1, XIRP2, ACTA1, PFKP, IL6R, TNFRSF12A, IL1R1]
    neg: [DCN, COL1A1, PTPRC]
---

# Stressed Ventricular Cardiomyocyte vCM3_stressed

> 室间隔（septum, SP）**心肌应激生态位**的心肌侧成员：以 **B 型利钠肽 `NPPB`（BNP）** 为核心读出，叠加机械/细胞骨架应激基因 `LMCD1+ XIRP2+ ACTA1+` 与糖酵解 `PFKP+`，并高表达促炎细胞因子受体 **`IL6R`、`TNFRSF12A`（Fn14）、`IL1R1`/`IL1RAP`**[r1]。在 **DCM 与 HCM** 中扩增[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — interventricular septum SP)
- **RNA** (`snRNA`, 10x Multiome + 3' snRNA-seq 整合图谱): +NPPB[r1], +LMCD1[r1], +XIRP2[r1], +ACTA1[r1], +PFKP[r1], +IL6R[r1], +TNFRSF12A[r1], +IL1R1[r1], +IL1RAP[r1]
- **RNA** (`snRNA`, inherited pan-ventricular program): +MYH7[r1], +MYL2[r1], +TTN[r1]（心室腔室身份，见 [[ventricular_cardiomyocyte]]）
- **Protein / RNA in situ** (`multiplex smFISH`, DCM 标本): `NPPB` 信号与 `COL1A1`+ 活化成纤维区**同区共定位**，验证该应激心肌状态及其成纤维细胞伙伴的**成对定位**[r1]
- **Spatial** (`10x Visium` + `cell2location` v0.1 → spot-by-cell → NMF niched factors): 定义为 **septal myocardial-stress 因子** 的核心细胞成分；Visium 斑点平均约 7 个核，因此为斑块级定位（见 [[cell2location_spatial_deconvolution_nmf]]）[r1]
- **Niched signalling** (`CellPhoneDB`, 仅空间共定位状态、限定区域内): 接收 **`IL6` / `TNFSF10`(TRAIL) / `TNFSF12`(TWEAK) / TGFβ 超家族** 输入（`SMC2_art` 与生态位内基质/免疫细胞），经 `IL6R`、`TNFRSF12A`、`IL1R1`/`IL1RAP` 与 TGFβ 受体转导[r1]
- **Niche partners** (`SP`, 空间共定位): [[cardiac_activated_fibroblast_fb4_postn]]、`EC2_cap`/`EC3_cap`、`EC4_immune`、`SMC2_art`、LYVE1+IGF1+ MP、MoMP、`NK_CD16hi`、`PC3_str`[r1]
- **Genetic association** (`ATAC` openness + GWAS 富集): **心房颤动（AF）** 风险位点在 `vCM3_stressed` 与 `aCM2` 的开放染色质中富集[r1] —— 见 [[ccs_gwas_open_chromatin_pacemaker_enrichment]]

### Homo sapiens · Heart (DCM / HCM — diseased)
- **Abundance delta**: 与 FB4_activated 一起在 **扩张型心肌病（DCM）** 与 **肥厚型心肌病（HCM）** 中扩增（公共数据集再分析 + 本文 deconvolution），被作者读作**两条疾病通路的共享 adverse-remodelling 程序**（见 [[myocardial_stress_niche_tgf_il6_axis]]）[r1]
- **In situ** (`smFISH`, DCM): `NPPB`+ 心肌与 `COL1A1`+ 纤维化带共定位于同一 septal 区[r1]
- **Druggability** (`drug2cell`): 本文药靶结论主要落在 P cells（`HCN1/HCN4`→ivabradine、`GLP1R`→liraglutide、AMPA 受体→perampanel）；本状态以受体（`IL6R`/`TNFRSF12A`/`IL1R1`）为候选而非验证靶点（见 [[drug2cell_druggable_target_scoring]]）[r1]

## Distinguishing

- **vs [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]（最易混的标签冲突）**: 该页的 `vCM3` 是 Litviňuková 2020 体系里的 **SMC-like / 视黄酸响应**状态（`CNN1+ MYH9+ NEXN+ ANKRD1+ FHL1+`），与本页 `vCM3_stressed` 的关键词相同、**簇定义不同**。判别轴：本页以 `NPPB↑` + `IL6R/TNFRSF12A/IL1R1` 促炎受体为门控；SMC-like 页以 `CNN1/MYH9/NEXN/ANKRD1/FHL1` 为门控[r1]。两页 **不互相替换、不合并**；引用 `vCM3` 时必须写明体系（见 [[contradictions]] 台账）。
- **vs [[ventricular_cardiomyocyte]]（泛心室门控）**: 泛 vCM 用 `MYL2+ IRX3/5/6+ HEY2+ PRDM16+ MASP1+`；本状态在此之上叠加应激–促炎程序。`NPPB` 高表达**不可**单独判为肥大/衰竭，须结合生态位与受体面板[r1]。
- **vs [[cardiac_activated_fibroblast_fb4_postn]]**: 生态位内成对但谱系不同 —— 本页 `+TTN/+MYH7/+MYL2`（心肌），FB4_activated 为 `+COL1A1/+POSTN/+TNC`（间质）且无肌节基因[r1]。
- **vs [[cardiac_purkinje_fiber_cell_gja5_irx3]] / 传导系统簇**: 传导系统状态以 `GJA5+ IRX3+ KCNJ3+ MYL4+`（Purkinje）或 `GJA5/KCND2`（AV bundle）定义，与 vCM 转录组最近但不共享 `NPPB` 应激门控[r1]。
- **vs 免疫细胞**: 本页 `-PTPRC`；生态位内的 MP/MoMP/NK 为 `PTPRC+`，两者在 deconvolution 中可被同一斑点混读，需以核内 `TTN/NPPB` 与 `LYZ/CD68` 分read。

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49.5

## Notes

- **粒度**：`cell_state`（`parent: ventricular_cardiomyocyte`）；`cl_id: CL:0000746` 为心肌谱系本体术语借用，非独立 CL 型。
- **`NPPB` 的解读边界**：BNP 是**应力读出**（室壁张力/容量负荷），不是疾病特异标志；在 HCM/DCM 扩增为**群体比例**变化，不能读作单细胞致病性。心力衰竭患者本图谱**未纳入**（供体为无心脏病移植供体），因此 DCM/HCM 扩增来自**公共数据集再分析与 smFISH**，而非本文主图谱的同批次比较[r1]。
- **核内 RNA 偏置**：`NPPB` 为高丰度分泌肽转录本，核内仍可检出；但 `IL6R`/`TNFRSF12A`/`IL1R1` 类受体在 snRNA-seq 中 dropout 偏高，使用本页门控时须按 [[snrna_seq]] 的偏置表放宽阈值。
- **应激程序与取材/解离混淆未解耦**：`XIRP2`/`ACTA1`/`LMCD1` 等机械应激基因可被离体处理诱导；本文未做 dissociation 对照，故不能排除部分签名来自取材处理[r1]。
- **GWAS 富集是状态级富集，不是因果**：AF 风险位点在 `vCM3_stressed` + `aCM2` 的开放染色质中富集，属 MAGMA/开放染色质富集信号，不证明该状态是致病变异的作用位点[r1]（见 [[ccs_gwas_open_chromatin_pacemaker_enrichment]]）。
- **`vCM3` 命名冲突**：本文的 `vCM3_stressed` 与 [Litviňuková 2020] 的 `vCM3`（SMC-like）**不是同一状态** —— 两说并存，引用时必须带体系限定。