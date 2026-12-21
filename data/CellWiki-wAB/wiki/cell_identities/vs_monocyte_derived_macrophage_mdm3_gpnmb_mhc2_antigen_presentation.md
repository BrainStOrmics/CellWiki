---
id: vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation
type: cell_identity
granularity: cell_state
title: Monocyte-Derived Macrophage MdM3 (GPNMB+ HLA-DRB5+ HLA-DRB6+ MHC-Class-II-High Antigen-Presentation State)
aliases:
- MdM3
- MdM 3
- Monocyte-derived macrophage 3
- VS MdM3
- GPNMB+ macrophage
- MHC-II-high monocyte-derived macrophage
cl_id: CL:0000235
parent: macrophage
confused_with:
- vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis
- vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high
- vs_mhc2_hla_dpb1_antigen_presentation_hub
- vs_mdc_clec9a_txnip_areg_dendritic
- macrophage
core_signature:
  rna:
    pos:
    - GPNMB
    - HLA-DRB5
    - HLA-DRB6
    - CD74
    - HLA-DRA
    neg:
    - CCL4L2
    - IL1B
---

# Monocyte-Derived Macrophage MdM3 (GPNMB+ HLA-DRB5+ HLA-DRB6+ MHC-Class-II-High Antigen-Presentation State)

> The **MHC class II-high** arm of the monocyte-derived macrophage compartment of sporadic vestibular schwannoma: `GPNMB+ HLA-DRB5+ HLA-DRB6+`, transcriptionally organized around **complement activation, synapse pruning and cell-junction disassembly**. The authors interpret the elevated MHC-II in MdM3/MdM4 as an **activated macrophage state with tumor-antigen-presentation capacity** — an explicit hypothesis, not a demonstrated function[r1].

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / intermediate-monocyte-derived MdM3)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, VS1–VS3, 22,309 QC-passed cells; see [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]): +GPNMB[r1], +HLA-DRB5[r1], +HLA-DRB6[r1]（MHC-II-high）; 谱系门控沿用髓系身份 `+LYZ/+CD14`[r1]
- **Provenance** (`re-clustering of the intermediate-monocyte subgroup`): 中间单核细胞 **2,322 细胞**二次聚类为 MdM1–MdM4；本页 = **MdM3**[r1]
- **Program** (`clusterProfiler/goProfiler GO BP`): `prog:synapse pruning`, `prog:complement activation`, `prog:regulation of complement activation`, `prog:cell junction disassembly`, `prog:platelet degranulation`[r1]
- **Antigen-presentation claim** (`author interpretation`, hypothesis-level): MdM3 与 MdM4 的 MHC-II 升高被判读为**活化巨噬状态 + 肿瘤抗原呈递潜能**；论文由此提出其向 [[cd8_t_cell]] 呈递抗原的可能[r1]
- **MHC-II module overlap**: 本群的 `HLA-DRB5/HLA-DRB6` 与队列内第二枢纽基因 **HLA-DPB1**（与 HLA-DMA/DPA1/DPB1/DMB 成伙伴簇，网络 degree 10）属同一 MHC-II 轴；见 [[vs_mhc2_hla_dpb1_antigen_presentation_hub]][r1]
- **Companion state (MdM4)**: 同批 MdM4 亦为 HLA class II-high，但 GO 为**中性粒细胞激活/脱颗粒/中性粒介导免疫**与**脂质分解代谢**；高 TF 活性 = MYC, ETV4, E2F4, TP53, HIF1A, PPARG, EGR1, SP1, CEBPD, BACH1, USF1, USF2（USF1–lncRNA HAS2-AS1 胶质瘤侵袭联系为引用，非本数据）[r1]
- **Global immune context**: 髓系占 22,309 细胞的 **55.10%**；GO 富集见 neutrophil activation/degranulation、leukocyte cell–cell adhesion、ossification；髓系与其余区室负相关（−0.7 ~ −0.9）[r1]

## Distinguishing

