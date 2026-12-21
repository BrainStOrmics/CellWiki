---
id: cd4_t_temra_gnly
type: cell_identity
granularity: cell_type
title: CD4+ TEMRA / GNLY+ Cytotoxic CD4+ T Cell (CD4_C03-GNLY; highest CD4 clonal expansion)
aliases: [CD4_C03-GNLY, CD4_C03_GNLY, CD4 TEMRA, GNLY+ CD4 T, cytotoxic CD4 T cell, CD4+ cytotoxic T cell]
cl_id: CL:0000624
parent: cd4_t_cell
confused_with: [cd8_t_temra_cx3cr1, cd4_t_tfh_ifng_th1, cd4_t_cxcl13_th1_tfh_mixed, cd4_t_th17_il23r]
core_signature:
  rna:
    pos: [NKG7, PRF1, GNLY, GZMH, GZMB]
    neg: [CD8A, CD8B, FOXP3]
---

# CD4+ TEMRA / GNLY+ Cytotoxic CD4+ T Cell (CD4_C03-GNLY; highest CD4 clonal expansion)

> `NKG7+ PRF1+ GNLY+ GZMH+` 的 CD4⁺ 终末效应状态：**在 12 个 CD4 簇中克隆扩增最高**，跨部位迁移（STARTRAC-migr）量级**可比 CD8 TEMRA**，并与 CD4 TEM 相连；但其**细胞毒活性是否为真实功能在本文仍未被证实**（作者自陈 caveat）[r1]。

## Contexts

### Homo sapiens · Colorectum (CRC, treatment-naive)
- **RNA** (`plate-based full-length scRNA + paired TCRαβ`, 10,805 post-QC T cells / 12 patients; 8 MSS + 4 MSI-H): +NKG7[r1], +PRF1[r1], +GNLY[r1], +GZMH[r1]
- **Cluster**: `CD4_C03-GNLY`（12 个 CD4 簇之一；`CD4+CD25^-/int` TH 分选门内）[r1]
- **STARTRAC-expa**: **CD4 簇中最高的克隆扩增**[r1]
- **STARTRAC-migr**: 迁移量级**与 CD8 TEMRA 相当**（跨血/正常黏膜/肿瘤克隆共享）[r1]
- **STARTRAC-tran**: 与 CD4 TEM 状态相连（CD4 侧对应 CD8 的 TEM→TEMRA 支）[r1]
- **表达特征**: 细胞毒程序 `NKG7/PRF1/GNLY/GZMH`；`CD8A/CD8B` 阴性（否则归 [[cd8_t_temra_cx3cr1]]）[r1]

### Homo sapiens · Colorectum (adjacent normal mucosa / blood)
- **RNA** (`full-length scRNA`): 由 STARTRAC-migr 指示其在血、正常黏膜与肿瘤间存在克隆共享（TEMRA 样迁移属性）[r1]

## Distinguishing

- **vs [[cd8_t_temra_cx3cr1]]**: 共享效应/迁移程序（`PRF1/GZMB/GZMH`、最高 migr），但本页 `+CD4`、`-CD8A/-CD8B`；CD8 TEMRA 另有 `S1PR1/S1PR5/ITGB7` 且 `-PDCD1/-HAVCR2`[r1]。
- **vs [[cd4_t_tfh_ifng_th1]]（CD4_C07-GZMK）**: 后者 `+GZMK/+IFNG/+EOMES/+RUNX3/+TBX21`、肿瘤富集的 Th1-like TEM；本页以 `GNLY/PRF1/NKG7/GZMH` 细胞毒模块定义，`GZMK` 非其核心[r1]。
- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]（CD4_C09-CXCL13）**: 后者 `+CXCL13/+BHLHE40/+HAVCR2/+PDCD1` 且 MSI-H 偏倚；本页不以 CXCL13/BHLHE40 定义[r1]。
- **vs [[cd4_t_th17_il23r]]**: TH17 以 `+IL23R/+RORC/+IL17A` 定义，无细胞毒模块[r1]。

## Annotation Pitfalls

- **细胞毒功能未定论（核心 caveat）**：作者明确指出 `CD4_C03-GNLY` 的**细胞毒性角色 unresolved**；`+GNLY/+PRF1` 只是转录证据，不得写成"具备杀伤功能的 CD4 CTL"[r1]。
- **GNLY/PRF1 的跨细胞 ambient 风险**：细胞毒转录本在同一样本的 CD8 群体中丰度极高，CD4 簇中的检出需警惕 ambient RNA 影响；判读应结合 `-CD8A/-CD8B` 与克隆级一致性[r1]。
- **`CD4` 在 TEMRA 状态亦可低表达**：若 `CD4` 检出弱，不应立即判为 CD8 群，先用 `-CD8A/-CD8B` 排除[r1]。
- **"CD4 TEMRA" 命名是类比**：本文以 STARTRAC-migr/expa 的**行为相似性**类比 CD8 TEMRA，非按 CD45RA/CCR7 经典定义（本文为分选+full-length，未做 CD45RA 门）[r1]。
- **"最高扩增"限于 CD4 簇内比较**：与 CD8 簇（如肿瘤 TEX 的 `MKI67^hi`）比较时不可直接沿用[r1]。
- **TCR 推断为相关性**：与 CD4 TEM 的连接由 clonotype 共享（STARTRAC-tran）推断[r1]。

## References

- [r1] Zhang, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- 父页 [[cd4_t_cell]]；CD8 侧对照见 [[cd8_t_temra_cx3cr1]]，CD8 命运分叉（TEM→TEMRA vs TEM→TEX，TCR 互斥）见 [[cd8_tem_fate_bifurcation_tcr_mutual_exclusivity]]。
- 上游语境：[[crc_t_cell_lineage_tracking_zhang2018]]；克隆指标定义见 [[startrac_lineage_indices]]。