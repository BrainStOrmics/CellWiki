---
id: gpnmb_slc40a1_tam_functional_axis_cytokine_control
type: feature
feature_kind: gene
title: GPNMB / SLC40A1 Functional Axis in TAM — CRISPR-KO Reduces TNFα (GPNMB) and IL-23/IL-6/IL-12p40 (SLC40A1)
aliases:
  - GPNMB/SLC40A1 axis
  - GPNMB SLC40A1 TAM axis
  - SLC40A1 ferroportin macrophage cytokine control
modalities: [rna, protein]
key_cells:
  - macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like
  - macro_thbs1_s100a_vcan_mdsc_like
---

# GPNMB / SLC40A1 Functional Axis in TAM

> 对 HCC 肿瘤富集的**预后相关 TAM-like 状态**（M4-c2-C1QA）的两个标志基因做的**因果锚点**：在 THP-1 巨噬细胞中 CRISPR-Cas9 敲除，`GPNMB`-KO **降低 TNFα**（LPS+IFNγ 与 Pam3CSK4 刺激），`SLC40A1`（ferroportin）-KO **降低 IL-23 / IL-6 / IL-12p40 但升高 IL-1β**。这是该 TAM 状态从「预后相关 signature」走向「可扰动功能模块」的唯一实验证据[r1]。

## Composition / Mapping

- **所属状态**：[[macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like]]（本文 `M4-c2-C1QA`）—— 肿瘤持续存在（**p<0.001, OR=0.38**），与 M1 / M2 / TAM 三套 signature 同时共表达[r1]
- **标志基因对**：`GPNMB`（glycoprotein nmb / osteoactivin）与 `SLC40A1`（ferroportin-1，唯一的细胞铁输出蛋白）同为该簇的**簇定义 marker**；IHC 上 **CD68⁺SLC40A1⁺** 与 **CD68⁺S100A8⁺**（[[macro_thbs1_s100a_vcan_mdsc_like]] 样）在肿瘤内**互斥**[r1]
- **转录因子上下文**：M4-c2-C1QA 的候选 TF 为 **ID3, MITF, RUNX2, MAF**（其中 `MITF` 亦为 GPNMB 的经典上游）[r1]
- **与另一极的关系**：diffusion map 将 M4-c1-THBS1（MDSC-like）与 M4-c2-C1QA（TAM-like）连成一条**连续谱**；本轴是 TAM 极的功能读数[r1]

## Cross-modal Behavior

- **RNA（10x droplet + SMART-seq2）**：`GPNMB` 与 `SLC40A1` 均为 `M4-c2-C1QA` 簇的差异表达基因（跨平台平台敏感度不同，见 [[harmony_sc_sn_integration_cd45_hcc_zhang2019]]）[r1]
- **Protein（多重 IHC）**：**CD68⁺SLC40A1⁺** 细胞在肿瘤切片中与 **CD68⁺S100A8⁺** 细胞互斥分布 → 蛋白层确认 `SLC40A1` 为该 TAM 极的原位标记[r1]
- **Perturbation（CRISPR-Cas9 KO，THP-1 巨噬细胞）**：
  - **`GPNMB`-KO** → **TNFα 降低**（`LPS+IFNγ` 与 `Pam3CSK4` 两种刺激条件下）[r1]
  - **`SLC40A1`-KO** → **IL-23、IL-6、IL-12p40 降低**；但 **IL-1β 升高**[r1]
- **Bulk 预后（TCGA-LIHC，n=366，Cox）**：整个 M4-c2-C1QA signature 与**总生存差**相关（**p=0.01**）；两个基因**各自独立预后** —— `SLC40A1` **p=0.033**、`GPNMB` **p=0.006**[r1]

## Specificity & Pitfalls

- **KO ≠ 状态消除**：CRISPR 只敲**单个基因**于 THP-1（永生化髓系细胞系），**未**在人体 TAM 或原代巨噬中验证；不能写成「敲除 GPNMB 消除 M4-c2-C1QA 状态」[r1]
- **`SLC40A1` 的双向读出**：下调 IL-23/IL-6/IL-12p40 的同时**上调 IL-1β**，故它不是简单的「抗炎」基因；把它当「免疫抑制分子」会遗漏 IL-1β 升高的相反方向[r1]
- **`SLC40A1` = ferroportin，铁代谢基因**：KO 导致的细胞因子改变可能与**胞内铁蓄积 / 铁死亡易感性**耦合，本文未做铁通量测量 —— 机制归属未定[r1]
- **GPNMB 的 TNFα 方向是「降低」**：即 `GPNMB` 正向支撑 TNFα 产出，这与把 GPNMB⁺ TAM 一律读作「抗炎 M2」的直觉相反；不可用 `GPNMB⁺` 单一判为 M2[r1]
- **THP-1 与组织 TAM 的系统差异**：THP-1 为悬浮单核细胞系，缺乏肝内组织微环境（Kupffer 信号、HBV 背景、肿瘤基质接触）[r1]
- **预后关联为 bulk signature 级**：TCGA-LIHC 的 `GPNMB` / `SLC40A1` 生存信号来自 bulk 表达，无法归因于 M4-c2-C1QA 单一细胞群（两者在其它髓系群亦有表达）[r1]
- **两个基因的预后 p 值未做多重检验校正**（单基因级 p=0.006 / 0.033）—— 应读作**候选**而非已确立的预后标志[r1]
- **未做的对照**：没有 `GPNMB`/`SLC40A1` 过表达 rescue，没有双敲，没有染色质/ motifs 层证据（M4-c2-C1QA 的 TF 仅由 SCENIC 类共变推断）[r1]

## References

- [r1] Zhang, Q., He, Y., Luo, N., Patel, S. J., Han, Y., Gao, R., ... & Zhang, Z. (2019). Landscape and dynamics of single immune cells in hepatocellular carcinoma. Cell, 179(4), 829-845. 10.1016/j.cell.2019.10.003 | year: 2019 | if: 45.5 | weight: 42

## Notes

- 宿主细胞页：[[macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like]]（M4-c2-C1QA）；对立极：[[macro_thbs1_s100a_vcan_mdsc_like]]（M4-c1-THBS1）。
- 语境页：[[zhang2019_hcc_single_immune_cells]]。
- 技术页：[[harmony_sc_sn_integration_cd45_hcc_zhang2019]]（跨平台表达量不可直接比较，影响 `GPNMB`/`SLC40A1` DEG 的跨平台复现）。