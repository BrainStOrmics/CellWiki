---
id: serous_cell_airway
type: cell_identity
granularity: cell_type
title: Airway Serous Cell (LTF+ LYZ+ BPIFB1+; CCL28 source)
aliases: [Serous cell, Airway serous cell, Serous secretory cell, LTF+ serous cell, CCL28+ serous cell]
cl_id: CL:0002206
parent: epithelial_cell
confused_with: [club_cell, goblet_cell, basal_cell_proximal_airway, ionocyte_pulmonary]
core_signature:
  rna:
    pos: [LTF, LYZ, BPIFB1, CCL28]
    neg: [KRT5, SFTPC]
  protein:
    pos: [LTF, LYZ]
    neg: [CD45, CD31]
---

# Airway Serous Cell (LTF+ LYZ+ BPIFB1+; CCL28 source)

> 气道上皮的**抗菌酶分泌细胞**：`LTF`（乳铁蛋白）、`LYZ`（溶菌酶）、`BPIFB1` 构成其抗菌分泌谱，同时是**`CCL28` 的唯一/主要来源**，负责驱动**浆细胞向气道上皮黏膜归巢**[r1]。本群还携带**人类特异的基因归并（human-specific gene consolidation）**特征[r1]。

## Contexts

### Homo sapiens · Lung (normal, airway epithelium)
- **RNA** (`10x 3′ scRNA` + `Smart-seq2`): +LTF[r1], +LYZ[r1], +BPIFB1[r1], +CCL28[r1]
- **抗菌分泌**：`LTF`、`LYZ`、`BPIFB1` 三项抗菌酶/抗菌蛋白构成 serous 的核心分泌程序[r1]
- **人类特异性**：该群的抗菌酶基因配置体现**人类特异的基因归并（human-specific gene consolidation）** —— 见 [[human_lung_types_mouse_evolution_divergence]] [r1]
- **`CCL28` 源**：serous 是气道上皮的 `CCL28` 来源；`CCL28` 驱动**浆细胞归巢至上皮黏膜**（本图谱局部配体–受体分析的核心结论之一）[r1]
- **解剖定位**：气道上皮（近端支气管–细支气管带），与 club / goblet / ciliated / basal / ionocyte / neuroendocrine 同处气道上皮连续谱[r1]

### Homo sapiens · Lung (local ligand–receptor mapping)
- **Ligand**: `CCL28` → 受体 `CCR10` 侧（浆细胞归巢）；本图谱**数百条局部配体–受体互作**（Supplementary Table 5）支撑该归巢轴[r1]
- **对比轴**：`CCR1+` 三个新 DC 群经 `CCL23`（静脉）/ `CCL14`（[[bronchial_vessel_endothelial]]）/ `CCL15`（ciliated）/ `CCL5`（淋巴细胞）定位；`CCL28`–浆细胞是**上皮侧**的独立归巢轴[r1]

### Homo sapiens · Lung (viral receptor mapping)
- **Virus receptor**: `NECTIN4`（麻疹病毒受体）在 **club、ciliated、goblet 与分化中 basal** 中富集；serous 的判别轴不是 `NECTIN4` —— 见 [[lung_respiratory_virus_receptor_mapping]] [r1]

## Distinguishing

- **vs club cell**: club 以 `SCGB1A1`（及 `SCGB3A2`）为经典分泌标记；serous 的谱是 `LTF/LYZ/BPIFB1` 抗菌酶四联（含 `CCL28`）[r1]。
- **vs goblet cell**: goblet 为黏蛋白型（`SPDEF` 保守；人类 goblet 与小鼠 **club** 的相关性略高于与小鼠 goblet，R=0.68 vs 0.63）；serous 非黏蛋白主导[r1]。
- **vs [[basal_cell_proximal_airway]]**: basal 为 `KRT5+ TP63+` 静息储备，另有增殖（Bas-p_）与过渡（Bas-d，`HES1/KRT7/SCGB3A2`）状态；serous 为终末分泌型[r1]。
- **vs [[ionocyte_pulmonary]]**: ionocyte 占 0.01%，`CXCR4+ MC1R+`；serous 的判别轴是抗菌酶谱与 `CCL28`[r1]。
- **`CCL28+` 不可单独判型**: `CCL28` 是**功能读出（浆细胞归巢）**，不是唯一身份标记；须与 `LTF/LYZ/BPIFB1` 联用[r1]。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., Chang, S., Conley, S. D., Mori, Y., Seita, J., Berry, G. J., Shrager, J. B., Metzger, R. J., Kuo, C. S., Neff, N., & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **功能轴（本页的核心贡献）**：serous → `CCL28` → 浆细胞归巢至上皮黏膜。这是本图谱**局部配体–受体互作**（数百对）交付的一条可复用归巢轴，与 `CCR1+` DC 的三条趋化轴并列[r1]。
- **人类特异归并的含义**：抗菌酶基因在人类 serous 中呈现**归并（consolidation）**特征；跨物种比对时**不得**把小鼠气道上皮中分散的对应基因群当作等价群体 —— 见 [[human_lung_types_mouse_evolution_divergence]] [r1]
- **平台**：10x Chromium 3′（通量/稀有类型）+ Smart-seq2（更深全长转录组）；本图谱**故意不做批次校正**（跨供体比较限同一供体内）；解离诱导基因、核糖体/线粒体基因与 ambient RNA 在簇分辨率中被**屏蔽** —— 见 [[human_lung_cell_atlas_travaglini2020]]、[[scrna_10x_3p]] [r1]。
- **分选门控**：serous 属 `EPCAM+` 上皮分选管；「比例」是**分选后组成**，不等于组织占比[r1]。
- **代码/本体**：`CL:0002206`（serous cell of epithelium of respiratory tract）[r1]。