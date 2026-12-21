---
id: kidney_principal_cell_aqp2
type: cell_identity
granularity: cell_type
title: Collecting-Duct Principal Cell (Aqp2+ Aqp3+ Hsd11b2+ Nr3c2+ Scnn1b/g; Notch2+ Hes1+ Notch-receiving)
aliases: [Principal cell, PC, Collecting duct principal cell, Cluster 6 (Park 2018), AQP2+ principal cell, Principal-like cell, PLC, Cluster 1 (Ransick 2019 ureteric), Cluster 2 (Ransick 2019 nephron)]
cl_id: CL:0002072
parent: kidney_collecting_duct_cell
confused_with: [kidney_intercalated_cell_atp6v1b1, kidney_collecting_duct_transitional_cell, kidney_dct_slc12a3_wnk]
core_signature:
  rna:
    pos: [Aqp2, Aqp3, Hsd11b2, Nr3c2, Scnn1b, Scnn1g, Notch2, Hes1]
    neg: [Atp6v1b1, Atp6v1g3, Jag1, Slc12a3]
---

# Collecting-Duct Principal Cell (Aqp2+ Aqp3+ Hsd11b2+ Nr3c2+ Scnn1b/g; Notch2+ Hes1+)

> 集合管**主要细胞**（本文 cluster 6）：水/钠重吸收的效应细胞，门控 `Aqp2+ Aqp3+`（水通道）+ `Nr3c2`(MR)/`Hsd11b2`/`Scnn1b`/`Scnn1g`(ENaC)（醛固酮-钠通路）[r1]。在本库的谱系里它同时是 **Notch 信号接收方**（`Notch2+ Hes1+`，配体 `Jag1` 在 [[kidney_intercalated_cell_atp6v1b1]] 一侧）[r1]，并且是**集合管可塑性**的一个端点（见 [[collecting_duct_ic_pc_interconversion_plasticity]]）。后续谱系追踪证实 PC 具有**双重胚胎起源**（后肾间充质 + 输尿管芽），详见下方 [r2]。

## Contexts

### Mus musculus · Kidney (healthy adult, normal — whole-kidney droplet scRNA-seq)
- **RNA** (`scRNA`, 10x droplet, whole kidney; 7 male mice, 43,745 post-QC cells): +Aqp2[r1], +Aqp3[r1], +Hsd11b2[r1], +Nr3c2[r1], +Scnn1b[r1], +Scnn1g[r1]
- **RNA** (`Notch axis`, 方向性): +Notch2[r1], +Hes1[r1]（受体 + 靶转录因子，即 **Notch-receiving**）；同图集中 `Jag1` 高表达于 IC 而非本簇[r1] —— 见 [[notch_jag1_hes1_intercalated_to_principal_axis]]
- **Lineage origin**: 属**输尿管芽来源**的集合管簇群（clusters 6–8），与后肾间充质来源的小管上皮（clusters 2–5，[[kidney_tubule_epithelial_cell]]）在本文的谱系几何上**分开**[r1] —— 见 [[kidney_collecting_duct_cell]]、[[park2018_mouse_kidney_scrna_atlas]]
- **Lineage tracing** (`Aqp2Cre-mTmG`, adult): PC 来源的标记细胞给出 **61.6% AQP2⁺ / 29.2% ATP6V1B1⁺ / 9.2% double-positive** —— 即 PC 区室可以给出 IC 样细胞，且约 9.2% 落在双阳过渡态[r1]
- **Pseudotime** (`Monocle`, clusters 6–8): 过渡细胞（cluster 8）落在 **IC 与 PC 两端之间**，支持「IC↔PC 单一连续谱」的读法[r1] —— 见 [[kidney_collecting_duct_transitional_cell]]
- **Proliferation excluded**: 集合管簇中**无细胞周期基因富集**，故 IC→PC 的转换**不是**由增殖（选择性扩增）解释[r1]
- **Disease-gene specificity** (`Mendelian`, Fig. 2): 单基因**血压**基因中，`Nr3c2`、`Scnn1b`、`Scnn1g`、`Hsd11b2` 的表达被限制于本簇（**PC 特异**）[r1]；另有 DCT 特异的一组（见 [[kidney_dct_slc12a3_wnk]]）
- **Gain-of-function perturbation** (`Pax8rtTA/TRE-NICD`, 成人小管可诱导 Notch 胞内域): NICD 诱导后 **↑AQP2⁺ 细胞**、**↓ATP6V1B1⁺** 与 **↓ADGRF5⁺**（A-IC）细胞；新生 PC 共表达 `Aqp3`/`Hsd11b2`[r1] —— 即 IC→PC 的**方向**由 Notch 增益决定
- **CKD models** (`folic-acid 小鼠 CKD`): 正常时 IC/PC **交替排列**的格局丧失，**↑AQP2⁺**、**↓ATP6V1B1⁺/ADGRF5⁺**，去卷积（in-silico bulk deconvolution）复现 IC→PC 偏移；伴随**血总 CO₂ 下降**（代谢性酸中毒）[r1] —— 见 [[ckd_ic_to_pc_shift_metabolic_acidosis]]
- **Human CKD biopsies** (n=91, 高血压 + 糖尿病 CKD): **PC/IC 比值升高**，同时 ↑`HES1`（Notch 活性）并与更差的组织学纤维化评分相关；该偏移**不能**用 PC 增殖或 IC 死亡基因解释[r1]

