---
id: mics_macsima_cyclic_protein_imaging
type: assay
title: MICS — MACSima Imaging Cyclic Staining (60-plex murine / 100-plex human bulk-cyclic protein imaging)
modality: protein
aliases:
  - MICS
  - MACSima
  - MACSima Imaging Cyclic Staining
  - cyclic multiplex protein imaging
---

# MICS — MACSima Imaging Cyclic Staining

> 基于**循环染色–成像–剥离（cyclic staining）**的**原位多重蛋白**显微平台：小鼠 **60-plex**、人 **100-plex** 抗体面板[r1]。Guilliams 2022 用它把肝脏**巨噬细胞与间质微环境**在**组织原位**可视化，并借此**找回了 snRNA-seq 漏检的人 `DESMIN+` portal fibroblast**[r1]。

## Detection Biases

- **蛋白层而非转录层**: 直接对**蛋白表位**成像，不受 mRNA dropout 影响 —— 这正是它补上 snRNA-seq 缺口的原因（见下「Cross-modal Alignment」）[r1]
- **bulk-cyclic 剥离的抗原损耗**: 每轮染色–成像–剥离会循环多轮；表位稳定性、抗体亲和力与剥离完全性共同决定**有效可检表位数**，因此实际可用面板常低于标称 plex（小鼠 60 / 人 100）[r1]
- **组织形态学限制**: 需**组织切片**（冰冻/石蜡）⇒ 不产出可解离的单细胞悬液；无法直接产生 scRNA 那样的细胞计数 [r1]
- **与 mRNA 的联合（本文配套）**: 同批研究另用 **Molecular Cartography（100-plex 空间 mRNA）** 与 **RNAScope + 表面蛋白共染** 补 mRNA 端；三者组合才构成了「蛋白 + 转录 + 空间」的三层证据[r1]
- **低丰度/小亚群**: 人小成纤维亚群在 snRNA-seq 中欠采样，MICS 能看见它们，但**MICS 无对应表面标记可获得时的补充**（本文自陈：人 stellate cell 表面标记未获）[r1]

## QC & Artifact Signals

- **背景 / 自发荧光**: 肝组织（尤其含脂褐素、含铁血黄素、红细胞）自发荧光强；须以各轮减除与阴性对照通道校正[r1]
- **抗体交叉与 bleed-through**: 循环成像中前一轮信号残留会制造「共表达」假象 ⇒ 判读「某细胞同时表达两标记」前需确认剥离完全[r1]
- **分割（segmentation）伪影**: 原位成像的细胞边界分割误差会把相邻细胞的信号并入同一「细胞」，在肝 sinusoid 这类**细胞紧密相邻**的结构中尤其严重；判读 `DLL–NOTCH` 等膜配体–受体对时须谨慎[[hepatic_lsec_kc_notch_crosstalk_homeostatic]][r1]
- **mRNA puncta + 树突形态的模糊**: 本文自陈 `cDC2` 与巨噬细胞单细胞判定困难，须靠 **RNAScope + 蛋白** 共检解决 —— 这属「形态+信号」的解读限制，非平台故障[r1]
- **无可靠表面标记的 cDC 子集**: `CD103` 不足以区分 cDC 亚群；MICS 也不能凭空补上缺失的标记（自陈局限）[r1]

## Cross-modal Alignment

- **与 snRNA-seq 的互补（最重要的用法）**: 人 **`DESMIN+` portal fibroblast** 仅由 MICS 100-plex 检出、**snRNA-seq 完全漏检**[[hepatic_portal_fibroblast_desmin_human]] ⇒ snRNA-seq 阴性**不等于**组织内不存在[r1]
- **与 Visium 的对齐**: 本文 Visium 属 10x 平台、配 **100-oligo CITE 抗体面板**；需按组织切片的形态学参考把 MICS 的**蛋白定位**与 Visium 的**mRNA 定位**对齐[r1]
- **与 scRNA / CITE-seq 的对齐**: CITE-seq 给**解离后**的单细胞蛋白；MICS 给**组织原位**的蛋白 ⇒ 解离会削去真正依赖结构位置的细胞（如 capsule 巨噬细胞，活检无 capsule），两者结果不能直接互替[r1]
- **与流式 / 共聚焦的三角验证**: 本文用 **21 色流式**与**共聚焦（冰冻 + 石蜡）**做交叉确认；`VSIG4` 被确认为最佳 KC 蛋白标记[[kupffer_cell_vsig4_folr2_cd5l_clec4f]][r1]
- **不适用**: MICS 不能产出可供 TotalVI/scVI 整合的计数矩阵（它只提供空间定位证据），即不能替代 scRNA/CITE-seq 的**定量组分**推断[r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **面板规模**：小鼠 **60-plex**、人 **100-plex** 抗体（bulk-cyclic 蛋白成像）[r1]
- **本文用量**：人 **15** 例显微标本（含 MICS 与共聚焦）+ **4** 张 Visium；小鼠 185,894 cells/nuclei、人 167,598 cells/nuclei 的 sc/snRNA 臂构成定量主体[r1]
- **平台定位**：多组学**空间**平台中的蛋白端；与 [[snrna_seq]] 互补（核内 RNA vs 原位蛋白），与 Visium 的 mRNA 端互补[r1]
- 相关 context：[[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]
- 相关特征页：[[human_kc_localization_ccr1_ccl23_ccl14_ccl16]]、[[hepatic_lsec_kc_notch_crosstalk_homeostatic]]、[[alk1_bmp9_bmp10_kc_maintenance_axis]]（三者均由空间蛋白/空间转录层提供位置证据）[r1]
- **自陈局限**：人 stellate cell 表面标记未获、`CD103` 不足以区分 cDC 亚群、mRNA 形态模糊需 RNAScope 补充[r1]