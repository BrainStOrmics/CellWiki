---
id: airway_hillock_squamous_turnover_program
type: feature
feature_kind: program
title: Hillock Squamous Turnover Program (Krt4/Krt13 squamous module; EdU 7.7% vs 2.4%; faster basal->club flux)
aliases: [Hillock program, Krt13 squamous module, Airway hillock turnover program]
modalities: [rna, protein]
key_cells: [airway_hillock_krt13_squamous, basal_cell_proximal_airway, airway_club_cell]
---

# Hillock Squamous Turnover Program

> 程序级 feature：**hillock** 是假复层纤毛气道上皮中此前未描述的一种**分层鳞状样结构**，其分子程序由 `Krt4`/`Krt13` 鳞状模块 + 黏附 + 免疫调节两部分组成，并伴随**更高的增殖/turnover**[r1]。本页只写**程序与动力学**；细胞身份与形态学见 [[airway_hillock_krt13_squamous]]。

## Composition / Mapping

### DECOMP：`Krt13+` 细胞 vs 全部细胞（FDR<0.05 LRT；|log2FC|>1 高亮）
- **黏附 / 鳞状分化模块**: `Cldn3`、`Ecm1`、`S100a11`[r1]
- **免疫调节模块**: `Lgals3`、`Anxa1`（FDR<1e-10）—— 与哮喘/免疫调节相关的读出[r1]
- **核心结构基因**: `Krt4`、`Krt13`（cell-type-enriched，FDR<1e-5 LRT）[r1]
- **MSigDB 通路富集**: 超几何检验，按 −log10 FDR 排序，命中黏附/鳞状分化与免疫调节两类通路[r1]

### 动力学（定量）
- **EdU+ `Krt13+` 共染**: hillock 内 **7.7%**（95% CI 4.8–10.5%）vs 非 hillock **2.4%**（95% CI 1.8–3.1%），n=4 小鼠，LRT[r1]
- **Club 谱系标记随时间衰减**: 10.2%（day 5）→ 5.2%（day 80），n=3[r1]
- **谱系标记 club 细胞携带更高 basal 签名**（Mann-Whitney U）并落在 basal→club 的 **PC-1** 极[r1]
- **hillock 内 club 细胞的产生速率更高**：量化回归斜率秩检验（Extended Data Fig 7d）[r1]
- **轨迹归属**: hillock 对应 `DC2/3` 分支（k=1,908），不同于 canonical basal→club 的 `DC1/2`（k=555）；`Krt8/Krt2` 无法区分二者[r1]

## Cross-modal Behavior

- **RNA（DECOMP / LRT）**: 程序由 DECOMP 差异表达 + MSigDB 通路富集定义；`Krt13` 为 cell-type-enriched 核心[r1]
- **Protein / IF**: `Krt13` 与 `Trp63`（basal）、`Scgb1a1`（luminal club）、`EdU` 共染 —— 分层构造（`Trp63+ Krt13+` basal → `Scgb1a1+ Krt13+` luminal）与 EdU 定量均来自共染[r1]
- **Lineage tracing（Pulse-Seq）**: 标记率随时间**下降**（10.2% → 5.2%）说明 hillock 内 club 细胞**更新更快**（旧标记被更快稀释）[r1]
- **PCA**: hillock 基因模块与近远端异质性共载于 club 细胞 **PC-2** → 见 [[airway_proximodistal_mucous_metaplasia_gradient]] [r1]

## Specificity & Pitfalls

- **hillock ≠ 全上皮的鳞状化生**：`Krt4+ Krt13+` 群是**局灶、连续、分层**的结构，且**缺乏腔面 ciliated 细胞**；不得把任何 `Krt13+` 上皮细胞都判为 hillock（[[airway_club_cell]] 亦有 `Krt13+` 亚群）[r1]
- **`Krt13+` 与 club 身份重叠**：hillock 的 luminal 层为 `Scgb1a1+ Krt13+` club；用 `Scgb1a1` 单独判 club 会把 hillock club 与普通 club 混为一谈[r1]。
- **增殖读数来自 EdU 共染而非单细胞周期评分**：7.7% vs 2.4% 是组织学定量（n=4）；scRNA 中不做周期回归解读[r1]。
- **「标记率下降」的双向解读**：标记率下降既可读作「turnover 快」也可读作「前体消耗」；本文给出的是**量化回归斜率秩检验**的比较证据，而非机制因果[r1]。
- **PC-2 共载**：hillock 模块与近远端轴共载，任何「hillock 特异的近远端极性」陈述都需正交验证[r1]。
- **人/雪貂侧未验证**：本程序的全部证据为小鼠气管；人支气管未见对应结构描述（见 [[montoro2018_mouse_tracheal_airway_epithelium_atlas]]）[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **上游页面**: [[airway_hillock_krt13_squamous]]（细胞身份）、[[airway_club_cell]]、[[basal_cell_proximal_airway]]、[[montoro2018_mouse_tracheal_airway_epithelium_atlas]]（context）。
- **`Lgals3`/`Anxa1` 的免疫读数**: 两基因 FDR<1e-10，是与哮喘/免疫调节的**关联性**证据（作者未做 hillock 特异的免疫功能实验）[r1]。
- **未建页的关联基因**: `Cldn3`、`Ecm1`、`S100a11` 属普通 marker，按 schema 不单独建页[r1]。