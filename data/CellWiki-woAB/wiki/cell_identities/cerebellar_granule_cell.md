---
id: cerebellar_granule_cell
type: cell_identity
granularity: cell_type
title: Cerebellar Granule Cell (Gran; SLC17A7+ GRM4+; massively oversampled)
aliases: [Gran, Granule cell, Cerebellar granule neuron, CGN, 颗粒细胞]
cl_id: CL:0000120
parent: neuron
confused_with: [cortical_excitatory_l34_rorb_eya4, cortical_excitatory_l5_hs3st5_pcp4, cortical_excitatory_l6_htr2c_tle4, purkinje_cell, neuroblast_postnatal]
core_signature:
  rna:
    pos: [SLC17A7, GRM4]
    neg: [GAD1, GAD2]
---

# Cerebellar Granule Cell (Gran)

> 小脑皮质兴奋性中间神经元（胞体位于颗粒层）。成人人脑多组学图谱中它与**皮层兴奋性神经元（Ex）共用一套 pan-marker（`SLC17A7+ GRM4+`）**，因此不能靠这两基因区分；其独特地位更多是**采样与组成学**上的：小脑数据里它被**极度超采样**，直接支配小脑样品的去卷积分母。

## Contexts

### Homo sapiens · Cerebellum (normal, post-mortem lateral hemisphere; snDrop-seq + scTHS-seq)
- **RNA** (`snDrop-seq` 核转录组)[r1]: +SLC17A7[r1], +GRM4[r1], -GAD1[r1], -GAD2[r1]
- **Pan-marker 共享**：`SLC17A7`/`GRM4` 是本文 **Ex（皮层兴奋性）+ Gran（颗粒细胞）共用**的泛标记；Gran 与 14 个 Ex 亚型一起落在同一「兴奋性」大类下，靠**脑区来源 + 颗粒层定位**而非 marker 与 Ex 区分[r1]
- **Chromatin** (`scTHS-seq`)[r1]: 仅凭可接近性无法稳定重建该类型；本文明确的结论是 **scTHS-seq 单独解析亚型的能力弱于 snDrop-seq**，需以表达侧（snDrop-seq）为主轴再以梯度提升模型做表观侧细化[r1]
- **Spatial / 验证**：本文的空间验证（多重荧光 RNAscope，`SLC17A7` / `EYA4` / `GAD1` / `SORCS3`）主要落在皮层板层亚型与 Purkinje 上；Gran 未被单列原位验证[r1]
- **Oversampling 陈述**：作者自陈小脑样品中颗粒细胞**高度超采样**，且因此**小脑内低丰度、形态学上可区分的细胞类型无法被解析**[r1]

### Mus musculus · Cerebellum (normal / P12–30; 10x Chromium scRNA-seq)
- **RNA**[r2]: +Gabra6[r2], +Cerebellin[r2], +Slc17a6(VGLUT2)[r2] —— 小鼠小脑兴奋性递质为 **VGLUT2（`Slc17a6`）而非 VGLUT1（`Slc17a7`）**，区域过渡律见 [[vglut1_vglut2_regional_transition]][r2]
- **GABA/谷氨酸互斥**：小脑抑制性（Purkinje / 中间神经元）为 `+Gad1/+Gad2`，兴奋性（granule）为 `+Slc17a6`；两者互斥[r2]

## Distinguishing

