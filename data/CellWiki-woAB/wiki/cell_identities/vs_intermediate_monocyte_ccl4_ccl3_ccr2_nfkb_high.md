---
id: vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Intermediate Monocyte — CCL4+ CCL3/CCL3L+ CCL2+ EGFR+ FCER1A−; Highest NF-κB/TNFα/TGFβ Pathway Scores; Identity as Distinct Cluster vs Transition State Explicitly Uncertain
aliases: [VS intermediate monocyte, Intermediate monocyte (VS), intMono (VS), CCL4+ CCL3+ CCL2+ monocyte (VS), NF-κB-high monocyte (VS), VS myeloid subgroup 3]
cl_id: CL:0000576
parent: monocyte
confused_with: [vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high, vs_mdc_clec9a_txnip_areg_dendritic, vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]
core_signature:
  rna:
    pos: [CCL4, CCL3, CCL3L3, CCL2, EGFR, CCR2]
    neg: [FCER1A, S100A8, VCAN]
---

# Vestibular Schwannoma Intermediate Monocyte

> The inflammatory signal-output arm of the vestibular-schwannoma myeloid compartment: `CCL4+ CCL3/CCL3L+ CCL2+ EGFR+` (all ~1.0) with **`FCER1A` −1.0**, carrying the **highest NF-κB (0.6), TNFα (0.5), TGFβ (0.4) and androgen (0.4) pathway scores** of the myeloid states and acting as one of the tumor's **principal CXCL/CCL senders**. Its 2,322 cells were re-subclustered into four monocyte-derived-macrophage groups (MdM1–MdM4).

> ⚠️ **Author caveat (must be carried with every citation)**: the authors state they are **uncertain whether this is a genuine distinct cluster or a transition state between classical and non-classical monocytes**[r1].

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / intermediate monocyte)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, 3 tumors VS1–VS3): hi:CCL4[r1], hi:CCL3L[r1], hi:CCL3[r1], hi:CCL2[r1], hi:EGFR[r1]（相对值 ~1.0）[r1]
- **RNA** (`10x`, 阴性门控): -FCER1A[r1]（−1.0，与 [[vs_mdc_clec9a_txnip_areg_dendritic]] 的 ~1.0 严格相反）[r1]
- **Lineage gate** (`myeloid` 共用): +LYZ[r1], +CD14[r1]
- **Pathway** (`PROGENy`, 通路活性 — 髓系各状态最高档):
  - **NF-κB = 0.6**（最高）、**TNFα = 0.5**、**TGFβ = 0.4**、androgen = 0.4[r1]
  - hypoxia / EGFR / WNT / p53 = 0.3；JAK-STAT = 0.2；TRAIL / estrogen = 0.2[r1]
- **Cell–cell communication** (`CellPhoneDB`, p<0.05): **主要 CXCL/CCL 发送端**之一（与 FB-C1/FB-C2 并列）；接收端证据：`ANXA1–FPR1` 高、`CCL5–CCR1` 高、`MIF–(CD74+CXCR4)` 高；`GRN–SORT1` minimal（CD8 T → 中间型单核）[r1]
- **Global graph weight**: 加权通信图中**最重的边为成纤维–髓系**（非本状态专属）[r1]
- **Re-clustering** (`2,322 cells → MdM1–MdM4`，注释为 "monocyte-derived macrophages 1–4"): 见 [[vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]]、[[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]
- **Polarization scoring** (`AddModuleScore`, Hallmark + M1/M2 up/down sets): 作者用 M1/M2 模块打分论证中间型单核向 M1/M2 巨噬分化；"M2" 状态被描述为高编码 MHC-I/II 并分泌 IL-10/TGFβ[r1]

## Distinguishing

- **vs [[vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high]]**: 经典单核 `S100A8/S100A9/VCAN/FCN1/S100A10/PLAUR` ~1.0 且 `CCL4/CCL3L/CCL3` **强负（−0.5 至 −0.8）**、`PI3K/AKT` 最高；本状态恰相反（CCL 阳性、PI3K/AKT 非最高、NF-κB/TNFα 最高）[r1]。
- **vs [[vs_mdc_clec9a_txnip_areg_dendritic]]**: mDC 为 `+CLEC9A +TXNIP +AREG +FCER1A(~1.0)`；本状态 `FCER1A` −1.0、`EGFR` ~1.0[r1]。
- **vs [[vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]]**: MdM1 是本状态再聚类后的 CCL4L2/CCL4/IL1B-high 趋化亚群 —— 二者共享 CCL4 轴，但 MdM1 属**再聚类后**的巨噬命名层[r1]。
- **vs [[monocyte]] (generic)**: 保留 `CD14/LYZ` 髓系骨架与 `-C1QA/-CD3E`，本页仅加肿瘤内状态限定（CCL 高、`FCER1A` 阴性、NF-κB 最高）[r1,r2]。
- **vs [[vs_myeloid_complement_tlr_csf1r_module_hub_vsig4]]**: VSIG4/补体 hub 是跨状态巨噬模块（IHC 可分辨高/低区）[见该页 r1]。

## Annotation Pitfalls

- **身份本身即为开放问题（最重要）**: 作者明确自陈无法确定本簇是独立 cluster 还是经典→非经典单核之间的**过渡态**；因此本页必须写作「中间型单核（Chu 2022，身份存疑）」[r1]。
- **M1/M2 打分是启发式**: 作者同时引用 Nahrendorf & Swirski 2016 指出 M1/M2 二元已被**网络模型**取代；M1/M2 模块分不可作为已验证极化轴[r1]。
- **NF-κB 驱动程序全为假设**: 「NF-κB-high 中间型单核驱动 p75NTR 依赖性 Schwann 细胞存活、HGF/c-Met 自分泌环、MMP-2/-9/-14、COX-2、IL-1、IL-6、TNFα、STAT1」**全部是论文提出的推论，无任何扰动实验**[r1]。
- **PROGENy 打分是推断**: NF-κB 0.6 等为通路活性基因集打分，无 p65 磷酸化/EMSA 层验证[r1]。
- **CellPhoneDB 权重多为低–中**: 全部为 permutation p<0.05 的推断；`ANXA1–FPR1` 的「COVID-19 细胞因子风暴」类比与恶性推断均为引文导入[r1]。
- **2,322 细胞再聚类 ≠ 已证实为巨噬**: MdM1–MdM4 的 "monocyte-derived macrophage" 命名是**转录相似度命名**，缺少形态学/谱系追踪证据[r1]。
- **n = 3 例肿瘤、良性病变、无正常前庭神经对照**；细胞数在论文内不一致（22,309 / 9,877 / 224,309），本库统一采用 **22,309**[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **谱系锚点**: `CL:0000576`（monocyte）[r2]；经 `parent: monocyte` 挂接。`granularity: cell_state` —— 身份定位待定，不得按 `cell_type` 引用。
- **配体–受体全景**: [[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]]。
- **相邻状态**: [[vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high]]（经典单核）、[[vs_mdc_clec9a_txnip_areg_dendritic]]（mDC）、[[vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]] / [[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]（再聚类臂）。
- 队列页：[[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]；管线：[[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]]。