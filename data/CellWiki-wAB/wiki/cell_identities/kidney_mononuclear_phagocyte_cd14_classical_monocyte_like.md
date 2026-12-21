---
id: kidney_mononuclear_phagocyte_cd14_classical_monocyte_like
type: cell_identity
granularity: cell_type
title: Kidney MNPa — CD14+ HLA-DR+ CD36+ CX3CR1+ Classical-Monocyte-Like Phagocyte (S100A8/A9, IL1B, LYZ; avid UPEC phagocytosis)
aliases: [MNPa, Kidney MNPa, MNP-a, kMNP-a, kidney CD14+ classical monocyte-like phagocyte, renal classical monocyte]
cl_id: CL:0000576
parent: monocyte
confused_with: [kidney_mononuclear_phagocyte_fcgr3a_nonclassical_monocyte_like, kidney_mononuclear_phagocyte_mnpd_cd163_m2_macrophage, kidney_cdc_thbd_xcr1_clec9a_cdc1_cd1c_cdc2, monocyte]
core_signature:
  rna:
    pos: [CD14, CX3CR1, S100A8, S100A9, IL1B, LYZ, HLA-DRA]
    neg: [CD1C, CLEC9A, FCGR3A]
  protein:
    pos: [CD14, HLA-DR, CD36, CX3CR1, CD11C]
---

# Kidney MNPa — Classical-Monocyte-Like Phagocyte

> 人肾单核吞噬细胞（mononuclear phagocyte, MNP）四簇之一：`CD14+ HLA-DR+ CD36+ CX3CR1+`，全簇 `ITGAX(CD11c)+ HLA-DRA+`；古典单核细胞样（classical-monocyte-like）转录程序，以 `S100A8`/`S100A9`/`IL1B`/`LYZ` 与**中性粒细胞脱颗粒/抗菌 GO**为特征，是人肾 MNP 中**对 FITC-UPEC 吞噬最强的簇**（对 MNPd 有统计学差异，p<0.05）[r1]。`CX3CR1+` 使其落在肾内 CX3CL1 定位轴的受体侧（见 [[kidney_cx3cl1_cx3cr1_phagocyte_positioning_axis]]）。

## Contexts

