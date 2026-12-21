---
id: erythroblast_fetal_haemoglobin_switch
type: cell_identity
granularity: cell_type
title: Fetal Liver Erythroblast Series (early / mid / late; Gower 1/2 → fetal haemoglobin switch)
aliases: [fetal liver erythroblast, FL erythroblast, early erythroblast, mid erythroblast, late erythroblast, nucleated erythroid cell, erythroblastic island erythroid]
cl_id: CL:0000765
parent: memp_megakaryocyte_erythroid_mast_progenitor
confused_with: [memp_megakaryocyte_erythroid_mast_progenitor, vcam1_erythroblastic_island_macrophage]
core_signature:
  rna:
    pos: [GYPA, HBA1, HBG2, KLF1, TAL1, AHSP]
    neg: [CD68, CD34]
  protein:
    pos: [GYPA, CD49d]
    neg: [CD68, CD34]
---

# Fetal Liver Erythroblast Series (early / mid / late)

> 胎儿肝红系终末分化连续体：`early → mid → late` erythroblast 三段，以**血红蛋白链的时序切换**作为发育时钟——卵黄囊以胚胎型 **Gower 1（`HBZ`/`HBE1`）** 与 **Gower 2（`HBE1`/`HBA1`）** 为主，进入肝后转为胎儿型 **`HBA1` + `HBG2`**[r1]。本群表达 `GYPA`（蛋白层亦为 GYPA+），并通过 **ITGA4（CD49d）** 与 [[vcam1_erythroblastic_island_macrophage]] 构成红系造血岛（erythroblastic island, EI）[r1]。

## Contexts

### Homo sapiens · Liver (fetal / 6–17 PCW)
- **RNA** (`10x 3' v2`): +GYPA[r1], +HBA1[r1], +HBG2[r1], +KLF1[r1], +TAL1[r1], +AHSP[r1], -CD68[r1], -CD34[r1]
- **分段**：early / mid / late erythroblast 三段的顺序由球蛋白链表达谱（Gower 1/2 → 胎儿型）与红系规格化模块（`KLF1`、`TAL1`）读出，而非由新的表面 marker 定义[r1]
- **球蛋白时序**：卵黄囊 `HBZ`/`HBE1` 主导 → 肝内 `HBA1`/`HBG2` 主导；切换机制与判读见 [[fetal_haemoglobin_gower_to_fetal_switch]][r1]
- **EI 生态位互作（CellPhoneDB v2，14 例独立样本）**：[[vcam1_erythroblastic_island_macrophage]] 的 **`VCAM1`** 与 early/mid erythroblast 的 **`ITGA4`（CD49d）**、`ITGB1`、`SIGLEC1`、`ICAM4`、`SPN` 构成受体–配体对[r1]
- **原位验证**：8 PCW 肝 IHC 显示 **VCAM1+ 巨噬细胞与 CD49d+ GYPA+ 细胞相邻**；ImageStream 检出 **GYPA+ CD68+ 双体**（erythroblast–macrophage 结合对）[r1]
- **空间**：造血岛位于血窦内及肝细胞聚集体周围；Hyperion IMC（8 / 15 PCW，1 μm/pixel）显示 **CD68+ 血窦巨噬细胞被 GYPA+ 红系细胞环绕**（见 [[hyperion_imaging_mass_cytometry_fetal_liver]]）[r1]
- **流式/单细胞占比**：红系是胎儿肝最大的造血产出之一；含红系集落的克隆频率**随孕周下降**（各期比较 **p<0.001**），与 HSC/MPP 的 B/NK 输出上升互补（见 [[hsc_mpp_gestational_potency_switch_trilineage_decline]]）[r1]

### Homo sapiens · Yolk sac (2–3 PCW)
- **RNA** (`10x 3' v2`): 原始红系以胚胎型球蛋白 **`HBZ` + `HBE1`（Gower 1）/`HBE1` + `HBA1`（Gower 2）** 为主导，是「胚胎 → 胎儿」球蛋白切换的基线臂[r1]

### Homo sapiens · Skin (fetal / extramedullary)
- **RNA + 蛋白** (`10x 3' v2` + IHC): 胎儿皮肤检出 **GYPA+ 有核细胞**，且**同时位于 `CD34+` 血管内与血管外**（8 PCW 连续切片 IHC；5 PCW 手部皮肤 light-sheet）——作者据此判定皮肤存在**生理性原位髓外红细胞生成**，而非纯粹的血管内过路[r1]；上游为皮肤 `MYL4+ MKI67+` MEMP（见 [[extramedullary_erythropoiesis_fetal_skin]]）

### Homo sapiens · Kidney (fetal)
- **RNA** (`10x 3' v2`): **完全无红系细胞**（虽有 MEMP 存在）——「有祖细胞」不等于「有红系产出」[r1]

## Distinguishing

- **vs [[memp_megakaryocyte_erythroid_mast_progenitor]]**: MEMP 以三套规格化模块（`TAL1/KLF1`、`F11R/PBX1/MEIS1`、`HES1`）定义且不含成熟球蛋白；一旦出现球蛋白链谱 + `GYPA`，即为红系母细胞段[r1]
- **vs [[vcam1_erythroblastic_island_macrophage]]**: 后者为 `CD68+ VCAM1+` 血窦巨噬细胞；**ImageStream 的 `GYPA+ CD68+` 双体是红系–巨噬细胞黏附对，不得误注为单一新细胞类型**（singlet vs doublet 的细胞类型比例差异显著，p=0.0194）[r1]
- **vs 循环红细胞 / 网织红细胞**: 本群为**有核**（nucleated）红系前体；皮肤/肝组织中的 GYPA+ 信号在有核细胞上检出，不等于成熟红细胞污染[r1]
- **`GYPA` 单独不足以定段**：早期与晚期母细胞均 GYPA+，分段须结合球蛋白链组合（`HBZ/HBE1` vs `HBA1/HBG2`）与核形态/细胞周期[r1]

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **分段是连续体上的三段**：本文以 early/mid/late 命名而非离散亚型，故不单建三个 `cell_state` 子页；如后续文献给出稳定 marker 分段，再按 `parent` 拆页
- **Caveat — 双体污染**：红系母细胞与 EI 巨噬细胞在液滴中共包裹产生 `GYPA+ CD68+` 双体；分选门（CD45+/CD45−）与双体校正已作，但仍须逐簇检查（p=0.0194 的 singlet/doublet 组成差异）[r1]
- **Caveat — 肝细胞 under-representation**：肝细胞脆弱、MT 高，在 droplet scRNA-seq 中系统性欠代表（属技术性），与「粒细胞缺失」的生物性不同（见 [[fetal_liver_granulocyte_absence_caveat]]）[r1]
- **跨平台**：SMART-seq2 全长短读长可分辨球蛋白链型，是球蛋白切换判断的校验层[r1]
- **Conflict status**：本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目
- Related: [[memp_megakaryocyte_erythroid_mast_progenitor]], [[vcam1_erythroblastic_island_macrophage]], [[fetal_haemoglobin_gower_to_fetal_switch]], [[extramedullary_erythropoiesis_fetal_skin]], [[hyperion_imaging_mass_cytometry_fetal_liver]]; context [[popescu2019_human_fetal_liver_haematopoiesis]]