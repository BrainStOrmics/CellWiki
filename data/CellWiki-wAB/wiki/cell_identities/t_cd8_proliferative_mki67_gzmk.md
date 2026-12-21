---
id: t_cd8_proliferative_mki67_gzmk
type: cell_identity
granularity: cell_state
title: MKI67+ GZMK+ Proliferative CD8+ T Cell
aliases:
- T_CD8_c10-MKI67-GZMK
- Proliferative CD8 T cell (GZMK+)
- MKI67+ CD8 T cell
- cd8_t_mki67_proliferative_gzmk_hcc
- CD8-c1-MKI67 Proliferative Tumor-Enriched T Cell (GZMK+ GZMA+ IFNG+ TNF+)
- CD8-c1-MKI67
- proliferative CD8 T cell (HCC)
- cycling CD8 T cell
- MKI67+ CD8 T
cl_id: CL:0000625
parent: cd8_t_cell
confused_with:
- cd8_t_cell
- t_cd8_tnf_ifng
- t_cd8_naive_lef1
- cd8_exhausted_t_cell
- nk_cell
core_signature:
  rna:
    pos:
    - MKI67
    - STMN1
    - HMGB2
    - GZMK
    - CD8A
    - GZMA
    - IFNG
    - TNF
    neg:
    - LEF1
    - CD4
---

# MKI67+ GZMK+ Proliferative CD8+ T Cell

> 增殖态效应记忆样 CD8 亚群（`MKI67^hi STMN1^hi HMGB2^hi GZMK^hi`）；重症患者（尤其恢复期）中增多，但在进展期–重症的簇组成表中被列为减少。

## Contexts

### Homo sapiens · PBMC (COVID-19 / severe convalescence)
- **RNA** (`10x 5' scRNA`): +MKI67[r1], +STMN1[r1], +HMGB2[r1], +GZMK[r1]；簇标签 `T_CD8_c10-MKI67-GZMK`[r1]
- **Frequency**: 重症患者中增多，**恢复期（convalescence）最为显著**；但同论文的 progression-severe 组成表将本簇列入「减少簇」一栏（见 Annotation Pitfalls 与 contradictions.md）[r1]
- **Proliferative context**: 同论文另有两个增殖 CD8 簇 `T_CD8_c11-MKI67-FOS`、`T_CD8_c12-MKI67-TYROBP` 亦在重症升高——三个增殖簇合计构成重症期的增殖性 T 细胞反应[r1]
- **Not hyper-inflammatory**: 本簇未进入双阳性或 cytokine-score-only 名单（口径见 [[covid_cytokine_storm_scores]]）[r1]

<!-- merged from cd8_t_mki67_proliferative_gzmk_hcc -->
### Homo sapiens · Liver (HCC / proliferative CD8-c1-MKI67)  <!-- Primary: HCC; Substate: tumor-enriched proliferative -->
- **RNA** (`10x 3' scRNA + SMART-seq2`, Harmony-integrated): +CD8A[r2], +MKI67[r2], +GZMK[r2], +GZMA[r2], +IFNG[r2], +TNF[r2], -CD4[r2]
- **Tissue preference** (`Ro/e`, tumor-enriched): 肿瘤富集；**腹水积聚 p<0.001, OR=4.63**[r2]
- **TCR** (`TraCeR`, 10x): 与肿瘤内 T 细胞**共享 TCR clonotype** → 支持其由肿瘤内克隆扩增而来的读法[r2]
- **Trajectory** (`RNA velocity`, velocyto/scVelo): **增殖 → 耗竭（proliferative → Tex）** 的方向性流向（见 [[cd8_exhausted_t_cell]]）[r2]
- **Cell–cell interaction** (`L–R inference`): 表达 **65 个受体基因**，是受体端重要群体之一；被 **LAMP3+ DC** 经 `CD86`/`ICOSLG`/`IL-15` 轴接合（见 [[lamp3_dc_pd1_tim3_immune_hub_hcc]]）[r2]
- **Platform caveat**: `MKI67` 在 [[scrna_10x_3p]] 与 SMART-seq2 均可得；跨平台整合后 10x 侧 CD4/CD8 混合簇方被拆分（见 [[harmony_sc_sn_integration_cd45_hcc_zhang2019]]）[r2]

## Distinguishing

- **vs [[cd8_t_cell]]（基线）**: 保留 `CD8A/CD3D`，叠加细胞周期模块 `+MKI67/+STMN1/+HMGB2` 与 `+GZMK`[r1]。
- **vs [[t_cd8_tnf_ifng]]**: 后者以 `TNF/CCL4/IFNG` 定义且 `MKI67-`；本簇不以炎性细胞因子为特征[r1]。
- **vs [[t_cd8_naive_lef1]]**: naive 簇 `+LEF1/+TCF7/+SELL` 且 `-MKI67/-GZMK`[r1]。
- **`GZMK` 而非 `GZMB`**: 本簇为 `GZMK+` 效应记忆样，与终末效应 `GZMB+`/TEMRA 表型不同。

