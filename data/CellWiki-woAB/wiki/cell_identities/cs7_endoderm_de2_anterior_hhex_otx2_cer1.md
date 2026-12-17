---
id: cs7_endoderm_de2_anterior_hhex_otx2_cer1
type: cell_identity
granularity: cell_type
title: Definitive Endoderm 2 (DE2) — Anterior Definitive Endoderm (HHEX+ OTX2+ SHISA2+ CER1+)
aliases: [DE2, Definitive Endoderm 2, anterior definitive endoderm, CS7 DE2]
cl_id: CL:0002323
parent: definitive_endoderm_mixl1_primitive_streak
confused_with: [cs7_endoderm_de1_proliferative_caudal, cs7_yolk_sac_endoderm_gjb1, cs7_hypoblast_endoderm]
core_signature:
  rna: { pos: [CER1, HHEX, OTX2, SHISA2], lo: [APOA2, TTR], neg: [TBXT, GJB1] }
---

# Definitive Endoderm 2 (DE2) — Anterior Definitive Endoderm

> CS7 胚胎的**前部**定型内胚层亚簇；核心门控：`CER1+ HHEX+ OTX2+ SHISA2+`。与 [[cs7_endoderm_de1_proliferative_caudal]] 共同构成「定型内胚层」两分，与 [[cs7_yolk_sac_endoderm_gjb1]] / [[cs7_hypoblast_endoderm]] 共同构成 CS7 内胚层的**四分区**。

## Contexts

### Homo sapiens · Embryonic disc (CS7 gastrula / anterior definitive endoderm)
- **RNA** (`Smart-seq2`, full-length): +CER1[r1], +HHEX[r1], +OTX2[r1], +SHISA2[r1], -TBXT[r1], -GJB1[r1]
- **RNA** (`Smart-seq2` isoform-level): `APOA2` 与 `TTR` 的**异构体结构**在 DE2 与 [[cs7_yolk_sac_endoderm_gjb1]]/#hypoblast 之间不同（长读长/全长建库方能分辨）[r1]
- **Spatial** (`dissection metadata`, rostral/caudal): **多数 DE2 细胞取自 caudal disk**，尽管其表达谱为 anterior 身份 —— 该身份判定**依赖区域元数据**（见 `## Annotation Pitfalls`）[r1]
- **RNA** (`gut endoderm` program): 肠内胚层 marker 在此阶段仅**弱表达**，不可作为 DE2 的确认门控[r1]

### Mus musculus · Embryo (E7.0, HCR reference)
- **Spatial** (`HCR`, n=4): `Cer1` / `Hhex` 在**前部胚胎内胚层**原位共现，与人类 DE2 谱对应[r1]

## Distinguishing

- **vs [[cs7_endoderm_de1_proliferative_caudal]]**: DE1 更**增殖**（cell-cycle phase 分布差异）且 caudal 富集；DE2 为 anterior 身份（`+CER1 +HHEX +OTX2 +SHISA2`）。两者**均以 caudal disk 为主要来源**，故区域元数据不能单独区分二者[r1]。
- **vs [[cs7_yolk_sac_endoderm_gjb1]]**: YSE 为胚外内胚层，`+Gjb1`（鼠 E7.0 HCR 验证）[r1]；DE2 为 `-GJB1`、`+CER1/HHEX`。
- **vs [[cs7_hypoblast_endoderm]]**: hypoblast 为更 primitive 的胚外内胚层亚簇，与 DE2 分属四分区两端[r1]。
- **vs [[cs7_primitive_streak_tbxt_snai1]]**: PS 为 `+TBXT`、`+SNAI1` 上升的 gastrulating epiblast；DE2 = `-TBXT`[r1]。

## Annotation Pitfalls

- **身份与取材区域解耦**：DE2 的 *anterior* 语义来自转录组，但其**细胞大多数取自 caudal disk**。若把区域标签当作身份标签，会把 DE2 误归为后部内胚层；反之若丢弃区域元数据，则 DE1/DE2 的区分度下降。**两个变量必须并列记录**[r1]。
- **肠内胚层 marker 的时相陷阱**：CS7 阶段 `gut endoderm` 程序仅弱表达，以成熟肠上皮 marker 作门控会系统性漏检 DE2[r1]。
- **n=1 胚胎**：本簇的分区与身份完全基于**单个 CS7 胚胎**（1,195 QC-passed cells）[r1]，跨个体稳健性未验证。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. | year: 2021 | if: 50.5 | weight: 48

## Notes

- 本页为 **CS7 胚胎特有**的解剖分区簇，**不是** CL:0002323 通名的等价物；引用时须写明 `CS7 / Tyser 2021` 体系限定名。
- 与 [[cs7_endoderm_de1_proliferative_caudal]] 共享 `parent: definitive_endoderm_mixl1_primitive_streak`。
- 相关 feature：[[human_mouse_gastrulation_emt_divergence_snai2_tdgf1_fgf8_fgf2_msgn1]]（人-鼠 EMT 分歧）、[[human_hematopoiesis_heterochrony_stage_offset_vs_mouse]]（人-鼠分期偏移）。