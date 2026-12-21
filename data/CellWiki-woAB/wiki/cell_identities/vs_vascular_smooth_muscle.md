---
id: vs_vascular_smooth_muscle
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Vascular Smooth Muscle Cell (RGS5+ ACTA2+ MYH11+ HIGD1B+)
aliases: [VS-VSMC, VSMC (VS), Vascular SMC (vestibular schwannoma), RGS5+ ACTA2+ MYH11+ HIGD1B+ mural cell, ANO1+ PLN+ vascular smooth muscle]
cl_id: CL:0000192
parent: smooth_muscle_cell
confused_with: [pericyte, smooth_muscle_cell, vs_fibroblast_sc_niche_stromal, endothelial_cell]
core_signature:
  rna:
    pos: [RGS5, ACTA2, MYH11, HIGD1B]
    lo: [DCN, LUM]
    neg: [PECAM1, PTPRC]
---

# Vestibular Schwannoma Vascular Smooth Muscle Cell (RGS5+ ACTA2+ MYH11+ HIGD1B+)

> The mural/vascular smooth muscle compartment of vestibular schwannoma (`RGS5+ ACTA2+ MYH11+ HIGD1B+`), which **defines the Antoni-B ECM/vascular ecotype** and whose abundance is **strongly predicted by endothelial cells across all spots in both samples** — the most robust, sample-invariant spatial dependency in this tumor.

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma)
- **RNA** (`BD Rhapsody microwell scRNA-seq`, VS1–VS3; 见 [[bd_rhapsody_scrnaseq]]): +RGS5[r1], +ACTA2[r1], +MYH11[r1], +HIGD1B[r1], +TAGLN[r1], +ANO1[r1], +PLN[r1]；谱系门控与 [[smooth_muscle_cell]] 一致（`-PECAM1/-EPCAM/-PTPRC`）[r1]
- **Spatial ecotype** (`ISCHIA` k-means, k=5; 见 [[spatial_ecotype_antoni_b_ecm_cc4]]): 本状态是 **CC4（Antoni-B ECM/Vascular niche）** 的标志性组分——**VSMC 23 / Endo 21**（配 SC 26 / Fibro 15），该生态位富集 ECM organization、cell-substrate adhesion 等过程[r1]
- **Spatial dependency** (`MISTy` 多视图: intra-spot ~55 µm / juxta 5-spot ~200 µm / para 15-spot; 见 [[misty_multiview_spatial_dependency_sc_niche]]): **内皮细胞 → 本状态丰度**的预测是**全样本最强、且样本间不变（VS_S1 与 VS_S2 均成立，覆盖 all spots）**的轴，提示**血管相互依赖（vascular interdependency）**[r1]
- **Niche module**: 属 4 个 SC 亚态邻域模块中的 **Endothelial–VSMC** 模块（其余为 Macrophage–PMP2+–JUNB+、Mast–NOVhi–VEGFA+、PRX+–Fibroblast–Neutrophil–T)[r1]
- **Histology association**: 本状态在 **Antoni-B 主导/混合切片 VS_S2** 的 CC4 中显著富集，而在 Antoni-A 主导的 VS_S1 中缺位（VS_S1 = CC2 + CC3）[r1]
- **Communication** (`CellChat V2`): 接收 [[schwann_vegfa_angiogenic]] 的**管腔外侧（abluminal）** outgoing 边（与内皮、中性粒细胞并列）；该轴未在空间上与任何非 Schwann 组分显示显著相关[r1]

## Distinguishing

- **vs [[pericyte]]**: 周细胞以 `RGS5/ABCC9/PDGFRB/MCAM` 为主、贴附毛细血管；本状态共表达成熟收缩装置 `+MYH11/+ACTA2/+TAGLN`（本文 `RGS5` 亦高，属经典的"高 `RGS5` 壁细胞"混杂区间），因此**仅凭 `RGS5` 不能把本状态与周细胞分开**，须联合 `MYH11/CNN1`[r1,r2]。
- **vs [[smooth_muscle_cell]] (generic)**: 共享 `+ACTA2/+TAGLN/+MYH11`；本状态额外以 `+HIGD1B/+ANO1/+PLN/+RGS5` 的**静脉/小动脉样壁细胞**组合与该肿瘤内的**CC4 生态位归属**为限定[r1,r2]。
- **vs [[vs_fibroblast_sc_niche_stromal]]**: 成纤维细胞为 `+DCN/+LUM/+CYP1B1/+OGN/+VIT/+OMD/+SCARA5`；本状态 `DCN/LUM` 极低（注意 `ACTA2` 在活化成纤维细胞亦可检出，不可单独作为壁细胞门控）[r1,r2]。
- **vs [[endothelial_cell]]**: 内皮为 `+PLVAP/+VWF/+FLT1/+CYYR1/+MECOM/+DLL4/+GPIHBP1` 且 `-MYH11/-ACTA2`；本状态与之**共变**但身份互斥[r1]。

## Annotation Pitfalls

- **`RGS5` 与 `ACTA2` 双非排他**: `RGS5` 高表达同时见于周细胞与静脉壁细胞，`ACTA2` 见于肌纤维母细胞；本状态的判定须以 `+MYH11/+HIGD1B/+ANO1` 收敛并配合 `-PECAM1/-DCN` 排除[r1,r2]。
- **"血管相互依赖"为模型结果**: MISTy 中内皮 → VSMC 的高预测强度是**丰度上的空间共变（依赖）**，不等同于谱系依赖或因果；未做血管生成/壁细胞招募的扰动实验[r1]。
- **细胞内含 spot 组分**: CC4 的 23/21 比例来自 Visium spot 的**反卷积估计**（每 spot 多细胞，非真实计数），且作者报告的生态位数在文中存在 k=5 与"ten clusters"的内部不一致，生态位级结论的复现性存疑[r1]。
- **Cohort 对比混杂组织学**: VS_S1（Antoni-A）与 VS_S2（混合 A/B）来自不同患者，本状态在 CC4 的富集**与 Antoni-B 组织学混淆**，不能读作患者特异生物学[r1]。
- **n 极小 + 无正常对照**: scRNA-seq 仅 3 例、Visium 仅 2 张切片，且**无正常前庭神经对照**，本状态的"肿瘤"属性无基线比较[r1]。
- **无功能验证**: 无体内/体外模型支持其促血管或抗血管作用[r1]。

## References

- [r1] Dong, W., et al. (2025). Integrating single-cell and spatial transcriptomics reveals the cellular heterogeneity of vestibular schwannoma. npj Precision Oncology. 10.1038/s41698-025-01028-y | year: 2025 | if: 6.8 | weight: 6.3
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000192`[r2]；本页为前庭神经鞘瘤组织特异的 `cell_state`，经 `parent: smooth_muscle_cell` 挂接。
- **与其他壁细胞页的分工**: [[vs_vascular_smooth_muscle]] 限定于 Antoni-B/CC4 血管生态位；[[pericyte]] 页保留毛细血管周细胞的一般定义。若未来 VS 队列拆出具 `FN1`/`COL1A1` 特征的肌纤维母细胞样亚群，应单建 `cell_state` 而非并入本页。
- 队列页：[[vestibular_schwannoma_scrnaseq_spatial_dong2025]]；相关空间生态位见 [[spatial_ecotype_antoni_b_ecm_cc4]]、[[spatial_ecotype_antoni_a_angiogenic_cc2]]。