### Mus musculus · Kidney (anatomy-guided scRNA-seq with intersectional lineage tracing)
- **RNA** (`scRNA`, 10x Chromium, anatomy-guided dissection; 2M+2F C57BL/6J, 31,265 cells): +Aqp2[r2], +Aqp3[r2]
- **Dual lineage resolution** (`Six2-tdT` × `tgHoxb7-Venus`): PC/PLC 由**两条独立胚胎谱系**产生 —— **Nephron-derived PLCs** (Cluster 2): `Aqp2+`, `Hoxd10+`, `Six2-tdT+`; **Ureteric-derived PLCs** (Cluster 1): `Aqp2+`, `Hoxd10−`, `tgHoxb7-Venus+`[r2] —— 见 [[kidney_lineage_convergence_nephron_ureteric_dual_origin]]
- **Regional subtypes**: **Medullary PCs** (Clusters 2, 5, 12, 0, 3, 4, 1): `Aqp2+`, `Aqp3+`, `Aqp4+`; **Inner medullary CD PLCs** (Clusters 13, 10): `Lamb3+`, `Plat+`; **Cortical PLCs** (Clusters 9, 6): `Kcne1+`, `Atp4a+`, express `Hox10` paralogs[r2]
- **Sex bias**: PC clusters show **pronounced sex differences**; female biological replicates diverge substantially, attributed to **estrus cycle variability** rather than technical artifacts[r2]
- **Transitional doublets excluded**: <0.5% of PC/IC transitional cells were excluded as dissociation artifacts/doublets[r2]
- **Connecting segment convergence site**: `Calb1+`, `Hsd11b2+`, `Aqp2+` (Cluster 20) serves as the physical site of **lineage convergence** between nephron and ureteric epithelia[r2]

## Distinguishing

