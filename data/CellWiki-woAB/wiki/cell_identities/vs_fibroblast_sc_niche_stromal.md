---
id: vs_fibroblast_sc_niche_stromal
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Stromal Fibroblast (DCN+ LUM+ CYP1B1+ OGN+)
aliases: [VS fibroblast, Fibroblast (VS), VS-Fibro, DCN+ LUM+ CYP1B1+ OGN+ fibroblast, Vestibular schwannoma CAF-like stromal fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast, mycaf_mmp11_tgfb_source, vs_vascular_smooth_muscle, schwann_prx_myelinating_mature, pericyte]
core_signature:
  rna:
    pos: [DCN, LUM, CYP1B1, OGN, VIT, OMD, SCARA5]
    neg: [PTPRC, PECAM1, SOX10]
---

# Vestibular Schwannoma Stromal Fibroblast (DCN+ LUM+ CYP1B1+ OGN+)

> The stromal organizer of vestibular schwannoma: an ECM-producing fibroblast (`DCN+ LUM+ CYP1B1+ OGN+`) that acts as the **central communication hub** of the tumor (sending FGF, PSAP, MDK, IGF, ANGPTL, CXCL), **co-localizes strongly with Schwann cells**, and mediates **macrophage chemotaxis**.

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma)
- **RNA** (`BD Rhapsody microwell scRNA-seq`, VS1–VS3; 见 [[bd_rhapsody_scrnaseq]]): +DCN[r1], +LUM[r1], +CYP1B1[r1], +OGN[r1], +VIT[r1], +OMD[r1], +SCARA5[r1]；谱系门控与 [[fibroblast]] 一致（`-PTPRC/-PECAM1/-EPCAM`）[r1]
- **Communication** (`CellChat V2`, VS_S2; 见 [[fibroblast_schwann_cellchat_psap_spp1_axis]]): 成纤维细胞为**发送端/中心枢纽**，输出 **FGF、PSAP、MDK、IGF、ANGPTL、CXCL**；Schwann 细胞以**接收端**为主（GRN、IGF、SEMA3、PSAP、NRG）[r1]
- **Enriched fibroblast→SC edges**: FGF 与 IGF → [[schwann_novhi_axonogenic]]、[[schwann_vegfa_angiogenic]]（IGF 亦指向 [[schwann_junb_gliogenic]]、[[schwann_pmp2_biosynthetic]]）；**PSAP/GPR37L1** 与 **SPP1/CD44** 经多重免疫荧光共定位验证（20/50 µm 标尺）[r1]
- **SC-side receptors** (top): MDK–(ITGA6+ITGB1)［最高］、MDK–LRP1/SDC4/NCL、PSAP–GPR37L1、IGF2–(ITGA6+ITGB4)、FGF2–FGFR1、PROS1/GAS6–AXL、PDGFA–PDGFRA、HBEGF–EGFR[r1]
- **Spatial dependency** (`MISTy` 多视图, 见 [[misty_multiview_spatial_dependency_sc_niche]]): Schwann 细胞在 VS_S1 中**最好地预测成纤维细胞**丰度（SC 亦预测巨噬/肥大/中性粒/T）；**成纤维细胞–Schwann 共定位稳健**；成纤维细胞–巨噬细胞相关性显著，提示**成纤维细胞介导的巨噬细胞趋化**[r1]
- **Sample-specific effect**: 在 **VS_S2** 中，成纤维细胞对 Schwann 细胞丰度的**预测能力增强**，同时巨噬细胞共定位减弱 → 提示样本特异（Antoni 组分）差异混杂于患者生物学[r1]
- **Niche module**: 属于 SC 亚态邻域网络中的 **PRX+ – Fibroblast – Neutrophil – T cell** 模块[r1]
- **Ecotype**: 在 Antoni-A/Antoni-B 各 ISCHIA 组分生态位中均为稳定成员（见 [[spatial_ecotype_antoni_a_angiogenic_cc2]]、[[spatial_ecotype_antoni_b_barrier_cc5]]）[r1]

## Distinguishing

