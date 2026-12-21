---
id: intermediate_macrophage_tnip3_ccn2
type: cell_identity
granularity: cell_state
title: Intermediate Macrophage — TNIP3+ and CCL2+ Monocyte-Recruitment States
aliases: [Intermediate macrophage, TNIP3+ macrophage, CCL2+ macrophage, Mono-mac intermediate, 中间态巨噬细胞]
cl_id: CL:0000235
parent: macrophage
confused_with: [macrophage, classical_monocyte, alveolar_macrophage_gpnmb_trem2, gut_macrophage_cd209_igf1]
core_signature:
  rna:
    pos: [TNIP3, CCL2, S100A8, FCN1]
    lo: [C1QA, MRC1]
    neg: [CD3E, MS4A1]
---

# Intermediate Macrophage (TNIP3+ / CCL2+)

> **单核–巨噬连续谱中段**的过渡态：跨组织图谱把它解为两个相邻形态 —— **`TNIP3+`**（高度受限，主要来自**单一 multitrauma 供体 A29**）与 **`CCL2+`**（反映**活跃的单核招募**）[r1]。两态共同标记 `monocyte → macrophage` 的过渡边界，`C1QA`/`MRC1` 相对低而单核样基因仍高[r1]。

## Contexts

### Homo sapiens · Multi-tissue (normal / critical-illness)
- **RNA** (`10x 5' scRNA-seq`): 两形态并存：`+TNIP3`[r1] 与 `+CCL2`[r1]
- **`CCL2+` 态**: 单核招募信号 —— `+CCL2`[r1], `+S100A8`[r1], `+FCN1`[r1]（仍带单核样程序）[r1]
- **`TNIP3+` 态**: **供体受限** —— 几乎全部来自 **multitrauma 供体 A29**（急性危重病），**不可视为稳态人类群体**；按单供体/危重病信号处理[r1]
- **过渡定位**: `lo:C1QA`[r1], `lo:MRC1`[r1] —— 与成熟巨噬（肺泡 `GPNMB+TREM2+`、肠 `CD209+IGF1+`、红髓 `CD5L+SPIC+`）的成熟端形成对照[r1]

### Homo sapiens · Monocyte–macrophage boundary (annotation axis)
- **CellTypist**: 作者指出 monocyte/macrophage **边界可解析但连续**，CellTypist 把该边界**显式**画出；本型即该边界上的过渡记录[r1]
- **连续性**: 单核–巨噬可塑性被描述为**连续谱**（continuum），非离散分支[r1]

## Distinguishing

- **vs [[classical_monocyte]]**: 单核以 `+CD14 +S100A8/A9 +FCN1 +VCAN`，本型在其上加 `+CCL2`（招募）或 `+TNIP3`，并开始出现 `+C1QA`（低）[r1]。
- **vs [[macrophage]] 泛类 / [[alveolar_macrophage_gpnmb_trem2]] / [[gut_macrophage_cd209_igf1]]**: 成熟型为 `GPNMB+TREM2+`（肺）或 `CD209+IGF1+`（肠）；本型 `lo:C1QA/MRC1` 且带单核样基因，为**中间**而非终末[r1]。
- **vs [[erythrophagocytic_macrophage_cd5l_slc40a1_spic]]**: 后者 `+SPIC +CD5L +SLC40A1` 铁循环；本型无该节目[r1]。

## Annotation Pitfalls

- **⚠️ `TNIP3+` 是单供体信号（最重要 caveat）**：`TNIP3+` 中间态**主要/几乎全部来自一名 multitrauma 供体（A29）**，属**急性危重病/创伤**驱动的状态，**不得**写成「稳态人类中间巨噬细胞亚型」或做跨供体比例比较。引用时必须写明供体受限[r1]。
- **`TNIP3` 本身是 NF-κB 负反馈/炎症调控基因**：其上调可与危重病/细胞因子暴露相关，而非谱系身份；判型须以 `CCL2`/`S100A8`/`FCN1` + `lo:C1QA` 的**单核样→巨噬样过渡**为锚[r1]。
- **`CCL2` 是招募趋化因子而非谱系门控**：`CCL2+` 反映**活跃招募**（monocyte-recruitment），可受组织炎症状态大幅调制[r1]。
- **边界可依分析粒度漂移**：作者明确该边界**连续**；低深度/无批次校正的数据中该过渡态易与单核或成熟巨噬并簇[r1]。
- **供体 confound**：12 名已故器官捐献者、部分急性危重病；6 名统一协议 vs 6 名组织适配协议[r1]。

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000235` (macrophage)[r2]；`granularity: cell_state` + `parent: [[macrophage]]`。
- 主 context 页：[[dominguezconde2022_cross_tissue_immune_cell_atlas]]。
- 与 [[monocyte]] 的邻接关系：本型是单核端（`CD14+ S100A8/FCN1`）与成熟巨噬端（`C1QA/MRC1/GPNMB/CD5L`）之间的过渡记录。
- 待补：排除 A29 后在健康供体中是否仍可回收 `TNIP3+` 态；`CCL2+` 态在各器官的占比（lung/liver 单核富集器官 vs jejunum）；如后续有健康队列，须复核本页 `TNIP3` 极性。