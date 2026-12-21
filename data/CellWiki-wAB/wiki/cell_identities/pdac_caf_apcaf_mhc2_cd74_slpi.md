---
id: pdac_caf_apcaf_mhc2_cd74_slpi
type: cell_identity
granularity: cell_state
title: PDAC Antigen-Presenting CAF (apCAF) — MHC-II+ (H2-Aa/H2-Ab1/Cd74; HLA-DRA/DPA1/DQA1) SLPI+ Saa3+; CD80/CD86/CD40-absent; antigen-specific CD4+ T-cell activation via TCR ligation only
aliases: [apCAF, Antigen-presenting CAF, antigen presenting cancer-associated fibroblast, apCAF (Elyada 2019), PDPN+ MHCII+ CAF]
cl_id: CL:0000057
parent: fibroblast
confused_with: [pdac_caf_icaf_il6_cxcl12_has1_agtr1, pdac_caf_mycaf_acta2_tagln_mmp11, dendritic_cell, pdac_cdc1_clec9a_batf3_ido1]
core_signature:
  rna:
    pos: [CD74, HLA-DRA, HLA-DPA1, HLA-DQA1, SLPI]
    neg: [CD80, CD86, CD40]
    lo: [ACTA2, IL6]
  protein:
    pos: [HLA-DR, CD74, PDPN]
    neg: [CD45, CD31, CD326]
---

# PDAC Antigen-Presenting CAF (apCAF)

> Elyada 2019 新定义的 CAF 亚型：**表达 MHC class II 并可直接向 CD4+ T 细胞呈递抗原，但缺乏经典共刺激分子**的成纤维细胞。核心门控（跨 CAF 门控之上）：`+MHC-II (H2-Aa/H2-Ab1/Cd74; HLA-DRA/HLA-DPA1/HLA-DQA1) +SLPI (+Saa3 mouse)`，**`-CD80 -CD86 -CD40`**，`lo:ACTA2 lo:IL6`[r1]。

## Contexts

### Mus musculus · Pancreas (KPC PDAC; Kras^G12D Trp53^R172H Pdx1-Cre)
- **RNA** (`10x 3' scRNA`, `PDPN+` **MHC-II+** sorted fraction, 20 KPC tumors): +H2-Aa[r1], +H2-Ab1[r1], +Cd74[r1], +Slpi[r1], +Saa3[r1], +Msln[r1], +Clu[r1], +Krt19[r1], -Cd80[r1], -Cd86[r1], -Cd40[r1]
- **Frequency**: **~10.3%** of mouse `PDPN+` CAFs → 小鼠中为**离散簇**[r1]
- **Pan-CAF markers intact**（三态共享）: +Col1a1[r1], +Col1a2[r1], +Pdpn[r1], +Dcn[r1], +Fap[r1], +Vim[r1]
- **Exclusion gate (sort)**: -PTPRC(CD45)[r1], -PECAM1(CD31)[r1], -EPCAM[r1], -E-Cadherin; IMC 与 IHC 复核 `CD45-`/epithelial-，蛋白层对应 -CD45[r1], -CD31[r1], -CD326(EPCAM)[r1]
- **Master regulators** (`ARACNe → msVIPER`, silhouette >0.3): prog:H2-Ab1[r1], prog:Cd74[r1], prog:Bcam(CD239)[r1], prog:F11r(CD321)[r1], prog:Irf5[r1], prog:Stat1（IFNγ→MHC-II）[r1], prog:Nfe2l2[r1], prog:Nfe2l3（抗氧化）[r1]
- **Unique pathways up**: antigen presentation/processing, fatty acid metabolism, MYC targets, MTORC1[r1]

### Homo sapiens · Pancreas (PDAC)
- **RNA** (`10x 3' scRNA`, `CD45-CD31-EpCAM-E-Cadherin-`→`PDPN+` sorted fibroblasts, n=962): +HLA-DRA[r1], +HLA-DPA1[r1], +HLA-DQA1[r1], +CD74[r1], +SLPI[r1], -CD80[r1], -CD86[r1], -CD40[r1]
- **Frequency / cluster status**: **人类 apCAF 不是离散簇** —— 混居于 iCAF 簇内，由 `HLA-DRA` + `CD74` 共表达推断；**20.9%** 的 CAF 共表达 HLA-DRA + CD74[r1]
- **Master regulators (human)**: CD74 与 XBP1 模块活跃（与 iCAF 共享网络背景）[r1]

### Validation layers (mouse + human)
- **RNA ISH**: `H2-Ab1` + `Col1a1` (mouse); `CD74` + `COL1A1` (human)[r1]
- **IHC**: `CD74` + `PDPN` (mouse); `PDGFRβ` + `HLA-DR/DP/DQ` (human)[r1]
- **Imaging Mass Cytometry**: `Collagen I` + `CD74` + `HLA-DR`，且 `CD45-`/epithelial- [r1]
- **Functional**: 见 [[apcaf_antigen_presentation_without_costimulation]] —— OVA323-339 脉冲的 apCAF 诱导 OTII CD4+ T 细胞 `CD25`/`CD69`，**抗原特异性**；iCAF/myCAF 不诱导[r1]

