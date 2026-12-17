---
id: hepatic_transitioning_monocyte_ccr2_chil3
type: cell_identity
granularity: cell_type
title: Hepatic Transitioning Monocyte (Ccr2+ Chil3+; portal- and central-vein; intermediate monocyte→macrophage/KC)
aliases: [transitioning monocyte, cluster 11, murine cluster 11, Ccr2+ Chil3+ monocyte, hepatic intermediate monocyte]
cl_id: CL:0000576
parent: monocyte
confused_with: [mono_cd14_vcan, kupffer_cell_monocyte_derived_timd4_neg, capsule_central_vein_macrophage_cd207]
core_signature:
  rna:
    pos: [CCR2, CHIL3]
    neg: [VSIG4, FOLR2, CD5L, CD207]
---

# Hepatic Transitioning Monocyte (Ccr2+ Chil3+)

> 肝内**过渡态单核细胞**：位于**经典单核细胞 → 巡逻单核细胞/巨噬细胞**之间的中间态，也是 **moKC 发育路径的必经节点**（[[kupffer_cell_monocyte_derived_timd4_neg]]）[r1]。小鼠为髓系 **cluster 11**[r1]。门控 `Ccr2+ Chil3+`。

## Contexts

### Mus musculus · Liver (steady state)
- **RNA** (`scRNA/snRNA`): +Ccr2[r1], +Chil3[r1], -VSIG4[r1], -FOLR2[r1], -CD5L[r1], -Cd207[r1]
- **Cluster**: 鼠髓系 11 个簇中的 **cluster 11**[r1]
- **Position in continuum**: **介于经典单核细胞与巡逻单核细胞/巨噬细胞之间的中间态**；作者把它标为 **moKC 发育路径**的发生地[r1]
- **Topography** (`Visium`, `MICS` 60-plex, `Molecular Cartography`): 见于 **门管区（portal vein）与中央静脉（central vein）**两处血管周围[r1]
- **Ontogeny role**: 在 WD-NASH（24–36 周）语境下，`Timd4−` KC（moKC）经该连续体生成；**ALK1 (ACVRL1) 为早期 KC 发育所必需**（`Fcgr1-Cre × Acvrl1fl/fl`、BM 嵌合 + `Clec4f-Dtr` 清消：ALK1-KO BM 第 7 天即在 KC 池中被淘汰）——注意该淘汰**不发生在单核细胞池**，与单核细胞到 KC 的转化步骤相对应（[[alk1_bmp9_bmp10_kc_maintenance_axis]]）[r1]

### Homo sapiens · Liver (biopsy series)
- **Not resolved as a separate cluster**: 人侧未见与本鼠簇一一对应的稳定命名群；人 KC 池的 `TIMD4−` 成分（cluster 9）被判为**近期招募的 moKC**，其上游前体候选为极低丰度的 **Mac1（`IGSF21+`）** 人群（作者标注为 unconfirmed；本批未建页）[r1]

## Distinguishing

- **vs [[mono_cd14_vcan]]（经典 CD14+ 单核细胞）**: 经典单核细胞以 `CD14/VCAN` 为主；本页是**过渡态**——`+Ccr2 +Chil3` 且已部分获得巨噬细胞方向程序，但**尚未**取得 KC 的 `VSIG4/FOLR2/CD5L`[r1]
- **vs [[kupffer_cell_monocyte_derived_timd4_neg]]（moKC）**: moKC 已完成 KC 门控获取（`+VSIG4 +FOLR2 +CD5L`，`TIMD4−`）；本页为 `VSIG4− FOLR2− CD5L−`。**该门控获取的瞬间即是本页与 moKC 的分界线**[r1]
- **vs Mac1（`IGSF21+` 低丰度人群，本批未建页）**: Mac1 是**人**侧候选 moKC 前体（低丰度、未功能确认，`CL:0000576`）；本页是**鼠** cluster 11 的过渡态。二者被作者分别提出，**未做跨物种一一对应**[r1]
- **vs [[capsule_central_vein_macrophage_cd207]]**: 后者 `+Cd207 +Cx3cr1` 且同处 PV/CV 区；本页 `Cd207−`。二者共享血管周围地址但分子程序不同[r1]
- **`Chil3`（YM1）非单核特异**: 在小鼠多个髓系活化状态中可诱导；判别依赖 `+Ccr2` + 中间态位置而非单基因[r1]

## Annotation Pitfalls

- **过渡态簇易被合并冲掉**: 它是单核细胞与巨噬细胞之间的小群，在粗粒度聚类中常被并回单核细胞（或被读作巨噬细胞的低质量体）。**该簇的存在本身就是"单核 → KC 连续体"的证据**，不要因为"它像单核细胞"就丢弃它[r1]
- **门管区 + 中央静脉双地址**: 与只在门管区出现的 [[lam_bile_duct_gpnmb_trem2_spp1]]、只在被膜/CV 出现的 [[capsule_central_vein_macrophage_cd207]] 不同，本簇在**两处**都出现；勿把它的空间分布简化为单一血管区[r1]
- **酶解会扭曲髓系比例**: 酶解 scRNA-seq 偏置髓系组分并引入 dissociation-stress 签名；**snRNA-seq 更接近真实 in vivo 频率**——判定过渡态的单核/巨噬比例须注明平台[r1]
- **不与肝硬化语境混用**: 肝硬化中"单核 → SAMΦ"的转移概率高于 KC → SAMΦ（即 SAMΦ 不由 KC 转分化而来，Ramachandran 2019）；本页记录的是**稳态/脂肪变**的 monocyte → KC 路径，两者是不同的对照轴[r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **Granularity rationale**: 记为 `cell_type`（鼠髓系 11 簇之一，独立于 KC/LAM/CD207+ 群），但 `parent` 挂 [[monocyte]]（`CL:0000576`）而非巨噬细胞——因为它尚未取得巨噬细胞/KC 门控[r1]
- **Assay**: `scRNA`（ex vivo + in vivo 酶解对照）、`snRNA`、`CITE-seq`、`Visium`、`MICS`（60-plex 鼠）、`Molecular Cartography`、confocal、21 色流式；配 Differential NicheNet[r1]
- **Scale**: 鼠图谱 185,894 cells/nuclei，17 cell types，其中髓系解析为 11 个簇[r1]
- **Conflict status**: 首次入库；与既有 `[r1]`（Ramachandran 2019 肝硬化语境）无 marker 极性冲突，仅对照轴不同，已在 `Annotation Pitfalls` 显式限定。
- Related: [[kupffer_cell_monocyte_derived_timd4_neg]], [[kupffer_cell_vsig4_folr2_cd5l_clec4f]], [[alk1_bmp9_bmp10_kc_maintenance_axis]], [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]