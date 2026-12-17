---
id: fibrotic_niche_three_cell_scar_core
type: feature
feature_kind: spatial_niche
title: The Hepatic Fibrotic Niche — Co-Localised SAMΦ + SAEndo + SAMes Ternary Scar Core
aliases: [hepatic fibrotic niche, cirrhotic scar niche, SAMphi-SAEndo-SAMes niche, ternary scar core, 纤维化生态位]
modalities: [rna, spatial, protein]
key_cells: [samphi_scar_associated_macrophage_trem2_cd9, saendo1_profibrogenic_plvap_vwa1_scar, saendo2_immunomodulatory_ackr1_scar, sames_scar_associated_mesenchymal_pdgfra]
---

# The Hepatic Fibrotic Niche — Co-Localised SAMΦ + SAEndo + SAMes Ternary Scar Core

> 人类肝硬化的**纤维化生态位**：由三群在肝硬化中选择性扩张的细胞——[[samphi_scar_associated_macrophage_trem2_cd9]]（SAMΦ，TREM2⁺CD9⁺）、SAEndo（[[saendo1_profibrogenic_plvap_vwa1_scar]] / [[saendo2_immunomodulatory_ackr1_scar]]，CD34⁺PLVAP⁺VWA1⁺/ACKR1⁺）与 [[sames_scar_associated_mesenchymal_pdgfra]]（SAMes，PDGFRA⁺）——在**胶原阳性间隔（fibrotic septae）**内共同定位，并由**互惠的配体–受体连线**彼此耦合[r1]。

## Composition / Mapping

- **三群成员及其判别特征**[r1]：

| 成员 | 判别门控 | 生态位内角色 |
|---|---|---|
| [[samphi_scar_associated_macrophage_trem2_cd9]] | `TREM2` + `CD9`（+ `CD163`；`TIMD4`⁻；`SPP1`/`IL1B`/`LGALS3`/`CCR2`/`TNFSF12`） | 配体供给侧：`TNFSF12`、`PDGFB`、EGFR 配体；`SPP1`/`VEGFA` 分泌程序 |
| SAEndo(1) [[saendo1_profibrogenic_plvap_vwa1_scar]] | `CD34` + `PLVAP` + `VWA1` | 促纤维化内皮：`PDGFD`/`PDGFB`/`LOX`/`LOXL2`（ECM 组织） |
| SAEndo(2) [[saendo2_immunomodulatory_ackr1_scar]] | `CD34` + `PLVAP` + `ACKR1` | 免疫调节内皮：`ACKR1`（白细胞招募/跨内皮迁移） |
| [[sames_scar_associated_mesenchymal_pdgfra]] | `PDGFRA` + 高纤状胶原 `COL1A1`/`COL1A2`/`COL3A1`（+`TIMP1`） | 受体/效应侧：纤维状胶原的唯一来源（跨全簇） |

- **配体–受体连线（互惠布线）**[r1]：
  - **SAMΦ → SAMes**：`TNFSF12` → `TNFRSF12A`；`PDGFB` → `PDGFRA`；另有 EGFR 配体 → `EGFR`（仅计算推断）。详见 [[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]]。
  - **SAEndo → SAMes**：`JAG1` / `JAG2` / `DLL4` → `NOTCH3`。详见 [[fibrotic_neck_saendo_jag_notch3_axis_dbz]]。
  - **接线为「多源 → 单一靶」**：两条输入线都汇聚到 PDGFRA⁺ SAMes，即 **SAMes 是生态位的汇聚点**；胶原 I/III 的表达跨全部簇**限制在间充质谱系**内，故纤维化产出只能经由 SAMes[r1]。
- **「三元核心」的边界**：生态位内共定位的第三元取「SAEndo」为整体（两个 SAEndo 亚型共享 `CD34`+`PLVAP`），并非每型各自独立成核；原文的共定位实验以泛硬化内皮 / EC 状态为读出[r1]。
- **排除的邻域**：RGS5⁺ 稳态 HSC（[[hsc_rgs5_homeostatic_scar_excluded]]）**不在纤维化生态位内**；稳态 LSEC（CD34⁻ CLEC4M⁺）在纤维化肝中减少；KC 的分布与 SAMΦ 在拓扑上分离（见 [[kupffer_timd4_marco_selective_fibrotic_loss]]）[r1]。

## Cross-modal Behavior

