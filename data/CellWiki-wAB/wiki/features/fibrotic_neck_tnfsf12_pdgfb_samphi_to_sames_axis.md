---
id: fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis
type: feature
feature_kind: spatial_niche
title: SAMΦ → SAMes Pro-Fibrogenic Axis (TNFSF12→TNFRSF12A and PDGFB→PDGFRA, plus EGFR ligands)
aliases: [TNFSF12-TNFRSF12A axis, TWEAK-Fn14 axis in liver fibrosis, PDGFB-PDGFRA scar axis, SAMΦ-to-SAMes paracrine axis]
modalities: [rna, spatial]
key_cells: [samphi_scar_associated_macrophage_trem2_cd9, sames_scar_associated_mesenchymal_pdgfra]
---

# SAMΦ → SAMes Pro-Fibrogenic Axis (TNFSF12→TNFRSF12A and PDGFB→PDGFRA, plus EGFR ligands)

> 肝纤维化生态位（fibrotic niche）内的**巨噬细胞→间充质**旁分泌轴：瘢痕相关巨噬细胞 [[samphi_scar_associated_macrophage_trem2_cd9]] 供给 `TNFSF12` 与 `PDGFB`（以及 EGFR 配体），指向 PDGFRA⁺ 瘢痕相关间充质细胞 [[sames_scar_associated_mesenchymal_pdgfra]]；两条配体–受体对均经**原代人 HSC 增殖实验**功能验证，是目前该生态位中可药靶性证据最完整的一条通路[r1]。

## Composition / Mapping

- **配体来源 = SAMΦ**：在纤维化生态位内的 CellPhoneDB 推断中，[[samphi_scar_associated_macrophage_trem2_cd9]] 是 `TNFSF12`、`PDGFB` 与 EGFR 家族配体的主要供给方；`TNFSF12` 亦属 SAMΦ 特征 metagene 的组成基因[r1]。
- **受体靶细胞 = SAMes**：[[sames_scar_associated_mesenchymal_pdgfra]] 以 `PDGFRA` 命名性表达（该簇即由 PDGFRA 定义），并表达 `TNFRSF12A`（TWEAK 受体，Fn14）与 `EGFR`[r1]。
- **三条并行的配体–受体对**（CellPhoneDB，纤维化生态位限定）[r1]：

| 配体（SAMΦ） | 受体（SAMes） | 功能验证强度 |
|---|---|---|
| `EGFR` 家族配体 | `EGFR` | 计算推断（本文未做单独阻断实验）[r1] |
| **`TNFSF12`**（TWEAK） | **`TNFRSF12A`**（Fn14） | 原代人 HSC 增殖 ↑，**TNFRSF12A 阻断可抑制**[r1] |
| **`PDGFB`**（PDGF-BB） | **`PDGFRA`** | 原代人 HSC 增殖 ↑，**PDGFRA 阻断可抑制**[r1] |

- **与 SAMΦ 分泌程序的关系**：`PDGFB` 与 `VEGFA`、`SPP1`、`LGALS3`、`CCL2`、`CXCL8` 同在 PBMC → SAMΦ 的 Module 1 上调程序中（见 [[samphi_profibrogenic_metagene_module1]]）——本轴的配体供给是**整个瘢痕巨噬细胞活化程序的一部分**，而非独立开关[r1]。
- **生态位归属**：该轴运行于 [[fibrotic_niche_three_cell_scar_core]] 的三元瘢痕核心之内；SAMΦ 与 SAMes 在胶原阳性间隔中共定位（smFISH/多重 IF）[r1]。

## Cross-modal Behavior

