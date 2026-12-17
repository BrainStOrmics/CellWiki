---
id: skin_keratinocyte_differentiated_inflammatory_kc_star
type: cell_identity
granularity: cell_state
title: Inflammatory Differentiated Keratinocyte (Differentiated KC*, ICAM1+ TNF+ CCL20+ NIPAL4+ SPINK5+)
aliases: [Differentiated KC*, Inflammatory Differentiated KC, KC*, Differentiated KC star, ICAM1+ keratinocyte, CCL20+ keratinocyte]
cl_id: CL:0000312
parent: epithelial_cell
confused_with: [skin_keratinocyte_basal_undifferentiated, skin_fetal_epidermis_simple_keratin]
core_signature:
  rna:
    pos: [ICAM1, TNF, CCL20, NIPAL4, SPINK5]
    lo: [TP63, ITGA6, KRT1, KRT10]
    neg: [KRT5, KRT14]
  protein:
    pos: [ICAM1]
    neg: [CD49f]
---

# Inflammatory Differentiated Keratinocyte (Differentiated KC\*)

> Reynolds 2021 定义的新型**炎症性分化角质形成细胞**状态：仍处分化层但**下调**基底/终末分化门控（`TP63/ITGA6`-low、`KRT1/KRT10`-low），同时高表达免疫黏附与警报趋化程序（`ICAM1+ TNF+ CCL20+ NIPAL4+ SPINK5+`）；是银屑病中最稳定扩增的表皮状态。

## Contexts

### Homo sapiens · Skin (normal)  <!-- adult interfollicular epidermis, baseline -->
- **RNA** (`scRNA 10x 3′`): +ICAM1[r1], +TNF[r1], +CCL20[r1], +NIPAL4[r1], +SPINK5[r1]; lo:TP63[r1], lo:ITGA6[r1], lo:KRT1[r1], lo:KRT10[r1]
- **Composition**: 稳态表皮中比例低，未进入主导的 basal/proliferating/differentiated 三态主轴[r1]

### Homo sapiens · Skin (psoriasis)
- **RNA** (`scRNA 10x 3′`): 显著扩增 —— 非皮损 p=2.3×10⁻²；皮损 p=1.5×10⁻⁴ vs 健康皮肤[r1]
- **Delta**: 银屑病皮损中扩增幅度最大的表皮状态之一；AD 侧未见等价显著方向（AD 以增殖态与非皮损扩增为主）[r1]
- **Co-expression (lesional differentiated KCs)**: 皮损分化角质形成细胞另上调警报素 +S100A7[r1], +S100A8[r1], +S100A9[r1]、丝氨酸蛋白酶抑制剂 +SERPINB4[r1], +SERPINB13[r1]、干扰素应答 +IFI27[r1], +IFITM1[r1]

### Homo sapiens · Skin (atopic dermatitis, lesional)
- **RNA** (`scRNA 10x 3′`): 分化层整体在 AD/银屑病皮损均富集；`ICAM1/TNF/CCL20` 炎症程序与 S100 警报素共上调[r1]
- **Caveat**: 作者未给出 KC\\* 在 AD 侧的独立显著性检验值，仅报告其在银屑病的 p 值[r1]

## Distinguishing

- **vs [[skin_keratinocyte_basal_undifferentiated]]**: 本页 `TP63/ITGA6`-low 且 `-KRT14/-KRT5`；基底态为 `+TP63/+ITGA6/+CAV1/2`[r1]。
- **vs 经典 Differentiated（KRT1+ KRT10+ CNFN+ FLG+ IVL+）**: 关键区别是 **`KRT1/KRT10` 低** + `ICAM1/CCL20/NIPAL4/SPINK5` 高 —— 即「分化层位置的炎症偏离态」，而非终末分化完成态[r1]。
- **vs [[skin_fetal_epidermis_simple_keratin]]**: 胎儿表皮为 `KRT8/18/19+` 简单上皮角蛋白，无成人鳞状分化/屏障基因；本页仍带成人表皮分化层背景[r1]。

## Annotation Pitfalls

- **`NIPAL4`/`SPINK5` 常被当作「正常屏障/鱼鳞病」标记**：本页将其与 `ICAM1/TNF/CCL20` 共表达一同读取 —— 单凭 `NIPAL4+` 不能判为正常分化态[r1]。
- **星号命名易被规范化丢弃**：`Differentiated KC*` 的 `*` 是其与经典 Differentiated 区分的关键，跨图谱映射时必须保留（收入 `aliases`）[r1]。
- **`TNF` mRNA 在 10x 3′ 低丰度**：`TNF`/`CCL20` 单基因 dropout 常见，判定应以 `ICAM1 + CCL20` 为主、`TNF` 为辅[r1]。
- **不得与 LB-low/SOX9 轨迹直接对应**：两条基底→分化轨迹（见 [[skin_basal_keratinocyte_dual_differentiation_trajectories_irf1_sox9]]）定义在泛分化程序上，本文未把 KC\\* 指定为其中任一轨迹的终点[r1]。

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- 相关页：[[skin_keratinocyte_basal_undifferentiated]]（本状态的来源层）、[[skin_mammoplasty_top_reticular_dermis_sampling_caveat]]（取材偏置）。
- 同图谱背景见 [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]]。