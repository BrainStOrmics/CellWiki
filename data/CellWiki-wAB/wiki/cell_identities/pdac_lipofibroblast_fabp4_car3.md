---
id: pdac_lipofibroblast_fabp4_car3
type: cell_identity
granularity: cell_state
title: PDAC Lipofibroblast (mouse KPC cluster 7) — FABP4+ CAR3+ lipid-droplet fibroblast lineage
aliases: [Lipofibroblast, PDAC lipofibroblast, KPC cluster 7 fibroblast, Fabp4+ Car3+ fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [pdac_caf_mycaf_acta2_tagln_mmp11, pdac_caf_icaf_il6_cxcl12_has1_agtr1, pdac_caf_apcaf_mhc2_cd74_slpi, adipocyte]
core_signature:
  rna:
    pos: [FABP4, CAR3]
    neg: [EPCAM, PTPRC, PECAM1]
  protein:
    pos: [COL1A1]
    neg: [CD45, CD31]
---

# PDAC Lipofibroblast

> 小鼠 KPC 胰腺肿瘤中发现的一个**脂滴相关成纤维细胞簇（cluster 7）**：`+Fabp4 +Car3`，与 apCAF/iCAF/myCAF 三态并列，补足 CAF 分类的第四支[r1]。

## Contexts

### Mus musculus · Pancreas (KPC PDAC; Kras^G12D Trp53^R172H Pdx1-Cre)
- **RNA** (`10x 3' scRNA`, fibroblast-enriched fraction, 8,443 cells → 10 clusters → 4,012 fibroblasts): +Fabp4[r1], +Car3[r1]
- **Pan-CAF markers**（与三态共享）: +Col1a1[r1], +Col1a2[r1], +Dcn[r1], +Pdpn[r1], +Fap[r1], +Vim[r1]
- **Exclusion gate (sort)**: -PTPRC(CD45)[r1], -PECAM1(CD31)[r1], -EPCAM[r1], -E-Cadherin; 蛋白层对应 -CD45[r1], -CD31[r1]
- **Cluster identity**: KPC fibroblast-enriched 分析中的 **cluster 7**；为**小鼠独有**的成纤维细胞簇（人类 fibroblast 分选仅得 2 个 subcluster：iCAF 与 myCAF）[r1]
- **Note on `PDPN` sorting gate**: `PDPN+` 分选的亚型拆分为 `Ly6C+`(iCAF) / `MHC-II+`(apCAF) / `MHC-II-Ly6C-`(myCAF)；本簇在三态排序体系之外（不属任一 sort 门）[r1]

## Distinguishing

- **vs [[pdac_caf_mycaf_acta2_tagln_mmp11]]**: myCAF = `+Acta2 +Tagln +Myl9 +Postn`；lipofibroblast = `+Fabp4 +Car3` 的脂滴程序，无 αSMA 收缩程序[r1]。
- **vs [[pdac_caf_icaf_il6_cxcl12_has1_agtr1]]**: iCAF = `+Il6 +Cxcl1 +Has1 +Ly6c1`；lipofibroblast 不以炎性细胞因子/趋化因子为标志[r1]。
- **vs [[pdac_caf_apcaf_mhc2_cd74_slpi]]**: apCAF = `+H2-Aa/H2-Ab1/Cd74 +Slpi +Saa3`；lipofibroblast 无 MHC-II 程序[r1]。
- **vs [[adipocyte]]**: 共享 `Fabp4` 但成纤维谱系 `+Col1a1/+Dcn/+Pdpn`、`-CD45/-CD31`；本簇属**成纤维细胞**（未报告成熟脂肪细胞形态学）[r1]。

## Annotation Pitfalls

- **`Fabp4` 非成纤维专属**：脂肪细胞、部分髓系细胞亦表达 —— 须与 pan-CAF 门控（`Col1a1/Col1a2/Dcn/Pdpn`）复合判定[r1]。
- **仅在小鼠中报告**：人类 fibroblast 分选（n=962）仅得 iCAF/myCAF 两个 subcluster，**未报告 lipofibroblast 簇**；不可外推到人类[r1]。
- **簇编号依赖分选**：cluster 7 来自 **fibroblast-enriched** 数据（4,012 成纤维细胞）；全套 viable-cell 数据中成纤维细胞仅 ~2%，该簇在无分选数据中不可见（见 [[pdac_tme_immune_bias_low_fibroblast_yield]]）[r1]。

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **与三态关系**：本簇不属「myCAF / iCAF / apCAF」三分体系（该体系的 PDPN+ 排序门里，lipofibroblast 未被独立门控），是同一分选数据中额外出现的第四支成纤维细胞簇[r1]。
- **谱系归属**：Kras/p53 基因型阴性的 CAF 总体结论适用于成纤维细胞群（间充质而非 EMT 衍生，见 [[caf_mesenchymal_not_emt_origin_genotyping]]），但本簇未单独做基因型验证[r1]。
- **证据强度**：本簇在 Elyada 2019 中仅以 `Fabp4`/`Car3` 表达与 cluster 归属描述，未见功能/原位验证 → 记录为**描述性簇**。