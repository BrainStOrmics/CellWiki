---
id: popescu2019_human_fetal_liver_haematopoiesis
type: context
title: Human Fetal Liver Haematopoiesis Atlas (Popescu 2019; 6–17 PCW, 14 livers, 10x 3' v2 + Smart-seq2, skin/kidney/yolk sac comparators)
species: Homo sapiens
tissue: Liver
uberon_id: UBERON:0002107
aliases: [Popescu 2019 fetal liver atlas, Human fetal liver haematopoiesis, FL haematopoiesis atlas, fetal liver 10x atlas]
conditions: [fetal_developmental]
---

# Human Fetal Liver Haematopoiesis Atlas (Popescu 2019)

> 人类**胎儿肝（6–17 post-conception weeks, PCW）**的造血图谱先验池：14 例肝脏、每例 **113,063–138,575 个 QC 通过细胞**（10x Genomics 3′ v2），解析出 **27 个主要细胞状态**；跨 **4 个孕周窗（7–8 / 9–11 / 12–14 / 15–17 PCW）** 用 Harmony 校正[r1]。该窗口覆盖**肝造血 → 骨髓造血**的过渡（肝定植 ~3–4 PCW；骨髓定植 ~11 PCW；~20 PCW 后骨髓主导）[r1]。

## Spatial Compartments

- **Sinusoid lumen / 造血岛**: 造血细胞分布于**肝窦内**以及**肝细胞聚集灶周围**；8 与 15 PCW 的 Hyperion 成像质谱流式（[[hyperion_imaging_mass_cytometry_fetal_liver]]）显示 `CD68+` 窦内巨噬细胞被 `GYPA+` 红系细胞环绕[r1]
- **Erythroblastic island（红系岛）niche**: `VCAM1+ CD68+` 肝巨噬细胞（[[vcam1_erythroblastic_island_macrophage]]）与早/中期 [[erythroblast_fetal_haemoglobin_switch]] 通过 `VCAM1–ITGA4(CD49d)`、ITGB1、SIGLEC1、ICAM4、SPN 互作；8 PCW 连续切片 IHC 见 `VCAM1+` 巨噬细胞紧邻 `CD49d+ GYPA+` 细胞[r1]
- **Haematopoietic islands / 肝细胞聚集体周围**: 造血细胞与 [[hepatocyte]] 聚集体相邻；**lobule 与 portal triad 结构此时尚未成形**（胎儿肝为造血器官而非代谢器官）[r1]
- **Bile duct（标记于 Hyperion 图像）**: 8 与 15 PCW 图像中胆管被标出，作为定位参考[r1]
- **Sinusoid 内 B 细胞生态位**: Kupffer 细胞 `TNFSF13B (BAFF)` 随孕周上升，HSC/MPP `NFKBIA` 下降，两者相关（p=0.0245）[r1]

## Cell Roster

### fetal_dominant_haematopoietic_window (6–17 PCW)
- **HSC / multipotent progenitor**: [[fetal_liver_hsc_mpp_central_node]]（FDG 基底 = LT-HSC 样，`CLEC9A+ HLA-DRA+ MLLT3-hi`；含 LT-HSC、lymphoid-primed ST-HSC-like、erythroid-biased Mmp2-like、myeloid-biased Mmp3-like）[r1]
- **MEMP axis**: [[memp_megakaryocyte_erythroid_mast_progenitor]]（PAGA 上位于 HSC/MPP 下游；亦见于皮肤、肾、卵黄囊）[r1]
  - **Erythroid**: [[erythroblast_fetal_haemoglobin_switch]]（early/mid/late；`GYPA+`）[r1]
  - **Megakaryocyte / mast**: 巨核与**低颗粒（hypogranular）**肥大细胞（Giemsa cytospin）；卵黄囊亦见肥大细胞[r1]
- **B-lineage continuum**: [[fetal_b_lineage_continuum_preprob_to_b]]（pre pro-B `CD34+ SPINK2+ IGLL1+` → pro-B/pre-B `MS4A1+ CD79B+ DNTT+` → mature B）[r1]
- **NK / ILC**: [[fetal_nk_ilc_precursor]]（`KIT+ KLRB1+ IL7R+ RORC+`；与 NK 共起源）；NK 为 `NCAM1+ CD7+ IL2RB+ CD3E+`[r1]
- **Early lymphoid / T**: [[early_lymphoid_t_lymphocyte_gata3]]（7–8 PCW `GATA3+ KLRB1+ CD3D+ CD7+ JCHAIN+` pre-thymic；12–14 PCW `TRDC/TRAC+` 而无 `GZMB/PRF1`；15–17 PCW `TRDC` 消失）[r1]
- **Myeloid**: [[fetal_neutrophil_myeloid_progenitor]]（`CD34+ SPINK2+ AZU1+ PRTN3+ ELANE+ MPO+ LYZ+`）为三条 HSC/MPP 中间体之一（另有单核前体、DC 前体）[r1]
- **DC**: [[fetal_dc1_dc2_clec9a_aoah]]（肝 DC1 `CLEC9A+`、肝 DC2 `AOAH+`；DC 模块 `CLEC11A/BATF3/ID2`）[r1]
- **pDC**: [[fetal_pdc_precursor_mixed_origin]]（**混合谱系来源**：从 early myeloid precursor 与 pre pro-B 双向上游分叉）[r1]
- **Macrophage / mono**: [[vcam1_erythroblastic_island_macrophage]]（`VCAM1+ CD68+`，Kupffer-related，`F13A1−`）；单核细胞自 7 PCW 出现于肝与非淋巴组织[r1]
- **Stroma / parenchyma（注释极弱）**: [[hepatocyte]] **在 droplet 数据中代表性严重不足**（脆弱、MT 基因高），见 [[fetal_liver_granulocyte_absence_caveat]][r1]

### gestational_windows (7–8 / 9–11 / 12–14 / 15–17 PCW)
- **7–8 PCW**: 红系占绝对主导；pre-B 可检出但**成熟 B 细胞尚未出现**（<9 PCW）[r1]
- **9–11 → 12–14 PCW**: 成熟 B 细胞出现；B 细胞频率随孕周上升（flow cytometry, p<0.0001）；`TRDC+` 细胞出现[r1]
- **15–17 PCW**: `TRDC` 缺失（γδ→αβ 连续胸腺播种）；NK-/B-forming 克隆增多；G0 比例升高[r1]
- **Potency switch**: 见 [[hsc_mpp_gestational_potency_switch_trilineage_decline]]（三系克隆下降、红系克隆下降、B/NK 克隆上升、G0 静止化加深）[r1]

### comparator_tissues (NLT; 7–17 PCW)
- **Fetal skin (n=7, 54,690 cells)**: 存在 MEMP（`MYL4+ MKI67+`）与早幼红细胞基因；**血管内与血管外均有 `GYPA+` 有核红系细胞**，见 [[extramedullary_erythropoiesis_fetal_skin]]；巨噬细胞 `F13A1+ CD163+ RNASE1+`；DC1 `S100A4+`；DC2 `CD1C+ S100B+ FCER1A+ CD83+`[r1]
- **Fetal kidney (n=3, 9,643 cells)**: 存在 MEMP，但**完全无红系细胞**；巨噬细胞 `CD14+`；DC2 `CLEC10A+`；NK/ILC 前体获得 `XCL1/CXCL8/GNLY`（`TXNIP` 与肝不同）[r1]
- **Yolk sac (n=3, 10,071 cells, 2–3 PCW)**: 胚胎期 `HBZ/HBE1`（Gower 1/2）主导；含肥大细胞；`MKI67+` 高增殖[r1]
- **Decidua / placenta (n=11 / 5)**: 比较用非淋巴组织臂[r1]
- **NLT 共性**: 有 pro-B/pre-B/B，但**无 HSC/MPP 与 pre pro-B** ⇒ 支持「肝/卵黄囊播种后在位成熟」模型；**pDC 转录组跨组织无显著差异**，而**巨噬细胞高度组织特异**（掩盖本体来源）[r1]
- **NLT NK/ILC 前体**: 缺乏成熟表型，但获得 `XCL1/CXCL8/GNLY` 趋化/杀伤成熟程序[r1]

## Annotation Pitfalls

- **成熟粒细胞系缺席是生物学事实，不是技术缺陷**：肝内无中性粒/嗜碱/嗜酸粒细胞，与骨髓粒细胞生成更晚的发生时序一致（`fetal_neutrophil_myeloid_progenitor` 只是前体）——详见 [[fetal_liver_granulocyte_absence_caveat]][r1]
- **肝细胞被系统性低估是技术缺陷**：[[hepatocyte]] 大而脆弱且 MT 高，droplet 数据中代表性远低于原位成像；Hyperion IMC 与 scRNA 的组成**不可对齐**——详见 [[fetal_liver_granulocyte_absence_caveat]][r1]
- **巨噬细胞的本体来源被组织印记掩盖**：肝 `VCAM1+` vs 皮肤 `F13A1+ CD163+ RNASE1+` vs 肾 `CD14+`；**不可跨组织搬运巨噬细胞 marker 判型**[r1]
- **pDC 是唯一「跨组织无差异」的髓系亚群**，故其**来源**（混合淋巴/髓系）不能由组织特异 marker 推断，须靠轨迹/PAGA[r1]
- **单细胞 vs 双细胞比例差**：单细胞与双细胞（doublet）在细胞类型比例上显著不同（p=0.0194）——直接影响**巨噬细胞–红系细胞共识别**（红系岛双联体）[r1]
- **FACS 门控不是纯度保证**：`CD34+ CD38−` 门约 85% HSC/MPP；`CD34+ CD38− CD45RA+` MLP 门**也**主要是（淋巴primed 的）HSC/MPP；`CD34+ CD38+` 才是下游前体[r1]
- **孕周窗批次**：Harmony 按 4 个孕周类校正；但仍须注意**组成比例随孕周改变**（见 potency switch），跨窗比较时不要当作技术批次[r1]
- **`F13A1` / `VCAM1` 是组织轴而非谱系轴**：同一巨噬细胞谱系的组织印记；不要把 `F13A1−` 读作「非巨噬细胞」[r1]
- **肝细胞–造血细胞邻接为解剖事实**：胎肝 lobule/门管区未成形，故**不可套用成人肝 zonation 术语**（对照 [[aizarani2019_human_liver_atlas]] 与 [[hepatocyte_lsec_cozonation_scavenger_module]]）

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **主平台**: 14 例 FL 均做 10x Genomics 3′ v2（每例 113,063–138,575 QC 通过细胞）[r1]；**SMART-seq2**（1,206 板上分选细胞，n=2）作全长与形态学验证；349 个 SMART-seq2 FACS 门控细胞投影到 10x HSC/MPP + 早期前体 FDG 上验证跨平台一致性[r1]
- **孕周判定**: ≤8 PCW 用 Carnegie 标准；>8 PCW 用足/跟-膝长度；全部样本经 QF-PCR 确认为核型正常[r1]
- **分析工具链**: Harmony（4 个孕周窗批次校正）；**PAGA + force-directed graph (FDG) + diffusion map/pseudotime**；**CellPhoneDB v2** 配受体推断；SVM/随机森林标签验证（4,471 HVG 中取 48）[r1]
- **细胞周期**: FACS + Ki67/DAPI flow；“MKI67/cell-cycle 验证”在 NLT 一并做了[r1]
- **空间/形态验证层**: **Hyperion 成像质谱流式**（8 与 15 PCW，见 [[hyperion_imaging_mass_cytometry_fetal_liver]]）；IHC（VCAM1、ITGA4/CD49d、GYPA、CD68、CD34）；**light-sheet 荧光显微**（5、7、11 PCW 胚胎）；**ImageStream** 红系–巨噬双联体成像[r1]
- **统计口径**: 细胞类型频率用 negative binomial regression + bootstrap 校正 FACS 分选门组成；肝组成按 CD45+/CD45− 分选比例校正（p<0.05–0.0001）；100-cell mini-bulk RNA-seq 作独立验证[r1]
- **母源细胞剔除**: WGS + `XIST`/`RPS4Y1` 判定母源 vs 胎儿细胞[r1]
- **转化锚点**: **354 个 IUIS 先天性免疫缺陷基因中有 315 个**在本肝数据集中检出，且**信息密度最高的是 early lymphoid/T-lymphocyte 簇** —— 为儿科免疫缺陷、白血病与贫血提供参考蓝图[r1]
- 与既有 [[aizarani2019_human_liver_atlas]] **不可直接合并**：后者为**成人非患病肝**、plate-based mCEL-Seq2、以 zonation 为组织原则；本页为**胎儿肝**、droplet 10x、以造血层级为组织原则；两页共享 [[hepatocyte]]、[[kupffer_cell_cd163_vsig4]] 等实体但**标记面板与比例口径不可互替**[r1]
- **Conflict status**: 本批单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突（`kupffer_cell_cd163_vsig4` 已有「异质亚群」记录与本页 `VCAM1+` EI 巨噬细胞为**补充**而非矛盾），故未在 `contradictions.md` 登记新条目。
- 相关特征页: [[hsc_mpp_gestational_potency_switch_trilineage_decline]]、[[fetal_haemoglobin_gower_to_fetal_switch]]、[[extramedullary_erythropoiesis_fetal_skin]]、[[fetal_liver_granulocyte_absence_caveat]]；相关 assay: [[hyperion_imaging_mass_cytometry_fetal_liver]]、[[scrna_10x_3p]]