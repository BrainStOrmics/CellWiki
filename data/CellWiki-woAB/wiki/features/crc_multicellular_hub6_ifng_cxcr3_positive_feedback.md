---
id: crc_multicellular_hub6_ifng_cxcr3_positive_feedback
type: feature
feature_kind: spatial_niche
title: Hub 6 — MMRd-Enriched IFNγ–CXCR3–CXCL9/10/11 Positive Feedback Hub (ISG/MHCII Malignant & Myeloid ↔ CXCL13/PDCD1 T Cells)
aliases: [CRC Hub 6, Hub6, hub 6 IFN-gamma CXCR3 hub, CRC CXCR3 ligand focus hub, CRC MMRd immune hub]
modalities: [rna, spatial, protein]
key_cells: [crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center, crc_pdcd1_gamma_delta_like_t_cell_mmrd]
---

# Hub 6 — MMRd-Enriched IFNγ–CXCR3–CXCL9/10/11 Positive Feedback Hub

> **MMRd 富集**的多细胞枢纽（**在 MMRp 中未独立派生**）：髓系与恶性细胞的 **ISG/MHCII 程序**（推测由 IFNγ 诱导，`IRF`/`STAT` TF）与 **`IFNG`/MHCII T 细胞程序**、**`CXCL13`/`PDCD1` T 细胞程序**跨患者共变；趋化轴为 **CXCL9/10/11 → CXCR3**。被提出为**正反馈环**：T 细胞 IFNγ 诱导恶性/髓系/基质细胞的 CXCR3 配体（ISG），再吸引更多活化 T 细胞[r1]。**位于瘤体中央、无生发中心**，与 **TLS 拓扑分离**[r1]。

## Composition / Mapping

- **枢纽成员（程序级）**：**ISG/MHCII** 程序（**髓系 + 恶性**）↔ **`IFNG`/MHCII T 细胞程序** ↔ **`CXCL13`/`PDCD1` T 细胞程序**[r1]。
- **恶性侧核心程序**：**pEpi34**（IFNG-target ISG + MHCII，含 **`IDO1`** 与 **`CD38`**，MMRd 中 **3.4×** 更高）→ [[malignant_pepi34_isg_mhcii_mmrd_immune_evasion]]；**pEpi30**（type I IFN-target ISG + MHCI，1.6×）→ [[malignant_pepi30_typei_ifn_isg_mhci_program]][r1]。
- **T 细胞侧核心程序**：**pTNI18**（`CXCL13`/`PDCD1`/`TOX`，TCRαβ 高、γδ 样中等）+ **pTNI06**（MHCII/`IFNG`/`LAG3`）[r1]。
- **对应细胞实体**：[[crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center]]（`PDCD1⁺ TOX⁺ LAG3⁺ HAVCR2⁺`，常规 CD4⁺/CD8⁺）、[[crc_pdcd1_gamma_delta_like_t_cell_mmrd]]（PDCD1⁺ γδ 样 T）[r1]。
- **配–受体轴**：**`CXCL9`/`CXCL10`/`CXCL11`**（髓系、恶性、基质 ISG 程序）↔ **`CXCR3`**（活化 T 细胞 + 某些 DC 亚群）[r1]。
- **推测的上游 TF**：`IRF`/`STAT`（IFNγ 信号下游）——为**作者推断**，非本图实测 motif 证据[r1]。

## Cross-modal Behavior

- **GeoMx DSP（45 ROI/切片，上皮 vs 非上皮分割，3 例高 CXCL13 T 程序活性的肿瘤）**：**恶性上皮区的 ISG 与相邻非上皮区的 `CXCL13` 在 ROI 间正相关**（3 例肿瘤全部成立）；同 ROI 内**非上皮 `CXCL13` 与恶性细胞 `CXCR3` 配体表达**相关联 → 方法学见 [[geomx_dsp_segmented_roi_program_correlation]][r1]。
- **负反馈内嵌于恶性 ISG 程序**：恶性 ISG/MHCII 程序本身包含 **`IDO1`** 与 **`CD38`**；其 ROI 表达在高表达患者中**与 ISG 评分空间相关** → 「正反馈的刹车也写在同一个程序里」[r1]。
- **全切片影像（9 例）**：**`CXCL10`/`CXCL11⁺` 灶**富集 **`CXCL13⁺` 和/或 `IFNG⁺`** 细胞与 **`CD3E⁺`** T 细胞；`CXCL10`/`CXCL11⁺` **恶性细胞**相比其阴性对应细胞**更靠近** `CD3E⁺`/`CXCL13⁺`/`IFNG⁺` 细胞（**灶内距离最小**）[r1]。
- **剂量关系**：**pTNI18 与 pEpiTd19 活性更高的标本中，灶内细胞数更多**[r1]。
- **配体来源随活性切换（初步）**：高 CXCL13 程序标本（**3 MMRd + 1 MMRp**）中 `CXCL10`/`CXCL11` 定位于**恶性细胞**；低活性标本（**2 MMRd + 3 MMRp**）中定位于**非上皮细胞**[r1]。
- **MMRp 投影**：把该枢纽**投影到 MMRp 上时连接性更弱/降低** ⇒ 「MMRd 富集」有两层含义：**枢纽在 MMRd 中派生**，且**在 MMRp 中连接减弱**[r1]。