- **RNA（`10x 3' scRNA`，配体侧）**：`TNFSF12` 与 `PDGFB` 的检出为低–中等丰度转录本，在 10x 3′ v2 下需按簇聚合读取；单细胞层面 dropout 常见，**不可用单个细胞的阴性判定某 SAMΦ 不供应该配体**[r1]。
- **RNA（`10x 3' scRNA`，受体侧）**：`PDGFRA` 为 [[sames_scar_associated_mesenchymal_pdgfra]] 的簇定义基因，信号稳健；`TNFRSF12A` 表达偏低但可在簇水平回收[r1]。
- **Spatial（smFISH / 多重 IF）**：SAMΦ（`TREM2` + 胶原）与 SAMes 在胶原阳性间隔内共定位，为 CellPhoneDB 推断提供**拓扑先验**——推断结果仅在两者共处于同一瘢痕区时成立[r1]。
- **Protein / 功能层（ex vivo）**：**分选 SAMΦ 的条件培养基可提高原代人 HSC 的纤维状胶原表达**，与本轴的旁分泌方向一致；重组 `TNFSF12` 与 `PDGF-BB` 各自诱导原代人 HSC 增殖，且分别被 `TNFRSF12A` 与 `PDGFRA` 阻断所抑制[r1]。
- **跨物种**：小鼠 CCl4 纤维化模型中对应 `mSAMΦ`（mMP(2)）与 HSC 的共培养同样提高纤维状胶原，提示该轴在小鼠可复现（见 [[sc_aggregation_cross_species_human_mouse_liver]]）[r1]。

## Specificity & Pitfalls

- **计算推断 ≠ 通路成立**：CellPhoneDB 的配体–受体对只是**共表达统计**；本轴之所以可被采信，是因为三条配体–受体对中有两条获得了**原代人 HSC 增殖 + 阻断**的功能验证，`EGFR` 那一条**仅有推断**[r1]。引用时须区分两者的证据等级。
- **「SAMΦ → SAMes」不等于「巨噬细胞 → 肝星状细胞」的任意转写**：本轴的受体细胞是**瘢痕内 PDGFRA⁺ SAMes**，它位于 HSC → SAMes 轨迹的终末侧；不得把此轴直接写在 [[hsc_rgs5_homeostatic_scar_excluded]] 上（该 RGS5⁺ 稳态型 HSC **不在纤维化生态位内**）[r1]。
- **`TNFSF12` 与其他 TNF 超家族成员混淆**：`TNFSF12`（TWEAK）的唯一高亲和受体是 `TNFRSF12A`（Fn14），**不是** `TNFRSF1A/B`；文献中常见的「TNFα 轴」不可与本轴互换[r1]。
- **`PDGFB` 与 `PDGFD` 的归属分层**：SAEndo(1) 的促纤维化 metagene 亦含 `PDGFB`/`PDGFD`（见 [[saendo1_profibrogenic_plvap_vwa1_scar]]）——即 `PDGFB→PDGFRA` 在生态位内可能有**内皮 + 巨噬细胞双来源**，不要把该配体单独归给 SAMΦ[r1]。
- **阻断实验是 ex vivo 增殖读出，非体内抗纤维化终点**：原文的抑制结果来自原代人 HSC 增殖/胶原表达的体外体系，**未在患者体内验证**；将其表述为「抗纤维化疗效」属过度解读[r1]。
- **不得跨纤维化疾病推广为同强度证据**：NAFLD/NASH 臂仅为全肝芯片去卷积（SAMΦ 丰度随 NAS/纤维化评分升高），本轴本身**未在 NASH 队列中做过功能验证**[r1]。

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., Portman, J. R., Matchett, K. P., Brice, M., Marwick, J. A., Taylor, R. S., Efremova, M., Vento-Tormo, R., Carragher, N. O., Kendall, T. J., Fallowfield, J. A., Harrison, E. M., Mole, D. J., Wigmore, S. J.,Newsome, P. N., Weston, C. J., Iredale, J. P., Tacke, F., Pollard, J. W., Ponting, C. P., Marioni, J. C., Teichmann, S. A., & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. | year: 2019 | if: 50.5 | weight: 47

## Notes

- **可药靶候选**：本文明确把 **`TNFRSF12A`、`PDGFRA`、`NOTCH`** 三条列为纤维化生态位内可干预靶点[r1]。本页对应前两条，NOTCH 侧见 [[fibrotic_neck_saendo_jag_notch3_axis_dbz]]。
- **上游程序**：本轴配体供给随 [[samphi_profibrogenic_metagene_module1]]（HES1/EGR2 候选 regulon）上调。
- **生态位**：[[fibrotic_niche_three_cell_scar_core]]；上下文 [[human_cirrhotic_liver_cd45_npc_ramachandran2019]]。
- **冲突状态**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。