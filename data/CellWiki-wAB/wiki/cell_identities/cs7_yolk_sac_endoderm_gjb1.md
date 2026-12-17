---
id: cs7_yolk_sac_endoderm_gjb1
type: cell_identity
granularity: cell_type
title: CS7 Yolk Sac Endoderm (YSE) — Extra-Embryonic Endoderm Marked by Gjb1 (HCR-validated in mouse E7.0)
aliases:
- YSE
- Yolk Sac Endoderm
- yolk_sac_endoderm
- CS7 YSE
cl_id: CL:0002495
parent: endoderm
confused_with:
- cs7_hypoblast_endoderm
- cs7_endoderm_de1_proliferative_caudal
- cs7_endoderm_de2_anterior_hhex_otx2_cer1
core_signature:
  rna:
    pos:
    - GJB1
    neg:
    - CER1
    - HHEX
    - OTX2
    - TBXT
---

# CS7 Yolk Sac Endoderm (YSE)

> CS7 胚胎的**胚外**内胚层亚簇；核心门控：`GJB1+`（鼠 E7.0 HCR 原位于前部胚胎内胚层侧外推验证）。CS7 内胚层**四分区**之一（Hypoblast · YSE · DE1 · DE2）。

## Contexts

### Homo sapiens · Yolk sac (CS7 gastrula / extra-embryonic endoderm)
- **RNA** (`Smart-seq2`, full-length): +GJB1[r1], -CER1[r1], -HHEX[r1], -OTX2[r1], -TBXT[r1]（后三者/四者为 [[cs7_endoderm_de2_anterior_hhex_otx2_cer1]] 的 anterior 门控，用于排除定型内胚层身份）
- **RNA** (`Smart-seq2` isoform-level): `APOA2` 与 `TTR` 的**异构体差异**支持 YSE 与 [[cs7_endoderm_de1_proliferative_caudal]] / [[cs7_endoderm_de2_anterior_hhex_otx2_cer1]] 的分离（Smart-seq2 全长建库的独有读出）[r1]
- **Spatial** (`dissection metadata`): yolk sac 区域共 **190 / 1,195** QC-passed 细胞（vs 665 caudal disk、340 rostral disk）[r1]

### Mus musculus · Embryo (E7.0, HCR reference)
- **Spatial** (`HCR`, n=4): `Gjb1` 原位验证为**卵黄囊内胚层**标记[r1]

### Mus musculus · Embryo (E7.25, reference atlas)
- **RNA** (`scRNA`, cross-species reference): CS7 YSE 与鼠 E7.25 的 **VE / ExE endoderm** 参考簇做交叉验证[r1]

## Distinguishing

- **vs [[cs7_hypoblast_endoderm]]**: 两者均为胚外内胚层，但为四分区中**互斥的两个亚簇**；YSE 以 `+GJB1` 为标记（HCR 验证），hypoblast 为更 primitive 的一支[r1]。
- **vs [[cs7_endoderm_de1_proliferative_caudal]] / [[cs7_endoderm_de2_anterior_hhex_otx2_cer1]]**: 定型内胚层两簇为 `-GJB1`、`+CER1/+HHEX`（DE2）或形态上更增殖（DE1）；YSE 为胚外身份[r1]。
- **vs [[yolk_sac_primitive_erythroid_wave]]**: 同处 yolk sac 区域，但 erythroblast 为 `+embryonic globin`、`-EPCAM` 的造血谱系；YSE 为内胚层上皮[r1]。

## Annotation Pitfalls

- **`GJB1` 的物种外推风险**：`Gjb1` 是在**鼠 E7.0**（n=4）用 HCR 验证的 YSE marker；人类侧的 `GJB1` 支持强度来自 Smart-seq2 簇级表达，**非同源原位验证**。跨物种搬用该门控须标注来源物种与实验层[r1]。
- **区域标签 ≠ 细胞类型**：yolk sac 区域（190 cells）并非全部 YSE，还含 [[yolk_sac_primitive_erythroid_wave]] 与胚外中胚层来源细胞；反之部分 YSE 可能来自其它取材区[r1]。
- **异构体层与转录本层不可互替**：`APOA2`/`TTR` 的**异构体**差异是 Smart-seq2 全长建库的结论，10x 3'/5' droplet 数据无法复现该判别轴[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. | year: 2021 | if: 50.5 | weight: 48

## Notes

- 本页为 **CS7 胚胎 (Tyser 2021)** 体系限定名，不等价于 CL:0002495 的通用术语。
- YSE 与 [[cs7_hypoblast_endoderm]] 共享胚外内胚层语义，**不得**与任一定型内胚层簇合并。