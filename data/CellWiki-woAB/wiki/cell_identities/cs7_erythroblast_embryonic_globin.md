---
id: cs7_erythroblast_embryonic_globin
type: cell_identity
granularity: cell_type
title: CS7 Primitive Erythroblast — Embryonic Globin+ Cells of the Pigmented Yolk Sac (Y-gene+ / XIST− fetal origin)
aliases: [erythroblast, primitive erythroblast, CS7 erythroblast, erythroid cells]
cl_id: CL:0002341
parent: yolk_sac_primitive_erythroid_wave
confused_with: [cs7_hematoendothelial_progenitor_hep]
core_signature:
  rna: { pos: [HBG1, HBG2, HBB, HBA1], neg: [XIST] }
---

# CS7 Primitive Erythroblast

> CS7 卵黄囊的**原始红细胞**簇；核心门控：`embryonic globin+`（**胚胎型而非胎儿型**珠蛋白）。Y 染色体基因阳性 / `XIST` 不可检出，确证为**胚胎自身**来源（排除母体细胞污染）。

## Contexts

### Homo sapiens · Yolk sac (CS7 gastrula / primitive erythropoiesis)
- **RNA** (`Smart-seq2`, full-length): **胚胎型 globin** 表达（而非胎儿型 globin）—— 即 `HBG1`/`HBG2`（胚胎/胎儿早期 γ 珠蛋白）+ `HBB` + `HBA1` 的胚胎型组合[r1]
- **Genomic integrity**: **Y-chromosome-gene-positive / XIST undetectable** —— 与整个数据集的基因组完整性控制一致（该 CS7 胚胎为核型正常男性）[r1]
- **Spatial** (`morphology`): 与**卵黄囊中可见的色素沉着细胞（pigmented cells）**一致[r1]

### Mus musculus · Embryo (E7.5)
- **Morphological equivalence**: 形态学等价于鼠 **E7.5 卵黄囊原始红细胞波**（primitive erythroid wave）[r1]

## Distinguishing

- **vs [[cs7_hematoendothelial_progenitor_hep]]**: HEP 为上游造血-内祖细胞（含 MEP / EMP / Myeloid progenitors / Endo 四亚群），erythroblast 是下游终末原始红细胞簇；二者为独立簇[r1]。
- **vs 成人/胎儿红细胞**: CS7 表达的是**胚胎型** globin 而非胎儿型；以成人 globin 组合作门控会错判时相[r1]。

## Annotation Pitfalls

- **`globin+` 不是本簇专属**：珠蛋白表达在 **Ery / MP / Endo / MEP / EMP** 五群中均可检出[r1]，故 `globin+` 单独不足以判定 erythroblast；须联合终末红系形态与 `XIST−`。
- **胎儿 vs 胚胎来源判读**：`Y-gene+/XIST−` 是**基因组完整性控制**的副产物，用于排除**母体污染**，不等于「确认胎儿来源」（此处为**胚胎**来源）[r1]。
- **n=1 男性胚胎**：`XIST−` 判读依赖本胚胎为男性（XY）；女性或嵌合标本上该判据不可用[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. | year: 2021 | if: 50.5 | weight: 48

## Notes

- 与 [[cs7_hematoendothelial_progenitor_hep]] 共同构成 CS7 的造血侧；两者**不得**合并。
- 相关 feature：[[human_hematopoiesis_heterochrony_stage_offset_vs_mouse]]（本簇同样映射到鼠 E8.5）。