- **vs [[kidney_intercalated_cell_atp6v1b1]]**: 严格对立门控 —— IC 为 `Atp6v1g3+ Atp6v1b1+ Adgrf5+ Jag1+`、**`-Aqp2`**；本簇 `-Atp6v1b1/-Atp6v1g3`、`+Aqp2`[r1]。Notch 侧也相反：本簇接收（`Notch2/Hes1`），IC 发送（`Jag1`）。
- **vs [[kidney_collecting_duct_transitional_cell]]（关键歧义）**: 过渡细胞是 **`Aqp2+ Atp6v1b1+` 双阳**；本簇为 `Aqp2+ Atp6v1b1-`。**双阳不得判为 PC**，须回到 cluster 8（`Syt7+ Parm1+ Sec23b+`）[r1]。反之，单凭 `Aqp2+` 也不足判定「终末 PC」—— 必须同时确认 `Atp6v1b1-`。
- **vs [[kidney_dct_slc12a3_wnk]]**: DCT 由 `Slc12a3`/`Wnk4`/`Wnk1`/`Klhl3` 定义，属**后肾间充质来源**小管；本簇 `-Slc12a3`[r1]。二者虽都承载孟德尔血压基因，但归属两套谱系、两套 marker，**不得**混用「血压细胞」这类笼统说法。
- **Aqp2 的跨物种/跨段陷阱**: `Aqp2` 亦可在连接小管（connecting tubule）段表达；本文在集合管簇内部**也**把 PC 与连接小管段分开（见 pseudotime 的端点分离）[r1]，故 `Aqp2+` 单独不构成 PC 判别，须与本簇的 `Aqp3/Hsd11b2/Nr3c2` 联合。
- **Nephron-derived vs Ureteric-derived PLCs** (`Ransick 2019`): 两者转录组高度相似（均 `Aqp2+`），但可由 `Hoxd10` 极性与谱系报告区分 —— Nephron-derived: `Hoxd10+`, `Six2-tdT+`; Ureteric-derived: `Hoxd10−`, `tgHoxb7-Venus+`[r2]。常规 scRNA-seq 无谱系报告时，`Hoxd10` 可作为替代判别轴。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., Mak, M., Knecht, A. L., Polak, L., Debnath, J., Gross, B., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7
- [r2] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, Z., Alvarado, G. F., Kim, A. D., & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. 10.1016/j.devcel.2019.10.005 | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- **cluster 标签**: 本文 cluster 6（集合管簇群 6–8 之首），原标签已收入 `aliases`。Ransick 2019 将 PC/PLC 进一步拆分为 Cluster 1（ureteric-derived）与 Cluster 2（nephron-derived），均已收入 `aliases`。
- **忠实度声明**：`core_signature` 的 8 项全部来自 [r1] 正文/Fig. 2 与 Notch 一节；`neg` 项来自本图集簇间分离。**未**外推补入文献常识型 marker。
- **为何 PC 方向的偏移是「致病」而非「代偿」**：本文的解释是 PC 对 Na/水/K 平衡**不可替代**，IC 缺失导致酸排泄受限（部分被呼吸代偿），于是慢性期表现为**代谢性酸中毒**；作者据此把 **Notch 通路**提为 CKD 的治疗靶点（本文为关联 + 增益功能实验，非长期干预实验）[r1]。
- **人类证据强度 caveat**: 91 例 CKD 活检为**横断面、高血压+糖尿病混合病因**；「PC/IC 比值↑ + HES1↑ + 纤维化更重」是关联，未证明因果方向[r1]。
- **技术 caveat**：7 只雄性小鼠的稳态图谱 [r1]；`Pax8rtTA/TRE-NICD` 为**成人小管可诱导**的增益功能模型（非生理剂量），NICD 的细胞类型转换结论应视为**充分性**证据，而非内源 Notch 活性的定量读数[r1]。
- **双重起源 caveat**: [r2] 的谱系追踪证明 PC 有 nephron 与 ureteric 双重起源，修正了 [r1] 将其归为纯输尿管芽来源的读法；但两篇的**功能性门控**（`Aqp2+ Aqp3+ Hsd11b2+ Nr3c2+`）完全一致，双重起源不影响细胞类型的分子定义，仅影响胚胎发育叙事。详见 contradictions.md #55。
- **性别偏差 caveat**: [r2] 观察到雌性 PC 簇生物学重复间显著离散，归因于动情周期变异；使用雌性样本时需注意此变异源[r2]。
