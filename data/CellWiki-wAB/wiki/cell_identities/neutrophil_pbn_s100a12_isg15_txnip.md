---
id: neutrophil_pbn_s100a12_isg15_txnip
type: cell_identity
granularity: cell_state
title: Peripheral-Blood Neutrophil States (Neu_02_S100A12, Neu_03_ISG15, Neu_04_TXNIP) — SPI1-High
aliases: [Neu_02_S100A12, Neu_03_ISG15, Neu_04_TXNIP, PBN neutrophil states, Peripheral blood neutrophil (PB neutrophil), Neu_02, Neu_03, Neu_04]
cl_id: CL:0000775
parent: neutrophil
confused_with: [neutrophil_tan_ifit1_pdl1, neutrophil_aln_ell2_ptgs2, neutrophil_cst7]
core_signature:
  rna:
    pos: [S100A12, ISG15, TXNIP, IFIT1]
    neg: [CD3E, MS4A1, HLA-DRA]
  protein:
    pos: [CD66B, CD16B]
    neg: [CD3]
  chromatin:
    motifs: [SPI1]
---

# Peripheral-Blood Neutrophil States (Neu_02_S100A12, Neu_03_ISG15, Neu_04_TXNIP) — SPI1-High

> 肝肿瘤队列中**外周血（PBN）富集**的三簇中性粒细胞，位于 **PBN → ALN → TAN** 有序轨迹的起点；以 **SPI1 调控子活性最高**、 secretory-vesicle 与抗病原体程序为特征。三簇在本图谱中共为一个组织区室（外周血），故合页记录。

## Contexts

### Homo sapiens · Peripheral blood (PLC / normal-adjacent, treatment-naive)
- **RNA** (`10x 3' scRNA`, unsorted, 34,307 neutrophils / 11 subsets): 簇标签 `Neu_02_S100A12`、`Neu_03_ISG15`、`Neu_04_TXNIP`；三簇为 **PBN-enriched**（Ro/e > 1，observed/expected 口径）[r1]
- **Program**: 分泌性囊泡（secretory-vesicle）与抗病原体（anti-pathogen）签名富集[r1]
- **Regulon**: **SPI1 调控子活性在三簇中最高**（PBN 段的 TF 轴起点；见 [[tan_tf_regulon_reprogramming]]）[r1]
- **Chromatin** (`scATAC`, FACS-sorted patient neutrophils, PBN/ALN/TAN 三段): 与 TAN 段相比，PBN 段缺少 `MAFG/BHLHE40/HES4` 的额外可及性开放，支持其"成熟循环池"身份[r1]
- **Frequency / 亚型归属**: 本组三簇在 TIMELASER 亚型判定中被列为**低频共享簇**并**排除**在主导 cellular module 之外（与 `CD4T_01_CCR7`、`Mo_01_CD14`、`Neu_01_MMP8` 等同处理）——即 PBN 组不驱动 TIME 亚型呼叫（见 [[time_subtype_cellular_modules_cm1_cm5]]）[r1]
- **IMPORTANT 组织前提**: PB 仅在 **14 例患者**中与癌旁肝（AL ≥ 2 cm 距瘤）配对取样，PB 组三簇的比例估计来自该子集[r1]
- **`Neu_03_ISG15` 的干扰素性质**: 该簇为 **IFIT1+**，但 **PD-L1 (CD274) 低**——与肿瘤内 `Neu_09_IFIT1` 的 **IFIT1+ PD-L1-high** 恰成对照，是"干扰素刺激态 vs 肿瘤重编程态"的关键鉴别（见 [[neutrophil_tan_ifit1_pdl1]]）[r1]
- **簇标签基因**: 三簇的命名基因依次为 **S100A12**（`Neu_02`）、**ISG15**（`Neu_03`）、**TXNIP**（`Neu_04`），均在 PBN 段富集并构成各自的 distinguishing marker[r1]
- **门控与蛋白层**: 泛中性粒细胞门控 `+CSF3R/+FCGR3B/+CXCR2/+S100A8/+S100A9`，`-CD3E/-MS4A1/-HLA-DRA`；蛋白层记录为 `+CD66B/+CD16B`、`-CD3`（CITE-seq/mIHC 口径，见 [[neutrophil]]）[r1,r2]

