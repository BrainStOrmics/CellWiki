---
id: crc_monolike_fcn1_tam_precursor
type: cell_identity
granularity: cell_state
title: Tumor-Infiltrating Monocyte-Like FCN1+ Precursor (CRC hM11)
aliases: [hM11, hM11_Mono-FCN1, FCN1+ monocyte-like TAM precursor, Tumor-infiltrating FCN1+ monocyte-like cell, CRC monocyte-like FCN1 cluster]
cl_id: CL:0000576
parent: monocyte
confused_with: [monocyte, crc_tam_c1qc_complement_phagocytic, crc_tam_spp1_marco_angiogenic, crc_rtm_il1b_c1q_hladr, crc_rtm_nlrp3_il1b]
core_signature:
  rna:
    pos: [FCN1, HLA-DQA1, HLA-DQB1, CXCR4, FCGR2A, FCGR3A, HSPA1A, HSPA1B, CEBPD, MAFB]
    neg: [CD3E, MS4A1, CLEC9A]
  chromatin:
    motifs: [CEBPD, MAFB]
---

# Tumor-Infiltrating Monocyte-Like FCN1+ Precursor (CRC hM11)

> CRC 髓系第 11 簇（**hM11**）：仍保留单核细胞 `FCN1` 骨架，却已叠加 TAM 型 `HLA-DQA1/DQB1`、`CXCR4`、`FCGR3A` 程序；是 `CD14+` 血单核 → TAM 之间的**候选过渡态**（PAGA/URD 双分支起点的当前位置）[r1]。

## Contexts

### Homo sapiens · Colorectum (Colorectal cancer / treatment-naive / tumor)
- **RNA** (`10x 3' scRNA-seq`, FACS-sorted CD45⁺/CD45⁻ from tumor, adjacent normal mucosa ≥2 cm, and peripheral blood): +FCN1[r1], +HLA-DQA1[r1], +HLA-DQB1[r1], +CXCR4[r1], +FCGR2A[r1], +FCGR3A[r1], +HSPA1A[r1], +HSPA1B[r1]
- **RNA** (`Smart-seq2`, plate-based, same cohort; 10,468 cells): 同一簇在 Smart-seq2 中亦被解析，信号方向一致（`FCN1`+ 单核骨架 + `HLA-DQ` 混合签名）[r1]
- **Tissue enrichment** (`Ro/e` over blood / normal mucosa / tumor): **肿瘤富集（+++）** —— 与 hM05–hM07 经典单核簇（血富集 ++ / 正常黏膜 +−）的分布相反[r1]
- **TF / regulon**: motif:CEBPD[r1], motif:MAFB[r1] —— `CEBPD` 保留单核程序，`MAFB` 提示向巨噬细胞方向偏移[r1]
- **Hybrid identity**: 同时携带 **CD14⁺ 单核签名（`FCN1`, `S100A8/A9`, `VCAN` 类）** 与 **TAM 签名（`HLA-DQA1/DQB1`, `CXCR4`, `FCGR3A`, `APOE` 类）**，本文按此「单核–TAM 混合」位置将其独立成簇而非并入单核簇[r1]
- **Trajectory** (`PAGA` / `URD` / `RNA velocity`): 被推断为 **CD14⁺ 血单核 → 肿瘤浸润单核样前体 → C1QC⁺ TAM（经 IL1B⁺ RTM 路线）或 SPP1⁺ TAM（经 NLRP3⁺ RTM 路线）** 的分叉起点 —— 见 [[crc_myeloid_monocyte_to_tam_trajectory_dual_rtm_route]][r1]
- **In vitro correlate（非同一细胞）**: 缺氧条件下 `IL-1β + VEGF` 可上调 CD14⁺ 单核细胞上的 `MARCO`，为「单核 → SPP1⁺ 样表型」方向提供体外支持；但该实验未证明本簇即该中间体[r1]
- **Connectivity** (`correlative cell–cell interaction network`): 与 [[crc_tam_spp1_marco_angiogenic]] / [[crc_tam_c1qc_complement_phagocytic]] 相比，本簇在肿瘤互作网络中的连通度低（本文自陈 **TAM 与 cDC 为最高连通度节点**）[r1]

### Homo sapiens · Colorectum (Colorectal cancer / treatment-naive / adjacent normal mucosa)
- **RNA** (`10x 3' scRNA-seq`): *inherits Colorectum (Colorectal cancer / treatment-naive / tumor)* − `Ro/e` 在**正常黏膜中为 0–0.5（+/−）**，即本簇基本为肿瘤限制性；正常黏膜髓系以 [[crc_rtm_pltp_lyve1_il10]]（hM09）、[[crc_rtm_il1b_c1q_hladr]]（hM10）与 [[crc_rtm_nlrp3_il1b]]（hM08）等 RTM 簇为主[r1]

## Distinguishing

