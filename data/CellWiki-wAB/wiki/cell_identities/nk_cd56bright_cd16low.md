---
id: nk_cd56bright_cd16low
type: cell_identity
granularity: cell_type
title: CD56bright CD16lo Immunoregulatory NK Cell Compartment
aliases:
- CD56bright CD16-
- CD56bright CD16lo NK
- c1-GZMH
- c2-IL-7R-RGS1lo
- c3-CCL3
- c4-IL-7R
- c5-CREM
- NCAM1hi FCGR3Alo NK
- nk_cd16low_gzmk
- CD56bright CD16lo GZMK+ Classical NK Cell (NK_CD16low_GZMK)
- CD56bright NK
- GZMK+ classical NK
- cytokine-producing NK
- immature NK
cl_id: CL:0000623
parent: nk_cell
confused_with:
- nk_cd56dim_cd16hi_cytotoxic
- nk_cd56bright_cd16hi_transitional
- nk_crem_xcl1_cdc1_recruiter
- ilc1
- nk_fgfbp2_cd16hi_cytotoxic
- cd8_t_cell
- cd4_t_cell
core_signature:
  rna:
    pos:
    - NCAM1
    - GZMK
    - KIT
    - IL7R
    - XCL1
    - KLRC1
    - GZMA
    - KLRD1
    - NKG7
    - GNLY
    lo:
    - FCGR3A
    - PRF1
    - FGFBP2
    - GZMB
    neg:
    - CD3D
    - CD3E
    - TRAC
    - PDCD1
  protein:
    pos:
    - CD56
    lo:
    - CD16
    neg:
    - CD3
---

# CD56bright CD16lo Immunoregulatory NK Cell Compartment

> 细胞因子/免疫调节主导的 NK 隔室：`NCAM1(CD56)hi FCGR3A(CD16)lo`、`-CD3`，以 `GZMK`、`KIT`、`IL7R` 与高水平 `KLRC1(NKG2A)` 为特征，细胞毒效应分子（`PRF1`/`GZMB`）相对低。

## Contexts

### Homo sapiens · Pan-cancer (multi-tissue, Tang 2023 atlas)
- **RNA** (`10x 5' scRNA-seq`, 160,011 NK cells / 716 patients / 24 cancer types): +NCAM1[r1], lo:FCGR3A[r1], +GZMK[r1], +KIT[r1], +IL7R[r1], +KLRC1[r1], -CD3D[r1], -CD3G[r1], -CD3E[r1], -TRAC[r1]
- **Compartment-exclusive**: `GZMK` 仅在本隔室可检出；`GZMA`/`GZMB`/`GZMH`/`PRF1` 反而由 CD56dim CD16hi 隔室主导[r1]。
- **受体谱**: `KLRC1`（NKG2A）水平高于 CD56dim CD16hi 隔室，与抑制性受体偏向一致[r1]。

### Homo sapiens · Tumor / Adjacent non-tumor / Blood (pan-cancer)
- **RNA** (`scRNA`): *inherits Pan-cancer (multi-tissue, Tang 2023 atlas)*
- **前体状态富集分工**：`KIT`hi `IL7R`hi NK 前体由两个亚群承担——`c4-IL-7R` 富集于**肿瘤**，`c2-IL-7R-RGS1lo` 富集于**血液**[r1]。
- **IL-18 自分泌环**：`c2-IL-7R-RGS1lo` 与 `c4-IL-7R` 共表达 `IL18` 与 `IL18R1`，提示潜在自分泌 IL-18 回路[r1]。
- **cDC1 招募**：`XCL1`/`XCL2` 见于 `c2`/`c4`，指向 cDC1 趋化[r1]。
- **肿瘤 vs 癌旁功能衰减**：`c3-CCL3` 在肿瘤中 `CCL3`/`CCL4` 细胞因子输出下降；`c5-CREM` 在多数癌种中 `XCL1`/`XCL2` 下降，提示肿瘤内 cDC1 招募能力衰减[r1]。详见 [[nk_crem_xcl1_cdc1_recruiter]] 与 [[lamp3_dc_il15_nectin2_nk_support_axis]]。
- **癌种偏好**：CD56bright CD16lo 富集的癌种包括鼻咽癌与基底细胞癌[r1]。

