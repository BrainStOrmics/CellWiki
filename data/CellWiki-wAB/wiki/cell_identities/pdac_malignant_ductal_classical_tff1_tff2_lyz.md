---
id: pdac_malignant_ductal_classical_tff1_tff2_lyz
type: cell_identity
granularity: cell_state
title: PDAC Malignant Ductal Cell — Classical Signature (TFF1+ TFF2+ LYZ+ VSIG2+ CEACAM6+)
aliases: [PDAC classical ductal cell, Classical PDAC subtype cell, Human PDAC ductal subcluster 1/4, TFF1+ TFF2+ malignant ductal cell]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [pdac_normal_ductal_lipid_apoa1_fabp1, pdac_caf_apcaf_mhc2_cd74_slpi]
core_signature:
  rna:
    pos: [TFF1, TFF2, LYZ, VSIG2, CEACAM6]
    neg: [PTPRC, PECAM1, COL1A1]
  protein:
    pos: [EPCAM, KRT19]
    neg: [CD45, CD31]
---

# PDAC Malignant Ductal Cell — Classical Signature

> 人类 PDAC 恶性导管细胞（ductal subcluster 1 与 4）的**经典型（classical）**转录状态：`+TFF1 +TFF2 +LYZ +VSIG2 +CEACAM6`[r1]。肿瘤侧上皮簇富集 KRAS、p53、hypoxia 与 IFNγ/TNFα/IL2-STAT5/complement 程序[r1]。

## Contexts

### Homo sapiens · Pancreas (PDAC)
- **RNA** (`10x 3' scRNA`, 6 untreated primary PDAC + 2 adjacent-normal pancreata, 21,200 viable cells): +TFF1[r1], +TFF2[r1], +LYZ[r1], +VSIG2[r1], +CEACAM6[r1]
- **Cluster mapping**: 人类 ductal 区室被拆为 4 个 subcluster；**classical signature 见于 subcluster 1 与 4**[r1]
- **Exclusion gate**: 上皮恶性细胞取 `EPCAM+`；-PTPRC(CD45)[r1], -PECAM1(CD31)[r1], -COL1A1[r1]，蛋白层对应 -CD45[r1], -CD31[r1]
- **Subtype landscape caveat**: **basal-like 亚型未在本数据中检出** → 本页不设 basal-like 对应页[r1]
- **Tumor-vs-normal enrichment**: 肿瘤上皮簇富集 KRAS、p53、hypoxia 与 IFNγ/TNFα/IL2-STAT5/complement 等通路[r1]
- **Genotype layer**: `EpCAM+` 恶性细胞为 **Kras^G12D/Trp53^R172H 基因型阳性**（对照：所有 CAF 亚型阴性）→ 用于把上皮恶性细胞与 CAF 分开（见 [[caf_mesenchymal_not_emt_origin_genotyping]]）[r1]

## Distinguishing

- **vs [[pdac_normal_ductal_lipid_apoa1_fabp1]]**: 该 subcluster 2 仅见于**癌旁正常胰腺**，表达 `APOA1/FABP1/ADIRF`（脂质代谢、神经内分泌样）；classical 恶性簇以 `TFF1/TFF2/VSIG2/CEACAM6` 区分[r1]。
- **vs 其它 ductal subcluster（3）**: subcluster 3 = `SPP1, CLU, MMP7, CTGF, COL18A1, CTRB2, CFTR`（neural-invasive 中间态）→ 与 classical 簇的 `TFF1/TFF2` 正交互斥[r1]。
- **vs [[epithelial_cell]]（泛上皮门控）**: 共享 `EPCAM/KRT8/KRT18/KRT19`；classical 状态以 `TFF1/TFF2/LYZ/VSIG2/CEACAM6` 与肿瘤通路富集标注[r1]。
- **vs [[pdac_caf_apcaf_mhc2_cd74_slpi]]**: 注意 apCAF 亦表达 `Krt19`/`Msln`/`Clu`（与导管癌共享的基因）；判别靠 `COL1A1+PDPN+CD45-` 与 `EPCAM+/KRT19-hi`[r1]。

## Annotation Pitfalls

- **`TFF1/TFF2/LYZ` 不是恶性专属**：这些分泌/TFF 家族基因亦见于正常导管/黏液分泌细胞；作为恶性判据须与上皮恶性基因型或 CNV 层互补[r1]。
- **`LYZ` 也强表达于髓系细胞** → `LYZ+` 单基因会与单核/巨噬混淆；须配 `EPCAM/KRT19+` 与 `-PTPRC`[r1]。
- **basal-like 的缺失是采样/检出限制，不是阴性生物学结论**：作者报告 basal-like 未被检出；引用时须写「本数据未检出」，不得写成「PDAC 无 basal-like」[r1]。
- **ductal 区室低丰度**：viable cells 中 ~89% 为免疫细胞（fibroblast 仅 1.75%），上皮所占比例亦低 → 恶性状态集合可能不完整（见 [[pdac_tme_immune_bias_low_fibroblast_yield]]）[r1]。
- **相邻正常胰腺可含肿瘤**：2 例 adjacent-normal 提供了 subcluster 2 的来源背景；subcluster 归属的「normal-only」语义依赖取材标签[r1]。

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **本页粒度**：按 `cell_state` 记账（同一 ductal 区室内的转录状态之一），`parent: epithelial_cell`。
- **命名**：`classical` 为本篇 human ductal subcluster 1/4 的 signature 描述；本库以跨论文通用的 marker 组合命名（`TFF1/TFF2/LYZ/VSIG2/CEACAM6`），cluster 编号仅入 `aliases`。
- **证据强度**：本页为转录组层描述 + 通路富集（MSigDB 风格），未见该亚型独立的蛋白层或原位验证[r1]。