## Specificity & Pitfalls

- **不是 TLS**：Hub 6 位于**瘤体中央**、**无生发中心**，与侵袭前沿的 TLS **拓扑区分**；CRC 相对正常结肠本身是 **B 细胞耗竭**的，见 `CXCL13⁺` 不等于见 TLS[r1]。
- **`CXCL13` 来源二义**：瘤内的 `CXCL13` 来自**常规 CD4⁺/CD8⁺ T 细胞**（[[crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center]]），而 **TLS 内的 `CXCL13` 主要来自 `CD3E⁺` 阴性网状细胞**；`CXCL13⁺` 单指标不能判 T 细胞[r1]。
- **「正反馈」是空间相关推断，不是因果证明**：支持来自 ROI 间相关 + 细胞间距离 + 组织学灶共定位；**未做 IFNγ 阻断/`CXCR3` 阻断的体内实验**[r1]。
- **`IDO1`/`CD38` 的双向性**：同一恶性程序既含 CXCR3 配体（吸引 T 细胞）又含抑制性 `IDO1`/`CD38` —— 不可把 Hub 6 读作纯「免疫活化」，也不可用 `IDO1` 单基因否证 ISG 活性[r1]。
- **GeoMx 仅 3 例肿瘤**：ROI 级相关建立在**3 例高 CXCL13 活性**肿瘤的 45 ROI/切片上，样本量小、且**按活性挑选**；不得外推到全体 CRC[r1]。
- **ROI 级 ≠ 单细胞级**：GeoMx 的「上皮 vs 非上皮」是**分割区域**读数，「相邻」是切片内空间邻接，不能读成细胞–细胞直接接触[r1]。
- **配体来源切换是 preliminary**：高/低活性标本间 `CXCL10`/`CXCL11` 的细胞来源切换为**初步观察**（每组 4 与 5 例），非确证性结论[r1]。
- **`CXCR3` 侧细胞归属未穷尽**：CXCR3 除活化 T 细胞外还见于某些 DC 亚群 —— 「CXCR3⁺ 即 T 细胞」不成立[r1]。
- **MMRd 偏倚不是「MMRd 独有」**：1 例 MMRp 标本亦见高 CXCL13 程序（与患者 C107 一同提示 MMR 状态与 T 细胞活性是**两条独立对照轴**）[r1]。
- **`pEpi34` vs `pEpi30` 不可互替**：前者 IFNG/type II 驱动（ISG + MHCII），后者 type I IFN 驱动（ISG + MHCI）；本枢纽以 `pEpi34` 侧为主轴[r1]。

## References

- [r1] Pelka, K., Hofree, M., Chen, J. H., Sarkizova, S., Pirl, J. D., Jorgji, V., Bejnood, A., Dionne, D., Ge, W. H., Xu, K., Chao, S. X., Zollinger, D. R., Lieb, D. J., Reeves, J. W., Fuhrman, C. A., Hoang, M. L., Delorey, T., Nguyen, L. T., Waldman, J., Klapholz, M., Wakiro, I., Cohen, O., Albers, J., Smillie, C. S., Cuoco, M. S., Wu, J., Su, M.-J., Yeung, J., Vijaykumar, B., Slyper, M., ... & Regev, A. (2021). Spatially organized multicellular immune hubs in human colorectal cancer. Cell, 184(18), 4734-4752. 10.1016/j.cell.2021.08.003 | year: 2021 | if: 45.5 | weight: 43

## Notes

- 语境页：[[pelka2021_crc_spatial_immune_hubs_atlas]]；方法页：[[geomx_dsp_segmented_roi_program_correlation]]。
- 恶性程序页：[[malignant_pepi34_isg_mhcii_mmrd_immune_evasion]]、[[malignant_pepi30_typei_ifn_isg_mhci_program]]。
- T 细胞实体页：[[crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center]]、[[crc_pdcd1_gamma_delta_like_t_cell_mmrd]]。
- **对照枢纽**：[[crc_multicellular_hub3_inflammatory_luminal_recruitment]]（跨 MMRd/MMRp 共享、腔面定位、CXCL1/2/3/5/6/8–CXCR1/2）—— 与 Hub 6（MMRd 富集、瘤体中央、CXCL9/10/11–CXCR3）在**状态偏倚、空间位置、趋化轴**三方面均相反。
- **证据层清单**：① 跨患者程序共变（MMRd 侧派生）；② GeoMx ROI 级相关（3 例）；③ 全切片影像灶与距离定量（9 例）；④ 初步的配体来源切换观察。
- **MMRd 富集的恶性程序倍率**：`pEpi34` 3.4×、`pEpi30` 1.6×、`pEpi06` 1.6×；共 10 个 pEpi 程序 MMRd > MMRp、6 个更低，已由 3 个外部数据集验证[r1]。