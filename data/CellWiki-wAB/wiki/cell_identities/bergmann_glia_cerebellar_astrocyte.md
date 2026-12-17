---
id: bergmann_glia_cerebellar_astrocyte
type: cell_identity
granularity: cell_type
title: Cerebellar Specialized Astrocyte / Bergmann-Glia-Like (Ast_Cer; ALDH1A1+ GRIA1+ SLC1A3+)
aliases: [Ast_Cer, Cerebellar astrocyte, Bergmann glia-like astrocyte, Velate-adjacent astrocyte]
cl_id: CL:0000127
parent: astrocyte
confused_with: [astrocyte, cerebellar_granule_cell, ependymal_cell]
core_signature:
  rna:
    pos: [ALDH1A1, GRIA1, SLC1A3]
    neg: [SNAP25, PTPRC]
---

# Cerebellar Specialized Astrocyte / Bergmann-Glia-Like (Ast_Cer)

> 成人人脑整合图谱中的**小脑专用星形胶质细胞**（`Ast_Cer`）：`ALDH1A1+ GRIA1(GluA1)+ SLC1A3(GLAST)+`。其区分点是**富集 AMPA 受体（`GRIA1`）程序**，与支持/调节 Purkinje 突触及小脑板层发育的功能相符。本页挂 `parent: astrocyte`，是 [[astrocyte]] 的小脑区域化子类型。

## Contexts

### Homo sapiens · Cerebellum (normal, post-mortem lateral hemisphere; snDrop-seq + scTHS-seq)
- **RNA** (`snDrop-seq` 核转录组)[r1]: +ALDH1A1[r1], +GRIA1[r1], +SLC1A3[r1], -SNAP25[r1], -PTPRC[r1]
- **区域专属**：本类型在**小脑取材**中被单独解析；皮层取材（BA17 / BA6 / BA9 / BA10）对应的是普通皮层型 [[astrocyte]] —— 本文的星形胶质细胞注记是「Ast 在三区均存在（共享）」+「Ast_Cer 为小脑专用」两层结构[r1]
- **功能程序**：**AMPA 受体（`GRIA1`/GluA1）富集**是本类型的核心特征；作者将其与**支持/调节 Purkinje 细胞突触与板层发育**相联系[r1]
- **Chromatin** (`scTHS-seq`)[r1]: 可接近性单独不足以稳定重建该类型；亚型细化须靠表达侧引导（见 [[snrna_scatac_gbm_crossmodality_mapping]]）
- **取材与分母**：小脑数据中 [[cerebellar_granule_cell]] 被极度超采样，稀有胶质类型的解析被压缩 —— 本类型**能被解析出来本身就是低丰度非神经元在核模态下可用的证据**[r1]

### Mus musculus (comparison only)
- **Bergmann 胶质（小鼠全神经系图谱）**：`ACBG` 型，区域限制于小脑，标记 **+Gdf10**[r2] —— 与本文人侧 `ALDH1A1/GRIA1/SLC1A3` 面板**不是同一套 marker**，不可互推[r1,r2]
- **Velate 星形胶质**：本文观察到（在鼠侧数据中）**velate 星形胶质呈皮层星形胶质样签名** —— 这一亚分辨在**成人人**归档核数据中**未获解析**（详见 [[astrocyte]] 的区域型节与本文 Pitfalls）[r1]

## Distinguishing

- **vs [[astrocyte]]（皮层型）**：泛星形胶质门控两者共享（`SLC1A3`、`ALDH1A1` 等）；区域判别依赖**取材部位**（小脑 vs 皮层）与 `GRIA1`（AMPA 受体）富集程序[r1]。不得在皮层样品里用 `GRIA1` 强判 Ast_Cer。
- **vs [[cerebellar_granule_cell]]**：Gran 为 `+SLC17A7/+GRM4` 兴奋性神经元；本页为星形胶质（`-SNAP25/-PTPRC`），无神经元程序[r1]。
- **vs [[ependymal_cell]]**：`-FOXJ1`/无运动纤毛程序（同 [[astrocyte]] 的判别条款）。
- **vs 少突胶质（[[oligodendrocyte]]）**：无髓鞘程序（`-PLP1/-MBP/-MOG` 类）——见 [[astrocyte]] 判别节与 [[oligodendrocyte]] 判别节。

## Annotation Pitfalls

- **「Bergmann-glia-like」只是面板层面近似**：人侧标记为 `ALDH1A1/GRIA1/SLC1A3`，小鼠 Bergmann（`ACBG`）以 `Gdf10` 为标志[r2]；本页命名取「Bergmann 样」以避免断言二者分子等价，也**不得**把 `Gdf10` 当作人小脑 Ast_Cer 的判据。
- **velate 星形胶质亚分辨缺失（自陈 caveat）**：作者明确记录小鼠中可分辨的**皮层星形胶质 / 少突胶质亚群在成人人归档数据中未被解析**，并把原因列为不确定（核分离、胶质测序深度低、取材/区域、归档效应，或成人人脑的真实限制）[r1]。**「人脑无该类亚群」不可从本数据推出。**
- **低丰度 + Gran 超采样**：小脑样品中 Gran 支配分母，Ast_Cer 等稀有类型比例不可靠；作者自陈**形态学上可区分的细胞类型因低丰度 + Gran 超采样而未被解析**[r1]。
- **核数据浅覆盖**：中位 928 UMI / 719 基因/核；`GRIA1`、`ALDH1A1` 类低-中表达基因会 dropout，须簇级判读[r1]。
- **比例不可定量**：核图谱系统性偏向长基因、神经元相对胶质被过度代表；**细胞类型比例不可作为定量参考**[r1]。
- **不要把「Ast 三区共享」误读为本页**：本文的「Ast 在所有三区出现」说的是**泛星形胶质**共享；本页的 `GRIA1+` Ast_Cer 只是**小脑**亚型[r1]。

## References

- [r1] Lake, B. B., Chen, S., Sos, B. C., Fan, J., Kaeser, G. E., Yung, Y. C., ... & Zhang, K. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology, 36(1), 70-80. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1
- [r2] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **主图谱页**：[[adult_human_brain_integrative_sn_atlas_lake2018]]；谱系上游：[[astrocyte]]（`parent`）。
- **本体**：`cl_id = CL:0000127` 沿用星形胶质锚点（无专用小脑星形胶质 CL 项）；粒度取 `cell_type`（区域化细胞类型而非瞬时状态）。
- **同区域伙伴**：[[purkinje_cell_sorcs3_subtype]]（突触共生对象）、[[cerebellar_granule_cell]]、[[cerebellar_opc_oraov1_lrp6]]。
- **待补**：小脑 `GFAP/GDF10` 蛋白层共染、velate vs Bergmann 的原位分辨、以及小脑星形胶质亚簇在更高深度核数据中的复现。