---
id: hsc_mpp_gestational_potency_switch_trilineage_decline
type: feature
feature_kind: program
title: Gestational HSC/MPP Potency Switch — Trilineage & Erythroid Colony Decline, B/NK Gain, Progressive G0 Quiescence (<9 PCW = no B output)
aliases: [HSC/MPP gestational potency switch, trimester-dependent HSC output switch, fetal HSC ageing-in-utero, trilineage colony decline, erythroid-to-lymphoid output switch]
modalities: [rna, protein]
key_cells: [fetal_liver_hsc_mpp_central_node, memp_megakaryocyte_erythroid_mast_progenitor, fetal_b_lineage_continuum_preprob_to_b, fetal_nk_ilc_precursor]
---

# Gestational HSC/MPP Potency Switch

> 胎儿肝 HSC/MPP 的**输出能力随孕周发生内源性（intrinsic）改变**：三系克隆与红系克隆频率**下降**、B/NK 生成**上升**，同时 G0 静止化**加深**。作者结论：**trimester-dependent 的 HSC/MPP 潜能变化本身，驱动了胎肝「红系主导 → 淋系/髓系」的输出转换**[r1]。

## Composition / Mapping

- **读出平台**: 单细胞克隆集落实验，**MS5 基质细胞**共培养，配「B/NK 优化」的 **10-cell** 条件；另做**无基质（stroma-free）**对照[r1]
- **Trilineage 集落频率随孕周下降**: 7–8 PCW vs **12–14 PCW, p=0.0041**；7–8 vs **15–17 PCW, p=0.0027**[r1]
- **红系集落频率**: **跨所有阶段下降（p<0.001）**[r1]
- **NK- 与 B-forming 集落**: 随孕周**上升**；**<9 PCW 的 HSC/MPP 基本不产生 B 细胞**（B-incompetent）[r1]
- **基质依赖**: 无基质条件下红系集落丢失（**p<0.01**）⇒ 红系输出须 niche 支持[r1]
- **G0 静止化加深**: flow cytometry 的 **G0 比例（Ki67⁻ DAPI⁻）随孕周升高**（12–14 vs 7–8 PCW, **p=0.0136**）[r1]
- **增殖对比**: 卵黄囊与胎肝前体 `MKI67+` 比例**高于**脐血与成人骨髓 HSC（**p<0.0001**；成人骨髓 p=0.0076）[r1]
- **转录组对应**: 中央 HSC/MPP 节点的 FDG 基底 = **LT-HSC 样**（`CLEC9A`, `HLA-DRA`, `MLLT3` 最高）；pool 内已见**沿全部三支的早期 priming**（lymphoid-primed ST-HSC-like、erythroid-biased Mmp2-like、myeloid-biased Mmp3-like）[r1]
- **胎肝 vs 脐血/成人骨髓的对照基因**: 胎肝 HSC/MPP **↑`HSPA1A`**（蛋白稳态/基因组完整性应激模块）与 **↓`HLA-B`（MHC-I）**；另对比 `ANXA1`、`DUSP1`[r1]

## Cross-modal Behavior

- **RNA (`10x 3' v2` + `SMART-seq2`)**: 潜能差异是**克隆功能读数**，不是单个 marker；转录层只给出 priming 状态（`MLLT3`/`CLEC9A`/`HLA-DRA` 基底 + 三支 priming）[r1]
- **Protein (`FACS/flow`)**: 门控验证——`CD34+ CD38−` 约 **85%** 为 HSC/MPP；`CD34+ CD38− CD45RA+`（MLP 门）**大部分仍是淋巴-primed 的 HSC/MPP**；`CD34+ CD38+` 为下游前体[r1]
- **SCP/SVM 标签验证**: SVM/随机森林在 4,471 个 HVG 中取 48 个可复现簇标签；349 个 SMART-seq2 FACS 门控细胞投影到 10x HSC/MPP + 早期前体的 FDG[r1]
- **功能 vs 转录的解耦警告**: 「trilineage 频率下降」与「priming 簇比例」**不是同一量**——克隆频率反映的是**每细胞输出能力**，不能用簇比例直接替代[r1]

## Specificity & Pitfalls

- **不是「HSC 耗竭」**: 下降的是**三系/红系输出**，同时 G0 比例**上升**（进入更深静止，而非凋亡性丢失）[r1]
- **B-incompetence 是窗口限定**：**<9 PCW** 的 HSC/MPP 基本无 B 输出；**不可**外推为「胎肝 HSC 不产生 B」——9 PCW 后 B 输出上升，且成熟 B 细胞**仅在 9 PCW 后**出现（flow, p<0.0001）[r1]
- **基质条件决定读出**: 无 MS5 基质时红系集落丢失 ⇒ 「红系潜能」结论**绑定于 MS5 条件**；跨研究会因基质/细胞因子组合不同而不可比[r1]
- **cell-number 剂量**: 10-cell 条件的「B/NK 优化」培养基不利于红系，故**不同谱系的频率不可在同一条件下直接互比绝对量**；文中各谱系用各自优化条件[r1]
- **孕周窗是 4 档而非连续**: 7–8 / 9–11 / 12–14 / 15–17 PCW（Harmony 分箱）——不能读出精确转折点[r1]
- **不要与「胚胎→胎儿球蛋白切换」混为同一轴**：本页是**细胞潜能**时间轴，[[fetal_haemoglobin_gower_to_fetal_switch]] 是**同一红系谱系内的基因切换**；两者时间窗重叠但机制独立[r1]
- **FACS 门控 ≠ 纯度**：`CD34+ CD38−` 仅约 85% HSC/MPP；比例统计需按分选门组成做 bootstrap 校正（本文即如此，p<0.05–0.0001）[r1]

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- 相关细胞页: [[fetal_liver_hsc_mpp_central_node]]、[[memp_megakaryocyte_erythroid_mast_progenitor]]、[[fetal_b_lineage_continuum_preprob_to_b]]、[[fetal_nk_ilc_precursor]]
- 相关 context: [[popescu2019_human_fetal_liver_haematopoiesis]]；相关 assay: [[scrna_10x_3p]]
- **与 B 细胞生态位的配对轴**: Kupffer 细胞 `TNFSF13B`（BAFF）随孕周上升 vs HSC/MPP `NFKBIA` 下降（相关，p=0.0245），与 B 输出上升同向[r1]
- **HSC/MPP → B 转换基因**: `SPIB`, `SP100`, `CTSS`[r1]
- **静脉/骨髓对比的来源限制**: 脐血与成人骨髓 HSC 为**外部/平行对照**，非本图谱肝脏臂；跨平台比较限于表达层面[r1]