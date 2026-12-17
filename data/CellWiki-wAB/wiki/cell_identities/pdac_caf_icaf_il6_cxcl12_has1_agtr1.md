---
id: pdac_caf_icaf_il6_cxcl12_has1_agtr1
type: cell_identity
granularity: cell_state
title: PDAC Inflammatory CAF (iCAF) — IL6+ IL8+ CXCL1/2+ CCL2+ CXCL12+ PDGFRA+ CFD+ HAS1/HAS2+ AGTR1+; desmoplastic, distant from cancer cells; IL-1/JAK-STAT3-driven
aliases: [iCAF, Inflammatory CAF, inflammatory cancer-associated fibroblast, iCAF (Elyada 2019), PDPN+ Ly6C+ CAF]
cl_id: CL:0000057
parent: fibroblast
confused_with: [pdac_caf_mycaf_acta2_tagln_mmp11, pdac_caf_apcaf_mhc2_cd74_slpi, pericyte, myofibroblast]
core_signature:
  rna:
    pos: [IL6, CXCL12, PDGFRA, CFD, HAS1, AGTR1]
    lo: [ACTA2, HLA-DRA]
    neg: [EPCAM, PTPRC, PECAM1]
  protein:
    pos: [PDGFRA, PDPN]
    neg: [CD45, CD31, CD326]
---

# PDAC Inflammatory CAF (iCAF)

> 胰腺癌 CAF 三态之一：位于 desmoplastic 基质**远离癌细胞**区域的分泌型炎性 CAF。核心门控（跨 CAF 门控之上）：`+IL6 +CXCL12 +PDGFRA +CFD +HAS1/+HAS2 +AGTR1`，`lo:ACTA2 lo:MHC-II`[r1]。由 **IL-1/JAK-STAT3** 诱导（见 [[icaf_mycaf_opposing_inducers_il1_stat3_vs_tgfb_smad23]]）[r1]。

## Contexts

### Homo sapiens · Pancreas (PDAC)
- **RNA** (`10x 3' scRNA`, tumor-derived `CD45-CD31-EpCAM-E-Cadherin-`→`PDPN+` sorted fibroblast fraction, n=962): +IL6[r1], +CXCL8(IL8)[r1], +CXCL1[r1], +CXCL2[r1], +CCL2[r1], +CXCL12[r1], +PDGFRA[r1], +CFD[r1], +PLA2G2A[r1], +HAS1[r1], +HAS2[r1], +CLU[r1], +EMP1[r1], +LMNA[r1], +DPT[r1], +AGTR1[r1], lo:ACTA2[r1]
- **Network signature set** (ARACNe-derived module): IL6, PDGFRA, CFD, PLA2G2A, HAS1, CXCL2, CCL2, CLU, EMP1, LMNA[r1]
- **Pan-CAF markers (shared, non-discriminating)**: +COL1A1[r1], +COL1A2[r1], +FAP[r1], +VIM[r1], +PDPN[r1], +DCN[r1]
- **Exclusion gate (sort)**: -PTPRC(CD45)[r1], -PECAM1(CD31)[r1], -EPCAM[r1], -E-Cadherin; 蛋白层对应 -CD45[r1], -CD31[r1], -CD326(EPCAM)[r1]
- **Spatial**: niche:desmoplastic_region_distant_from_cancer_cells[r1]
- **Pathways (VIPER/msVIPER, silhouette >0.36)**: IFNγ response, TNF/NF-κB, IL2/STAT5, IL6/JAK/STAT3, complement[r1]
- **Master regulators**: prog:IL1R1[r1], prog:STAT3[r1], prog:NF-κB[r1], prog:IL6[r1], prog:CCL2[r1], prog:EBF2[r1], prog:XBP1[r1], prog:CD74[r1], prog:FCGRT[r1], prog:HIF1A[r1], prog:NFE2L2(Nrf2)[r1], prog:SOD2[r1], prog:AGTR1[r1], prog:CD34[r1]

### Mus musculus · Pancreas (KPC PDAC; Kras^G12D Trp53^R172H Pdx1-Cre)
- **RNA** (`10x 3' scRNA`, `PDPN+` **Ly6C+** sorted fraction, 20 KPC tumors): +Il6[r1], +Cxcl1[r1], +Has1[r1], +Clec3b[r1], +Ly6c1[r1], +Col14a1[r1], lo:Acta2[r1]
- **Frequency**: **~44.4%** of mouse `PDPN+` CAFs (vs 45.3% myCAF, 10.3% apCAF)[r1]
- **Pathways (mouse)**: JAK/STAT, cytokine-receptor interaction, coagulation[r1]
- **Master regulators (mouse)**: prog:Il6[r1], prog:Ly6c1[r1]

