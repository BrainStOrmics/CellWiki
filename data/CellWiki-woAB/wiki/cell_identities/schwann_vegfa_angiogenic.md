---
id: schwann_vegfa_angiogenic
type: cell_identity
granularity: cell_state
title: VEGFA+ Angiogenic Schwann Cell (Tumor-Core Organizer)
aliases: [VEGFA+ SC, VEGFAhi Schwann cell, Angiogenic Schwann cell, S100B+VEGFA+ Schwann cell, VS SC cluster VEGFA+, Schwann_VEGFA, Schwann-VEGFA cluster]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_novhi_axonogenic, schwann_junb_gliogenic, vs_fibroblast_sc_niche_stromal]
core_signature:
  rna:
    pos: [VEGFA, S100B, SOX2, PMP2, NRXN1, RELN]
    lo: [MAG, NCMAP]
    neg: [PTPRC, PECAM1, COL1A1]
  protein:
    pos: [S100B, VEGFA]
    neg: [CD45, CD31]
---

# VEGFA+ Angiogenic Schwann Cell (Tumor-Core Organizer)

> Vestibular-schwannoma (VS) Schwann-cell sub-state sitting at the **center of the tumor core**, defined by `+VEGFA` on a pan-Schwann backbone (`SOX2/PMP2/S100B/NRXN1/RELN/CADM2/PRIMA1/FOXD3`)[r1]. Functions as the dominant **abluminal outgoing signaling hub** toward the tumor vasculature despite having no detectable spatial correlation with non-Schwann compartment abundance[r1].

## Contexts

### Homo sapiens · Vestibular Nerve / Cerebellopontine Angle (Vestibular Schwannoma)
- **RNA** (`BD Rhapsody scRNA-seq`, VS1–VS3; see [[bd_rhapsody_scrnaseq]]): +VEGFA[r1], +S100B[r1], +SOX2[r1], +PMP2[r1], +NRXN1[r1], +RELN[r1], +CADM2[r1], +PRIMA1[r1], +FOXD3[r1], lo:MAG[r1], lo:NCMAP[r1], -PTPRC[r1], -PECAM1[r1], -COL1A1[r1]
- **RNA** (`Visium ST` deconvolution, VS_S1/VS_S2): 富集于 **tumor core 中央**——VS_S1 呈强下-中央灶，VS_S2 呈离散灶[r1]
- **Spatial** (`Visium ST` + MISTy / ISCHIA): 与 [[schwann_novhi_axonogenic]] 在 5-spot 半径内**正共定位**；与任何非 Schwann 区室（fibroblast / macrophage / endothelium / VSMC / T / mast / neutrophil）丰度**无显著空间相关**[r1]
- **Program** (`GO / GSEA`): `prog:ECM organization`, `prog:wound healing`, `prog:epithelial proliferation`, `prog:peptidase regulation`, `prog:angiogenesis`[r1]
- **Spatial** (`CellChat V2`, VS_S2): 出边最厚的 Schwann 亚型；**abluminal** 出边指向 endothelium / VSMC / neutrophil，并广泛指向 macrophage / fibroblast / T / mast[r1]
- **Niche**: 隶属 MISTy 四模块中的 `niche:Mast–NOVhi–VEGFA+` 模块[r1]；同时是 macrophage 对 Schwann 的最强非 fibroblast 边（优于其他 SC 亚型）[r1]

### Homo sapiens · Vestibular Nerve (Vestibular Schwannoma / aggressive-growth substate)
- **Protein** (`multiplex IF`, prior cohort): S100B+VEGFA+ Schwann cell 比例在**侵袭性生长**的 VS 中升高[r2]；与本队列单细胞 + 空间层面所见相互印证[r1,r2]
- **Mechanism**: VEGFA 经 VEGFR2/ERK 作用于 Schwann 自身，促进增殖、迁移与分化；VEGFA 为肝素结合型，兼具神经营养与神经再生作用[r2]