## Distinguishing

- **vs [[pdac_caf_icaf_il6_cxcl12_has1_agtr1]]**: 共享 `PDPN` 与部分网络背景（CD74/XBP1）；iCAF = `+IL6 +CXCL12 +HAS1 +AGTR1`，apCAF = `+MHC-II +SLPI`。**人类侧两者无法靠聚类分离**（apCAF 混居 iCAF 内）→ 须用 `HLA-DRA`/`CD74` 共表达 + master regulator 层[r1]。
- **vs [[pdac_caf_mycaf_acta2_tagln_mmp11]]**: myCAF = `+ACTA2 +TAGLN +MYL9 +POSTN`、`lo:MHC-II`；apCAF 的 MHC-II 高、`lo:ACTA2`[r1]。
- **vs 专业 APCs — [[dendritic_cell]] / [[pdac_cdc1_clec9a_batf3_ido1]]**: apCAF **无 `CD80/CD86/CD40`**（在三类 CAF 中皆低，且相对 `CD45+` 细胞全面低）→ 不能执行经典共刺激；apCAF 亦不表达 cDC1 门控 `CLEC9A/BATF3/XCR1`[r1]。分选时 apCAF 为 `CD45-`，专业 APC 为 `CD45+`[r1]。
- **vs [[fibroblast]]（正常成纤维）**: 共享 `COL1A1/COL1A2/DCN/PDPN`；apCAF 以 MHC-II 程序 + `SLPI` 区分。**MHC-II 阳性不是上皮/免疫来源证据**（Kras/p53 基因型阴性，见 [[caf_mesenchymal_not_emt_origin_genotyping]]）[r1]。

## Annotation Pitfalls

- **人类 apCAF 不是簇 → 全凭聚类会漏检**：人类数据中 apCAF 表现为 iCAF 内的**混居成分**（20.9% CAF `HLA-DRA+CD74+`）；以簇为单位注释会把 apCAF 整体并入 iCAF[r1]。
- **MHC-II 阳性 ≠ 专业 APC**：CAF 的 `H2-Ab1/Cd74` 表达须与 `CD45-`、`COL1A1+` 共门控；否则会被读成 cDC/macrophage[r1]。
- **`Msln/Clu/Krt19` 共表达不是 EMT 证据**：apCAF 表达这些与导管癌共享的基因，但 **Kras^G12D/Trp53^R172H 基因型在所有 CAF 亚型中阴性**（`EpCAM+` 恶性细胞为阳性）→ 间充质来源（[[caf_mesenchymal_not_emt_origin_genotyping]]）[r1]。
- **`Krt19+` CAF 的双细胞污染风险**：apCAF 的角蛋白 19 信号与上皮相邻 → 必须用 `CD45-CD31-EpCAM-E-Cadherin-` 分选门与 IMC/epithelial 阴性复核[r1]。
- **状态不稳定 → 2D 培养会丢表型**：apCAF 在 2D 培养中迅速丢失 `Cd74/H2-Ab1/Slpi/Saa3` 并获得 myCAF 标志（`Pdpn` 不变）；作者需用 **MHCII-EGFP 报告小鼠（H2-Ab1^tm1Hpl）** 分选以在培养前保留 MHC-II（见 [[apcaf_to_mycaf_2d_culture_plasticity]]）[r1]。
- **假阳性共刺激判读**：apCAF 诱导 `CD69/CD25` 只证明 TCR 连接，不证明有效共刺激；作者因此提出「**诱饵受体 / 无能—Treg 诱导**」假说[r1]。

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **subtype 命名来源**：apCAF 由 Elyada 2019 首次定义（小鼠为离散簇，人类为混居成分）[r1]；本页按 `cell_state` 记账（2D 培养可转 myCAF）。
- **跨物种落差**：小鼠 apCAF 簇频率 10.3% of PDPN+ CAFs；人类以 20.9% CAF `HLA-DRA+CD74+` 计 → **两个数字不是同一统计口径**（离散簇 vs 共表达比例），不可直接比较[r1]。
- **功能假说（未证实）**：因缺 `CD80/CD86/CD40`，apCAF 被推测为**诱饵受体（decoy）**，驱动 T 细胞无能（anergy）/ Treg 分化；本页记录该假说为假说层[r1]。
- **模型**：MHCII-EGFP KPC 类器官原位移植 → FACS `GFP+` CAF vs `GFP+` 专业 APC，17 h OTII 共培养（见 [[apcaf_antigen_presentation_without_costimulation]]）[r1]。