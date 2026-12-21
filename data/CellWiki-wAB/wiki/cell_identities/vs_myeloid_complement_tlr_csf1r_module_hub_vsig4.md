---
id: vs_myeloid_complement_tlr_csf1r_module_hub_vsig4
type: cell_identity
granularity: cell_state
title: VSIG4-High Myeloid / Macrophage Module in Vestibular Schwannoma (VSIG4 Partner Network; IHC-Validated High/Low Regions)
aliases: [VSIG4+ macrophage, VSIG4-high myeloid, VSIG4 module, VSIG4 hub, C1QA+ C1QB+ C3AR1+ macrophage, Complement-restriction myeloid module]
cl_id: CL:0000235
parent: macrophage
confused_with: [vs_mhc2_hla_dpb1_antigen_presentation_hub, vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation, vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis, macrophage, tmem119_microglia]
core_signature:
  rna:
    pos: [VSIG4, C1QA, C1QB, C3AR1, CSF1R, TREM2, TLR1, TLR7, IRF8, CYBB, CX3CR1, CD86, CD14, LY86, FCGR3A, MS4A6A]
    neg: [CD3E, MS4A1]
---

# VSIG4-High Myeloid / Macrophage Module in Vestibular Schwannoma (VSIG4 Partner Network)

> One of the two **degree-10 hub genes** of the sporadic vestibular schwannoma (VS) transcriptional network: **VSIG4**, whose partner cluster is a **macrophage/complement restriction-point module** (`C1QA C1QB C3AR1 CSF1R TREM2 TLR1 TLR7 IRF8 CYBB CX3CR1 CD86 CD4 LY86 FCGR3A MS4A6A CD14`). `VSIG4` protein is detectable by IHC in FFPE tumor sections and resolves **distinct high- vs low-expression areas**[r1].

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / VSIG4-high myeloid module)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, VS1–VS3, 22,309 QC-passed cells; see [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]): 网络枢纽 **degree = 10**；伙伴簇 = `TLR1`, `CSF1R`, `TREM2`, `TLR7`, `IRF8`, `CYBB`, `CX3CR1`, `CD86`, `CD4`, `LY86`, `FCGR3A`, `MS4A6A`, `C1QA`, `C1QB`, `C3AR1`, `CD14`[r1]
- **Protein** (`IHC`, FFPE, Envision 2-step; EDTA 100 °C 20 min; Abcam rabbit **EPR22576-70**; two blinded pathologists): 本模块蛋白层**可检出**，并显出**明确的高表达区与低表达区**（与 HLA-DPB1 的"广泛棕染"形成对照）[r1]
- **Gene-set context** (`131 overlapping DEGs`, own scRNA-seq ∩ GSE141801 ∩ GSE54934; see [[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]]): 补体激活（complement activation、protein activation cascade、membrane attack complex）、**scavenger receptor activity**、**mannose/carbohydrate binding** 为该 131 基因集的 GO 主题；模块分在**髓系最高（median ≈ 0.2）**，T/B 为负[r1]
- **Function (imported rationale, not shown here)**: VSIG4 表达于 M2 巨噬/TAM，结合 CD8 T 细胞配体、抑制其细胞毒性；阻断 VSIG4 可解除抑制、**M2→M1 复极化**并刺激 CD8 T 增殖（Liao 2014；Xu 2015 胶质瘤）；与肺癌及高级别胶质瘤不良预后相关 —— 均为**引用**，本数据集未做验证[r1]
- **Compartments**: 髓系占 22,309 细胞的 **55.10%**（clusters 1–5、11）；髓系与其余区室负相关（−0.7 ~ −0.9）；髓系 GO = neutrophil activation/degranulation、leukocyte cell–cell adhesion、ossification[r1]

## Distinguishing

