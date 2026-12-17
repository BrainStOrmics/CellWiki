---
id: migdc_lung_crlf2_tslpr_ccr4_ligand
type: cell_identity
granularity: cell_state
title: Lung-Specific Migratory DC — CRLF2 (TSLPR)+ CCL17+ CCL22+ CSF2RA+ GPR157+ (Th2 / Asthma Module)
aliases: [Lung migDC, CRLF2+ migDC, TSLPR+ DC, CCL17+ CCL22+ migDC, Lung-specific migratory DC, 肺特异迁移性树突状细胞]
cl_id: CL:0000990
parent: migdc_ccr7_lamp3_ln_aire
confused_with: [migdc_ccr7_lamp3_ln_aire, lamp3_dendritic_cell, dendritic_cell, dc_igsf21_ccr1_asthma, macrophage]
core_signature:
  rna:
    pos: [CRLF2, CCL17, CCL22, CSF2RA, GPR157]
    neg: [CLEC9A, XCR1, CD1C, C1QA]
---

# Lung-Specific Migratory DC — CRLF2 (TSLPR)+ CCL17+ CCL22+ (Th2 / Asthma Module)

> **肺来源 imprint 的迁移性 DC 增强模块**：在通用 `CCR7+ LAMP3+` migDC 程序之上，肺相关 migDC 额外携带 **`CRLF2 (TSLPR) + CCL17 + CCL22 + CSF2RA + GPR157`**[r1]。`CRLF2/TSLPR` 为 **TSLP 受体**，`CCL17/CCL22` 为 **CCR4 配体** —— 合起来构成 **Th2 招募、哮喘相关**的 DC 模块。其概念意义：**迁移中的 DC 仍保留并部署其组织来源 imprint**[r1]。

## Contexts

### Homo sapiens · Lung (normal)
- **RNA** (`10x 5' v1/v2 scRNA-seq`): +CRLF2 (TSLPR)[r1], +CCL17[r1], +CCL22[r1], +CSF2RA[r1], +GPR157[r1]
- **上位程序**（*inherits [[migdc_ccr7_lamp3_ln_aire]]*）: +CCR7[r1], +LAMP3[r1] 迁徙程序；本页只记 **肺特异增量**[r1]
- **Th2 语义**: `CCL17`/`CCL22` → CCR4 配体；`CRLF2` = TSLP 受体（2 型免疫上游）[r1]
- **器官语境**: lung 为单核富集器官之一（含 CX3CR1+ 非经典单核），与 jejunum 形成不对称[r1]

### Homo sapiens · Lung-draining Lymph Node (normal)
- **Spatial / 迁移**: 迁移 DC 携带**组织来源 imprint** 归巢 LN —— 肺来源 migDC 在 LN 中仍以 CRLF2/CCL17/CCL22 模块可辨[r1]

## Distinguishing

- **vs [[migdc_ccr7_lamp3_ln_aire]]**: 同一 migDC 家族；LN 侧模块为 **`AIRE + PDLIM4 + EBI3`**，本页（肺来源）模块为 **`CRLF2 + CCL17 + CCL22 + CSF2RA + GPR157`**。二者是**组织来源 imprint 的两种读出**，不可互代[r1]。
- **vs [[lamp3_dendritic_cell]] (mregDC)**: 共享 `+CCR7/+LAMP3/+CD83/+FSCN1`；本页的判别增量即 `CRLF2/TSLPR + CCL17/CCL22`[r1,r2]。
- **vs [[dc_igsf21_ccr1_asthma]]**: 后者 `IGSF21+ CCR1+`、近端血管旁（哮喘相关新 DC 群）；本型为 `CRLF2+ CCL17+ CCL22+` **迁移性** DC，两者为不同轴[r1]。
- **vs cDC1/cDC2**: `-CLEC9A/-XCR1` 与 `-CD1C/-FCER1A`[r1]。
- **vs [[macrophage]]**: `-C1QA/-CD163`、`+FLT3/+HLA-DRA`[r1,r2]。

## Annotation Pitfalls

- **`CCL17`/`CCL22` 也见于其他 DC 与巨噬**：`CCL17/CCL22` 是泛 CCR4 配体，非 migDC 专有；须以 `+CRLF2 +LAMP3 +CCR7` 组合锚定[r1]。
- **`CRLF2` 在 B 祖细胞/B-ALL 中的重读**：`CRLF2` 是 TSLP 受体链，也在 B 淋巴前体（及 B-ALL 重排）中表达；**`CRLF2+` 不得**单独判为 DC —— 须带 `+HLA-DRA/+CD11C/+LAMP3` 与 `-MS4A1/-CD79A`[r1]。
- **"肺特异"是相对谱**：`CRLF2/TSLPR` 模块的判读基于**跨组织比较**；本图为 12 名已故供体的器官图谱，**哮喘/2 型炎症语境为推断性**（作者以"Th2 / asthma module"读法提出，非疾病队列验证）[r1]。
- **`GPR157`/`CSF2RA` 特异性弱**：两者为辅助判别基因，不应作为主门控[r1]。
- **供体 confound**：部分供体急性危重病；6 名统一协议 vs 6 名组织适配协议；无批次校正，跨供体比例不可合并比较[r1]。

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000990`（migratory dendritic cell）[r3]；本页以 `parent: [[migdc_ccr7_lamp3_ln_aire]]` 挂接，表示**同一迁移 DC 家族的组织来源 imprint 状态**。
- 主 context 页：[[dominguezconde2022_cross_tissue_immune_cell_atlas]]。
- **概念要点**（原文 Cross-Compartment Principles #5）：迁移 DC 携带组织 imprint —— LN 侧 AIRE/PDLIM4/EBI3，肺侧 CRLF2/CCL17/CCL22[r1]。
- 待补：`CRLF2` 蛋白（TSLPR）流式验证；哮喘/2 型炎症患者队列中的丰度与极性；与 `CCR4+` Th2 的空间共定位（Visium/smFISH）。