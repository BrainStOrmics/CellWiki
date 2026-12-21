---
id: airway_hillock_krt13_squamous
type: cell_identity
granularity: cell_type
title: Airway Hillock Cell (Krt4+ Krt13+ Ecm1+ S100a11+ Cldn3+ Lgals3+ Anxa1+)
aliases: [Hillock, Hillock cell, Krt13+ hillock, Krt4+ hillock, Squamous hillock, Krt13+ epithelial cell, Hillock (airway)]
cl_id: null
parent: epithelial_cell
confused_with: [basal_cell_proximal_airway, airway_club_cell, airway_goblet1_tff2_muc5b]
core_signature:
  rna:
    pos: [Krt4, Krt13, Ecm1, S100a11, Cldn3, Lgals3, Anxa1, Trp63]
    neg: [Foxj1, Cdhr3]
  protein:
    pos: [KRT4, KRT13, TRP63]
    neg: [FOXJ1, SCGB1A1]
---

# Airway Hillock Cell (Krt4+ Krt13+ Ecm1+ S100a11+ Cldn3+ Lgals3+ Anxa1+)

> 假复层纤毛气管上皮中**连续的分层细胞小岛**，腔面**缺失纤毛细胞**——小鼠气道中此前未被描述的一种**鳞状/移行（squamous/transitional）结构**。核心门控：`Krt4+ Krt13+`，并叠加黏附/鳞状分化模块（`Ecm1/S100a11/Cldn3`）与免疫调节模块（`Lgals3/Anxa1`）[r1]。

## Contexts

### Mus musculus · Trachea (normal)
- **RNA** (`10x 3′ droplet` + 全长 plate): +Krt4[r1], +Krt13[r1]（FDR<1e-5 LRT）, +Ecm1[r1], +S100a11[r1], +Cldn3[r1], +Lgals3[r1], +Anxa1[r1]
- **结构特征**：连续的**分层细胞群**；其腔面**不含 ciliated 细胞**（与周围假复层纤毛上皮形成鲜明对比）[r1]
- **两层构成**：**底层** = `Trp63+ Krt13+` **basal** 样细胞；**腔面层** = `Scgb1a1+ Krt13+` **luminal（club 样）** 细胞 —— 即 hillock 内部自带一条 basal→luminal 梯度[r1]
- **DEG 显著性**：`Krt13` FDR<1e-5 LRT；`Lgals3`/`Anxa1`（asthma / 免疫调节模块）FDR<1e-10[r1]
- **高更新（turnover）**：EdU+ 比例 **7.7%（95% CI 4.8–10.5%）** vs 非 hillock 区 **2.4%（95% CI 1.8–3.1%）**（n=4 小鼠，LRT）[r1]
- **谱系动态**：`Scgb1a1-CreER` 追踪的 club 谱系标记在 hillock 内**随时间下降 10.2%（day 5）→ 5.2%（day 80）**（n=3）[r1]
- **通量差异**：hillock 内 **basal→club 通量更快**（分位回归斜率秩和检验，Extended Data Fig 7d）[r1]
- **轨迹归属**：hillock 分支 = 扩散映射 **DC2/3（k=1,908）**，与 canonical basal→club 分支 **DC1/2（k=555）** 分离；**`Krt8/2` 不能区分这两条路径**[r1]
- **Protein** (`IF`): KRT13 与 TRP63 / SCGB1A1 共染验证两层结构；EdU 与 Krt13 共染定量[r1]

### Mus musculus · Trachea (Pulse-Seq lineage kinetics)
- **`Krt5-CreER` 谱系追踪**（LSL-mT/mG，day 0/30/60，每时点 n=3 小鼠）：hillock 内的 `Scgb1a1+ Krt13+` club 细胞由 **`Trp63+ Krt13+` basal** 直接供给[r1]
- **定量读出**：用**分位回归斜率 β**（Wald 检验）刻画通量；新近被标记的 club 细胞携带**更高的 basal 特征**（Mann-Whitney U），并落在 PC-1 的 basal→club 极[r1]
- **PC-2 模块**：17,700 个 Pulse-Seq club 细胞 PCA 的 **PC-2** 同时载入**近远端异质性**与 **hillock 基因模块**，即 hillock 程序是被独立于 PC-1 分化轴捕捉的第二条变异轴[r1]

## Distinguishing

- **vs [[basal_cell_proximal_airway]]**: hillock 的**底层**细胞确实是 `Trp63+ Krt13+` basal 样细胞，但 hillock 作为结构还包含 `Scgb1a1+ Krt13+` 腔面层；**`Krt13+` 是 hillock 的判别轴而非 basal 的判别轴**——静息 airway basal 以 `Trp63+ Krt5+` 为主，非 hillock 状态不表达 `Krt13`[r1]。
- **vs [[airway_club_cell]]**: hillock 腔面层 `Scgb1a1+`，与 club 共享分泌标志，但**叠加 `Krt4/Krt13` 鳞状模块**且位于分层小岛内部；凡 `Scgb1a1+ Krt13+` 双阳者应记为 hillock-associated club 而非普通 club[r1]。（注：本文为小鼠证据；该 `Krt13+` club 子集见 [[airway_club_cell]]。）
- **vs [[airway_goblet1_tff2_muc5b]] / goblet**: goblet 走 `Foxq1+ Gp2+ Muc5ac+` 黏液程序并经 club 中间体生成；hillock 走 `Krt4/Krt13/Cldn3` 鳞状程序，两者无重叠[r1]。
- **vs [[airway_ciliated_cell_cdhr3_foxj1]]**: hillock 的定义之一即**腔面缺失 ciliated 细胞**；`-Foxj1`、`-Cdhr3` 为排除门控[r1]。
- **vs 上皮内免疫/基质样群**：`Lgals3/Anxa1` 属**上皮自身表达的免疫调节模块**（MSigDB 富集，FDR<1e-10），不可据此把 hillock 判为浸润免疫细胞；须以 `Trp63/Krt13` 上皮门控并排除 `CD45` 污染[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **命名来源**：本文以形态学与 `Krt13` 表达命名该结构为「hillock」；`aliases` 收入 `Krt13+ hillock` / `Krt4+ hillock` / `Squamous hillock` 以便检索，均为同一实体。
- **`cl_id`**：本文未给出 Cell Ontology 编号，故记 `null`；`parent` 挂 `epithelial_cell`（`CL:0000066`）。若后续本体稳定发布（如 airway hillock / squamous epithelial cell of trachea）应回填而非新建兄弟页。
- **DECOMP 与富集口径**：`Krt13+` 细胞 vs 全部细胞的 DECOMP（FDR<0.05 LRT，|log₂FC|>1 高亮）＋ MSigDB 通路富集（超几何检验）给出**黏附/鳞状分化（`Cldn3`, `Ecm1`, `S100a11`）**与**免疫调节（`Lgals3`, `Anxa1`；FDR<1e-10）**两大模块[r1]。
- **`Krt8/2` 陷阱**：本文明确 `Krt8/2` **不能**区分 DC1/2（canonical，k=555）与 DC2/3（hillock，k=1,908）两条 basal→club 路径；判型请用 `Krt13`/`Krt4` + 扩散映射分支归属[r1]。
- **物种范围**：本页证据为**小鼠气管**；人支气管上皮中是否存在同源 hillock 结构在本文未做验证（人侧仅验证了 `FOXI1/CFTR` ionocyte），跨物种搬运 `Krt13+` 门控前需另证。相关 feature 页：[[airway_hillock_squamous_turnover_program]]。