- **vs [[vs_mhc2_hla_dpb1_antigen_presentation_hub]]**: 另一个 degree-10 枢纽 **HLA-DPB1**（伙伴 HLA-DMA/DPA1/DPB1/DMB）；本页为 **VSIG4 + 补体/清道夫模块**。两者在 IHC 上表型不同：HLA-DPB1 为**广泛棕染**，VSIG4 为**高低表达区分离**[r1]。
- **vs [[vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]]**: MdM1 以 `CCL4L2/CCL4/IL1B` + 趋化 GO 定义；本页是**枢纽模块（跨簇的基因网络）**，不是单一聚类状态，其伙伴簇含 `C1QA/C1QB/C3AR1`（补体）与 `CSF1R/TREM2/TLR1/TLR7`（模式识别/存活），与 MdM1 的趋化程序不同[r1]。
- **vs [[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]**: MdM3 为 `GPNMB+ HLA-DRB5+ HLA-DRB6+` 的 MHC-II-high 抗原呈递臂；本页不作 MHC-II 定义[r1]。
- **vs [[macrophage]] (generic)**: 保留髓系门控与 `C1QA/C1QB` 的成熟组织巨噬特征；但本页的判据是 **VSIG4 网络度 + IHC 高低区**，而非某个聚类编号[r1]。
- **vs [[tmem119_microglia]]**: `CX3CR1`、`TREM2`、`C1QA/B` 与中枢小胶质共有；但 VSIG4 是**外周/肿瘤髓系**受限的标志，本数据非 CNS 组织来源、非 `TMEM119/P2RY12` 门控[r1]。

## Annotation Pitfalls

- **"模块" ≠ "细胞类型"**: 本页是从**基因共表达网络**（BiNGO/cBioPortal 风格）得到的**枢纽模块**，`VSIG4` 并不等同于某个已定名的单细胞簇；不得把它当作一个可独立门控的簇，或与 MdM1–MdM4 等再聚类标签一一对应[r1]。
- **模块内基因不可单独作门控**: `TREM2`、`CD14`、`CX3CR1` 在多种髓系与内皮/间质可检出；`CD4` 出现在伙伴簇内是**非典型**现象（通常为 T 细胞标志），提示该共表达模块可能受 ambient RNA 或双细胞影响（见 [[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]] 中的 scDblFinder 步骤）——本页保留原文伙伴簇写法，不据此推断髓系表达 CD4 蛋白[r1]。
- **IHC 仅为半定量**: 两位双盲病理医师目视判读，**无队列级量化、无面积/染色强度评分、无生存分析**；"高低表达区"是目视区域描述，不是定量梯度[r1]。
- **功能解读靠引文**: VSIG4 的免疫抑制 / M2 复极化 / 促进 CD8 增殖结论来自 2014–2015 年的另两篇研究（黑色素瘤、胶质瘤语境），**本 VS 数据未测** CD8 增殖、细胞毒或细胞因子；"candidate therapeutic target" 为作者**提议**[r1]。
- **"M1/M2"须回避**: 作者引 Nahrendorf & Swirski 2016 承认 M1/M2 二元已被网络模型取代；本页因此不使用 M1/M2 命名，即使引文中出现 "M2→M1"[r1]。
- **补体 GO 的层**: `complement activation` / `membrane attack complex` 是 **131 基因集的 GO 富集条目**，没有 C3/C4 蛋白沉积或 MAC 原位证据；不能读作本模块正在执行补体介导杀伤[r1]。
- **队列限制**: n = 3 例良性散发性 VS、无本研究内正常前庭神经 scRNA 对照；"恶性/预后"类比全部引用[p<0.05 的 CellPhoneDB 边与本模块无直接连接][r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000235`（见 [[macrophage]]）；本页为前庭神经鞘瘤组织特异的 `cell_state`（枢纽模块），经 `parent: macrophage` 挂接。
- 姊妹枢纽页：[[vs_mhc2_hla_dpb1_antigen_presentation_hub]]（HLA-DPB1）。
- 相关特征页：[[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]]（131 DEG 模块、T 细胞低分、三枢纽基因 HLA-DPB1 / VSIG4 / TGFBR1）、[[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]]。
- 相关 MdM 状态：[[vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]]、[[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]。
- **证据等级**: 单篇、n = 3；枢纽基因来自共表达网络；IHC 为半定量目视验证（Abcam EPR22576-70）；无功能实验。