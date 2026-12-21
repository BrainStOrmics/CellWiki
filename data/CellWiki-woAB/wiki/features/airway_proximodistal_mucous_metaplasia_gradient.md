---
id: airway_proximodistal_mucous_metaplasia_gradient
type: feature
feature_kind: program
title: Airway Proximodistal Mucous Metaplasia Gradient (distal club Muc5b / Notch2 / Il13ra1; IL-13 -> Muc5ac+ goblet cells)
aliases: [Proximodistal mucous gradient, Distal club mucous metaplasia program, Muc5b-Notch2-Il13ra1 axis]
modalities: [rna, spatial]
key_cells: [airway_club_cell, airway_goblet1_tff2_muc5b, airway_hillock_krt13_squamous]
---

# Airway Proximodistal Mucous Metaplasia Gradient

> 程序级 feature：**近端 vs 远端的 club 异质性**构成一条**黏液化生易感性梯度**。全长板法 scRNA-seq（FDR<0.05 LRT）给出 **105 个 distal vs proximal 的 club 细胞 DEG**；远端富集 `Muc5b`、`Notch2`、`Il13ra1`，并对应 **IL-13 刺激下更强的 `Muc5ac+` goblet 化生**[r1]。

## Composition / Mapping

- **DEG 规模**: club 细胞 **105 个** 远端 vs 近端差异基因（全长板法，FDR<0.05，LRT）[r1]
- **远端富集三联（黏液化生介质）**: `Muc5b`、`Notch2`、`Il13ra1` —— `Il13ra1` 是 IL-13 受体链，构成「远端更易被 IL-13 命中」的分子解释[r1]
- **近端–远端轴线在 PCA 上**：17,700 个 Pulse-Seq club 细胞的 **PC-2** 捕获近远端异质性，且该轴**与 hillock 基因模块共载（co-loaded）**[r1] —— 即「远端性」与「hillock 模块」在同一主成分上部分重叠，两者不可当作彼此独立的轴。
- **与 hillock 模块的关系**: PC-1 = basal→club 分化轴；PC-2 = 近远端 + hillock 模块[r1]

## Cross-modal Behavior

- **RNA（全长板法 scRNA）**: 近端/远端分别取材的 301 细胞用于 DEG 调用（FDR<0.05 LRT）；全长平台为低丰度比较提供深度[r1]
- **RNA（3′ droplet / Pulse-Seq）**: PC-2 在 Pulse-Seq 17,700 club 细胞上重现该轴 —— 与板法 DEG 正交[r1]
- **Functional（ALI 培养 + IL-13）**: IL-13 刺激远端 vs 近端 ALI 培养，`Foxj1-GFP+` 门内 `Muc5ac+` goblet 细胞分化在**远端更强**（定量比较，n=6 小鼠，4 条件，Tukey HSD）[r1]
- **Spatial**: 区域轴以**取材片段**（近端 / 远端气管）定义，非原位成像坐标 —— 无 Visium/smFISH 空间转录组读数[r1]

## Specificity & Pitfalls

- **「远端性」不是二分标签**：本轴是连续变量，注释宜记为 `niche:`/区域坐标而非硬切（参见 [[human_lung_cell_atlas_travaglini2020]] 对人侧近–远端基底的同类处理）[r1]。
- **`Muc5b` 的细胞归属**: `Muc5b` 是**远端 club** 的富集基因，也是 [[airway_goblet1_tff2_muc5b]] 的 marker —— 跨细胞类型共用，不可单凭 `Muc5b+` 判 goblet[r1]。
- **`Notch2` 非特异**：Notch 通路参与 club 命运决定（`Nfia` 受 Notch 调控，FDR<0.01 LRT）；`Notch2` 富集只是区域标志，不是分化状态判据[r1]。
- **IL-13 为体外刺激**：化生梯度在 ALI 培养中被量化；**体内** 过敏性气道炎症是否遵循同一梯度、以及是否依赖 `Il13ra1` 剂量，本文未做体内阻断[r1]。
- **PC-2 共载 caveat**：把 PC-2 读作「纯近远端轴」会同时带入 hillock 模块的贡献；讨论近远端时须与 [[airway_hillock_squamous_turnover_program]] 交叉核对[r1]。
- **`Krt8/Krt2` 不可用于区分路径**：该组合无法区分 canonical `DC1/2`（k=555）与 hillock `DC2/3`（k=1,908）路径[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **上游页面**: [[airway_club_cell]]（细胞身份）、[[montoro2018_mouse_tracheal_airway_epithelium_atlas]]（context）；相关程序页：[[airway_hillock_squamous_turnover_program]]。
- **未建页的关联基因**: `Nfia` = 第一个 club 富集 TF（FDR<0.01 LRT，Notch 调控）；`Muc5ac` 为 goblet 端 readout —— 均存在但未独立建页[r1]。
- **人侧对应**: 人支气管黏液化生相关 GWAS/疾病基因由 [[human_lung_cell_atlas_travaglini2020]] 的疾病–细胞类型映射覆盖；本轴尚无跨物种对齐读数[r1]。