- **vs [[monocyte]]（血 hM05–hM07 簇）**: 循环单核簇为血富集且以 `FCN1/S100A8/S100A9/VCAN` 为骨架；本簇虽保留 `FCN1`，但已上调 `HLA-DQA1/DQB1`、`CXCR4`、`FCGR3A` 且**肿瘤富集**——即判据是**组织分布 + MHC-II 上调**，而非 `FCN1` 本身[r1]。
- **vs [[crc_tam_c1qc_complement_phagocytic]]（hM12）**: C1QC⁺ TAM 为 `+C1QA/B/C`, `+TREM2`, `+MERTK`, `+CD80`, `+MS4A4A`、`MAF/MAFB/ATF3`；本簇缺 `C1Q` 家族而保留 `FCN1`[r1]。
- **vs [[crc_tam_spp1_marco_angiogenic]]（hM13）**: SPP1⁺ TAM 为 `+SPP1/+MARCO/+VEGFA/+GPNMB/+IL1RN/+CXCL2`、`CEBPB/ZEB2`；本簇 `SPP1/MARCO` 未达该簇水平[r1]。
- **vs [[crc_rtm_il1b_c1q_hladr]]（hM10）**: 两者都带 `HLA-DQ`、`HLA-DR` 且 `Ro/e` 同为肿瘤富集（hM10 为 ++）；拆开靠 **`IL1B`/`C1QA/B/C`/`CCL3L3`/`GPR183`/`MRC1`（hM10 侧）vs `FCN1`/`FCGR2A/3A`/`HSPA1A/B`（本簇侧）**，且 hM10 同属**正常黏膜富集（+++）**的 RTM 簇[r1]。
- **vs [[crc_rtm_nlrp3_il1b]]（hM08）**: hM08 以 `NLRP3/AQP9/PTGS2/VEGFA` 与 `NFKB2` 定义；本簇不含该炎症小体轴[r1]。
- **vs [[crc_activated_cdc1_lamp3_ccr7_ccl22]]（hM04）**: 两者均因高 `HLA-DQ/DR` 而易被误读为抗原呈递细胞；cDC1 为 `+XCR1/+CLEC9A/+BATF3/+CD40/+IDO1`，本簇为 `-CLEC9A` 且 `+FCN1`[r1]。
- **vs 中性粒/ MDSC**: 本文两平台（Smart-seq2 与 10x）**均系统性漏检中性粒细胞**（分选门 + 低 RNA），故本簇不能与 `S100A8/A9+` 中性粒相混，亦不能据本数据断言中性粒缺位[r1]。

## Annotation Pitfalls

- **`FCN1` 不是「单核身份」的充分条件**：本簇立页的理由恰是 `FCN1+` 细胞中已出现 MHC-II/TAM 程序；反向地，若只按 `FCN1+` 门控，本簇会被错误并入循环单核簇[r1]。
- **「前体」是计算推断，不是谱系追踪**：PAGA/URD/RNA velocity 给的是**转录相似度上的方向性**，本文未做体内谱系条形码或时间戳实验；`IL-1β + VEGF` 上传 `MARCO` 只为体外旁证[r1]。
- **`Ro/e` 是组成关联**：`+++`（>2）仅为相对富集比，不是绝对细胞数；本簇比例受**采样门（FACS CD45⁺ 富集）**影响，且队列仅 18 例（1 例 I 期、11 例 II 期、6 例 III 期，无远处转移）[r1]。
- **跨平台簇编号不可互换**：hM11 属本文 10x/Smart-seq2 双平台的编号体系；其他 CRC 图谱的 `Mono-FCN1` 类簇（如 `c48_Mph-FCN1`）**不可**直接用 hM11 锚定，须以基因程序对齐[r1]。
- **`HSPA1A/HSPA1B` 高表达可能是解离/热休克伪影**：二者属解离应激热休克基因，可为解离过程抬升（见 [[dissociation_stress_signature]]）；本文未对其做伪影排除，故不应把 `HSPA1A/B` 当作生物学身份标志[r1]。
- **`CXCR4`/`FCGR3A` 的极性需与表型勾连**：`FCGR3A(CD16)` 阳性并不等于非经典单核（`FCGR3A+ MS4A7+ LST1+`）；本簇的判定轴是**肿瘤富集 + MHC-II 上调**，不是 CD16 单基因[r1]。
- **SnRNA/低深度场景**：本簇依赖 `FCN1`、`HLA-DQA1/DQB1` 等中等丰度转录本；在 [[snrna_seq]] 或低测序深度下 `FCN1` dropout 高，须辅以 `CEBPD` 与 TAM 侧 `APOE/MRC1` 的连续性判读[r1]。

## References

- [r1] Zhang, L., Yu, X., Zheng, L., Zhang, Y., Li, Y., Fang, Q., ... & Zhang, Z. (2020). Single-Cell Analyses Inform Mechanisms of Myeloid-Targeted Therapies in Colon Cancer. Cell, 181(2), 442-459. 10.1016/j.cell.2020.03.048 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000576`[r2]（单核细胞）。按本文「单核–TAM 混合」位置挂 `parent: monocyte`；若后续以谱系追踪证明其为**肿瘤内唯一来源的前体**，应改挂 [[macrophage]]。
- 上下文页：[[crc_myeloid_targeted_therapy_zhang2020]]；双分支轨迹程序页：[[crc_myeloid_monocyte_to_tam_trajectory_dual_rtm_route]]。
- 本簇是「C1QC⁺ vs SPP1⁺ 肿瘤相关巨噬细胞二元」的上游分叉点所在 —— 二元本身的离散性见 [[crc_tam_dichotomy_not_m1_m2_spectrum]]。
- 与既有同源实体（非同一数据集、不可互替）：[[macro_nlrp3_il1b]] 属 PDAC 神经周图谱；[[monocyte]] 为泛组织参考页。