### Homo sapiens · Vestibular Nerve (Vestibular Schwannoma / fast-growing vs slow-growing)
- **RNA** (`10x Genomics 3' scRNA-seq`, 7 VS + 2 normal great auricular nerves; see [[vestibular_schwannoma_sporadic_cohort_huo2024]]): 本群对应 **Schwann_VEGFA** 亚群（14,222 个 Schwann 细胞、4 个亚群之一）；marker +VEGFA, +LOX, +ADIRF, +IGFBP5, +ZFAS1, +RPS27[r3]
- **RNA** (`scRNA-seq`, 正常神经对照): 在 2 例**正常耳大神经**中**罕见**（normal nerve 以 [[schwann_prx_myelinating_mature]]、[[schwann_scn7a_root_state]] 为主）[r3]
- **Pseudotime** (`Monocle2 v2.14.0`, 以正常神经为 root): 本群为**终末 Phase-3 状态**；Phase-3 标志基因 ENO1, EEF1B2, PTX3, RPSA, RPL14[r3]
- **Program** (`ClusterProfiler GO`): `prog:peptide/amide biosynthetic process`, `prog:nuclear-transcribed mRNA catabolic process (NMD)`, `prog:ER protein localization`, `prog:translational initiation`, `prog:RNA catabolic process`[r3]
- **Negative finding**: **MKI67⁻ / TOP2A⁻** —— 全队列**未检出增殖期 Schwann 细胞**；肿瘤生长由**缺氧分泌/翻译态**而非细胞分裂驱动[r3]
- **Growth association** (`scRNA-seq`, fast >2 mm/yr vs slow): 明显富集于**快速生长** VS —— T4 中约占 Schwann 细胞 ~80%、T3 约 16%[r3]
- **Protein** (`4-color TSA multiplex IF`, 44 VS vs 5 正常神经; see [[mihc_codex]]): S100B⁺ Schwann 细胞中 **VEGFA⁺ 比例**：fast 中位 **0.72**（Q1 0.60–Q3 0.78）vs slow **0.38**（0.30–0.45），**P = 5.0×10⁻⁶**（19 fast / 25 slow fields）[r3]
- **Protein** (`mIF`, 同队列): S100B⁺ 细胞中 **HIF-1α⁺ 比例**：fast 中位 **0.22**（0.18–0.28）vs slow **0.06**（0.04–0.09），**P = 2.803×10⁻⁸** —— 支持"**缺氧驱动**"的上游机制[r3]
- **Communication** (`CellPhoneDB v2.1.4`, P<.05): Schwann–vascular 相互作用在 VS 中增强，**VEGFA–NRP1 / VEGFA–FLT1 / VEGFA–KDR** 为 VS 中上调最显著的配体–受体对（见 [[schwann_vascular_vegfa_angiogenic_feedforward]]）[r3]
- **Bulk modelling**: 作为 3 个生长相关 cluster 之一（与 [[schwann_scn7a_root_state]]、[[macro_cxcl3_cxcl2_cxcl8_inflammatory]]）纳入 bulk 去卷积模型；multivariate logistic regression 显示 **VEGFA 过表达预测更快生长**（见 [[vs_growth_rate_bulk_deconvolution_signature]]）[r3]

## Distinguishing

- **vs [[schwann_novhi_axonogenic]]**: 二者在同一 5-spot 半径内**正共定位**、同属 `Mast–NOVhi–VEGFA+` 模块，但 NOVhi 以 `+NOV(CCN3)`、`prog:axon development / axonogenesis / synapse organization` 为主[r1]，而本群以 `+VEGFA` 与 `prog:angiogenesis / ECM organization` 为主；NOVhi 的高表达区远离 fibroblast 主导区，VEGFA+ 则定位于肿瘤核心中央[r1]。
- **vs [[schwann_junb_gliogenic]]**: JUNB+ 以 `prog:gliogenesis / myeloid cell differentiation` 为主且**空间上跟随 macrophage**；本群与 macrophage 丰度无空间相关，是靠**配体出边**而非共定位连接髓系[r1]。
- **vs [[vs_fibroblast_sc_niche_stromal]]**: 二者共享 `prog:ECM organization` GO 项，但 fibroblast 为 `+DCN/+LUM/+CYP1B1/+OGN/+VIT` 且是信号**发送中枢**（FGF/PSAP/MDK/IGF/ANGPTL/CXCL）[r1]；本群保留 `+SOX2/+S100B/+PMP2` 胶质骨架且 `-COL1A1`。注意 **fibroblast 的 FGF/IGF 边亦投射到本群**（IGF → NOVhi 与 VEGFA+）[r1]。
- **vs pan-[[schwann_cell]]**: 泛 Schwann 门控（`SOX2/PMP2/S100B/NRXN1/RELN`）一致，但本群在此之上叠加 `+VEGFA` 并以 `lo:MAG / lo:NCMAP` 区别于成熟髓鞘化状态[r1]。
- **非胶质排除（免疫/血管双细胞筛查）**：沿用泛 Schwann 页的阴性门控——转录层 `-PTPRC`（蛋白层即 `-CD45`）、`-PECAM1`（蛋白层即 `-CD31`）及 `-COL1A1`[r1]；本群位于肿瘤核心且紧邻血管，血管内皮/VSMC 双细胞是本页最主要的假阳性来源[r1]。