- **RNA（`10x 3' scRNA`，发现层）**：三群均由健康 vs 肝硬化差异丰度 + 特征基因签名为据；**SAMΦ、SAEndo、SAMes 三群均在肝硬化中扩张**（每肝细胞数增加）[r1]。
- **Spatial — smFISH/RNAscope（原位验证）**：`Hs-TREM2` 探针（RNAscope，ACD 420498）在**胶原阳性瘢痕区**检出，与 `MNDA` 免疫共染色 + 胶原组合，显示 SAMΦ 局限于间隔内、**不在实质结节内**[r1]（方法学见 [[smfish]]）。
- **Spatial — 多重 IF（蛋白层）**：4% NBF 24 h → FFPE，**酪胺放大（Cy3/Cy5/Fluorescein）**多重免疫荧光；AxioScan.Z1 20×（smFISH 40×）成像[r1]。
- **Spatial — IHC**：`CLEC4M` 免疫组化（AMEC 染色）用于标记硬化肝内残存的 LSEC 样结构，作为「稳态内皮丢失」的对照参照[r1]。
- **跨模态对齐**：RNA 层的簇判别 → 蛋白/原位层的**同一瘢痕区共定位**；该链条使 CellPhoneDB 推断的配体–受体对获得空间先验（三群必须同处一间隔内）[r1]。方法学见 [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]]。
- **功能层（ex vivo）**：SAMΦ 条件培养基 → 原代 HSC 纤维状胶原 ↑；硬化 EC + 原代 HSC 共培养 → 纤维状胶原 ↑（DBZ / `NOTCH3` 敲低可抑制）；`TNFSF12` 与 `PDGF-BB` 各自诱导 HSC 增殖（阻断受体可抑制）[r1]。
- **跨物种**：小鼠 CCl4 纤维化 24 h 后分离的 MP 经 **CCA 聚合**与人类 MP 对齐，`hSAMΦ` 与 `mSAMΦ`（mMP(2)，`Cd9`⁺`Trem2`⁺`Spp1`⁺`Lgals3`⁺，纤维化中扩张）共聚；mSAMΦ 与静息鼠 HSC 共培养亦提高纤维状胶原（见 [[sc_aggregation_cross_species_human_mouse_liver]]）[r1]。

## Specificity & Pitfalls

- **「Niche」是拓扑 + 互作双重陈述，不是单一 marker 的集合**：三群的共同点是**在肝硬化间隔内共定位**；若仅用免疫（`CD45`⁺ 或 `PECAM1`⁺）判断而不做间隔定位，等于丢掉了「niche」这一层的全部信息[r1]。
- **推断层与验证层的三档证据必须分开写**[r1]：
  1. **计算推断（CellPhoneDB）**：`JAG2`、`DLL4`、EGFR 配体三条仅有推断。
  2. **ex vivo 功能**：`TNFSF12`→`TNFRSF12A`、`PDGFB`→`PDGFRA`、硬化 EC→HSC（DBZ 抑制）三条有功能验证。
  3. **遗传学扰动**：仅 `NOTCH3` 敲低一条。
  不得把第 1 档写成与第 3 档同等证据。
- **`DBZ` 为泛 Notch 抑制剂**：DBZ 抑制不能单独证明 NOTCH3 的因果性（见 [[fibrotic_neck_saendo_jag_notch3_axis_dbz]]）；NOTCH3 的因果性来自敲低实验[r1]。
- **SAEndo 的 `CD34`⁺ 判读陷阱**：`CD34` 不是「泛内皮」而是**判别轴**——稳态 LSEC 为 **CD34⁻ CLEC4M⁺**，SAEndo 为 **CD34⁺ PLVAP⁺**；用 `CD34` 阳性做泛内皮门控会**系统性带走 SAEndo、漏掉 LSEC**[r1]。同时 `PECAM1`/`CDH5` 等经典内皮标志在本文中**不具判别力**。
- **分离方案造成的内皮丢失**：LSEC 在纤维化肝中减少可能同时反映**真实丢失与解离偏置**（另见 [[aizarani2019_human_liver_atlas]] 对富集分选/消化强度的同类 caveat）[r1]。
- **生态位 ≠ 全疾病空间**：本图谱为 **CD45⁺/CD45⁻ 分选后的解离型 scRNA-seq**，无空间转录组；「共定位」由 smFISH + 多重 IF 在**独立切片**上完成，**不是**同一张切片的多通道共捕获，因此**空间距离无法定量**，只能做区域归属判断[r1]。
- **可药靶清单是作者提出的候选**：`TNFRSF12A`、`PDGFRA`、`NOTCH` 三条均为**体外/离体证据支持的可药靶候选**，无体内给药或患者疗效数据[r1]。
- **跨疾病外推的限度**：NAFLD/NASH 臂仅为全肝芯片**去卷积**（SAMΦ 丰度随 NAS 与纤维化评分升高，两个独立队列），**不含生态位拓扑或通路功能验证**；本页的空间与通路结论仅限**肝硬化**语境[r1]。

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., Portman, J. R., Matchett, K. P., Brice, M., Marwick, J. A., Taylor, R. S., Efremova, M., Vento-Tormo, R., Carragher, N. O., Kendall, T. J., Fallowfield, J. A., Harrison, E. M., Mole, D. J., Wigmore, S. J., Newsome, P. N., Weston, C. J., Iredale, J. P., Tacke, F., Pollard, J. W., Ponting, C. P., Marioni, J. C., Teichmann, S. A., & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. | year: 2019 | if: 50.5 | weight: 47

## Notes

- **生态位成员页**：[[samphi_scar_associated_macrophage_trem2_cd9]]、[[saendo1_profibrogenic_plvap_vwa1_scar]]、[[saendo2_immunomodulatory_ackr1_scar]]、[[sames_scar_associated_mesenchymal_pdgfra]]。
- **被驱逐的稳态邻域**：[[hsc_rgs5_homeostatic_scar_excluded]]（`RGS5`⁺ HSC，生态位内缺如）。
- **两条轴页**：[[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]]、[[fibrotic_neck_saendo_jag_notch3_axis_dbz]]。
- **上下文 / 方法**：[[human_cirrhotic_liver_cd45_npc_ramachandran2019]]、[[scrna_10x_3p_liver_cd45_sort_ramachandran2019]]、[[sc_aggregation_cross_species_human_mouse_liver]]。
- **数据可得**：交互式基因浏览器 `livercellatlas.mvm.ed.ac.uk`。
- **冲突状态**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。