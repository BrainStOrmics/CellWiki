---
id: airway_tuft_cell
type: cell_identity
granularity: cell_type
title: Airway Tuft Cell (Trpm5+ Il25+ Tslp+ Rgs13+ Gnat3+; chemosensory, Type-2 alarmin source)
aliases: [Tuft cell, Brush cell, Airway tuft cell, Tracheal tuft cell, Trpm5+ tuft cell, Chemosensory epithelial cell]
cl_id: CL:0002204
parent: epithelial_cell
confused_with: [airway_tuft1_pou2f3_gng13, airway_tuft2_alox5ap_gfi1b_spib, airway_neuroendocrine_cell, airway_hillock_krt13_squamous]
core_signature:
  rna:
    pos: [Trpm5, Il25, Tslp, Rgs13, Gnat3]
    neg: [Scgb1a1, Trp63, Foxj1]
  protein:
    pos: [TRPM5, GNAT3]
    neg: [CD45, KRT5]
---

# Airway Tuft Cell (Trpm5+ Il25+ Tslp+ Rgs13+ Gnat3+)

> 气道上皮的**化学感受（chemosensory）细胞**，也是 **Type-2 警报素（`Il25` + `Tslp`）** 的主要上皮来源；形态上具**顶端簇（apical tuft）与侧向胞质延伸**。核心门控：`Trpm5+ Gnat3+ Il25+ Tslp+ Rgs13+`[r1]。

## Contexts

### Mus musculus · Trachea (normal)
- **RNA** (`10x 3′ droplet` + 全长 plate): +Trpm5[r1], +Il25[r1], +Tslp[r1]（Il25/Tslp FDR<1e-10 LRT）, +Rgs13[r1], +Gnat3[r1]
- **细胞数**：**892 个 tuft 细胞（n=15 小鼠）**——属极稀有上皮群[r1]
- **形态**：**顶端簇**（apical tuft）+ **侧向胞质延伸**（lateral cytoplasmic extensions）；稀疏分布于上皮层[r1]
- **GPCR / 味觉受体库**：tuft 细胞高表达 **GPCR 与味觉受体**（FDR<0.001 LRT），包括 **Type I 与 Type II 味觉受体**（全长 plate，FDR<0.05）[r1]
- **Asthma GWAS 定位**：`Rgs13`（IgE 介导的肥大细胞脱颗粒关联基因）以 **cell-type-enriched FDR<0.01 LRT** 归到 tuft 细胞[r1]
- **亚型结构**：可再分 **[[airway_tuft1_pou2f3_gng13]]（味觉传导）** 与 **[[airway_tuft2_alox5ap_gfi1b_spib]]（白三烯合成）**，另有 **immature tuft** 簇（top-20 marker 成熟度打分）[r1]

### Mus musculus · Trachea (lineage / Pulse-Seq)
- **直接来源 = basal 细胞**：`Krt5-CreER` 谱系追踪显示 **basal 谱系来源 tuft 比例 0%（day 0）→ 22.9%（95% CI 0.17–0.30）day 30**（LRT）[r1]
- **club 贡献极小**：`Scgb1a1-CreER` 追踪 **0.6%（day 0）→ 6.3%（day 30）** —— 不得因少量 club 来源而把 tuft 记为 club 衍生[r1]
- **两亚型皆由 basal 直接生成**，速率相近（Extended Data Fig 8g）[r1]
- **Feature**: 见 [[basal_direct_multipotency_rare_airway_lineages]]

### 跨物种对照（human）
- 人肺 **tuft cell** 在 Travaglini 2020 人肺图谱中**未被回收**（该图谱 58 群中最稀的 `ionocyte` 才是唯一被回收的 0.01% 级群体）——**未回收 ≠ 不存在**，见 [[human_lung]] [r2]

## Distinguishing

- **vs [[airway_tuft1_pou2f3_gng13]]**: tuft-1 叠加**味觉传导**基因集（`Pou2f3` + `Gng13`，超几何 p=2.07×10⁻¹⁴）；pan-tuft 标志（`Trpm5/Il25/Tslp`）在两者均阳，**不可用 pan-tuft 判亚型**[r1]。
- **vs [[airway_tuft2_alox5ap_gfi1b_spib]]**: tuft-2 以**白三烯合成**（`Alox5ap`/FLAP，p=3.13×10⁻⁴）+ TFs `Gfi1b/Spib/Sox9` 判别，并呈**部分 `Ptprc`/CD45 阳性（FDR=0.064）**[r1]。
- **vs [[airway_neuroendocrine_cell]]**: NE 为 `Ascl1+ Chga+`（FDR<0.0001 LRT）；tuft 为 `Trpm5+ Gnat3+ Il25+`，两者虽同属 basal 直接产出且均稀有，但标志与功能轴（化学感受/警报素 vs 神经分泌）不重叠[r1]。
- **vs [[airway_hillock_krt13_squamous]]**: hillock 为 `Krt4/Krt13` 鳞状程序；tuft 不表达鳞状模块。二者亦无 β 通量重叠叙述[r1]。
- **vs 其它 club 态**: `Scgb1a1-CreER` club 谱系确实贡献 6.3% 的 tuft（day 30），故**谱系追踪阳性不等于身份判定**；身份须以 `Trpm5+/Gnat3+/Il25+` 定[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5
- [r2] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., Chang, S., Conley, S. D., Mori, Y., Seita, J., Berry, G. J., Shrager, J. B., Metzger, R. J., Kuo, C. S., Neff, N., & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **`cl_id` 说明**：`CL:0002204`（tuft cell）——本文未直接给出 CO 编号；此处按通用本体的 tuft cell 借用，**仅表示本体归属而非物种等价**，人 vs 鼠 tuft 的分子对应仍需独立证据（见 [[human_lung]] 侧「未回收」记录 [r2]）。
- **consensus marker 门禁**：跨平台 marker 须在 3′ droplet 与全长 plate **两平台均 FDR<0.01 LRT**；`Il25`/`Tslp` 达 FDR<1e-10，味觉受体（Type I/II）在**全长 plate** 才达 FDR<0.05，说明短读长平台上该受体库易被低估[r1]。
- **成熟度**：immature tuft 簇由 top-20 marker 打分与 mature tuft 分开（basal 与 club 降采样至 1,000 以平衡比较）[r1]。
- **功能注释的证据级别**：`Rgs13` 的 asthma 关联来自 **GWAS 定位 + 表达富集**；「IgE 介导肥大细胞脱颗粒」为**注释性功能联想**（该基因的既有机制），本文未做 tuft 侧的功能扰动实验。`Il25/Tslp` 为**表达证据**（警报素来源），未做体内敲除读数[r1]。
- **与 ionocyte 的对照**：两者均为 basal 直接产出的稀有群（tuft 892 cells；ionocyte 0.39–0.42%、~1,038 ± 501/气管），但判型轴完全分离——见 [[ionocyte_pulmonary]] [r1]。