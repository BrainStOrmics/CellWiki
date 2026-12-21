---
id: cd8_t_cell
type: cell_identity
granularity: cell_type
title: CD8+ Alpha-Beta T Cell
aliases:
- CD8 T cell
- Cytotoxic T cell
- CD8+ T lymphocyte
- CTL
- vs_cd8_t_gzmk_dominant_immune_lineage
- Vestibular Schwannoma CD8+ T Cell — GZMK+ Dominant Immune Lineage (largest lymphocyte population across all 3 tumors; 12.8–16.2% of total cells)
- VS CD8 T
- CD8 T (VS)
- GZMK+ CD8 T
- GZMK+ T cell
- VS lymphocyte CD8
- CD8 T cell vestibular schwannoma
cl_id: CL:0000625
parent: t_cell
confused_with:
- cd4_t_cell
- nk_cell
- vs_nk_gnly_cytotoxic
- vs_cd4_t_isg15_ifi6_interferon_stimulated
- vs_mdc_clec9a_txnip_areg_dendritic
core_signature:
  rna:
    pos:
    - CD8A
    - CD8B
    - CD3E
    - CD3D
    - GZMK
    neg:
    - CD4
    - MS4A1
    - GNLY
    - IL7R
  protein:
    pos:
    - CD8A
    - CD3
    neg:
    - CD4
  chromatin:
    motifs:
    - EOMES
    - TBX21
---

# CD8+ Alpha-Beta T Cell

> MHC class I-restricted cytotoxic T cell lineage spanning naive, memory, tissue-resident, effector/Temra, and exhausted states.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +CD8A[r1], +CD8B[r1], +CD3E[r1], +CD3D[r1], -CD4[r1], -MS4A1[r1]
- **Protein** (`CITE-seq/mIHC`): +CD8A[r2], +CD3[r2], -CD4[r2]
- **Chromatin** (`scATAC`): motif:EOMES[r1], motif:TBX21[r1]

<!-- merged from vs_cd8_t_gzmk_dominant_immune_lineage -->
### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / CD8 T, GZMK+)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, VS1–VS3, 22,309 QC-passed cells; see [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]): +GZMK[r4], +CD8A/+CD8B/+CD3D/+CD3E（谱系门控见 [[cd8_t_cell]]）[r4]
- **Compartment** (`lymphocyte/T-NK resolution`, supplementary-level): T/NK 合计约 **12.8–16.2%**；四个 T/NK 亚群为 **CD4 T = ISG15/IFI6（干扰素刺激样）**、**CD8 T = GZMK**、**NK = GNLY**、**CD8 naive = IL7R**；B = `CD79A+`，约 **1%**（最小亚群）[r4]
- **Per-tumor fraction**: 本群在 **VS1 与 VS3 约占 T 细胞的 ~17%**、**VS2 约 13%**，三例中均为最大淋巴细胞群体[r4]
- **Per-tumor composition** (`Fig 1C`, T 细胞占全部细胞): VS1 17%、VS2 13%、VS3 17%[r4]
- **Ligand–receptor** (`CellPhoneDB`, default parameters, p < 0.05; **CD8 T 作为 sender**):
  - `ANXA1–FPR1`：**最强检出信号**，→ 经典单核（**p < 0.01**），亦 high 至中间单核与 FB-C2
  - `CCL5–CCR1`：high → 经典单核、中间单核、FB-C1
  - `CCL2–CCR2`：→ 经典单核
  - `MIF–(CD74+CXCR4)`：high → 经典/中间单核与 FB-C2；`MIF–(CD74+CD44)` medium-high
  - `IFNG–(IFNGR1+IFNGR2)`：medium → 单核/mDC；FB-C1/FB-C2 low
  - `TNFSF14–TNFRSF14` / `TNFSF14–LTBR`：**p < 0.01**，weight 极小，跨单核/mDC/FB-C1/FB-C2 广谱
  - `GZMA–F2R` 与 `GZMA–PARD3`：→ FB-C2（medium）
  - `GRN–SORT1`：→ 中间单核（minimal）；`IL16–CD4`：→ 单核 low、→ FB-C1 minimal[r4]
- **Recipient-side companions**: 主要受体端为 [[vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high]]、[[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]]、[[vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]]（ANXA1-FPR1 / CCL5-CCR1 / MIF 均 high）、[[vs_mdc_clec9a_txnip_areg_dendritic]]、[[vs_fibroblast_fbc1_cxcl_sender_broadest_output]]、[[vs_fibroblast_fbc2_mif_complement_ccl21_pdgf_wnt]]；矩阵见 [[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]]
- **Module score** (`AddModuleScore of the 131 cross-dataset DEGs`): 在 **T 细胞中近乎为零/负值**（B 亦为负），是全文最稳健的复现结论之一（另一打分下 T = 0.0）；见 [[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]][r4]
- **Global context**: 髓系占 55.10%、与其余区室负相关（−0.7 ~ −0.9）；T/B 的 GO 为 SRP 依赖的共翻译蛋白靶向膜/内质网（在 B 中最高 ~0.4–0.5）[r4]

## Distinguishing

- vs [[cd4_t_cell]]: `+CD8A/+CD8B` and `-CD4`[r1,r2].
- vs [[nk_cell]]: retains `+CD3D/+CD3E/+TRAC` and `+CD8B` (note some NK cells express `CD8A` homodimers without `CD3E`/`CD8B`)[r2].

