---
id: cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry
type: feature
feature_kind: program
title: Cardiac Chamber Transcriptional Asymmetry — LA vs LV 2,058 DEGs but LV vs RV only 24 (RA most divergent across all lineages)
aliases: [Chamber transcriptional asymmetry, LV-RV near-symmetry, Atrial-ventricular DEG asymmetry, Chamber DEG asymmetry, RA most divergent chamber]
modalities: [rna]
key_cells: [cardiomyocyte, atrial_cardiomyocyte, ventricular_cardiomyocyte, fibroblast, endothelial_cell, macrophage, pericyte]
---

# Cardiac Chamber Transcriptional Asymmetry

> 腔室是人心转录组的**一等轴（first-class axis）**，但四条腔室对比的**信息量极不均衡**：**LA vs LV = 2,058 DEGs，而 LV vs RV 仅 24**。同篇图谱内，**RA 是所有谱系中最多相异的腔室**。[r1]
>
> 该不对称性对跨图谱整合有直接后果：任何把「心房身份」当作「疾病状态」的对比都会产生量级错误的假阳性；反过来，把 LV/RV 当作两个不同细胞类型也不成立。

## Composition / Mapping

- **心肌细胞（2,300 个心房-vs-心室 DEGs）**[r1]:
  - 心室侧：`HEY2`（ES 3.75，P = 1.5e-27）、`MYH7`（ES 1.83）
  - 心房侧：`NPPA`（ES 6.89）、`MYL4`（ES 4.23）
- **四对腔室对比的 DEG 数量级**：**LA vs LV = 2,058**；**RA vs RV = 1,134**；**LA vs RA = 248**；**LV vs RV = 24**[r1]
- **非心肌谱系的腔室 DEG 梯度（并列而非等差）**：成纤维细胞 **765** > 内皮 **354**（其中 **220** 由 L-vs-R 驱动）> 巨噬细胞 **320** > 周细胞 **125**[r1]
- **方向翻转基因（sign-flipping）**：成纤维细胞 `CILP`、`ITGBL1`（**LA+ / RV−**）与内皮 `ZNF385D` 在**心房对比与心室对比之间符号相反** —— 即这些基因在「心房 vs 心室」与「左 vs 右」两种对照轴上不保持符号[r1]
- **腔室限制性心肌基因另见专页**：`PITX2`（LA 2.3% CM）、`HCN4`（RA 4.3%）、`HAMP`（RA 18.3%）、`SLC5A12`（RA 5.8%）→ [[cardiac_chamber_restricted_cm_genes_pitx2_hcn4_hamp]]；以及方向相反的肌节基因 `MYOT`/`TNNT1`（**RV 与 LA 双双富集**）[r1]
- **RA 的谱系广谱偏异**：RA 在**所有谱系**中都是最多相异的腔室（包括免疫亚簇的腔室印记，如 94.0% 右心房的 M-S2 见 [[cardiac_macrophage_ms2_col23a1_right_atrial]]、88.2% 右心房的 EC-3 见 [[cardiac_endocardial_ec_bmx_npr3_ecs2]]）[r1]

## Cross-modal Behavior

- **RNA (`10x 3' v2 snRNA`)**: 不对称性在**核内转录本层**测定（287,269 nuclei，7 供体，4 腔室侧壁）；核内偏置使成熟/胞浆转录本读数偏低，故 DEG 计数应视为**保守下界**（尤其分泌型与短寿命转录本）[r1]
- **Chromatin 对照（另库，非本页证据）**: 本图谱**无**染色质模态；腔室调控层（atria-vs-ventricles DA cCRE、LV-vs-RV 的 101 个 DA cCRE）由 Hocker 2021 sci-ATAC 提供，与本页的「LV vs RV 仅 24 DEGs」在**方向一致但量纲不同**（DEG 数 vs DA cCRE 数），不可互相换算
- **Spatial**: 本图谱无空间模态；腔室区分只由**取材位点（侧壁）**保证，故「腔室」在此等于**取样的四个侧壁区**，不含间隔/心尖/传导系统
- **去背景后的读数**: 所有腔室 DEG 均在 **CellBender v0.1 去背景之后**计算（见 [[cellbender_ambient_background_removal_cardiac_snrna]]）；未去背景时，`NPPA`/`VWF` 类高丰度转录本会**溢出**并制造虚假的腔室差异（作者报告 `NPPA` 出现在 FB-S2、`VWF` 出现在 P-S2）[r1]

