---
id: placental_maternal_macrophage_m3_monocyte_derived
type: cell_identity
granularity: cell_state
title: Placental Macrophage M3 (Maternal Monocyte-Derived) — CD14+ S100A9+ CD163+ CD68+ CSF1R+
aliases: [M3, M3 macrophage, Placental macrophage M3, Placental macrophage cluster 3, Hofbauer-cell-related M3]
cl_id: CL:0000235
parent: macrophage
confused_with: [macrophage, monocyte, dendritic_cell, syncytiotrophoblast]
core_signature:
  rna:
    pos: [CD14, S100A9, CD163, CD68, CSF1R]
    neg: [CD3E, MS4A1, EPCAM]
  protein:
    pos: [CD14, CD163, CD68]
    neg: [CD3, CD31]
---

# Placental Macrophage M3 — CD14+ S100A9+ CD163+ CD68+ CSF1R+

> 胎盘（villous）内的单核来源巨噬细胞簇；以 **母–胎 SNP 基因型分配**定源，并报告其被**并入合胞体（syncytium）**参与清除与形态发生。⚠ 本页的**母源 vs 胎源**归属在原论文与二次摘要之间存在口径不一致，见 `## Annotation Pitfalls` 与 `contradictions.md`。

## Contexts

### Homo sapiens · Placenta (early pregnancy, 6–14 gw)
- **RNA** (`10x Chromium 3′ scRNA-seq`, 5 first-trimester placentas): +CD14[r1], +S100A9[r1], +CD163[r1], +CD68[r1], +CSF1R[r1], -CD3E[r1], -MS4A1[r1], -EPCAM[r1]
- **RNA** (`Smart-seq2`, full-length, rare-population arm): 同簇校验 `CD14/S100A9/CD163/CD68/CSF1R`[r1]
- **Genotype assignment**（maternal–fetal **SNP demultiplexing**，paired maternal + fetal gDNA 作参照）: 该簇的遗传来源由 SNP 基因型判定，**非**由转录本 marker 推断[r1]
- **Spatial / morphology** (`IHC` + histology on placental sections): 与 villous 结构相关，报告被**并入 syncytium**（参与清除与形态发生）[r1]
- **Niche 输出** (`CellPhoneDB` 计算预测): 与 [[syncytiotrophoblast]]、villous cytotrophoblast 及 Endothelial/stromal 区室存在配体–受体配对；与 [[macrophage]] 的 `CSF1R` 侧一致[r1]

## Distinguishing

- **vs [[macrophage]] (泛谱系)**: 本页为胎盘 villous 的特化状态（`parent: macrophage`, `CL:0000235`），额外以 `S100A9` 与 `CD14` 高、`CD163` 阳性区分于经典 `C1QA/B/C-high` 组织巨噬细胞程序[r1]。
- **vs [[monocyte]]**: 表达 `CD14/S100A9` 的单核样程序，但同簇表达 `CD163/CD68/CSF1R` 并已并入胎盘组织 → 判为**单核来源的巨噬细胞**而非循环单核[r1]。
- **vs [[dendritic_cell]]**: 缺 cDC1（`CLEC9A/XCR1`）/cDC2（`CD1C/FCER1A`）程序[r1]。
- **vs [[syncytiotrophoblast]]**: 本簇 `-EPCAM`、`+PTPRC(CD45)` 侧（免疫）而非上皮；被"并入 syncytium"是**空间/形态学**陈述，不等于转录本身份[r1]。

## Annotation Pitfalls

- ⚠ **来源归属双读（必须先解决）**：本页 `id`/`title` 采用 **Maternal monocyte-derived** 命名，但原始论文报告该簇（`CD14/S100A9/CD163/CD68/CSF1R`）**缺乏母源标记 SNP、判为胎儿来源**、最符合血单核来源后并入 villous syncytium。两种读法**同时保留**并登记于 `contradictions.md`（编号见该文件对应条目）。**禁止**在未复核 SNP 等位分配前把任一来源写成定论；凡引用必须写明所用的基因型分配依据[r1]。
- **`S100A9+ CD14+` ≠ 母源**：单核样转录本程序不携带来源信息；母/胎来源只能由 **SNP 基因型**判定，`XIST`/Y 基因在此标本类型上的可移植性亦未报告[r1]。
- **"Incorporated into the syncytium"** 为形态/组织学观察，**不可**读作该簇属 trophoblast 谱系，也不可作为合胞体 marker 缺失的排除依据[r1]。
- **计算预测层**：CellPhoneDB 配对（含 `CSF1R`–`CSF1`）属置换检验的**计算预测**，需功能验证[r1]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **建页粒度**：`cell_state`，`parent: macrophage`（`CL:0000235`）[r1]。
- **方法学支柱**：本簇的来源判定依赖 **maternal–fetal SNP demultiplexing**（reads 比对到 paired maternal/fetal gDNA 所 call 的 SNP）——这是母体白细胞浸润胎盘、胎儿滋养层侵入蜕膜这一双向混合的必要去卷积手段[r1]。
- **共引**：组织级先验池见 [[ventotormo2018_early_maternal_fetal_interface_atlas]]；胎盘侧见 [[syncytiotrophoblast]]、[[villous_cytotrophoblast_egfr_nrp2_met]]。
- **待办**：复核该簇的等位分配（母源 vs 胎源）并在 `contradictions.md` 对应条目下追加结论。