### Mus musculus · Liver (pTMC / pTMK, Trp53-cKO 肝癌模型)
- **RNA** (`10x 3' scRNA`, 17,780 neutrophils / 12 clusters): 小鼠亦见**组织特异簇 + 有序轨迹**；跨物种整合与相关签名基因表达提示中性粒细胞状态在人与小鼠间**总体保守**（人 `Neu_09/10/11` ↔ 小鼠 `mNeu_10/11/12`）[r1]

## Distinguishing

- **vs [[neutrophil_tan_ifit1_pdl1]]（`Neu_09_IFIT1`）**: **同为 IFIT1+ 但不同状态**——本组 `Neu_03_ISG15` 是**外周血、SPI1-high、PD-L1-low**；`Neu_09_IFIT1` 是**肿瘤内、PD-L1 蛋白最高、CD274 染色质可及**并抑制 CD8 T。凡记 "IFIT1+" 必须写明组织区室与 PD-L1 极性[r1]。
- **vs [[neutrophil_aln_ell2_ptgs2]]（`Neu_05_ELL2` / `Neu_06_PTGS2`）**: ALN 组为**癌旁肝**中间态，`NFE2L2` 与 `CREM` 调控子活跃；本组（PBN）为 `SPI1` 最高，二者沿同一轨迹相邻但不重叠[r1]。
- **vs [[neutrophil]]（泛门控）**: 保留 `+CSF3R/+FCGR3B/+CXCR2/+S100A8/+S100A9`；`S100A12` 为本组（尤其 `Neu_02`）额外携带的钙结合蛋白标记[r1]。
- **vs [[neutrophil_cst7]]**: 后者为 **COVID-19 PBMC** 中的 `CST7+ CXCL8+` 炎性簇（另一队列、另一疾病语境）；两者虽同为"外周血中性粒细胞状态"，但 marker 与语境均不可互换，勿跨数据集合并[r1]。

## Annotation Pitfalls

- **三个簇合页的原因与边界**: `Neu_02_S100A12` / `Neu_03_ISG15` / `Neu_04_TXNIP` 因**同一组织区室（外周血）+ 同一 TF 段（SPI1-high）+ 共同被排除在亚型模块之外**而合页；**不等于**三者生物学等价，簇名中的基因是该簇各自的 distinguishing marker，页面不得省略簇标签。
- **低转录计数参数**: 中性粒细胞须用 **100–6,000 genes**（常规 500–6,000）、500 HVGs 上 resolution 0.8，并**剔除 1,514 个技术基因**；用常规免疫细胞参数会丢失该区室（见 [[low_transcript_immune_cell_clustering_parameters]]）[r1]。
- **未做抗体富集 + 温和解离**: unsorted、无富集（避免中性粒细胞丢失偏倚）、解离 < 1 h 且置冰；跨数据集套用本页签名时须确认对方流程[r1]。
- **不存在"PD-L1-low"的蛋白定量**: PBN vs TAN 的 PD-L1 差异基于排序/可及性证据（`CD274` 染色质可及 + TAN 侧 PD-L1 蛋白更高）；本组未报告单独的三簇蛋白级 PD-L1 定量，表述须限定为"相对低"[r1]。
- **Ro/e 是组织偏好而非绝对比例**: PB 只覆盖 14 例患者，且 PB 抽样深度/时间点未个体化；不宜把 PBN 三簇的 Ro/e 当作可外推的人群常模[r1]。
- **排除于模块的含义**: 被排除在亚型 module 之外**仅表示其低频/共享**，不等于该状态"无功能"；因此本页不参与 TIME 亚型判定，也不参与三联体预后统计[r1]。

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000775`；谱系门控见 [[neutrophil]]。
- 语境页：[[liver_cancer_time_timelaser_xue2022]]；轨迹起点见 [[neutrophil_pbn_aln_tan_trajectory]]；下游区室见 [[neutrophil_aln_ell2_ptgs2]]。
- 本页与 [[neutrophil_tan_ifit1_pdl1]] 构成同一 `IFIT1` 分子的**两种状态对照**：外周血 ISG15-high / PD-L1-low vs 肿瘤内 IFIT1-high / PD-L1-high。
- 小鼠侧未给出与 PBN 组一对一对应的簇号，仅作"总体保守"层面的陈述[r1]。