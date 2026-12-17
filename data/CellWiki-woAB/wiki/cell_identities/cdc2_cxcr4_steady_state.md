---
id: cdc2_cxcr4_steady_state
type: cell_identity
granularity: cell_state
title: Steady-State HLA-DQB1hi CXCR4+ cDC2
aliases: [C01_cDC2_CXCR4hi, C01_cDC2_CXCR4hi cDC2, Homeostatic cDC2, Steady-state cDC2]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [cdc2_cd1a_langerin_like, cdc2_il1b_proinflammatory, cdc2_fcn1_blood]
core_signature:
  rna:
    pos: [HLA-DQB1, FCER1A, CXCR4, CD1C]
    neg: [IL1B, FCN1, ISG15]
  chromatin:
    motifs: [KLF3, ZNF467, HES4]
---

# Steady-State HLA-DQB1hi CXCR4+ cDC2

> 泛癌髓系图谱中 cDC2 谱系的**基线/稳态参考态**（原聚类 `C01_cDC2_CXCR4hi`）；`HLA-DQB1^hi FCER1A+ CXCR4+`，在肿瘤与配对非癌组织中均匀分布，不表现肿瘤特异性富集 [r1]。

## Contexts

### Human · Pan-cancer (tumor, treatment-naive)
- **RNA** (`10x 5' scRNA-seq`): +HLA-DQB1[r1], +FCER1A[r1], +CXCR4[r1], +CD1C[r1], +HLA-DRA[r1]; 缺乏肿瘤富集簇的炎性/干扰素程序 — `-IL1B`, `-FCN1`, `-ISG15`[r1]
- **Chromatin / Regulon** (`SCENIC`): motif:KLF3[r1], motif:ZNF467[r1], motif:HES4[r1]（区别于 C03 的 PRDM1/BCL6/NFAT5/EGR2-4、C04 的 FOXO1/SP1/CEBPA）[r1]
- **Distribution**：Ro/e 在肿瘤与非癌组织间**无显著偏向**（均匀分布），是 6 个 cDC2 亚群中唯一未被标注为 tumor- 或 blood-enriched 的簇 [r1]
- **Spatial**：无原位验证（本图谱未对该簇做 IHC/IF 定位）[r1]

### Human · Pan-cancer (adjacent non-cancer tissue)
- **RNA** (`10x 5' scRNA-seq`): *inherits Pan-cancer (tumor, treatment-naive)* + 相对肿瘤富集簇而言，本簇在配对癌旁组织中占比更高，构成 cDC2 的稳态背景 [r1]

### Human · Blood (PBMC comparator)
- **RNA** (`10x 5' scRNA-seq`): 循环 cDC2 以 [[cdc2_fcn1_blood]] 为主（Ro/e 4.58）；本稳态簇未见血富集信号 [r1]

## Distinguishing

- **vs [[cdc2_il1b_proinflammatory]]**：C03 为肿瘤富集并高表达 `IL1B/TNF/CCL3/CCL4`；本簇 `IL1B-`、`HLA-DQB1^hi`、分布无肿瘤偏向 [r1]。
- **vs [[cdc2_fcn1_blood]]**：C04 血富集（Ro/e 4.58）且 `FCN1^hi CD163^hi CD14^hi CD5^lo`；本簇 `FCN1-`、`FCER1A+ CXCR4+`[r1]。
- **vs [[cdc2_cd1a_langerin_like]]**：C02 为 `CD1A+ CD207(langerin)+`、非血富集；本簇不表达 langerin 程序 [r1]。
- **vs [[cdc2_isg15_interferon]]**：C05 由 IRF9/IRF7/STAT1 驱动并高表达 `ISG15/IFI6/IFIT1/CXCL10`；本簇为 IRF-低 的稳态 IFN 静息态 [r1]。
- **vs [[cdc2_cxcl9_lamp3_precursor]]**：C06 为肿瘤富集、`CXCL9^hi IDO1+`，是 LAMP3⁺ 成熟 cDC 的前体；本簇无 `CXCL9/IDO1` 且血中亦可见分布 [r1]。

## References

- [r1] Cheng, S., Li, Z., Gao, R., Xing, B., Gao, Y., Yang, Y., ... & Zhang, Z. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell, 184(3), 792-809. | year: 2021 | if: 45.5 | weight: 43

## Notes

- **泛 cDC2 门控**：cDC2 谱系总体为 `CD1C^hi CD1E^hi FCER1A^hi`（cDC1 = `CLEC9A^hi XCR1^hi BATF3^hi`；pDC = `LILRA4^hi`）[r1]；本簇在此门控之上叠加 `HLA-DQB1^hi CXCR4^hi` 与 KLF3/ZNF467/HES4 调控程序 [r1]。
- **注释用途**：作为 cDC2 的稳态参照，用于判断其他亚群（C03/C05/C06）的"肿瘤富集"是否真实；ROGUE 显示 DC 谱系内部纯度最高，簇间可分性较好 [r1]。
- **谱系歧义提示**：本簇与 C02 共享部分 cDC2 谱系基因，属同一 cDC2 连续体的稳态端，而非独立的 Langerhans 细胞；`CD207` 不应在此簇作为阳性判据 [r1]。