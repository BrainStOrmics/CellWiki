---
id: fetal_b_lineage_continuum_preprob_to_b
type: cell_identity
granularity: cell_type
title: Fetal Liver B-Lineage Continuum (pre pro-B → pro-B / pre-B → mature B)
aliases: [fetal liver B lineage, pre pro-B, pre pro-B cell, pro-B cell, pre-B cell, FL B-lineage continuum]
cl_id: CL:0000236
parent: b_cell
confused_with: [b_cell, fetal_liver_hsc_mpp_central_node, fetal_pdc_precursor_mixed_origin]
core_signature:
  rna:
    pos: [IGLL1, SPINK2, DNTT, MS4A1, CD79B, HLA-DRA, SPIB]
    neg: [JCHAIN, LTB, CD34]
  protein:
    pos: [CD79A, CD20]
    neg: [CD3]
---

# Fetal Liver B-Lineage Continuum (pre pro-B → pro-B / pre-B → mature B)

> 胎儿肝内的 B 系连续体，沿 **pre pro-B → pro-B/pre-B → mature B** 三段推进：pre pro-B 以 **`CD34` + `SPINK2` + `IGLL1`** 定义；进入 pro-B/pre-B 后转为 **`MS4A1`（CD20）+ `CD79B` + `DNTT` + `HLA-DRA`**，同时 **`JCHAIN` 与 `LTB` 下调**[r1]。HSC/MPP → B 的转换基因被锁定为 **`SPIB`、`SP100`、`CTSS`**[r1]。

## Contexts

### Homo sapiens · Liver (fetal / 6–17 PCW)
- **RNA** (`10x 3' v2`): pre pro-B = +CD34[r1], +SPINK2[r1], +IGLL1[r1]; pro-B/pre-B = +MS4A1[r1], +CD79B[r1], +DNTT[r1], +HLA-DRA[r1], lo:JCHAIN[r1], lo:LTB[r1]; 成熟 B = +MS4A1[r1], -DNTT[r1], -CD34[r1]
- **时间学（本文关键）**：**pre-B 可在 7–8 PCW 检出，而成熟 B 细胞仅 >9 PCW 出现**；B 系频率随孕周上升（流式，**p<0.0001**）[r1]
- **克隆/功能对应**：MS5 基质单细胞克隆实验中，**<9 PCW 的 HSC/MPP 基本不产生 B 细胞**；B 形成克隆随孕周增加（见 [[hsc_mpp_gestational_potency_switch_trilineage_decline]]）——即转录层面的 pre-B 出现先于功能层面的 B 输出成熟[r1]
- **HSC/MPP → B 转换基因**：`SPIB`、`SP100`、`CTSS`[r1]。读法上 `SPIB` 上线 + `MLLT3`/`CLEC9A` 下线是从 [[fetal_liver_hsc_mpp_central_node]] 进入 pre pro-B 的分界
- **生态位轴**：**Kupffer 细胞 `TNFSF13B`（BAFF）随孕周上升**，同时 **HSC/MPP `NFKBIA` 下降**，两者相关 **p=0.0245** —— 候选的 B 系允许性（permissive）微环境[r1]
- **蛋白/空间**：Hyperion IMC 与 IHC 检出 `CD79a+`/`CD20+` B 系细胞（见 [[hyperion_imaging_mass_cytometry_fetal_liver]]）[r1]
- **分选与频率校正**：细胞类型频率以负二项回归 + bootstrap 校正 FACS 分选门组成；肝组成按 CD45+/CD45− 分选比例校正（p<0.05–0.0001）[r1]

### Homo sapiens · Non-lymphoid fetal tissues (Skin / Kidney)
- **RNA** (`10x 3' v2`): NLT 存在 **pro-B/pre-B 与成熟 B**，但 **HSC/MPP 与 pre pro-B 缺失**[r1] —— 与「肝/卵黄囊播种 → 组织内原位成熟」一致，而非在皮肤/肾内从头发生 B 系
- 该观察同时是本页与 [[fetal_liver_hsc_mpp_central_node]] 的**互斥性判据**：若某 NLT B 簇同时带 `CD34` + `SPINK2` + `IGLL1`，应回查是否为双体/ambient 或分选污染[r1]

## Distinguishing

- **vs [[b_cell]]（泛 B 参考页）**: 本页是胎儿肝特异连续体，含 pre pro-B/pro-B/pre-B 前体段（`DNTT+`, `CD34+` 或 `IGLL1+`）；成熟终点才与泛 [[b_cell]] 的 `MS4A1/CD79A/CD79B/PAX5` 门控重合。**成熟 B 不可仅凭 `MS4A1+` 判定**——pro-B/pre-B 亦 `MS4A1+`，须 `-DNTT -IGLL1` 且 `-CD34`[r1]
- **vs [[fetal_liver_hsc_mpp_central_node]]**: pre pro-B 保留 `CD34` 与 `SPINK2`（与 HSC/MPP **共标**）；分界在 `IGLL1` 上调、`MLLT3`/`CLEC9A` 消失、`SPIB/SP100/CTSS` 出现与 `NFKBIA` 下降[r1]
- **vs [[fetal_pdc_precursor_mixed_origin]]**: pDC 前体可从 **pre pro-B** 分支（混合淋/髓起源），故 pre pro-B 簇内若出现 pDC 程序（`LILRA4`-类）须单独判定，不得把整簇归为 pDC 或整簇归为 B[r1]
- **vs [[early_lymphoid_t_lymphocyte_gata3]]**: 后者 `CD3D/CD7/JCHAIN` 阳；注意 **`JCHAIN` 在 pro-B/pre-B 是下调**、而在早期淋系/T 岛为阳性信号，两者方向相反，是区分淋系分支的实用轴[r1]

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **为何是单页而非三段各建页**：三段为一条连续体，本文未给出可稳定切分的簇边界；`parent: b_cell` 表示本连续体覆盖 B 系谱系整体
- **Caveat — 时间学为群体统计**：pre-B 7–8 PCW 可检、成熟 B >9 PCW 出现，为簇级出现时点，非逐细胞时序；**孕周分箱（7–8 / 9–11 / 12–14 / 15–17 PCW）** 经 Harmony 校正，故跨箱比较须以校正后构成为准[r1]
- **Caveat — 频率 ≠ 组织占比**：分选门组成校正已做，但胎儿肝各群比例仍受分选方案影响[r1]
- **Caveat — B 输出为体外条件依赖**：MS5 基质「B/NK-optimised」10 细胞条件的克隆读数；**无基质条件**下红系集落丢失（p<0.01），说明 B 读数同样可能依赖基质支持，不可外推为体内频率[r1]
- **Conflict status**：本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目
- Related: [[b_cell]], [[fetal_liver_hsc_mpp_central_node]], [[fetal_pdc_precursor_mixed_origin]], [[early_lymphoid_t_lymphocyte_gata3]], [[hsc_mpp_gestational_potency_switch_trilineage_decline]], [[hyperion_imaging_mass_cytometry_fetal_liver]]; context [[popescu2019_human_fetal_liver_haematopoiesis]]