---
id: b_cell_stressed_hsp_hif_hnfkb_tib
type: cell_identity
granularity: cell_state
title: Stressed Tumor-Infiltrating B Cell (HSP-Hi, HIF1A+ NFE2L2+ NFKB1/2+ — Validated TIB State, Tumor-Preferring)
aliases: [B_03, B_03_stressed, stressed B cell (TIB), HSP-hi B cell, 应激态肿瘤浸润 B 细胞]
cl_id: null
parent: b_cell
confused_with: [atypical_memory_b_cell_tumor_atm, b_cell_activated_acb_cd69_cd83_egr1_tib, b_cell_naive_tcl1a_fcer2_tib]
core_signature:
  rna:
    pos: [HSPA1A, HSPA1B, DNAJB1, HIF1A, NFE2L2, RELB, NFKB1, NFKB2]
    neg: [CD27, MKI67, AICDA]
  protein:
    pos: [CD20]
---

# Stressed Tumor-Infiltrating B Cell (HSP-Hi)

> 泛癌 TIB 图谱（Ma 2024）的 **B_03** 簇：以热激蛋白（HSP）为核心、并共表达 `HIF1A`、`NFE2L2`（NRF2）、`RELB`、`NFKB1/NFKB2`；**tumor-preferring（OR>1）**、位于 TLS center。属**跨谱系可比的泛癌应激态**（与 pan-cancer stressed T 细胞类比）；其存在经 **4 °C 机械解离 + mIHC** 复核，**部分**由 37 °C collagenase 消化诱导[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): +HSPA1A[r1], +HSPA1B[r1], +DNAJB1[r1], +HIF1A[r1], +NFE2L2[r1], +RELB[r1], +NFKB1[r1], +NFKB2[r1]; -CD27[r1], -MKI67[r1], -AICDA[r1]
- **Protein** (`mIHC`): CD20+ 且 HSP 蛋白信号升高——用于**排除纯消化伪影**的关键验证层[r1]
- **Tissue preference**: **tumor-preferring（OR>1）**；血与 adjacent 中占比低于肿瘤[r1]
- **Spatial** (`mIHC` TLS interface shells): 位于 **TLS center**[r1]
- **Δ abundance / cross-cancer**: 与 pan-cancer **stressed T 细胞**在幅度与方向上可比，提示为跨谱系共享的 TME 应激状态（非 B 谱系独有）[r1]
- **Digestion control** (`4 °C 机械解离` vs `37 °C collagenase`): 37 °C 酶解会**部分**诱导该簇；机械解离样本中该簇仍可检出但比例下降；mIHC 在组织原位确认其存在，故被判为**真实 TIB 状态而非纯伪影**[r1]

## Distinguishing

- **vs [[atypical_memory_b_cell_tumor_atm]]（AtM）**: AtM 以其**检查点/耗竭程序**为轴（`PDCD1/CD274/CTLA4/ENTPD1/LAG3/HAVCR2/TOX2` + `DUSP4/ITGAX/FCRL5`）与 immature TLS center 定位为特征；本页应激态以 **HSP/HIF1A/NFE2L2/NF-κB** 为核心，**不含**检查点程序。AtM 与肿瘤 AtM 对照相比的 `HSPA1A` 升高是「对照差异」，**不构成**独立的 HSP-high 亚群[r1]。
- **vs [[b_cell_activated_acb_cd69_cd83_egr1_tib]]（ACB）**: ACB 以 `CD69/CD83`（活化/驻留）为门控、EGR1+ 亚群 tumor-preferring；本页应激态无 `CD69/CD83` 门控轴[r1]。
- **vs [[b_cell_naive_tcl1a_fcer2_tib]]**: naive 为 `TCL1A+ FCER2+ IGHD+ ETS1-motif`；本页无该程序[r1]。
- **vs [[b_cell_ifit3_interferon_naive_tib]]**: B_02 为 IFN 刺激型（`IFIT3/IFI44L/ISG15`）；本页为**应激型**（HSP/HIF/NF-κB）——两者的通路轴正交，且 B_02 为 naive→AtM 过渡节点、本页不在该分支上[r1]。
- **vs [[taab_b_abc_fcrl4]]**: TAAB 为 ABC 程序 + FCRL4-high、预后有利、免疫治疗应答者更高；本页为 HSP-high 通用状态（Yang 2024 侧另有一 stress-response Bm 亚群 c06，其 HSP-high、BCR 信号下调、预后差）[r1,r2]。

## Annotation Pitfalls

- **最大坑：消化诱导的热激伪影**。`HSPA1A/HSPA1B/DNAJB1` 是**离体处理（37 °C 酶解、解离应激）** 的经典响应基因；用 37 °C collagenase 制备的单细胞数据会**系统性放大**该簇。Ma 2024 明确以 **4 °C 机械解离 + mIHC** 对照后仍判定其存在，但**比例**仍受处理影响 —— 凡引用该簇丰度必须标注解离方式[r1]。
- **`HIF1A`/`NFE2L2` 在 10x 3′ 数据中低检出**：两者为低丰度 TF；应激态判定依赖 **HSP 基因集的整体模块分数**，不可用单基因硬门。
- **`HIF1A` ≠ 缺氧的直接证据**：HIF 通路激活亦可来自非缺氧机制（代谢、氧化应激、炎症）；本图谱未做原位缺氧探针（pimonidazole）验证。
- **与 T/NK 应激态的混淆**：pan-cancer stressed 程序为**跨谱系共享**（stressed T 细胞类比）；cluster 归属必须靠 B 谱系门（`+CD19/+MS4A1/-CD3E/-CD68`）。
- **未配 CL 号**：本簇无 Cell Ontology 锚点（`cl_id: null`）——它是一个**状态**而非类型，切勿为其伪造 CL 号。
- **不要与非造血应激态混用**：库内另有 `endothelial_hypoxia_mt1x_stress` 等内皮/上皮应激页（以 `MT1X` 等为门控），门控基因集不重合，不得互相替代。
- **肿瘤偏好是 OR 而非绝对占比**：B_03 的 tumor-preferring（OR>1）是跨区室比较读数；在低 B 细胞浸润癌种中其绝对数极低，小样本易漏检。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] Yang, Y., et al. (2024). Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes. Cell. 10.1016/j.cell.2024.06.038 | year: 2024 | if: 45.5 | weight: 44.5
- [r3] http://pancancer.cn/B/ | year: na | if: na | weight: 20

## Notes

- **无 Cell Ontology 锚点**（`cl_id: null`）；本页 `granularity: cell_state`，`parent: [[b_cell]]`。
- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；交互查询 http://pancancer.cn/B/[r3]。
- 本页与该图谱的**解离方法学注释**强绑定：任何引用均须同时写明「4 °C 机械解离 + mIHC 复核，另有一部由 37 °C collagenase 诱导」。
- 待补：不同解离方案下的 HSP 簇比例定量；原位缺氧/氧化应激探针验证；HSP 簇与 T 细胞应激簇的配对定量；`NFKB1/2`、`NFE2L2` 蛋白层（IHC）确认。