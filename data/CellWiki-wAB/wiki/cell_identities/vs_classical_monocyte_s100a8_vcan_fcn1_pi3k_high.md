---
id: vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Classical Monocyte — S100A8+ S100A9+ VCAN+ FCN1+ S100A10+ PLAUR+; Highest PI3K/AKT Score; CCL3/CCL4-Negative
aliases: [VS classical monocyte, Classical monocyte (VS), cMono (VS), S100A8+ S100A9+ VCAN+ FCN1+ monocyte (VS), VS myeloid subgroup 2]
cl_id: CL:0000576
parent: monocyte
confused_with: [vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high, vs_mdc_clec9a_txnip_areg_dendritic, vs_myeloid_complement_tlr_csf1r_module_hub_vsig4]
core_signature:
  rna:
    pos: [S100A8, S100A9, VCAN, FCN1, S100A10, PLAUR]
    neg: [CCL4, CCL3L3, CCL3, FCER1A]
---

# Vestibular Schwannoma Classical Monocyte

> The classical-monocyte arm of the vestibular-schwannoma myeloid compartment (myeloid = **55.1% of 22,309 high-quality cells**): `S100A8+ S100A9+ VCAN+ FCN1+ S100A10+ PLAUR+` (all relative ~1.0) with **strongly negative `CCL4/CCL3L/CCL3`** (−0.5 to −0.8) and the **highest PROGENy PI3K/AKT pathway score (0.6)** of the myeloid states.

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / classical monocyte)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, 3 tumors VS1–VS3): hi:S100A8[r1], hi:S100A9[r1], hi:VCAN[r1], hi:FCN1[r1], hi:S100A10[r1], hi:PLAUR[r1]（相对值均 ~1.0）[r1]
- **RNA** (`10x`, 阴性门控): -CCL4[r1], -CCL3L[r1], -CCL3[r1]（−0.5 至 −0.8，与 [[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]] 的 ~1.0 严格相反）[r1]
- **RNA** (`10x`): hi:BTG1[r1], hi:RPL13[r1]（核糖体/应激相关高表达）[r1]
- **Pathway** (`PROGENy`, 通路活性): **PI3K/AKT = 0.6（髓系各状态中最高）** —— 作者读作增殖/抗凋亡/化疗耐药轴[r1]
- **Lineage gate** (`myeloid` 共用): +LYZ[r1], +CD14[r1]
- **Cell–cell communication** (`CellPhoneDB`, p<0.05，**本状态为主要接收端**)：
  - `ANXA1`–`FPR1`: CD8 T → 经典单核，**p<0.01，全图最强边**；对中间型单核与 FB-C2 亦高[r1]
  - `CCL5`–`CCR1`: CD8 T → 经典单核（高）[r1]
  - `CCL2`–`CCR2`: CD8 T → 经典单核[r1]
  - `MIF`–`(CD74+CXCR4)` 高、`MIF`–`(CD74+CD44)` 中/高；`IFNG`–`(IFNGR1+IFNGR2)` 中[r1]
  - `TNFSF14`–`TNFRSF14`/`LTBR`（p<0.01，权重 minimal）[r1]
- **Signaling-role matrix** (`Fig 4G`): 经典单核在 **CD74, SDC1, SELE, RESISTIN, GAS, RPS, IL1R2, LIGHT, TNFSF13B** 上为 high[r1]
- **Compartment correlation**: 髓系整体与其它区室**负相关（−0.7 至 −0.9）**；成纤维–髓系为全局通信图**最粗边**[r1]

## Distinguishing

- **vs [[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]]**: 判别轴是 `CCL4/CCL3L/CCL3/CCL2/EGFR`（中间型 ~1.0 vs 本状态负）与 `FCER1A`（中间型 −1.0）；通路层则本状态 `PI3K/AKT` 最高、中间型 `NF-κB/TNFα/TGFβ` 最高[r1]。
- **vs [[vs_mdc_clec9a_txnip_areg_dendritic]]**: mDC 为 `FCER1A` ~1.0、`CLEC9A/TXNIP/AREG` 阳性且 `S100A8/S100A9/VCAN/FCN1/S100A10/PLAUR` **低**；本状态恰为后者全高、`FCER1A` 阴性[r1]。
- **vs [[monocyte]] (generic)**: 沿用 `FCN1/S100A8/S100A9/VCAN/CD14` 骨架并保留 `-C1QA/-CD3E`，本页只加肿瘤内状态限定（`PLAUR`/`S100A10` 高、PI3K/AKT 最高、`CCL3/CCL4` 阴性）[r1,r2]。
- **vs [[vs_myeloid_complement_tlr_csf1r_module_hub_vsig4]]**: VSIG4/补体模块是**跨状态巨噬 hub**（IHC 可分辨高/低表达区，并含 `C1QA/C1QB/C3AR1/CSF1R`）；本状态不被该 hub 定义为载体状态[见该页 r1]。
- **vs [[vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]]**: MdM1 为 `CCL4L2/CCL4/IL1B`-high 的趋化状态（源自中间型单核再聚类），与本状态的 `CCL4` 阴性相反[r1]。

## Annotation Pitfalls

- **PI3K/AKT 0.6 是通路打分**: PROGENy 通路活性为**基因集推断**，无磷酸化蛋白层验证；「抗凋亡/化疗耐药」的 MDR 关联系**引文导入**，本文未做药物实验[r1]。
- **`CCL3/CCL4` 阴性是本状态的判别特征、不是 dropout**: 三基因同为 −0.5 至 −0.8 的强负，方向一致；不得当技术缺失处理，也**不得**用 `CCL3/CCL4+` 反推本状态[r1]。
- **「经典单核/中间型单核」边界依作者自陈不稳定**: 作者明确表示中间型单核是否为独立簇还是经典→非经典之间的**过渡态**尚不确定，故两者边界不可当作硬边界[r1]。
- **~1.0 是相对打分**: 论文的 ~1.0 / −0.5 类数值为 **AddModuleScore 相对表达**，非 UMI 绝对计数或蛋白层读数[r1]。
- **CellPhoneDB 全为推断**: permutation p<0.05，权重多为低–中；`ANXA1–FPR1` 被作者用 COVID-19 细胞因子风暴与恶性肿瘤类比强化，**属引文假设**[r1]。
- **n = 3 例肿瘤、良性病变、无正常前庭神经对照**；髓系占比在 VS1/VS2/VS3 间为 53%/77%/43%，差异可能混杂患者间（Antoni 组分）差异[r1]。
- **细胞数不一致**: 论文出现 22,309 / 9,877 / 224,309；本库统一采用 **22,309**[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **谱系锚点**: `CL:0000576`（monocyte）[r2]；经 `parent: monocyte` 挂接。
- **配体–受体全景**: [[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]]（本状态为 CXCL/CCL 主接收端，发送端为成纤维细胞 FB-C1/FB-C2 与中间型单核）。
- 队列页：[[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]；管线：[[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]]。
- **131-DEG 模块打分在髓系最高**（median ~0.2），见 [[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]]。