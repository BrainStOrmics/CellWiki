---
id: fetal_haemoglobin_gower_to_fetal_switch
type: feature
feature_kind: program
title: Haemoglobin Chain Temporal Switch — Gower 1/2 (HBZ, HBE1) Yolk Sac → Fetal HBA1/HBG2 in Liver
aliases: [Gower to fetal haemoglobin switch, embryonic-to-fetal globin switch, HBZ HBE1 to HBA1 HBG2, globin developmental clock]
modalities: [rna]
key_cells: [erythroblast_fetal_haemoglobin_switch]
---

# Haemoglobin Chain Temporal Switch (Gower → Fetal)

> 红系谱系内的**球蛋白链时间切换**：**卵黄囊**以胚胎期 **Gower 1（`HBZ`/`HBE1`）** 与 **Gower 2（`HBE1`/`HBA1`）** 为主，**胎肝**转为胎儿型 **`HBA1`/`HBG2`**。本文把它作为**红系分期的时间钟**跨肝、皮肤、卵黄囊三个红系谱系使用[r1]。

## Composition / Mapping

- **胚胎期（Gower 1）**: `HBZ`（ζ 链）+ `HBE1`（ε 链）——**卵黄囊（2–3 PCW）**红系主导[r1]
- **胚胎期（Gower 2）**: `HBE1` + `HBA1`（α 链）[r1]
- **胎儿期**: `HBA1` + `HBG2`（Gγ 链）——**胎肝**红系主导（6–17 PCW）[r1]
- **分期用途**: erythroid 谱系的 early → mid → late 排序即借球蛋白切换作图（globin dot plots across liver / skin / yolk sac）[r1]
- **对照证据**: 卵黄囊（n=3, 10,071 cells, 2–3 PCW）与胎肝（n=14）的红系谱系在 globin 组合上**系统不同**，切换方向一致[r1]

## Cross-modal Behavior

- **仅 RNA（10x 3′ v2 + SMART-seq2）**: 本页的切换完全基于转录层 dot plot；本文**未做蛋白层**（无 HBB/HBG 抗体 panel、无 IMC 球蛋白通道）[r1]
- **与形态学正交**: `GYPA+`（IHC / IMC）标记红系**身份**，但**不区分**其 globin 时相；时相判定必须回落 RNA[r1]
- **跨组织可复用**: 同一 globin 切换被同时用于肝、皮肤（[[extramedullary_erythropoiesis_fetal_skin]]）与卵黄囊红系分期，因此可作**跨组织发育时钟**[r1]
- **与 Hyperion IMC 的分工**: IMC（[[hyperion_imaging_mass_cytometry_fetal_liver]]）只给 `GYPA` 蛋白定位，**不能**给 globin 时相——空间层面不能替代 globin 分期[r1]

## Specificity & Pitfalls

- **不是「成人 β-珠蛋白」窗口**: 本页止于 **`HBG2`（胎儿型）**。成人型 `HBB`（β 链）切换在本图谱窗口（≤17 PCW）**未被刻画**，不得据本页推断 β-switch 时点[r1]
- **3′ scRNA-seq 定量 globin 的风险**: 球蛋白是组织内最高丰度转录本之一，**ambient RNA** 易污染非红系簇（对照 [[ambient_rna_contamination]]）；不得用 `HBZ/HBE1/HBA1/HBG2` 的散点信号单独判红系身份——须配 `GYPA`/红系 TF（`TAL1`/`KLF1`）[r1]
- **`HBA1` 两端都出现**: α 链在 **Gower 2 与胎儿型中均出现** ⇒ **不能用 `HBA1` 单独判定时相**，须以 `HBZ`/`HBE1`（胚胎）vs `HBG2`（胎儿）的对立组合判[r1]
- **孕周 vs 组织两个轴耦合**: 卵黄囊样本本身也更早（2–3 PCW）⇒ 「卵黄囊 = 胚胎 globin」同时携带**组织**与**孕周**两个变量，本图谱未完全解耦；不要把 switch 全部归因于组织来源[r1]
- **红系分期 ≠ 细胞状态拆分**: 早/中/晚红细胞是**连续成熟**（见 [[erythroblast_fetal_haemoglobin_switch]]），globin 组合是分期读出，不足以支持三个独立 `cell_type`[r1]
- **靶向 panel 陷阱**: 若 assay 的 globin 通道被过滤（如用于去除 ambient 的排除列表），该 switch 将不可见——使用前须确认 globin 未被 QC 剔除[r1]

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- 相关细胞页: [[erythroblast_fetal_haemoglobin_switch]]；相关 context: [[popescu2019_human_fetal_liver_haematopoiesis]]
- 相关特征页: [[extramedullary_erythropoiesis_fetal_skin]]；相关 assay: [[hyperion_imaging_mass_cytometry_fetal_liver]]、[[scrna_10x_3p]]
- **红系谱系共用模块（同期）**: 红系 `TAL1`, `KLF1`；巨核 `F11R`, `PBX1`, `MEIS1`；肥大 `HES1` —— 三者共享上游 [[memp_megakaryocyte_erythroid_mast_progenitor]][r1]