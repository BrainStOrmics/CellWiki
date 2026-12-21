---
id: pdac_caf_mycaf_acta2_tagln_mmp11
type: cell_identity
granularity: cell_state
title: PDAC Myofibroblastic CAF (myCAF) — ACTA2/αSMA+ TAGLN+ MYL9+ MMP11+ POSTN+ HOPX+; peritumoral, TGFβ/SMAD2-3-driven; low IL6/MHC-II
aliases: [myCAF, Myofibroblastic CAF, myofibroblastic cancer-associated fibroblast, myCAF (Elyada 2019), PDPN+ MHCII- Ly6C- CAF]
cl_id: CL:0000057
parent: fibroblast
confused_with: [pdac_caf_icaf_il6_cxcl12_has1_agtr1, pdac_caf_apcaf_mhc2_cd74_slpi, smooth_muscle_cell, pericyte]
core_signature:
  rna:
    pos: [ACTA2, TAGLN, MYL9, MMP11, POSTN, HOPX]
    lo: [IL6, CXCL12, HLA-DRA]
    neg: [EPCAM, PTPRC, PECAM1]
  protein:
    pos: [ACTA2, PDPN]
    neg: [CD45, CD31, CD326]
---

# PDAC Myofibroblastic CAF (myCAF)

> 胰腺癌 CAF 三态之一：紧邻癌细胞/瘤周生态位的肌成纤维细胞态。核心门控（跨 CAF 门控之上）：`+ACTA2(αSMA) +TAGLN +MYL9 +MMP11 +POSTN +HOPX`，且 `lo:IL6 lo:IL8/CXCL1/CXCL2/CXCL12 lo:MHC-II`[r1]。由 **TGFβ/SMAD2-3** 诱导（见 [[icaf_mycaf_opposing_inducers_il1_stat3_vs_tgfb_smad23]]）[r1]。

## Contexts

### Homo sapiens · Pancreas (PDAC)
- **RNA** (`10x 3' scRNA`, tumor-derived fibroblasts, n=962 sorted `CD45-CD31-EpCAM-E-Cadherin-`→`PDPN+` cells): +ACTA2[r1], +TAGLN[r1], +MYL9[r1], +TPM1[r1], +TPM2[r1], +MMP11[r1], +POSTN[r1], +HOPX[r1], lo:IL6[r1], lo:CXCL12[r1], lo:HLA-DRA[r1]
- **Pan-CAF markers (shared with iCAF/apCAF, not subtype-discriminating)**: +COL1A1[r1], +COL1A2[r1], +FAP[r1], +VIM[r1], +PDPN[r1], +DCN[r1]
- **Exclusion gate (sort)**: -PTPRC(CD45)[r1], -PECAM1(CD31)[r1], -EPCAM[r1], -E-Cadherin; 蛋白层对应 -CD45[r1], -CD31[r1], -CD326(EPCAM)[r1]
- **Spatial** (IHC/section inference): niche:peritumoral_adjacent_to_cancer_cells[r1] — myCAF 定位于紧邻癌细胞的瘤周区，与 [[pdac_caf_icaf_il6_cxcl12_has1_agtr1]] 的 desmoplastic 远端区互补[r1]
- **Pathways (VIPER/msVIPER, ARACNe 200-bootstrap network, silhouette >0.36)**: smooth-muscle contraction, focal adhesion, ECM organization, collagen formation[r1]

### Mus musculus · Pancreas (KPC PDAC; Kras^G12D Trp53^R172H Pdx1-Cre)
- **RNA** (`10x 3' scRNA`, `PDPN+` MHC-II/Ly6C **double-negative** sorted fraction, 20 KPC tumors): +Acta2[r1], +Tagln[r1], +Myl9[r1], +Mmp11[r1], +Postn[r1], +Hopx[r1], +Igfbp3[r1], +Thy1[r1], +Col12a1[r1], +Thbs2[r1], +Pdgfrb[r1], myosin program (`Myh11`/`Myom` family)[r1], lo:Il6[r1]
- **Frequency**: **~45.3%** of mouse `PDPN+` CAFs (vs 44.4% iCAF, 10.3% apCAF)[r1]
- **Pathways (mouse VIPER, silhouette >0.3)**: EMT, myogenesis, ECM-receptor interaction[r1]

### Homo sapiens · Pancreas (PDAC) — master regulator layer
- **Regulon/network** (`ARACNe → VIPER/msVIPER`): prog:TGFB1[r1], prog:SMAD2[r1], prog:TWIST1[r1], prog:ZEB1[r1], prog:SNAI1[r1], prog:SOX4[r1], prog:WNT2[r1], prog:WNT5A[r1]; mouse: Heyl, Smad2, Snai1, Twist2, Pdgfrb, myosins, `FAP` active[r1]
- **Inducer axis**: TGFβ/SMAD2-3 → myCAF; 与 IL-1/JAK-STAT3 → iCAF 方向相反（[[icaf_mycaf_opposing_inducers_il1_stat3_vs_tgfb_smad23]]）[r1]