<!-- merged from cd8_t_mki67_proliferative_gzmk_hcc -->
- **vs [[cd8_exhausted_t_cell]]**: Tex（本文 `CD8-c7-PDCD1`）为 `+PDCD1` 且**非增殖**；本状态以 `+MKI67` + 完整效应细胞因子（`+IFNG`, `+TNF`）为特征，`PDCD1` 相对低；velocity 上本状态**位于 Tex 上游**[r2]。
- **vs [[cd8_t_cell]]**: 本状态是 CD8 谱系内的**状态位置**（细胞周期激活），不可作为独立谱系；判别须以 `+MKI67`（+ `+CD8A`、`+CD3` 谱系）而非单凭 `GZMK`/`GZMA`[r2]。
- **vs [[nk_cell]]**: 保留 `+CD8A`/`+CD3D`/`+TRAC`（T 谱系），且 `GZMA`/`IFNG` 共表达不改变谱系归属；NK 侧（`FCGR3A+ CX3CR1+ TBX21-hi` cNK / `CXCR6+ EOMES-hi` lrNK）不以 `MKI67` 定义[r2]。
- **cycle ≠ 身份**: `MKI67` 是**状态变量**（cell-cycle phase），不可用于谱系判定；**禁止**以 `MKI67+` 单基因建立「增殖型 T 细胞亚型」[r2]。

## Annotation Pitfalls

- **周期基因驱动的聚类**: `MKI67/STMN1/HMGB2` 等周期模块会主导聚类，使本簇成为「状态簇」而非独立谱系；注释时应视为 CD8 的增殖**状态**（granularity = cell_state）[r1]。
- **方向冲突（同论文两套口径）**: 「重症（尤其恢复期）增多」与「progression-severe 减少」并存，源于簇比例 ANOVA 与组别富集表的差异；**两说保留**（见 contradictions.md）。
- **周期细胞占比低**: 增殖簇细胞数少，亚组统计功效有限，恢复期样本量较小[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Zhang, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. | year: 2021 | if: 45.5 | weight: 43
- [r2] Zhang, Q., He, Y., Luo, N., Patel, S. J., Han, Y., Gao, R., ... & Zhang, Z. (2019). Landscape and Dynamics of Single Immune Cells in Hepatocellular Carcinoma. Cell, 179(4), 829-845.e20. 10.1016/j.cell.2019.10.003 | year: 2019 | if: 45.5 | weight: 42

## Notes

- 谱系共性门控见 [[cd8_t_cell]]；CD4 侧的对应增殖簇为 `T_CD4_c13-MKI67-CCL5^low` / `T_CD4_c14-MKI67-CCL5^high`。
- 本页仅记录该簇在 COVID-19 队列中的比例与标记行为，不涉及克隆扩增动力学（TCR 克隆仅有 >5 细胞的 STARTRAC 结果）。

<!-- merged from cd8_t_mki67_proliferative_gzmk_hcc -->
- **状态粒度**: 本页按 `cell_state` 记账；`parent: cd8_t_cell`。原文聚类标签 `CD8-c1-MKI67` 已收入 aliases。
- **腹水积聚的解读**: OR=4.63（p<0.001）为**组织偏好的统计读数**，须与 TCR clonotype 共享（肿瘤内来源）合读 —— 支持「肿瘤克隆扩增后进入腹水」，而非「腹水原位增殖」；腹水淋巴细胞整体亦以 **blood-like** 为主（见 [[ascites_lymphocyte_blood_myeloid_tumor_origin_asymmetry]]），故「积聚」的迁移路径未被直接追踪[r2]。
- **velocity 的方向性限制**: RNA velocity 给的是**转录相似度方向**，非谱系追踪；proliferative → Tex 的流向与 mitochondrial-mutation lineage tracing 互补但不等价[r2]。
- **与 DC 的交互**: LAMP3+ DC 为本文肿瘤内**最主要的配体发送者**（114 个配体基因），经 `CD86–CD28/CTLA4`、`ICOSLG–CD28/ICOS`、`IL-15–IL-2RB/IL-2RG` 同时接合本状态、Tex 与 Treg[r2]。
- **跨平台**: 10x 侧与 SMART-seq2 侧的 cluster 号不完全等价（本文 37 个整合簇）；引用簇号时应写明平台。
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `cd8_t_mki67_proliferative_gzmk_hcc` (`CD8-c1-MKI67 Proliferative Tumor-Enriched T Cell (GZMK+ GZMA+ IFNG+ TNF+)`) into `t_cd8_proliferative_mki67_gzmk` with lossless `[rN]` preservation.
