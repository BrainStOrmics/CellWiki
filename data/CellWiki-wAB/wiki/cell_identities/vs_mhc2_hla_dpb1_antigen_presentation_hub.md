---
id: vs_mhc2_hla_dpb1_antigen_presentation_hub
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma MHC-Class-II / HLA-DPB1 Hub Module — HLA-DMA DPA1 DPB1 DMB Partner Cluster (degree-10 hub; widespread IHC positivity)
aliases: [HLA-DPB1 module, HLA-DPB1 hub, MHC class II hub, HLA-DPB1+ antigen-presentation module, HLA-DMA+ HLA-DPA1+ HLA-DMB+ module]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [vs_myeloid_complement_tlr_csf1r_module_hub_vsig4, vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation, schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation, vs_mdc_clec9a_txnip_areg_dendritic, dendritic_cell]
core_signature:
  rna:
    pos: [HLA-DPB1, HLA-DPA1, HLA-DMA, HLA-DMB, CD74]
    neg: [PTPRC]
---

# Vestibular Schwannoma MHC-Class-II / HLA-DPB1 Hub Module (HLA-DMA DPA1 DPB1 DMB Partner Cluster)

> One of the two **degree-10 hub genes** of the sporadic vestibular schwannoma (VS) transcriptional network: **HLA-DPB1**, whose partner cluster is the MHC class II processing module (`HLA-DMA`, `HLA-DPA1`, `HLA-DPB1`, `HLA-DMB`). `HLA-DPB1` protein shows **widespread brown staining** on FFPE IHC. The module is expressed highest in **Schwann cells SC-C1/SC-C3, MdM3/MdM4 macrophages and mDC** — a three-compartment antigen-presentation axis, and a proposed candidate biomarker/therapeutic target[r1].
>
> **Cell-type scope**: this is a **shared MHC-II module** distributed across Schwann cells, macrophages and dendritic cells (not a single cluster). The `cl_id`/`parent` below anchor it to the canonical professional antigen-presenting lineage for registry purposes only; the module itself spans multiple lineages.

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / HLA-DPB1-high MHC-II module)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, VS1–VS3, 22,309 QC-passed cells; see [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]): 网络枢纽 **degree = 10**；伙伴簇 = `HLA-DMA`, `HLA-DPA1`, `HLA-DPB1`, `HLA-DMB`[r1]
- **Top-expressing compartments** (`highest in`): **Schwann SC-C1/SC-C3**（[[schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation]]，HLA-DPB1/HLA-DRA/S100A6-high，GSVA 富集于 hematopoiesis）、**MdM3/MdM4 巨噬**（[[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]）与 **mDC**（[[vs_mdc_clec9a_txnip_areg_dendritic]]）[r1]
- **Protein** (`IHC`, FFPE, Envision 2-step; EDTA 100 °C 20 min; Abcam rabbit **EPR11226**; two blinded pathologists): FFPE VS 切片上呈**广泛棕染**（与 VSIG4 的高/低区分离不同）[r1]
- **Gene-set context** (`131 overlapping DEGs`, own scRNA-seq ∩ GSE141801 ∩ GSE54934; see [[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]]): KEGG 上调 = signal receptor pathway、**MHC class II**；另富集 MHC class II receptor activity/activation；模块分**髓系最高（median ≈ 0.2）**、Schwann ≈ 0.1、**T/B 为负**[r1]
- **Adjacent Schwann program**: SC-C3 另富集 **MAPK signaling**（去分化/转分化假说），并有 SC 亚群中最高的 **FOS/JUNB**；SC-C5_Myelin 与 SC-C6 位于 pseudotime 起点[r1]
- **Proposed utility**: HLA-DPB1（与 VSIG4 并列）被提议为散发性 VS 的**候选生物标志物与潜在治疗靶点**；依据为 IHC 可见 + 网络度，而非队列量化或生存分析[r1]

## Distinguishing

- **vs [[vs_myeloid_complement_tlr_csf1r_module_hub_vsig4]]**: 另一 degree-10 枢纽 **VSIG4**，伙伴簇为补体/清道夫/TREM2 模块（`C1QA/C1QB/C3AR1/CSF1R/TREM2/TLR1/TLR7`）；IHC 表现为**高/低表达区分离**；本页为 **MHC class II 加工机器**，IHC 为**广泛阳性**[r1]。
- **vs [[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]**: MdM3 是**单一髓系状态**，以 `GPNMB+ HLA-DRB5+ HLA-DRB6+` 定义（DRB 而非 DP 等位）；本页是**跨谱系模块**且核心是 **HLA-DPB1/DPA1/DMA/DMB**。两者属同一 MHC-II 轴的不同解析层，引用须写清层[r1]。
- **vs [[schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation]]**: 该页是**肿瘤性 Schwann 细胞**的状态（HLA-DPB1/HLA-DRA/S100A6-high，hematopoiesis GSVA）；本页不主张胶质身份，二者在模块层面共表达同一 MHC-II 基因[r1]。
- **vs [[vs_mdc_clec9a_txnip_areg_dendritic]]**: mDC 以 `CLEC9A+ TXNIP+ AREG+ FCER1A-hi` 定义，是经典抗原呈递谱系；本页的模块在该群中高表达，但 mDC 的边界由其自身 marker 决定，不由 HLA-DPB1 决定[r1]。
- **vs [[dendritic_cell]] (generic)**: 该页为 `HLA-DRA/HLA-DPB1/FLT3/CLEC9A/CD1C/LILRA4/LAMP3` 参考谱系定义；本页为**肿瘤内共表达模块**，`cl_id`/`parent` 仅作注册锚定[r1]。

## Annotation Pitfalls

- **"模块" ≠ 细胞类型**: 本页来自**基因共表达网络**的枢纽模块（无对应单细胞簇编号），**不得**当作可独立门控的簇；跨谱系共表达意味着用 `HLA-DPB1+` 单独门控会同时纳入 Schwann、巨噬与 DC[r1]。
- **IHC 的"广泛阳性"不等于特异**: HLA class II 在多种髓系与部分非免疫细胞本底表达；扁平对比下无法区分"肿瘤细胞上调"与"浸润细胞贡献"，**无双重染色/定量面积分析**[r1]。
- **IHC 仅为半定量**: 两位双盲病理医师目视描述；**无队列量化、无 H-score、无生存分析**；"candidate biomarker" 属**提议**[r1]。
- **MHC-II 升高的功能解读是假设**: MdM3/MdM4 的 MHC-II 升高被作者读作"活化巨噬 + 肿瘤抗原呈递潜能"，但**无 MHC-II–peptide 四聚体、无 TCR 测序、无共培养**；`HLA-DPB1` 的上调亦可能反映 IFN 驱动的一般性免疫活化[r1]。
- **SC 侧 MHC-II 的解读需节制**: SC-C1/SC-C3 的 `HLA-DPB1/HLA-DRA/S100A6` + hematopoiesis GSVA 被读作 Schwann 细胞**共选 MHC-II/白细胞样转录**（去分化/转分化假说，与 MAPK 程序关联）；**无功能验证，无抗原呈递实测**；作者的"向血管增殖贡献"亦为假设[r1]。
- **`HLA-DMA/DMB` 的生物学含义**: 二者编码 DM α/β 链（催化 CLIP 交换、促进肽装载），其共富集提示加工能力而非仅膜表面表达；但本页不主张已测 **蛋白复合体装配**[r1]。
- **等位基因层面的限度**: 单细胞短读长定量**无法分辨 HLA 等位/单倍型**；`HLA-DPB1` 的基因型/表达与疾病关联（cBioPortal 相关引用）本数据未做[r1]。
- **队列限制**: n = 3 例良性散发性 VS、无本研究内正常前庭神经对照；"广泛阳性"在正常神经/其他肿瘤中的基线未知，不可外推为 VS 特异[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5

## Notes

- Registry anchor: `CL:0000990` + `parent: dendritic_cell`（专业抗原呈递谱系锚定）；**页面本体是跨谱系 MHC-II 枢纽模块**，实际高表达细胞见 **Schwann**（[[schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation]]）、**MdM3/MdM4**（[[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]）与 **mDC**（[[vs_mdc_clec9a_txnip_areg_dendritic]]）。
- 姊妹枢纽页：[[vs_myeloid_complement_tlr_csf1r_module_hub_vsig4]]（VSIG4）。
- 相关特征页：[[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]]。
- **证据等级**: 单篇、n = 3；枢纽来自共表达网络；IHC 为半定量目视（Abcam EPR11226）；无功能实验、无生存分析。