---
id: crc_rtm_il1b_c1q_hladr
type: cell_identity
granularity: cell_state
title: IL1B+ C1Q+ HLA-DR+ Resident Tissue Macrophage (CRC hM10)
aliases: [hM10, hM10_RTM-IL1B, IL1B+ RTM, IL1B+ C1Q+ HLA-DR+ macrophage, CRC IL1B+ resident tissue macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [crc_tam_c1qc_complement_phagocytic, crc_rtm_nlrp3_il1b, crc_rtm_pltp_lyve1_il10, crc_monolike_fcn1_tam_precursor, macro_nlrp3_il1b]
core_signature:
  rna:
    pos: [IL1B, C1QA, C1QB, C1QC, CCL3L3, HLA-DQA1, HLA-DQA2, HLA-DQB1, GPR183, CD83, MRC1]
    neg: [SPP1, MARCO, FOLR2]
  chromatin:
    motifs: [HES1, REL, BTG2]
---

# IL1B+ C1Q+ HLA-DR+ Resident Tissue Macrophage (CRC hM10)

> CRC 结肠 RTM 第 10 簇（**hM10**）：补体 C1q 家族 + MHC-II 高 + `IL1B` 炎症轴的**组织驻留型**巨噬细胞，正常黏膜显著富集（+++）而在肿瘤中与 [[crc_tam_c1qc_complement_phagocytic]] 发生**部分功能相似**；被推断为 FCN1⁺ 前体 → C1QC⁺ TAM 的过渡路线载体[r1]。

## Contexts

### Homo sapiens · Colorectum (Colorectal cancer / treatment-naive / adjacent normal mucosa)
- **RNA** (`10x 3' scRNA-seq`, FACS-sorted CD45⁺/CD45⁻ from tumor, adjacent normal mucosa ≥2 cm, peripheral blood): +IL1B[r1], +C1QA[r1], +C1QB[r1], +C1QC[r1], +CCL3L3[r1], +HLA-DQA1[r1], +HLA-DQA2[r1], +HLA-DQB1[r1], +GPR183[r1], +CD83[r1], +MRC1[r1]
- **RNA** (`Smart-seq2`, plate-based, same cohort): 同簇在 Smart-seq2 中可复现，`IL1B`/`C1Q` 家族与 `HLA-DQ` 程序一致[r1]
- **Tissue enrichment** (`Ro/e` over blood / normal mucosa / tumor): **正常黏膜富集（+++）**，肿瘤中为 **++**，血中 **0–0.5（+/−）** —— 即属**结肠组织驻留池**而非循环池[r1]
- **TF / regulon**: motif:HES1[r1], motif:REL[r1], motif:BTG2[r1] —— `REL`/NF-κB 关联的炎症激活 + `BTG2` 的即刻早期/静息调节特征[r1]
- **RTM 判别**: 与 [[crc_rtm_pltp_lyve1_il10]]（hM09）同属正常黏膜富集的 RTM 簇，但 hM09 为 **MHC-II-lo 抗炎/血管周**（`PLTP/LYVE1/IL10/STAB1`），本簇为 **MHC-II-hi 炎症激活**（`HLA-DQ/DR` + `IL1B`）[r1]
- **`APOE`/`APOC1` 水平**: 本簇的 `APOE`/`APOC1` **低于** [[crc_tam_c1qc_complement_phagocytic]] —— 为与 C1QC⁺ TAM 分离的重要判别方向[r1]
- **Trajectory** (`PAGA` / `URD` / `RNA velocity`): 本簇被置于 **IL-1β⁺ RTM-like 路线**上，作为 FCN1⁺ 肿瘤浸润前体 → C1QC⁺ TAM 之间的过渡节点 —— 见 [[crc_myeloid_monocyte_to_tam_trajectory_dual_rtm_route]][r1]
- **Program**: 补体激活 + MHC-II 抗原呈递程序与 C1QC⁺ TAM 部分重叠，但**未**获得 C1QC⁺ TAM 的肿瘤扩增与增殖特征[r1]

### Homo sapiens · Colorectum (Colorectal cancer / treatment-naive / tumor)
- **RNA** (`10x 3' scRNA-seq`): *inherits Colorectum (Colorectal cancer / treatment-naive / adjacent normal mucosa)* − 肿瘤内仍有可观比例（`Ro/e` ++），但相比正常黏膜为**相对下降**而非消失[r1]
- **Connectivity** (`correlative cell–cell interaction network`, 24 tissue-enriched immune clusters + 3 tumor-enriched stromal subsets): 与 CD4⁺ T 细胞的吸引强度低于 [[crc_tam_c1qc_complement_phagocytic]] 与 cDC1/cDC2 侧（本文结论：**TAM 与 cDC 为最高连通度肿瘤节点**）[r1]

## Distinguishing

- **vs [[crc_tam_c1qc_complement_phagocytic]]（hM12，最大混淆对）**: 两者共享 `C1QA/B/C` 与 `HLA-DR` 高表达；拆分轴有三条 —— ① 本簇 **`IL1B`+ `CCL3L3`+ `GPR183`+ `CD83`+ `MRC1`+** 而 C1QC⁺ TAM 为 `MAF/MAFB/ATF3` + `TREM2/MERTK/CD80/MS4A4A`；② 本簇 **`APOE`/`APOC1` 更低**；③ 分布上本簇**正常黏膜 +++**、C1QC⁺ TAM **肿瘤 +++**，且 C1QC⁺ TAM 增殖更高[r1]。
- **vs [[crc_rtm_pltp_lyve1_il10]]（hM09）**: hM09 为 `KLF2/KLF4/EGR1/HIF1A` 调控的 **MHC-II-lo** 抗炎/血管周 RTM（`PLTP/LYVE1/IL10/STAB1/SEPP1/MARCO/CXCL3`）；本簇为 `HES1/REL/BTG2` 的 MHC-II-hi 炎症型[r1]。
- **vs [[crc_rtm_nlrp3_il1b]]（hM08）**: 两者都带 `IL1B`；hM08 以 `NLRP3/AQP9/METRNL/PTGS2/VEGFA` 与 `NFKB2` 为轴且**肿瘤/正常双富集（+++）**，本簇缺 `NLRP3/AQP9` 而以 `C1Q` 家族 + `HLA-DQ` 为核心[r1]。
- **vs [[crc_monolike_fcn1_tam_precursor]]（hM11）**: hM11 保留 `FCN1`/`FCGR2A/FCGR3A`/`HSPA1A/B` 的单核骨架且**肿瘤 +++ / 正常 +−**；本簇为 `FCN1-lo`、正常黏膜 +++ r1。
- **vs [[monocyte]]**: 泛巨噬门控 `+CD68/+C1QA/B/C/+MRC1` 成立，而 `S100A8/A9/FCN1/VCAN` 低[r1]。
- **vs [[macro_nlrp3_il1b]]（PDAC M07）**: 同名「IL1B 高」但判别轴不同 —— M07 是 PDAC 神经周 `TGFB1`-highest 簇，无 `C1Q`/`HLA-DQ` 高表达；两者属**不同疾病的同名炎症程序**，不可互替[r1]。

## Annotation Pitfalls

- **「C1Q⁺ 即 C1QC⁺ TAM」的越界推断**：本簇证明 `C1QA/B/C` + `HLA-DR` 组合**同时存在于组织驻留巨噬细胞**而不只存在于 TAM；仅凭 C1Q 家族 + HLA-DR 会把 hM10 误注为 hM12，须并读 `IL1B`/`APOE`/`APOC1` 与组织分布[r1]。
- **`IL1B` 是低丰度转录本**：droplet 3′ 数据中 `IL1B` dropout 明显（见 [[scrna_10x_3p]]）；本簇标签由 `IL1B` + `C1Q` + `HLA-DQ` 组合信号支撑，单个细胞 `IL1B` 为 0 **不构成排除**（与 [[macro_nlrp3_il1b]] 的同类 caveat 一致）[r1]。
- **炎症小体活化未测**：无 caspase-1 活性、无 IL-1β 蛋白定量，故「IL1B⁺」为**转录状态**，非炎症小体组装的证据[r1]。
- **`Ro/e` 是组成关联**：`+++`/`++`/`+/−` 为相对富集比阈值（>2 / 1–2 / 0–0.5），非绝对计数；队列为 18 例无远处转移 CRC，正常黏膜取材为距肿瘤 ≥2 cm，**存在野外效应（field effect）污染风险**而作者未做距离分层检验[r1]。
- **`HLA-DQA2` 的注释噪声**：`HLA-DQA2` 常为低表达/非经典位点，与其他 MHC-II 基因共变；不应把 `HLA-DQA2` 单基因当作簇判别标志[r1]。
- **过渡路线为计算推断**：PAGA/URD/velocity 不构成谱系追踪证据；「IL1B⁺ RTM → C1QC⁺ TAM」是**被推断的路线**，与 [[crc_tam_dichotomy_not_m1_m2_spectrum]] 的二元离散性陈述应分账阅读[r1]。
- **两平台的一致性被同时「自陈漏检中性粒」限定**：本文两平台均欠采样中性粒细胞，故本簇与中性粒/`S100A8+` 群体的边界在此数据内无法完整检验[r1]。

## References

- [r1] Zhang, L., Yu, X., Zheng, L., Zhang, Y., Li, Y., Fang, Q., ... & Zhang, Z. (2020). Single-Cell Analyses Inform Mechanisms of Myeloid-Targeted Therapies in Colon Cancer. Cell, 181(2), 442-459. 10.1016/j.cell.2020.03.048 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`[r2]。按 CRC 髓系 13 簇体系建为 `cell_state`（`parent: macrophage`）。
- 上下文页：[[crc_myeloid_targeted_therapy_zhang2020]]；轨迹程序页：[[crc_myeloid_monocyte_to_tam_trajectory_dual_rtm_route]]。
- 与本簇构成「结肠 RTM 三态」的另两态：[[crc_rtm_nlrp3_il1b]]（hM08，炎症小体型）、[[crc_rtm_pltp_lyve1_il10]]（hM09，血管周抗炎型）。
- 预后轴：本簇不属于 [[crc_tam_c1qc_vs_spp1_prognostic_axis]] 的 TCGA COAD/READ 生存签名（该轴仅由 hM12/hM13 定义）[r1]。