- **vs [[vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]]**: MdM1 为 `CCL4L2+ CCL4+ IL1B-hi` 的**趋化/淋巴细胞迁移**臂（GO: cell chemotaxis, lymphocyte chemotaxis, cellular response to IL-1）；本群为**抗原呈递臂**，两者构成再聚类后同一 MdM 池的两极[r1]。
- **vs [[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]]**: 上游中间单核为 `CCL4/CCL3/CCL3L/CCL2/EGFR+ FCER1A−` 且 **NF-κB/TNFα/TGFβ 通路活性最高**；本页不作为 NF-κB 高活性状态定义[r1]。
- **vs [[vs_mdc_clec9a_txnip_areg_dendritic]]**: mDC 为 `CLEC9A+ TXNIP+ AREG+ FCER1A-hi`、`S100A8/S100A9/VCAN/FCN1` low —— 属**树突状细胞**程序；本群为 `GPNMB+ HLA-DRB5/HLA-DRB6+` 的巨噬侧，无 `CLEC9A/FCER1A` 门控[r1]。
- **vs [[vs_mhc2_hla_dpb1_antigen_presentation_hub]]**: 后者是以 **HLA-DPB1** 为中心的**枢纽模块页**（跨细胞类型，含 Schwann SC-C1/SC-C3 与 mDC）；本页是**单一 MdM 状态**，以 `GPNMB` 与 HLA-DRB5/DRB6 为簇级限定[r1]。
- **vs [[macrophage]] (generic)**: 保留髓系门控，但本数据集**未**报告 `C1QA/B/C`、`MRC1(CD206)`、`CD163` 的簇级定量；`GPNMB` 常与脂质/修复相关巨噬（如 TREM2+ 轴）共现，但本页不以任何"修复/脂质"程序定义该群[r1]。

## Annotation Pitfalls

- **"肿瘤抗原呈递"是假设，非观测**: 无 MHC-II–peptide 四聚体、无抗原特异性 T 细胞共培养、无 TCR 测序；结论仅由 `HLA-DRB5/DRB6` 簇级表达 + GO 推断[r1]。
- **`synapse pruning` / `complement activation` 为 GO 条目层**: 这些神经发育/免疫学条目由簇 marker 富集得到，**不等于**本群在肿瘤中执行突触修剪或补体介导的细胞毒性；无 C3/C4 蛋白沉积或突触标记原位证据[r1]。
- **`platelet degranulation` 条目需谨慎**: 该 GO 条目在髓系表达谱中常由共享颗粒/分泌基因驱动，本数据集无血小板、无巨核细胞对照，不可读作本群具备血小板样功能[r1]。
- **GPNMB 非排他**: `GPNMB` 在多种髓系与肿瘤细胞（含黑色素瘤与部分胶质瘤）可检出，跨队列不可单独用作 MdM3 门控；须与 `HLA-DRB5/HLA-DRB6` 加 `LYZ/CD14` 联用[r1]。
- **判据来自再聚类**: MdM3 的边界依赖中间单核的**二次聚类**；作者本人不确定中间单核是独立簇还是过渡态，因此 MdM3 的边界稳健性未经独立数据复现[r1]。
- **CellPhoneDB 未以 MdM3 为 sender**: 论文报告的 L–R 边均以 CD8 T 为 sender（`ANXA1–FPR1`、`CCL5–CCR1`、`CCL2–CCR2`、`MIF`、`IFNG`、`TNFSF14`、`GZMA–F2R/PARD3`、`GRN–SORT1`、`IL16–CD4`）；**没有**一条直接检验本群 → CD8 T 的抗原呈递轴[r1]。
- **队列与验证限制**: n = 3 良性 VS、无正常前庭神经 scRNA 对照；IHC 验证（HLA-DPB1 EPR11226、VSIG4 EPR22576-70）为**半定量、双盲病理医师目视**，无队列量化、无生存分析[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000235`（见 [[macrophage]]）；本页为前庭神经鞘瘤组织特异的 `cell_state`，经 `parent: macrophage` 挂接。
- 同批 MdM 分支：[[vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]]（趋化/IL-1 臂）。MdM2 与 MdM4 的描述保留于队列页 [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]。
- 相关模块/特征页：[[vs_mhc2_hla_dpb1_antigen_presentation_hub]]、[[vs_myeloid_complement_tlr_csf1r_module_hub_vsig4]]、[[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]]。
- **证据等级**: 单篇、n = 3、exploratory scRNA-seq，功能解读均为作者假设；无功能实验验证。