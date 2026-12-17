---
id: fetal_nk_ilc_precursor
type: cell_identity
granularity: cell_type
title: Fetal NK/ILC Precursor (KIT+ KLRB1+ IL7R+ RORC+; NCAM1+ CD7+ IL2RB+; shared NK/ILC origin)
aliases: [NK/ILC precursor, fetal NK-ILC precursor, NK_ILC, ILC precursor (fetal liver), fetal NK precursor, lymphoid NK/ILC branch]
cl_id: CL:0001069
parent: immune_cell
confused_with: [nk_cell, ilc3_il7r_lti_like, early_lymphoid_t_lymphocyte_gata3, fetal_pdc_precursor_mixed_origin]
core_signature:
  rna:
    pos: [KIT, KLRB1, IL7R, RORC, NCAM1, CD7, IL2RB]
    neg: [CD3D, MS4A1]
---

# Fetal NK/ILC Precursor (KIT+ KLRB1+ IL7R+ RORC+; NCAM1+ CD7+ IL2RB+; shared NK/ILC origin)

> 人胎肝中由 HSC/MPP 分出的**淋巴分支之一**：`KIT+ KLRB1+ IL7R+ RORC+` 的 ILC 前体与 `NCAM1+ CD7+ IL2RB+` 的 NK 前体**共享同一 PAGA/扩散图起源**，但**尚未获得 ILC1/2/3 的完整转录因子程序**。

## Contexts

### Homo sapiens · Liver (fetal / 6–17 PCW)
- **RNA** (`10x 3' v2 scRNA-seq`): +KIT[r1], +KLRB1[r1], +IL7R[r1], +RORC[r1], +NCAM1[r1], +CD7[r1], +IL2RB[r1], +CD3E[r1], -CD3D[r1], -MS4A1[r1]
- **Identity reading**: ILC 前体端为 `KIT+ KLRB1+ IL7R+ RORC+`；NK 端为 `NCAM1+ CD7+ IL2RB+ CD3E+`。两侧在 PAGA 上由 **同一 HSC/MPP 出口**引出，扩散图（diffusion map）亦给出连续而非离散的两端[r1]
- **不具完整 ILC 亚型程序**: 未获得 ILC1/2/3 的**完整** marker/TF 组合（即不由 `TBX21`/`GATA3`/`RORC` 单轴即可三分），故本页定为 **precursor** 而非任何成熟 ILC 亚型[r1]
- **Substrate**: 分支自 [[fetal_liver_hsc_mpp_central_node]]；与 B 谱系分支（[[fetal_b_lineage_continuum_preprob_to_b]]）在 HSC/MPP 出口处分立[r1]
- **Functional readout**: MS5 基质单细胞克隆实验中，**NK-forming colonies 随孕周上升**（与三系集落下降相反）[r1]

### Homo sapiens · Skin (fetal / non-lymphoid tissue, NLT)
- **RNA** (`10x 3' v2 scRNA-seq`): *inherits Liver (fetal)* + +XCL1[r1], +CXCL8[r1], +GNLY[r1]
- **NLT seeding**: 皮肤中的 NK/ILC 前体**缺少成熟表型**（无完整细胞毒程序），但**获得趋化/细胞毒成熟程序**：`XCL1`、`CXCL8`、`GNLY`[r1]

### Homo sapiens · Kidney (fetal / non-lymphoid tissue, NLT)
- **RNA** (`10x 3' v2 scRNA-seq`): *inherits Liver (fetal)* + +XCL1[r1], +CXCL8[r1], +GNLY[r1], lo/hi:TXNIP[r1]
- **Tissue delta**: 与皮肤共享 `XCL1/CXCL8/GNLY` 成熟程序；但 **`TXNIP` 在肝 vs 肾的 ILC 前体间存在差异**（组织特异性印记，非普适龄期效应）[r1]

## Distinguishing

