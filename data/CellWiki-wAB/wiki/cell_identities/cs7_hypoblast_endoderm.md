---
id: cs7_hypoblast_endoderm
type: cell_identity
granularity: cell_type
title: CS7 Hypoblast — Primitive Extra-Embryonic Endoderm Subcluster of the Four-Part CS7 Endoderm Partition
aliases: [hypoblast, CS7 hypoblast, primitive endoderm, Hypoblast]
cl_id: CL:0000221
parent: endoderm
confused_with: [cs7_yolk_sac_endoderm_gjb1, cs7_endoderm_de1_proliferative_caudal, cs7_endoderm_de2_anterior_hhex_otx2_cer1]
---

# CS7 Hypoblast

> CS7 内胚层**四分区**中最 primitive 的胚外内胚层亚簇（Hypoblast · YSE · DE1 · DE2）；与 [[cs7_yolk_sac_endoderm_gjb1]]、[[cs7_endoderm_de1_proliferative_caudal]]、[[cs7_endoderm_de2_anterior_hhex_otx2_cer1]] 同为**空间上可分离**的四个亚簇。

## Contexts

### Homo sapiens · Embryonic disc (CS7 gastrula / extra-embryonic endoderm)
- **RNA** (`Smart-seq2`, full-length): 属于 CS7 内胚层四分区之一，与其余三簇在**转录层可分**[r1]
- **Spatial** (`dissection metadata`): 区域标签（yolk sac / rostral / caudal）与簇身份**共同**用于四分区判定[r1]

### Mus musculus · Embryo (E7.25, reference atlas)
- **RNA** (`scRNA`, cross-species reference): CS7 hypoblast 与鼠 E7.25 的 **VE / ExE endoderm** 参考簇交叉验证[r1]

## Distinguishing

- **vs [[cs7_yolk_sac_endoderm_gjb1]]**: 两者同属胚外内胚层，但为**互斥亚簇**；YSE 由 `Gjb1` 标记（鼠 E7.0 HCR 验证）[r1]，hypoblast 为该分区中更 primitive 的一支。
- **vs [[cs7_endoderm_de1_proliferative_caudal]] / [[cs7_endoderm_de2_anterior_hhex_otx2_cer1]]**: 定型内胚层两簇为**胚胎**身份（DE2 = `+CER1 +HHEX +OTX2 +SHISA2`）[r1]；hypoblast 为胚外身份。
- **vs [[cs7_primitive_streak_tbxt_snai1]]**: PS 为 `+TBXT`、`+SNAI1` 上升的 gastrulating epiblast 来源；hypoblast 为 `-TBXT`[r1]。

## Annotation Pitfalls

- **四分区的一级粒度**：CS7 内胚层**只**报告了 4 个亚簇，未对 hypoblast 再做亚聚类；把「hypoblast」当作可再分的多态谱系属过度解读[r1]。
- **`CL:0000221` 的语义落差**：该 CL 为「primitive endoderm」通名（胚后晚期下胚层），而此处为 CS7 时相的解剖簇；引用须写 `CS7 / Tyser 2021` 限定名[r1]。
- **n=1 胚胎**：全部结论基于单个 CS7 胚胎（1,195 QC-passed cells），四分区比例不可外推为人群分布[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. | year: 2021 | if: 50.5 | weight: 48

## Notes

- 本页与 [[cs7_yolk_sac_endoderm_gjb1]] 共享 `parent: endoderm`，但**不得**互相替代。
- 相关 feature：[[human_mouse_gastrulation_emt_divergence_snai2_tdgf1_fgf8_fgf2_msgn1]]。