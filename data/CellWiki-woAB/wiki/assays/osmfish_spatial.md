---
id: osmfish_spatial
type: assay
title: osmFISH (oSMFISH Spatial Transcriptomics)
modality: spatial
aliases: [osmFISH, oSMFISH, cyclic single-molecule FISH, osmFISH spatial]
---

# osmFISH (oSMFISH Spatial Transcriptomics)

> 循环单分子 FISH 的**低重数、高灵敏度**空间转录组方案：每轮 3 色探针、多轮成像，用**非条形码**策略直接读取单细胞内的 mRNA 分子点。在 Zeisel 2018 小鼠神经系统图谱中与 **Allen Mouse Brain Atlas ISH 体素级相关性**联合，作为 265 簇 taxon 的**空间落位验证**。

## Detection Biases

- **重数低（数十基因量级）**：osmFISH 面板只覆盖有限基因集，因此它只能**验证已知簇的落位**，不能作为无偏发现工具；簇 marker 组合须先由 scRNA-seq 给出[r1]。
- **分子点计数而非 UMI**：读数为单分子点，稀释率受探针效率与裂解通透性限制；低丰度 transcript 易零检出，不可与 scRNA 的 UMI 深度等同比较[r1]。
- **分割依赖细胞边界**：需以膜/核染色做细胞分割，信号密度高的区域易并格[r1]。

## QC & Artifact Signals

- **星形胶质被系统性欠采样**：星形胶质胞质呈高度分支的薄片状，osmFISH 分割下其分子点**大量丢失**，导致星形胶质空间密度被低估——这是 Zeisel 2018 明列的 caveat（见 [[astrocyte]]、[[mouse_nervous_system_cell_atlas_zeisel2018]]）[r1]。
- **大胞体细胞失真**：Purkinje 等胞体很大的细胞在分割与采样上均不利（scRNA 侧亦被判断为欠采样）[r1]。
- **组织切片覆盖有限**：切片式验证只覆盖被成像的代表性切片，不能替代全脑体积定量[r1]。

## Cross-modal Alignment

- **与 Allen Mouse Brain Atlas ISH 的相关性**：把 scRNA 簇级 marker 表达投影，与 Allen ISH 的**体素级**（volumetric）表达做相关，可复现 **CA1 vs CA3** 的区分与**皮层分层序 L2/3→L6/6b**[r1]。
- **RNAscope 补充**：对星形胶质与出生后神经发生（SVZ/齿状回）等区域，用**多重 RNAscope ISH** 做正交验证（见 [[neuroblast_postnatal]]）[r1]。
- **对齐口径**：空间验证结论只支持「簇的**区域/分层偏好**」，不主张单细胞级别的精确共定位；引用时须写明验证用的是异源参考（Allen ISH）而非同一组织切片的多组学配对[r1]。

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular Architecture of the Mouse Nervous System. Cell, 174(4), 999-1014. | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 姊妹方法 `osmFISH` 原引自 Codeluppi et al. 2018（小鼠皮层）；本页记录的是其在 **Zeisel 2018 神经系统图谱中的使用方式与坑点**，不覆盖其原始方法学细节。
- 与其姐妹空间技术（`MERFISH/BOSS/Visium`）的差异在于重数极低但单分子灵敏度高：适合做**簇落位验证**，不适合做**基因发现**。