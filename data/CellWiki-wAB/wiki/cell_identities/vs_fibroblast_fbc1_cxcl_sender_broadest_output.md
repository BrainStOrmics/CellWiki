---
id: vs_fibroblast_fbc1_cxcl_sender_broadest_output
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Fibroblast FB-C1 — Principal Broadest CXCL Sender (GAS6+ ANO6PT+)
aliases:
- FB-C1
- FB C1
- VS fibroblast 1
- Fibroblast-C1
- CAF-like FB-C1
- Broadest CXCL sender fibroblast
cl_id: CL:0000057
parent: vs_fibroblast_sc_niche_stromal
confused_with:
- vs_fibroblast_fbc2_mif_complement_ccl21_pdgf_wnt
- vs_fibroblast_sc_niche_stromal
- pericyte
- vs_vascular_smooth_muscle
core_signature:
  rna:
    pos:
    - COL1A1
    - COL1A2
    - CXCL12
    - GAS6
    - ANO6
    neg:
    - PTPRC
    - PECAM1
    - SOX10
---

# Vestibular Schwannoma Fibroblast FB-C1 — Principal Broadest CXCL Sender (GAS6+ ANO6PT+)

> The **broadest-output** fibroblast state of sporadic vestibular schwannoma: a `COL1A1+ COL1A2+` CAF-like stromal cell whose CellPhoneDB weights are high toward **nearly every immune recipient** (CD8 T, CD8 naive, CD4 T, B, NK, mDC, classical and intermediate monocytes), making it the **principal CXCL sender** of the tumor and the carrier of the widest intercellular interaction network overall[r1].

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / fibroblast FB-C1)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, VS1–VS3, 22,309 QC-passed cells; see [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]): 成纤维细胞区室占全部细胞的 **5.53%**（两个亚群 FB-C1、FB-C2）；谱系门控沿用 `+COL1A1/+COL1A2`，`-PTPRC/-PECAM1/-SOX10`[r1]
- **Communication** (`CellPhoneDB`, default parameters, p < 0.05): 本群为**发送端**，对 CD8 T（[[cd8_t_cell]]）、CD8 naive、CD4 T、B、NK、mDC（[[vs_mdc_clec9a_txnip_areg_dendritic]]）、经典单核（[[vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high]]）与中间单核（[[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]]）的权重**普遍为 high**；配体–受体细节见 [[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]][r1]
- **Signaling-role matrix** (`Fig 4G`): 本群对 **GAS6** 与 **ANO6PT** 为 medium-high；对照 FB-C2 为 MIF/GALE/ANNEXIN/COMPLEMENT/CCL21/CCL20/PDGF/CHEMERIN/TREM2/CALCR/BMP3/WNT 高[r1]
- **Global graph**: **成纤维细胞–髓系**为加权最粗的全局通讯链接；成纤维细胞整体携带**最广泛的细胞间互作网络**；其他强链接 = 髓系–Schwann、髓系–内皮、成纤维细胞–Schwann[r1]
- **Per-tumor abundance** (`Fig 1C`): VS1 成纤维细胞 7%、VS2 **0%**、VS3 7% —— 即本群在 VS2 中基本未被捕获[r1]
- **Compartment coupling** (`Fig 1D` pairwise correlation): 成纤维细胞与 Schwann 细胞相关 0.9、与内皮 0.85；**髓系与所有其他区室负相关（−0.7 ~ −0.9）**[r1]

## Distinguishing

