---
id: airway_ciliated_cell_cdhr3_foxj1
type: cell_identity
granularity: cell_type
title: Airway Ciliated Cell (Foxj1+ Cdhr3+; rhinovirus receptor / asthma GWAS; only 1.5% of Cftr transcripts)
aliases: [Ciliated cell, Airway ciliated cell, Foxj1+ ciliated cell, Cdhr3+ ciliated cell, Ciliated epithelial cell (airway)]
cl_id: CL:0002145
parent: epithelial_cell
confused_with: [airway_club_cell, airway_hillock_krt13_squamous, airway_neuroendocrine_cell, ionocyte_pulmonary]
core_signature:
  rna:
    pos: [Foxj1, Cdhr3]
    neg: [Scgb1a1, Trp63, Ascl1, Foxi1, Chga]
---

# Airway Ciliated Cell (Foxj1+ Cdhr3+; rhinovirus receptor / asthma GWAS; only 1.5% of Cftr transcripts)

> 小鼠气管上皮的**纤毛细胞**：以 `Foxj1`（ciliogenesis 主控 TF）与 **`Cdhr3`** 为门控[r1]。`Cdhr3` 是**鼻病毒 C 受体**，也是**哮喘 GWAS 风险基因**（与儿童期重症加重相关），在本图谱中呈 ciliated 细胞类型富集（FDR<0.01 LRT）[r1]。稳态下由 **club 细胞**产生（Pulse-Seq 未见 basal → ciliated 轨迹）[r1]。

## Contexts

### Mus musculus · Trachea (homeostasis / normal)
- **RNA** (`10x 3′ droplet scRNA`, 7,193 EpCAM+ cells, n=6 mice; 细胞类型富集判据 FDR<0.01 LRT): +Foxj1[r1], +Cdhr3[r1]
- **谱系来源** (`Pulse-Seq`, `Krt5-CreER/LSL-mT/mG`, day 0/30/60, n=3 mice/time point): 稳态下**由 club 细胞**产生；**未检出 basal → ciliated 的轨迹**（diffusion map 分支中 ciliated 终点挂在 club 之后）[r1] —— 与 tuft / neuroendocrine / ionocyte 的「basal 直接产生」形成对照（见 [[basal_direct_multipotency_rare_airway_lineages]]）[r1]
- **`Cftr` 贡献极低**：ciliated 只表达**全部检出 `Cftr` 转录本的 1.5%**（对照：ionocyte 54.4%）[r1]
- **qRT-PCR 基线**：`Foxj1-GFP+` 分选 ciliated 细胞作为 ionocyte 的 `Cftr` 比较基线 → ionocyte 相对 ciliated 为 **191.6 倍**富集（另：相对 bulk EpCAM+ 为 158.1 倍）[r1] —— 见 [[pulmonary_ionocyte_cftr_dominance_axis]]
- **疾病基因定位**：`Cdhr3` 属本图谱的**哮喘 GWAS 细胞类型定位**结果（ciliated 富集）；同批定位的还有 tuft 的 `Rgs13` 与 ionocyte 的 `Cftr`[r1]

### Mus musculus · Trachea (hillock / stratification caveat)
- **形态学反证**：**hillock 结构缺少 luminal 纤毛细胞**（hillock 为 `Krt4+ Krt13+` 复层簇）→ 判读「ciliated 缺失」区域不得直接读作取材/测序丢失，须先查 hillock 原位形态[r1] —— 见 [[airway_hillock_krt13_squamous]] [r1]

## Distinguishing

- **vs [[airway_club_cell]]**: club 为 `Scgb1a1+ Nfia+`；ciliated 为 `Foxj1+ Cdhr3+`、`Scgb1a1` 低/无。二者是**前后相继**（club → ciliated）而非并列前体[r1]。
- **vs [[airway_hillock_krt13_squamous]]**: hillock 为 `Krt4+ Krt13+ Ecm1+ S100a11+ Cldn3+ Lgals3+ Anxa1+` 复层结构且**无 luminal ciliated 细胞**；不可把 hillock 簇中 `Foxj1` 阴性读作「ciliated 亚型丢失」[r1]。
- **vs [[airway_neuroendocrine_cell]]**: NE 为 `Ascl1+ Chga+`（FDR<0.0001 LRT）、CD81 可分选；**共享 `Cdhr3` 的病毒受体语境 ≠ 同型**（`CDHR3` 亦见于免疫/神经内分泌语境），必须用 `Foxj1` 锚定 ciliated[r1]。
- **vs [[ionocyte_pulmonary]]**: ionocyte 为 `Foxi1+ Ascl3+ Cftr+ Atp6v0d2+ Cochlin+`（0.39–0.42%），是 `Cftr` 的主导来源（54.4%）；ciliated 的 `Cftr` 贡献仅 1.5%[r1]。
- **`Cdhr3+` 不可单独判为 ciliated**：`Cdhr3` 是**疾病相关基因的细胞定位**结果，不是唯一身份门控；须与 `Foxj1` 联用[r1]。
- **`Foxj1` 非 ciliated 专属**：`Foxj1` 亦是室管膜细胞（见 `ependymal_cell`）等具运动纤毛细胞的主控 TF —— 跨组织引用须限定气道语境[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Wagers, A. J., Suva, M. L., Rowe, S. M., Rajagopal, J., & Regev, A. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **上下文中枢**：本页小鼠数据来自 [[montoro2018_mouse_tracheal_airway_epithelium_atlas]]（3′ droplet + 全长板 + Pulse-Seq）[r1]。
- **统计口径**：细胞类型富集（`Cdhr3`）判据 **FDR<0.01 LRT**（3′ droplet）；跨平台 consensus marker 要求 **FDR<0.01 LRT 在两平台同时显著**[r1]。
- **「无 basal → ciliated 轨迹」的边界**：这是**稳态 Pulse-Seq / diffusion map** 层面的阴性发现，不等于「basal 永不出 ciliated」；气道损伤后的 basal 可塑性不在本研究范围（稳态为主）[r1]。
- **`Cftr` 的百分比是「检出转录本占比」**：1.5% vs ionocyte 54.4% 是**同一批检测到的 `Cftr` reads 的归属比例**，不是表达量倍数；倍数由 qRT-PCR 给出（191.6× vs ciliated）[r1]。
- **哮喘 GWAS 定位方法学**：细胞类型富集基于 3′ droplet 差异检验 + GWAS 基因列表交集，属**共定位/富集证据**，非功能验证；`Cdhr3` 的鼻病毒受体功能来自既往文献，本研究未做感染实验[r1]。
- **`cl_id`**：`CL:0002145`（ciliated columnar cell of tracheobronchial tree）；`parent: epithelial_cell`（`CL:0000066`）[r1]。
- **跨物种注意**：人–鼠气道上皮存在类型缺失与基因归并差异（见 [[human_lung_types_mouse_evolution_divergence]]）；人类 ciliated 页面的 `CDHR3` 记录见 [[lung_respiratory_virus_receptor_mapping]]，两页**同源但不同数据集**，标注须分开[r1]。
- **未验证项**：`Foxj1`/`Cdhr3` 在本研究未见蛋白层共染定量；纤毛发生/摆动频率（CBF）仅在 Foxi1-KO 生理实验中被间接读出，非 ciliated 亚型判据[r1]。