---
id: samphi_profibrogenic_metagene_module1
type: feature
feature_kind: program
title: SAMΦ Module 1 (PBMC → SAMΦ Activation Program) — SPP1 / LGALS3 / CCL2 / CXCL8 / PDGFB / VEGFA
aliases: [SAMΦ Module 1, SAMphi metagene 1, monocyte-to-SAMphi activation program, scar macrophage pro-fibrogenic metagene]
modalities: [rna]
key_cells: [samphi_scar_associated_macrophage_trem2_cd9, monocyte]
---

# SAMΦ Module 1 (PBMC → SAMΦ Activation Program) — SPP1 / LGALS3 / CCL2 / CXCL8 / PDGFB / VEGFA

> 从**外周血单核细胞（PBMC）→ 瘢痕相关巨噬细胞（SAMΦ）**转变过程中被**显著上调**的基因模块：`SPP1`、`LGALS3`、`CCL2`、`CXCL8`、`PDGFB`、`VEGFA`；功能富集落在**纤维化（fibrosis）**与**血管新生（angiogenesis）**两条本体，与候选转录因子 **HES1** 与 **EGR2** 协同[r1]。这是 [[samphi_scar_associated_macrophage_trem2_cd9]] 的**分泌型功能程序**，也是把「巨噬细胞数量增多」翻译成「基质产出增多」的中间层。

## Composition / Mapping

- **模块成员与功能分工**[r1]：

| 基因 | 本体归属 | 在生态位中的读法 |
|---|---|---|
| `SPP1`（osteopontin） | 纤维化 / 基质 | SAMΦ 核心标志之一；亦为 `SPP1`⁺ 巨噬细胞的共名基因 |
| `LGALS3`（galectin-3） | 纤维化 | 与 `SPP1` 共同构成瘢痕巨噬细胞的分泌标记 |
| `CCL2` | 化学趋化 | 招募 CCDR2⁺ 单核/巨噬细胞，构成**自放大循环** |
| `CXCL8`（IL-8） | 炎症 / 中性粒招募 | 炎症臂分泌产物 |
| **`PDGFB`** | 血管新生 / 基质 | 直接进入 [[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]] 的 `PDGFB`→`PDGFRA` 支 |
| `VEGFA` | 血管新生 | 与 SAEndo 的血管生成程序相对偶 |

- **上下游关系**：Module 1 是**配体供给侧**的程序；其下游受体环节落在 [[sames_scar_associated_mesenchymal_pdgfra]] 上（`TNFSF12`/`PDGFB` → `TNFRSF12A`/`PDGFRA`）。`TNFSF12` 亦出现在 SAMΦ 的特征 metagene 中，但与本 Module 1 的 6 基因清单**分属不同模块清单**，勿合并计数[r1]。
- **候选调控因子**：`HES1` 与 `EGR2` 被列为 SAMΦ 的候选 regulon / TF；`HES1`（Notch 通路 bHLH 下游靶）与 `EGR2`（组织驻留/神经样巨噬程序）的并列提示 Module 1 可能受**多因子协同**而非单一 master TF 驱动——**原文为关联性提示，未做扰动验证**[r1]。
- **轨迹方向**：SAMΦ 为**单核细胞来源、终末分化**；`PBMC → SAMΦ`（或 `cDC`）的转变概率高于 `KC → SAMΦ`，**无 `KC→SAMΦ`、也无 `SAMΦ→KC`**。Module 1 由此是「入瘢痕化」的上程序，而非稳态 KC 的维持程序[r1]。
- **扩张与增殖**：肝硬化中 SAMΦ 的**数目扩张**，且 cycling MP 亚聚类中的 SAMΦ 亚群亦扩张——即「程序上调」与「细胞扩张」**两个轴同时发生**，Module 1 只解释前者[r1]。

## Cross-modal Behavior

