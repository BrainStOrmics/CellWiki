---
id: kidney_intercalated_cell_atp6v1b1
type: cell_identity
granularity: cell_type
title: Collecting-Duct Intercalated Cell (Atp6v1g3+ Atp6v1b1+ Adgrf5+; Jag1+ Notch-sending; A-IC vs B-IC)
aliases: [Intercalated cell, IC, A-IC, B-IC, Type A intercalated cell, Type B intercalated cell, Cluster 7 (Park 2018), Cluster 3 (Ransick 2019 nephron IC-B), Cluster 5 (Ransick 2019 nephron IC-A), Cluster 6 (Ransick 2019 medullary IC-A), Cluster 7 (Ransick 2019 ureteric IC-B), Cluster 11 (Ransick 2019 cortical ureteric IC-A)]
cl_id: CL:0002074
parent: kidney_collecting_duct_cell
confused_with: [kidney_principal_cell_aqp2, kidney_collecting_duct_transitional_cell, kidney_proximal_tubule_s1_s2_s3]
core_signature:
  rna:
    pos: [Atp6v1g3, Atp6v1b1, Adgrf5, Jag1]
    neg: [Aqp2, Aqp3, Slc12a3, Nphs2]
---

# Collecting-Duct Intercalated Cell (Atp6v1g3+ Atp6v1b1+ Adgrf5+; Jag1+ Notch-sending)

> 集合管**闰细胞**（本文 cluster 7）：质子转运的效应细胞，门控 `Atp6v1g3+ Atp6v1b1+`（V-ATPase 亚基）+ **`Adgrf5`**（本文给出的 A-IC 表面标记之转录本）[r1]。在本库的 Notch 轴里它是**信号发送方**（`Jag1`，Notch-off）；免疫荧光层面 **JAG1 蛋白仅见于 IC**[r1]。本文并把它确定为**单基因肾小管酸中毒（RTA）**的致病细胞类型[r1]。后续谱系追踪证实 IC 具有**双重胚胎起源**且 A-IC/B-IC/NonA-nonB 三型在谱系来源上存在差异，详见下方 [r2]。

## Contexts

### Mus musculus · Kidney (healthy adult, normal — whole-kidney droplet scRNA-seq)
- **RNA** (`scRNA`, 10x droplet, whole kidney; 7 male mice, 43,745 post-QC cells): +Atp6v1g3[r1], +Atp6v1b1[r1], +Adgrf5[r1]
- **Subclusters** (`A-IC vs B-IC`): cluster 7 内部再分出 A 型与 B 型闰细胞亚群[r1]；`Adgrf5` 在文中被用作 **A-IC** 一侧的标记（NICD 诱导后 ADGRF5⁺ 细胞下降）[r1]
- **Notch axis (sending)**: +Jag1（**配体侧**，Notch-off）；同图集 `Notch2`/`Hes1` 在 [[kidney_principal_cell_aqp2]] 一侧[r1] —— 见 [[notch_jag1_hes1_intercalated_to_principal_axis]]
- **Protein validation** (`immunofluorescence`): **JAG1 蛋白在收集管中仅限于 IC**（本文以 IF 正交确认，非仅 mRNA）[r1] —— 这是本页 Notch 方向性结论的蛋白层支撑
- **Function enrichment** (`pathway`, cluster 7): 富集于**质子转运**与**氧化还原（redox）**相关基因 —— 与 V-ATPase 驱动的泌酸功能一致[r1]
- **Lineage origin**: **输尿管芽来源**的集合管簇群（clusters 6–8）[r1] —— 见 [[kidney_collecting_duct_cell]]、[[park2018_mouse_kidney_scrna_atlas]]
- **Lineage tracing** (`Atp6Cre-mTmG`, adult): IC 来源细胞既给出**双阳过渡细胞**，**也**给出 **ATP6V1B1⁻ 的 PC** —— 即 IC→PC 的方向在体内成立[r1]；反向（PC→IC 样）可见于 `Aqp2Cre` 追踪（9.2% double-positive）[r1] —— 见 [[collecting_duct_ic_pc_interconversion_plasticity]]
- **Disease-gene specificity** (`Mendelian`, Fig. 2): 单基因**肾小管酸中毒（RTA）**致病基因（含 `Atp6v1b1` 等）表达**限于闰细胞**[r1]；对照：单基因蛋白尿 → [[kidney_podocyte_nphs1_nphs2]]、单基因血压 → [[kidney_dct_slc12a3_wnk]] + [[kidney_principal_cell_aqp2]]、CKD/血浆代谢物 → [[kidney_proximal_tubule_s1_s2_s3]] [r1]
- **Perturbation response** (`Pax8rtTA/TRE-NICD`, 成人小管可诱导 Notch 胞内域): **↓ATP6V1B1⁺** 与 **↓ADGRF5⁺ (A-IC)** 细胞 —— 即 IC 区室在 Notch 增益下被消耗[r1]
- **CKD models** (`folic-acid 小鼠 CKD`): 正常 **IC/PC 交替排列**格局丧失，↓ATP6V1B1⁺/ADGRF5⁺；去卷积复现 **IC→PC 偏移**，伴随**血总 CO₂ 下降**（代谢性酸中毒）[r1] —— 见 [[ckd_ic_to_pc_shift_metabolic_acidosis]]
- **Human CKD biopsies** (n=91): **PC/IC 比值升高** + ↑`HES1` + 更差纤维化评分；作者明确指出该偏移**不能**由 IC 死亡基因解释[r1]

