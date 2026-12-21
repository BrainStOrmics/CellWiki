---
id: adipocyte_mouse_diet_subpopulations
type: cell_identity
granularity: cell_state
title: Mouse White Adipocyte Subpopulations mAd1–mAd6
aliases: [mAd1, mAd2, mAd3, mAd4, mAd5, mAd6, mouse white adipocyte, mouse adipocyte subpopulations, Murine WAT adipocyte]
cl_id: CL:0000448
parent: null
confused_with: [adipocyte_white_subcutaneous_basal_had1, adipocyte_thermogenic_ebf2_had6]
core_signature:
  rna:
    pos: [Cyp2e1, Fam13a]
    lo: [Cfd]
---

# Mouse White Adipocyte Subpopulations mAd1–mAd6

> 小鼠白色脂肪组织的成熟脂肪细胞被分为 **mAd1–mAd6** 六个亚群。与人类脂肪细胞亚群**按 depot（SAT/VAT）结构化**截然不同，小鼠亚群**几乎无 depot 富集、却强烈依赖饮食（chow vs HFD）**：mAd1–mAd3 与 chow 关联、mAd4–mAd6 与 HFD 关联。**小鼠脂肪细胞与人 hAd1–hAd7 映射很差**，是跨物种翻译的关键限制。仅能被单核 RNA-seq 回收 [r1]。

## Contexts

### Mus musculus · Adipose tissue (chow, ING + PG)
- **RNA** (`sNuc-seq`): mAd1、mAd2、mAd3 为 **chow 关联**亚群；通路读法为**脂质处理/代谢**程序[r1]
- **RNA**: +Cyp2e1[r1], +Fam13a[r1] —— 在**几乎全部**亚群中都是 chow 高、HFD 低[r1]
- **RNA**: +Cfd（adipsin）由 **mAd3** 主导驱动；HFD 后 mAd3 比例下降 → `Cfd` 整体下降[r1]
- **RNA**: +Slc5a7[r1], +Dclk1[r1] —— HFD 后**仅在 chow 关联的 mAd1–mAd4** 中上升（不在 mAd5/mAd6 中）[r1]
- **Depot**: **几乎无 depot 富集**（ING 91,252 核 vs PG 106,469 核中，亚群比例相近）[r1]

### Mus musculus · Adipose tissue (13-week 60% HFD, ING + PG)
- **RNA** (`sNuc-seq`): mAd4、mAd5、mAd6 为 **HFD 关联**亚群；mAd1/mAd3 比例下降、mAd4/mAd5 上升[r1]
- **RNA** (通路层): HFD 关联亚群富集 **HIF-1 signaling、actin cytoskeleton、NF-κB**[r1]
- **RNA**: +Sept9[r1], +Cdkn1a[r1], +Fgf13[r1] —— HFD 后**广泛**上升（跨多数亚群）[r1]
- **RNA**: **mAd5** 在 lipogenic（脂肪生成）基因上最高[r1]
- **Chow-only subclustering**: 仅在 chow 小鼠中对 mAd1 做亚聚类，得到 mAd1B（`Prdm16`/`Ppargc1a` 高）与 **mAd1C**（产热性米色脂肪细胞，见 [[beige_adipocyte_mad1c_prdm16_ucp1]]）；**mAd1C 在 HFD 数据中未被回收**[r1]

### Mus musculus · Adipose tissue (sex-specific contaminants)
- **RNA** (`sNuc-seq`, male): +Dcdc2a —— **雄性**特异的上皮污染信号，定位为 PG/附睾–生殖道来源[r1]
- **RNA** (`sNuc-seq`, female): +Erbb4 —— **雌性**特异的上皮污染信号，定位为 ING/乳腺样组织来源[r1]
- **Annotation note**: 这两者是**采样污染**而非脂肪细胞亚群；按性别区分注释[r1]

## Distinguishing

- **vs 人类 hAd1–hAd7（[[adipocyte_white_subcutaneous_basal_had1]] 等）**: **映射很差**。人类亚群是 depot 结构化的（hAd1/3/4/7 SAT，hAd2/6 VAT），小鼠亚群是 diet 结构化的；本文用 multimodal reference mapping 在 orthologs 上做跨物种映射，结果**脂肪细胞与巨噬细胞亚群对应最差**（而血管、ASPC、非巨噬免疫细胞对应良好）——详见 [[cross_species_wat_mapping_concordance_divergence]]。**禁止**把 mAd 与 hAd 编号一一对应[r1]。
- **vs [[beige_adipocyte_mad1c_prdm16_ucp1]]（mAd1C）**: mAd1C 是 mAd1 内部的**chow-only 产热子状态**，本页只把 mAd1 作为一个整体亚群；任何 `Ucp1+ Cidea+` 的产热读法都必须走子页，不可用 mAd1 标签代替[r1]。
- **`Cfd` 极性陷阱**: `Cfd`（adipsin）在**人类 hAd3** 是最高的亚群标志（[[adipocyte_lipogenic_dgat2_had3]]），在小鼠则由 **mAd3** 驱动且随 HFD **下降**；两侧的亚群载体与饮食极性不可互推[r1]。

## Annotation Pitfalls

- **`mAd` 编号不可跨数据集复用**：编号来自本文 Louvain 聚类 + chow/HFD 拆分体系；换数据集须重新核对 marker，不得直接沿用 `mAd1` 等标签。
- **饮食 vs depot 的混淆**：因为小鼠亚群几乎无 depot 富集，**depot 差异在小鼠脂肪细胞里基本读不出来**；若在小鼠数据中观察到「PG vs ING 的脂肪细胞差异」，优先怀疑是 diet/性别/采样污染而非 depot 程序[r1]。
- **人鼠采样态不同**：人样本为**禁食**状态、小鼠为**自由进食**，本身即引入状态差异（如 insulin signaling）——不可把人鼠脂肪细胞亚群的差异全部归因为物种生物学[r1]。
- **sNuc-seq 独有**：成熟脂肪细胞在胶原酶解离的 SVF scRNA-seq 中完全丢失（见 [[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]]）[r1]。
- **亚群阈值**：本文丢弃 <50 细胞的亚簇，故极稀有状态在小鼠侧可能已丢失[r1]。
- **`Dcdc2a+` / `Erbb4+`**: 见上，为性别特异上皮污染，**不得**当作脂肪细胞亚群纳入比例统计[r1]。

## References

- [r1] Emont, M. P., Jacobs, C., Essene, A. L., Pant, D., Tenen, D., Colleluori, G., ... & Rosen, E. D. (2022). A single-cell atlas of human and mouse white adipose tissue. Nature, 603(7903), 926-933. | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **WHR 遗传学接口（小鼠侧）**: 小鼠中 WHR 关联到**脂肪细胞与 pre-adipocyte**，HDL/TG 关联到白色脂肪细胞——作者据此提出**脂肪细胞分化**是 WHR 的主要决定因素（见 [[white_adipocyte_subpopulation_pparg_whr_axis]]）[r1]。
- **肥胖重塑**: HFD 引起**以 PG 为主的巨噬细胞大量扩张**、其他免疫细胞比例被稀释下降，而脂肪细胞亚群本身则发生 mAd 组成重排（chow-关联 → HFD-关联）；两者是不同的重塑轴（见 [[obesity_macrophage_expansion_depot_specific]]）[r1]。
- **子页**: [[beige_adipocyte_mad1c_prdm16_ucp1]]（mAd1C，chow-only 产热状态）。