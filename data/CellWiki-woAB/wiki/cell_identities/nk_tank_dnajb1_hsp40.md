---
id: nk_tank_dnajb1_hsp40
type: cell_identity
granularity: cell_state
title: Tumor-Associated NK (TaNK) Cell — CD56dim CD16hi c6-DNAJB1
aliases: [TaNK, tumor-associated NK, c6-DNAJB1, DNAJB1+ NK, HSP40+ NK, stress-high NK]
cl_id: CL:0000623
parent: nk_cd56dim_cd16hi_cytotoxic
confused_with: [nk_nr4a3_adjacent_cytotoxic, nk_nfkbia_inflammatory, cd8_exhausted_t]
core_signature:
  rna:
    pos: [DNAJB1, HSPA1A, NR4A1, KIR2DL1, KIR3DL1, RGS1]
    lo: [GZMB, PRF1]
    neg: [CD3D, CD3E, TRAC, PDCD1, CTLA4]
  protein:
    pos: [CD56, CD16, HSP40, CD158a, CD158e]
    lo: [granzyme B, perforin]
---

# Tumor-Associated NK (TaNK) Cell — CD56dim CD16hi c6-DNAJB1

> `CD56dim CD16hi` 隔室内的**应激高 / 细胞毒低**终末状态：`DNAJB1+`、`HSPA1A`(HSP40)+，`GZMB`/perforin 低，`CD158a`(KIR2DL1)/`CD158e`(KIR3DL1) 高；RNA velocity 上的**终末**状态。

## Contexts

### Homo sapiens · Liver (HCC / ICC) — mIF & flow validation
- **Protein** (`multiplex IF` / `FACS`, 6 HCC + 1 ICC): +CD56, +CD16, +HSP40（`CD56dim CD16hi HSP40+` 表型），在**肿瘤内相对配对癌旁肝显著富集**[r1]
- **RNA** (`10x 5' scRNA-seq`): +DNAJB1[r1], +HSPA1A[r1], lo:GZMB[r1], lo:PRF1[r1]
- **功能蛋白（flow）**：granzyme B 与 perforin **更低**；`CD158a`(KIR2DL1) 与 `CD158e`(KIR3DL1) **更高**[r1]

### Homo sapiens · Pan-cancer (multi-tissue, Tang 2023 atlas) — 定义与调控
- **RNA** (`scRNA-seq`, 160,011 NK cells / 716 patients / 24 cancer types): +DNAJB1[r1], +HSPA1A[r1], +NR4A1[r1], +RGS1[r1], lo:GZMB[r1], lo:PRF1[r1]
- **RNA velocity**（仅新生成数据，velocyto/scVelo dynamical mode）：血液 → 肿瘤存在定向流动，`RGS1` 上升，`c6-DNAJB1` 为**终末**状态且细胞毒最低、应激最高[r1]
- **SCENIC 调控子**（grnboost2，仅新数据）：`KLF6` 与 `EGR3` 调控子，提示细胞毒性抑制[r1]
- **孤儿核受体分工**：TaNK 高表达 `NR4A1`，而 [[nk_nr4a3_adjacent_cytotoxic]]（c7-NR4A3）以 `NR4A2`/`NR4A3` 为主；作者将 `NR4A1` 提出为内在功能障碍的介导者[r1]
- **非解离伪影辩驳**：TaNK 的线粒体基因水平与 `c7-NR4A3` **相当**，作者据此论证应激表型非解离伪影[r1]

### Homo sapiens · Pan-cancer (ICB cohorts & TCGA)
- **RNA** (`scRNA`, breast / melanoma): ICB **未应答者**中 TaNK 比例更高[r1]
- **Bulk deconvolution**（TCGA + 黑色素瘤/肺/转移性尿路上皮癌 bulk）：高 TaNK 信号 = **总生存更差**[r1]。详见 [[tank_survival_icb_nonresponse_axis]]

## Distinguishing

- **vs [[nk_nr4a3_adjacent_cytotoxic]]**: 二者在 RNA velocity 上相邻但**方向相反**——c7 富集于**癌旁非肿瘤**、`NR4A2`/`NR4A3`hi、细胞毒最高；TaNK 富集于**肿瘤**、`NR4A1`hi、细胞毒最低。不可仅凭 `NR4A` 家族阳性互替[r1]。
- **vs [[nk_nfkbia_inflammatory]]**: c4-NFKBIA 走**炎症**轴（`CCL3`/`CCL4`/`CCL4L2`hi，炎症评分最高），TaNK 走**应激**轴（`DNAJB1`/`HSPA1A`hi），两者功能程序不同[r1]。
- **vs [[cd8_exhausted_t]]**: 表型相似（应激高、抑制性受体高）但**关键区别在检查点**：TaNK 的 `PDCD1` 与 `CTLA4` **几乎不表达**，故不是抗 PD-1/CTLA-4 的直接靶标[r1]。
- **vs 经典 `CD56dim CD16hi` 主体**: TaNK 仍属该隔室，须以 `DNAJB1`/`HSPA1A` 高 + `GZMB`/`PRF1` 低 + `NR4A1` 高判定，而非以「细胞毒低」排除隔室归属[r1]。

## Annotation Pitfalls

- **「exhausted NK」命名陷阱**：作者刻意避免使用 exhausted 一词（`PDCD1`/`CTLA4` 近阴性），跨文献对读时若他文称 NK exhaustion，须核查其检查点表达与所用 signature 是否等同于 TaNK[r1]。
- **解离应激**：热休克基因（`DNAJB1`/`HSPA1A`）本身可被组织解离诱导；本文的**mito 水平对照**只排除了「整体解离质量差」，并未排除热应激的**部分**诱导成分——这一点是按单篇文献判读时的关键限制[r1]。
- **速度分析样本偏倚**：RNA velocity 仅在新生成的 11,963 个细胞（47 例/8 癌种）上运行，「终末状态」结论受此子集限制[r1]。
- **mIF 验证范围**：`HSP40+` 蛋白层面的验证仅在肝癌（6 HCC + 1 ICC）完成，跨癌种蛋白层面外推尚未验证[r1]。
- **预后/ICB 结论的混杂**：TCGA 去卷积未对**其他免疫细胞群体**做条件化；作者自陈表观遗传学未探索、体外功能验证有限[r1]。
- **门控链依赖**：本状态建立在 `CD3-` 且 `NCAM1+`/`KLRF1+` 的计算门控之上（见 [[computational_cell_gating_scrna]]）；门控变更会改变 c6 的边界[r1]。

## References

- [r1] Tang, F., Li, J., Qi, L., Liu, C., Wang, Y., Chen, Y., ... & Zhang, Z. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell, 186(19), 4235-4251. | year: 2023 | if: 45.5 | weight: 44

## Notes

- 本页为 `granularity: cell_state`，`parent` 指向 [[nk_cd56dim_cd16hi_cytotoxic]]（原始簇标签 `c6-DNAJB1` 已收入 `aliases`）。
- 关联特征页：[[anxa1_nk_myeloid_suppression_axis]]（`ANXA1`+ NK 富集于 TaNK）、[[tank_survival_icb_nonresponse_axis]]、[[rgs1_tissue_infiltrating_nk_marker]]。
- 参考上下文：[[pan_cancer_nk_atlas_tang2023]]。
- **作者自陈 caveat**：TaNK 与 CD8⁺ T 细胞耗竭状态的表型类比不代表机制等同；表观遗传（如染色质可及性）层面的「不可逆性」未检验[r1]。