## Distinguishing

- **vs [[pdac_caf_icaf_il6_cxcl12_has1_agtr1]]**: iCAF = `+IL6 +CXCL12 +PDGFRA +CFD +HAS1/+HAS2 +AGTR1`、`lo:ACTA2`，位于 desmoplastic 远端；myCAF = `+ACTA2 +TAGLN +MYL9 +POSTN`、`lo:IL6`，位于瘤周紧邻癌细胞[r1]。**分选门**：两者与 apCAF 共用 `PDPN+` 前提，myCAF 为 `MHC-II- Ly6C-` 双阴性（iCAF = `Ly6C+`，apCAF = `MHC-II+`）[r1]。
- **vs [[pdac_caf_apcaf_mhc2_cd74_slpi]]**: apCAF = `+MHC-II (H2-Aa/H2-Ab1/Cd74; HLA-DRA/DPA1/DQA1) +SLPI +Saa3`；myCAF 的 MHC-II 程序为低[r1]。
- **vs [[smooth_muscle_cell]] / [[pericyte]]**: 共享 `ACTA2/TAGLN/MYL9`（肌成纤维细胞的 αSMA 与壁细胞同源），须以 `+COL1A1 +COL1A2 +DCN +PDPN +FAP`（pan-CAF）与 `-RGS5 -MYH11-high -MCAM` 组合区分；**`ACTA2` 单独不可作 myCAF 门控**[r1]。
- **vs [[fibroblast]]（正常成纤维）**: 共享 `COL1A1/COL1A2/DCN/PDPN`；myCAF 额外获得 αSMA/肌球蛋白收缩程序与 `MMP11/POSTN`[r1]。

## Annotation Pitfalls

- **`PDPN` 不区分 CAF 亚型**：PDPN 是 pan-CAF 表面 marker（PanIN 与 PDAC 中 IHC 已验证），三态皆 `+PDPN`[r1]。要做亚型分派必须叠加 MHC-II / Ly6C 或亚型 marker 集。
- **`ACTA2+` 的假阳性来源**：壁细胞/平滑肌同样 αSMA 强阳性；单凭 ACTA2 会把 pericyte/smooth muscle 混入 myCAF[r1]。
- **EMT 起源混淆的风险**：myCAF 的 `ACTA2/EMT` 程序容易被读作上皮来源；但 Kras^G12D/Trp53^R172H 基因型在**所有 CAF 亚型中为阴性**（EpCAM+ 恶性细胞为阳性）→ 中胚层/间充质来源，非 EMT 派生（见 [[caf_mesenchymal_not_emt_origin_genotyping]]）[r1]。
- **瘤周 vs 远端定位是推断层证据**：myCAF/iCAF 的解剖分工来自瘤周—远端叙述，主要依赖 IHC/IMC 与细胞组分层，非空间转录组原位定量[r1]。
- **人体侧 CAF 样本量小**（n=962）且 fibroblast 仅占 viable cells 的 1.75%；insufficient 采样会把 myCAF:iCAF 比例读偏（见 [[pdac_tme_immune_bias_low_fibroblast_yield]]）[r1]。

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **三态 CAF 分类的定位**：myCAF / iCAF / apCAF 的划分由 Elyada 2019 在 KPC 小鼠上以**离散簇**建立，人类侧 myCAF 与 iCAF 为 fibroblast-enriched sort 的两个 subcluster[r1]。
- **状态可塑性**：myCAF 与 iCAF 之间存在可转换关系（Matrigel + organoid-conditioned medium 中维持的 iCAF，在 2D 单层中转成 myofibroblast），且 apCAF 在 2D 培养中转向 myCAF 表型（见 [[apcaf_to_mycaf_2d_culture_plasticity]]）→ 本页按 `cell_state` 而非 `cell_type` 记账[r1]。
- **master regulator 层证据强度**：ARACNe 网络由 200 次 bootstrap 构建，共活性模块以 silhouette 阈值筛选（mouse >0.3，human >0.36）[r1]；TGFB1/SMAD2 的「myCAF 诱导」方向与体外 TGFβ 刺激既有文献一致，但本页的 regulators 属网络推断层，不应读作因果验证。
- **cross-species 一致性**：人—鼠 iCAF 与 myCAF 的 signature 相互一致，为跨物种 CAF 命名的可迁移性提供支持[r1]。