- **vs [[fibroblast]] (generic)**: 保留 `+DCN/+LUM` 与 `-PTPRC/-PECAM1` 间质门控，但本状态以 `+CYP1B1/+OGN/+VIT/+OMD/+SCARA5` 组合与肿瘤内**中心信号枢纽**功能为限定[r1,r2]。
- **vs [[mycaf_mmp11_tgfb_source]] (PDAC myCAF)**: 后者以 `+MMP11/+FAP/+COL1A1/+COL1A2/+TGFB1` 的肌纤维母细胞/基质降解程序为骨架、是神经周 TGFβ1 主要来源；VS 成纤维细胞的枢纽输出为 **FGF/PSAP/MDK/IGF/ANGPTL/CXCL**，未报 `MMP11/FAP^hi` 肌纤维母细胞状态[r1]。
- **vs [[vs_vascular_smooth_muscle]]**: 血管平滑肌为 `+RGS5/+ACTA2/+MYH11/+HIGD1B` 收缩/周细胞样表型；本状态为 `+DCN/+LUM/+CYP1B1/+OGN` 的 ECM 型间质并**缺乏收缩装置基因**（注意 `ACTA2` 在活化成纤维细胞亦可检出）[r1,r2]。
- **vs [[pericyte]]**: 周细胞以 `RGS5/ABCC9/PDGFRB` 为主、紧贴微血管；本状态紧贴 Schwann 表达区（见上）[r1,r2]。
- **vs [[schwann_prx_myelinating_mature]]**: 本状态 `-SOX10/-PLP1/-MPZ`；PRX+ 状态保留胶质身份并**环绕**成纤维细胞表达区[r1]。

## Annotation Pitfalls

- **`CYP1B1`/`SCARA5` 非成纤维细胞独有**: `CYP1B1` 在部分上皮/内皮亦检出，`SCARA5` 标记多种基质与内皮亚群；须与 `+DCN/+LUM/+PDGFRA` 共控，避免把 ambient 信号（见 [[ambient_rna_contamination]]）读作本状态身份[r1]。
- **"预测能力增强"≠ 因果**: MISTy 的 view 权重提升是**模型层面的空间依赖强度**，样本间差异同时可能来自 Antoni-A/B 组分与读深（VS_S1 median 224,536 reads/spot vs VS_S2 179,011）[r1]。
- **趋化推断为共定位 + 富集**: **成纤维细胞介导的巨噬细胞趋化**由空间相关性与 CellChat 提示，**无迁移/共培养扰动实验**佐证[r1]。
- **PSAP/SPP1 轴为共定位级证据**: 多重 IF 共定位 + CellChat 富集，**未做配体/受体阻断**；不能据此断言信号方向与因果[r1]。
- **n 极小**: CellChat 结论仅基于 **VS_S2 单张切片**；未在 VS_S1 复现[r1]。
- **非配对设计**: scRNA-seq（VS1–VS3）与空间（VS_S1/VS_S2）来自不同患者，空间-单细胞标签对齐依赖反卷积假设[r1]。
- **命名通用**: 本文仅命名为 "Fibroblast"，未报告 CAF 亚态亚型；若后续文献在其内拆出 myCAF/iCAF 应单建 `cell_state` 子页而非改写本页[r1]。

## References

- [r1] Dong, W., et al. (2025). Integrating single-cell and spatial transcriptomics reveals the cellular heterogeneity of vestibular schwannoma. npj Precision Oncology. 10.1038/s41698-025-01028-y | year: 2025 | if: 6.8 | weight: 6.3
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000057`[r2]；本页为前庭神经鞘瘤组织特异的 `cell_state`，经 `parent: fibroblast` 挂接。
- **枢纽定位**: 在三方关系中同时连接 [[schwann_prx_myelinating_mature]]（共定位/环绕）与巨噬细胞（趋化耦合），并与 [[schwann_novhi_axonogenic]] 呈现**互相排斥**的高表达区分布（高 NOVhi 区远离成纤维细胞主导区）[r1]。
- 队列页：[[vestibular_schwannoma_scrnaseq_spatial_dong2025]]；配体–受体细节见 [[fibroblast_schwann_cellchat_psap_spp1_axis]]。