- **RNA（`10x 3' scRNA`）**：Module 1 由 PBMC → SAMΦ 的差异表达定义；`SPP1`、`LGALS3` 表达量高（稳健），`PDGFB`、`VEGFA` 为低–中丰度（单细胞 dropout 高，需**簇/模块层面的评分**读取）[r1]。
- **解离标注**：SAMΦ 的 metagene 分 A/B 两套签名（本文以 metagene A、B 分别表述 SAMΦ 的特征）；Module 1 是**功能富集层面的上调模块**，与特征签名不是同一清单，引用时须分层[r1]。
- **Protein / 分泌层（ex vivo）**：分选 SAMΦ 的**条件培养基**可提高原代人 HSC 的纤维状胶原表达，并伴随中介介质的**蛋白分泌增加**（与 Module 1 上调方向一致）——这是本模块**唯一跨出转录层的证据**[r1]。
- **Spatial（smFISH / 多重 IF）**：`TREM2`⁺ 且胶原阳性区域内的细胞即 Module 1 的载体群（SAMΦ 局限于纤维化间隔，不在实质结节内）[r1]。
- **跨物种**：小鼠对应 `mSAMΦ`（mMP(2)，`Cd9`⁺`Trem2`⁺`Spp1`⁺`Lgals3`⁺，纤维化中扩张）；mSAMΦ 与静息鼠 HSC 共培养亦提高纤维状胶原（见 [[sc_aggregation_cross_species_human_mouse_liver]]）[r1]。

## Specificity & Pitfalls

- **Module 1 不是 SAMΦ 的身份门控**：身份判定靠 `TREM2` + `CD9`（+ `CD163`、`TIMD4`⁻）；Module 1 是**功能状态/程序**。`SPP1`⁺ 与 `TREM2`⁺ 在**肿瘤 TAM**（[[macro_spp1_trem2_suppressive_tnbc]]、[[spp1_macrophage]]）与**纤维化 SAMΦ**之间共享——**共享程序不构成同一细胞身份**，两处语境不可互相注释[r1]。
- **`SPP1`/`LGALS3` 高度共享**：这两者并非瘢痕特异，任何 `SPP1`⁺ 巨噬细胞（含 TAN，如 [[neutrophil_tan_spp1]]、肝外组织巨噬细胞）都会入框；单独用 `SPP1` 判 SAMΦ 会系统性高估[r1]。
- **`CCL2` 的双向读法**：`CCL2` 在 SAMΦ 中上调的同时也是招募单核细胞的趋化因子，构成**自放大循环**；把它写进「抗纤维化靶点」需先区分「招募抑制」与「巨噬细胞极化」两种干预后果——原文未做该区分[r1]。
- **「上调」是相对 PBMC，不是相对 KC**：Module 1 的基线是**外周血单核细胞**；不可把该清单当作「SAMΦ 相对于稳态 KC 的差异」。KC(1)/KC(2) 与 SAMΦ 的拓扑/签名分离是独立证据（见 [[kupffer_timd4_marco_selective_fibrotic_loss]]）[r1]。
- **TF 协同为关联性提示**：`HES1`/`EGR2` 被列为候选 regulon，**无** KO/敲低验证；不能把 Module 1 的驱动写成已确证机制。且 `HES1` 同时是 Notch 通路靶基因，与内皮侧 `JAG1→NOTCH3` 轴（[[fibrotic_neck_saendo_jag_notch3_axis_dbz]]）**分属不同细胞**，不可合并为同一条 Notch 信号链[r1]。
- **跨疾病外推受限**：NAFLD/NASH 侧证据为**全肝芯片去卷积**（SAMΦ 丰度随 NAS 与纤维化评分升高，两个独立 NAFLD 队列），**未在该队列测 Module 1 的基因层面变化**；不得把 Module 1 写成「NASH 中已验证」[r1]。
- **样本量**：健康 n=5、肝硬化 n=5（10 例肝）。模块的上调方向为组间差异表达结论，**未做多重检验的独立外部队列复现**（除 NASH 芯片去卷积外）[r1]。

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., Portman, J. R., Matchett, K. P., Brice, M., Marwick, J. A., Taylor, R. S., Efremova, M., Vento-Tormo, R., Carragher, N. O., Kendall, T. J., Fallowfield, J. A., Harrison, E. M., Mole, D. J., Wigmore, S. J., Newsome, P. N., Weston, C. J., Iredale, J. P., Tacke, F., Pollard, J. W., Ponting, C. P., Marioni, J. C., Teichmann, S. A., & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. | year: 2019 | if: 50.5 | weight: 47

## Notes

- **载体细胞页**：[[samphi_scar_associated_macrophage_trem2_cd9]]（身份与签名的唯一真相源）。
- **下游轴**：[[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]]（`PDGFB` → `PDGFRA`）；生态位 [[fibrotic_niche_three_cell_scar_core]]。
- **上下文 / 方法**：[[human_cirrhotic_liver_cd45_npc_ramachandran2019]]、[[scrna_10x_3p_liver_cd45_sort_ramachandran2019]]、[[sc_aggregation_cross_species_human_mouse_liver]]。
- **空间验证工具**：[[smfish]]（RNAscope `Hs-TREM2`，ACD 420498）。
- **冲突状态**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。