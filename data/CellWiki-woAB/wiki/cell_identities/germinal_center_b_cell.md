---
id: germinal_center_b_cell
type: cell_identity
granularity: cell_type
title: Germinal Center B Cell (MKI67+ GCB)
aliases: [GCB, Germinal centre B cell, c44_GCB_MKI67, MKI67+ GCB]
cl_id: CL:0000844
parent: b_cell
confused_with: [b_cell, plasma_cell, iga_plasma_cell]
core_signature:
  rna:
    pos: [MKI67, PCLAF, RRM2, AICDA, BCL6, RGS13, MEF2B]
    neg: [CD3E, SDC1, IGHA1]
  protein:
    pos: [CD20, CD19, BCL6]
    neg: [CD3, CD138]
  chromatin:
    motifs: [BCL6, E2F1]
---

# Germinal Center B Cell (MKI67+ GCB)

> Proliferating, somatic-hypermutation-competent B cell of the TLS/reactive germinal center; the cycling component of the TLS-like co-variation program `NMF2`.

## Contexts

### Homo sapiens · Colon (CRC / neoadjuvant anti-PD-1)
- **RNA** (`10x 3' scRNA`): +MKI67[r1], +PCLAF[r1], +RRM2[r1], +BCL6[r1], +AICDA[r1], +RGS13[r1], -SDC1[r1], -IGHA1[r1]
- **Program coupling** (`NMF2`, TLS-like): c44_GCB_MKI67 与 [[cd4_tfh_il6st]], c16_CD8_Tn_SELL, c40_NaiveB_IGHD 共变；CellChat 显示 NMF2 内 cell–cell contact 强于 NMF5[r1]
- **Spatial** (`mIF` CD3/CD8/CD20): TLS = dense `CD20+` B cell follicle，GCB 位于滤泡中心；**TLS area** CR Pre→Post P=0.018（PR P=0.057）、**TLS count** CR P=0.016 / PR P=0.039、**TLS/tumor area ratio** PR P=0.035[r1]
- **Dynamics** (`NMF2` load): 治疗后在应答者中升高（CR vs SD P=0.018；PR vs SD P=0.05）[r1]

### Homo sapiens · Adjacent normal colon (normal)
- **RNA** (`10x 3' scRNA`): 正常黏膜几乎不含 GCB；B 谱系以 c40_NaiveB_IGHD 与 [[iga_plasma_cell]] 为主，GC 反应结构化(TLS)仅见于肿瘤及邻近炎性区域[r1]

## Distinguishing

- **vs [[b_cell]] (naive, c40_NaiveB_IGHD)**: GCB 获得 `+MKI67/+AICDA/+BCL6/+PCLAF/+RRM2` 而生发中心前 B 细胞停留于 `IGHD+`、静息态（无增殖模块）[r1]。
- **vs [[plasma_cell]] / [[iga_plasma_cell]]**: GCB 仍保留 `+MS4A1/+CD19`、`-SDC1/-MZB1/-JCHAIN`；[[iga_plasma_cell]] 相反为 `+MZB1/+JCHAIN/+IGHA1`、`-MKI67`（除 c48_PlasmaB_MKI67 这一增殖浆细胞外）[r1]。
- **vs c48_PlasmaB_MKI67**: 后者虽同为 `+MKI67`，但分泌程序（`MZB1/XBP1/JCHAIN`）已开且属 [[tme_program_tumor_enriched_nmf4]] 邻近的 NMF1 负荷簇，不是 GC 表型[r1]。

## Annotation Pitfalls

- **增殖模块驱动的假合并**：TLS 中 `MKI67` 高表达同时出现在 GCB、c48_PlasmaB_MKI67、c64_CD4_MKI67、c71_Endo_MKI67、c83_Fibro_MKI67；必须联合 B 谱系与分泌程序共判，不可按 `MKI67` 单独聚类[r1]。
- **3' scRNA 无法解析 BCR 类别转换**：`IGHA1/IGHG1/IGHD` 可作为轻量替代，但等位基因排斥与克隆型须 scTCR/BCR-seq（本文仅做 TCR）[r1]。
- **GC 反应 vs TLS 结构**：GCB 比例升高不等同于成熟 TLS；须结合 mIF 的 `CD20+` 滤泡面积与 perifollicular CD8 排布[r1]。

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000844`[r2]。
- 关联程序页：[[tls_program_nmf2]]；配套 CD4 伙伴：[[cd4_tfh_il6st]]。