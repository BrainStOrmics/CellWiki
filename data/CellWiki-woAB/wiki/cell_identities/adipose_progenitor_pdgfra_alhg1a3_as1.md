---
id: adipose_progenitor_pdgfra_alhg1a3_as1
type: cell_identity
granularity: cell_type
title: Adipose Stem and Progenitor Cell (ASPC)
aliases: [ASPC, hASPC1-6, mASPC1-6, adipose stem and progenitor cell, adipose progenitor, WAT progenitor, PDGFRA+ progenitor]
cl_id: CL:0002332
parent: null
confused_with: [adipocyte_mouse_diet_subpopulations]
core_signature:
  rna:
    pos: [PDGFRA, ALDH1A3, EPHA3, ICAM1, DPP4]
---

# Adipose Stem and Progenitor Cell (ASPC)

> 白色脂肪组织的**基质–血管组分（SVF）祖细胞区室**，全部 `PDGFRA/Pdgfra+`。本文细分为 **6 个人类（hASPC1–hASPC6）** 与 **6 个小鼠（mASPC1–mASPC6）** 亚群，并可与既有文献中的 `Icam1+` committed、`Dpp4+` early、`Cd142+` Areg 祖细胞整合。是**跨物种对应最好**的区室之一（与血管、非巨噬免疫细胞同列）[r1]。

## Contexts

### Homo sapiens · Adipose tissue (normal, SAT + VAT)
- **RNA** (`sNuc-seq`, 10x 3′ v3.1): +PDGFRA[r1]（**全部** hASPC1–6 阳性，是泛 ASPC 门控）
- **RNA** (`Drop-seq` SVF scRNA-seq, SAT): ASPC 在 SVF 单细胞数据中同样可回收（与成熟脂肪细胞不同，见 [[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]]）[r1]
- **hASPC2**: +ALDH1A3（高） —— 对应**多能 reticular-interstitium 样**祖细胞状态[r1]
- **hASPC4**: +EPHA3 —— 对应 Areg（**抗脂肪生成**）群体[r1]
- **Depot bias**: hASPC1 / hASPC4 / hASPC5 为 **SAT 偏倚**；hASPC3 / hASPC6 为 **VAT 偏倚**[r1]

### Homo sapiens · Adipose tissue (obesity, SAT)
- **RNA** (`sNuc-seq`, BMI 分层): **hASPC4 与 hASPC5 比例随 BMI 上升**（限 SAT）[r1]
- **Bulk deconvolution** (`METSIM`, 331 men, SAT): ASPC 丰度与 BMI **正相关**（与脂肪细胞丰度负相关相对立）[r1]
- **Functional** (`ex vivo`, 57 个 ASPC 分化培养 + LipocyteProfiler): 14 天 ASPC 分化体系中，**hAd2/hAd6 在 visceral 培养中富集**、**hAd4 在 subcutaneous 培养中过表达**——提示 ASPC 的 depot 来源决定了其下游脂肪细胞状态产出[r1]

### Mus musculus · Adipose tissue (chow, ING + PG)
- **RNA** (`sNuc-seq`): +Pdgfra[r1]（全部 mASPC1–6）
- **mASPC2**: +Aldh1a3（高） —— 与 hASPC2 同源样状态；**ING 富集**[r1]
- **mASPC4**: +Epha3 —— 与 hASPC4 对应的 Areg 样群体[r1]
- **Depot bias**: mASPC2 **ING 富集**；mASPC5 / mASPC6 **EPI（PG）富集**[r1]

### Mus musculus · Adipose tissue (13-week 60% HFD)
- **RNA** (`sNuc-seq`): **HFD 显著增加 PG 的 mASPC6（pre-adipocyte）**，同时 **mASPC2 在 PG 中丢失** —— 作者据此提出**脂肪生成被「内脏门控」**：HFD 只在 PG 促进 adipogenesis[r1]

## Distinguishing

- **vs [[adipocyte_mouse_diet_subpopulations]] / 成熟脂肪细胞**: ASPC 是 `PDGFRA+` 的**非脂滴**基质祖细胞；成熟脂肪细胞在 sNuc-seq 中以大脂滴形态与 `PPARG`/`DGAT2` 等脂代谢程序区分。ASPC 门控**不得**用于识别成熟脂肪细胞[r1]。
- **ASPC 亚群的判别锚**: `ALDH1A3` 高 = AS2（早期多能 reticular-interstitium 样）；`EPHA3+` = AS4（Areg / 抗脂肪生成）。这两个是本文给出的**最可复用的亚群级锚点**，其余亚群以组合表达 + depot 偏倚区分[r1]。
- **与既有命名体系的整合**: 本文的 ASPC 亚群与已发表的 `Icam1+`（committed）、`Dpp4+`（early）、`Cd142+`（Areg）群体**聚到一起**，即跨研究会聚；引用时须写明所用名称体系[r1]。

## Annotation Pitfalls

- **`PDGFRA+` 不是 ASPC 专属**：周细胞（pericyte）、SMC 与部分成纤维/间质细胞亦可表达；ASPC 判据须为 `PDGFRA+` **且** 排除周细胞/SMC 的收缩器与血管壁程序（血管区室见 [[cross_species_wat_mapping_concordance_divergence]]）[r1]。
- **modality 差异**：ASPC 在 Drop-seq SVF 单细胞与 sNuc-seq 中均可回收，但 **sNuc-seq 相对富集血管细胞、巨噬细胞与间皮细胞**（胶原酶对这类细胞解离不足）；因此 ASPC 的相对比例在两种模态下**不可直接比较**[r1]。
- **`Aldh1a3` 的物种大小写**：人写 `ALDH1A3`、鼠写 `Aldh1a3`；跨物种同源不等于同一状态[r1]。
- **HFD 的 depot 特异性**：mASPC6 的增加**只在 PG**；把该结论写成「HFD 增加脂肪生成」而不加 depot 限定即为错误[r1]。
- **BMI 与 ASPC 比例的混合信号**：CELLECT 中**无任何 WAT 细胞类型与 BMI 显著关联**，而 METSIM 去卷积显示 ASPC 丰度与 BMI 正相关——两者是**不同统计口径**（遗传度富集 vs bulk 去卷积相关），不可互证[r1]。

## References

- [r1] Emont, M. P., Jacobs, C., Essene, A. L., Pant, D., Tenen, D., Colleluori, G., ... & Rosen, E. D. (2022). A single-cell atlas of human and mouse white adipose tissue. Nature, 603(7903), 926-933. | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **跨物种一致性**: ASPC、血管与非巨噬免疫细胞是小鼠→人映射良好的三个区室；脂肪细胞与巨噬细胞亚群则映射很差（见 [[cross_species_wat_mapping_concordance_divergence]]）——因此 ASPC 是全库中最适合做鼠→人机制外推的脂肪组织祖细胞参照。
- **CellPhoneDB**: 小鼠 HFD 中配体–受体互作强度普遍上升，**最显著的是 ASPC–adipocyte、pericyte、SMC 相关互作**——ASPC 是肥胖重塑中的信号枢纽（见 [[adipocyte_angiogenic_jag1_vegfc_notch3_kdr_axis]]）[r1]。
- **WHR 遗传学**: 小鼠 WHR 关联到**脂肪细胞与 pre-adipocyte**，与 ASPC（pre-adipocyte）的谱系地位相呼应（见 [[white_adipocyte_subpopulation_pparg_whr_axis]]）[r1]。