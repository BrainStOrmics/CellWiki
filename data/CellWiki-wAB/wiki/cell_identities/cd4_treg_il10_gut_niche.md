---
id: cd4_treg_il10_gut_niche
type: cell_identity
granularity: cell_state
title: IL10+ Gut-Resident Treg (CD4-Treg-IL10, Primary Tumor-Restricted)
aliases:
- c26_CD4_Treg-IL10
- CD4-Treg-IL10
- IL10+ Treg
- gut-resident Treg
- IL10+ IL23R+ Treg
- CD4_Treg_IL10
cl_id: CL:0000815
parent: cd4_treg
confused_with:
- cd4_treg
- cd4_treg_tnfrsf9
- cd4_treg_klrb1
- cd4_t_th17_il23r
core_signature:
  rna:
    pos:
    - FOXP3
    - IL10
    - IL23R
    - IL1R1
    - BATF
    - PDCD1
    neg:
    - CD8A
    - CXCL13
---

# IL10+ Gut-Resident Treg (CD4-Treg-IL10, Primary Tumor-Restricted)

> 结肠黏膜生态位诱导的 `IL10+ IL23R+ IL1R1+ BATF+` Treg 状态；在原发性结直肠肿瘤与邻近结肠中富集，但**在肝转移灶与邻近肝中极少**，且其 TCR 克隆型与肝转移灶**互斥** —— 属于"土壤型（site-restricted）而非共享克隆扩增型"的抑制性 Treg 程序 [r1]。

## Contexts

### Homo sapiens · Colorectum (CRLM primary tumour, treatment-naive)
- **RNA** (`10x 5' GEX + VDJ CD45+ scRNA`, 323,444 cells / 101 samples / 17 patients): +FOXP3[r1], +IL10[r1], +IL23R[r1], +IL1R1[r1], +BATF[r1], +PDCD1[r1]
- **Cluster**: `c26_CD4_Treg-IL10`（在 78-cluster 整合图谱中的编号）[r1]
- **Marker profile**: **gut-resident 特征**（结肠黏膜 Treg 的常驻程序），与 [[cd4_t_th17_il23r]] 共享 `IL23R` 轴但保留 `FOXP3`[r1]
- **PhenoAligner 分类**: **M-type**（表型比对到原发肿瘤 Pri.CT）[r1]
- **解剖分布**: **Adj.Col / Pri.CT 富集**；**Liv.Mets / Adj.Liv 罕见** —— 与肝生态位 Treg 呈空间隔离[r1]
- **TCR 克隆型**: Pri.CT 专属（**P14 克隆型仅见于原发灶**），与 Liv.Mets **无共享** → 判读为**黏膜生态位诱导（niche-induced）**而非共享克隆扩增[r1]
- **CRLM vs 非转移性 CRC**: 在 **CRLM 患者 Pri.CT 中显著高于非转移性 CRC**（one-tailed Wilcoxon `p` < 0.05）[r1]
- **Cohort**: 17 treatment-naive CRLM（15 腺癌 / 2 神经内分泌；16 AJCC IV / 1 III），6 个解剖部位配对取样 — 见 [[crc_liver_metastasis_multiregion_liu2022]]

### Homo sapiens · Colon (adjacent colon, normal)
- **RNA** (`10x 5' GEX`): 在 Adj.Col 中同样富集，符合 gut-resident 程序的组织归属[r1]

### Homo sapiens · Colorectum (CRC, treatment-naive)
- **RNA** (`plate-based full-length scRNA + paired TCRαβ`, 10,805 post-QC T cells / 12 patients; 8 MSS + 4 MSI-H): +FOXP3[r2], +IL10[r2]
- **Cluster (Zhang 2018)**: `CD4_C11-IL10` —— 12 个 CD4 簇中的 **follicular / normal-mucosa Treg**[r2]
- **解剖分布**: **正常黏膜/滤泡驻留**为主（非肿瘤扩增簇）[r2]
- **TCR 克隆型**: 与肿瘤 Treg（`CD4_C12-CTLA4`，见 [[cd4_treg_tnfrsf9]]）的克隆共享**量级次要**；肿瘤 Treg 的 88% 克隆型为 tumour-private[r2] → 支持**肿瘤 Treg 以 iTreg（原位诱导）为主、黏膜 Treg 招募为辅**的判读[r2]
- **对比**: 血 Treg 对应簇为 `CD4_C10-FOXP3`，三者（血/黏膜/肿瘤）构成 Treg 的腔室三分[r2]。

## Distinguishing

