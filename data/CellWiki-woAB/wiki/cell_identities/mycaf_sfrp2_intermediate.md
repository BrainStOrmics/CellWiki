---
id: mycaf_sfrp2_intermediate
type: cell_identity
granularity: cell_state
title: SFRP2+ SFRP1+ Intermediate Myofibroblast (c16-SFRP2)
aliases: [c16-SFRP2, SFRP2+ fibroblast, SFRP1+ SFRP2+ fibroblast, Proto-myofibroblast, Universal intermediate myofibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [mycaf_lrrc15_terminal, fibroblast_pi16_progenitor, mycaf_hopx_pericyte_derived, icaf_mmp1_inflammatory_myof]
core_signature:
  rna:
    pos: [SFRP1, SFRP2, SFRP4, IGF1, IGF2]
    neg: [LRRC15, PI16, MMP1, EPCAM, PTPRC, PECAM1]
  protein:
    pos: [PDGFRB, CD90]
    neg: [CD45, CD31, CD326]
  chromatin:
    motifs: [NFIA, NFIB, FOXP2]
---

# SFRP2+ SFRP1+ Intermediate Myofibroblast (c16-SFRP2)

> 人类跨组织**通用中间态肌成纤维细胞（proto-myofibroblast）**；核心门控：`SFRP1+ SFRP2+ SFRP4+ IGF1+ IGF2+`，NFIA/NFIB/FOXP2 regulon。抗凋亡，位于 progenitor stream 的**中继节点**（c05 → c16 → c04）。

## Contexts

### Homo sapiens · Multi-tissue Reference (normal)
- **RNA** (`10x scRNA-seq`): +SFRP1[r1], +SFRP2[r1], +SFRP4[r1], +IGF1[r1], +IGF2[r1], -LRRC15[r1], -PI16[r1], -MMP1[r1]
- **Chromatin** (`SCENIC regulon`): motif:NFIA[r1], motif:NFIB[r1], hi:FOXP2[r1]
- **Program** (`signature score`): 肌成纤维细胞签名中等、TGFβ 评分介于祖细胞与终末态之间[r1]；全谱系激活评分梯度中位列中间 → 见 [[fibroblast_activation_score_gradient]]

### Homo sapiens · Multi-tissue (in vitro stimulation)
- **扰动** (`FACS-sorted adjacent-normal fibroblasts + cytokines`): `IL1β + TGFβ` 可将 [[fibroblast_pi16_progenitor]]（c05）诱导为 c16 表型；`TGFB1` 单独强诱导肌成纤维分化；`CXCL12`/`IL6`/`LIF` 维持祖细胞态[r1]
- **Ligand input** (`NicheNet`): `IL1B` 为该簇**首位配体**输入；`TGFB1` 为主要分化刺激[r1]

### Homo sapiens · Breast (tumor)
- **RNA** (`10x scRNA-seq`): c16 显著富集，与 [[fibroblast_pi16_progenitor]] 同在 CM1 附近、但向 myoF 方向过渡[r1]

### Homo sapiens · Lung (tumor)
- **RNA** (`10x scRNA-seq`): c16 富集；与 c05 一起构成 progenitor-stream 主导组织的高比例肌成纤维细胞前体池[r1]

### Homo sapiens · Various tissues (tumor)  <!-- CM1 co-occurrence -->
- **Niche** (`NicheNet / co-occurrence`): niche:cellular_module_CM1[r1]（与 c05-PI16、CX3CR1+ CD8 Temra、CD14+ 单核、LYVE1+ 巨噬细胞共存）→ 见 [[fibroblast_cellular_module_cm1_antitumor]]
- **Lineage** (`RNA velocity / PAGA / CellRank`): [[fibroblast_pi16_progenitor]] → c16 → [[mycaf_lrrc15_terminal]][r1]

## Distinguishing

- **vs [[fibroblast_pi16_progenitor]]（c05-PI16）**: c05 为 `+PI16 +MFAP5 +ACKR3 +FBN1`、`-SFRP1 -SFRP2`；c16 已获得 `+SFRP1/SFRP2/SFRP4` 与 `+IGF2`[r1]。
- **vs [[mycaf_lrrc15_terminal]]（c04-LRRC15）**: c04 为终末态（`+LRRC15 +FAP +COL10A1 +MMP11`），TGFβ/WNT 评分峰值；c16 为 `-LRRC15 -FAP`[r1]。
- **vs [[mycaf_hopx_pericyte_derived]]（c11-HOPX）**: c11 为**外周细胞来源**中间态（`+HOPX +COL4A1 +TCF21 +GBX2`）；c16 为**祖细胞来源**中间态（`+SFRP1/2/4`、NFIA/NFIB）[r1]。
- **vs [[icaf_mmp1_inflammatory_myof]]（c19-MMP1）**: c19 为炎症杂合态（`+MMP1 +CXCL1 +ICAM1 +ISG15`，IFN/TNF 驱动）；c16 为 `-MMP1`、以 IL1β/TGFβ 驱动[r1]。
- **组织特异性 FC**: c16 属**通用肌成纤维**类群（与 c04/c09/c11/c19 同组），非组织限定簇[r1]。

## References

- [r1] Gao, Y., Li, J., Cheng, W., Duan, T., Wang, X., Feng, C., ... & Zhang, Z. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell, 42(10), 1764-1783.e10. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **抗凋亡表型**：`SFRP2`/`SFRP4`（WNT 拮抗剂）+ `IGF1/IGF2` 自分泌轴与抗凋亡、存活相关，是 c16 作为"过渡而不被清除"的结构基础[r1]。
- **跨模态解耦**：`SFRP2` 在 snRNA-seq 中检出稳定，但 `SFRP1` 在 3' 短读长中 dropout 偏高；`IGF1/IGF2` 需注意与组织固有表达混淆[r1]。
- **命名坑点**：c16 被本研究称为 "proto-myofibroblast"；文献中 `SFRP2+` 成纤维常被标为 "SFRP2+ CAF" 或 "WNT-antagonist fibroblast"，语义部分重叠但阈值不一致[r2]。
- **谱系不确定性**：c05 → c16 → c04 链条为**计算推断**（velocity/PAGA/CellRank）+ 体外细胞因子诱导支持，**缺少体内谱系示踪与时间序列实验**[r1] → 见 [[myofibroblast_terminal_differentiation_convergence]]。
- **预后**：c16 属 myoF 侧，纳入 myoF-hi/progF-lo 的差预后方向 → 见 [[progenitor_vs_myofibroblast_proportion_prognosis]]。