---
id: myofibroblast_terminal_differentiation_convergence
type: feature
feature_kind: program
title: "Myofibroblast Convergence: Dual Precursor Streams (Progenitor & Pericyte) to Terminal c04-LRRC15"
aliases: [Myofibroblast convergence model, Dual precursor stream myofibroblast, c04 convergence, Progenitor-pericyte convergence]
modalities: [rna, protein, spatial]
key_cells: [mycaf_lrrc15_terminal, mycaf_hopx_pericyte_derived, mycaf_sfrp2_intermediate, icaf_mmp1_inflammatory_myof]
---

# Myofibroblast Convergence: Dual Precursor Streams → Terminal c04-LRRC15

> 跨组织成纤维细胞图谱提出的**肌纤维母细胞分化终点收敛模型**：4 个 myofibroblast 簇（c04-LRRC15, c11-HOPX, c16-SFRP2, c19-MMP1）共享高 myofibroblast 特征，且 **TGFβ 与 WNT 通路评分沿分化进程递增、于 c04 达峰**。RNA velocity / PAGA / CellRank 支持**两条前体流汇入同一终末态 c04-LRRC15**。

## Composition / Mapping

| Stream | 起点 | 中间态 | 终点 | 主导组织 |
|---|---|---|---|---|
| **Progenitor-derived** | [[fibroblast_pi16_progenitor]] (c05) / [[fibroblast_col15a1_progenitor]] (c03) | [[mycaf_sfrp2_intermediate]] (c16-SFRP2) | [[mycaf_lrrc15_terminal]] (c04) | 祖细胞富集组织：**乳腺、肺** |
| **Pericyte-derived** | `c08-RGS5` pericyte | `c09-CTNNB1`（myofibroblast-like）与 [[mycaf_hopx_pericyte_derived]] (c11-HOPX) | [[mycaf_lrrc15_terminal]] (c04) | 周细胞富集组织：**胰腺（c11）、肝（c09）** |
| **Inflammatory diversion** | c03 / c05 progenitor | — | [[icaf_mmp1_inflammatory_myof]] (c19-MMP1) | 炎症倾向组织：**结肠、皮肤** |

- **通路梯度**：`TGFβ` 与 `WNT` 评分由前体向 c04 递增，并在 **c04 达峰值**[r1]。
- **Regulon 互通**：[[mycaf_hopx_pericyte_derived]] (c11) 与 [[mycaf_lrrc15_terminal]] (c04) **共享 `LEF1` / `CREB3L1` regulon**，与 WNT 耦联的过渡一致[r1]。

## Cross-modal Behavior

- **RNA (`10x scRNA-seq`)**：RNA velocity 与 PAGA 拓扑支持双流汇聚；**CellRank** 赋予 c04 为吸收态（terminal state）的高吸收概率[r1]。
- **Protein in situ (`mIHC`)**：**MCAM+ PDGFRβ+ 周细胞**（血管周）与 **MCAM+ LRRC15+ 成纤维细胞**（肿瘤区，白色星号标注）共同出现，原位支持周细胞起源[r1]。
- **Spatial (`10x Visium`)**：c04-LRRC15 位于肿瘤核心区（CM6 生态位，与 [[spp1_macrophage]] 紧邻）；见 [[fibroblast_cellular_module_cm6_immune_excluded]][r1]。
- **配体输入 (`NicheNet`)**：**TGFB1** 是所有 myofibroblast 的最高位刺激配体；**SPP1**（巨噬细胞来源）是 c04/c11 的首位配体；**IL1B** 是 c16 的首位配体；**IFNA1/IFNG/TNF** 为 c19 专属[r1]。
- **扰动证据（体外）**：TGFB1 驱动 progenitor→myofibroblast；**IL1β + TGFβ** 驱动 c05→c16；`CXCL12 / IL6 / LIF` 维持祖细胞态；`TNFα / IL1α` 将祖细胞转向 iCAF[r1]。

## Specificity & Pitfalls

- **纯计算谱系推断，无体内示踪**：velocity / PAGA / CellRank 支持但**未做 in vivo lineage tracing**；「周细胞起源」应视为强候选而非定论[r1]。
- **BBKNN 嵌入的几何限制**：整合采用 BBKNN 邻域配对，簇间距离不可直接读作分化距离；速度/拓扑结论依赖图结构而非欧氏距离[r1]。
- **`LEF1`/`CREB3L1` 共享 ≠ 同一前体**：共享 regulon 可由同一条 WNT 信号通路独立激活产生，不能单独证明谱系同一[r1]。
- **组织混杂解释**：「祖细胞流主导乳腺/肺、周细胞流主导胰腺/肝」是**组织组成的镜像**——组织内 c05 与 c08 的本底比例本身就不同，不能直接读出「组织特异的分化偏好」[r1]。
- **c19 不是 c04 的中途站**：结肠/皮肤中 IFN+TGFβ 把祖细胞分流到 c19-MMP1，为**旁支**而非终末态，见 [[mycaf_lrrc15_terminal]] 以外的独立生态位 [[fibroblast_cellular_module_cm7_immunosuppressive]]。
- **TGFβ / WNT 评分为转录组特征分数**，非通路活性直接测量；无 phospho-SMAD2 等蛋白层面验证[r1]。

## Notes

- 与既有 myCAF 概念对照：c04-LRRC15 的 `FAP/COL10A1/MMP11/ADAM12` 核心与 [[mycaf_mmp11_tgfb_source]]（PDAC 语境下的 `F01_myCAF-MMP11`）部分重叠 —— 见 [[cross_tissue_human_fibroblast_atlas_gao2024]]。
- **c04 master regulon**（跨组织保守）：`SOX4`, `GLIS2`, `STAT2`, `CREB3L1`, `TEAD1`（+ `TWIST1`, `TCF12`, `ETV6`, `ZNF281`）；靶基因 `FAP`, `LRRC15`, `COL1A1`, `CDH11`, `INHBA`, `SULF1`, `RUNX1`, `KIF26B`, `AEBP1`。`SOX4` 经 SWI/SNF 染色质重塑发挥作用；`CREB3L1` 驱动系统性硬化样 myofibroblast 成熟[r1]。
- **亚簇特异 TF**：c11 — `GBX2`, `SOX4hi`；c16 — `NFIA/NFIB/FOXP2hi`；c19 — `ETS2`, `TGIF1`, `HIF1A`；c04 — `FOXP1`, `LEF1`, `CREB3L1`, `GLI2`, `GLIS2`[r1]。
- **下游后果**：c04 的终末化同时带来最差预后（泛癌 HR 1.46）与免疫排除表型 —— 见 [[progenitor_vs_myofibroblast_proportion_prognosis]]。
- 语境页：[[cross_tissue_human_fibroblast_atlas_gao2024]]。

## References

- [r1] Gao, Y., et al. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8