### Mus musculus · Kidney (anatomy-guided scRNA-seq with intersectional lineage tracing)
- **RNA** (`scRNA`, 10x Chromium, anatomy-guided dissection; 2M+2F C57BL/6J, 31,265 cells): +Atp6v1g3[r2], +Atp6v1b1[r2], +Slc4a1 (A-IC)[r2], +Slc26a4 (B-IC)[r2]
- **Dual lineage resolution** (`Six2-tdT` × `tgHoxb7-Venus`): IC 由**两条独立胚胎谱系**产生，且 A/B/NonA-nonB 三型的谱系组成不同[r2] —— 见 [[kidney_lineage_convergence_nephron_ureteric_dual_origin]]:
  - **IC-A** (`Slc4a1+`): 分布于**全皮髓轴**。Cortical nephron-derived: `Hoxd10+` (Cluster 5); Cortical ureteric-derived: `Hoxd10−`; Medullary IC-A: distinct cluster (Cluster 6)[r2]
  - **IC-B** (`Slc26a4+`): **仅限皮质**。Nephron-derived: `Hoxd10+`, `tdT+`, `Rhbg+` (Cluster 3); Ureteric-derived: `Hoxd10−`, `Venus+`, Rhbg-differentiating pattern (Cluster 7)[r2] —— 见 [[kidney_ic_rhbg_differentiating_marker]]
  - **NonA-nonB ICs**: **纯后肾间充质来源** (`tdT+`)。Markers: `Slc26a4+`, `Rhbg+`。约 20% of `Slc26a4+`/`tdT+` cells are `Rhbg−`，表明 nephron progenitors 同时生成 standard IC-B 与 NonA-nonB ICs[r2]
- **Fate determinants lineage-independent**: `Jag1`（IC-B restricted）与 `Tfcp2l1`（broad IC）的功能**不依赖胚胎起源** —— 同一命运决定因子在 nephron-derived 与 ureteric-derived IC 中作用相同[r2]
- **In vivo reprogramming**: S-shape body 阶段 distal nephron precursors 物理连接至 UE 后逐步获得 UE-like 转录签名（含 `Tfcp2l1` 激活），代表一种**体内重编程**事件[r2]

## Distinguishing

