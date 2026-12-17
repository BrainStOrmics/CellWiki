---
id: apcaf_to_mycaf_2d_culture_plasticity
type: feature
feature_kind: program
title: apCAF → myCAF State Transition in 2D Culture (Loss of MHC-II/Cd74/H2-Ab1/Slpi/Saa3; Gain of myCAF Markers; Pdpn Unchanged)
aliases: [apCAF plasticity, apCAF to myCAF conversion, MHC-II loss in culture, CAF state fluidity]
modalities: [rna, protein]
key_cells: [pdac_caf_apcaf_mhc2_cd74_slpi, pdac_caf_mycaf_acta2_tagln_mmp11, pdac_caf_icaf_il6_cxcl12_has1_agtr1]
---

# apCAF → myCAF State Transition in 2D Culture

> 分选获得的 apCAF 在**2D 单层培养**中迅速**丢失 MHC-II 程序与 apCAF 标记**（`Cd74`, `H2-Ab1`, `Slpi`, `Saa3`），同时**获得 myCAF 标记**（`Acta2`/`Tagln`/…），而 pan-CAF 标记 **`Pdpn` 不变** → apCAF 状态是**环境依赖的、可逆/可转化的**，体外培养的默认归宿是 myCAF[r1]。这解释了为何 apCAF 的 MHC-II 必须在**分选后、培养前**保留（本篇用 MHCII-EGFP 报告鼠）[r1]。

## Composition / Mapping

- **丢失（apCAF 程序）**：`Cd74`, `H2-Ab1`（并 MHC-II 结构基因整体），`Slpi`, `Saa3`[r1]
- **获得（myCAF 程序）**：myCAF 标记（`Acta2`/`Tagln`/`Myl9` 等，见 [[pdac_caf_mycaf_acta2_tagln_mmp11]]）[r1]
- **不变（pan-CAF 骨架）**：**`Pdpn`**（故 PDPN 不是状态标记，是谱系标记）[r1]
- **平行现象（iCAF 侧）**：iCAF 在 **Matrigel + 类器官条件培养基**中可维持，转入 2D 单层则转变为 myofibroblast → iCAF ↔ myCAF 互转（prior work + 本篇整合）[r1]
- **方向性**：apCAF 与 iCAF 的 2D 归宿**同为 myCAF** → myCAF 是培养条件下的汇（sink）[r1]

## Cross-modal Behavior

- **RNA**：转变的读数是**成簇的表达程序翻转**（apCAF 标记 ↓ / myCAF 标记 ↑），而非中间态 → 支持「状态切换」而非「渐变混合簇」[r1]
- **Protein / Reporter**：**MHCII-EGFP（H2-Ab1^tm1Hpl）** 报告鼠给出 MHC-II 的**蛋白层**保留；在无报告鼠的体系中，MHC-Hi 细胞在酶解+培养过程中即已丢失信号 → 且**人侧 apCAF 无独立簇**（混于 iCAF），无法靠簇名分选[r1]
- **Sorting 前提**：CD45−/CD31−/EpCAM−/E-Cadherin− → PDPN+ → **MHCII+ = apCAF**（vs Ly6C+ = iCAF，双阴 = myCAF）；分选策略本身就是状态可塑性的对策[r1]

## Specificity & Pitfalls

- **不可把「培养后 MHC-II 丢失」读作「apCAF 不存在」**：本篇 apCAF 的存在由**原位**证据支撑（RNA ISH `H2-Ab1+Col1a1`、IHC `CD74+PDPN`、IMC `Collagen I+CD74+HLA-DR+` 且 CD45−/epithelial−）[r1]
- **功能 assay 的时序陷阱**：apCAF 与 OTII CD4+ T 细胞的 17 h 共培养（见 [[apcaf_antigen_presentation_without_costimulation]]）依赖培养前仍带 MHC-II 的细胞——若先扩增再共培养，MHC-II 可能已丢失而得到假阴性[r1]
- **`Pdpn` 不变的用途与局限**：不变只证明**谱系未变**（仍是成纤维），**不能**用于判定状态[r1]
- **2D 培养本身是扰动**：本页的转变是**体外**读数；体内是否发生 apCAF → myCAF 转化，本篇未做谱系追踪或时序原位验证[r1]
- **中间态未定义**：`Slpi`/`Saa3` 与 `Acta2`/`Tagln` 是否可共表达（过渡态）未报告定量比例[r1]

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **推论**：apCAF 的状态需**微环境信号持续供给**才能维持（对应 MHC-II 程序受 `Stat1`/IFNγ 驱动，见 [[apcaf_antigen_presentation_without_costimulation]]）[r1]
- **与诱导轴的关系**：apCAF 与 iCAF 在 2D 均汇向 myCAF，与「TGFβ/SMAD2-3 → myCAF」的诱导轴方向一致（见 [[icaf_mycaf_opposing_inducers_il1_stat3_vs_tgfb_smad23]]）[r1]
- **操作要点**：涉及 apCAF 的实验须写明**培养阶段**（是否含 MHC-II 保持条件 / 是否使用 MHCII-EGFP 报告鼠）[r1]
- **本页归属**：单一图谱来源（Elyada 2019）[r1]