### Homo sapiens · Pancreas (PDAC) — TGFβ 受体侧注释
- **Regulon**: human iCAFs 显示活跃的 `TGFBR2`/`TGFBR3`（与 myCAF 侧 TGFβ/SMAD2-3 方向相反），作者解读为可能存在的**负反馈**[r1]

## Distinguishing

- **vs [[pdac_caf_mycaf_acta2_tagln_mmp11]]**: myCAF = `+ACTA2 +TAGLN +MYL9 +POSTN`、`lo:IL6`，瘤周紧邻癌细胞；iCAF = `+IL6 +CXCL12 +PDGFRA +CFD +HAS1`、`lo:ACTA2`，desmoplastic 远端[r1]。**分选门**：`PDPN+` 之下 `Ly6C+` = iCAF（myCAF 为 MHC-II/Ly6C 双阴性）[r1]。
- **vs [[pdac_caf_apcaf_mhc2_cd74_slpi]]**: apCAF = `+MHC-II (H2-Aa/H2-Ab1/Cd74; HLA-DRA/DPA1/DQA1) +SLPI`；iCAF 的 MHC-II 程序低[r1]。**人类侧尤其注意**：apCAF 在人类数据中**不是一个离散簇**，20.9% 的 CAF 共表达 `HLA-DRA` + `CD74`，混居于 iCAF 之内 → 人类 "iCAF" 簇里也含 apCAF 成分[r1]。
- **vs [[smooth_muscle_cell]] / [[pericyte]]**: iCAF 为 `-ACTA2/TAGLN` 且 `+PDGFRA +CFD +DPT`[r1]。
- **vs [[fibroblast]]**: 共享 `COL1A1/COL1A2/DCN/PDPN`；iCAF 以 IL-6/CXCL 分泌程序 + `HAS1/HAS2` + `AGTR1` 区分[r1]。

## Annotation Pitfalls

- **`PDPN+` 不能作亚型门控**：PDPN 为 pan-CAF marker（IHC 已在 PanIN/PDAC 验证），三态皆 `+PDPN`[r1]。
- **`CXCL12/CXCL1/CXCL2/IL6` 的物种与平台 dropout**：10x 3' droplet 中分泌型趋化因子表达低且易 dropout；本页 signature 依赖簇级聚合，非逐细胞阈值可搬[r1]。
- **人类 iCAF 混入 apCAF**：若在人类数据里把 `CD74+/HLA-DRA+` 亚群单列成独立簇，通常失败（非离散簇）；作者改用 master-regulator（CD74/XBP1 活性）与共表达比例推断[r1]。
- **`AGTR1` 的治疗学含义不是门控**：`AGTR1`（losartan 靶点）与 `HAS1/HAS2` 透明质酸合成酶共同支撑「iCAF 是 losartan 的候选细胞靶点、固体应力轴」的假说，属机制/干预层，不得当作注释判据[r1]。
- **`IL6` 与 `Cxcl1` 在不同物种写入不同基因名**：人的 `CXCL8(IL8)` 在鼠中无直系同源基因 → 跨物种不能做等值对照[r1]。

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **视角**：本页按 `cell_state` 记账 —— iCAF 与 myCAF 已在既有文献中显示可互转（Matrigel + organoid-conditioned medium 维持的 iCAF 在 2D 单层转成 myofibroblast）[r1]。
- **固体应力 / losartan 轴**：`AGTR1` + `HAS1/HAS2`（透明质酸合成）→ 基质固体应力；作者提议 iCAF 为 losartan 的候选细胞靶点[r1]。这是**假说层**结论，本页仅记录，不作为本库的干预指南。
- **master regulator 强度**：ARACNe 200-bootstrap 网络 + msVIPER，silhouette 阈值 human >0.36 / mouse >0.3[r1]；`IL1R1/STAT3/NF-κB` 与 IL-1 诱导的 iCAF 转分化一致，但属网络推断层。
- **采样偏置**：fibroblast 仅占 viable cells 的 ~1.75%（human）/ ~2%（mouse），需 fibroblast-enriched FACS 分选才能得到 962 / 4,012 个成纤维细胞（见 [[pdac_tme_immune_bias_low_fibroblast_yield]]）[r1]。