- **vs [[kidney_principal_cell_aqp2]]**: 严格对立 —— PC 为 `Aqp2+ Aqp3+ Hsd11b2+ Nr3c2+ Scnn1b/g+ Notch2+ Hes1+`，**`-Atp6v1b1`**；本簇 **`-Aqp2`**、`+Jag1`[r1]。Notch 极性亦相反（本簇发送、PC 接收）。
- **vs [[kidney_collecting_duct_transitional_cell]]（关键歧义）**: 过渡细胞为 **`Aqp2+ Atp6v1b1+` 双阳**。**`Atp6v1b1` 单阳不排除过渡态**，须确认 `Aqp2-` 才可判为纯 IC[r1]。
- **vs [[kidney_proximal_tubule_s1_s2_s3]] / [[kidney_dct_slc12a3_wnk]]**: 本簇 `-Slc12a3`、`-Slc12a1`、`-Slc34a1`，且属**输尿管芽来源**集合管，与后肾间充质来源小管上皮分属两条谱系[r1]。不得因「都以转运体为标记」而混簇。
- **`Adgrf5` 的极性提醒**: 本文用 `Adgrf5` 标记 **A-IC** 侧（NICD 后 ADGRF5⁺ 下降）；不要把 `Adgrf5` 当作**泛 IC** 门控 —— 泛 IC 以 `Atp6v1g3`/`Atp6v1b1` 为准[r1]。
- **非足细胞/非小管排除**: 本簇为输尿管芽来源集合管簇群（clusters 6–8），与肾小球足细胞（`Nphs2`/`Nphs1`，见 [[kidney_podocyte_nphs1_nphs2]]）及后肾间充质来源小管（clusters 2–5）在本文谱系几何上分开，故 `-Nphs2`[r1]。
- **`Jag1` 的层次**: `Jag1` mRNA 在本簇高（Notch-sending），**JAG1 蛋白**经 IF 确认仅 IC 阳性 —— 两个层次一致，但在其他组织 `JAG1` 广泛分布，**跨器官不得沿用**「JAG1+ = IC」的读法[r1]。
- **Nephron-derived vs Ureteric-derived IC-B** (`Ransick 2019`): 两者均为 `Slc26a4+`，但 nephron-derived IC-B 为 `Rhbg+`/`Hoxd10+`/`tdT+`，ureteric-derived IC-B 显示 Rhbg-differentiating pattern/`Hoxd10−`/`Venus+`[r2]。`Rhbg` 是区分二者的关键 marker —— 见 [[kidney_ic_rhbg_differentiating_marker]]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., Mak, M., Knecht, A. L., Polak, L., Debnath, J., Gross, B., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7
- [r2] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, Z., Alvarado, G. F., Kim, A. D., & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. 10.1016/j.devcel.2019.10.005 | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- **cluster 标签**: 本文 cluster 7；A-IC/B-IC 为其**内部亚群**，未作为独立细胞类型发布 —— 本页不拆子页。Ransick 2019 将 IC 进一步按谱系与区域拆分为多个 cluster（3, 5, 6, 7, 11），均已收入 `aliases`。
- **忠实度声明**：`core_signature` 的 4 项均来自 [r1]；`neg` 项来自由本图集簇间分离与双阳定义推出的排除关系。**未**外推补入常见 IC 标记（如 `Slc4a1`/`Slc26a4`），[r1] 此批数据未在正文陈述它们。[r2] 补充了 `Slc4a1`（A-IC）与 `Slc26a4`（B-IC）的表达证据，但未纳入 `core_signature` 以保持对 [r1] 原始定义的忠实度。
- **为何 RTA 落在 IC**: 本文以「细胞类型限制性表达」定位孟德尔性状的作用细胞 —— 质子转运缺陷（RTA）表型的致病基因只在 IC 表达，与其泌酸功能一一对应[r1]。汇总见 [[monogenic_kidney_disease_celltype_specificity]]。
- **方向性证据强度**: IC→PC 的**方向**由增益功能（NICD）与 `Atp6Cre` 谱系追踪支持；但 `Aqp2Cre` 侧也观察到反向的 9.2% 双阳，故本文的表述是**可塑性/相互转换**，不是单向终末分化[r1]。
- **技术 caveat**: 7 只雄性小鼠、稳态单一时间点 [r1]；人 CKD 侧为 91 例横断面混合病因活检，相关性未定因果[r1]。
- **双重起源 caveat**: [r2] 的谱系追踪证明 IC 有 nephron 与 ureteric 双重起源，修正了 [r1] 将其归为纯输尿管芽来源的读法；NonA-nonB IC 为**纯 nephrogenic**，这一发现仅在 [r2] 的 intersectional tracing 体系中可见。两篇的**功能性门控**（`Atp6v1g3+ Atp6v1b1+`）完全一致。详见 contradictions.md #55。
- **`Slc4a1`/`Slc26a4` 新增依据**: [r2] 明确报告 A-IC 为 `Slc4a1+`、B-IC 为 `Slc26a4+`，填补了 [r1] 未陈述这两个经典 IC 亚型标记的空白；但由于 [r1] 的 `core_signature` 不含这两项，本页保持原始定义不变，新标记仅在正文中引用。
