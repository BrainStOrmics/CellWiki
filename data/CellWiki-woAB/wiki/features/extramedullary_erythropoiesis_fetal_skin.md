---
id: extramedullary_erythropoiesis_fetal_skin
type: feature
feature_kind: spatial_niche
title: Extramedullary Erythropoiesis in Fetal Skin (intra- and extra-vascular GYPA+ nucleated erythroid cells; skin MEMP MYL4+ MKI67+)
aliases: [fetal skin erythropoiesis, extrathymic extramedullary erythroid niche, skin MEMP, extravascular GYPA+ fetal skin]
modalities: [rna, spatial, protein]
key_cells: [memp_megakaryocyte_erythroid_mast_progenitor, erythroblast_fetal_haemoglobin_switch]
---

# Extramedullary Erythropoiesis in Fetal Skin

> 胎儿**皮肤**在 5–17 PCW 窗口内含有**血管内与血管外**的 `GYPA+` **有核红系细胞**，并存在表达 `MYL4`、`MKI67` 与早幼红细胞基因的**皮肤 MEMP**。作者据此判定皮肤中存在**生理性在位（in situ）红细胞生成**，而非单纯的**血管内过境（transit）**[r1]。对照：**胎儿肾完全没有红系细胞**，说明该生态位是**组织特异的**，不是 NLT 普遍现象[r1]。

## Composition / Mapping

- **皮肤红系身份**: `GYPA+` 有核细胞；同时出现于**血管内**与**血管外**两处（IHC 连续切片 + light-sheet）[r1]
- **皮肤 MEMP**: `MYL4+`, `MKI67+` + 早幼红细胞基因 —— 与肝 [[memp_megakaryocyte_erythroid_mast_progenitor]] 同源，提示**皮肤内存在上游前体**[r1]
- **皮肤巨噬细胞**: `F13A1+`, `CD163+`, `RNASE1+`（与肝 `VCAM1+` 巨噬细胞成对照）[r1]
- **皮肤 DC**: DC1 `S100A4+`；DC2 `CD1C+ S100B+ FCER1A+ CD83+`（**无**肝 DC2 的 `AOAH+`）[r1]
- **Globin 时相**: 皮肤红系与卵黄囊/肝红系共用 globin 切换，见 [[fetal_haemoglobin_gower_to_fetal_switch]][r1]
- **样本**: 胎儿皮肤 **n=7，54,690 cells**（7–17 PCW）[r1]

## Cross-modal Behavior

- **RNA (`10x 3' v2`)**: 皮肤 MEMP 与红系成熟序列在 droplet 数据中可解析；`MYL4` 与 `MKI67` 是皮肤 MEMP 的两个关键读出[r1]
- **Protein / IHC（8 PCW 连续切片）**: `CD34` 标出血管轮廓，`GYPA` 标红系；**血管内与血管外均见 `GYPA+` 有核细胞**；标尺 100 μm[r1]
- **Light-sheet 荧光显微（5 PCW 手部皮肤）**: 直接显示**血管外 `GYPA+` 细胞**的存在——这是「在位造血」的关键空间证据[r1]
- **细胞周期验证**: NLT 中做 `MKI67`/cell-cycle 验证，支持皮肤内红系为**活跃增殖**而非滞留[r1]
- **与 IMC 的分工**: Hyperion IMC 只用于**胎肝**（8 与 15 PCW，见 [[hyperion_imaging_mass_cytometry_fetal_liver]]）；皮肤**未做** IMC[r1]

## Specificity & Pitfalls

- **「血管内 `GYPA+`」不能证明在位造血**: 仅血管内信号与「经血循环过境的肝源红细胞」完全相容。**血管外 `GYPA+` 细胞 + 皮肤 MEMP（`MYL4+ MKI67+`）二者共同**才支持 in situ 结论[r1]
- **肾脏阴性对照是必须一并引用的一栏**: 若忽略肾（**无**红系细胞），容易把「红系出现在 NLT」误读为普遍规律[r1]
- **巨噬细胞组织印记干扰判读**: 皮肤 `F13A1+` vs 肝 `VCAM1+` —— 不能用肝 VCAM1 EI 巨噬细胞定义去皮肤侧找「红系岛」；皮肤侧没有本文验证的等效 VCAM1+ 伙伴[r1]
- **光片为整胚成像、非定量**: 5 PCW hand skin light-sheet 是定性/定位证据；不得据此给出皮肤红系的**细胞占比**[r1]
- **切片数与样本量限制**: 8 PCW 的 IHC 为**连续切片**（非同一张多重荧光）；「同在血管外」的判读依赖切片配准，存在配准误差[r1]
- **`GYPA` 单基因不足以判红系时相**: 必须配 globin 组合（见 [[fetal_haemoglobin_gower_to_fetal_switch]]）；且 `GYPA` 在裂红/网织红细胞上也有表达[r1]
- **组织 vs 孕周混淆**: 卵黄囊更早、皮肤与肝更晚；「哪里在造血」与「何时在造血」在本图谱中未完全解耦[r1]

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- 相关 context: [[popescu2019_human_fetal_liver_haematopoiesis]]（comparator NLT 臂）
- 相关细胞页: [[memp_megakaryocyte_erythroid_mast_progenitor]]、[[erythroblast_fetal_haemoglobin_switch]]
- **NLT 共性边界**: NLT 有 pro-B/pre-B/B，但**无 HSC/MPP 与 pre pro-B** ⇒ 皮肤红系亦被解释为「由肝/卵黄囊播种后在位成熟」，而非独立的原位 HSC 池[r1]
- **肾侧 NK/ILC 成熟**: NLT 的 NK/ILC 前体获得 `XCL1/CXCL8/GNLY`（皮肤与肾皆见）—— 属**另一条**组织适应轴，不要与红系生态位混为一谈[r1]