### Homo sapiens · Tissue-infiltrating vs circulating (media axis)
- **RNA** (`scRNA`): +RGS1（组织内 NK 特异；血液中近不可检出）[r1]；`RGS1` 与迁移信号 `KLF2`/`SELL` 负相关[r1]。详见 [[rgs1_tissue_infiltrating_nk_marker]]。

<!-- merged from nk_cd16low_gzmk -->
### Homo sapiens · Lung (NSCLC / neoadjuvant anti-PD-1 + chemotherapy)
- **RNA** (`10x 5' scRNA + paired scTCR-seq`, 234 patients, 1,254,749 CD45⁺ immune cells, 51 subtypes): +NCAM1[r2], +GZMK[r2], +GZMA[r2], +KLRD1[r2], +NKG7[r2], +GNLY[r2], lo:FCGR3A[r2], lo:FGFBP2[r2], lo:PRF1[r2], lo:GZMB[r2], -CD3D[r2], -CD3E[r2], -TRAC[r2], -PDCD1[r2]
- **Cluster label**: `NK_CD16low_GZMK`[r2]
- **Subtype anchor**: one of the two NK subtypes of the **[[time_subtype_classification_nmf5|TIME-NK]]** archetype (n=29, MPR **75.9%**, best RFS)[r2]
- **Paired NK partner**: the cognate `CD16hi FGFBP2+` cytotoxic state is [[nk_fgfbp2_cd16hi_cytotoxic]] (`FCGR3A-hi PRF1-hi GZMB-hi`)[r2]
- **`GZMK` is the discriminator**: the NK compartment splits on `GZMK` vs `FGFBP2` — `GZMK+` (this page) is the less cytolytic, `CD16lo` pole; the `FGFBP2+/PRF1hi/GZMBhi` pole is the mature cytotoxic state[r2]
- **No exhaustion program**: NK-lineage cells are `PDCD1-` throughout and do not enter the `CXCL13` CD8⁺ exhaustion continuum ([[cd8_t_exhausted_layn]], [[cd8_t_precursor_exhausted_texp]])[r2]
- **Subtype composition role**: NK-subtype frequencies are the input features of the patient-level NMF rank=5 classification (222 patients with ≥500 immune cells); TIME-NK patients are the NK/CCR8⁻Treg-low archetype with the **best RFS** and 75.9% MPR ([[time_subtype_classification_nmf5]])[r2]
- **Cohort**: [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]] — prospective real-world neoadjuvant anti-PD-1 + platinum chemotherapy, resection 4–12 weeks post-dose; all samples post-treatment[r2]

### Homo sapiens · Multi-tissue Reference (normal)
- **Protein** (`FACS / IHC`): +CD56 (bright) +CD16 (low/negative), -CD3 — the classical `CD56bright CD16-` NK pole of the [[nk_cell]] lineage, conventionally the cytokine-producing (IFN-γ/immunoregulatory) arm[r3]

## Distinguishing

- **vs [[nk_cd56dim_cd16hi_cytotoxic]]**: 本隔室 `NCAM1`hi 但 `FCGR3A`lo 且 `GZMK+`，细胞毒 `PRF1`/`GZMB`/`GZMA`/`GZMH` 低；后者 `FCGR3A`hi 并表达 KIR 家族与 `B3GAT1`(CD57)[r1]。
- **vs [[nk_cd56bright_cd16hi_transitional]]**: 过渡态同样 `NCAM1`hi 但已获得 `FCGR3A`(CD16)hi，且激活/抑制性受体评分在所有亚群中最低[r1]。
- **vs [[nk_crem_xcl1_cdc1_recruiter]]**: `c5-CREM` 是本隔室内的 `CREM+`、`XCL1`/`XCL2`hi 亚群，在 UCEC/BCC/ESCA 中高度富集，属本文细分状态页[r1]。
- **vs [[ilc1]]**: 本隔室恒定为 `KLRF1`+ 且随全体 NK 一致表达；ILC 签名缺失是作者论证 NK 纯度的依据之一[r1]。

