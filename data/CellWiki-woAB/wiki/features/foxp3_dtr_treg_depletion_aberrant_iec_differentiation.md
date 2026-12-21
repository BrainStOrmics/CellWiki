---
id: foxp3_dtr_treg_depletion_aberrant_iec_differentiation
type: feature
feature_kind: program
title: Treg Depletion (Foxp3-DTR) Drives Aberrant IEC Differentiation with ISC Loss
aliases:
- Foxp3-DTR IEC phenotype
- Treg-depletion epithelial remodeling
- DT-induced IEC differentiation
modalities:
- rna
- protein
- spatial
key_cells:
- cd4_treg
- intestinal_stem_cell_lgr5
- isc_mhcii_neg_quiescent_isc1
- transit_amplifying_cell
- intestinal_tuft_cell
- intestinal_goblet_cell
---

# Treg Depletion (Foxp3-DTR) Drives Aberrant IEC Differentiation with ISC Loss

> `Foxp3-DTR` + 白喉毒素（DT 4–7 d）后，肠道上皮发生**「ISC 池流失 + 分化程序提前/走偏」**：**ISC 池 −66.3%（聚类口径）**、`Lgr5` 原位 ↓、**↑ISC-II/III 且 ↓ISC-I**、↑TA / enterocyte progenitor、↑tuft、↑goblet、↓成熟 enterocyte；**但无重大肠道炎症、无细胞死亡显著增加**[r1]。

## Composition / Mapping

- **ISC 池**：**−66.3%**（聚类口径）；`Lgr5` 原位信号 ↓；ISC 签名 ↓[r1]
- **ISC 状态构成**：**↓MHCII-lo ISC-I**（[[isc_mhcii_neg_quiescent_isc1]]）、**↑MHCII+ ISC-II/III**（[[intestinal_stem_cell_lgr5]]）→ 即残留 ISC 落在**更分化**的位置[r1]
- **分化区室**：**↑TA / enterocyte progenitor**、**↑[[intestinal_tuft_cell]]**、**↑[[intestinal_goblet_cell]]**、**↓成熟 [[intestinal_enterocyte]]**[r1]
- **增殖**：总体增殖 ↑，**含 ISC 本身**；`Ki67+` ISC ↑[r1]
- **免疫**：MLN、LP、以及**隐窝旁 `Lgr5+` ISC 附近**的 Th 细胞 ↑[r1]
- **炎症/死亡**：**无重大肠道炎症**；**无显著细胞死亡增加**[r1]

## Cross-modal Behavior

- **RNA (`10x 3' scRNA`，`EPCAM+` sorted IECs)**：ISC 三态构成、TA/谱系比例、ISC 签名的变化[r1]
- **Spatial (`RNA in situ` / `IFA`)**：`Lgr5` 原位 ↓（与 scRNA 的 ISC 池流失一致）；`Ki67` 读出增殖性 ISC[r1]
- **Protein / 形态**：tuft、goblet 细胞比例升高、成熟 enterocyte 比例降低[r1]
- **免疫（`CD45+` LP / MLN）**：Th 细胞增多，且**向隐窝区聚集**（空间邻近性变化）[r1]

## Specificity & Pitfalls

- **「无炎症」不等于「无免疫变化」**：Foxp3-DTR 后 `CD4+` T 细胞在 MLN/LP/隐窝旁增多，但**无重大肠道炎症、无细胞死亡增加** —— 因此上皮表型**不能归因于组织破坏性炎症**，更符合「细胞因子环境改变」的解释[r1]。
- **不能全部归因于 IL-10 减少**：Treg 缺失同时移除其它抑制臂并放开促炎 Th（IFNγ/IL-13/IL-17A），故 ISC-I ↓/ISC-II·III ↑ 的方向与 **Th 细胞因子臂**（[[th_cytokine_isc_differentiation_lineage_skew]]）也一致 —— 双通路皆可解释[r1]。
- **ISC 池「流失」与「分化」并存**：**ISC 比例↓的同时 ISC 内部分化态占比↑**，两者不是同义反复，读数时必须分轴（绝对池 vs 组成）[r1]。
- **−66.3% 是聚类口径**：属组分比例变化，不是绝对计数；且该模型是**时间窗扰动**（DT 4–7 d），不是稳态缺失[r1]。
- **`Foxp3-DTR` 的时间窗**：DT 给药 4–7 天的结果不可外推到长期 Treg 缺失（长期会伴随炎症/菌群改变）[r1]。
- **`Ki67+` ISC ↑ + ISC 池 ↓**：增殖升高与池缩小并存 —— 与「增殖→分化」的读法一致，但不构成直接动力学证据[r1]。

## References

- [r1] Biton, M., Haber, A. L., Rogel, N., Burgin, G., Beyaz, S., Schnell, A., Ashenberg, O., Su, C.-W., Smillie, C., Shekhar, K., Chen, Z., Wu, C., Ordovas-Montanes, J., Alvarez, D., Herbst, R. H., Graham, D. B., Yu, M., Regev, A., & Xavier, R. J. (2018). T helper cell cytokines modulate intestinal stem cell renewal and differentiation. Cell, 175(5), 1307-1320.e22. 10.1016/j.cell.2018.10.008 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **系统语境**：[[biton2018_th_cytokine_isc_organoid_coculture]]（`Foxp3-DTR` 为遗传扰动臂之一；另含 MHCIIΔgut / MHCIIΔISC / nude / TCRβ-KO）。
- **与对向实验的对照**：**T 细胞缺陷（nude / TCRβ-KO）→ ISC 池扩张**（[[tcell_deficiency_isc_expansion_nude_tcrb_ko]]）；**Treg 缺失 → ISC 池流失**。即 T 细胞总体是净负向、Treg 是其中的正反馈分支（[[treg_il10_isc_selfrenewal_feedback_axis]]）[r1]。
- **转化相关提醒**（作者口径）：Treg 清除类策略（如 checkpoint 阻断语境的 anti-CTLA-4 类比）在小鼠肠内会产生**异常 IEC 分化**（↑TA、↑tuft、↑goblet）+ ISC 丢失[r1]。