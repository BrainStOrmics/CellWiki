---
id: mycaf_hopx_pericyte_derived
type: cell_identity
granularity: cell_state
title: HOPX+ Myofibroblast (c11-HOPX, Pericyte-Derived Intermediate)
aliases: [c11-HOPX, HOPX+ myofibroblast, HOPX+ COL4A1+ fibroblast, Pericyte-derived myofibroblast, Pericyte-stream proto-myofibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [mycaf_lrrc15_terminal, mycaf_sfrp2_intermediate, pericyte, smooth_muscle_cell]
core_signature:
  rna:
    pos: [HOPX, COL4A1, TCF21, BGN, LEF1, CREB3L1]
    neg: [LRRC15, FAP, EPCAM, PTPRC, PECAM1]
  protein:
    pos: [MCAM, PDGFRB]
    neg: [CD45, CD31, CD326]
  chromatin:
    motifs: [GBX2, SOX4, LEF1, CREB3L1]
---

# HOPX+ Myofibroblast (c11-HOPX, Pericyte-Derived Intermediate)

> 跨组织共享（shared）的**肌成纤维细胞中间态**，被认为源自外周细胞（pericyte）分支；核心门控：`HOPX+ COL4A1+ TCF21+ BGN+`，与 [[mycaf_lrrc15_terminal]] 共享 `LEF1`/`CREB3L1` regulon。在**肾硬化**与**胰腺癌**中显著富集。

## Contexts

### Homo sapiens · Multi-tissue Reference (normal)
- **RNA** (`10x scRNA-seq`): +HOPX[r1], +COL4A1[r1], +TCF21[r1], +BGN[r1], -LRRC15[r1], -FAP[r1]
- **Chromatin** (`SCENIC regulon`): motif:GBX2[r1], hi:SOX4[r1]；与 c04 共享 motif:LEF1[r1], motif:CREB3L1[r1]（提示 WNT 耦合的过渡）
- **Program** (`signature score`): 肌成纤维细胞签名高、TGFβ 通路评分高（介于 proto-myofibroblast 与终末态之间）[r1]

### Homo sapiens · Kidney (nephrosclerosis)
- **RNA** (`10x scRNA-seq`, in-house + public): c11 显著扩张[r1]（同期中 c13-HGF 亦扩张）

### Homo sapiens · Pancreas (tumor)
- **RNA** (`10x scRNA-seq`): c11 富集，为**外周细胞富集组织**中 pericyte stream 的代表簇[r1]
- **Niche** (`NicheNet`): `SPP1`（巨噬细胞来源）为该簇**首位配体**输入；`TGFB1` 亦为主要刺激[r1]
- **Lineage** (`RNA velocity / PAGA / CellRank`): [[pericyte]]（c08-RGS5）→ c11 → [[mycaf_lrrc15_terminal]]（c04）[r1]

### Homo sapiens · Liver (cirrhosis / tumor)
- **RNA** (`10x scRNA-seq`): 肝内以 c09-CTNNB1（myofibroblast-like）为主导 pericyte 分支，c11 为次要；pericyte stream 主导组织[r1]

## Distinguishing

- **vs [[mycaf_lrrc15_terminal]]（c04-LRRC15）**: 共享 `LEF1`/`CREB3L1` regulon 与 TGFβ-hi 状态，但 c11 保留 `+HOPX +COL4A1 +TCF21`、**缺失** `LRRC15/FAP/COL10A1`；c04 为终末态[r1]。
- **vs [[mycaf_sfrp2_intermediate]]（c16-SFRP2）**: c16 为 **progenitor stream** 的中间态，以 `+SFRP1/2/4 +IGF1/2`、NFIA/NFIB/FOXP2 regulon 为特征；c11 为 **pericyte stream** 的中间态，以 `+HOPX +COL4A1 +TCF21 +GBX2` 为特征[r1]。
- **vs [[pericyte]]（c08-RGS5）**: 外周细胞 `+RGS5 +ACTA2 +MCAM` 且为壁细胞位置；c11 已获得肌成纤维特征（`+BGN`，TGFβ-hi）并丢失部分壁细胞标志[r1]。
- **vs [[smooth_muscle_cell]]（c01-MYH11）**: c01 以 `MYH11` 为主，属 SMC 样污染/血管壁簇；c11 为 `-MYH11`[r1]。
- **注意**：`TCF21` 亦为肝星状细胞/门管区成纤维相关 TF，肝内 c11 与 c13-HGF 的区分需结合 `HOPX` vs `HGF`[r1]。

## References

- [r1] Gao, Y., Li, J., Cheng, W., Duan, T., Wang, X., Feng, C., ... & Zhang, Z. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell, 42(10), 1764-1783.e10. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **来源证据强度**：pericyte 来源属**计算推断**（velocity/PAGA/CellRank）+ mIHC 的 `MCAM+ PDGFRβ+`→`MCAM+ LRRC15+` 邻近性证据，**无体内谱系示踪**[r1] → 见 [[myofibroblast_terminal_differentiation_convergence]]。
- **跨模态解耦**：`HOPX` 在 snRNA-seq 中相对富集（核内亦稳定），而 `COL4A1` 长转录本在 3' 计数中易偏低；建议联合 `TCF21`/`BGN`[r1]。
- **空间提示**：c11 在肾硬化中的扩张与纤维化进展同步；在胰腺癌中与 SPP1+ 巨噬细胞 niche 共定位（CM6 相关）→ 见 [[fibroblast_cellular_module_cm6_immune_excluded]]。
- **预后**：作为 myoF 组分纳入 myoF-hi/progF-lo 的差预后方向 → [[progenitor_vs_myofibroblast_proportion_prognosis]]。
- **命名坑点**：c11-HOPX 与文献 "HOPX+ CAF" / "pericyte-derived myofibroblast" 常混用；跨数据集合并前须确认 `RGS5` 残余表达与 `LRRC15` 状态[r2]。