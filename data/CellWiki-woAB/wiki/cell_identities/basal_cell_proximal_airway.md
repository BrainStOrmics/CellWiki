---
id: basal_cell_proximal_airway
type: cell_identity
granularity: cell_type
title: Airway Basal Cell — Multipotent Direct Parent of Club, Tuft, Neuroendocrine and Ionocyte Lineages (Trp63+ Krt5+; 53.5% of tracheal epithelium)
aliases: [Basal cell, Bas-px, Bas, Bas-p, Bas-d, Airway basal cell, KRT5+ basal cell, Basal cell (proximal), Basal cell (distal), Trp63+ basal cell, Krt5+ basal cell, Trp63+Krt13+ basal, Airway basal progenitor]
cl_id: CL:0002327
parent: epithelial_cell
confused_with: [serous_cell_airway, club_cell, myoepithelial_cell, airway_hillock_krt13_squamous]
core_signature:
  rna:
    pos: [KRT5, KRT15, TP63, KRT17, ALOX15, ADH7, SNCA, POSTN, ISLR, PCDH7, Trp63, Krt5]
    neg: [EPCAM_lo, KRT8_hi, SCGB1A1, Foxj1, Cftr, Gnat3, Chga]
  protein:
    pos: [KRT5, TP63, NGFR]
    neg: [CD45, CD31]
---

# Airway Basal Cell — Multipotent Direct Parent of Club, Tuft, Neuroendocrine and Ionocyte Lineages

> 气道**基底细胞（`KRT5+` 静息储备）**，沿近–远端轴分为两个**静息态**：**Bas-px**（近端大气道）与 **Bas**（近端 + 远端小气道），二者**差异数百个基因**；另有增殖态 **Bas-p_ ** 与分化中 **Bas-d**[r1]。核心门控：`KRT5+ TP63+ KRT15+` + 近端激素合成程序（`ALOX15/ADH7/SNCA`）+ 黏附程序（`POSTN/ISLR/PCDH7`）[r1]。
>
> 小鼠气管的一手谱系追踪证据 [r2] 把 basal 定为**多能直接母细胞**：它**自我更新**，并**以相当速率直接产出 club、tuft（两亚型）、神经内分泌与 [[ionocyte_pulmonary]]**；而 [[airway_club_cell]] 对稀有谱系的贡献极小。见 [[basal_direct_multipotency_rare_airway_lineages]] [r2]。

## Contexts

### Homo sapiens · Lung (normal, proximal bronchus)
- **RNA** (`10x 3′ scRNA` + `Smart-seq2`): +KRT5[r1], +KRT15[r1], +TP63[r1], +KRT17[r1], +ALOX15[r1], +ADH7[r1], +SNCA[r1], +POSTN[r1], +ISLR[r1], +PCDH7[r1]
- **两个静息态分野**：**Bas-px**（近端大假复层气道）vs **Bas**（近端 + 远端小简单气道）**相差数百个基因**[r1]
- **近端特异性程序**：激素/脂质介质合成基因 `+ALOX15`、`+ADH7`、`+SNCA`；细胞黏附基因 `+POSTN`、`+ISLR`、`+PCDH7`[r1]
- **增殖态 Bas-p_**：细胞周期富集，**主要位于近端**；近端基底细胞中约 **1/3 处于活跃周期**[r1]
- **分化中 Bas-d**：`lo:KRT5`，`+HES1`、`+KRT7`、`+SCGB3A2`，**具过渡形态**[r1] —— 即沿 basal → luminal（club/goblet）方向的过渡态[r1]

### Homo sapiens · Lung (normal, distal bronchiole)
- **RNA** (`10x 3′ scRNA`): 以 **Bas** 态为主；`KRT5+` 但**近端三项激素基因与黏附三项低/无**[r1]
- **Spatial** (`smFISH`): 近端/远端 basal 态的区域归属经 ≥2 名与测序不同供体的多重 smFISH 验证（≥10 视野/定量）[r1]
- **过渡关系**：Bas-d 的 `+SCGB3A2` 连接 club/goblet 谱系，见 [[serous_cell_airway]] 与 [[ionocyte_pulmonary]]（气道上皮共同构成近–远端连续谱）[r1]

### Homo sapiens · Lung (viral receptor mapping)
- **Virus receptor**: `NECTIN4`（麻疹病毒受体）在**club、ciliated、goblet 与 Bas-d（分化中 basal）**中富集 —— 静息 Bas/Bas-px 不是 `NECTIN4` 主导群体，**分化中 Bas-d 才进入受体阳性集合**；见 [[lung_respiratory_virus_receptor_mapping]] [r1]

## Distinguishing

- **vs [[serous_cell_airway]]**: serous 为分泌型（`LTF+ LYZ+ BPIFB1+`，产出 `CCL28`），basal 为 `KRT5+ TP63+` 静息储备且不表达上述抗菌酶谱[r1]。
- **vs club / goblet**: club/goblet 是 luminal 分化终点；**Bas-d 是二者之前的过渡态**——`KRT5` 下调、`HES1/KRT7/SCGB3A2` 上调，形态上呈过渡[r1]。判型不可只看 `KRT5`（Bas-d 已 `lo:KRT5`）[r1]。
- **Bas-px vs Bas（两个静息态）**: 判别轴是**近端激素合成（`ALOX15/ADH7/SNCA`）+ 黏附（`POSTN/ISLR/PCDH7`）**，不是单一 marker[r1]。
- **vs [[ionocyte_pulmonary]]**: ionocyte 是 `CXCR4+ MC1R+`、占 0.01% 的气道稀有细胞，与 basal 无重叠[r1]。
- **vs 平滑肌 / 基质 `ACTA2+` 群**: basal 属 `EPCAM+` 上皮门控；[[fibromyocyte_human]] 与 airway smooth muscle 为 `EPCAM− CD31− CD45−` 基质管[r1]。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., Chang, S., Conley, S. D., Mori, Y., Seita, J., Berry, G. J., Shrager, J. B., Metzger, R. J., Kuo, C. S., Neff, N., & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5
- [r2] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **四个 basal 状态共存**：本页以**静息双态（Bas-px / Bas）**为身份主体，把增殖态 **Bas-p_ **（周期富集、主要近端、近端 basal 中约 1/3 活跃）与分化中 **Bas-d**（`lo:KRT5`、`+HES1/+KRT7/+SCGB3A2`、过渡形态）作为**同页所述的状态轴**记录；若后续文献给出独立证据，可按 `cell_state` 拆分并用 `parent: basal_cell_proximal_airway` 挂接[r1]。
- **近–远端轴是连续变量而非二分**：`ALOX15/ADH7/SNCA` 与 `POSTN/ISLR/PCDH7` 定义的是**近端极性**，远端 Bas 是其低表达端；注释时优先记 `niche:`/区域坐标而非硬切[r1]。
- **平台**：`10x Chromium 3′`（通量/稀有类型发现）+ `Smart-seq2`（更深全长）；本图谱**故意不做批次校正**，跨供体比较须在同一供体内进行；解离诱导基因、核糖体/线粒体基因与 ambient RNA 在簇分辨率中被**屏蔽**（见 [[human_lung_cell_atlas_travaglini2020]]）[r1]。
- **本体**：`CL:0002327`（airway basal cell）；`EPCAM+` 分选管回收[r1]。
- **物种差异**：人类 basal 相关的部分程序在小鼠中不同；小鼠缺失 58 个人类类型中的 17 个（含 14 个新类型的 12 个）——见 [[human_lung_types_mouse_evolution_divergence]] [r1]。