- **vs [[nk_cell]]**: 成熟 NK 以 `GNLY/NKG7/KLRD1/KLRF1/NCR1/NCAM1` 细胞毒程序 + `-CD3D/-CD3E/-TRAC` 定义；本页为**前体**，不携带完整细胞毒模块，且在 NLT 才逐步获得 `GNLY`[r1]。
- **vs [[ilc3_il7r_lti_like]]**: 成人肿瘤的 LTi-like ILC3 以 `CCR7/IL7R/GPR183/LTB/IL23R` 的**组织构建**程序定义；本页胎肝前体无 `LTB/GPR183` 结构程序，且被显式判定为**未获完整 ILC3 程序的前体**[r1]。
- **vs [[early_lymphoid_t_lymphocyte_gata3]]**: 早期淋巴/T 簇为 `GATA3+ KLRB1+ CD3D+ CD7+ JCHAIN+`（含 pre-thymic / 早期胸腺祖细胞成分）；本页以 `KIT/IL7R/RORC` 的 ILC 前体端与 `NCAM1/IL2RB` 的 NK 端分立，`CD3D` 阴性[r1]。
- **vs [[fetal_pdc_precursor_mixed_origin]]**: pDC 前体为**混合（淋巴/髓系）起源**并自早期髓系前体与 pre pro-B 双向分支；本页为**纯淋巴分支**，不经髓系前体[r1]。

## Annotation Pitfalls

- **「共享起源」是轨迹学结论，不是同一细胞类型**: NK 与 ILC 前体的共享起源由 **PAGA + diffusion map** 给出（计算推断），本文未做克隆条形码或体外分化验证；不得据此把 NK 与 ILC 合并为单一 `cell_identity`[r1]。
- **前体 ≠ 亚型**: 本页**不得**被读作 ILC1/ILC2/ILC3 中任何一型；ILC 亚型判定所需的完整 TF/marker 组合在本文数据中尚未建立[r1]。
- **组织差异的一处反例**: `TXNIP` 在肝与肾的 ILC 前体间不同 → 不能假定 NLT 的 NK/ILC 前体转录组与肝完全一致；`XCL1/CXCL8/GNLY` 的交集也不等于「全转录组同质」[r1]。
- **NLT 缺乏造血干细胞/早期 B 前体**: 在 NLT 中 pro-B/pre-B/B 存在而 **HSC/MPP 与 pre pro-B 缺席**，提示 NK/ILC 前体的组织出现为**肝/卵黄囊播种 + 原位成熟**模式，而非局部新生[r1]。
- **`CD3E` 在 NK 端阳性**: NK 端以 `CD3E` 阳性（`CD3D` 阴性）出现，勿按常规「CD3 阴性即 NK」的成人门控硬套；须以 `NCAM1/IL2RB/CD7` 程序共同确认[r1]。
- **细胞数低**: 前体簇占胎肝细胞比例低，簇水平统计对少量细胞敏感；比例变化不等于绝对计数变化[r1]。

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **来源**: [[popescu2019_human_fetal_liver_haematopoiesis]]（14 例胎肝 6–17 PCW，10x 3' v2；比较组织 skin n=7 / kidney n=3 / yolk sac n=3）。
- **谱系挂接**: `parent: immune_cell`（淋巴分支，未强行挂 [[nk_cell]] 或 ILC3 谱系；`CL:0001069` 借用 ILC 本体锚点，与 [[ilc3_il7r_lti_like]] 共用该锚点，二者**不表示等价**）。
- **计算证据**: PAGA + 力导向图（FDG）+ diffusion map/pseudotime；Harmony 校正 4 个孕周区间（7–8 / 9–11 / 12–14 / 15–17 PCW）。
- **代表性基因清单**: `KIT`, `KLRB1`, `IL7R`, `RORC`, `NCAM1`, `CD7`, `IL2RB`, `XCL1`, `CXCL8`, `GNLY`, `TXNIP`。
- 关联：[[hsc_mpp_gestational_potency_switch_trilineage_decline]]（NK-forming colony 随孕周上升）；[[fetal_liver_granulocyte_absence_caveat]]。