- **vs [[vs_fibroblast_fbc2_mif_complement_ccl21_pdgf_wnt]]**: 两个亚群同属 `COL1A1+ COL1A2+` 成纤维细胞区室。FB-C2 的高信号角色集中在 **MIF、COMPLEMENT、CCL21、CCL20、PDGF/PDGFRB、CHEMERIN(ADIPOQ)、TREM2、CALCR、BMP3、WNT**，且权重峰值朝向 CD8 T 与经典单核；本群的权重则**弥散覆盖几乎所有免疫受体端**，并以 **GAS6 / ANO6PT** 为标志性角色[r1]。
- **vs [[vs_fibroblast_sc_niche_stromal]]**: 该页为 Dong 2025（BD Rhapsody）VS 成纤维细胞，以 `DCN+ LUM+ CYP1B1+ OGN+ VIT+ OMD+ SCARA5+` 定义、为 CellChat 中心枢纽（FGF/PSAP/MDK/IGF/ANGPTL/CXCL）；本页为 Chu 2022（10x 3' v3）的 **FB-C1 亚群**，两队列的 marker 集与平台**不共享**，仅共有 `COL1A1/COL1A2` 纤维基质骨架，跨队列合并须保留各自定义。
- **vs [[pericyte]] / [[vs_vascular_smooth_muscle]]**: 周细胞/血管平滑肌以 `RGS5/ACTA2/MYH11` 收缩装置为主并紧贴微血管；本群为 ECM 型间质。注意 `ACTA2` 在活化成纤维细胞亦可检出，不可单独用作排除。
- **vs [[vs_fibroblast_sc_niche_stromal]] 的"CAF"措辞**: 本数据集仅命名为 "fibroblast/CAF-like" 区室，**未**报告 myCAF/iCAF 或 `FAP/MMP11` 亚态；因此本页不主张肌纤维母细胞身份[r1]。

## Annotation Pitfalls

- **"促恶性/促血管新生"是假设而非证明**: 作者明确承认这是**良性**肿瘤（散发性 VS），所有侵袭/转移/血管通透性对照均**引用而来**；抗 VEGF（bevacizumab）与血管通透性–生长相关的论述亦来自引文，非本数据[r1]。
- **CellPhoneDB 权重 ≠ 功能**: 权重为置换推断（p < 0.05），多为 low-to-medium；"broadest output" 是**网络度**层面的描述，不是分泌量或生物学效力。论文全部报告 L–R 边均以 **CD8 T 为 sender**，本群作为 sender 的 CXCL 方向同样为推断[r1]。
- **CXCL 配体身份需回原表**: 本页所据论文片段仅给出"成纤维细胞为主要 CXCL 发送者"及权重分布，**未逐条列出** FB-C1 侧的 CXCL 配体–受体配对名；引用具体分子前须核对原始 CellPhoneDB 表，不得据本库文本补全。
- **`ANO6PT` 命名**: `ANO6PT` 为论文 signaling-role matrix 中的通路/基因集标签（与 `ANO6` 相关的注释项），本页保留原文写法，`ANO6` 作为可检索的同义检索键（`aliases` 未列入该写法以避免过度解读）[r1]。
- **VS2 的 0% 成纤维细胞**: 单肿瘤层面存在**采样/解离缺口**，不可读作"VS2 无成纤维细胞"或"成纤维细胞与 Antoni 组分无关"；FB-C1/FB-C2 的权重矩阵未按肿瘤分层报告[r1]。
- **5.53% 的占比依赖 QC**: 上限为 `nFeature_RNA < 5,000`、`nCount_RNA < 20,000`、`mito% < 30%`，去除了线粒体与核糖体基因，并经 **scDblFinder** 去双细胞；这些步骤可能系统性削减基质细胞/双细胞读段（见 [[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]]）[r1]。
- **无正常神经对照**: 无本研究内的正常前庭神经 scRNA-seq；成纤维细胞池是否为肿瘤新生或正常神经外膜/神经束膜的扩增，未定[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000057`（见 [[fibroblast]]）；本页为前庭神经鞘瘤组织特异的 `cell_state`，经 `parent: vs_fibroblast_sc_niche_stromal` 挂接。
- 伙伴亚群：[[vs_fibroblast_fbc2_mif_complement_ccl21_pdgf_wnt]]。
- 相关特征页：[[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]]（FB-C1/FB-C2 → 免疫受体的 CXCL/CCL 矩阵与 ANXA1–FPR1 最强边）、[[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]]（成纤维细胞模块分 ≈ 0.05，属中间层）。
- **证据等级**: 单篇、n = 3、exploratory scRNA-seq + CellPhoneDB 推断；无空间原位、无功能扰动、无体外趋化实验。