- **vs 皮层兴奋性亚型**（[[cortical_excitatory_l34_rorb_eya4]] / [[cortical_excitatory_l5_hs3st5_pcp4]] / [[cortical_excitatory_l6_htr2c_tle4]]）：**marker 层面不足以区分**（同为 `SLC17A7+ GRM4+`）[r1]。判别必须依赖**取材脑区**（小脑外侧半球 vs BA17/BA6/9/10）与**层/层序结构**（颗粒层 vs 皮层 L3–L6）；跨区合并会把两类并成一簇，注释时须先按区域分层再判亚型[r1]。
- **vs [[purkinje_cell]]**：Purkinje 为 `+GAD1/+GAD2` GABA 能、小脑皮质唯一输出神经元；Gran 为 `-GAD1/-GAD2`[r1]（小鼠侧同向：`+Gad1` vs `+Slc17a6`[r2]）。
- **vs [[neuroblast_postnatal]]**：颗粒神经元**前体**（分化中的 granule precursor）属未成熟神经元程序，不得与成熟 Gran 归并；两者在本文成年脑数据中亦未拆分[r1]。
- **VGLUT1 vs VGLUT2 跨物种张力**：人脑图谱把 Gran 纳入 `SLC17A7`(VGLUT1)+ 的泛 Ex 程序[r1]，小鼠全神经系统图谱则以 `Slc17a6`(VGLUT2)+ 描述 granule[r2]。这属于**物种/图谱口径差异**而非互相否证：人页不得改写 [`SLC17A7+`]，鼠页不得改写 [`Slc17a6+`]，跨物种搬运时须显式标注来源物种。

## Annotation Pitfalls

- **分母效应（本文最重要的一条）**：Gran 是小脑数据中的**绝对主导群体**。任何小脑样品的细胞类型比例 / 去卷积结果都以 Gran 为分母，被 Gran 掩盖的稀有类型（低丰度、形态学可区分的细胞类型）在本数据中**未获解析**；**不得**据本页数据推断某类型在小脑中「不存在」或「含量极低」[r1]。
- **比例不可用作定量参考**：作者明确声明本图谱的**细胞类型比例不可靠**（核数据系统性偏向长基因、神经元在 Ast/End 之上被过度代表）[r1]。
- **深度下限**：snDrop-seq 中位 **928 UMI / 719 基因/核**，per-cell 覆盖浅[r1]；单个核缺 `SLC17A7` 不构成非 Gran 证据（须簇级判读）。
- **`GRM4` 不是 Gran 专属**：它与 `SLC17A7` 同为 Ex+Gran 共享泛标记[r1]；把它当作 Gran 特异 marker 会把皮层兴奋性神经元误判为 Gran。
- **小脑亚型分辨率本身是限制**：与皮层/抑制性侧相比，小脑在本图谱中解析出的亚型更少（Purkinje 拆出 SORCS3 轴，见 [[purkinje_cell_sorcs3_subtype]]），Gran 内部未被亚聚类；「Gran 无亚型」是**采样/深度结论**，不是否证。
- **核模态口径**：本页所有信号来自**核**（snDrop-seq）——外显子 + 前体 mRNA 混合，与小鼠 scRNA 侧的全细胞口径不可直接比丰度[r1,r2]。

## References

- [r1] Lake, B. B., Chen, S., Sos, B. C., Fan, J., Kaeser, G. E., Yung, Y. C., ... & Zhang, K. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology, 36(1), 70-80. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1
- [r2] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **主图谱页**：[[adult_human_brain_integrative_sn_atlas_lake2018]]（成人脑整合核图谱上下文）；跨物种小脑对照见 [[mouse_nervous_system_cell_atlas_zeisel2018]]。
- **本体锚定**：`CL:0000120`（cerebellar granule cell）仅作层级锚定；`parent = neuron`（本文未解析其上游发育谱系）。
- **转录递质逻辑**：人侧按 `SLC17A7+` 归入泛兴奋性程序[r1]，鼠侧按 `Slc17a6+`[r2]；两页并存，不互相覆盖（见本文 Distinguishing 的跨物种条款与 `contradictions.md`）。
- **与 Purkinje 的解剖耦合**：颗粒细胞→平行纤维→Purkinje 是小脑皮质的核心环路；本文未做邻域/环路互作推断，仅做细胞类型分类[r1]。
- **相关**：[[bergmann_glia_cerebellar_astrocyte]]（同一小脑取材的专用星形胶质细胞）、[[cerebellar_opc_oraov1_lrp6]]（同一取材的 OPC）。