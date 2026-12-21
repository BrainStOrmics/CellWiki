---
id: skin_keratinocyte_basal_undifferentiated
type: cell_identity
granularity: cell_state
title: Undifferentiated Epidermal Basal Keratinocyte (KRT5+ KRT14+ TP63+ ITGA6+ CAV1/2+ PPP3CA+)
aliases: [Undifferentiated KC, Basal Keratinocyte (Undifferentiated), Basal KC, KRT14+ basal keratinocyte, CD49f-hi keratinocyte, Undifferentiated, Proliferating KC, Differentiated KC]
cl_id: CL:0002187
parent: epithelial_cell
confused_with: [skin_keratinocyte_differentiated_inflammatory_kc_star, skin_fetal_epidermis_simple_keratin, basal_cell_proximal_airway]
core_signature:
  rna:
    pos: [KRT5, KRT14, TP63, ITGA6, CAV1, CAV2, PPP3CA]
    neg: [KRT1, KRT10, LOR, FLG, IVL]
  protein:
    pos: [KRT5, KRT14, p63, CD49f]
    neg: [KRT1, KRT10]
---

# Undifferentiated Epidermal Basal Keratinocyte

> 表皮基底层未分化角质形成细胞（`KRT5+ KRT14+ TP63+ ITGA6+ CAV1/2+ PPP3CA+`），FACS 上富集于 **CD49f^hi** 门；Reynolds 2021 将其与**增殖态（Proliferating）**、**终末分化态（Differentiated）** 及新型炎症态 [[skin_keratinocyte_differentiated_inflammatory_kc_star]] 并列为四个主状态。

## Contexts

### Homo sapiens · Skin (normal)  <!-- adult interfollicular epidermis -->
- **RNA** (`scRNA 10x 3′`): +KRT5[r1], +KRT14[r1], +TP63[r1], +ITGA6[r1], +CAV1[r1], +CAV2[r1], +PPP3CA[r1], -KRT1[r1], -KRT10[r1]
- **Protein/FACS** (`contiguous-gate sort`): 富集于 **CD49f^hi**（ITGA6）门[r1]（流程见 [[skin_facs_epidermis_dermis_contiguous_gate_sort]]）
- **Parallel states（同图谱定义）**:
  - **Proliferating**: +CDK1[r1], +PCNA[r1], low `KRT1`/`KRT10`；在 AD 非皮损（p=6.5×10⁻¹⁰）与银屑病皮损（p=8.1×10⁻¹⁴）扩增
  - **Differentiated**: +KRT1[r1], +KRT10[r1], +CNFN[r1], +FLG[r1], +IVL[r1]
  - **Differentiated KC\\***: 见 [[skin_keratinocyte_differentiated_inflammatory_kc_star]]

### Homo sapiens · Skin (atopic dermatitis / psoriasis, lesional)
- **RNA** (`scRNA 10x 3′`): 未分化态表型偏移 —— lesional 中 ↓CAV1/2[r1], ↓KRT14[r1], ↓DUSP10[r1]；↑FOS[r1], ↑JUNB[r1], ↑CDKN1A[r1], ↑MAFB[r1]
- **Interpretation**: 该极性（即刻早期基因/AP-1 ↑、`CDKN1A`↑ = 分化/周期阻滞倾向、基底极性基因 ↓）与「基底身份保留但进入应激-活化态」一致[r1]
- **Delta**: 增殖态（CDK1+ PCNA+）是 AD/银屑病中最显著扩增的基底侧状态；分化态与 Differentiated KC\\* 亦在 lesional 富集[r1]
- **Trajectory**: 基底→分化存在**两条**路径（LB-high/IRF1 与 LB-low/SOX9），见 [[skin_basal_keratinocyte_dual_differentiation_trajectories_irf1_sox9]]；两路径的起始细胞均落在本状态[r1]

### Homo sapiens · Skin (fetal, 7–10 PCW)
- **RNA** (`scRNA 10x 3′`): 第一孕期表皮**不表达** `LOR/FLG/IVL` 及先天性鱼鳞病相关基因，以简单上皮角蛋白为主 —— 见 [[skin_fetal_epidermis_simple_keratin]][r1]

## Distinguishing

- **vs [[skin_keratinocyte_differentiated_inflammatory_kc_star]]**: 后者为 `TP63/ITGA6`-low、`KRT1/KRT10`-low 但 `ICAM1+ TNF+ CCL20+ NIPAL4+ SPINK5+`；本页为 `TP63+ ITGA6+ CAV1/2+` 且 `-ICAM1/-CCL20`[r1]。
- **vs Differentiated（KRT1+ KRT10+ CNFN+ FLG+ IVL+）**: 本页 `KRT1/KRT10`-low；终末分化基因（`LOR/FLG/IVL`）阳性即应判为分化态[r1]。
- **vs Proliferating（CDK1+ PCNA+）**: `MKI67/CDK1/PCNA` 高且 `KRT1/KRT10`-low 时归增殖态；本页增殖基因低[r1]。
- **vs [[skin_fetal_epidermis_simple_keratin]]**: 胎儿表皮以 `KRT8/18/19` 简单上皮角蛋白为主，`KRT5/KRT14/TP63` 的基底层程序在 7–10 PCW 尚未主导[r1]。
- **vs [[basal_cell_proximal_airway]]（气道基底细胞）**: 共享 `TP63/KRT5`，但皮肤基底为 `KRT14+ ITGA6+ CAV1/2+ PPP3CA+` 且缺气道 `KRT8/SCGB1A1/FOXJ1/TPPP3` 相关程序；跨器官不可直接套用[r1]。

## Annotation Pitfalls

- **`KRT14` 的 lesional 下降 ≠ 身份丢失**：AD/银屑病 lesional 中 `KRT14` mRNA 显著下降（与 `CAV1/2`、`DUSP10` 同向），若以固定阈值门控会把真实基底细胞划出。建议以 `KRT5 + TP63 + ITGA6` 组合判定，`KRT14` 只作强度指标[r1]。
- **`FOS`/`JUNB` 不是疾病特异标志**：解离本身即可诱导即刻早期应激基因（作者自陈解离协议改变基因表达；去除解离应激模块后主要结论仍成立）[r1] —— 判读 lesional 的 `FOS/JUNB` 上调须以非皮损同流程样本作对照。
- **`CD49f^hi` 门富集 ≠ 纯度证明**：`ITGA6` 亦表达于其他上皮干细胞/毛囊相关细胞，而本图谱**未充分采样毛囊/附件**（见 [[skin_mammoplasty_top_reticular_dermis_sampling_caveat]]）[r1]。
- **基底–分化边界非二分**：两条分化轨迹（IRF1/LB-high 与 SOX9/LB-low）说明「基底」向分化的过渡是双通道的，单条伪时序会把两条路径混读[r1]。

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- 家族索引：[[skin_keratinocyte_differentiated_inflammatory_kc_star]]（炎症分化态）、[[skin_basal_keratinocyte_dual_differentiation_trajectories_irf1_sox9]]（双轨迹）、[[skin_fetal_epidermis_simple_keratin]]（胎儿对照）。
- 同图谱背景见 [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]]。