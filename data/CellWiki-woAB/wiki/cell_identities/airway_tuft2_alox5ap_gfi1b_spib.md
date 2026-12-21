---
id: airway_tuft2_alox5ap_gfi1b_spib
type: cell_identity
granularity: cell_type
title: Tuft-2 Cell — Leukotriene-Biosynthesis Subtype (Alox5ap/FLAP+; TFs Gfi1b, Spib, Sox9)
aliases: [Tuft-2, Tuft2, Tuft-2 cell, Alox5ap+ tuft, FLAP+ tuft, Leukotriene tuft]
cl_id: null
parent: airway_tuft_cell
confused_with: [airway_tuft1_pou2f3_gng13, airway_neuroendocrine_cell, dendritic_cell]
core_signature:
  rna:
    pos: [Alox5ap, Gfi1b, Spib, Sox9, Trpm5]
    neg: [Pou2f3, Gng13]
  protein:
    pos: [ALOX5AP]
    neg: [KRT5]
---

# Tuft-2 Cell — Leukotriene-Biosynthesis Subtype (Alox5ap/FLAP+)

> [[airway_tuft_cell]] 的**白三烯合成（leukotriene-biosynthesis）**亚型：以 **`Alox5ap`（FLAP，5-脂氧合酶激活蛋白）** 为判别 marker，转录因子组合 **`Gfi1b` + `Spib` + `Sox9`**；并呈**部分 `Ptprc`/CD45 阳性**这一易混淆特征[r1]。

## Contexts

### Mus musculus · Trachea (normal)
- **RNA** (`10x 3′ droplet` + 全长 plate): +Alox5ap[r1], +Gfi1b[r1], +Spib[r1], +Sox9[r1]（TFs 均 FDR<0.01 LRT）, +Trpm5[r1]
- **谱系归属**：属 **892 个 tuft 细胞**（n=15 小鼠）的 sub-cluster[r1]
- **富集统计**：**白三烯合成（leukotriene biosynthesis）基因集超几何检验 p=3.13×10⁻⁴** —— 该亚型的定义性证据[r1]
- **判别 marker**：**`Alox5ap`（FLAP）** —— 已由 **IF 验证（n=3 小鼠，4 次重复）**[r1]
- **CD45 边缘信号**：**`Ptprc` FDR=0.064** —— **未达常规显著阈值**，属「部分/边际 CD45 阳性」；不得据此把本群判为免疫细胞[r1]
- **形态**：与 pan-tuft 一致 —— 顶端簇 + 侧向胞质延伸[r1]

### Mus musculus · Trachea (lineage / Pulse-Seq)
- **直接由 basal 生成**，速率与 [[airway_tuft1_pou2f3_gng13]] 相近（Extended Data Fig 8g）[r1]
- **谱系骨架**：basal 谱系来源 tuft 总体 **0%（day 0）→ 22.9%（95% CI 0.17–0.30）day 30**；`Scgb1a1-CreER` club 贡献极小（0.6%→6.3%）[r1]
- **Feature**: 见 [[basal_direct_multipotency_rare_airway_lineages]]

## Distinguishing

- **vs [[airway_tuft_cell]]（pan-tuft）**: pan-tuft 标志 `Trpm5/Gnat3/Il25/Tslp` 在 tuft-1 与 tuft-2 均阳，**不能分亚型**；tuft-2 须以 `Alox5ap`（FLAP）＋ `Gfi1b/Spib/Sox9` 判别[r1]。
- **vs [[airway_tuft1_pou2f3_gng13]]**: tuft-1 为 `Pou2f3+ Gng13+` 走味觉传导模块（p=2.07×10⁻¹⁴）＋ Type I/II 味觉受体；tuft-2 不带味觉传导模块，改走白三烯模块[r1]。
- **vs 免疫细胞（`Ptprc`/CD45 陷阱，重要）**: tuft-2 的 `Ptprc` 信号仅 **FDR=0.064**（未显著），若沿用「`CD45+` 即白细胞」的默认读法会把本群误注入免疫区室；判型须以 `Trpm5+` 上皮门控 + `Alox5ap` 为准，并把 `Ptprc` 记为**边际**信号[r1]。
- **vs [[airway_neuroendocrine_cell]]**: NE 为 `Ascl1+ Chga+`；tuft-2 不表达神经分泌程序。两者同出于 basal 但标志轴分离[r1]。
- **vs [[airway_hillock_krt13_squamous]]**: hillock 为 `Krt4/Krt13` 鳞状程序，无 `Alox5ap`/白三烯模块[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **粒度说明**：本页 `granularity: cell_type`，`parent: airway_tuft_cell` —— 为 tuft 细胞内的**亚型**（sub-cluster）建页；若后续文献将其降级为同一 tuft 细胞的状态，应改为 `cell_state` 并保留现 `parent`。
- **`cl_id` 说明**：本文未给出 Cell Ontology 编号，记 `null`；本体层归属经 `parent` 继承[[airway_tuft_cell]]（`CL:0002204`）。
- **`Alox5ap` 的验证级别**：**IF 验证**（n=3 小鼠，4 重复）[r1]。
- **`Ptprc` 的记账口径**：FDR=0.064 属**边际**，页面与后续引用均须写明「部分 CD45 阳性；未达显著」。这是全库「`CD45+` 判免疫」门控的一个已知边界情形，跨数据集比对时若对方平台对 `Ptprc` 更敏感，可能出现「CD45 阳性的上皮 tuft」观感[r1]。
- **统计口径**：白三烯基因集超几何检验（p=3.13×10⁻⁴）＋ 单基因/ TF 层面（`Alox5ap` IF；`Gfi1b/Spib/Sox9` FDR<0.01 LRT）双层证据[r1]。
- **功能注释的证据级别**：`Alox5ap` 为 **FLAP 蛋白编码基因**，属白三烯合成的通路成员；本文的证据是**基因集富集 + 表达**，未做白三烯产物的功能定量（如 LTC4/LTB4 ELISA）或体内扰动[r1]。