---
id: erythrophagocytic_macrophage_cd5l_slc40a1_spic
type: cell_identity
granularity: cell_type
title: Erythrophagocytic Macrophage (Red Pulp / Kupffer Equivalent) — CD5L+ SLC40A1+ SPIC+ Iron-Recycling Program
aliases: [Erythrophagocytic macrophage, Red pulp macrophage, Kupffer cell equivalent, SPIC+ macrophage, CD5L+ macrophage, 红髓巨噬细胞]
cl_id: CL:0000863
parent: macrophage
confused_with: [macrophage, alveolar_macrophage_gpnmb_trem2, gut_macrophage_cd209_igf1, classical_monocyte]
core_signature:
  rna:
    pos: [CD5L, SLC40A1, SPIC, HMOX1, TIMD4]
    lo: [HLA-DRA, CCL2]
    neg: [CD3E, MS4A1]
  chromatin:
    motifs: [SPIC]
---

# Erythrophagocytic Macrophage (Red Pulp / Kupffer Equivalent)

> **组织非特异（tissue-agnostic）的红细胞吞噬/铁回收节目**巨噬细胞：`CD5L+ SLC40A1+ SPIC+`，`SPIC` 为其**谱系 TF**；在**脾（红髓）**与**肝（Kupffer 对应物）**富集，并见小型铁循环群体于淋巴结[r1]。该型是「红细胞更新学」的人类单细胞对应物：脾主 RBC turnover、肝 Kupffer 为同一节目的器官版本[r1]。

## Contexts

### Homo sapiens · Spleen (normal)
- **RNA** (`10x 5' v1/v2 scRNA-seq`): +CD5L[r1], +SLC40A1[r1], +SPIC[r1]；脾为**B 细胞与红髓巨噬细胞富集**器官（RBC turnover）[r1]
- **Program** (`iron recycling`): +HMOX1[r1], +TIMD4[r1]；`lo:HLA-DRA`（免疫呈递低，与红髓形态一致）[r1]

### Homo sapiens · Liver (normal)
- **RNA** (`10x 5' scRNA-seq`): +CD5L[r1], +SLC40A1[r1], +SPIC[r1]；肝脏中以 Kupffer 对应物形态回收[r1]
- **Chromatin/TF**: motif:SPIC[r1] 作为本型的**lineage-defining TF**（跨器官共享）[r1]

### Homo sapiens · Lymph Node (normal)
- **RNA** (`10x 5' scRNA-seq`): 小型 +CD5L[r1], +SLC40A1[r1] 铁循环群体（数量显著低于脾/肝）[r1]

## Distinguishing

- **vs [[macrophage]] 泛类**: 泛类 `C1QA/B/C + APOE + MRC1 + CD163`，本型在其上加 `CD5L + SLC40A1 + SPIC` 铁循环门控并 `lo:HLA-DRA`[r1]。
- **vs [[alveolar_macrophage_gpnmb_trem2]]**: 后者 `GPNMB+ TREM2+` 肺特异脂质处理节目；本型为 `CD5L+ SLC40A1+ SPIC+` 跨器官铁回收。**两者不可互代**[r1]。
- **vs [[gut_macrophage_cd209_igf1]]**: 后者 `CD209+ IGF1+` 肠型 M2-like；本型 `SPIC+ CD5L+` 红髓/Kupffer 型[r1]。
- **vs [[classical_monocyte]]**: 单核以 `S100A8/A9/FCN1/LYZ` 与 `CD14+` 定义；本型 `lo:S100A8`、`+SPIC`[r1]。

## Annotation Pitfalls

- **同一细胞类型跨器官多别名**：本型在**脾=红髓巨噬、肝=Kupffer cell、LN=小铁循环群**；注释时必须写清**器官语境的别名**，**不得**因名字不同而建兄弟重复页[r1]。
- **`CD5L` 也是浆细胞分泌因子（AIM）**：`CD5L` 转录本在血浆/组织中的 ambient 背景高，`CD5L` 单基因阳性可被浆细胞信号污染——须联合 `+SPIC`（TF）+ `+SLC40A1`[r1]。
- **`SPIC` 是 TF 而非 marker 基因**：判型须以 `motif:SPIC` 或核内 `SPIC` 转录本 + `CD5L/SLC40A1` 蛋白/转录本双确认[r1]。
- **供体 confound**：12 名供体为已故器官捐献者，部分为急性危重病；6 名统一协议 vs 6 名组织适配协议[r1]。
- **无批次校正**：跨供体比例不可合并比较[r1]。

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000863` (erythrophagocytic macrophage)[r2]。
- 主 context 页：[[dominguezconde2022_cross_tissue_immune_cell_atlas]]。
- **跨器官原则**（原文 Cross-Compartment Principles #2）：erythrophagocytic identity 经 `CD5L/SLC40A1/SPIC` **跨肝/脾/LN 共享**，构成 tissue-agnostic 铁回收节目[r1]。
- 骨料：bone marrow 亦有高 monocyte 与 erythrophagocytic 子集[r1]。
- 待补：`SLC40A1`（ferroportin）蛋白定量；`HMOX1` 铁代谢通量（红髓 vs Kupffer）；RBC 吞噬功能实验。