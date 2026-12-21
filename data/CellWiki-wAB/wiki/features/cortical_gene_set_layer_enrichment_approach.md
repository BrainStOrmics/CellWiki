---
id: cortical_gene_set_layer_enrichment_approach
type: feature
feature_kind: program
title: Cortical Gene-Set Layer-Enrichment Approach (pseudo-bulked laminar profiles + clinical gene-set overlap with SCZD/ASD GWAS & postmortem DEGs)
aliases: [Laminar gene-set enrichment approach, Layer gene-set overlap approach, Clinical gene-set layer enrichment method]
modalities: [spatial, rna]
key_cells: [dlpfc_laminar_excitatory_layer_gradient]
---

# Cortical Gene-Set Layer-Enrichment Approach

> 一套**方法学**：把 Visium spot 伪批量化为**层聚合谱（76 个：12 切片 × [L1–L6 + WM]）**，据此对**任意临床基因集**做层向富集检验（OR、p），再与**死后脑差异表达方向**与 **GWAS 遗传力**交叉核对。Maynard 2021 的落地结果是：**L2 = ASD/NDD 风险与 SCZD 遗传力的反复热点；L5 = ASD-dominant-trait 与 de novo 风险的第二热点**；而**死后 SCZD/ASD DEG 的层向与风险基因富集相反**[r1]。

## Composition / Mapping

- **步骤 ① 层聚合**：47,681 spot → **76 个层谱**（线性混合效应，见 [[layer_enrichment_de_linear_mixed_model]]）[r1]
- **步骤 ② 富集检验**：把临床基因集（SFARI ASD、de novo ASD、ASD-dominant-trait、NDD、SCZD/BPD GWAS、遗传力分层）与每层富集基因做**重叠检验**，输出 **OR + p**；或对层谱直接做基因集富集[r1]
- **步骤 ③ 方向核对**：把富集结果与**死后 SCZD / ASD 差异表达**的层向对照 —— 本研究中两者**方向相反**（SCZD DEG 升于 L1–L3、降于 WM/L4–L6；ASD DEG 升于 WM 与 L1、降于 L3–L6）[r1]
- **步骤 ④ 遗传学核对**：与**分层遗传力**（SCZD 遗传力富集于 **L2**；BPD 与教育程度亦见 L2 信号）和 **GWAS–TWAS 风险基因**（L2/L5）比对[r1]
- **落地结果（详见结果页）**：[[asd_sczd_gene_set_laminar_enrichment]]
- **可复用性**：同一流程被用于把**外部 snRNA-seq 簇**注册到层（见 [[snrna_spatial_registration_enrichment_model]]）；`spatialLIBD` 提供该流程的交互实现，见 [[spatial_libd_annotated_reference]]

## Cross-modal Behavior

- **Spatial（[[visium_spatial]]）**: 提供“层”这一坐标与层谱；只有先有层向统计量，基因集层富集才可定义[r1]。
- **遗传学（GWAS、de novo 变异、遗传力）**: **独立于本 cohort** 的外部基因集来源；这是本 cohort（仅 3 名 neurotypical 供体）能谈疾病的唯一途径[r1]。
- **死后 bulk / 亚区 DE**: 提供“疾病中表达方向”的第二证据轴，与风险基因富集形成**有意设计的张力检验**[r1]。
- **RNA（snRNA-seq 细胞类型）**: 基因集富集可进一步落到细胞类型层（如 NDD 基因在神经祖细胞及部分外周组织亦富集），提示层向富集只覆盖风险几何的一部分[r1]。
- **代价**：层谱来自**spot 混合体**（均值 3.3 细胞/spot），故富集结果是**层平均**而非细胞类型特异；见 [[spatial_spot_mixture_caveat]]。

## Specificity & Pitfalls

- **方向相反不是自相矛盾，是方法的必要对照**：风险基因富集在 L2/L5，但死后 DEG 在 L1–L3 升高（SCZD）或 L1/WM 升高（ASD）；把“风险基因层”直接当“病理层”是错误的解读，见 [[asd_sczd_gene_set_laminar_enrichment]] 的 pitfalls[r1]。
- **基因集版本敏感**：SFARI / Satterstrom 等清单会随版本更新，OR 估计随清单变化；报告时必须写明基因集来源与版本、基因数（如 102 / 53 / 49）[r1]。
- **层间功效极不均衡**：层特异 DEG 数 WM 9,124 vs **L3 183**；L3 的低富集很可能只是**统计功效不足**，不得读作“L3 无疾病关联”[r1]。
- **集合间重叠破坏独立性**：ASD 相关的四套基因集彼此重叠；多个“显著富集”不构成独立复现[r1]。
- **遗传力富集 ≠ 层特异致病**：分层遗传力与层富集一致只说明**层向表达的基因在这些层里富集**，不证明因果方向[r1]。
- **参照系单一**：层谱来自 **3 名神经正常供体的 BA46**；跨脑区（BA10、ACC）与跨疾病外推未验证[r1]。
- **不能用于个体水平预测**：这是**基因集级**的群体统计，不是分层风险评分；不可作为个体诊断依据。

## References

- [r1] Maynard, K. R., Collado-Torres, L., Weber, L. M., Uytingco, C., Barry, B. K., Williams, S. R., ... & Jaffe, A. E. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. Nature Neuroscience, 24(3), 425-436. 10.1038/s41593-020-00787-0 | year: 2021 | if: 21.2 | weight: 18.7

## Notes

- **所属上下文**：[[maynard2021_dlpfc_visium_spatial_libd]]。
- **结果页**：[[asd_sczd_gene_set_laminar_enrichment]]；**统计基础**：[[layer_enrichment_de_linear_mixed_model]]；**实现**：[[spatial_libd_annotated_reference]]。
- **相关缺口论证**：突触风险基因的亚细胞区室（neuropil）不在层谱分析口径内，见 [[neuropil_synaptic_compartment_risk]]。
- **待补**：本页未展开具体的富集检验实现（Fisher vs 超几何 vs 排序富集）与多重比较校正策略，复现应以 spatialLIBD 的代码为准。