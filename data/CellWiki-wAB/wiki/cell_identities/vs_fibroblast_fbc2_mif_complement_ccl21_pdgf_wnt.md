---
id: vs_fibroblast_fbc2_mif_complement_ccl21_pdgf_wnt
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Fibroblast FB-C2 — MIF+ COMPLEMENT+ CCL21+ CCL20+ PDGF/PDGFRB+ ADIPOQ(CHEMERIN)+ TREM2+ CALCR+ BMP3+ WNT+ Sender
aliases:
- FB-C2
- FB C2
- VS fibroblast 2
- Fibroblast-C2
- CAF-like FB-C2
- CCL21+ CCL20+ fibroblast
- MIF+ complement+ fibroblast
cl_id: CL:0000057
parent: vs_fibroblast_sc_niche_stromal
confused_with:
- vs_fibroblast_fbc1_cxcl_sender_broadest_output
- vs_fibroblast_sc_niche_stromal
- pericyte
- vs_vascular_smooth_muscle
core_signature:
  rna:
    pos:
    - COL1A1
    - COL1A2
    - CCL21
    - CCL20
    - MIF
    - PDGFRB
    - ADIPOQ
    - TREM2
    neg:
    - PTPRC
    - PECAM1
    - SOX10
---

# Vestibular Schwannoma Fibroblast FB-C2 — MIF+ COMPLEMENT+ CCL21+ CCL20+ PDGF/PDGFRB+ ADIPOQ(CHEMERIN)+ TREM2+ CALCR+ BMP3+ WNT+ Sender

> The **chemokine/growth-factor-dense** fibroblast state of sporadic vestibular schwannoma: a `COL1A1+ COL1A2+` CAF-like stromal cell that ranks high in the signaling-role matrix for **MIF, COMPLEMENT, CCL21, CCL20, PDGF/PDGFB/PDGFRB, ADIPOQ(CHEMERIN), TREM2, CALCR, BMP3, WNT, GALE and ANNEXIN**, with CellPhoneDB weights peaking toward **CD8 T cells and classical monocytes** — while itself receiving `GZMA–F2R` / `GZMA–PARD3` from CD8 T cells and `MIF–(CD74+CXCR4)`[r1].

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / fibroblast FB-C2)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, VS1–VS3, 22,309 QC-passed cells; see [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]): 成纤维细胞区室占全部细胞的 **5.53%**（FB-C1、FB-C2 两亚群）；谱系门控沿用 `+COL1A1/+COL1A2`，`-PTPRC/-PECAM1/-SOX10`[r1]
- **Signaling-role matrix** (`Fig 4G`, high): **MIF**, **GALE**, **ANNEXIN**, **COMPLEMENT**, **CCL21**, **CCL20**, **PDGF / PDGFB / PDGFRB**, **CHEMERIN (ADIPOQ)**, **TREM2**, **CALCR**, **BMP3**, **WNT**[r1]
- **Communication** (`CellPhoneDB`, default parameters, p < 0.05): 权重 medium-to-high，**峰值朝向 CD8 T（[[cd8_t_cell]]）与经典单核（[[vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high]]）**；配体–受体细节见 [[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]][r1]
- **Recipient edges**: 本群作为**受体端**亦接收 CD8 T 的 `GZMA–F2R` 与 `GZMA–PARD3`（medium），以及 `MIF–(CD74+CXCR4)`（high）[r1]
- **Global graph**: **成纤维细胞–髓系**为加权最粗的全局链接；成纤维细胞整体携带最广泛的细胞间互作网络；其他强链接 = 髓系–Schwann、髓系–内皮、成纤维细胞–Schwann[r1]
- **Per-tumor abundance** (`Fig 1C`): VS1 成纤维细胞 7%、VS2 **0%**、VS3 7%[r1]
- **Compartment coupling** (`Fig 1D`): 成纤维细胞–Schwann 相关 0.9、–内皮 0.85；**髓系与所有其他区室负相关（−0.7 ~ −0.9）**[r1]

## Distinguishing