## Specificity & Pitfalls

- **「LV vs RV = 24」不能读成「左右心室相同」**: 它是**近对称**（power 与效应量共同作用）而非等价性证明；作者同时指出性别差异分析欠功效（4 女 / 3 男）[r1]
- **不要用 DEG 数当「生物学差异大小」的度量**: 2,058 vs 24 的差异既含生物学（心房 = 两种不同的腔室程序，心室 = 单一压力泵的两个镜像），也含**取样与分母效应**（供体-腔室不平衡、每腔室核数不同）；跨图谱比较前须核对 DEG 统计口径（阈值、协变量、细胞数下界）
- **方向翻转（sign-flipping）是最容易出错的坑**: 若脚本假设「某基因在心房上调」即可外推到「右心上调」，`CILP`/`ITGBL1`/`ZNF385D` 会直接反例；任何腔室 DE 结果表都必须**逐对比标注符号**，禁止跨对比合并[r1]
- **RA-as-divergent 的本质待解**: 「RA 最相异」可能是**生物学（右房压/容量感受、SAN 邻近、腔静脉入口）**、也可能是**采样（侧壁位置偏移、供体-腔室不平衡）**；作者未做机制性验证，故该结论只可作为**先验提示**，不能作为「右房是独立细胞类型」的依据[r1]
- **与「腔室印记」区分**: 腔室 DEG 数（本页）是**同谱系跨腔室**的转录差异；腔室印记亚簇（EC-3、M-S2）是**亚簇水平**的比例偏倚 —— 两者层次不同，不可互相解释[r1]
- **心肌侧的两处结构性陷阱**: ① 心室心肌占簇 4/6/15 三个簇，**泛心室单 marker 在全局层级检不出**；② 簇 15（[[ventricular_cardiomyocyte_cms4_ankrd1_kcp_remodeled]]）73% 来自单供体（P1708 的 RV），把一个**个体特异状态**混进了「腔室对比」的分母[r1]
- **非心肌腔室差异不是「同质」的**: 成纤维 765 > 内皮 354 > 巨噬 320 > 周细胞 125 是**并列梯度**，不是严格排序论证；且内皮 354 中 220 由 L-vs-R 驱动，即**内皮侧的主要对比轴是左右而非心房-心室**——与心肌相反，这本身就是重要区分[r1]

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5

## Notes

- **本页是「腔室轴」的 program/nature 页**，不是细胞类型页：它不定义任何细胞，只描述**同谱系跨腔室**的转录对比结论，供 [[tucker2020_human_heart_chamber_snrna_atlas]]、[[atrial_cardiomyocyte]]、[[ventricular_cardiomyocyte]] 引用。
- **统计口径**: DEG 数来自 Tucker 2020 的簇/谱系级腔室对比（Louvain res 1.0 → 17 簇 / >20 亚簇）；每个对比的检验阈值与协变量以原文方法为准。跨论文搬用「DEG 数」比较**必须先对齐阈值**（同一图谱内 2,058 vs 24 才可比）。
- **与同代图谱的关系**: Litviňuková 2020 的采样包含间隔与心尖（非纯侧壁）、14 供体；本文为 7 供体 / 4 侧壁。**供体数更少**会压低 DEG 检出（尤其供体间高变基因），这是「LV vs RV = 24」的一个方法学候选解释，与生物学近对称并不互斥。
- **后续验证路径**: ① 在两图谱的等深度核内计数上重算四对腔室对比；② 把**方向翻转基因**作为独立性检验集（若在另一图谱不翻转，则为取样/统计产物）；③ 对 RA 的广谱偏异做**供体-腔室配对**的严格分析，区分生物学与采样。
- **与遗传学层的接口**: 腔室限制基因与 AF/PR 遗传度富集的衔接见 [[cardiac_celltype_heritability_enrichment_ldsc_pericyte_mi_adipocyte_ldl]]（本图谱侧为表达层读出）。