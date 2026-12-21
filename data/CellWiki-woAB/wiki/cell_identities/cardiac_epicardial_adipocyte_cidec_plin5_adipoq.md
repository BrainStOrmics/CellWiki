---
id: cardiac_epicardial_adipocyte_cidec_plin5_adipoq
type: cell_identity
granularity: cell_type
title: Epicardial Cardiac Adipocyte (CIDEC+ PLIN5+ ADIPOQ+ TRHDE+ IGF1+; lipid/FA metabolism, endocrine-like)
aliases: [Cluster 11, Cardiac adipocyte, Epicardial adipocyte, EAT adipocyte, Adipocyte (Tucker 2020)]
cl_id: CL:0000448
parent: fibroblast
confused_with: [fibroblast, cardiac_fibroblast_fb3_nox4_igf1, cardiac_mesothelial_epicardial_immune_barrier, hepatocyte]
core_signature:
  rna:
    pos: [CIDEC, PLIN5, ADIPOQ, TRHDE, IGF1, LAMA4]
    neg: [PTPRC, PECAM1, EPCAM]
---

# Epicardial Cardiac Adipocyte

> 成人心脏的**心外膜脂肪细胞**（Tucker 2020 **cluster 11**）：脂滴/脂代谢模块 `CIDEC`（AUC 0.72）、`PLIN5`（0.78）、`ADIPOQ`（AUC 0.82 —— 约 **65% 的脂肪细胞核阳性**，其余细胞类型仅 0.3%），并带 `TRHDE`（0.76）、`IGF1`（0.76），GO 富集为**脂质/脂肪酸代谢、类内分泌**表型[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — epicardium, four chambers)
- **RNA** (`snRNA`, 10x 3' v2, CellBender + scVI, 287,269 nuclei / 7 donors): +CIDEC[r1], +PLIN5[r1], +ADIPOQ[r1], +TRHDE[r1], +IGF1[r1]（全局簇判别阈值：AUC >0.70 且 lnFC >0.60）
- **RNA** (unexpected): +CD96[r1]（AUC 0.73）—— 该基因通常为 T/NK 标记，在本簇的脂肪细胞表达属**作者自陈的意外发现**，不得据此判为免疫细胞
- **In situ / localization** (`snRNA` 取材设计): 脂肪细胞为**心外膜（epicardial）定位** —— 取材的心肌在多数供体中**无脂肪组织浸润**，唯一例外为供体 **P1723 的 RV**，其中心肌内出现脂肪[r1]
- **Compositional delta** (`snRNA`): 脂肪细胞为 9 大细胞类型中规模最小的区室之一（cluster 11），且受上述取材限制而**系统性欠采**[r1]
- **Heritability enrichment** (`LDSC`, cell-type-assigned gene sets): **LDL 胆固醇在脂肪细胞显著富集（P = 0.004）**[r1] —— 本图谱两个非显然遗传学结果之一（另一个为 MI→周细胞 P = 0.001）—— 见 [[cardiac_celltype_heritability_enrichment_ldsc_pericyte_mi_adipocyte_ldl]]
- **Mendelian disease gene mapping**: **`LAMA4`（DCM）映射到脂肪细胞，AUC 0.79**[r1] —— 与 laminin-α4 的血管/基质角色一致，是「心肌病基因 ≠ 心肌细胞基因」的范例
- **eQTL cell-type mapping**: **LV** 中 `C6orf106` → 脂肪细胞（AUC 0.70）；**LA** 中 `PDZRN3` → **脂肪细胞**（AUC 0.76）—— 与 LV 中 `PDZRN3` → 心肌细胞（AUC 0.88）**腔室依赖地换细胞类型**，是 eQTL 归因组织区域特异性的教科书例证[r1]
- **Druggability** (`tier-1 druggable genome`, 1,420 genes): 脂肪细胞拥有最多的细胞类型选择性可药靶基因（**17 个**，AUC >0.70；CM 14、fibroblast 9）[r1]

## Distinguishing

- **vs [[fibroblast]]（及 [[cardiac_fibroblast_fb3_nox4_igf1]]）**: 脂肪细胞与成纤维细胞共享部分间质程序且在本库中 `parent: fibroblast` 借用谱系锚点（见 Notes）；判别轴是 **`PLIN5/CIDEC/ADIPOQ` 脂滴与脂联素程序**，而非 `DCN/ELN/COL1A1` 基质程序[r1]。**`IGF1` 在两页均为标记（FB-S3 AUC 0.69 / 本页 0.76）**，单凭 `IGF1+` **不可**在二者间判别 —— 须联合 `PLIN5+/ADIPOQ+` 与 `NOX4+`。
- **vs [[cardiac_mesothelial_epicardial_immune_barrier]]**: 间皮细胞是心外膜的**单层被覆细胞**（`CCL2/CXCL12/SLPI/RARRES2` 免疫屏障表型），与心外膜下脂肪细胞在位置毗邻但谱系不同；`ADIPOQ+` 不可用于间皮判型。
- **vs [[hepatocyte]]**: 两者同为脂代谢活跃细胞；本簇以 `ADIPOQ/PLIN5/CIDEC` 判型，`-ALB/-APOA1/-EPCAM` 排除肝细胞[r1]。
- **vs 免疫细胞（`CD96` 陷阱）**: `CD96`(AUC 0.73) 在本簇为**非经典表达**；本簇 `-PTPRC`、`-CD3E`，故 `CD96+` 单独阳性**不可**判为 T/NK 细胞[r1]。
- **谱系纯度门控（非本页专属）**: `-PTPRC`（非免疫）、`-PECAM1`（非内皮）、`-EPCAM`（非上皮）[r1]。

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5

## Notes

- **粒度选择**：本页为 `cell_type`（cluster 11 为 17 簇体系中的独立簇）；`parent: fibroblast` **仅借用间充质/基质谱系锚点**（本库无独立 adipose 谱系页），**不表示脂肪细胞是成纤维细胞的下位类型**；`cl_id: CL:0000448` 为脂肪细胞本体术语。
- **命名去除论文前缀**：`Cluster 11` 为本文簇编号（已收入 `aliases`）；跨论文通用名为 "epicardial adipocyte"。
- **取样偏差是首要 caveat**：作者自陈心肌样本**基本无脂肪浸润**（仅 P1723 RV 例外），因此本簇的检出几乎完全来自**心外膜脂肪**；`ADIPOQ` 的 65% vs 0.3% 之外的**丰度类结论不可外推**为「心肌内脂肪细胞占比」，亦不可据本数据推断心肌内脂肪浸润（如 ARVC/肥胖心脏）的细胞组成变化[r1]。
- **`ADIPOQ` 的判别力读法**：65%（脂肪细胞核）vs 0.3%（其他）是本文给出的**最强判别对比**之一，但因分选/取材造成细胞类型高度不平衡，百分比仅作量级参考，非组织占比。
- **`CD96` 的处理**：本簇 `CD96` AUC 0.73 与 T/NK 谱系的既有知识冲突，但本文无蛋白验证；本页**只记录观测**，不据此建立任何免疫学推论。若后续有心脏脂肪细胞 CITE-seq 数据应与蛋白层对照。
- **heritability 与 druggability 的方向性**：LDL 胆固醇的脂肪细胞富集（P = 0.004）与 17 个选择性可药靶基因是**位点/基因集层面**的统计富集，**不是**因果细胞类型证据；作者同时报告心衰变异在任何心脏细胞类型均无显著富集（功效受限）[r1]。
- **snRNA 偏置**：3' poly-A 核内定量，`ADIPOQ`（分泌型）与 `CIDEC/PLIN5`（脂滴相关）在核内的读数低于胞浆 scRNA-seq；核内缺失**不可**读作阴性。本文排除 clusters 5/12、CM-S5、EC-S5 的胞质片段伪影 —— 见 [[cytoplasmic_fragment_artifact_cardiac_snrna]]。