- **vs [[cd4_treg_tnfrsf9]]（c27_CD4_Treg-CTLA4）**: 二者同为 M-type 肿瘤富集 Treg，但**克隆行为相反** —— `Treg-CTLA4` 在 Pri.CT 与 Liv.Mets 之间大量共享 TCR 克隆型（252 shared，`p`=5.32e-75），而本页克隆型为 Pri.CT 专属；本页 `+IL10/+IL23R/+IL1R1/+BATF`，而 CTLA4 型为 `+CTLA4/+CCR8/+LAYN/+TIGIT`[r1]。
- **vs [[cd4_treg]]（泛门控）**: 泛 Treg 以 `+FOXP3/+IL2RA/+CTLA4/+TIGIT/+IKZF2` 定义；本页为在其上叠加 `+IL10/+IL23R/+IL1R1/+BATF` 的组织生态位状态，不能作为独立谱系[r1]。
- **vs [[cd4_treg_klrb1]]**: `KLRB1+` 静息型 Treg 是正常组织的常驻程序（且偏 `lo:TNFRSF9`）；本页以 `IL10/IL23R/IL1R1` 定义且是肿瘤富集的活化程序，两者不是同一状态[r1]。
- **vs [[cd4_t_th17_il23r]]**: Th17 样簇共享 `IL23R/RORC/ITGAE` 但不表达 `FOXP3` 且 `+IL17A`；本页 `+FOXP3/+IL10` 为 Treg 身份，`IL17A` 阴性[r1]。
- **vs [[cd8_t_exhausted_layn]]**: 两者均为 M-type 且 `+PDCD1`，但后者 `+CD8A/+CXCL13/+LAYN`、无 `FOXP3`，且**跨部位共享克隆**（`p`=9.66e-18）[r1]。
- **vs [[cd4_t_treg_il17_rorc]]**: 二者同为黏膜/肠道相关 Treg 程序；本簇为滤泡/正常黏膜驻留（`+IL10/+IL23R`），而后者为**肿瘤内 TH17 共享克隆的 iTreg**（`+RORC/+SATB1`，`FOXP3⁺RORγ⁺` 经 IHC 验证）[r2]。
- **vs [[cd4_treg_tnfrsf9]]（Zhang 2018 `CD4_C12-CTLA4`）**: 在本队列中二者对应的簇号分别为 `CD4_C11-IL10`（本页）与 `CD4_C12-CTLA4`（肿瘤 Treg），克隆共享次要；对应关系见 [[crc_t_cell_lineage_tracking_zhang2018]][r2]。

## Annotation Pitfalls

- **"M-type" ≠ 共享克隆**：PhenoAligner 的 M/N/C 分型只是**表型相似性**，不能推断来源；本页虽被划为 M-type，其 TCR 克隆型却与肝转移灶互斥 —— 表型相似与克隆来源是两个正交的事实（见 [[phenoaligner]]）[r1]。
- **`IL10` 的检出偏低**：`IL10` 为 10x 5′ 低丰度转录本，单细胞层面易 dropout；判定该状态时须依赖 `+IL23R/+IL1R1/+BATF/+FOXP3` 的组合门控[r1]。
- **`IL23R` 跨谱系共享**：`IL23R` 同时标记 [[cd4_t_th17_il23r]] 与 [[cd4_treg_tnfrsf9]] 之外的激活型 Treg，因此 `IL23R+` 不能单独作 Th17 判据[r1]。
- **"Gut-resident profile" 是转录组特征，未做组织驻留蛋白验证**：本队列未做本状态的蛋白层/原位验证（该研究的 IHC/IF 限于 CD68/MARCO 与 CD1C/CD14/CD163 面板）[r1]。
- **"CRLM 原发灶 > 非转移性 CRC" 是小样本 one-tailed 检验**：整合后 Pri.CT 样本量有限，属单向检验的弱显著关联，不宜写成定量效应量[r1]。
- **不能据此推断肝转移灶缺 Treg**：该状态缺失，但 [[cd4_treg_tnfrsf9]] 在 Liv.Mets 中大量存在 —— "Treg 减少"与"这一 Treg 状态减少"必须区分[r1]。
- **"黏膜 Treg 招募"在 CRC 中只解释次要份额**：Zhang 2018 的克隆共享证据（本簇 `CD4_C11-IL10` ↔ 肿瘤 `CD4_C12-CTLA4` 共享量级低，而肿瘤 Treg 的 88% 为 tumour-private 克隆型）提示肿瘤 Treg 主体并非本簇迁移扩增而来；本簇的"肠黏膜 Treg"身份不应被当作肿瘤 Treg 的主前体池[r2]。
- **`IL10` 在 plate-based full-length 与 10x 5′ 上的可检出性不同**：Zhang 2018 为 plate-based full-length 深测序（~1.25e6 read pairs/cell），`IL10` 相对更易检出；跨平台比较丰度时须标注平台[r1,r2]。

## References

- [r1] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8
- [r2] Zhang, L., Yu, X., Zheng, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature, 564(7735), 268-272. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- 子状态，父页 [[cd4_treg]]；与 [[cd4_treg_tnfrsf9]] 构成"肠型生态位诱导 vs 外周前体共享克隆"的 Treg 二元对照（见 [[seed_soil_malignant_associated_immune_module]]）。
- 上游语境：[[crc_liver_metastasis_multiregion_liu2022]]。