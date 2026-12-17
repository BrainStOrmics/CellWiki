---
id: ckd_ic_to_pc_shift_metabolic_acidosis
type: feature
feature_kind: program
title: CKD IC→PC Shift with HES1 Up and Fibrosis (folic-acid CKD model + 91 human CKD biopsies)
aliases: [IC-to-PC shift in CKD, CKD collecting duct remodeling, metabolic acidosis IC-PC imbalance]
modalities: [rna, bulk_deconvolution, histopathology]
key_cells: [kidney_intercalated_cell_atp6v1b1, kidney_principal_cell_aqp2, kidney_collecting_duct_transitional_cell]
---

# CKD IC→PC Shift with HES1 Up and Fibrosis

> 慢性肾病中集合管**间插细胞比例下降、主细胞比例上升**（IC→PC 位移），伴 Notch 靶基因 `Hes1`/`HES1` 升高与更差的纤维化评分；该位移被作者提出为 CKD **代谢性酸中毒**的候选原因，而非结果[r1]。

## Composition / Mapping

- **叶酸（folic-acid）诱导小鼠 CKD**：集合管中原本 **IC/PC 交替分布**的空间图式丢失；`Aqp2+` 细胞↑、`ATP6V1B1+` 与 `ADGRF5+`（A-IC）细胞↓；去卷积复核复现 IC→PC 位移[r1]。
- **生理读数**：模型鼠**总血 CO₂ 下降**（代谢性酸中毒）——把细胞类型位移与器官级酸碱表型连起来[r1]。
- **人 CKD 活检（n=91；高血压性 + 糖尿病性）**：PC/IC 比值高于健康肾；`HES1`（活跃 Notch）升高；`HES1` 高者组织学纤维化评分更差[r1]。
- **机制连接**：与 [[notch_jag1_hes1_intercalated_to_principal_axis]] 同轴（IC `Jag1` → PC `Notch2`/`Hes1`）；与 [[collecting_duct_ic_pc_interconversion_plasticity]] 同一细胞过程的方向性位移[r1]。

## Cross-modal Behavior

- **RNA（小鼠模型 scRNA / 去卷积）**：位移由 `Aqp2` 与 `Atp6v1b1`/`Adgrf5` 的相反方向定义；去卷积由单细胞参考反推 bulk，故位移量级依赖参考集[r1]。
- **Bulk / 组织学（人）**：人侧主要读数为 PC/IC 比值与纤维化评分，属**相关性**；`HES1` 为 bulk 水平，细胞来源未在人组织内原位定位[r1]。
- **排除性对照**：PC **增殖**或 IC **死亡基因**升高都不能解释人肾 PC/IC 比值升高——与小鼠「转换非增殖驱动」一致[r1]。

## Specificity & Pitfalls

- **因果方向未定**：位移 → 酸中毒 vs 酸中毒/纤维化 → 位移，在本文数据中均能自圆其说；作者立场是「PC 对 Na/水/K 平衡不可替代，酸潴留被呼吸部分代偿」，故位移更像**原因**，但这仍是推断[r1]。
- **人侧无谱系追踪**：人 PC/IC 比值升高只能说明构成改变，不能证明来源是 IC 转分化（可能是选择性丢失或增殖差异，虽增殖/死亡基因未支持）[r1]。
- **`HES1` 非集合管专属**：Notch 靶基因在多种上皮中受诱导；引用升高需与 PC/IC 比值、纤维化评分同时报告[r1]。
- **纤维化共线**：`HES1` 与纤维化评分相关，但纤维化本身改变组织构成与 RNA 含量，去卷积/比值的稳健性需检验[r1]。
- **模型单一**：小鼠只有一个 CKD 模型（叶酸），无 UUO/5-6 肾切除对照；模型依赖性未排除[r1]。
- **治疗靶点属假说**：Notch 作为 CKD 治疗靶点为作者提议，缺乏阻断实验[r1]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- 归属 context：[[park2018_mouse_kidney_scrna_atlas]]。
- 与 [[monogenic_kidney_disease_celltype_specificity]] 的分工：后者是「基因 → 细胞类型」先验，本页是「疾病 → 细胞群体位移」。
- 待补：UUO/肾切除模型的同轴复核、人肾集合管 `HES1` 原位（RNAscope/IF）定位。