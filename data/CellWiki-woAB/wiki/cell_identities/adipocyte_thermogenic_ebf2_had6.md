---
id: adipocyte_thermogenic_ebf2_had6
type: cell_identity
granularity: cell_state
title: Human White Adipocyte hAd6 — Thermogenic/Beige-Like VAT State
aliases: [hAd6, human adipocyte 6, hAd6 thermogenic, beige-like human adipocyte, EBF2+ adipocyte, VAT thermogenic adipocyte]
cl_id: CL:0000448
parent: null
confused_with: [beige_adipocyte_mad1c_prdm16_ucp1, adipocyte_white_visceral_basal_had2]
core_signature:
  rna:
    pos: [EBF2, ESRRG, PPARGC1A]
    neg: [UCP1]
---

# Human White Adipocyte hAd6 — Thermogenic/Beige-Like VAT State

> 人类白色脂肪细胞的一个**几乎只出现在内脏脂肪（VAT）**的热生成/米色样状态。核心门控：`EBF2+ ESRRG+ PPARGC1A+`（+ axon guidance 程序），但**缺乏成熟棕色/米色脂肪细胞的 `UCP1` 高表达**，属于「白脂肪细胞中的 thermogenic-primed 状态」而非真正的米色脂肪细胞。仅能被单核 RNA-seq 回收 [r1]。

## Contexts

### Homo sapiens · Adipose tissue (normal, VAT)
- **RNA** (`sNuc-seq`, 10x 3′ v3.1): +EBF2[r1], +ESRRG[r1], +PPARGC1A[r1], + axon-guidance 程序（`ROBO`/`SLIT`/`SEMA` 家族，作者仅作 pathway 层读出）[r1], + 线粒体氧化磷酸化相关基因[r1]
- **RNA** (`sNuc-seq`): **`UCP1` 不是 hAd6 的门控** —— 该状态的冷诱导 / 产热终端程序未被激活[r1]
- **Depot**: 几乎**仅**在 VAT（paired SAT/VAT 的 10 位供体中 VAT 富集，SAT 中极少）[r1], 与 [[adipocyte_white_visceral_basal_had2]] 共同构成 VAT 的脂肪细胞主体，但 hAd6 为小群体
- **Protein** (`IHC`): **EBF2 蛋白层验证**（人 WAT 切片 EBF2 阳性核），确认其不是纯聚类伪影[r1]
- **Spatial**: 无空间转录组；`EBF2` 阳性核的 IHC 分布提示与 VAT 基质–血管毗邻区相关[r1]

### Homo sapiens · Adipose tissue (obesity, VAT)
- **RNA** (`sNuc-seq`): hAd6 的比例**可能随 BMI 升高**（作者表述为 possible positive association；但同队列「无任何 WAT 细胞类型与 BMI 显著关联」的 CELLECT 结果，宏观 BMI 比例效应整体为阴性）[r1]
- **Genetic** (`GWAS`, VATadj-BMI): `EBF2` **启动子上游 ~15 kb 的 SNP** 与**BMI 校正后的 VAT 面积（VATadj-BMI）**显著关联：MAF 0.23，**β = 0.062 SD/allele，p = 1.0×10⁻¹²**[r1]
- **Functional**: 分选后 **hAd6-high** 细胞的 ex vivo 培养物显示**更高的线粒体荧光强度**与**更高的 thermogenic 基因表达**[r1]

## Distinguishing

- **vs [[adipocyte_white_visceral_basal_had2]]（VAT basal）**: 两者同为 VAT 主导，但 hAd2 是 `EBF2-lo ESRRG-lo PPARGC1A-lo` 的「bland」VAT 基底状态（约占 VAT 脂肪细胞核 ~60%），hAd6 是其稀有、代谢程序活跃的对立端；判别须靠 `EBF2/ESRRG/PPARGC1A` 三基因面板而非 depot 本身[r1]。
- **vs [[beige_adipocyte_mad1c_prdm16_ucp1]]（小鼠 mAd1C）**: **不可跨物种对应**。小鼠 mAd1C 是 `Prdm16+ Ppargc1a+ Ucp1+ Cidea+` 的**真产热米色脂肪细胞**（且仅在 chow 小鼠、ING 富集）；人 hAd6 **不表达 Ucp1/UCP1 产热终端程序**，且是 **VAT** 富集。小鼠白色脂肪细胞整体与人 hAd1–hAd7 映射很差（见 [[cross_species_wat_mapping_concordance_divergence]]）[r1]。
- **vs 棕色脂肪细胞（BAT）**: hAd6 来自 WAT 采样，无 UCP1；本文未在 BAT 中取样，不做等价声明[r1]。
- **环境 RNA 陷阱（ambient）**: hAd6 簇的**神经元/轴突标记 `TUBB3`、`UCHL1` 是 ambient 来源**，其与 hAd6 丰度相关被作者作为**VAT 神经支配（innervation）的 proxy**读取——**不可**据此把 hAd6 注释为神经元或神经–脂肪双合体，也不可把 `TUBB3+` 当作 hAd6 门控[r1]。

## Annotation Pitfalls

- **只对 VAT 成立**：若只用 SAT 样本做聚类，hAd6 会被低估到近乎缺失；跨 depot 合并聚类时 hAd6 的相对丰度会被 SAT 的 hAd1/3/4 稀释[r1]。
- **`UCP1` 阴性 ≠ 非产热相关**：hAd6 的读法是「thermogenic-primed / beige-adjacent 的转录状态」，其 `PPARGC1A`/`ESRRG` 程序 + ex vivo 线粒体强度证据支持这一读法；但缺少 UCP1 意味着**不能**按棕色/米色脂肪细胞的标准门控来检索它[r1]。
- **sNuc-seq 独有**：成熟脂肪细胞在胶原酶解离的 SVF scRNA-seq 中完全丢失（Drop-seq 从未回收成熟脂肪细胞），因此 hAd6 只可能在 single-nucleus 数据中出现（见 [[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]]）[r1]。
- **`TUBB3`/`UCHL1` 不可作门控**（见上）。
- **EBF2 SNP 的效应方向**：该 SNP 关联的是 **VAT 面积（VATadj-BMI）**，不是 BMI 本身；不可写成「EBF2 变异决定 BMI」[r1]。

## References

- [r1] Emont, M. P., Jacobs, C., Essene, A. L., Pant, D., Tenen, D., Colleluori, G., ... & Rosen, E. D. (2022). A single-cell atlas of human and mouse white adipose tissue. Nature, 603(7903), 926-933. | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **跨模态解耦**：hAd6 的身份由**核内转录程序**（EBF2/ESRRG/PPARGC1A）建立，其功能读法是**线粒体强度**（ex vivo 荧光）——两者不在同一模态，注释时不要用一个模态否证另一个。
- **遗传学接口**：`EBF2` 启动子上游 15 kb SNP 是本文中**唯一**与脂肪分布表型（VATadj-BMI）直接对应的细胞状态级遗传证据，可作为 VAT 特异性脂肪细胞状态的候选调控节点（见 [[white_adipocyte_subpopulation_pparg_whr_axis]] 讨论的共享 PPARG 轴是另一条独立轴）。
- **PPARG**：所有 adipocyte 子群体共享 `PPARG` 且与 BMI 校正 WHR 相关，hAd6 亦然——这是**泛脂肪细胞轴**，不构成 hAd6 的特异判别依据[r1]。