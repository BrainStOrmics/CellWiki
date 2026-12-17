---
id: capsule_central_vein_macrophage_cd207
type: cell_identity
granularity: cell_type
title: CD207+ Cx3cr1+ Macrophage (capsule AND central-vein; rare at portal vein)
aliases: [CD207+ macrophage, cluster 7, murine cluster 7, capsule macrophage, central vein macrophage, Cx3cr1+ CD207+ macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [lam_bile_duct_gpnmb_trem2_spp1, kupffer_cell_vsig4_folr2_cd5l_clec4f, hepatic_transitioning_monocyte_ccr2_chil3]
core_signature:
  rna:
    pos: [CD207, CX3CR1]
    neg: [VSIG4, FOLR2, CD5L]
---

# CD207+ Cx3cr1+ Macrophage (capsule AND central-vein)

> 非实质区的 `Cd207+ Cx3cr1+` 巨噬细胞。Guilliams 2022 的鼠髓系 cluster 7 把**被膜（capsule）** 与 **中央静脉（central vein）** 两个地址的巨噬细胞**合并为同一簇**——即两组细胞在转录组上不可分[r1]。在门管区（portal vein）**罕见**[r1]。该簇的 `CD207` 极性（Langerin/tissue-resident macrophage 轴）与两侧地址共同构成其判别依据。

## Contexts

### Mus musculus · Liver (steady state)
- **RNA** (`scRNA/snRNA`): +Cd207[r1], +Cx3cr1[r1], -VSIG4[r1], -FOLR2[r1], -CD5L[r1]
- **Cluster**: 鼠髓系 11 个簇中的 **cluster 7**[r1]
- **Topography** (`MICS` 60-plex, `Visium`, confocal, `Molecular Cartography`): 出现在**被膜（capsule）AND 中央静脉（central vein）**；在**门管区（portal vein）罕见**[r1]
- **Co-clustering rationale**: 被膜限制型与被膜外 CV 型**共同聚为一个簇**，说明二者共享同一分子程序；作者据此把两者描述为同一簇的两个地址[r1]
- **Dissection dependency**: **在健康肝中，若不做被膜解剖（dissection），被膜巨噬细胞几乎不可见/极稀有** —— 该群体的回收**强烈依赖取材步骤**[r1]
- **CV niche neighbours**: 中央静脉区同时存在 **`Mfap4+ Svep1+ Clic5− Reln−` CV 成纤维细胞**（[[hepatic_cv_fibroblast_mfap4_svep1]]）；两者共同构成 CV 的 CD45−/CD45+ 邻接对[r1]

### Homo sapiens · Liver (biopsy series)
- **Not detected**: **人活检中未检出被膜巨噬细胞**——因为**肝穿刺活检不含被膜**[r1]
- **Consequence**: 人/鼠在该群体上的差异**首先是取材差异而非生物学差异**；不得据"人中未见"推断该细胞在人肝不存在[r1]

## Distinguishing

- **vs [[lam_bile_duct_gpnmb_trem2_spp1]]**: LAM 为 `+GPNMB +TREM2 +SPP1`、**`-CD207`**、定位**胆管周围（门管区）**；本页为 `+Cd207`、定位被膜/CV、门管区罕见。`CD207` 极性在此为**反向判别项**[r1]
- **vs [[kupffer_cell_vsig4_folr2_cd5l_clec4f]]**: KC 为 `+VSIG4 +FOLR2 +CD5L`、位于血窦（实质内 periportal–mid）；本页为 `-VSIG4 -FOLR2 -CD5L`、位于**非实质的被膜与中央静脉**[r1]
- **vs [[hepatic_transitioning_monocyte_ccr2_chil3]]**: 过渡态单核细胞 `+Ccr2 +Chil3`，也见于 PV+CV，但**不表达 `Cd207`**；本页为 `Cd207+ Cx3cr1+`[r1]
- **`Cx3cr1` 单独不具判别力**: 是 resident macrophage/单核通用标志；须与 `+Cd207` 及**地址（被膜/CV）**合用以判本簇[r1]
- **被膜 vs CV 两地址不能分开**: 本页记录的是**同一转录簇的两个地址**；如果新数据中出现两者可分的证据，应升级为两个 `cell_state` 而不是在本页内分叉[r1]

## Annotation Pitfalls

- **被膜细胞 = 取材伪影风险的双向陷阱**: 一方面，"健康肝中被膜巨噬细胞稀有"是**未做被膜解剖**的取样后果，不等于生物学稀有；另一方面，剖取被膜又可能把**腹膜/间皮相关巨噬细胞**当污染物带入。判读须明确写出取材流程[r1]
- **不要把人"未检出"读作物种差异**: 人肝穿刺活检**不含被膜**，因此 capsule 侧根本不进入样本；只有 CV 侧在理论上仍可检出[r1]
- **cluster 7 ≠ 单一地址**: 该簇 = capsule ∪ central vein；把它整体称作"capsule macrophage"会在 CV 数据中造成大量假阳/假阴[r1]
- **平台依赖**: MICS（60-plex 鼠）与 Visium + Molecular Cartography 用于给出地址；单靠 scRNA-seq 的簇不能定位[r1]
- **同批数据中 `Gata6+` 腹膜巨噬细胞（鼠 cluster 6）是表面洗脱污染物**，不可与本页被膜巨噬细胞混同[r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **Assay**: `scRNA`（ex vivo + in vivo 酶解对照）、`snRNA`、`CITE-seq`、`Visium`（**含被膜包埋切片**）、`MICS`（60-plex 鼠 / 100-plex 人）、`Molecular Cartography`、`RNAScope + 蛋白`共检、confocal[r1]
- **Granularity rationale**: 记为 `cell_type`（不是 `cell_state`）——它是鼠髓系 11 簇之一、独立于 KC/LAM 的群；但 `parent` 挂 [[macrophage]] 而非 KC，因其不共享 `VSIG4/FOLR2/CD5L` KC 门控[r1]
- **Conflict status**: 本批为首次入库，与既有 `[r1]` 无方向冲突；唯一需注意的是"人未检出"这一否定结论**为取材所致**，已在 `Annotation Pitfalls` 显式限定，避免被后续页面当作物种差异引用。
- Related: [[hepatic_cv_fibroblast_mfap4_svep1]], [[lam_bile_duct_gpnmb_trem2_spp1]], [[kupffer_cell_vsig4_folr2_cd5l_clec4f]], [[mics_macsima_cyclic_protein_imaging]], [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]