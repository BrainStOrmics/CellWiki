---
id: migdc_ccr7_lamp3_ln_aire
type: cell_identity
granularity: cell_state
title: Migratory Dendritic Cell (migDC) — CCR7+ LAMP3+ LN-Enriched; AIRE+ PDLIM4+ EBI3+ LN Program
aliases: [migDC, Migratory DC, Migratory dendritic cell, CCR7+ LAMP3+ DC, AIRE+ DC, mregDC-like LN DC, 迁移性树突状细胞]
cl_id: CL:0001002
parent: lamp3_dendritic_cell
confused_with: [lamp3_dendritic_cell, dendritic_cell, migdc_lung_crlf2_tslpr_ccr4_ligand, macrophage]
core_signature:
  rna:
    pos: [CCR7, LAMP3, AIRE, PDLIM4, EBI3]
    neg: [CLEC9A, XCR1, CD1C, C1QA]
---

# Migratory Dendritic Cell (migDC) — CCR7+ LAMP3+ with LN Program

> **淋巴结富集的成熟迁移性 DC**：`CCR7+ LAMP3+`（通用 mregDC/migDC 迁徙程序），并**额外获得淋巴结特异的基因上调程序** —— `AIRE`、`PDLIM4`、`EBI3`[r1]。不止是泛 mregDC：在跨组织图谱中，迁移 DC 被证明**保留了组织来源的 imprint 并在淋巴结中部署**（LN 侧为 AIRE/PDLIM4/EBI3；肺侧为 CRLF2/CCL17/CCL22，见 [[migdc_lung_crlf2_tslpr_ccr4_ligand]]）[r1]。

## Contexts

### Homo sapiens · Lymph Node (normal)
- **RNA** (`10x 5' v1/v2 scRNA-seq`): +CCR7[r1], +LAMP3[r1]（迁徙程序）+ **`+AIRE`[r1], `+PDLIM4`[r1], `+EBI3`[r1]（LN 特异程序）**
- **Spatial / 原位验证** (`smFISH / RNAscope`): **`AIRE` 表达经 smFISH 在肺引流淋巴结与肠系膜淋巴结（mesenteric LN）中验证**[r1]
- **器官富集**: LN 为 **DC 富集器官**（含 CCR7+ migDC）并伴强 B 滤泡；脾侧则为 B/红髓巨噬富集[r1]
- **阴性门控**: -CLEC9A[r1], -XCR1[r1], -CD1C[r1]（区别于 cDC1/cDC2）[r1]

### Homo sapiens · Lung-draining / Mesenteric Lymph Node (normal)
- **Spatial** (`smFISH`): `AIRE+` migDC 在**肺引流 LN 与肠系膜 LN** 均被验证（跨器官重复）[r1]
- **Imprint 语义**: 迁移 DC 携带**组织来源 imprint**；LN 侧读作 AIRE/PDLIM4/EBI3 模块，肺侧读作 CRLF2/TSLPR 模块[r1]

## Distinguishing

- **vs [[lamp3_dendritic_cell]] (mregDC)**: 共享 `+CCR7/+LAMP3/+CD83/+FSCN1` 迁徙程序；本页的**增量**是 **`+AIRE/+PDLIM4/+EBI3` 的 LN 特异程序** —— 即 "migDC ⊃ 泛 mregDC 程序 + LN 特异模块"[r1]。
- **vs [[migdc_lung_crlf2_tslpr_ccr4_ligand]]**: 同为 migDC 家族，但后者由 **`CRLF2 (TSLPR) + CCL17 + CCL22 + CSF2RA + GPR157`** 定义（Th2/哮喘模块、肺来源）；本页为 **LN-enriched AIRE/PDLIM4/EBI3 模块**。两者不得互代[r1]。
- **vs cDC1 / cDC2**: `-CLEC9A/-XCR1`（cDC1）与 `-CD1C/-FCER1A`（cDC2）[r1]。
- **vs [[macrophage]]**: `-C1QA/-C1QB/-CD163` 且 `+FLT3/+HLA-DRA`[r1,r2]。

## Annotation Pitfalls

- **`AIRE` 的低丰度与 dropout**：`AIRE` 在 scRNA 中信号弱；原文**以 smFISH 而非仅测序**确认（肺引流 LN + 肠系膜 LN）—— 3' scRNA 中 `AIRE` 阴性**不得**排除本型[r1]。
- **AIRE+ 的细胞身份不可想当然**：`AIRE` 通常与胸腺髓质上皮细胞（mTEC）关联；本页的 `AIRE+` 群体是 **DC**（`+CD11C/+HLA-DRA/+LAMP3`），判型须带 DC 门控[r1]。
- **`CCR7/LAMP3` 非迁移 DC 唯一**：TLS 相关 fibroblast 与活化 T 亦可表达 `CCR7` 轴；须用 `+CD11C/+HLA-DRA/-PDGFRA` 拆开（见 [[lamp3_dendritic_cell]] pitfalls）[r2]。
- **LN 富集 ≠ 组织来源**：迁移 DC 的 imprint 提示其**来自外周组织并归巢 LN**；不能把 LN 中的 migDC 读作 LN 原位的 cDC[r1]。
- **供体 confound**：12 名已故器官捐献者、部分急性危重病；6 名统一协议 vs 6 名组织适配协议[r1]。

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0001002`（与 `lamp3_dendritic_cell` 共用锚点）[r3]；本页以 `parent: [[lamp3_dendritic_cell]]` 挂接，表示**同谱系的状态加密**。
- 主 context 页：[[dominguezconde2022_cross_tissue_immune_cell_atlas]]。
- **与原 mregDC 页的关系**：本页只写"LN 特异增量"，泛 mregDC 程序（含肿瘤 TME 的 PD-L1/recruiter hub 语义）留在 [[lamp3_dendritic_cell]]，避免重复建页。
- 待补：`AIRE` 在 LN migDC 的蛋白层验证（IHC/IF）；PDLIM4/EBI3 的功能读数；人 LN migDC 的 AIRE 依赖靶基因谱。