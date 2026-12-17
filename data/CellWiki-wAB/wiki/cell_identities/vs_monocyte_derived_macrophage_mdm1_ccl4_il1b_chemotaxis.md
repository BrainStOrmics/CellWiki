---
id: vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis
type: cell_identity
granularity: cell_state
title: Monocyte-Derived Macrophage MdM1 (CCL4L2+ CCL4+ IL1B-high Chemotaxis / Lymphocyte-Migration State)
aliases:
- MdM1
- MdM 1
- Monocyte-derived macrophage 1
- VS MdM1
- Intermediate-monocyte-derived MdM1
- CCL4L2+ CCL4+ IL1B+ macrophage
cl_id: CL:0000235
parent: macrophage
confused_with:
- vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high
- vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high
- vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation
- macrophage
core_signature:
  rna:
    pos:
    - CCL4L2
    - CCL4
    - IL1B
    - LYZ
    - CD14
    neg:
    - HLA-DRB5
    - HLA-DRB6
    - GPNMB
---

# Monocyte-Derived Macrophage MdM1 (CCL4L2+ CCL4+ IL1B-high Chemotaxis / Lymphocyte-Migration State)

> The **chemokine-output arm** of the monocyte-derived macrophage compartment of sporadic vestibular schwannoma (VS): `CCL4L2+ CCL4+ IL1B-hi`, transcriptionally organized around **cell chemotaxis and lymphocyte migration** rather than antigen presentation. It is the myeloid recipient of the strongest ligand–receptor edge reported in the cohort (`ANXA1–FPR1`), and of `CCL5–CCR1` and `MIF–(CD74+CXCR4)`[r1].

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / intermediate-monocyte-derived MdM1)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, VS1–VS3, 22,309 QC-passed cells; see [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]): +CCL4L2[r1], +CCL4[r1], +IL1B[r1]; 谱系门控沿用髓系身份 `+LYZ/+CD14`[r1]
- **Provenance** (`re-clustering of the intermediate-monocyte subgroup`): 中间单核细胞亚群共 **2,322 细胞**被二次聚类为 4 群，作者重新注释为 "monocyte-derived macrophages 1–4"（MdM1–MdM4）；本页 = **MdM1**[r1]
- **Program** (`clusterProfiler/goProfiler GO BP`, 见 [[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]]): `prog:cell chemotaxis`, `prog:lymphocyte chemotaxis`, `prog:lymphocyte migration`, `prog:cellular response to IL-1`, `prog:chemokine-mediated signaling pathway` — **均 p = 0.002**[r1]
- **Ligand–receptor** (`CellPhoneDB`, default parameters, p < 0.05; CD8 T 作为 sender): 本群为**受体端**，接收 [[cd8_t_cell]] 的 `ANXA1–FPR1`（high）、`CCL5–CCR1`（high）、`MIF–(CD74+CXCR4)`（high）；配体端细节见 [[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]][r1]
- **Neighbouring senders**: 为 CXCL/CCL 轴的强接收端之一，发送方包括成纤维细胞 [[vs_fibroblast_fbc1_cxcl_sender_broadest_output]] 与 [[vs_fibroblast_fbc2_mif_complement_ccl21_pdgf_wnt]]、以及中间单核细胞 [[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]][r1]
- **Global immune context**: 髓系占 22,309 高质量细胞的 **55.10%**（clusters 1–5、11）；髓系与其余所有区室呈**负相关（−0.7 ~ −0.9）**，而与成纤维细胞的加权通讯为全局最粗链接[r1]

## Distinguishing

- **vs [[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]]**: 两者共享 `CCL4/CCL4L2` 轴（上游单核态为 `CCL4 + CCL3/CCL3L + CCL2 + EGFR+ FCER1A−`），但本群是**再聚类后的 MdM 状态**，以 `IL1B-hi` + 趋化 GO 为骨架；上游单核态的判别特征是 **NF-κB/TNFα/TGFβ 通路活性最高**（PROGENy），本页未以通路打分定义[r1]。
- **vs [[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]**: MdM3 是 MHC-II-high（`GPNMB+ HLA-DRB5+ HLA-DRB6+`）分支；本群为该轴的**阴性侧**（不作为抗原文库端），输出的是趋化/IL-1 程序而非抗原呈递[r1]。
- **vs [[vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high]]**: 经典单核为 `S100A8/S100A9/VCAN/FCN1/S100A10/PLAUR` 全阳性而 `CCL3/CCL4` 强阴性（≈ −0.5 ~ −0.8），并携带**最高 PI3K/AKT 通路分**；本群为 `CCL4L2/CCL4` 阳性侧[r1]。
- **vs [[macrophage]] (generic)**: 保留 `+LYZ/+CD14` 髓系门控，但本页以**中间单核再聚类来源 + 趋化 GO** 限定；本数据集**未**报告 `C1QA/B/C`、`MRC1`、`CD163` 等成熟组织巨噬标志的簇级定量，故不能把它当作已确证的成熟巨噬状态[r1]。

## Annotation Pitfalls

- **非经典 M1/M2 轴**: 作者的 M1/M2 模块打分（AddModuleScore, Hallmark M1/M2 up/down 集）被本人定位为**启发式**；论文同时引 Nahrendorf & Swirski 2016 承认 M1/M2 二元已被**网络模型**取代。本页因此不以 M1/M2 命名本状态[r1]。
- **再聚类来源 ≠ 谱系追踪**: "monocyte-derived" 是**转录组相似性 + 作者注释**的结论，无谱系条形码、无配对正常神经对照；不能据此排除组织驻留巨噬的可能[r1]。
- **IL1B 与 GO 条目的层**: `cellular response to IL-1`、`chemokine-mediated signaling` 是**簇 marker 的富集条目**，不是通路活性实测；`IL1B-hi` 是簇级相对表达，不是蛋白分泌证据[r1]。
- **CellPhoneDB 为推断**: 全部 L–R 边为置换检验（p < 0.05）推断，多为 low-to-medium weight；`ANXA1–FPR1` 为最强边（p < 0.01）但**未做阻断/共培养验证**，其"恶性/COVID-19 细胞因子风暴"类比为**引用而来**，非本数据所示[r1]。
- **队列极小**: n = 3 例散发性 VS，均为良性肿瘤、术前无放化疗；无本研究内的正常前庭神经 scRNA-seq 对照[r1]。
- **细胞数口径不一致**: 原文在不同段落写作 22,309 / 9,877 / 224,309，本库统一采用 **22,309**（见 contradictions.md）[r1]。
- **中间单核细胞地位未定**: 作者明确表示不确定该群是**独立簇**还是经典↔非经典单核之间的**过渡态**；这一不确定性同样上传到由它再聚类而来的 MdM1–MdM4[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000235`（见 [[macrophage]]）；本页为前庭神经鞘瘤组织特异的 `cell_state`，经 `parent: macrophage` 挂接。
- 同批 MdM 分支：[[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]（MHC-II-high 抗原呈递臂）；MdM2（mitotic spindle / ERK 负调控，TF: STAT5A/STAT5B/GLI2/…）与 MdM4（HLA class II-high + 中性粒激活/脂质分解代谢 GO）在本批未单独建页，其描述保留于队列页 [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]。
- 相关枢纽模块：[[vs_myeloid_complement_tlr_csf1r_module_hub_vsig4]]（VSIG4 补体/巨噬模块）、[[vs_mhc2_hla_dpb1_antigen_presentation_hub]]（HLA-DPB1 模块）。
- **证据等级**: 单篇、n = 3 的 exploratory scRNA-seq；无功能实验验证（作者自陈仍需 wet-lab 实验）。