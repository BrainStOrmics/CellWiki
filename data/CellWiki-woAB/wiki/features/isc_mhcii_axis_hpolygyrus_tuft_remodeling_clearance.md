---
id: isc_mhcii_axis_hpolygyrus_tuft_remodeling_clearance
type: feature
feature_kind: program
title: Epithelial MHCII–H. polygyrus Axis — MHCII Required for Helminth-Driven Tuft-Cell Expansion and Worm Clearance
aliases:
- MHCII–tuft axis
- epithelial MHCII helminth axis
- ISC APC–tuft remodeling loop
modalities:
- rna
- protein
- spatial
key_cells:
- intestinal_stem_cell_lgr5
- intestinal_tuft_cell
- cd4_t_cell
- dendritic_cell
---

# Epithelial MHCII–H. polygyrus Axis

> 上皮 **MHCII 是 2 型（tuft 扩张）抗蠕虫应答的必要环节**：`MHCIIgut−/−` 或 `MHCIIΔISC` 小鼠在 *Heligmosomoides polygyrus* 感染后**几无/无 tuft 扩张、↑Lgr5**，且**虫荷显著升高（66 ± 12.46 vs 16.17 ± 5.94 worms/mouse，n=6/组，p<0.005）**[r1]。

## Composition / Mapping

- **轴的四段**：① 上皮 MHCII（ISC-II/III，`Cd74`/`H2-Ab1`/`H2-Aa`）→ ② 隐窝旁 **Th 细胞激活**（见 [[isc_mhcii_antigen_presentation_th_activation]]）→ ③ **tuft 细胞扩张**（[[intestinal_tuft_cell]]，`Il25`–ILC2 环路）→ ④ 蠕虫清除[r1]。
- **遗传阻断（上皮特异性）**：`MHCIIΔgut` 与 `MHCIIΔISC` → 感染后**无 tuft 扩张**、`Lgr5` 表达升高（即表型停在「低分化/高干性」状态）[r1]。
- **抗体阻断**：`α-MHCII`（vs `α-IgG`）→ **↓tuft 比例、↑ISC 比例**，与遗传阻断方向一致[r1]。
- **感染后免疫谱（MHCIIgut−/−）**：**DC +61.6%**（基线无差异）；免疫亚群中**仅 DC 与 macrophage** 显著受影响；基线即存在 T 细胞激活签名，感染后进一步增强[r1]。

## Cross-modal Behavior

- **RNA (`10x 3' scRNA`，IEC)**：感染后 ISC 状态轴位移与 Salmonella 同向（[[salmonella_hpolygyrus_isc_state_shift]]）；MHCII 程序 ↑[r1]。
- **Spatial (`IFA` / 原位)**：tuft 比例用形态/`Dclk1` 类标志计数；`Lgr5` 原位用于读出 ISC 池变化[r1]。
- **Phenotype (`worm burden`)**：虫荷是**最终功能终点**——MHCII 缺失下清除失败[r1]。
- **免疫侧（`CD45+` LP scRNA）**：DC/macrophage 区室在 MHCIIgut−/− 感染后改变，提示上皮 MHCII 还塑造了**固有层 APC 组成**（但方向与因果未定）[r1]。

## Specificity & Pitfalls

- **α-MHCII 阻断不能排除间接 APC 效应**：抗体同时影响 DC 与上皮（及 ISC 自身状态），故「抗体阻断 = 上皮特异性阻断」不成立；上皮特异性证据须依赖 `MHCIIΔgut`/`MHCIIΔISC`[r1]。
- **MHCIIΔISC 为嵌合（mosaic）模型，且未做免疫谱分析**：不能把 MHCIIΔISC 的表型与 MHCIIgut−/− 的免疫谱结论直接对读[r1]。
- **Δgut 的免疫谱是否由「上皮 MHCII 缺失的直接后果」导致，作者未定论**（DC +61.6% 只在感染后出现）[r1]。
- **tuft 扩张是 2 型应答的读出而非普遍炎症读出**：Salmonella（Th1）感染**不上调 tuft** 而是上调 Paneth（[[salmonella_hpolygyrus_isc_state_shift]]）—— 不可把「tuft 扩张失败」写成「一般性粘膜免疫缺陷」[r1]。
- **n 与效应量**：worm burden 每组 n=6；而 MHCIIΔgut scRNA 的 IECs 为 1,559 cells、n 很小，比例差宜作方向性证据[r1]。
- **无「上皮 MHCII 直接呈递抗原给 tuft-驱动 ILC2」证据**：链条中间环节（Th 细胞）是从 OTII 共培养 + MHCIIΔISC 推出的，体内未被直接成像证明[r1]。

## References

- [r1] Biton, M., Haber, A. L., Rogel, N., Burgin, G., Beyaz, S., Schnell, A., Ashenberg, O., Su, C.-W., Smillie, C., Shekhar, K., Chen, Z., Wu, C., Ordovas-Montanes, J., Alvarez, D., Herbst, R. H., Graham, D. B., Yu, M., Regev, A., & Xavier, R. J. (2018). T helper cell cytokines modulate intestinal stem cell renewal and differentiation. Cell, 175(5), 1307-1320.e22. 10.1016/j.cell.2018.10.008 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **系统语境**：[[biton2018_th_cytokine_isc_organoid_coculture]]。感染剂量：*H. polygyrus* 200 L3；`α-MHCII` 阻断在感染期间给药，对照 `α-IgG`[r1]。
- **与既有 tuft 页的对读**：[[intestinal_tuft_cell]] 记录的 *H. polygyrus* 扩张（1.9% → 6.3% d3 → 8.5% d10）为 **野生型** 背景；本页的「无扩张」是 **MHCII 缺失** 背景——两者不冲突，需按基因型分层阅读[r1]。
- **上游/下游**：上游 = [[isc_mhcii_antigen_presentation_th_activation]]；旁路 = [[treg_il10_isc_selfrenewal_feedback_axis]]（Treg 缺失也会改变 tuft 比例，方向见 [[foxp3_dtr_treg_depletion_aberrant_iec_differentiation]]）[r1]。