---
id: cd4_t_treg_tnfrsf9
type: cell_identity
granularity: cell_state
title: CD4_C12-CTLA4 Tumour Treg (FOXP3+ CTLA4+; high-expansion subsets TNFRSF9+ TIGIT+)
aliases: [CD4_C12-CTLA4, CD4_C12_CTLA4, c27_CD4_Treg-CTLA4, tumour Treg, Treg-CTLA4, TNFRSF9+ TIGIT+ Treg, activated tumour Treg]
cl_id: CL:0000815
parent: cd4_treg
confused_with: [cd4_treg, cd4_treg_il10_gut_niche, cd4_t_treg_il17_rorc, cd4_treg_klrb1]
core_signature:
  rna:
    pos: [FOXP3, CTLA4, TNFRSF9, TIGIT, IL2RA]
    neg: [CD8A, IL10]
---

# CD4_C12-CTLA4 Tumour Treg (FOXP3+ CTLA4+; high-expansion subsets TNFRSF9+ TIGIT+)

> 结直肠癌**肿瘤浸润 Treg** 的主体簇：`FOXP3+ CTLA4+`，并在克隆扩增最高的亚群中 `+TNFRSF9/+TIGIT`（表型近似**胸腺来源 tTreg**）；**88% 的克隆性肿瘤 Treg 携带 private 克隆型**，与血/正常黏膜 Treg 的 TCR 共享仅为次要 —— 提示**局部肿瘤抗原驱动的原位扩增**[r1]。

## Contexts

### Homo sapiens · Colorectum (CRC, treatment-naive)
- **RNA** (`plate-based full-length scRNA + paired TCRαβ`, 10,805 post-QC T cells / 12 patients; 8 MSS + 4 MSI-H): +FOXP3[r1], +CTLA4[r1], +IL2RA[r1], +TNFRSF9[r1], +TIGIT[r1]
- **Cluster (Zhang 2018)**: `CD4_C12-CTLA4`（12 个 CD4 簇之一，Treg 门 `CD4+CD25^hi` 分选后富集）[r1]
- **Cross-cohort alias**: 同一细胞类型在 Liu 2022 整合图谱中编号为 `c27_CD4_Treg-CTLA4`（`+CTLA4/+CCR8/+LAYN/+TIGIT`）—— 见 [[crc_liver_metastasis_multiregion_liu2022]]
- **克隆结构**: **88% 的克隆性肿瘤 Treg 具 private clonotype**（仅见于肿瘤），克隆型总库 7,274 / 其中 870 个被 ≥2 细胞共享[r1]
- **扩增亚群**: 簇内 **克隆扩增最高**的细胞为 `+TNFRSF9+`/`+TIGIT+`，转录表型近似 **natural (thymic) Treg**；tTreg 与 iTreg 在同一肿瘤 Treg 簇内共存[r1]
- **STARTRAC-expa / -dist**: 肿瘤 Treg 的扩增与分布峰值位于肿瘤而非血/正常黏膜[r1]
- **跨部位 TCR 共享（次要）**: 与血 `CD4_C10-FOXP3`、正常黏膜 `CD4_C11-IL10` 共享量级低 → 肿瘤 Treg 主体为**原位诱导/原位扩增**而非黏膜 Treg 招募[r1]
- **STARTRAC-tran**: 一部分肿瘤 Treg 与肿瘤 TH 共享克隆，其中 TH17 共享支为 [[cd4_t_treg_il17_rorc]]（`+RORC`）、Th1-like 共享支用 `BACH2`[r1]

### Homo sapiens · Colorectum (adjacent normal mucosa / blood)
- **RNA** (`full-length scRNA`): Treg 在此两腔室中以 `CD4_C11-IL10`（滤泡/黏膜）与 `CD4_C10-FOXP3`（血）为主；`CD4_C12-CTLA4` 型在肿瘤中扩增[r1]

## Distinguishing

- **vs [[cd4_treg]]（泛门控）**: 泛 Treg 为 `+FOXP3/+IL2RA/+CTLA4/+TIGIT/+IKZF2`；本页是**肿瘤富集、克隆扩增**的激活状态，叠加 `+TNFRSF9/+CTLA4` 与 private 克隆型[r1]。
- **vs [[cd4_treg_il10_gut_niche]]（CD4_C11-IL10 / c26）**: 后者 `+IL10/+IL23R/+IL1R1/+BATF`、滤泡/正常黏膜驻留；本页 `+CTLA4/+TNFRSF9/+CCR8`、肿瘤扩增；且克隆行为相反（本页跨部位共享，c26 为原发灶专属）[r1]。
- **vs [[cd4_t_treg_il17_rorc]]**: 后者为 TH17 共享克隆的 iTreg（`+RORC/+SATB1`）；本页的 `+TNFRSF9/+TIGIT` 高扩增亚群为 **tTreg 样**。二者属肿瘤 Treg 的**两个来源支**，不可互换[r1]。
- **vs [[cd4_treg_klrb1]]**: `KLRB1+` 静息型 Treg 偏 `lo:TNFRSF9`、为正常组织常驻程序；本页为肿瘤激活/扩增程序[r1]。
- **vs [[cd8_t_exhausted_layn]]**: 同为肿瘤富集且 `+PDCD1/+TIGIT`，但后者 `+CD8A/+CXCL13/+LAYN`、无 `FOXP3`[r1]。

## Annotation Pitfalls

- **"Treg 高扩增"不等于"全簇同一克隆"**：88% 克隆性 Treg 是 **private** → 肿瘤内是**多克隆局部扩增**，不能用单一 dominant clone 描述整簇[r1]。
- **`TNFRSF9` 只是"最高扩增亚群"的标签，不是整簇门控**：`TNFRSF9/4-1BB` 在簇内呈**梯度**（高扩增亚群阳性），把它当全簇 marker 会低估簇量[r1]。
- **`CD4`/`CTLA4` 在 scRNA 上的可检出性差异**：plate-based full-length 优于 3′ 液滴，但 `FOXP3` 仍需蛋白层（IHC）确认；跨平台套用时优先看 `+CTLA4/+TNFRSF9/+TIGIT`[r1]。
- **tTreg-like 是转录组"近似"**：作者以 `TNFRSF9/TIGIT` 相似性类比胸腺 Treg，**未做谱系溯源**（无 Rag2/TSA 类追踪），不能写成"证明为胸腺来源"[r1]。
- **TCR 共享推断为相关性**：`STARTRAC-tran` 的连接是 clonotype 共享的相关性证据，作者明确 caveat 为**非直接谱系追踪**[r1]。
- **跨癌种注意**：CRC 与 HCC 肿瘤同为 Treg-rich（NSCLC 则 TRM 富集），别把 CRC 的 Treg 优势外推到所有实体瘤[r1]。

## References

- [r1] Zhang, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- 子状态，父页 [[cd4_treg]]；与 [[cd4_treg_il10_gut_niche]] 构成"肿瘤扩增 vs 黏膜驻留"对照，与 [[cd4_t_treg_il17_rorc]] 构成"tTreg 样 vs iTreg(TH17 共享)"对照。
- 上游语境：[[crc_t_cell_lineage_tracking_zhang2018]]；克隆指标定义见 [[startrac_lineage_indices]]。