### Homo sapiens · Kidney (normal, adult)
- **RNA** (`10x Chromium 3′ scRNA-seq`, 14 成人肾，40,268 QC'd cells): +CD14[r1], +CX3CR1[r1], +S100A8[r1], +S100A9[r1], +IL1B[r1], +LYZ[r1], +HLA-DRA[r1], +ITGAX[r1]
- **GO / programme** (`DEG 富集`): **neutrophil degranulation** 与 **antibacterial / defense-response** GO 条目[r1]
- **Protein (surface phenotype, 抗体/流式面板)**: +CD14[r1], +HLA-DR[r1], +CD36[r1], +CX3CR1[r1], +CD11c[r1]（MNP 全簇共同 `ITGAX+ HLA-DRA+`）[r1]
- **Function** (`ex vivo FITC-UPEC phagocytosis assay`): **avid 吞噬**；显著高于 [[kidney_mononuclear_phagocyte_mnpd_cd163_m2_macrophage]]（p<0.05）[r1]
- **Spatial (pseudodepth)**: MNP 谱系整体向 medulla/pelvis 加深；MNPa 属**深部富集**侧（见 [[kidney_cortico_pelvic_pseudodepth_immune_zonation]]）[r1]
- **Niche (ligand–receptor)**: `CX3CR1` ← `CX3CL1`（配体来自连接小管 CNT 与肾盂上皮，蛋白在 pelvis 最高）；定位在**上行性 UPEC 入侵门户**（见 [[kidney_cx3cl1_cx3cr1_phagocyte_positioning_axis]]）[r1]

### Homo sapiens · Kidney (normal, adult) — 正交蛋白层面
- **Mass cytometry** (`flushed kidney`, n=3): 用于**排除血管内污染**后复现 scRNA-seq 的 MNP 分簇，确认 CD14/CX3CR1 的蛋白级门控（方法见 [[pseudodepth_spatial_inference_kidney_biopsy]]）[r1]

## Distinguishing

- **vs [[kidney_mononuclear_phagocyte_fcgr3a_nonclassical_monocyte_like]] (MNPb)**: 两者同为 `CX3CR1+`，但 MNPb 以 **`FCGR3A`(CD16)+ 且 `CD14` 缺如**为门控；MNPa 为 `CD14+ FCGR3A-lo/-`[r1]。
- **vs [[kidney_mononuclear_phagocyte_mnpd_cd163_m2_macrophage]] (MNPd)**: MNPd 为 `C1QC+ MRC1(CD206)+ MAF+ RUNX1hi` 的 M2 偏向巨噬细胞、**`CX3CR1` 低/缺如**且 UPEC 吞噬弱；MNPa 为 `S100A8/A9+ IL1B+ LYZ+`、`CX3CR1+`、吞噬强[r1]。**切勿**用「CD14+ HLA-DR+」这一对泛 MNP 门控区分二者（MNPa 与 MNPd 共享该门控）[r1]。
- **vs [[kidney_cdc_thbd_xcr1_clec9a_cdc1_cd1c_cdc2]] (MNPc, cDC)**: MNPc 为 **`CD14−` + HLA-DRhi**（MHC-II 全 MNP 最高），并带 `THBD(CD141)/XCR1/CLEC9A`（cDC1 样）或 `CD1C`（cDC2 样）；MNPa 为 `CD14+` 且无这些 cDC 门控[r1]。
- **vs [[monocyte]]（泛谱系页）**: MNPa 是肾内古典单核样**组织簇**，不是循环单核的同义词；本页的分簇依据是肾内 `ITGAX+ HLA-DRA+` 背景下的四簇比较[r1]。

## Annotation Pitfalls

- **「monocyte-like」而非「monocyte」**：作者用 `monocyte-like` 表述（古典/非古典**样**），因为 scRNA-seq 无法区分「新近浸润的循环单核」与「已获组织程序的分化态」；不得据此页断言本簇全部为循环来源细胞[r1]。
- **`S100A8`/`S100A9` 的 ambient 风险**：`S100A8/A9` 在多种髓系簇中可跨簇上调且易受环境 RNA 影响（本库已在 [[neutrophil]] 语境登记同类 caveat）。本页的 `S100A8/A9` 是**簇级 DEG 事实**，不宜单独用作 MNPa 的判据；优先用 `CD14+ FCGR3A− CX3CR1+` 组合门控 +（若可得）蛋白层 CD36/CD16[r1]。
- **`CX3CR1` 非 MNPa 独有**：`CX3CR1` 同时见于 MNPb 与 cDC，故 `CX3CR1+` 只能**定位**（把细胞拉到 CX3CL1 侧）而不能**定型**；定型必须 `CD14`/`FCGR3A` 二选一[r1]。
- **`CD36+` 是表面表型不是唯一门控**：CD36 亦见于内皮、足细胞与巨噬细胞谱系；本页的 CD36 仅作 MNPa 表面 panel 的一员[r1]。
- **GO 条目 ≠ 通路活性**：neutrophil-degranulation/antibacterial GO 由簇级 DEG 富集得出（相关性），不是功能测量；功能层证据只有 FITC-UPEC 吞噬实验（p<0.05，对 MNPd 比较）[r1]。
- **pseudodepth 是抽样推断**：位置读法来自取样深度代理，不是物理坐标（见 [[kidney_cortico_pelvic_pseudodepth_immune_zonation]]）；不同供体的比例不可直接合并比较[r1]。

## References

- [r1] Stewart, B. J., Ferdinand, J. R., Young, M. D., Mitchell, T. J., Loudon, K. W., Riding, A. M., ... & Clatworthy, M. R. (2019). Spatiotemporal immune zonation of the human kidney. Science, 365(6460), 1461-1466. 10.1126/science.aat5031 | year: 2019 | if: 44.7 | weight: 41.2

## Notes

- **主图谱 context**: [[stewart2019_human_kidney_immune_zonation]]（成人 14 肾 / 40,268 QC'd 细胞；胎儿 6 肾 / 27,203 细胞）。
- **CL 锚定说明**：`cl_id: CL:0000576` 借用 pan-monocyte 的 CL 术语，**不表示**本簇已被 Cell Ontology 收录为肾脏特异类型；`granularity` 记为 `cell_type`、`parent: monocyte`（谱系借用）[r1]。
- **功能-定位配对**：本簇是「抗菌哨兵」模型的吞噬臂——CX3CL1 把 `CX3CR1+` 的 MNPa 拉到肾盂门户，再由其做 UPEC 吞噬；中性粒细胞臂见 [[kidney_cxcl8_cxcr1_2_pelvic_neutrophil_recruitment_axis]]，上皮臂见 [[kidney_pelvic_epithelium_antimicrobial_sentinel]]。
- **未做的验证**：无谱系追踪、无体内趋化/阻断实验；`CX3CR1` 归位是配体–受体表达 + CX3CL1 reporter 小鼠的蛋白定位推断[r1]。