## Annotation Pitfalls

- **无共定位 ≠ 无信号**：本群与任何非 Schwann 区室丰度均无显著空间相关，但 CellChat 出边最厚——若仅用邻域/共定位（MISTy intrinsic/juxta/para）做注释驱动假设，会漏掉这一**旁分泌-血管轴**[r1]。
- **不能由非 SC 成分预测**：MISTy 中 VEGFA+ 丰度无法由非 Schwann 组分的空间组成预测，反过来也不能用它推断样本成熟度或血管密度[r1]。
- **命名陷阱**：`VEGFA` 在 scRNA-seq 中受缺氧/解离应激诱导，需与 `<i>VEGFA</i>` 高表达 + `prog:angiogenesis` 程序 + 肿瘤核心定位三者联合确认[r1]。
- **无正常对照**：本队列无正常前庭神经对照，也无法做功能验证，因此本群"肿瘤核心组织者"属性仍属**推断性**结论[r1]。
- **"缺氧"而非"增殖"**：Huo 2024 队列中**未检出 MKI67⁺/TOP2A⁻ 阴性 → 即无增殖期 Schwann 细胞**，因此本群的高 VEGFA/HIF-1α 状态应读作**缺氧分泌-翻译态**，不可等同于"高增殖态"[r3]；与"VEGFA 促 Schwann 自身增殖"的旧机制陈述[r2]并存，二者证据层级不同（mIF 相关性 vs 体外机制）。
- **正常神经对照的反向风险**：Huo 2024 引入 2 例**正常耳大神经**（great auricular nerve）作对照，但离体神经在解离中存活率不同，比例可能失真（见 [[dissociation_stress_signature]]）[r3]。
- **cluster 命名 vs marker 命名**：Huo 2024 的 cluster 名为 `Schwann_VEGFA`（marker 为 VEGFA/LOX/ADIRF/IGFBP5/ZFAS1/RPS27）[r3]，与 Dong 2025 的 VEGFA⁺ 亚型[r1]为**不同队列、不同平台**的独立定义，仅以 `+VEGFA` 共有特征对齐；跨队列互指须保留各自 marker 列表。

## References

- [r1] Dong, W., et al. (2025). Integrating single-cell and spatial transcriptomics reveals the cellular heterogeneity of vestibular schwannoma. npj Precision Oncology. 10.1038/s41698-025-01028-y | year: 2025 | if: 6.8 | weight: 6.3
- [r2] Huo, et al. (prior vestibular schwannoma multiplex IF cohort; cited in [r1]) — S100B+VEGFA+ Schwann cell fraction is elevated in aggressively growing vestibular schwannoma. | year: na | if: na | weight: 1
- [r3] Huo, Z., et al. (2024). Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma. Neuro-Oncology, 26(3), 444-457. | year: 2024 | if: 16.4 | weight: 15.4

## Notes

- **scRNA 与 ST 样本不配对**：scRNA-seq（VS1–VS3，BD Rhapsody）与 Visium（VS_S1、VS_S2）来自不同患者，空间定位与单细胞转录组不能逐细胞对齐[r1]。
- **生态位归属**：本群高丰度区主要落入 Antoni-A 相关生态型 [[spatial_ecotype_antoni_a_angiogenic_cc2]]（`prog:vascular system development / angiogenesis / endothelium development`）[r1]。
- **不可预测性提示**：`parent` 为 [[schwann_cell]]；若后续需要区分"缺氧驱动 VEGFA+"与"VEGFR2/ERK 自分泌增殖态"，建议拆分为独立 `cell_state` 子页[r1,r2]。
- **Huo 2024 队列锚定**：[[vestibular_schwannoma_sporadic_cohort_huo2024]]（7 VS + 2 正常耳大神经 scRNA-seq；44 VS bulk 验证）；本群为该队列 4 个 Schwann 亚群之一，与 [[schwann_prx_myelinating_mature]]、[[schwann_scn7a_root_state]]、[[schwann_crlf1_immature_nonmyelinating]] 构成同一 Monocle2 轨迹（Phase 3 终末态）[r3]。
- **上游机制**：HIF-1α 蛋白共定位（mIF）支持缺氧–VEGFA 轴；下游为 [[endothelial_esm1_tumor_angiogenic]]（VS 特异 ESM1⁺ 内皮），见 [[schwann_vascular_vegfa_angiogenic_feedforward]] 与 [[m1_m2_coexpression_caveat]] 的 M1/M2 阴性结果对照[r3]。