<!-- merged from nk_cd16low_gzmk -->
- **vs [[nk_fgfbp2_cd16hi_cytotoxic]]**: the paired cytotoxic NK state is `hi:FCGR3A`, `+FGFBP2`, `hi:PRF1/hi:GZMB` and `GZMK`-poor; this page is `lo:FCGR3A`, `FGFBP2`-low, `PRF1/GZMB`-low and `+GZMK` — the `GZMK`/`FGFBP2` polarity is the practical separator when `FCGR3A` dropout is a risk[r2, r3].
- **vs [[cd8_nk_like_fgfbp2_cytotoxic]]**: the NK-like CD8⁺ T cell is `+CD3D/+CD3E/+TRAC/+CD8A` with a productive TCR and is `FGFBP2`-high; this NK state is `-CD3E/-TRAC` and `GZMK`-dominant[r2].
- **vs naive / early NK**: `NCAM1`-high `FCGR3A`-low with retained `GZMK` is the immature/cytokine-leaning configuration; maturation moves cells to the `FGFBP2+ CD16hi` pole[r2, r3].
- **`GZMK+` alone is not an NK marker**: `GZMK` is shared with [[cd8_t_precursor_exhausted_texp]], [[cd8_t_ttr_like_blood_associated]] and other `GZMK+` CD8⁺ states — the NK call requires the absence of the CD3–TCR module, not `GZMK` positivity[r2].

## Annotation Pitfalls

- **`CD56` 本体为 `NCAM1`**：`NCAM1` 亦表达于神经/神经内分泌细胞，须联合 `-CD3D/-CD3G/-CD3E`（且非 `EPCAM`/`KRT18`/`KRT19` 上皮）才可判为 NK[r1]。
- **`GZMK` 隔室特异性是本图谱的分层判据**，但只适用于该图谱的 `10x 5' v3` 数据；跨平台套用时须先核对测序化学（5' vs 3'）对 `GZMK` 的检测差异[r1]。
- **单细胞门控丢弃偏置**：本文 NK 由计算门控（`CD3-` 且 `NCAM1+` 或 `KLRF1+`）定义，作者自陈该策略可能排除部分 NK，且跨组织/跨发育态的偏置未评估（见 [[computational_cell_gating_scrna]]）[r1]。
- **`FCGR3A` 低 ≠ 阴性**：本文以 `FCGR3A`lo 命名而非 CD16−，说明存在低水平本底；勿按 FACS 的 CD16− 严格门判定本隔室[r1]。
- **`KIT`/`IL7R` 前体 vs 组织驻留**：`RGS1` 高（组织内）与 `IL7R` 高（前体）可在同一亚群（`c4-IL-7R`）共存，说明「发育成熟度」与「迁移/驻留」是两条独立轴[r1]。

