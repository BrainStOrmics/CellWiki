---
id: cs7_hematoendothelial_progenitor_hep
type: cell_identity
granularity: cell_type
title: 'CS7 Hemato-Endothelial Progenitor (HEP) — Four Subpopulations: Endothelium, MEP, Myeloid Progenitors, EMP'
aliases:
- HEP
- hemato-endothelial progenitor
- haemato-endothelial progenitor
- HP
cl_id: CL:0000826
parent: haemogenic_endothelium_kdr_spi1_itga2b
confused_with:
- yolk_sac_primitive_erythroid_wave
core_signature:
  rna:
    pos:
    - KDR
    - CDH5
    - PECAM1
    neg:
    - TBXT
    - SNAI1
    - CER1
---

# CS7 Hemato-Endothelial Progenitor (HEP)

> CS7 胚胎的造血-内皮共同祖细胞簇；经**扩散分析 (diffusion analysis)** 细分为 4 个亚群（Endothelium · MEP · Myeloid progenitors · EMP），各亚群有**互不相同的异构体签名**。原始红细胞（[[yolk_sac_primitive_erythroid_wave]]）为其下游/旁邻的独立簇。

## Contexts

### Homo sapiens · Yolk sac / Embryonic disc (CS7 gastrula / hemato-endothelial)
- **RNA** (`Smart-seq2`, full-length): 簇水平可分，且 **diffusion analysis 分出 4 个亚群**[r1]:
  - **Endo**（内皮）：血管内皮程序
  - **MEP**（megakaryocyte-erythroid progenitor）：巨核细胞 + 红细胞 marker
  - **Myeloid progenitors**（髓系祖细胞）
  - **EMP**（erythro-myeloid progenitor，红-髓系祖细胞）
- **RNA** (`Smart-seq2` isoform-level): 4 亚群各有**独特异构体签名**（全长建库方能分辨）[r1]
- **RNA** (`embryonic globin` 追踪): 珠蛋白表达在 **Ery / MP / Endo / MEP / EMP 五群**中均被定量追踪[r1]

### Mus musculus · Embryo (E8.5, pseudotime stage counterpart)
- **Cross-species pseudotime**: 人类**全部**造血簇映射到鼠 **E8.5**，而人类 epiblast ≈ 鼠 E7.0、PS ≈ 鼠 E7.5 —— 即**人类造血相对分期匹配鼠（E6.75–7.5）是"提前"的**（见 [[human_hematopoiesis_heterochrony_stage_offset_vs_mouse]]）[r1]

## Distinguishing

- **vs [[yolk_sac_primitive_erythroid_wave]]**: erythroblast 为 `+embryonic globin` 的终末**原始红细胞**簇（Y-gene+/XIST− 确认胚胎来源），HEP 为其上游祖细胞簇；二者分属两个独立簇[r1]。
- **vs [[cs7_nascent_emergent_advanced_mesoderm_continuum]]**: 中胚层各态为 Nascent/Emergent/Advanced 的**连续过渡态**（作者明确声明**非**已定型亚型）[r1]；HEP 是其中分化出血管/造血程序的独立簇。

## Annotation Pitfalls

- **亚群是 diffusion 推论，非离散边界**：4 个亚群由扩散分析切出，不是形态学可辨的离散类型；把它当作 4 个独立 `cell_type` 建页须标注此局限[r1]。
- **珠蛋白跨群检出 ≠ 身份**：`embryonic globin` 在 Ery/MP/Endo/MEP/EMP **五群**中都能检出，故 `globin+` **不是**区分 HEP 亚群的专属门控[r1]。
- **分期偏移结论受 n=1 与几何差异制约**：跨物种映射基于人类 n=1 胚胎；作者明确指出人类胚胎为**盘状**、鼠为**卵柱**，形态差异本身可能贡献分区差别（见 [[human_hematopoiesis_heterochrony_stage_offset_vs_mouse]] 的消解路径）[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. | year: 2021 | if: 50.5 | weight: 48

## Notes

- **分期偏移**是本簇最可复用的结论：人类 CS7 造血簇 ↔ 鼠 E8.5，而 epiblast/PS 分别对应 E7.0/E7.5。
- 相关 feature：[[human_hematopoiesis_heterochrony_stage_offset_vs_mouse]]。