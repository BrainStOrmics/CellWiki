---
id: beige_adipocyte_mad1c_prdm16_ucp1
type: cell_identity
granularity: cell_state
title: Mouse Beige Adipocyte mAd1C
aliases: [mAd1C, mAd1 subcluster C, mouse beige adipocyte, Prdm16+ Ucp1+ adipocyte, browning adipocyte]
cl_id: CL:0000447
parent: adipocyte_mouse_diet_subpopulations
confused_with: [adipocyte_thermogenic_ebf2_had6]
core_signature:
  rna:
    pos: [Ucp1, Cidea, Prdm16, Ppargc1a]
---

# Mouse Beige Adipocyte mAd1C

> 小鼠 **mAd1** 亚群内部的产热性（米色/beige）子状态：`Prdm16+ Ppargc1a+ Ucp1+ Cidea+`。**仅在 chow 喂养小鼠中被回收**（HFD 数据中不存在该子簇），且在**腹股沟（ING ≈ human SAT）** depot 富集。这是本文小鼠侧唯一明确对应「米色脂肪细胞」的群体 [r1]。

## Contexts

### Mus musculus · Adipose tissue (chow, ING-enriched)
- **RNA** (`sNuc-seq`): +Ucp1[r1], +Cidea[r1], +Prdm16[r1], +Ppargc1a[r1]
- **Subclustering origin**: **仅对 chow 小鼠的 mAd1 做亚聚类**得到；因此只有当 mAd1 存在（chow 条件）时才谈得上 mAd1C[r1]
- **Split of mAd1**: 拆分同时给出 **mAd1B**（`Prdm16`/`Ppargc1a` 高）与 **mAd1C**（产热性，`Ucp1+ Cidea+`）——即「browning-primed（mAd1B 型，无 Ucp1）」与「产热终端（mAd1C 型，Ucp1+）」的区分[r1]
- **Depot**: **ING（腹股沟，白脂肪 SAT 对应）富集**，PG（perigonadal ≈ human VAT）中少[r1]

### Mus musculus · Adipose tissue (HFD)
- **RNA** (`sNuc-seq`): **未回收** —— HFD 条件下 mAd1 拆分不产生 mAd1C[r1]
- **Caveat**: 这既可能是 HFD 真地抑制了米色化，也可能与 mAd1 整体比例在 HFD 下降（见 [[adipocyte_mouse_diet_subpopulations]]）导致的**功效下降**有关；本文未区分二者[r1]

## Distinguishing

- **vs [[adipocyte_mouse_diet_subpopulations]]（mAd1 整体）**: mAd1 是 chow 关联亚群（`+Cyp2e1/+Fam13a` 高），其本身不定义为产热；mAd1C 是其内部**只占一小部分**的产热子簇。**不得**用 `mAd1` 标签指代产热脂肪细胞[r1]。
- **vs mAd1B**: mAd1B 为 `Prdm16`/`Ppargc1a` 高但**无 `Ucp1`/`Cidea`** 的 browning-primed 状态；`Ucp1+ Cidea+` 才是 mAd1C 的判别组合[r1]。
- **vs [[adipocyte_thermogenic_ebf2_had6]]（人 hAd6）**: **不可跨物种对应**。hAd6 以 `EBF2/ESRRG/PPARGC1A` 定义、**VAT 富集**、且**无 UCP1**；mAd1C 以 `Prdm16/Ucp1/Cidea` 定义、**ING 富集**、有完整产热程序。二者仅是「各自物种中与产热/米色相关的那一小群」，由于小鼠脂肪细胞与人 hAd 映射本来就很差，本页不建立任何等价关系（见 [[cross_species_wat_mapping_concordance_divergence]]）[r1]。

## Annotation Pitfalls

- **样本处理伪影（本文自陈）**: 分选 ING depot 时**切除腹股沟淋巴结**可能**去掉富含米色脂肪细胞的区域**，从而**低估** beige 群体——即在本文的 ING 数字下，mAd1C 的真实丰度可能仍被低估[r1]。
- **`Ucp1` 在 sNuc-seq 的检出**：核内 RNA 对短寿命/低丰度转录本检出敏感度有限；单凭 `Ucp1-` 不宜断言非米色，但本文的 mAd1C 是 `Ucp1+ Cidea+` 双阳组合，判据较稳健[r1]。
- **HFD 无 mAd1C 的读法**：不要写成「HFD 消除了米色脂肪细胞」；应写「HFD 数据的 mAd1 中未拆出 mAd1C 子簇」[r1]。
- **chow-only 子聚类**：mAd1C 只在 chow 侧的 mAd1 中定义，跨条件推广前须重聚类确认[r1]。
- **sNuc-seq 独有**：成熟脂肪细胞在 SVF scRNA-seq 中完全丢失（见 [[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]]）[r1]。

## References

- [r1] Emont, M. P., Jacobs, C., Essene, A. L., Pant, D., Tenen, D., Colleluori, G., ... & Rosen, E. D. (2022). A single-cell atlas of human and mouse white adipose tissue. Nature, 603(7903), 926-933. | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **无冷暴露/β3-激动剂处理**：本文小鼠为 13 周 60% HFD vs chow，**未**做冷刺激或 β3 激动，故 mAd1C 的比例仅代表**饲养温度下的基础米色化水平**；其「chow-only」很可能是基础状态差异而非最大可诱导能力差异。
- **谱系挂接**：`parent` 指向 [[adipocyte_mouse_diet_subpopulations]]（mAd1 所属的鼠脂肪细胞亚群体系）[r1]。
- 小鼠侧无 `EBF2` 直系对应的独立亚群页；若后续文献在小鼠 WAT 中回收 `Ebf2+` 产热群，须与本页分立并登记跨物种矛盾。