- **vs [[vs_fibroblast_fbc1_cxcl_sender_broadest_output]]**: FB-C1 的 CellPhoneDB 权重**弥散覆盖几乎所有免疫受体端**（CD8 T、CD8 naive、CD4 T、B、NK、mDC、经典/中间单核）并是**最广的 CXCL 发送者**，其标志性角色为 **GAS6 与 ANO6PT**。本群则是**角色集中的"密集配体"型** sender（MIF/COMPLEMENT/CCL21/CCL20/PDGF/CHEMERIN/TREM2/CALCR/BMP3/WNT），且**同时是 CD8 T 细胞毒颗粒酶边的受体端**——这是 FB-C1 页未报告的角色[r1]。
- **vs [[vs_fibroblast_sc_niche_stromal]]**: 该页为 Dong 2025（BD Rhapsody）VS 成纤维细胞（`DCN+ LUM+ CYP1B1+ OGN+ VIT+ OMD+ SCARA5+`，CellChat 中心枢纽：FGF/PSAP/MDK/IGF/ANGPTL/CXCL）；本页为 Chu 2022（10x 3' v3）**FB-C2 亚群**。两队列平台与 marker 集不共享，仅共有 `COL1A1/COL1A2` 基质骨架；`CCL21/CCL20/TREM2/CALCR` 未在该页作为门控。
- **vs [[pericyte]] / [[vs_vascular_smooth_muscle]]**: `RGS5/ACTA2/MYH11` 收缩装置为主、紧贴微血管；本群为 ECM/分泌型间质。**注意** `PDGFRB` 亦为周细胞标志，`TREM2`、`ADIPOQ` 在脂肪/髓系亦可检出，故本页这些基因**不可单独**用作成纤维细胞门控。
- **vs [[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]] / myeloid**: `TREM2`、`ADIPOQ(CHEMERIN)` 常与巨噬细胞状态共现，但本群保留 `+COL1A1/+COL1A2` 且 `-PTPRC`，须与髓系区分[r1]。

## Annotation Pitfalls

- **`ADIPOQ` 作为 CHEMERIN 标签**: 论文 signaling-role matrix 中写作 "CHEMERIN (ADIPOQ)"，即用 `ADIPOQ`/`RARRES2` 轴作为 chemerin 通路标签；**不可**读作本群为脂肪细胞，亦不可据此判脂肪分化。保留原文写法并以后续原始矩阵核对为准[r1]。
- **"促恶性/促血管新生"是假设**: 作者明确本肿瘤为**良性**，侵袭/转移/血管通透性比较与抗 VEGF 相关性均**引用而来**；血管通透性–VS 生长的联系不在本数据集内[r1]。
- **CellPhoneDB 权重 ≠ 功能**: 全部边为置换推断（p < 0.05），多为 low-to-medium；无权阻断、无共培养迁移实验。论文报告的 L–R 边均以 **CD8 T 为 sender**，本群作为 sender 的 CXCL/CCL 方向同为推断[r1]。
- **`GZMA–F2R/PARD3` 的生物学解释受限**: 颗粒酶 A 经 `F2R(PAR1)`、`PARD3` 作用于成纤维细胞是**推断边**（medium），无裂解/切割底物或杀伤实验；不得读作本群被 CD8 T 杀伤[r1]。
- **`WNT`/`BMP3` 是通路级标签**: matrix 中以通路名（WNT）而非单一配体列出，引用具体分子前须回原表核对[r1]。
- **VS2 的 0% 成纤维细胞**: 单肿瘤层面为采样/解离缺口，不可读作"VS2 无成纤维细胞"或 FB-C2 与 Antoni 组分无关；矩阵未按肿瘤分层[r1]。
- **QC 依赖**: `nFeature_RNA < 5,000`、`nCount_RNA < 20,000`、`mito% < 30%`、去除线粒体/核糖体基因并经 scDblFinder 去双细胞 —— 基质细胞的易碎性与双细胞剔除可能系统性影响本群占比（见 [[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]]）[r1]。
- **无正常神经对照、无功能验证**: n = 3 例散发性 VS；作者自陈仍需 wet-lab 实验验证所有亚群推断[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000057`（见 [[fibroblast]]）；本页为前庭神经鞘瘤组织特异的 `cell_state`，经 `parent: vs_fibroblast_sc_niche_stromal` 挂接。
- 伙伴亚群：[[vs_fibroblast_fbc1_cxcl_sender_broadest_output]]。
- 相关特征页：[[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]]、[[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]]。
- 相关髓系接收端：[[vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high]]、[[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]]、[[vs_mdc_clec9a_txnip_areg_dendritic]]。
- **证据等级**: 单篇、n = 3、exploratory scRNA-seq + CellPhoneDB 推断；无空间原位、无功能扰动。