<!-- merged from nk_cd16low_gzmk -->
- **`GZMK` is a shared effector-memory gene**: a `GZMK+ GZMA+ KLRD1+` cell can be an NK cell or a CD8⁺ effector-memory cell; always resolve on `CD3D/CD3E/TRAC` and `CD8A` before assigning this page[r2].
- **`FCGR3A` dropout** in 10x 5′ libraries: `FCGR3A` is low-abundance, so a `CD16lo` label can reflect transcript dropout rather than a truly CD16-negative cell; the `NCAM1`/`FGFBP2` polarity and `GZMK` positivity should be used as the primary evidence (see [[scrna_tcr_10x_5p_paired]])[r2].
- **`NCAM1` (CD56) transcript vs protein**: CD56 is classically scored by FACS; mRNA-level `NCAM1` in droplet data is subject to dropout and does not fully recapitulate the `CD56bright`/`CD56dim` phenotype[r2, r3].
- **NK ↔ NK-like T doublets**: NK cells and [[cd8_nk_like_fgfbp2_cytotoxic]] share the entire cytotoxic module; heterotypic doublets must be removed by the study's Scrublet step before the NK subtypes are interpreted, and residual doublets inflate the apparent NK-like T fraction ([[scrna_tcr_10x_5p_paired]])[r2].
- **No protein-level validation of the NK split**: the FFPE IHC (CD8, PD-L1, CD20, CD68, CCR8, cytokeratin, α-SMA) and 6-colour mIF (CD21, DC-LAMP, FOXP3, CCR8) panels do **not** resolve CD56/CD16 — both NK subtypes remain transcript-level only[r2].
- **Post-treatment-only sampling**: no routine pre-treatment biopsy; subtype composition cannot be tied to a baseline state (see [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]])[r2].
- **Real-world subgroup skew**: from Feb 2023 only LUAD was sequenced, LUSC patients mainly contributed response-rate documentation — LUAD/LUSC composition comparisons for NK subtypes inherit this sampling bias[r2].
- **`PDCD1-` is uninformative for NK cells**: NK cells barely express `PDCD1` in any state, so `-PDCD1` should not be used as the discriminator against exhausted CD8⁺ states — use the CD3/TCR gate[r2].

## References

- [r1] Tang, F., Li, J., Qi, L., Liu, C., Wang, Y., Chen, Y., ... & Zhang, Z. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell, 186(19), 4235-4251. | year: 2023 | if: 45.5 | weight: 44
- [r2] Liu, Z., et al. (2025). A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer. Cell. 10.1016/j.cell.2025.03.018 | year: 2025 | if: 45.5 | weight: 45
- [r3] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r4] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 本页为**隔室级** cell_identity；本文 5 个亚群中已单建者：[[nk_crem_xcl1_cdc1_recruiter]]（c5-CREM）。`c1-GZMH`、`c2-IL-7R-RGS1lo`、`c3-CCL3`、`c4-IL-7R` 目前仅在本页以簇标签（收入 `aliases`）记述，待后续文献给出跨研究稳定命名后再决定是否升级为独立 `cell_state` 子页。
- 参考上下文：[[pan_cancer_nk_atlas_tang2023]]；批次整合方法见 [[bbknn_batch_integration]]。
- **作者自陈 caveat**：本文的「NK 前体」判定完全基于转录组（`KIT`/`IL7R` 高）而非谱系示踪，属于发育推断而非实验证明[r1]。

<!-- merged from nk_cd16low_gzmk -->
- Child state of [[nk_cell]]; the `CD56bright CD16lo GZMK+` pole that pairs with [[nk_fgfbp2_cd16hi_cytotoxic]] on the `FCGR3A`/`FGFBP2`/`GZMK` axis[r2].
- **Archetype partner**: together with [[nk_fgfbp2_cd16hi_cytotoxic]] it defines the [[time_subtype_classification_nmf5|TIME-NK]] patient archetype (MPR 75.9%, best RFS)[r2].
- **Not part of the exhaustion axis**: `PDCD1-` NK polarity sits outside the `CXCL13+` CD8⁺ exhaustion continuum ([[cd8_t_exhausted_layn]], [[cd8_t_precursor_exhausted_texp]]) — the two arms are described as independent fates in this atlas[r2].
- Canonical Cell Ontology anchor of the parent lineage: `CL:0000623`[r4]. Cohort frame: [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]].
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `nk_cd16low_gzmk` (`CD56bright CD16lo GZMK+ Classical NK Cell (NK_CD16low_GZMK)`) into `nk_cd56bright_cd16low` with lossless `[rN]` preservation.
