---
id: age_associated_b_cell_itgax_tbx21
type: cell_identity
granularity: cell_type
title: Age-Associated B Cell (ABC) — ITGAX (CD11c)+ TBX21 (T-bet)+ FCRL2+; CR2 (CD21) low, CD27−, IgM-Dominated, Unswitched, Not Clonally Expanded
aliases: [ABC, Age-associated B cell, CD11c+ T-bet+ B cell, ITGAX+ TBX21+ B cell, Atypical B cell, 年龄相关 B 细胞]
cl_id: CL:0000788
parent: b_cell
confused_with: [b_cell, plasma_cell, memory_b_cell, atypical_b_cell_fcrl4_fcrl5]
core_signature:
  rna:
    pos: [ITGAX, TBX21, FCRL2, CR2]
    lo: [CR2, CD27]
    neg: [SDC1, PAX5_lo]
  protein:
    pos: [CD11C, CD19]
    neg: [CD27]
  chromatin:
    motifs: [TBX21]
---

# Age-Associated B Cell (ABC)

> `ITGAX (CD11c)+ TBX21 (T-bet)+ FCRL2+` 的 B 细胞类型，伴 **`CR2 (CD21) low`、`CD27−`**；抗体谱系读作 **IgM 主导、未类别转换（unswitched-resembling）**，在**健康供体中克隆不扩增**[r1]。跨组织富集于**肝、骨髓、脾**；随**免疫挑战与衰老**扩张（SLE、疟疾疫苗）[r1]。与肿瘤语境中 `FCRL4+ FCRL5+` 的非典型 B 细胞**不同型**。

## Contexts

### Homo sapiens · Liver (normal)
- **RNA** (`10x 5' v1/v2 scRNA-seq`): +ITGAX[r1], +TBX21[r1], +FCRL2[r1], lo:CR2[r1]；**肝为 ABC 富集器官**（与 ITGA8+ 浆细胞、Trm/em_CD8 同处）[r1]
- **Clonality** (`paired BCR-seq`): 健康供体中**不克隆扩增**[r1]

### Homo sapiens · Bone Marrow (normal)
- **RNA** (`10x 5' scRNA-seq`): +ITGAX[r1], +TBX21[r1]；BM 为 ABC 富集器官之一（同时载有独特的前体区室）[r1]

### Homo sapiens · Spleen (normal)
- **RNA** (`10x 5' scRNA-seq`): +ITGAX[r1], +TBX21[r1]；脾为 B 细胞富集器官[r1]

### Homo sapiens · Multi-tissue (ageing / challenge-expanded)
- **Isotype / SHM 逻辑**: ABC 属 **IgM 主导、未转换（unswitched）**谱系；B 细胞状态序列为 naive（IgM/IgD）→ memory（IgA1/IgG1 转换）→ plasmablast/plasma（IgA2/IgG2）[r1]
- **扩张语境**: **随挑战/衰老扩张**（原文援引 SLE、疟疾疫苗接种等）[r1]

## Distinguishing

- **vs [[b_cell]] 泛类**: 泛 B 以 `+MS4A1 +CD79A/B +CD19 +BANK1 +PAX5`；本型在其上加 **`ITGAX(CD11c) + TBX21(T-bet) + FCRL2`** 并 **`lo:CR2(CD21) + CD27−`**[r1,r2]。
- **vs [[memory_b_cell]]**: memory B 为 `MS4A1/CD19+ TNFRSF13B(TACI)+`、**`CD27+` 或以 CD52−CD127− / CD52+CD127+ 分型**、**跨 ≥5 组织克隆共享**；ABC 则 `CD27−`、**不克隆扩增**、`CR2`low[r1]。
- **vs [[plasma_cell]]**: 浆细胞 `+CD38 +XBP1 +SDC1` 且有分泌程序；ABC 保留 `+MS4A1(CD20)/+CD19`、无 `SDC1`[r1,r2]。
- **vs `FCRL4+ FCRL5+` 肿瘤相关非典型 B 细胞**: 本型为 **`FCRL2+`**、健康供体 `IgM`-主导；`FCRL4/FCRL5+` 非典型 B 主要见于肿瘤/TME 语境 —— **两者不得互标**[r1]。

## Annotation Pitfalls

- **"CD21low" 的双读**：`CR2 (CD21) low` 与 `CD27−` 是本型的重要表型；但 `CR2` 在 3' scRNA 中为低水平转录本，**低深度下阴性不等于表达缺失** —— 须用 `+ITGAX +TBX21 +FCRL2` 作为主门控[r1]。
- **`ITGAX` (CD11c) 跨谱系共享**：`ITGAX` 亦标记 DC/巨噬与部分 T；判型须带 `+CD19/+MS4A1/-CD3E/-CD68`[r1,r2]。
- **`TBX21` (T-bet) 非 B 特异**：T/NK 亦以 `TBX21` 为核心 TF；不得单凭 `TBX21+` 判 ABC[r1,r2]。
- **频率极低**：ABC 在健康肝/BM/脾中为**低频率**群体；小样本亚聚类易将其并入 memory B 或与非典型 B 混簇[r1]。
- **扩张语境为外部文献陈述**：SLE / 疟疾疫苗接种等扩张证据为原文援引的既有知识，**不是本图谱的疾病队列数据**（本图为 12 名已故供体的"正常"组织）[r1]。

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000788` (B cell) 作宽带锚点[r3]；本页以 `parent: [[b_cell]]` 挂接。
- 主 context 页：[[dominguezconde2022_cross_tissue_immune_cell_atlas]]。
- B 细胞区室在本文中解为 **11 个类型、9 个已刻画状态**（naive → GC → memory → plasmablast → plasma + ABC）[r1]。
- **与克隆共享几何的对照**：memory B 克隆跨 ≥5 组织共享，而 ABC **不克隆扩增**——见 [[bc_plasma_cell_tissue_restricted_vs_memory_b_multitissue_clonal_sharing]][r1]。
- 待补：ABC 的蛋白层（CD11c/T-bet/CD21/CD27 FACS）四标；SLE/疟疾疫苗队列的 ABC 定量复核；与 `FCRL4+FCRL5+` 非典型 B 在同一供体中的共现关系。