<!-- merged from vs_cd8_t_gzmk_dominant_immune_lineage -->
- **vs [[vs_cd4_t_isg15_ifi6_interferon_stimulated]]**: CD4 T 群为 **ISG15/IFI6** 干扰素刺激样程序；本群为 `GZMK+` 细胞毒程序；两者以 `CD8A/CD8B` 与 `CD4` 极性相分（10x 3' 中 `CD4` dropout 高，宜用 `-CD8A/-CD8B` + `IL7R/CD40LG` 侧证）[r4]。
- **vs [[vs_nk_gnly_cytotoxic]]**: NK 群为 `GNLY+` 且缺 `CD3D/CD3E`；本群保留 T 谱系门控（`+CD3D/+CD3E`）[r4]。
- **vs CD8 naive（`IL7R+`）**: 本数据集将 naive 与 `GZMK+` CD8 分列两个亚群；本群 `IL7R` 低/阴性侧，naive 侧以 `IL7R` 定义[r4]。
- **vs [[cd8_t_cell]] (generic)**: 保留 `+CD3D/+CD3E/+CD8A/+CD8B` 与 `-CD4/-MS4A1`；本页的限定是**肿瘤内 `GZMK+` 状态** + **占 T/NK 主导比例**。注意本数据集**未**报告耗竭标志（`PDCD1/HAVCR2/TOX/LAYN`）或 `GZMB/PRF1` 的簇级定量，故不能把本群称为"耗竭 CD8"或"终末效应 CD8"[r4]。

## Annotation Pitfalls

- **T/NK 分辨率仅到补充材料层**: CD4 T / CD8 T / NK / CD8 naive 四个亚群均为 supplementary 级结果；聚类编号、marker 定量与亚群比例未在正文详细报告，跨队列比对须保留各自 marker 集[r4]。
- **`GZMK` 不是肿瘤特异性**: `GZMK+` CD8 T 常见于慢性炎症/自身免疫与多种肿瘤微环境；单凭 `GZMK` 不能判为肿瘤反应性 T 细胞；本数据集**无 TCR 测序、无抗原特异性证据**[r4]。
- **占比口径混用**: "12.8–16.2%" 是 **T/NK 合计占全部细胞**的范围；而 "~17% VS1/VS3、~13% VS2" 是**占 T 细胞的比例**。两者分母不同，引用时必须写清，不可互换[r4]。
- **CellPhoneDB 边为推断**: 全部为置换检验（p < 0.05）推断，多数 weight 为 low-to-medium；`ANXA1–FPR1` 为最强边（p < 0.01）但**未做阻断/共培养验证**；论文对其"恶性"与"COVID-19 细胞因子风暴"的类比属**引用**，非本数据所示[r4]。
- **ANXA1–FPR1 向炎症的解读需节制**: 该边在良性肿瘤中的意义（免疫抑制 or 趋化招募）在本研究中**未被区分**；不得据此断言 CD8 T 在此处起免疫抑制或抗肿瘤作用[r4]。
- **`GZMA–F2R/PARD3` 的靶细胞受限**: 仅对 FB-C2 为中权重，且无裂解底物证据[r4]。
- **131-DEG 模块分的"T 细胞低"不等于"T 细胞不参与"**: 该模块由补体/MHC-II/有丝分裂等髓系与 Schwann 富集基因构成，其 T 侧低分是**基因集组成的必然**而非功能阴性结论[r4]。
- **队列限制**: n = 3 例散发性（NF2 无关）VS，良性，术前无放化疗；**无本研究内正常前庭神经对照**——"浸润/炎症"框架描述的是一个**炎症性良性 TME**，非癌性微环境[r4]。
- **细胞数口径不一致**: 原文出现 22,309 / 9,877 / 224,309 三种写法，本库统一采用 **22,309**（见 contradictions.md）[r4]。
- **批次与整合**: 整合后未见解离驱动的聚类（"no sample-driven clustering"），三例细胞组成相近；但 T 细胞的亚群比例（VS2 ~13% vs 17%）差异是否反映真实生物学仍未定[r4]。

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000625`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: cd8_t_cell`.

<!-- merged from vs_cd8_t_gzmk_dominant_immune_lineage -->
- Canonical Cell Ontology anchor for the parental lineage: `CL:0000625`（见 [[cd8_t_cell]]）；本页为前庭神经鞘瘤组织特异的 `cell_state`，经 `parent: cd8_t_cell` 挂接。
- 同队列淋巴细胞伙伴页（本批未单建）：[[vs_nk_gnly_cytotoxic]]、[[vs_cd4_t_isg15_ifi6_interferon_stimulated]]、CD8 naive (`IL7R+`) 与 B (`CD79A+`)；描述保留于队列页 [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]。
- 相关特征页：[[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]]、[[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]]。
- **证据等级**: 单篇、n = 3、exploratory scRNA-seq + CellPhoneDB 推断；无 TCR 测序、无空间原位、无功能实验。
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `vs_cd8_t_gzmk_dominant_immune_lineage` (`Vestibular Schwannoma CD8+ T Cell — GZMK+ Dominant Immune Lineage (largest lymphocyte population across all 3 tumors; 12.8–16.2% of total cells)`) into `cd8_t_cell` with lossless `[rN]` preservation.
