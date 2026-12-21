---
id: icaf_mycaf_opposing_inducers_il1_stat3_vs_tgfb_smad23
type: feature
feature_kind: program
title: Opposing CAF State Inducers — IL-1/JAK-STAT3 → iCAF vs TGFβ/SMAD2-3 → myCAF
aliases: [iCAF vs myCAF opposing inducers, IL-1 STAT3 iCAF / TGFβ SMAD23 myCAF axis, CAF state induction axis]
modalities: [rna, chromatin]
key_cells: [pdac_caf_icaf_il6_cxcl12_has1_agtr1, pdac_caf_mycaf_acta2_tagln_mmp11, pdac_caf_apcaf_mhc2_cd74_slpi]
---

# Opposing CAF State Inducers — IL-1/JAK-STAT3 → iCAF vs TGFβ/SMAD2-3 → myCAF

> PDAC 中两种 CAF 状态的**微环境诱导因子互为反向**：**IL-1 → JAK-STAT3** 驱动 **iCAF**（炎症/趋化因子型）；**TGFβ → SMAD2/3** 驱动 **myCAF**（收缩/ECM 型）[r1]。该轴解释了 iCAF（远离癌细胞、desmoplastic 区）与 myCAF（紧邻癌细胞、peritumoral 区）的**空间极化**[r1]。

## Composition / Mapping

- **iCAF 端（IL-1/JAK-STAT3）**
  - 输出基因：`IL6`, `IL8`, `CXCL1`, `CXCL2`, `CCL2`, `CXCL12`, `PDGFRA`, `CFD`, `LMNA`, `DPT`, `HAS1`, `HAS2`, `AGTR1`（小鼠另 `Clec3b`, `Il6`, `Cxcl1`, `Ly6c1`, `Has1`, `Col14a1`）[r1]
  - Master regulators（ARACNe → VIPER/msVIPER，silhouette >0.36 人 / >0.3 鼠）：`IL1R1`, `STAT3`, `NF-κB`, `IL6`, `CCL2`, `EBF2`, `XBP1`, `CD74`, `FCGRT`, `HIF1α`, `NFE2L2`(Nrf2), `SOD2`, `AGTR1`, `CD34`；小鼠 `IL6`, `Ly6C1`[r1]
  - Pathway：IFNγ response、TNF/NF-κB、IL2/STAT5、**IL6/JAK/STAT3**、complement；小鼠 JAK/STAT、cytokine-receptor、coagulation[r1]
- **myCAF 端（TGFβ/SMAD2-3）**
  - 输出基因：`ACTA2`(αSMA), `TAGLN`, `MYL9`, `TPM1`, `TPM2`, `MMP11`, `POSTN`, `HOPX`（小鼠另 `Igfbp3`, `Thy1`, `Col12a1`, `Thbs2`, `Pdgfrβ`）[r1]
  - Master regulators：`TGFB1`, `SMAD2`, `TGFBR2`/`TGFBR3`, `TWIST1`, `ZEB1`, `SNAI1`, `SOX4`, `WNT2`, `WNT5A`；小鼠 `Heyl`, `Smad2`, `Snai1`, `Twist2`, `Pdgfrβ`, myosins[r1]
  - Pathway：平滑肌收缩、focal adhesion、ECM organization、collagen formation（人）；EMT、myogenesis、ECM-receptor interaction（鼠）[r1]
- **交叉反馈**：人 iCAF 亦显示 **TGFBR2/TGFBR3 活性升高**（与其自身 SMAD2/3 极性相反），作者读作**负反馈**而非「iCAF 由 TGFβ 驱动」[r1]

## Cross-modal Behavior

- **RNA**：两侧 master regulator 活性为**反向**（`STAT3`/`IL1R1`/`NF-κB` vs `SMAD2`/`TGFB1`），此为 ARACNe 网络推断（200 bootstraps）+ VIPER 活性层读数，**非基因表达的简单高低**[r1]
- **Chromatin（本页无）**：Elyada 2019 未纳入 scATAC；本页轴线的染色质层证据未提供[r1]
- **蛋白/表面门控**：PDPN+ 内 **Ly6C+ = iCAF**、**MHCII+ = apCAF**、**MHCII/Ly6C 双阴 = myCAF** → 分选层与转录组状态的对应关系[r1]
- **互转实验（prior + 本篇整合）**：iCAF 在 Matrigel + 类器官条件培养基中维持，转到 2D 单层后转变为 myofibroblast（iCAF ↔ myCAF 互转）；本篇 apCAF → myCAF 的 2D 转化与之并行（见 [[apcaf_to_mycaf_2d_culture_plasticity]]）[r1]

## Specificity & Pitfalls

- **因果 vs 相关**：IL-1 → STAT3 与 TGFβ → SMAD2/3 的**方向性**来自 ARACNe/VIPER 活性推断 + 已有文献的体外诱导，本篇 scRNA 数据本身只给「两种状态的活性对立」；「IL-1 直接诱导 iCAF」的定论性一步需体外 IL-1 阻断/加药验证[r1]
- **负反馈的歧义**：人 iCAF 的 `TGFBR2/TGFBR3` 活性升高**不能**读作「iCAF 由 TGFβ 诱导」——作者明确作为负反馈假说提出[r1]
- **apCAF 不在此二元轴内**：apCAF 由 `Stat1`（IFNγ）与 MHC-II master regulator 定义，与 IL-1/STAT3 轴并列但不同（见 [[apcaf_antigen_presentation_without_costimulation]]）[r1]
- **物种差异**：鼠 master regulator 列表含 `Heyl`, `Twist2`, `Pdgfrb` 等人侧未列项；人侧含 `WNT2/WNT5A` 鼠侧未列 → 跨物种不可逐项互换[r1]
- **治疗学误读**：iCAF 的 `AGTR1`（氯沙坦 target）+ `HAS1/HAS2`（透明质酸合成 → 固体应力）是**细胞靶点假说**，非疗效数据[r1]

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **空间对应**：iCAF 位于**远离癌细胞**的 desmoplastic 区，myCAF **紧邻癌细胞**（peritumoral）→ 诱导因子的局部梯度（IL-1 vs TGFβ）与定位一致[r1]
- **占比（鼠 PDPN+ CAF）**：iCAF 44.4%、myCAF 45.3%、apCAF 10.3%（20 例 KPC 肿瘤）[r1]
- **本页归属**：单一图谱来源（Elyada 2019）[r1]；无跨文献冲突记录