# CellWiki Contradictions Log

## 活跃矛盾

### 55. 集合管 PC/IC 的**胚胎起源**：Park 2018「纯输尿管芽来源（clusters 6–8）」vs Ransick 2019「后肾间充质 + 输尿管芽双重起源（intersectional lineage tracing）」
- **矛盾点**: [Park 2018]（[[kidney_principal_cell_aqp2]]、[[kidney_intercalated_cell_atp6v1b1]] [r1]）将集合管簇群（clusters 6–8，含 PC、IC、transitional cell）归为**纯输尿管芽（ureteric bud）来源**，与后肾间充质来源的小管上皮（clusters 2–5）在谱系几何上分开。[Ransick 2019]（同页 [r2]）以 **intersectional lineage tracing**（`Six2-tdT` pan-nephron × `tgHoxb7-Venus` pan-ureteric）证明 PC 与 IC 均由**两条独立胚胎谱系**产生：Nephron-derived PLCs (`Aqp2+`, `Hoxd10+`, `Six2-tdT+`) vs Ureteric-derived PLCs (`Aqp2+`, `Hoxd10−`, `tgHoxb7-Venus+`)；IC-A、IC-B、NonA-nonB IC 亦各有不同的谱系组成比例。此外 NonA-nonB IC 为**纯 nephrogenic**。两篇的**功能性分子门控**（PC: `Aqp2+ Aqp3+ Hsd11b2+ Nr3c2+`; IC: `Atp6v1g3+ Atp6v1b1+`）完全一致，冲突仅限于**胚胎发育叙事层**。
- **涉及页面**: [[kidney_principal_cell_aqp2]], [[kidney_intercalated_cell_atp6v1b1]], [[kidney_collecting_duct_cell]], [[kidney_lineage_convergence_nephron_ureteric_dual_origin]]
- **来源**: [Park 2018, Science, 10.1126/science.aar2131]；[Ransick 2019, Developmental Cell, 10.1016/j.devcel.2019.10.005]
- **Evidence**: Tier 2（**方法学精度差异**：[r1] 基于无偏 scRNA-seq 聚类 + `Aqp2Cre`/`Atp6Cre` 单标记谱系追踪推断输尿管芽来源；[r2] 使用双报告 intersectional tracing（`Six2-tdT` × `tgHoxb7-Venus`）直接可视化两条谱系的贡献，分辨率更高。[r1] 的单-Cre 策略无法检测 nephron 来源的 PC/IC，因为 `Aqp2Cre`/`Atp6Cre` 在成熟 PC/IC 中表达而与胚胎起源无关；[r2] 的 `Six2-tdT` 标记的是**胚胎期 nephron progenitor**，不受成熟细胞类型 marker 限制）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-22
- **消解路径**: **以 [r2] 的双重起源为当前最佳证据，但保留 [r1] 的功能性门控与可塑性数据** —— 引用 PC/IC 胚胎起源时须写 `dual nephron + ureteric origin (Ransick 2019 intersectional tracing)`；引用 PC/IC 功能门控、Notch 轴、CKD 偏移数据时可继续引 [r1]。**禁止**把 [r1] 的「纯输尿管芽来源」当作已确立事实；**禁止**因双重起源而否定 [r1] 的 IC↔PC 可塑性结论（可塑性与胚胎起源是正交维度）。注意 [r2] 的 S-shape body 阶段 distal nephron precursors 物理连接至 UE 后获得 UE-like 签名（含 `Tfcp2l1`），代表体内重编程事件，这可能是 [r1] 将其误读为纯 UE 来源的原因。消解需：① 在 [r1] 的数据中回溯检查是否存在 `Hoxd10+`/`Six2` 残留信号被聚类归入输尿管芽簇；② 用 `Six2-tdT` × `Aqp2-Cre` 双报告在成年鼠定量 nephron-derived PC/IC 的比例；③ 检验 nephron-derived vs ureteric-derived PC/IC 在功能（水/钠转运、酸分泌）与疾病易感性上是否存在差异。

### 54. 人胚胎肢「近端间充质 `MEIS2+ WT1+`」的**阴性不可比**：`Wt1` 在鼠侧缺失是**取材剔除躯干**而非生物学差异；同一 `MEIS2` 门控在人鼠间被两套不同判别轴分割
- **矛盾点**: [Zhang 2024]（本批 [r1]，[[human_embryonic_limb_atlas_pcw5_pcw9]]）把 [[limb_mesenchyme_proximal_meis2_wt1]] 定义为 `MEIS2+ WT1+`（limb–torso junction），把 [[limb_mesenchyme_mes1_meis2_wt1_neg]] 定义为 `MEIS2+ WT1−`（紧邻其远端侧），并报告**小鼠 proximal/distal 间充质中未见 `Wt1`** —— 作者自陈原因是**取材时躯干被剔除**（junction 未被取到）。由此产生一个**不可比的阴性**：在小鼠数据中「`Wt1−`」既可能是真正的 WT1 阴性状态（Mes1 样），也可能是**取样缺口**（proximal 状态整体不在样本里）。同一篇又同时声明人–鼠「细胞组成高度保守」、差异「主要为定量/技术性」—— 两条陈述在同一判别轴上互相牵制：**若保守性成立，则人的 `WT1+` proximal 状态在小鼠应有对应物，只是未被取到**；若按「小鼠无 `Wt1`」直接读，则得到**不保守**的结论。此外 hub 六态中 5 态共用 `MEIS2` 或 `CITED1` 门控，「六态」的划分在人侧依赖 `WT1` + 空间位置，在鼠侧只能依赖 `early ProxMes`/`early DistMes` 等**不同命名与不同判据**。
- **涉及页面**: [[limb_mesenchyme_proximal_meis2_wt1]], [[limb_mesenchyme_mes1_meis2_wt1_neg]], [[limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]], [[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]], [[limb_mesenchymal_six_state_pcw5_6_temporal_hub]], [[human_embryonic_limb_atlas_pcw5_pcw9]]
- **来源**: [Zhang 2024, Nature, 10.1038/s41586-023-06806-x]
- **Evidence**: Tier 3（**取材差异被写成表达差异**：人类样本保留 limb–torso junction、鼠样本剔除躯干；两侧**均未报告 `WT1`/`Wt1` 的簇级检出率与定量值**；跨物种整合用 MultiMAP（orthologues + non-orthologues），但未报告 `WT1` 在整合空间中的对应性；hub 六态的时相占比 85%→65%→PCW8 近无 为**人类单侧**读数，鼠侧无对应占比）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-21
- **消解路径**: **`WT1+` 一律带物种与取材限定** —— 写 `WT1+ proximal mesenchyme（human PCW5–PCW8，limb–torso junction 保留）`；写小鼠侧时须写 `mouse: Wt1 未检出（躯干剔除取材所致，非阴性生物学结论）`。**禁止**把小鼠 `Wt1−` 读作「小鼠无 proximal 状态」；**禁止**把人类 `WT1+` 当作跨物种通用 proximal 门控；**禁止**用 `WT1−` 单独判 [[limb_mesenchyme_mes1_meis2_wt1_neg]]（该判别依赖 proximal 侧对照簇的存在）。同时：**禁止**以 `MEIS2` 单基因判任一近端态（覆盖 proximal/Mes1/ISL1+Mes/Mes2/Mes3）；**禁止**把 `IRX1`（过渡域 `IRX1+ IRX2+`）与 `IRX3`（近端轴 TF 组合）互换。消解需：① 报告 `WT1`/`Wt1` 在人与鼠各间充质簇的**簇级检出率与定量值**（区分"检出为 0"与"组织未取到"）；② 补取**含 limb–torso junction 的小鼠样本**（不剔除躯干）重测 `Wt1`，检验该状态是否真的保守；③ 在整合空间（MultiMAP）中报告人 proximal 簇的**最近邻鼠簇**及其 `Meis2`/`Prrx1` 读数；④ 以免疫荧光在人与鼠切片上原位定位 WT1 蛋白。

### 53. 【非矛盾·建页拒收记录】`km_global`（"Kaplan-Meier Survival Curves (Global)"）为 **null 伪实体**，无一手文献支撑，本批**拒绝建页**
- **矛盾点**: 本批 entity manifest 含一条 `wiki/features/km_global.md`（feature, CREATE, title = "Kaplan-Meier Survival Curves (Global)"）。该实体在 Gavish 2023（[[gavish2023_3ca_pan_cancer_ith_compendium]]）的一手摘要与正文抽取中**完全不存在**：3CA 是**转录组程序（MP/MPT）compendium**，其分析单元为 within-tumour NMF 程序，**不含生存分析、不含随访/结局层、不含 KM 曲线**。该条目属于**生成式 entity manifest 的空指针产物（null pseudo-entity）**，而非两篇文献之间的科学冲突。
- **涉及页面**: 未建页（`wiki/features/km_global.md` **刻意未创建**）；相关正确载体见 [[gavish2023_3ca_pan_cancer_ith_compendium]], [[meta_program_relative_state_framework_3ca]], [[eleven_hallmarks_transcriptional_ith_mp_families]], [[lineage_like_mp_malignant_differentiation_trajectory_recapitulation]], [[cell_cycle_g1s_g2m_mp1_mp2_plus_episen_antagonism]]
- **来源**: [Gavish 2023, Nature, 10.1038/s41586-023-06130-4]
- **Evidence**: Tier 4（**负面存在性证据**：抽取出的笔记中无任何 survival / Kaplan-Meier / hazard ratio / outcome 相关记录；3CA 的样本元数据为 tumour / study / cancer type / KRAS / histology 层，**无生存层**）。manifest 自注亦写明「GENERATED FROM NULL PSEUDO-ENTITY — NOT FOUND IN EXTRACTED NOTES; recommend rejection/rewriting」。
- **状态**: rejected（不建页）
- **分类**: technical
- **创建时间**: 2026-12-21
- **消解路径**: **不创建 `km_global` 页**；若后续确需落地该意图，应从 manifest 自注给出的两个候选概念中**择一重写为独立实体**：① 「glioma lineage-hallmark MPs = 36% of robust NMF 程序」（已由 [[lineage_like_mp_malignant_differentiation_trajectory_recapitulation]] 承载）；② 「EpiSen MP19 流行度 = 131 tumours / 9 tumour types」（已由 [[cell_cycle_g1s_g2m_mp1_mp2_plus_episen_antagonism]] 承载）。**禁止**把任何 3CA 的 MP 频率统计（66% programs / 54% malignant cells / 59% Louvain clusters）改写成生存获益表述；**禁止**在本库任何页面以「KM」「生存曲线」引用 Gavish 2023。若未来需要生存层证据，须改引**带临床结局元数据的独立研究**并另建页。

### 52. 同一 8–12 ss 肠管内胚层的**轴解析度**冲突

### 51. 「加入空间坐标可恢复解剖状态」的策略普适性与内皮反例：Lohoff 2022 的置换接触图对**肠管/心肌**非随机，对**内皮**不偏离随机 —— 同一篇内策略有效性自相限定
- **矛盾点**: [Lohoff 2022]（[[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]，本页 [r1]）的核心主张是「**空间坐标 + 适度靶向 panel 可把解离图谱中不可见的解剖状态拆出来**」（5 个 mesenchymal mesoderm 簇、7 个脑亚簇、gut 背—腹裂分；见 [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]）。但同一篇的**排列置换（permutation）接触图**给出方向相反的读数：**心肌细胞**（[[mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2]]）与**肠管内胚层**（[[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]]）为**空间/形态 distinct（接触模式偏离随机）**，而 **`Cdh5+` 内皮**（[[mouse_embryo_endothelial_cdh5_interspersed]]）**散在分布于胚胎全域、接触模式未偏离随机**。即：同一时相、同一 panel、同一分析流程下，「加坐标能增益多少注释」**逐细胞类型而异**；把该策略当作空间 atlas 的默认前提会在内皮上**零增益**（甚至诱发把散在误读为伪影/污染而错误剔除）。
- **涉及页面**: [[mouse_embryo_endothelial_cdh5_interspersed]], [[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]], [[mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2]], [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]], [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]
- **来源**: [Lohoff 2022, Nature Biotechnology, 10.1038/s41587-021-01006-2]
- **Evidence**: Tier 3（**单篇一手文献内部**两种统计口径未统一：① 空间坐标 + 联合聚类给出「解剖状态可拆出」的**正向结论**；② permutation contact map 给出**逐细胞类型的随机性检验**。作者未给出「接触图偏离随机」的**定量阈值/效应量**（如 number of significantly interacting pairs、z-score 或置换次数），亦未把内皮的低空间结构量化为「坐标信息熵≈0」；8–12 ss 内皮为**原始血管丛阶段**，其「散在」可能是**时相特异的发育阶段**而非内皮恒定属性；本批矢状切片**左右平面可变**且 embryo 2 有尾部倾斜，均为空间随机性检验的潜在噪声源）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-21
- **消解路径**: **两说并存、按「细胞类型层 + 统计口径」双记账** —— 凡引用「空间坐标可恢复解剖状态」时必须同时写明：该增益在 **肠管 / 中脑—后脑边界 / mesenchymal mesoderm** 上成立，在 **`Cdh5+` 内皮**上**不成立**（接触图未偏离随机）。**禁止**把「接触图偏离随机」当作质控门槛（会系统性剔除内皮）；**禁止**把内皮的散在分布读作双细胞/ambient/分割伪影（[[seqfish_sequential_fish_hydrogel_organogenesis]] 的 oligo-抗体 cadherin 分割为该读数提供形态学支撑）；**禁止**把本页内皮的「空间非连贯」与解离图谱的**解剖来源异质性**（yolk sac / allantois / embryo proper，Pijuan-Sala 2019 EC1–8）互相解释 —— 前者为**原位空间统计**、后者为**解剖分选 + 转录组**两个不同变异轴。消解需：① 报告接触图检验的**定量统计量**（置换次数、显著互作对数、效应量）而非仅「distinct/not distinct」；② 在**同胚胎**上对 `Cdh5` + `Pecam1`/`Kdr` + 分割对照多色原位，验证内皮散在不是分割丢失血管结构的假象；③ 在**更晚时相**（E9.5/E10.5，血管网已成型）重算内皮的空间非随机性，检验「散在」是否时相特异；④ 在**多张矢状面 + 横断面**上复现肠管与心肌的 non-random 读数，量化切片平面（left–right 可变）对检验效力的影响。

### 52. 同一 8–12 ss 肠管内胚层的**轴解析度**冲突：本批 seqFISH 空间态直接给出 A–P + 背–腹（背—腹裂分早于 E9.5 基准 12–24 h），而 Pijuan-Sala 2019 解离图谱的 7 个 gut 簇**只沿 A–P 排序、无背–腹轴**
- **矛盾点**: [Lohoff 2022]（[r1]，[[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]]）以 **`Foxa1` + `Cldn4`** 原位描出肠管并以**空间坐标直接**给出 A–P 轴、确认 **Hox 编码共线性**，并把两个此前同标为「lung progenitor」的簇拆为**腹侧肺/气管（`Osr1` `Shh` `Tbx3`）** 与 **背侧食管（`Chrd` `Tbx1` `Smoc2` `Sox2` `Nog`）**，差异表达 `|LFC|>0.5, FDR<0.05`，结论是背—腹命运分离**在 8–12 ss 已发生，比此前报告的 E9.5 早约 12–24 h**（见 [[gut_tube_lung_vs_esophageal_dorsoventral_fate_split_early]]）。对照侧 [r2]（[[mouse_gastrulation_early_organogenesis_pijuansala2019]]，[[gut_cluster_foregut_hepatic_lung_split]]、[[gut_cluster_hindgut_cdx2_legacy]]）**同一时相**（E8.25–E8.5）的 7 个 gut 簇只给**一维 A–P 排序**（pharyngeal `Nkx2-5` → foregut `Pyy` → Foregut 1 `Hhex Sfrp5 Ttr` / Foregut 2 `Ripply3 Irx1` → midgut `Nepn` → hindgut `Cdx2`），**未报告背—腹轴**，其 A–P 次序由 diffusion pseudotime（转录相似度）而非坐标建立。两说的直接张力：若背—腹分离在 8–12 ss 已完成，则 [r2] 把 Foregut 1/2 作为「前肠内部**唯一**的亚裂」是**解析度不足的单轴读数**；反之，[r1] 的背—腹裂分建立在 **387 基因靶向 panel + 近邻插补**（中位性能分 0.73，9 基因插补差）之上，且**大肠区域未被捕获**，故不得反推 [r2] 的簇划分有误。
- **涉及页面**: [[mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis]], [[gut_cluster_foregut_hepatic_lung_split]], [[gut_cluster_hindgut_cdx2_legacy]], [[gut_tube_lung_vs_esophageal_dorsoventral_fate_split_early]], [[mouse_gastrulation_early_organogenesis_pijuansala2019]], [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]], [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]], [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]]
- **来源**: [Lohoff 2022, Nature Biotechnology, 10.1038/s41587-021-01006-2]；[Pijuan-Sala 2019, Nature, 10.1038/s41586-019-0933-9]
- **Evidence**: Tier 3（**模态 + 轴分辨率 + 证据层三重不同**：seqFISH 原位 **387 基因面板**、每细胞 ~196 转录本 / ~93 基因（≈panel 26.6%）、N=3 胚胎矢状切片、坐标直接给轴；vs 解离 10x droplet 全转录组（中位 ~3,436 基因/细胞）、>350 胚胎、A–P 靠 DPT 排序。两侧**门控基因集不重合**（`Foxa1`/`Cldn4` vs `Pyy`/`Nepn`/`Cdx2`/`Nkx2-5`/`Hhex`/`Ripply3`），[r1] 未报告 `Pyy`/`Cdx2` 在其空间域中的定量检出率，[r2] 未报告 `Osr1`/`Chrd`/`Tbx1` 的簇级表达。时相亦非严格一致（[r1] 8–12 ss = E8.5–E8.75；[r2] 含 E8.25–E8.5 分箱））
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-21
- **消解路径**: **两说并存、按「轴分辨率 + 证据层」双记账** —— 引用肠内胚层时必须写明所用体系与轴数：`Lohoff 2022（seqFISH 原位，8–12 ss，A–P + 背–腹，387 基因面板）` 与 `Pijuan-Sala 2019（10x 解离，E8.25–E8.5，仅 A–P，DPT 排序）`。**禁止**把 `Foxa1`/`Cldn4` 当作 [r2] 簇的判别基因，也**禁止**把 `Pyy`/`Nepn`/`Cdx2` 簇名直接等同于 [r1] 的空间亚域。**禁止**用 [r1] 的空间结果否证 [r2] 的簇划分（不同 panel、不同轴、不同统计层）；**禁止**用 [r2] 的单轴 A–P 排序去否证背—腹裂分的存在（[r2] 并未检验该轴）。**禁止**把「大肠未被捕获」读作「8–12 ss 无大肠原基」（采样缺口，非阴性生物学结论）。消解需：① 在 [r2] 的 E8.25–E8.5 内胚层数据中查询 `Osr1`/`Shh`/`Tbx3` 与 `Chrd`/`Tbx1`/`Smoc2`/`Sox2` 的簇级表达与共表达矩阵，检验背—腹程序是否在解离层已可分；② 在 [r1] 的肠管域中报告 `Pyy`/`Nepn`/`Cdx2`/`Nkx2-5` 的定量检出率，检验两侧命名可否对齐；③ 在 E8.5 + E9.5 两时相做 `Shh` + `Tbx1` + `Chrd` + `Sox2` + `Foxa1` 多重原位（HCR/RNAscope），把「背—腹分离时相」推进为**时序曲线**而非单时相断言；④ 补**横断面/多矢状面**与**大肠区域**取样，检验背—腹裂分对切片平面的敏感性。

### 50. 胎盘 `CD14+ S100A9+ CD163+ CD68+ CSF1R+` 巨噬细胞（簇 **M3**）的**遗传来源**在同一篇内不一致：母体单核来源 vs 胎儿 Hofbauer 细胞（且「并入合体」的归属随之两说）
- **矛盾点**: [Vento-Tormo 2018]（本批 [r1]，[[ventotormo2018_early_maternal_fetal_interface_atlas]]）对胎盘髓系簇 **M3**（`CD14+ S100A9+ CD163+ CD68+ CSF1R+`）给出**两套互相冲突的来源叙述**：① 以**配对母/胎 SNP 拆分**为依据的**母体（maternal, monocyte-derived）**遗传学归属；② 同一篇在**绒毛 VCT 分化叙事**中把 `HBEGF` 的**来源细胞**写作 **Hofbauer 细胞**（胎盘固有巨噬细胞，经典定义上属**胎儿**来源），并报告该 CD14+/S100A9+/CD163+ 簇**被并入绒毛合体（syncytium）**。两说的物理后果不同：若为母体来源，则该簇是**侵入胎盘的母体白细胞**（需跨母–胎屏障迁移）；若为 Hofbauer（胎儿），则是**胎儿造血来源的绒毛驻留巨噬细胞**。同一簇不能同时是两者，且「并入合体」这一形态学主张在胎儿来源的 Hofbauer 叙事下才自洽（母体细胞被合体摄取在原位并未在本篇成像中报告）。
- **涉及页面**: [[ventotormo2018_early_maternal_fetal_interface_atlas]], [[placental_maternal_macrophage_m3_monocyte_derived]], [[villous_cytotrophoblast_egfr_nrp2_met]], [[syncytiotrophoblast]], [[dnk_cd39_cd73_adenosine_atp_axis]], [[evt_hlag_hla_nonclassical_immune_evasion_profile]]
- **来源**: [Vento-Tormo 2018, Nature, 10.1038/s41586-018-0698-6]
- **Evidence**: Tier 3（**单篇一手文献内部的两层口径未统一**：SNP 遗传学归属属**基因组层**、Hofbauer 命名属**组织学/文献惯例层**；作者未报告 M3 簇的**等位基因计数**、母体/胎儿细胞比例、亦未给出该簇与「Hofbauer」标签的**同一性检验**（如逐细胞 SNP 归属比例）。样本为 5 例妊娠早期胎盘 + 11 例蜕膜，**无谱系追踪**；「并入合体」为形态学观察而非遗传来源验证）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-20
- **消解路径**: **两说并存、按「遗传学层 vs 命名层」双记账** —— 引用该簇时必须写明所用层面的来源归属：`M3 (SNP-assigned maternal monocyte-derived, Vento-Tormo 2018)` 或 `Hofbauer 细胞（胎盘固有，fetal-origin, HBEGF source）`，并在同一段落标注另一侧说法的存在与冲突编号。**禁止**把 `CD14+ S100A9+ CD163+ CD68+ CSF1R+` 这组 marker **单独**当作母体来源或胎儿来源的判据（该 panel 在两类来源间**无区分力**）。**禁止**以本簇的遗传归属为 [[dnk_cd39_cd73_adenosine_atp_axis]] 中 `ADORA3` 受体端的细胞来源背书（受体端归属随该冲突悬置）。**禁止**把「并入合体」读作来源证据（形态学观察 ≠ 遗传学来源）。消解需：① 报告 M3 逐细胞的**母/胎 SNP 归属比例**与等位基因计数（是否为纯一来源或混合簇）；② 在绒毛切片上做 `CD163`/`CD68` + `S100A9` + 胎儿 Y/母体特异标记（如 `XIST`/HLA 等位）多重原位，判定来源与位置；③ 检验该簇与既往 **Hofbauer 细胞**转录组的对应性（是否存在独立于 M3 的第二个胎儿巨噬簇）；④ 以共聚焦成像定量 `HBEGF` 原位来源（Hofbauer 还是母体 M3），以确定 VCT `EGFR` 配体的真实供给者；⑤ 用**单细胞基因组/微卫星**而非 SNP 比值复核来源归属。「后部先出」的双来源证据**层口径不一致**：La Manno 2021 的**组成型统计** vs Chen 2022 的**bin50 空间簇** —— 且后者同时给出**脑区 TF 编码与 neuroblast 簇并列**的新约束
- **矛盾点**: [La Manno 2021]（[[early_neuroblast_nhlh]] [r1]）的「后部先出（posterior-first）」是**群体组成统计**：ENbl 群体整体**富集中脑/后脑签名、端脑基因低**；作者本人已在 Notes 中警告这只是群体比例读数、**不能**读成「E8 时不存在单个端脑神经母细胞」。本批 [Chen 2022]（[r2]）以 **Stereo-seq** 在 **E9.5** 给出一个**空间定位**的 `Nhlh1/2+` neuroblast-like 簇，位于**间脑/后脑**区域 —— 方向上与 [r1] 一致，但**证据层完全不同**：① [r2] 的簇是 **bin50（≈36 µm）多细胞域**，不是单细胞；② [r2] 每个时相**仅 2 张矢状切片**；③ [r2] 只测了 E9.5 一个时相点，**不是**时序序列。更棘手的是 [r2] 的**簇构成**：E9.5 脑被解析为**四个** `Pax6+/Sox2+` 神经上皮簇（端脑/间脑/中脑/后脑）**外加**这个小的 neuroblast-like 簇 —— 即 neuroblast 簇与间脑/后脑神经上皮簇**并列存在而非嵌套**，这与「神经母细胞=神经上皮下游、仍在同一区域簇内」的直觉读法（以及 bin50 域=区域级标签的定位）构成口径张力：**同一 bin50 域内神经上皮与 neuroblast 究竟是被聚类分开还是共处一域**，作者未报告。此外 [r2] 给出的 early-neuroblast TF 是 **`Sox4`/`Neurod1`/`Lhx1`**（regulon/SCENIC 层），与 [r1] 的 **`Nhlh1`/`Nhlh2`/`Ebf1-3`**（转录本层门控）**无一重合** —— 两套「neuroblast 标志」不可互替。
- **涉及页面**: [[early_neuroblast_nhlh]], [[tal_regional_telencephalon_diencephalon_midbrain_hindbrain]], [[mosta_mouse_organogenesis_stereoseq_chen2022]], [[stereoseq_binning_resolution_sensitivity_tradeoff]], [[cortical_excitatory_pseudolineage]], [[neuroepithelial_early_embryo]]
- **来源**: [La Manno 2021, Nature, 10.1038/s41586-021-03775-x]；[Chen 2022, Cell, 10.1016/j.cell.2022.04.003]
- **Evidence**: Tier 3（两篇一手文献的**模态/粒度/时相覆盖**均不同：10x Chromium v1 scRNA-seq（E7–E18，单细胞）vs Stereo-seq bin50 空间域（E9.5，2 矢状切片，多细胞）；且两侧**标志基因集不重合**（`Nhlh1/2 Ebf1-3` vs `Sox4/Neurod1/Lhx1`），[r2] 未报告 `Nhlh1/2` 在该簇的定量检出率、亦未报告 bin50 内 `Pax6/Sox2` 与 `Nhlh1` 的共现比例）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-19
- **消解路径**: **两说并存、按「证据层 + 粒度」双记账** —— 引用「后部先出」时必须写全来源层：`La Manno 2021（scRNA 单细胞，群体组成统计）` 与 `Chen 2022（Stereo-seq bin50 ≈36 µm 多细胞域，E9.5 单时相，2 矢状切片）`。**禁止**把 [r2] 的空间簇读成「已证明 E9.5 端脑无神经母细胞」；**禁止**把 bin50 簇大小当作神经母细胞绝对计数（见 [[stereoseq_binning_resolution_sensitivity_tradeoff]]）。**禁止**把 `Sox4/Neurod1/Lhx1` 与 `Nhlh1/2/Ebf1-3` 互为充要条件或互相替代；**禁止**因 `Sox4+`/`Neurod1+` 就判为已定型神经元或特定神经递质身份（bin50 分辨率 + regulon 层证据）。**禁止**用单时相（E9.5）的空间结果否证 [r1] 在 E8–E10 的跨时相统计。消解需：① 在 [r1] 的 scRNA 数据中查询 `Sox4`/`Neurod1`/`Lhx1` 在 ENbl 簇的检出率与表达量，检验两套标志是否共表达；② 在 [r2] 的 bin50 数据中报告 `Nhlh1`/`Nhlh2`/`Ebf1-3` 在该簇的定量值与检出率，并给出 bin20（≈14 µm）重聚类后该簇是否仍与间脑/后脑神经上皮簇分离；③ 在同一 E9.5 切片上做 `Nhlh1` + `Pax6`/`Sox2` + `Sox4` 多重原位（HCR/RNAscope），判定神经上皮与 neuroblast 是否空间嵌套；④ 在 E8.5/E10.5（含未取样时相）复测，把「后部先出」从单时相推进为时序曲线。

### 43. CS7 内胚层 DE2 的「身份 vs 取材区域」解耦：anterior definitive endoderm 却**多数取自 caudal disk**；且同批细胞在无区域元数据时无法与 DE1 分离
- **矛盾点**: [Tyser 2021]（本批 [r1]）把 CS7 内胚层的**四分区**（Hypoblast · YSE · DE1 · DE2）建立在**解剖取材区域元数据**（yolk sac 190 / rostral disk 340 / caudal disk 665）之上，并同时报告：**DE1 与 DE2 均主要来自 caudal 区域**，而 **DE2 的转录身份是 `anterior`**（`+CER1 +HHEX +OTX2 +SHISA2`）。即同一簇携带 `anterior` 语义却是四分区中 caudal-enriched 来源之一 —— 「表达谱的 anterior」与「取材位置的 anterior」**指向相反**。更为棘手：DE1 vs DE2 的判别轴之一是 **cell-cycle phase 分布（DE1 更增殖）**，而两者的**区域来源重叠**；若丢弃区域元数据，仅凭转录本无法稳定复现该分区。
- **涉及页面**: [[cs7_endoderm_de2_anterior_hhex_otx2_cer1]], [[cs7_endoderm_de1_proliferative_caudal]], [[cs7_yolk_sac_endoderm_gjb1]], [[cs7_hypoblast_endoderm]], [[tyser2021_cs7_human_gastrula_smartseq2]]
- **来源**: [Tyser 2021, Nature, 10.1038/s41586-021-04158-y]
- **Evidence**: Tier 3（单篇一手文献内部的**两层口径未统一**：簇级表达谱给身份、解剖离体元数据给区域；作者未给出「去区域后 DE1/DE2 是否仍可分」的定量报告，也未报告区域标签的**逐细胞**可信度（微解剖边界的串污未量化）；n=1 胚胎）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-18
- **消解路径**: **两个变量并列记账、禁止互相替代** —— 凡引用 DE2 一律写 `CS7 DE2 (anterior transcriptional identity / mostly caudal-disk derived)` 并显式声明其对**区域元数据**的依赖；**禁止**把区域标签读成细胞身份（caudal-derived ≠ posterior identity），也**禁止**只引转录组而丢弃区域元数据。**禁止**用 cell-cycle 差异单独做 DE1/DE2 门控（cell-cycle phase 是状态变量、非谱系变量，且 DE1 的「更增殖」是簇级比例陈述而非逐细胞判别）。同时须写明**肠内胚层 marker 在 CS7 仅弱表达**（gut program 未成熟），以成熟肠上皮 marker 作门控会系统性漏检 DE2。消解需：① 从原数据中**去掉区域协变量**后重算 DE1/DE2 的聚类可分性（是否仍有 `CER1/HHEX/OTX2/SHISA2` 的分离）；② 报告 caudally-derived DE2 与 rostrally-derived（若有）细胞的转录差异；③ 在同一胚胎上做 `CER1`/`HHEX`/`SHISA2` 原位（HCR/RNAscope）定量，把「anterior 身份」落到**空间坐标**而非离体区域标签；④ 第二例 CS7 胚胎复现（n=1 限制）。

### 44. 同一 CS7 胚胎上，「人类造血分期提前」与「人-鼠形态几何不可比」两说并存 —— 分期偏移的归因未定
- **矛盾点**: [Tyser 2021]（本批 [r1]）在跨物种伪时序对齐中给出**最强跨物种主张**：人类 epiblast ≈ 鼠 **E7.0**、人类 PS ≈ 鼠 **E7.5**，但**全部人类造血簇（HEP 四亚群 + erythroblasts）映射到鼠 E8.5** —— 即人类造血相对**分期匹配**的鼠（E6.75–7.5）是**提前的**（异时性 heterochrony）。但**同一篇**同时给出强烈的方法学对冲：本数据为 **n=1 单个胚胎**，且**人类胚胎为盘状（disc）**、**鼠为卵柱（egg cylinder）**，作者明确要求「分歧必须与形态效应分离」。两条陈述在同一篇内张力明显：若形态几何本身即是造成时序差异的原因，则「异时性」可能只是**几何**的读数而非发育时钟的差异。
- **涉及页面**: [[human_hematopoiesis_heterochrony_stage_offset_vs_mouse]], [[cs7_hematoendothelial_progenitor_hep]], [[cs7_erythroblast_embryonic_globin]], [[cs7_epiblast_primed_pluripotent]], [[tyser2021_cs7_human_gastrula_smartseq2]]
- **来源**: [Tyser 2021, Nature, 10.1038/s41586-021-04158-y]
- **Evidence**: Tier 3（**单篇一手文献内部**：伪时序跨物种对齐是**转录组相似度**证据，非谱系追踪或时间戳证据；且 n=1；作者未给出**非人灵长类/兔/鸡**的对照数据以分离形态效应，仅在文中把该对照列为必要的下一步）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-18
- **消解路径**: **两说并存、以「分期轴 + 几何轴」双记账** —— 引用分期偏移时须写全：`人类 CS7 造血簇 ↔ 鼠 E8.5（跨物种伪时序对齐，Tyser 2021, n=1）`，并**同句**附上形态对冲（人类盘状 vs 鼠卵柱）。**禁止**把该偏移写作「人类造血发育更快」的确定结论；**禁止**用伪时序连续性去否证鼠侧 E6.75–7.5 缺乏造血的观察（伪时序 = 转录相似度，不具方向性）。同时注意**分期偏移结论的下游后果**：若成立，则以分期匹配作人-鼠对照的任何造血研究都需改按**发育时钟**而非按形态分期对齐。消解需：① 在**非人灵长类（食蟹猴 ~16 dpf）与兔/鸡**的分期匹配数据上重算同一伪时序对齐，检验分期偏移是否跨物种保守（即可否用几何差异解释）；② 第二例 CS7 胚胎复现；③ 以**谱系条形码或内源时间戳**（而非转录相似度）给出方向性证据；④ 报告对齐所用 DE 基因集对结论的敏感性。

### 45. CS7 「中胚层 → 体节/侧板」是不可解读的：Nascent/Emergent/Advanced 三态共享 paraxial 与 lateral-plate marker，而本库下游页面按「中胚层亚型」引用的风险
- **矛盾点**: [Tyser 2021]（本批 [r1]）**显式拒绝**把 Nascent / Emergent / Advanced mesoderm 解读为已定型亚型：作者报告 **paraxial 与 lateral-plate marker 在这些态之间重叠**，故五态（含 extraembryonic 与 axial）应读作沿 **DC1（分化年龄）** 排布的**过渡态连续谱**。这与「CS7 已具备 paraxial / lateral-plate / axial 中胚层分区」这一**由 marker 名直觉推出的读法**直接冲突；且与本库中把中胚层按 `neuromesodermal_progenitor` 下游谱系检索的使用方式存在张力（DC1 上 `axial mesoderm` **最接近 epiblast = 最晚出现**，与「越接近祖先越早」的直觉相反）。
- **涉及页面**: [[cs7_nascent_emergent_advanced_mesoderm_continuum]], [[cs7_primitive_streak_tbxt_snai1]], [[human_mouse_gastrulation_emt_divergence_snai2_tdgf1_fgf8_fgf2_msgn1]]
- **来源**: [Tyser 2021, Nature, 10.1038/s41586-021-04158-y]
- **Evidence**: Tier 4（单篇一手文献内的**自我限定**：作者只作定性声明「不是已定型亚型」，未给出 paraxial/lateral-plate marker 在各态间的**重叠定量**（如共表达比例或 AUC），亦未做谱系追踪；n=1 胚胎）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-18
- **消解路径**: **本库一律按 `cell_state`（连续谱位置）记账，不得按 `cell_type` 建页** —— 引用时必须写 `CS7 (Nascent/Emergent/Advanced) mesoderm，Tyser 2021 体系`，并注明**五态非离散命运**。**禁止**把 `Nascent`/`Emergent`/`Advanced` 与 `paraxial mesoderm` / `lateral plate mesoderm` 作同义替换；**禁止**用 `Tbxt`/`T` 或其他后部中胚层 marker 单基因判定任一态；**禁止**按「最接近 epiblast = 最早」排序（DC1 上 axial mesoderm 为**最晚**出现）。消解需：① 报告 paraxial（`Pax3`/`Meox1`/`Tcf15`）与 lateral-plate（`Foxf1`/`Hand1`/`Gata6`）marker 在五态中的**共表达矩阵**；② 在 CS7 上做 `TBXT` + `SOX2` + `PAX3` + `FOXF1` 多重 smFISH，检验是否存在**空间上已分离**的中胚层亚域；③ 第二例 CS7 胚胎 + NHP 分期匹配数据复现 DC1 排序。

### 46. `Gjb1` 作为 YSE 门控的**物种与实验层错配**：鼠 E7.0 HCR（n=4）验证 vs 人类侧仅 Smart-seq2 簇级表达
- **矛盾点**: [Tyser 2021]（本批 [r1]）把 `GJB1` 用作 **CS7 卵黄囊内胚层（YSE）** 的判别标记，但该标记的**原位验证来自鼠 E7.0 的 HCR（n=4）**：即「`Gjb1` 在卵黄囊内胚层表达」是**小鼠原位层**的结论，而人类侧的支持是**簇级转录本表达**（Smart-seq2），**未做人类同源原位验证**。同时 CS7 内胚层四分区（Hypoblast · YSE · DE1 · DE2）的判别还部分依赖 **`APOA2`/`TTR` 的异构体层差异** —— 该判别轴**只在全长 Smart-seq2 存在**，10x 3'/5' droplet 数据无法复现，故本门控跨平台不可搬运。
- **涉及页面**: [[cs7_yolk_sac_endoderm_gjb1]], [[cs7_hypoblast_endoderm]], [[cs7_endoderm_de1_proliferative_caudal]], [[cs7_endoderm_de2_anterior_hhex_otx2_cer1]], [[tyser2021_cs7_human_gastrula_smartseq2]]
- **来源**: [Tyser 2021, Nature, 10.1038/s41586-021-04158-y]
- **Evidence**: Tier 3（**跨物种 + 跨模态**的口径错配：鼠 HCR n=4 原位 vs 人类簇级转录本；且异构体判别依赖全长建库，droplet 平台不可复现；yolk sac 区域 190/1,195 细胞，区域≠细胞类型）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-18
- **消解路径**: **`GJB1+` 一律带物种与层限定** —— 引用时写 `GJB1 (YSE; mouse E7.0 HCR n=4, extrapolated to human CS7 at Smart-seq2 cluster level)`。**禁止**把 `GJB1+` 当作人类 YSE 的已验证原位门控；**禁止**用 `APOA2`/`TTR` 异构体差异在 droplet 数据上复现该分区（droplet 只有总表达量，无异构体分辨）；**禁止**把 yolk sac **取材区域**（190 cells）等同于 YSE 细胞类型（该区域还含 [[cs7_erythroblast_embryonic_globin]] 等）。消解需：① 在人类 CS7 切片上做 `GJB1` + `EPCAM` + `CER1` 多重原位（HCR/RNAscope），直接验证人类 YSE 的 `GJB1` 极性；② 报告 `GJB1` 在鼠与人的**同源基因**（`Gjb1`/`GJB1`）编码区保守性与时空表达对照；③ 用长读长（如全长 snRNA）在**第二例**样本上复现 `APOA2`/`TTR` 异构体判别轴；④ 给出队列内 `GJB1` 检出率（而非仅簇级别阳/阴）。

### 47. 「人造血已提前」与「珠蛋白+ 跨五群检出」并存 —— 珠蛋白不可作为红系身份门控
- **矛盾点**: [Tyser 2021]（本批 [r1]）既把 **embryonic globin+** 作为 [[cs7_erythroblast_embryonic_globin]]（卵黄囊**原始红细胞**簇）的判别特征，又报告**珠蛋白表达被在 Ery / MP / Endo / MEP / EMP 五群中追踪到**（即 HEP 的四个亚群与 erythroblast 中均可见珠蛋白）。若 `globin+` 是红细胞身份门控，则 HEP 的四个亚群会被一并误纳；反之若以 `globin−` 排除红系，则部分 erythroblast 会被漏检。同时，作者用 **Y-gene+/XIST−** 佐证「胚胎而非母体来源」，但该判据在**男性 XY 胚胎**上不可外推到女性/嵌合标本。
- **涉及页面**: [[cs7_erythroblast_embryonic_globin]], [[cs7_hematoendothelial_progenitor_hep]], [[human_hematopoiesis_heterochrony_stage_offset_vs_mouse]]
- **来源**: [Tyser 2021, Nature, 10.1038/s41586-021-04158-y]
- **Evidence**: Tier 4（单篇一手文献内的**门控语义滑动**：珠蛋白被同时用作红系簇判别特征与跨群追踪指标；作者未给出珠蛋白在五群间的**定量梯度**（计数/检出率），也未报告 `XIST` 在女性标本上的适用性；n=1 男性胚胎）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-18
- **消解路径**: **`globin+` 不作红系身份的唯一门控** —— 判 [[cs7_erythroblast_embryonic_globin]] 须复合「**胚胎型**（而非胎儿型）globin + 终末红系形态 + `XIST−`」，并与 HEP 四亚群的**上游祖细胞程序**（Endo/MEP/Myeloid/EMP 各自异构体签名 + diffusion 亚群归属）区分。**禁止**用 `globin+` 把 HEP 亚群读成红细胞；**禁止**用 `globin−` 排除红系。**禁止**把 `Y-gene+/XIST−` 读作「确认胎儿来源」——它是**基因组完整性控制**（排除母体污染）的副产物，且仅在本**男性 XY 胚胎**上可用。消解需：① 报告珠蛋白基因在 Ery/MP/Endo/MEP/EMP 五群中的**定量梯度**与检出率；② 以 `HBG1/HBG2`（胚胎型）vs `HBB`/胎儿型组合区分时相，并给出各群比例；③ 在女性或嵌合标本上验证 `XIST` 判据的可移植性；④ 以蛋白层（CD235a/γ-globin IF）确认 erythroblast 与 HEP 亚群的原位分布。

### 48. CS7 「已启动神经规范」的**硬边界**与人-鼠胚胎分期对照：SOX3/PAX6/TUBB3 无共表达细胞 vs 鼠 E7.5–E8.0 已见神经板
- **矛盾点**: [Tyser 2021]（本批 [r1]）报告 CS7 的**关键阴性结果**：`SOX1`、`SOX3`、`PAX6`、`TUBB3`、`OLIG2`、`NEUROD1` 均**不可检出或极低**，且**不存在 `SOX3/PAX6/TUBB3` 组合阳性细胞** → **CS7 时相神经规范尚未开始**。这与该篇自身的跨物种分期对齐（人类**整个 CS7 的 PS/内胚层已对应鼠 E7.5–E8.5**，见矛盾 #44）构成张力：若按分期对齐，鼠在 E7.5–E8.0 已进入神经板/神经褶阶段，而人类 CS7 尚无任何神经规范标志 —— 即**人类神经启动时相相对分期匹配鼠是延迟的**，与「人造血提前」（#44）方向**相反**。
- **涉及页面**: [[cs7_ectoderm_amniotic_vtcn1_gabrp]], [[cs7_non_neural_ectoderm_embryonic]], [[human_hematopoiesis_heterochrony_stage_offset_vs_mouse]], [[human_mouse_gastrulation_emt_divergence_snai2_tdgf1_fgf8_fgf2_msgn1]], [[tyser2021_cs7_human_gastrula_smartseq2]]
- **来源**: [Tyser 2021, Nature, 10.1038/s41586-021-04158-y]
- **Evidence**: Tier 4（**阴性结论**的方法学限制：`SOX1/SOX3/PAX6/TUBB3/OLIG2/NEUROD1` 的「不可检出」受 **Smart-seq2 检测灵敏度**与**外胚层取样区域**（rostral/caudal disk，非完整神经板）限制；作者未给出这些基因的检出率定量，也未在切片上做原位对照；n=1 胚胎）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-18
- **消解路径**: **阴性结果须按其方法学限定引用** —— 凡引用「CS7 尚未启动神经规范」必须同时写明：`转录本层不可检出（Smart-seq2），且不存在 SOX3/PAX6/TUBB3 组合阳性细胞`，并注明**取样区域为 disk（非完整神经板）**。**禁止**把该阴性结论写成「人类 E7–E8 无神经规范」（时相等价尚未建立）；**禁止**用 `SOX3`/`PAX6` 单基因低表达作阳性依据（如把 `SOX3-lo` 细胞归为神经板）。同时须与 #44 的**双方向异时性**（造血提前 / 神经延迟）并列记账，不得只引一侧。消解需：① 报告上述六个基因在本数据中的**检出率与最高计数**（而非仅「不可检出」定性）；② 在 CS7 切片上做 `SOX2` + `SOX3` + `PAX6` + `OTX2` 多重 smFISH 原位对照；③ 在 NHP/兔分期匹配数据上定量神经板启动的时相，检验「神经延迟」是否跨物种保守；④ 第二例 CS7 胚胎复现。

### 40. 小鼠骨髓 \"osteo-primed 基质细胞\" 的分子门控互不相交：Baccin 2020「Osteo-CAR = `Cxcl12+ Alpl+ Sp7-hi Lepr-lo`，`Bglap−`」vs Tikhonova 2019「osteo-primed LepR⁺ = `P3 Wif1-hi` / `P4 Spp1-hi Ibsp-hi`，`CD200/CD63` trabecular 定位」
- **矛盾点**: 两篇都用「骨髓间充质中的成骨倾向臂」这一生物学语义，但给出**互不重叠的判别基因集**。[Baccin 2020]（本库 [r1]）把 [[osteo_car_cell_arteriolar_cxcl12_alpl]] 定义为 `Cxcl12+ Alpl+ Sp7-hi Lepr-lo`（`Alpl` 极性与 Adipo-CAR 对立），并把 [[ng2_msc_bone_marrow_pseudotime_apex]] 定为伪时序 apex；[Tikhonova 2019]（[r2]）在 `Lepr-Cre` 谱系分选数据中把同一语义的细胞读作 `Lepr+` 连续谱的**成骨极 P3（`Wif1`-high）/ P4（`Spp1`-high `Ibsp`-high）**，其 adipogenic 端 P1/P2 = `Mgp`-high / `Lpl`-high、`Vcam1`-high、`Cd63`-low。两侧还用了**不同的表面 panel**（Baccin: `CD200-hi CD61-hi`；Tikhonova: `CD200/CD63`，且 CD63 在 adipogenic 端为 low）与**不同的标签策略**（无偏全股骨捕获 vs Cre-tdTomato FACS 富集），且 [r2] 侧根本没有用 `Alpl`/`Sp7` 作判别轴。若以 `Alpl+` 为唯一门控，Tikhonova 的 P3/P4 无从检出；若以 `Wif1`/`Spp1`/`Ibsp` 为唯一门控，Baccin 的 Osteo-CAR 无从检出。
- **涉及页面**: [[osteo_car_cell_arteriolar_cxcl12_alpl]], [[adipo_car_cell_perisinusoidal_cxcl12]], [[ng2_msc_bone_marrow_pseudotime_apex]], [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]], [[bone_marrow_niche_four_compartment_spatial_map]]
- **来源**: [Baccin 2020, Nature Cell Biology, 10.1038/s41556-019-0439-6]；[Tikhonova 2019, Nature, 10.1038/s41586-019-1104-8]
- **Evidence**: Tier 3（两篇一手文献的**取材/标签/平台/判别轴**均不同：全股骨无偏 10x（中位 1,999 基因/细胞）+ LCM-seq 去卷积 vs `VEcad-Cre`/`Lepr-Cre`/`Col2.3-Cre`×Rosa26-LSL-tdTomato 谱系分选 + Seurat CCA；且两侧**均未做跨数据集的状态级对齐或共嵌入**，[r2] 亦未报告 `Alpl`/`Sp7` 的簇级表达）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-18
- **消解路径**: **两说并存、以「体系限定名 + 判别轴」双记账** —— Baccin 侧写 `Osteo-CAR (Baccin 2020)`: `Cxcl12+ Alpl+ Sp7-hi Lepr-lo`、`CD200hi CD61hi`、arteriolar + non-vascular 双生态位；Tikhonova 侧写 `P3 (Wif1-hi) / P4 (Spp1-hi Ibsp-hi)`（`Lepr+` 连续谱成骨极、`CD200/CD63` trabecular 定位）。本库把二者**视为同一生物学实体的跨图谱对应（inference）**，但**禁止**把 `Alpl+` 与 `Wif1-hi/Spp1-hi/Ibsp-hi` 互为充要条件、**禁止**把 `CD61` 与 `CD63` 面板互替、**禁止**用单侧数据否证另一侧。注意 [r1] 自陈 `Alpl` 在 endosteum 泛阳性（见矛盾 #34），而 [r2] 的成骨极恰位于 **trabecular** 面 —— 两篇的歧义区重叠。消解需：① 取两套数据做 scVI 共嵌入，检验 `Alpl+Sp7-hi` 与 `Wif1-hi/Spp1-hi` 是否落在同一簇；② 同一股骨切片上做 `Alpl`/`Wif1`/`Spp1`/`Ibsp`/`Cxcl12` 多重 smFISH 定量共表达；③ 报告 `Alpl`、`Wif1`、`Spp1` 在彼此数据中的检出率；④ 统一表面 panel（`CD200`/`CD61`/`CD63`）在蛋白层的共染定量。

### 41. 「骨基质基因」`Spp1`/`Ibsp` 在 Tikhonova 2019 中标记**血管周 osteo-primed LepR⁺ 细胞（P4）**，而非 `Col2.3+` 成骨谱系（O1/O2/O3 反而以 `Col16a1`/`Fbn1`/`Igf1`/`Bglap` 定义）
- **矛盾点**: 同一篇文献（Tikhonova 2019）内部，经典骨基质基因的归属与「成骨」语义冲突：**`Spp1`（osteopontin）与 `Ibsp`（bone sialoprotein）**——常识上的成骨细胞/骨基质标志——被用来定义 **`Lepr+` 血管周（perivascular MSPC）亚态 P4**（[[osteo_car_cell_arteriolar_cxcl12_alpl]] 侧），而真正由 `Col2.3-Cre` 标记的成骨谱系三态（[[osteolineage_bone_marrow_three_state_o1_o2_o3]]）的判别基因是 **O1 `Col16a1`/`Tnn`/`Mmp14`、O2 `Fbn1`/`Igf1`/`Cd9`（+`Col10a1`）、O3 `Bglap`/`Car3`/最高 `Col1a1`**，**并不以 `Spp1`/`Ibsp` 为门控**。反向而言，O3 的成熟矿化输出（`Bglap`、最高 `Col1a1`）与 P4 的 `Spp1`/`Ibsp` 分属两个不同谱系标签（`Lepr-Cre` vs `Col2.3-Cre`）。任何单以 `Spp1+`/`Ibsp+` 判「成骨细胞」的注释都会把 P4 误纳进成骨谱系；反之以 `Bglap−` 排除 P4 亦不成立。
- **涉及页面**: [[osteolineage_bone_marrow_three_state_o1_o2_o3]], [[osteo_car_cell_arteriolar_cxcl12_alpl]], [[adipo_car_cell_perisinusoidal_cxcl12]], [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]]
- **来源**: [Tikhonova 2019, Nature, 10.1038/s41586-019-1104-8]
- **Evidence**: Tier 3（单篇一手文献内部：*Lepr-Cre* 与 *Col2.3-Cre* 是**两个独立的谱系分选门**，两群的簇定义来自各自的 Cre 富集数据，作者未报告两群在同一坐标系下的共嵌入，也未报告 `Spp1`/`Ibsp` 在 Col2.3⁺ 簇中的表达量）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-18
- **消解路径**: **`Spp1`/`Ibsp` 必须带谱系限定使用** —— 写 `P4 (Lepr-Cre, Spp1-hi Ibsp-hi)`，不得写作「成骨细胞」；写 `O3 (Col2.3-Cre, Bglap-hi Car3-hi Col1a1-hi)` 为成熟成骨细胞。**禁止**把 `Bglap` 当作 P3/P4 的排除门控（[r2] 并未以 `Bglap−` 定义 P4），也**禁止**把 `Spp1+` 当作 osteolineage 门控。同时注意 `Col2.3-Cre` 本身有泄漏：`tdTomato+` 分选还得到血管（C4）、胶质（C5）、基质样（C6）簇，故 `Cre+` 亦非成骨保证。消解需：① 在 Col2.3-Cre 数据中查询 `Spp1`/`Ibsp` 的簇级表达（O1/O2/O3 是否真为阴性）；② 同一骨髓切片做 `Spp1` + `Bglap` + `Lepr`（或 tdTomato 谱系）多重 smFISH，判定 P4 与 O3 是否在空间上为同一骨面层；③ 检测 `Col2.3-Cre` tdTomato⁺ 的 C4/C5/C6 是否来自 Perilipin/血管周泄漏（谱系保真度定量）。

### 42. 骨髓中 `Igf1` 的「主要来源」归属：Tikhonova 2019「`Col2.3+` 骨谱系 O2 态」vs 骨髓间充质/血管周区室亦被报告为生长因子来源（`Bmp4`、`Cxcl12`/`Kitl`/`Il7`/`Il15`/`Il34`/`Csf1`）
- **矛盾点**: [Tikhonova 2019]（[r1]）把 **`Igf1` 的主要来源**归于 `Col2.3-Cre` 骨谱系中的 **O2 态（`Fbn1-hi Igf1-hi`）**，同时把 `Bmp4`/`Cxcl12`/`Kitl`/`Il7`/`Il15`/`Il34`/`Csf1`/`Ccl19`/`Ccl2` 归于**血管周（`Lepr+`）区室**、把 `Ang`/`Dll4`/`Dll1`/`Sele` 归于**内皮区室**。语义上构成「生长因子来源按区室分工」的图景：`Igf1` 属骨谱系，`Bmp4` 属血管周。但既有页面 [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]] 一侧（Baccin 2020, 矛盾 #35 关联）把成骨细胞感知的 **`Bmp`/`PTHrP`/`FGF` 信号归于 endosteal 成纤维细胞**（[[osteoblast_sensed_signals_from_endosteal_fibroblasts]]），即**同一批旁分泌信号在两篇中的产生者归属不同区室**（成纤维细胞 vs 血管周 `Lepr+` vs 骨谱系）。两条说法各自都是「转录本层 + 分选后 scRNA」的结论，未做同一坐标系下的配体–受体定量。
- **涉及页面**: [[osteolineage_bone_marrow_three_state_o1_o2_o3]], [[osteoblast_sensed_signals_from_endosteal_fibroblasts]], [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]], [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]], [[bone_marrow_5fu_stress_niche_response_program]]
- **来源**: [Tikhonova 2019, Nature, 10.1038/s41586-019-1104-8]；[Baccin 2020, Nature Cell Biology, 10.1038/s41556-019-0439-6]
- **Evidence**: Tier 3（两篇一手文献的**标签策略/区室定义**不同：Cre-tdTomato FACS 分选 + 簇级表达 vs 无偏捕获 + LCM-seq 去卷积；且两侧均**未**在蛋白层定量 `Igf1`/`Bmp4`，也未做同一区室的配体–受体打分）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-18
- **消解路径**: **两说并存、按「配体 + 区室 + 层」分账** —— `Igf1` 主来源写 `Col2.3-Cre O2 (Fbn1-hi Igf1-hi)`（Tikhonova，scRNA 簇级）；`Bmp4` 写「血管周 `Lepr+` 区室（Tikhonova）」并**并列**「endosteal 成纤维细胞来源的 `Bmp`/`PTHrP`/`FGF` 信号（Baccin）」——**禁止**把其中一侧写成另一侧的同义复述。凡引用「主要来源」须标出声明的层（scRNA 簇级表达 vs IF 蛋白 vs LCM 去卷积）。消解需：① 在同一骨髓标本上做 `Igf1`/`Bmp4` 的蛋白层定量并配谱系标记（`Col2.3`-tdTomato、`Lepr`-tdTomato、`Pdpn`）；② 以统一配体–受体打分在同一坐标系重算两篇数据的 signal output；③ 明确 5-FU 后 `Bmp4` 上调（血管周）与 `Igf1` 变化是否解耦。

### 34. 小鼠骨髓 CAR 区室的 `Alpl` 极性：Baccin 2020「Adipo-CAR = Alpl− / Osteo-CAR = Alpl+」但**同一篇内自陈 endosteum 的 `Alpl` 泛阳性、导致该处 CAR-score 无法归一化**
- **矛盾点**: [Baccin 2020]（本批 [r1]）用 `Alpl` 作为区分两个 CAR 臂的**主判别轴**：[[adipo_car_cell_perisinusoidal_cxcl12]] = `Cxcl12+ Alpl− Lepr-hi`，[[osteo_car_cell_arteriolar_cxcl12_alpl]] = `Cxcl12+ Alpl+ Sp7-hi Lepr-lo`。但同一篇的 caveat 明确写：**`Alpl` 在 endosteum 全域普遍阳性**，正是这一条使 **CAR-score 在 endosteal 取材中无法归一化**。也就是说，在 endosteal/sub-endosteal 解剖区，`Alpl+` 既不能证明 Osteo-CAR，也不能排除 Osteo-CAR 之外的 endosteal 基质（含 [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]] 与成骨谱系）。该判别轴**只在非 endosteal 取材中有效**。
- **涉及页面**: [[adipo_car_cell_perisinusoidal_cxcl12]], [[osteo_car_cell_arteriolar_cxcl12_alpl]], [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]], [[bone_marrow_niche_four_compartment_spatial_map]]
- **来源**: [Baccin 2020, Nature Cell Biology, 10.1038/s41556-019-0439-6]
- **Evidence**: Tier 3（单篇一手文献内部：`Alpl` 是 scRNA-seq 层面的 CAR 臂判别基因，而「endosteum `Alpl` 泛阳性」来自 LCM-seq/免疫荧光层面的空间观察；两层口径未做统一，且作者未给出 endosteal 区的替代判别基因）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **按解剖区加限定使用 `Alpl`** —— 非 endosteal 取材（中心髓腔/动脉周边/窦周边）可用 `Alpl` 极性分 CAR 臂；**endosteal / sub-endosteal 取材禁止**单凭 `Alpl+` 判 Osteo-CAR，须改用以 `Cspg4(Ng2)/Nes`（MSC）、`Pdpn/Pdgfra`（成纤维细胞）、`Bglap/Col1a1-hi`（成骨细胞）构成的二级 panel。同时须写明 `CD200-hi CD61-hi` 表面 bin **与 Ng2+ MSC 共用**，亦非 Osteo-CAR 专属。消解需：① 在 endosteal LCM-seq 与 scRNA-seq 上做 `Alpl` 的**蛋白层定量**（区分转录本泛阳性与蛋白层梯度）；② 找 endosteal 区内 Osteo-CAR 的替代标记（如 `Sp7` 与 `Cxcl12` 的联合门控 + 位置）；③ 报告 endosteal 区 CAR 与非 CAR 基质的分离度。

### 35. 小鼠骨髓 `Pdpn+ Pdgfra+` 成纤维细胞**同一 marker 对归属两个解剖互斥的生态位**（endosteal vs arteriolar）——Baccin 2020 单篇内部即无 marker 可判别
- **矛盾点**: [Baccin 2020] 把 `Pdpn+ Pdgfra+` 成纤维细胞拆成两个解剖位置**互斥**的群：[[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]]（endosteal 生态位、骨面侧、位于成骨细胞深面、`Col1a1-low`，且**被明确排除出 arteriolar 生态位**）与 [[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]]（arteriolar 生态位、包绕 `Sca1+/CD31+` 小动脉、tunica externa 胶原来源）。**两群共用同一 marker 对**（`Pdpn+ Pdgfra+`），论文**未给出**可分离二者的转录本判别基因——判别轴是**解剖位置**（LCM-seq 去卷积 / 免疫荧光），不是单细胞表达谱。此外该篇还留下**第三个未指派亚群**，且 myofibroblast/Schwann 仅在碎骨样本出现。
- **涉及页面**: [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]], [[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]], [[bone_marrow_niche_four_compartment_spatial_map]]
- **来源**: [Baccin 2020, Nature Cell Biology, 10.1038/s41556-019-0439-6]
- **Evidence**: Tier 3（单篇一手文献内部：scRNA-seq 层面的簇划分 vs LCM-seq/IF 层面的生态位指派，二者未在同一判别基因上对齐；且作者自陈 fibroblast 丰度受碎骨处理影响、第三亚群未指派）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **禁止仅凭 `Pdpn+ Pdgfra+` 为任一成纤维细胞签生态位名** —— 必须同时给出来源证据：`Col1a1-low` + 骨面侧/成骨细胞深面 → endosteal；包绕 `Sca1+/CD31+` 小动脉 → arteriolar。引用时一律写全体系限定名。`Col1a1-low` 不得当作 dropout 处理（它是本群的**判别特征**），`Col1a1-hi` 也不得用作 endosteal fibroblast 的门控（那是成骨细胞）。同时回避「endosteal fibroblast = 骨内膜成纤维」的直觉化理解——它位于成骨细胞的**深面**，而非成骨细胞层本身。消解需：① 取这两群的 scRNA-seq 表达谱做 pair-wise DE，检验是否存在可用的判别基因（论文未报告）；② 在同一张切片上做 `Pdpn` + `Pdgfra` + `Col1a1` + 小动脉/骨面标记的多重 smFISH，确认两群在原位可分；③ 补被碎骨处理抬升的成纤维丰度校正。

### 36. `Nes`（nestin）+ `Cspg4(Ng2)` 在小鼠骨髓中是**多细胞共用**门控：[[ng2_msc_bone_marrow_pseudotime_apex]]「Cspg4+ Nes+」vs 动脉内皮亦 `Nes+` vs 壁细胞/平滑肌亦 `Cspg4(Ng2)+`
- **矛盾点**: [Baccin 2020] 定义 Ng2+ MSC 为 `Cspg4(Ng2)+ Nes+ Alpl+ Cxcl12-lo`（[[ng2_msc_bone_marrow_pseudotime_apex]]），并同时明确：**Nes+ 血管内皮**是另一群体（[[bm_endothelial_arteriolar_sca1_ly6a]]，`Ly6a(Sca-1)+ Cdh5+ Pecam1+`），且该篇明确把 Ng2+ MSC **区别于** Nes+ 内皮与平滑肌。即 `Nes` 与 `Cspg4(Ng2)` 各自都不是 MSC 专属：`Nes` 覆盖内皮，`Cspg4` 覆盖壁细胞。任一单基因门控都会把 MSC 与血管群混为一谈。
- **涉及页面**: [[ng2_msc_bone_marrow_pseudotime_apex]], [[bm_endothelial_arteriolar_sca1_ly6a]], [[smooth_muscle_cell]], [[pericyte]], [[osteo_car_cell_arteriolar_cxcl12_alpl]]
- **来源**: [Baccin 2020, Nature Cell Biology, 10.1038/s41556-019-0439-6]
- **Evidence**: Tier 4（单篇一手文献内的 marker 共用；作者以「区别于 Nes+ 内皮与平滑肌」的定性措辞给出分离，但未给出用于分离的定量判别基因，也无细胞表面蛋白共染的定量报告）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **`Nes`/`Cspg4` 禁止单独作 MSC 门控** —— 判 Ng2+ MSC 必须复合 `+Cspg4 +Nes` **且** `-Pecam1 -Cdh5`（排内皮）**且** `-Tagln -Acta2 -Myh11`（排壁细胞/平滑肌）**且** `Cxcl12-lo`。反之，`Nes+` 单阳性必须先排除内皮身份。同时注意 Ng2+ MSC 与 [[osteo_car_cell_arteriolar_cxcl12_alpl]] 共用 `CD200-hi CD61-hi` 表面 bin，因此该 bin 亦不可单独用作 Osteo-CAR 门控。消解需：① 用 CD31/CD45/Ng2(R2B 类抗体) 多色流式或 smFISH 在蛋白层定量三门控分离度；② 检测 `Cspg4` 在壁细胞群的表达水平（是否与 MSC 同量级）；③ 给出 `Nes+` 内的内皮 vs MSC 比例。

### 37. 骨髓 CAR 细胞的 `Cxcl12` 转录本 vs 蛋白读出不对等：`Adipo-CAR` 是**主 Cxcl12 蛋白产生者**，但 droplet scRNA-seq 中 `Cxcl12` 计数偏低且易 dropout
- **矛盾点**: [Baccin 2020] 以免疫荧光判定 [[adipo_car_cell_perisinusoidal_cxcl12]] 为**主要 Cxcl12 蛋白生产者**，并以 `Cxcl12` 高、`Kitl` 高定义 CAR 细胞为「专业细胞因子产生细胞」（[[car_cells_professional_cytokine_producers]]）。但同一篇用的是 10x droplet scRNA-seq（**中位仅 1,999 基因/细胞**），`Cxcl12` 属于低丰度转录本，且窦周边（sinusoidal）CAR 定位于 [[bm_endothelial_sinusoidal_emcn]] 的 Emcn+ 窦状隙表——**`Cxcl12` 转录本层面上的低计数与蛋白层面的主生产者身份并不一致**，若以 `Cxcl12` scRNA 计数作为 CAR 门控会系统性漏检。
- **涉及页面**: [[adipo_car_cell_perisinusoidal_cxcl12]], [[osteo_car_cell_arteriolar_cxcl12_alpl]], [[car_cells_professional_cytokine_producers]], [[bm_endothelial_sinusoidal_emcn]]
- **来源**: [Baccin 2020, Nature Cell Biology, 10.1038/s41556-019-0439-6]
- **Evidence**: Tier 3（同一篇内的模态层差异：dropout 概率随低表达基因升高，且 1,999 基因/细胞的中位深度不足以稳测 `Cxcl12`；「主蛋白产生者」依据为免疫荧光，非 scRNA 计数）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **CAR 身份判别不得以 `Cxcl12` 转录本单基因门控** —— 改写为 `Alpl` 极性（CAR 臂）+ `Lepr`/`Sp7` 极性（臂内区分）+ `VCAM1`（Adipo-CAR）+ 位置证据（窦周边 vs 小动脉周边）。凡引用「主 Cxcl12 蛋白生产者」必须标明其为**蛋白/免疫荧光层**结论，不可读作 scRNA 层 `Cxcl12` 最高表达。同时 [r1] 给出的 `Cxcl12/Kitl` 表达量对比（血管内皮 **orders of magnitude below CAR**）为**转录本层**的对比结论，与蛋白层的「窦状隙为主 Cxcl12 储库」需分开记账。消解需：① 以 `Cxcl12` 的原位（smFISH/IF）定量替代转录本门控；② 报告 `Cxcl12` 在 scRNA-seq 中的检出率（是否 <20%）；③ 用 `Kitl`/`Il7`/`Csf1` 三基因组合作为「专业细胞因子产生细胞」的可复现评分。

### 32. 肾远端肾单位的分段性：Park 2018「DCT 单一离散簇、DCT 与集合管=两条独立发育来源分支」vs Muto 2021「DCT1 → DCT2 → CNT → PC 为 Monocle3 连续分化轨迹」
- **矛盾点**: 同一器官（哺乳类肾）的远端肾单位，两篇图谱给出**粒度与连续性均不一致**的图景。[Park 2018]（[[kidney_dct_slc12a3_wnk]]，本库 [r1]）明确报告**未对 DCT 做节段亚聚类**（DCT 为单一簇），并依据 `Cdh16Cre-mTmG` 谱系报告与全肾层次聚类，把 DCT（后肾间充质来源，簇 2–5）与集合管/PC（输尿管芽来源，簇 6–8）判为**平行分支、互不嵌套**；[Muto 2021]（[[kidney_dct2_connecting_tubule_cell]]，[r1]）则在成人人皮质配对 snRNA+snATAC 图谱中以 **Monocle3 伪时序**把 **DCT1 → DCT2 → CNT → PC** 连成一条连续轨迹，并识别出 DCT2、CNT 两个**过渡节段**（沿轴 24 个富集基序）。两说的直接张力：一边是「DCT 与 PC 分属两套发育来源」的**离散谱系**，另一边是「DCT1 到 PC 连续过渡」的**转录连续性**。此外 Park 2018 的 `Slc12a3` 单基因门控在 Muto 的体系里**不足以判定 DCT2/CNT**（该轴上加 `AQP2-lo`）。
- **涉及页面**: [[kidney_dct_slc12a3_wnk]], [[kidney_dct2_connecting_tubule_cell]], [[kidney_principal_cell_aqp2]], [[kidney_tubule_epithelial_cell]], [[kidney_loop_of_henle_slc12a1]]
- **来源**: [Park 2018, Science, 10.1126/science.aar2131]；[Muto 2021, Nature Communications, 10.1038/s41467-021-22368-w]
- **Evidence**: Tier 3（**物种 + 模态 + 分析口径均不同**：鼠全肾 10x droplet scRNA-seq / 7 雄性 / 43,745 细胞，层次聚类 + 谱系报告；人**皮质只取** snRNA 5′ v2 + snATAC，19,985 / 27,034 核 / 5 供体，Harmony + Seurat label transfer（97%）+ Monocle3 伪时序。两侧**均未**做跨数据集的状态级对齐；且 Muto 为 cortex only，远端肾单位后段与髓质 PC 的采样不均）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-17
- **消解路径**: **两说并存、按「模态层 + 粒度」分轴记账**——引用 DCT 时必须写清是「Park 2018 的单一 DCT 簇（鼠，`Slc12a3+`，未做亚聚类）」还是「Muto 2021 的 DCT1/DCT2/CNT 三节段（人，Monocle3 伪时序）」。**禁止**用 Muto 的连续轨迹去否证 Park 的发育来源二分（`Cdh16Cre` 谱系报告是**发育层**证据，伪时序连续性只是**转录组相似度**证据，二者不可互证）；也**禁止**用 Park 的「DCT=单一簇」去否证 DCT2/CNT 的存在（Park 自陈未做亚聚类）。**禁止**把 `Slc12a3+` 单门控用于 DCT2/CNT 判别。消解需：① 在小鼠全肾数据中按 DCT 亚聚类重算（是否回收 Dct2/Cnt 对应物）；② 在人皮质数据上做 DCT→PC 的**谱系追踪或克隆条形码**（伪时序不具方向性）；③ 用 `Cdh16` 谱系来源在 Muto 体系内标注 CNT/PC 侧，检验「连续轨迹」是否跨越了输尿管芽-间充质边界；④ 补**髓质采样**以确认 PC 端真实连接段存在。

### 33. `VCAM1+` 在成人人肾皮质中归属三个互斥群体（PT 损伤态 / 鲍曼囊壁层上皮 PEC / 残余 AQP1+ 远端小管细胞）——同篇内部单基因门控不可判别
- **矛盾点**: [Muto 2021] 单篇内部即给出**三处** `VCAM1+` 定位，且三者细胞身份完全不同：① [[kidney_proximal_tubule_vcam1_kim1_injured]]（`PT_VCAM1`，占全部核 ~2% / PT 上皮 ~6%，`VCAM1+ HAVCR1(KIM-1)+`，HNF4A-low / RELA 高，映射至小鼠 FR-PTC）；② [[kidney_parietal_epithelial_cell_bowman_vcam1]]（`PEC`，鲍曼囊壁层上皮，VCAM1 **IHC 蛋白层阳性**）；③ 文中以 `AQP1` 共染识别出的**远端小管 VCAM1+ 细胞**（作者判为 **minor**、未建独立簇）。该文同时明确：**`UMOD+` 的皮质 TAL 中未见 VCAM1**。即同一抗体/同一基因在皮质中跨三类上皮，`VCAM1+` 作为门控**无细胞类型特异性**；若把 `VCAM1+` 一律读作「损伤 PT / 祖细胞」，会把 PEC 与远端小管来源一并误纳。
- **涉及页面**: [[kidney_proximal_tubule_vcam1_kim1_injured]], [[kidney_parietal_epithelial_cell_bowman_vcam1]], [[rela_nfkb_vcam1_enhancer_ccan_pt_vcam1]], [[pt_vcam1_disease_correspondence_failed_repair]]
- **来源**: [Muto 2021, Nature Communications, 10.1038/s41467-021-22368-w]
- **Evidence**: Tier 3（单篇一手文献内部的**三处 VCAM1 定位**由不同方法得出：PT_VCAM1 为 snRNA 簇 + LTL⁺ PT 的 IF 计数 4.19 ± 1.58%；PEC 为 IHC 定位；远端小管侧仅以 `AQP1` 共染并判为 minor。作者**未**给出区分三者的统一门控，亦未做三者的共嵌入对照；且 ChIP-qPCR 与转录因子活性结论（RELA/HNF4A）**仅在 PT 侧**做过，不可外推到 PEC）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-17
- **消解路径**: **一基因三读、一律加群体限定**——凡引用 `VCAM1+` 必须写清是哪一个群体：`PT_VCAM1`（近端小管上皮内、`HAVCR1+`、HNF4A-low、RELA motif 高、疾病轴对应 FR-PTC）、`PEC`（**鲍曼囊壁层**、`-NPHS1/-NPHS2`、IHC 定位）、或远端小管 VCAM1+ 残余（`AQP1+`、作者判 minor，**不得**建为独立类型）。**禁止**将 PEC 的 VCAM1 阳性当作 PT_VCAM1 疾病轴（IRI/衰老/糖尿病肾病）的证据，反之亦然；**禁止**把 RELA 增强子/CCAN 结论（[[rela_nfkb_vcam1_enhancer_ccan_pt_vcam1]]）搬到 PEC。消解需：① 同皮质标本上做 `VCAM1` + `HAVCR1` + `NPHS1`/`CLDN1` + `AQP1` 多重 smFISH/IHC，三者**在同一张切片上分别计数**；② 对 PEC 侧做与 PT 侧对等的 chromVAR/CCA/ChIP 检验，判定 RELA-HNF4A 轴是否共享；③ 报告每供体三群体的比例而非仅簇大小；④ 明确远端小管 VCAM1+ 细胞是小簇还是 ambient/重叠。

### 31. 心脏成纤维细胞「活化」的定义轴：Tucker 2020「FB-S4 = ADAMTS4+ VCAN+ AXL+，POSTN/FAP/COMP 阴性」vs Kanemaru 2023「FB4_activated = POSTN+ TNC+ TGFβ 响应」——同名 `FB4`、两套互斥 marker panel
- **矛盾点**: 两篇人心图谱都把最显著的「成纤维细胞活化/重塑状态」命名为 `FB4`，但**判别基因集互斥、注释体系互不兼容**。[Tucker 2020]（[[cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation]]，本库 [r1]）的 **FB-S4 = cluster 14** 由 `ADAMTS4`、`VCAN`、`AXL`（各 AUC 0.69）定义，并**显式检验为 `POSTN`/`MYH11`/`FAP`/`CHAD`/`COMP` 均无富集**，RNA-ISH 定位为**器官-wide 间质**；[Kanemaru 2023]（[[cardiac_activated_fibroblast_fb4_postn]]，[r1]）的 `FB4_activated` 由 `POSTN+ TNC+ COL1A1/COL1A2/COL3A1+ FN1+` + `TGFBR1/TGFBR3` 定义，是 **SAN 中央核心**与**室间隔应激生态位**的成员，在 **DCM/HCM** 扩增。即：在 Tucker 的体系里，`POSTN/FAP` 阴性群才是活化群；在 Kanemaru 的体系里，`POSTN+` 群就是活化群。若以 POSTN/FAP 为唯一轴，Tucker FB-S4 会被系统性误标；若以 ADAMTS4/VCAN/AXL 为唯一轴，Kanemaru FB4_activated 会被漏检。
- **涉及页面**: [[cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation]], [[cardiac_activated_fibroblast_fb4_postn]], [[cardiac_fibroblast_fb3_nox4_igf1]], [[fibroblast]], [[cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry]]
- **来源**: [Tucker 2020, Circulation, 10.1161/CIRCULATIONAHA.119.045401]；[Kanemaru 2023, Nature, 10.1038/s41586-023-06311-1]
- **Evidence**: Tier 3（两篇一手文献的**取材/平台/注释粒度**均不同：Tucker 为 7 供体四腔**侧壁** 287,269 核 10x 3' snRNA-seq、Louvain res 1.0、17 簇 / >20 子簇、子簇判别阈值 AUC>0.65 + lnFC>0.50；Kanemaru 为 25 供体 8 采样区（含 SAN/AVN/septum）多模态整合 + Visium + 10x Multiome、12 粗谱系 / 75 精细状态体系。两侧均未做跨数据集的成纤维细胞亚簇对齐或共嵌入）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、一律使用体系限定名，禁止裸用 `FB4`** —— Tucker 侧写 `Tucker 2020 FB-S4 (cluster 14)`（门控 `ADAMTS4/VCAN/AXL`、`-POSTN/-FAP/-COMP`、器官-wide 间质）；Kanemaru 侧写 `Kanemaru 2023 FB4_activated`（门控 `POSTN/TNC/TGFBR1/TGFBR3`、SAN 核心 / 室间隔应激生态位、DCM/HCM 扩增）。**禁止**用 POSTN/FAP 阴性去否证 Kanemaru 的活化状态，也**禁止**用 `VCAN+` 去重划 Kanemaru 的 FB4；两页不得合并为同一 `cell_state`。同时注意 `ADAMTS4/VCAN/AXL` 的 AUC 仅 0.69（刚过 0.65 子簇门限），且作者自陈 **AUC 高不代表其他细胞类型中缺如**、存在环境/胞质溢出（如 FB-S2 中检出 `NPPA`）—— 故 FB-S4 的 marker 亦需原位正交确认。消解需：① 取 Tucker 268k 核与 Kanemaru multiome 成纤维细胞做 scVI 共嵌入，检验 `ADAMTS4+VCAN+AXL+` 与 `POSTN+TNC+` 是否落在同一簇或互斥两支；② 同一心脏标本上做 `POSTN`/`VCAN`/`ADAMTS4` 三重 RNAscope（含 donor 分层）；③ 在 DCM/HCM 队列中按两套门控**分别**计数，判定「扩增的是哪个活化群」，并报告每供体比例而非仅簇大小。

### 30. 心脏成纤维细胞「纤维化相关状态」是否可归为同一激活轴：Tucker 2020「FB-S3 = NOX4+ IGF1+」vs 「FB-S4 = ADAMTS4+ VCAN+ AXL+」vs Kanemaru 2023 `FB4_activated`（`POSTN+ TNC+`）
- **矛盾点**: 同一篇文献（Tucker 2020）在成纤维细胞区室内部分出两个都可读作「纤维化/重塑」的子簇 —— **FB-S3**（`NOX4` AUC 0.70、`IGF1` 0.69，读作**氧化应激倾向**）与 **FB-S4/cluster 14**（`ADAMTS4/VCAN/AXL` 各 0.69，读作**促纤维化/重塑，且 POSTN/FAP/COMP 阴性**），两者判别基因集**无交集**且同源于 clusters 1/2/14 的 `DCN+ ELN+ ABCA6/8/9+` 泛间质程序；而 Kanemaru 2023 的 `FB4_activated` 又用第三套 panel（`POSTN/TNC/TGFBR1`）。三套 panel 摆在同一「心脏成纤维细胞激活」语义下，任何单轴评分（如泛活化评分）都会把它们混为一谈。
- **涉及页面**: [[cardiac_fibroblast_fb3_nox4_igf1]], [[cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation]], [[cardiac_activated_fibroblast_fb4_postn]], [[fibroblast]]
- **来源**: [Tucker 2020, Circulation, 10.1161/CIRCULATIONAHA.119.045401]；[Kanemaru 2023, Nature, 10.1038/s41586-023-06311-1]
- **Evidence**: Tier 4（Tucker 侧作者自陈：7 供体 4F/3M、罕见细胞类型对差异表达**功效不足**、子簇阈值为 AUC>0.65 而非全局 0.70、且**无功能验证或谱系追踪**；两侧均未做状态级对齐）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-16
- **消解路径**: **三态并列为不同的激活维度，禁止合并为同一 `cell_state`** —— FB-S3 的读法是 **ROS/氧化应激轴**（`NOX4`），FB-S4 的读法是 **基质聚糖降解/重塑轴**（`ADAMTS4`/`VCAN`，`-POSTN/-FAP`），Kanemaru FB4 的读法是 **TGFβ 响应 + 基质输出轴**（`POSTN/TNC/TGFBR1`）。任何「心脏成纤维细胞活化评分」必须声明使用哪一套 panel；`IGF1` 在两页均为标记（FB-S3 0.69；且心外膜脂肪细胞 [[cardiac_epicardial_adipocyte_cidec_plin5_adipoq]] 亦为 `IGF1+` AUC 0.76），**不得**单凭 `IGF1+` 判定成纤维细胞状态。消解需：① 三套 panel 在公共 DCM/HCM 与正常心脏数据上的**交叉共表达定量**（是否同一细胞同时阳性）；② `NOX4`/`ADAMTS4`/`POSTN` 的多重 smFISH 空间分布（是否同一间质区）；③ 功能层（ROS 定量、versican 片段化、胶原沉积）以区分「三个状态」与「一个状态的三段」。

### 29. 心房颤动（AF）遗传度富集归属：Litviňuková 2020「表达层 MAGMA → 定位 vCM3」vs Hocker 2021「染色质层分层 LDSC → 同时富集于 atrial CM 与 ventricular CM（且心房/cm 两端都显著）」
- **矛盾点**: 同一组织（成人人心室/心房肌）上，两篇文献都把 AF 遗传信号压到心肌细胞，但**归属的细胞群与读出的分子层不同**。[Litviňuková 2020]（本库 [r1]）以 **表达层 MAGMA（FDR<10%）**报告 AF 富集**定位在 vCM3**（`CAV1`、`CAV2`、`PRRX1`），即一个**心室**状态簇，心房侧仅 PR-interval 信号见于 aCM5；[Hocker 2021]（[r2]）以 **cCRE 层面 cell-type-stratified LDSC** 报告 AF 同时富集于 **atrial CM（Z=5.61, FDR 1.9e-6）与 ventricular CM（Z=6.80, FDR 2.8e-9）**，且这两个信号**在 pseudo-bulk 心脏染色质中不显著**，即"细胞类型分层"是信号成立的前提。把两说并列会把「AF 是心室病」与「AF 是心房病（心房颤动的字面器官）」同时摆上台面。
- **涉及页面**: [[atrial_cardiomyocyte]], [[ventricular_cardiomyocyte]], [[cell_type_stratified_ldsc_gwas_enrichment]], [[chamber_da_ccre_asymmetry_atrial_ventricular]], [[kcnh2_intronic_af_enhancer_rs7789146]]
- **来源**: [Litviňuková 2020, Nature, 10.1038/s41586-020-2797-4]；[Hocker 2021, Science Advances, 10.1126/sciadv.abf1444]
- **Evidence**: Tier 3（两篇一手文献的**模态与统计口径**不同：基因表达集上的 MAGMA（富集于 cluster 的高表达基因）vs cCRE 层面 LDSC（遗传度集中在该簇可及染色质）；样本量也不同，363,213 核 / 14 供体 vs 79,515 snATAC 核 / 4 颗心脏；且两侧均未做状态簇级（aCM1–5 / vCM1–5）的 LDSC 重算）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按「分子层 + 粒度」分轴记账**——凡引用 AF 富集必须写全三层：① 表达层（MAGMA，簇级）→ [Litviňuková 2020] 的 vCM3；② 染色质层（LDSC，cCRE 级）→ [Hocker 2021] 的 atrial CM 与 ventricular CM 双双显著（且心室侧更强）；③ 变异层（Bayesian fine mapping）→ 111 AF 位点 / 6,014 credible variants 中 **38 个 PPA>10% 落于 CM cCRE 内**（含 `HCN4`、`SCN10A`/`SCN5A`），以及 `KCNH2` 第二内含子 enhancer（rs7789146/rs7789585，combined PPA 28%）的功能验证。**禁止**用 LDSC 结果否证 vCM3 归因（粒度不同，vCM3 在 LDSC 分析中未单独分层），也**禁止**把 38 个心衰缺失/`HCN4` cCRE 归属写成「AF 是传导系统病」（cCRE 归属 = 该簇**可及染色质**，非细胞身份）。同时注意论文自陈 **HF 变异在任何心脏细胞类型均无显著富集**（位点过少，功效受限）——「无富集 ≠ 无遗传度」。消解需：① 在 Hocker 的 79,515 snATAC 数据上**按 vCM1–vCM5 / aCM1–aCM5 状态簇**重算分层 LDSC，检验 AF 信号是否进一步集中到 vCM3 或某心房状态；② 以同一 GWAS summary + 同一 LDSC 口径重算两篇数据，去样本量/变异集差异；③ 检验 38 个 CM-cCRE AF 变异的**心房 vs 心室**极性（是否偏心房 cCRE，对应 KCNH2 心房复极机制）。

### 28. 心室心肌细胞 `vCM3` 同名异簇：Litviňuková 2020「vCM3 = SMC-like / 视黄酸响应（CNN1+ MYH9+ NEXN+ ANKRD1+ FHL1+）」vs Kanemaru 2023「vCM3_stressed = NPPB/BNP+ 促炎受体高（IL6R/TNFRSF12A/IL1R1）」
- **矛盾点**: 两篇人心肌图谱都使用 `vCM3` 这一簇编号，但**簇定义互不重合**。[Litviňuková 2020]（[[ventricular_cardiomyocyte_vcm3_smc_like_stress]]，本库 [r1]）的 vCM3 是**平滑肌样/视黄酸响应应激态**，门控为 `CNN1+ MYH9+ NEXN+ ANKRD1+ FHL1+ XIRP1/2+ DUSP27+`，机制读法是「第二心区共享程序 + 心房 aCM3 的镜像」；[Kanemaru 2023]（[[ventricular_cardiomyocyte_stressed_nppb_fb4_partner]]，[r1]）的 `vCM3_stressed` 是**室间隔心肌应激生态位**成员，门控为 `NPPB`(BNP) + `LMCD1` + `XIRP2` + `ACTA1` + `PFKP` + 促炎受体 `IL6R`/`TNFRSF12A`/`IL1R1`（+`IL1RAP`），读法是「septal stress niche + 与 `FB4_activated` 成对」。两页共享 `XIRP2` 这一个机械应激基因，其余面板基本不交。若沿用「vCM3」这一裸标签，会把人读成同一状态。
- **涉及页面**: [[ventricular_cardiomyocyte_vcm3_smc_like_stress]], [[ventricular_cardiomyocyte_stressed_nppb_fb4_partner]], [[ventricular_cardiomyocyte]], [[atrial_cardiomyocyte_acm3_cnn1_second_heart_field]], [[cardiac_activated_fibroblast_fb4_postn]], [[myocardial_stress_niche_tgf_il6_axis]]
- **来源**: [Litviňuková 2020, Nature, 10.1038/s41586-020-2797-4]；[Kanemaru 2023, Nature, 10.1038/s41586-023-06311-1]
- **Evidence**: Tier 3（两篇一手文献的**供体/取材/平台/整合口径**均不同：363,213 核 10x 3' snRNA-seq、6 采样区 vs 704,296 cells/nuclei 多模态整合 + Visium + 10x Multiome、8 采样区含 SAN/AVN/septum；且两侧**均未做跨数据集的簇级对齐或共嵌入**——Kanemaru 用 scVI/scArches + scNym 标签转移，但转移目标为其自有 75 状态体系）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、以「体系限定名」锚定，禁止裸用 `vCM3`** —— 在本库中凡引用 `vCM3` 必须写全：[Litviňuková 2020] 侧写 `vCM3 (SMC-like / RA-responsive)`（并保留 `CNN1/MYH9/NEXN/ANKRD1/FHL1` 门控与其「第二心区」推断）；[Kanemaru 2023] 侧写 `vCM3_stressed`（并以其**专属 id** [[ventricular_cardiomyocyte_stressed_nppb_fb4_partner]] 承载，门控 `NPPB/IL6R/TNFRSF12A/IL1R1`）。**不得**因两者共用 `XIRP2`（或都带「stress」词）而合并为同一 `cell_state`；也不得把 `NPPB` 高表达当作 [r1] vCM3 的门控，或把 `CNN1+` 当作 Kanemaru 侧 vCM3_stressed 的门控。消解需：① 取两套数据的**等深度核内计数**做共嵌入（scVI），检查 `NPPB+` 与 `CNN1+` 程序在人室间隔中是否落在同一簇；② 在同一份标本上做 `NPPB` / `CNN1` / `IL6R` 三重 smFISH，检验二者是否**互斥或共表达**；③ 在 DCM/HCM 公共数据中按两套门控分别计数，判定「扩增的是哪个 vCM3」。

### 26. Lgr5+ ISC 该不该被拆成 ISC-I/II/III：Biton 2018「三态离散、MHCII 为轴」vs Haber 2017「单一 stem 簇 + 区域轴」/ Hickey 2023「人源连续谱、边界任意」
- **矛盾点**: 同一课题组的两篇小鼠小肠图谱对 Lgr5+ ISC 的粒度给出不同图景。[Haber 2017]（本库 [r1]）把 Lgr5+ ISC 记为**单一 stem 簇**，其内部变异轴是**区域来源**（`Gkn3` 近端 / `Bex1` 远端），stem–TA 的分界靠 **Lgr5-EGFP 报告强度**（GFP-high vs GFP-low）；[Biton 2018]（[r3]）则把同一 `Lgr5+ Olfm4+` 区室切成 **ISC-I（MHCII-lo, Ki67-low）/ ISC-II（MHCII+, proliferative）/ ISC-III（MHCII+, most differentiated）** 三个沿 Haghverdi 扩散伪时序排列的状态，**判别轴是 MHCII**，并明确三态在**十二指肠/空肠/回肠中分布均等**（即与 [r1] 的区域轴正交、互不替代）。[Hickey 2023]（[r2]）在人源数据中进一步把 stem→TA2→TA1→immature enterocyte→enterocyte 判为**连续谱且切点任意**，与 [r3] 的离散三态在粒度上不可直接换算。
- **涉及页面**: [[intestinal_stem_cell_lgr5]], [[isc_mhcii_pos_proliferative_isc2_isc3]], [[isc_mhcii_neg_quiescent_isc1]]
- **来源**: [Biton 2018, Cell, 10.1016/j.cell.2018.10.008]；[Haber 2017, Nature, 10.1038/nature24489]；[Hickey 2023, Nature, 10.1038/s41586-023-05915-x]
- **Evidence**: Tier 3（三篇一手文献的**物种/平台/注释粒度**均不同：鼠 10x 3′ EPCAM+ sort vs 鼠 10x 3′ + SMART-Seq2 vs 人 10x Multiome snRNA+snATAC；且两侧均未做跨数据集的状态级对齐或共嵌入）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按「状态轴 vs 区域轴」分轴记账**——[[intestinal_stem_cell_lgr5]] 同时保留 [r1] 的区域轴、[r2] 的人源连续谱与 [r3] 的 ISC-I/II/III 三态；三态页（[[isc_mhcii_pos_proliferative_isc2_isc3]] / [[isc_mhcii_neg_quiescent_isc1]]）一律写 `granularity: cell_state` + `parent: intestinal_stem_cell_lgr5`，**不得**当作独立谱系类型或独立 CL 术语；任何页面不得用 [r2] 的「切点任意」去否证 [r3] 的三态，也不得用 [r3] 的三态去重划 [r1] 的区域轴。人源无 ISC-I/II/III 对应物，**禁止**把 `CD74`/`H2-Ab1`/`H2-Aa` 搬作人 ISC 亚型门控。消解需：① 小鼠 PMC 单细胞层面上把 [r1] 的数据按 `MHCII` + 伪时序重算三态，检查是否复现；② 人源小肠上皮 snRNA 中检索 `CD74/H2-AB1/H2-AA` 阳性 stem 亚群（含 MHCII 在肠上皮的物种差异）；③ 以同一扩散伪时序坐标对 [r1]/[r3] 做共嵌入，给出三态与区域轴的独立性定量。

### 27. 感染期 Lgr5+ ISC 池的绝对值：Haber 2017「Salmonella 48 h 崩塌 20.7% → 6.4%」vs Biton 2018「Salmonella shift 为 ISC-I↓/ISC-II·III↑、pan-stem 仅轻度↓」
- **矛盾点**: 同一感染模型（*S. Typhimurium* SL1344）在两篇文献中的读法不同。[Haber 2017]（本库 [r1]）以 per-mouse 频率 Wald 检验报告 stem 细胞占 IEC 比例 **20.7% → 6.4%**（FDR < 1e-10），即 pan-stem 池**崩塌**；[Biton 2018]（[r3]）则把 *Salmonella*（Th1）与 *H. polygyrus*（Th2）描述为**状态轴偏移**——↓ ISC-I program、↑ ISC-II/ISC-III、↑ MHCII，并只记 **mild ↓ pan-stem signature**。两说对「池大小」与「池构成」的强调不同：一方是绝对比例下降，一方是构成重排。
- **涉及页面**: [[intestinal_stem_cell_lgr5]], [[isc_mhcii_neg_quiescent_isc1]], [[salmonella_hpolygyrus_isc_state_shift]], [[salmonella_pan_epithelial_reg_antimicrobial_induction]]
- **来源**: [Haber 2017, Nature, 10.1038/nature24489]；[Biton 2018, Cell, 10.1016/j.cell.2018.10.008]
- **Evidence**: Tier 3（时间点与剂量/注释口径不同：Haber 侧 48 h，Biton 侧未在本批 manifest 中给出同时间点；两篇的 stem 簇定义不同——单一 stem 簇 vs 三态合并；且**分母不同**：per-IEC 频率 vs 状态组成）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按「分母 + 时间点 + 簇定义」三轴标注**——[[intestinal_stem_cell_lgr5]] 保留 [r1] 的 20.7% → 6.4% 数字并注明其为 48 h、per-mouse 频率；同时保留 [r3] 的「状态轴偏移 + mild pan-stem ↓」表述，注明其为三态框架内的组成变化。**不得**把 mild ↓ 写成「池未下降」，也不得把 6.4% 写成「三态之一消失」。消解需：① 同时间点（含 48 h）同剂量下的三态级重算，报告每态绝对计数与 per-sample 比例；② 明确 ISC-I 的下降能否解释 20.7% → 6.4% 的全部跌幅；③ 区分「去分化/状态位移」与「细胞丢失（凋亡/脱落）」。

### 1. c13-HGF vs c20-CD74 命名不一致（源文献内部）
- **矛盾点**: Gao 2024 正文/图表面板之间对 `c13-HGF` 与 `c20-CD74` 两个簇的编号与命名互相冲突；同一簇在不同 figure 中被冠以不同 FC 名，导致「CD74+ 抗原呈递成纤维细胞」与「HGF+ 成纤维细胞」的 marker 归属无法从图号唯一回溯。
- **涉及页面**: [[fibroblast_cd74_antigen_presenting]], [[cross_tissue_human_fibroblast_atlas_gao2024]]
- **来源**: [Gao 2024, Cancer Cell, 10.1016/j.ccell.2024.08.020]
- **Evidence**: Tier 3（单篇一手文献内部标注不一致，且作者在 caveats 中自述）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-01-14
- **消解路径**: 以 marker 而非图号锚定簇身份——c20 用 `+CD74` + `motif:NFKB1` + TLS 定位；c13 用 `+HGF` + 肾/肝富集（nephrosclerosis/cirrhosis 扩张）。两页均不得以 figure 编号作为唯一依据；若后续文献给出统一的 FC 编号体系则以新编号为准并更新 `aliases`。

### 2. c04-LRRC15 肌成纤维细胞签名在 LIHC 中的预后方向与 pan-cancer 相反
- **矛盾点**: pan-cancer 层面 [[mycaf_lrrc15_terminal]]（c04-LRRC15）签名高表达 = 最差预后（**HR 1.46**, 1.25–1.71, p<0.0001；MESO 3.0 / KIRC 1.8 / LUSC 1.5 / BRCA·HNSC·LUAD 1.5）；但 **LIHC 方向相反（HR 0.6）**，即高表达与较好生存相关。同一 marker 签名在不同癌种预后极性不一致，无法用单一「促癌」机制解释。
- **涉及页面**: [[mycaf_lrrc15_terminal]], [[mycaf_hopx_pericyte_derived]], [[cross_tissue_human_fibroblast_atlas_gao2024]]
- **来源**: [Gao 2024, Cancer Cell, 10.1016/j.ccell.2024.08.020]
- **Evidence**: Tier 3（TCGA bulk 去卷积 + Cox 生存关联，非机制实验）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-02-14
- **消解路径**: 候选解释——肝内 myoF 以 pericyte stream（c09-CTNNB1 / c11-HOPX）为主导，bulk `LRRC15` 可能同时捕获肝星状/门管区成纤维信号而被稀释。**保留 [Gao 2024] 双方陈述并行**；需在单细胞层面按 `LRRC15+FAP+COL10A1+` 三联门控重算 LIHC 分层，并对 c04 vs c09/c11 分别建模。

### 3. 「inflamed」伞式状态把炎症与纤维化合并，与「炎症=中间激活态」结论不对称
- **矛盾点**: 论文将 fibrosis / cirrhosis / IBD / RA / AD / IM 一并归入 `inflamed`，并据此提出「炎症是中间激活态（轻度 myoF 上升、组织特异 FC 保留）」。但同为该伞下的 cirrhosis 与 nephrosclerosis 出现 c13-HGF、[[mycaf_hopx_pericyte_derived]]（c11-HOPX）**显著扩张**，形态学上更接近纤维化进展而非中间态，二者结论张力明显。
- **涉及页面**: [[cross_tissue_human_fibroblast_atlas_gao2024]], [[mycaf_hopx_pericyte_derived]], [[fibroblast_activation_score_gradient]]
- **来源**: [Gao 2024, Cancer Cell, 10.1016/j.ccell.2024.08.020]
- **Evidence**: Tier 4（作者自陈 caveat；且仅在有配对 inflamed/tumor 样本的组织可比）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-02-14
- **消解路径**: 在 context 页把 `inflamed` 拆为 `acute_inflammation` 与 `fibrosis` 两个子状态重算 Ro/e 与激活评分；等待带明确病理分期的配对队列。当前页面不合并两状态的说法。

### 4. Ren 2021 SC4 图谱内部：多个 PBMC 簇的丰度方向在图/表之间自相矛盾
- **矛盾点**: 同一篇论文内，若干簇在「进展期-重型富集列表」与「组成比例表」中方向相反：`Mega`（正文列为进展期-重型富集，但组成表显示高丰度）、`T_CD4_c08-GZMK-FOS^high`（同时出现在进展期-重型富集列表与比例下降条目）、`T_CD8_c10-MKI67-GZMK`（一处写「重型升高（尤以恢复期）」，另一处写「进展-重型降低」）、`T_CD8_c09-SLC4A10`（正文述为重型下降，但组成表列入进展-重型升高）。此外 `T_CD4_c04-ANXA2` 呈「重型下降」但为增殖性 CD4 的来源，角色与丰度方向需分开记录。
- **涉及页面**: [[covid19_sc4_single_cell_atlas_ren2021]], [[covid_cytokine_storm_scores]]
- **来源**: [Ren 2021, Cell, 10.1016/j.cell.2021.01.053]
- **Evidence**: Tier 3（单篇一手文献内部列表与表格不一致，作者未在 caveats 中说明）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: 以**状态轴**锚定而非以簇编号锚定——所有丰度方向必须同时标注对照轴（`progression-severe` vs `convalescence-severe`）与所用统计（组成比例表 / RO-E / 富集列表）。当前两向陈述**并行保留**且各自带 [r1]；若后续文献（或作者勘误）给出统一组成表，以带有细胞数与检验统计的一版为准并更新 aliases 中的簇标签。

### 4. SC4 COVID-19 图谱内部：T_CD8_c09-SLC4A10 与 T_CD8_c10-MKI67-GZMK 的簇比例方向自相矛盾
- **矛盾点**: 同篇论文两套统计口径给出相反方向。① 簇比例（ANOVA，协变量校正）表中，`T_CD8_c09-SLC4A10`（MAIT 样）在 COVID-19 中**减少、重症减幅最大**，`T_CD8_c10-MKI67-GZMK`（增殖 CD8）在**重症（尤其恢复期）升高**；② 组成学（composition）富集表的 progression-severe 高富集名单却把 `T_CD8_c09-SLC4A10` 列为**高富集**，同时把 `T_CD8_c10-MKI67-GZMK` 列入**减少簇**。同一簇在两表中的富集极性相反。
- **涉及页面**: [[t_cd8_mait_slc4a10]], [[t_cd8_proliferative_mki67_gzmk]], [[covid19_sc4_single_cell_atlas_ren2021]]
- **来源**: [Ren 2021, Cell, 10.1016/j.cell.2021.01.053]
- **Evidence**: Tier 3（单篇一手文献内部两套统计口径未对齐；比例表为 ANOVA 协变量校正，富集表为组别 RO/E 式组成比较）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-02-14
- **消解路径**: **两说并存**，两页均保留相反方向的原文陈述并各自标注 `[r1]`。判读差异疑源于分母效应：重症组 B/浆细胞比例膨胀（`B_c05-MZB1-XBP1` 可达 15% PBMC），使簇比例的绝对变化与「相对组别偏好（RO/E）」方向脱钩。消解需在原始数据（HRA001149）上以**同一样本内亚群比例 + 绝对细胞计数 + 协变量分层**重算，并明确区分「per-sample 比例 ANOVA」与「组别富集 RO/E」两种指标；在此之前任何页面不得只引其一作为结论。

### 5. SC4 COVID-19 图谱：`S100A8/S100A9` 上调被归因于循环巨核细胞/单核细胞，但同一数据集报告髓系自身上调
- **矛盾点**: 论文报告 `S100A8`/`S100A9` 在重症进展期**几乎所有** BALF 与 PBMC 簇（含 T、B、NK、DC）中显著上调，并将其主要归因于**巨核细胞与单核细胞**的贡献；但同一数据集中本页记录的 [[pdc_lilra4]]、[[neutrophil_cst7]] 等髓系簇自身亦见 `S100A8/A9` 上调。归因（系统性附带/ambient 来源）与观测（簇内自身转录本升高）之间张力明显。
- **涉及页面**: [[pdc_lilra4]], [[neutrophil_cst7]]
- **来源**: [Ren 2021, Cell, 10.1016/j.cell.2021.01.053]
- **Evidence**: Tier 4（作者未做 ambient RNA 校正或分群来源拆分，属自陈性归因）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-02-14
- **消解路径**: 需用 ambient RNA 校正（SoupX/CellBender 类）或 `S100A8/9` 高表达簇的转录本占比定量，确认跨簇上调是否为「真表达 + 环境 RNA 污染」混合。当前页面均标注作者原始归因，不将 `S100A8/A9` 作为本簇自身功能判据；`S100A8-/-S100A9-TLR4` 互作证据归到 CSOmap niche 结论而非簇内表达结论。

### 6. 小鼠内耳 utricle 毛细胞亚型划分：Xia 2025 四分子亚型 vs Sato 2025 禽类 type I/II×striolar/extrastriolar 分类，以及 `SOX2` 极性反转
- **矛盾点**: 新增 [[mouse_inner_ear_aging_snrna_xia2025]]（[Xia 2025, Cell Reports]）把小鼠 utricle 毛细胞重划为 **四个分子亚型**（Agbl1/Magt4c、Kcnj16/Kcnj6、Bmp6/Sox2、Cdk15/Thsd7b），并声明**横切**经典 type I/II 二分；其中 Bmp6+ **Sox2+** 群落（[[utricular_type_ii_hair_cell_sox2]]）被判为「supporting-cell-like 中间态」，且**没有**用 SOX2 区分毛细胞/支持细胞。既有 [[avian_sensory_hair_cell]] / [[utricle_supporting_cell]]（[Sato 2025, iScience]）则报告：type I 为 `SOX2-negative`、type II 为 `SOX2-positive`，supporting cell 亦为 `SOX2+`（三向陷阱），并以 `TMEM255B+ B3GNTL+` 作为泛毛细胞门控。同为「SOX2 极性」在两文中的用法不一致：Sato 用其区分 type I/II，Xia 把 SOX2+ 毛细胞解释为支持细胞样状态。
- **涉及页面**: [[utricular_type_ii_hair_cell_sox2]], [[utricular_type_i_hair_cell_kcnj16]], [[utricular_type_i_hair_cell_agbl1]], [[avian_sensory_hair_cell]], [[utricle_supporting_cell]], [[mouse_inner_ear_aging_snrna_xia2025]]
- **来源**: [Xia 2025, Cell Reports, 10.1016/j.celrep.2025.115781], [Sato 2025, iScience, 10.1016/j.isci.2025.113780]
- **Evidence**: Tier 3（两篇一手文献的物种/年龄不匹配：Sato 为鸡成体，Xia 为小鼠 3/12/24 mo；Xia 的 P2–6 utricle 分类被作者自述为未成熟过渡阶段）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-05-14
- **消解路径**: **两说并存**——小鼠（Xia）以 `Agbl1/Magt4c`、`Kcnj16/Kcnj6`、`Bmp6/Sox2`、`Cdk15/Thsd7b` 四分子亚型为准并写入各自页；禽类（Sato）保留 `TMEM255B/B3GNTL` 泛 HC 门控与 SOX2 三向陷阱。禁止跨物种套用 SOX2 极性作为判据：小鼠页不得把 `Sox2+` 直接读作 support-cell 身份，禽类页不得把分子四亚型当作既有 type I/II 的同义名。需等待小鼠 utricle 的 marker 蛋白验证（MYO7A/PTPRQ/SOX2 共染）或跨物种整合数据集统一。

### 7. 内耳毛细胞「splicing/ribosome 老化模块」的动力学器官差异：cochlea 短暂 vs utricle 持续
- **矛盾点**: [[inner_ear_hair_cell_aging_gene_modules]]（[Xia 2025]）报告 cochlear HC 的核糖体/RNA-splicing 模块在 **12 mo 升高后回落**（cytosolic ribosome p=1.77e-43），而 utricular type II HC1 的同类模块（401 genes, p=6.35e-70）**随年龄持续上升**；同时 [[rbm25_splicing_hair_cell_aging_axis]] 的蛋白层面显示 RBM25 在 cochlea 呈 25→56→47（先升后降）但在 utricle 呈 24→38→46（单调上升）。这与「两器官共享同一衰老程序」的表述张力明显——同一轴在两器官的时间学不一致，且蛋白（持续）与 snRNA（瞬态）层面方向不同。
- **涉及页面**: [[inner_ear_hair_cell_aging_gene_modules]], [[rbm25_splicing_hair_cell_aging_axis]], [[cochlear_inner_hair_cell]], [[utricular_type_ii_hair_cell_sox2]], [[mouse_inner_ear_aging_snrna_xia2025]]
- **来源**: [Xia 2025, Cell Reports, 10.1016/j.celrep.2025.115781]
- **Evidence**: Tier 4（单篇一手文献内部的时间点动力学差异；snRNA-seq 仅 3 个时间点，且为核内 RNA 定量）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-05-14
- **消解路径**: **保留双方陈述**：模块页写明 cochlear 短暂 / utricular 持续；RBM25 页同时给出两器官 IF 定量值，并标注 RNA–蛋白解耦（24 mo cochlear IHC 不可按 snRNA 判为 RBM25-low）。候选机制——核内 RNA 处理瞬时激活 vs 蛋白稳定累积；cochlea 的 basal turn 被排除亦可能压低 24 mo 信号。需在完整 turn 覆盖 + 更多时间点（加 18 mo）以及蛋白定量（非 IF 半定量）下重算。

### 8. `Bmp6` 作为泛非感觉上皮 marker，却在 utricle 型 II 毛细胞（Bmp6+ Sox2+ HC1）中阳性
- **矛盾点**: [[cochlear_hensen_phalangeal_sulcus_cell]] 与 [[mouse_inner_ear_aging_snrna_xia2025]] 记录 **Bmp6** 是 cochlea 泛非感觉上皮标记（除 pillar cell 外全阳性，且在 MYO7A⁺ 毛细胞中「完全缺失」），并被当作 HC 纯度排除门控；但同一文献中 [[utricular_type_ii_hair_cell_sox2]] 的判别 marker 恰为 **Bmp6**（extrastriolar, *Bmp6* mRNA 局限 extrastriolar 区），[[utricular_supporting_cell_esc_ssc]] 与 [[utricular_roof_epithelial_cell]] REC3 亦为 Bmp6⁺。同基因在两器官/两区室中的极性不可通用。
- **涉及页面**: [[utricular_type_ii_hair_cell_sox2]], [[utricular_supporting_cell_esc_ssc]], [[utricular_roof_epithelial_cell]], [[cochlear_hensen_phalangeal_sulcus_cell]], [[mouse_inner_ear_aging_snrna_xia2025]]
- **来源**: [Xia 2025, Cell Reports, 10.1016/j.celrep.2025.115781]
- **Evidence**: Tier 3（单篇一手文献内部跨器官 marker 极性不一致；作者未就此给出解释）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-05-14
- **消解路径**: **按器官加限定**——`-Bmp6` 只可作为 **cochlear** HC 纯度排除门控（且 pillar cells 例外）；在 utricle 不得用 `Bmp6` 区分毛细胞与支持细胞，改以 `Sox2`/`Gpc5`/`Nalcn` + MYO7A/F-actin 形态判定。需 BMP6 蛋白共染确认 utricular HC1 的真实蛋白阳性（当前依据为 snRNA + *Bmp6* mRNA 定位）。

### 6. 内耳 I 型毛细胞：小鼠「Agbl1/Kcnj16 双亚型」vs 鸟类「SOX2⁻ 纹状区单型」——前庭 type I 的分子定义不可跨物种搬运
- **矛盾点**: Xia 2025 把小鼠椭圆囊经典 I/II 毛细胞二分重切为**四个分子亚型**：I 型 = **HC1 `Agbl1+ Magt4c+`（纹周 extrastriola）** + **HC2 `Kcnj16+ Kcnj6+`（纹状 striola）**；而 Sato 2025 在鸡（*Gallus gallus*）椭圆囊给出的是 **type I = `SOX2 阴性`、`KCNQ5+ SYT12+ TMC2+ OCM+`、仅限纹状区**，且再生后所有前庭毛细胞皆为 type II（`SOX2+`），即鸟类 type I 是一个纹状区限制的单一类型。二者对「type I」的**分子定义、区域分布与亚型数目**均不可对应：小鼠 HC1(I) 恰是**纹周**分布且被记为数量最多者，与鸟类「type I 仅纹状」直接张力；此外小鼠 striolar I 型 IHC2 以 `Kcnj16` 为核心的离子通道程序在鸟类页无对应记载。
- **涉及页面**: [[utricular_type_i_hair_cell_agbl1]], [[utricular_type_i_hair_cell_kcnj16]], [[utricle_hair_cell_type1_striolar]], [[avian_sensory_hair_cell]], [[mouse_inner_ear_aging_snrna_xia2025]]
- **来源**: [Xia 2025, Cell Reports, 10.1016/j.celrep.2025.115781]；[Sato 2025, iScience, 10.1016/j.isci.2025.113780]
- **Evidence**: Tier 4（跨物种、跨平台比较；小鼠侧为 10x snRNA-seq+RNAscope，鸡侧为 Smart-seq2 96 孔板+HCR；两文均未做跨物种同源命名对齐，且鸡侧明确声明「不与哺乳类 IHC/OHC 作一一对应」）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、各按物种锚定 marker**——小鼠侧以 `Agbl1/Magt4c`（HC1）与 `Kcnj16/Kcnj6`（HC2）判型，鸡侧以 `SOX2⁻` + `KCNQ5/SYT12/TMC2` + 纹状区定位判型；任何页面不得把 `SOX2` 极性、`KCNQ5`、`TMEM255B/B3GNTL` 跨物种搬用。消解需：① 小鼠侧补 **SOX2 蛋白在 HC1/HC2 的定量**（本文仅把 SOX2⁺ 归入 II 型 HC1 的"支持细胞样中间态"）；② 鸡侧补钾通道（`KCNJ16/KCNJ6`）HCR；③ 以 **consensus marker 命名法**（器官+区域+分子组合）替代「type I/II」旧名。当前 `parent` 统一挂 `CL:0000424`（hair cell）仅作本体层级借用，**不表示分子等价**。

### 7. `Bmp6` 极性在耳蜗与前庭间相反（同一标记既是"非感觉上皮门控"又是毛细胞标记）
- **矛盾点**: 耳蜗中 **`Bmp6` 是泛非感觉上皮标记**——所有 Nonsen EC 阳性（柱细胞除外），且 **MYO7A⁺ 毛细胞中 Bmp6 完全缺如**，可作毛细胞纯度/排除门控；但前庭椭圆囊中 **`Bmp6` mRNA 为纹周区定位**，且被 **Type II HC1（`Sox2+ Gpc5+ Bmp6+`）这一毛细胞群本身携带**（[[utricular_type_ii_hair_cell_sox2]]）。同一基因在两个内耳器官中**对立地**充当「毛细胞阴性门控」与「毛细胞亚型判别基因」。
- **涉及页面**: [[cochlear_hensen_phalangeal_sulcus_cell]], [[cochlear_pillar_deiters_cell]], [[utricular_type_ii_hair_cell_sox2]], [[utricular_supporting_cell_esc_ssc]], [[mouse_inner_ear_aging_snrna_xia2025]]
- **来源**: [Xia 2025, Cell Reports, 10.1016/j.celrep.2025.115781]（同一论文内部，耳蜗 vs 前庭两节）
- **Evidence**: Tier 3（同一文献内跨器官两套注释口径未统一；作者在耳蜗侧以 Bmp6 作 HC 排除门控的表述未加器官限定）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **所有页面凡提 `Bmp6` 门控必须写明器官语境**：耳蜗 = `Bmp6+` 排除毛细胞（柱细胞例外，为 Bmp6⁻）；椭圆囊 = `Bmp6+` **不可**排除毛细胞，仅作纹周区/支持细胞（ESC）分布标记，毛细胞判型须用 `Myo7a/Ptprq` 蛋白层。消解需在两器官间做 `Bmp6` 蛋白层面（而非仅 mRNA）定量，确认是转录本丰度差异还是 RNAscope 探针/区域取样差异。

### 9. `ISG15+ CD8+ T` 是「独立免疫亚型」还是「激活态混合体」——两篇 pan-cancer/NSCLC 图谱的粒度冲突
- **矛盾点**: 两个队列都把 `ISG15+` CD8+ T 解析为一个稳定簇，但对其**本体粒度**的定性不同。Liu 2025 NSCLC 图谱把 `CD8T_ISG15` 作为 24 个 T/NK 亚型之一参与 **NMF rank=5 的 TIME 原型分离**，并作为独立亚型做比例/预后相关分析（未进入预后模型）；Zheng 2021 pan-cancer 图谱则明确把它描述为 **「不是独立谱系，而是 Tem/Trm 等状态在干扰素响应激活态下的混合物」**，其状态被状态（program）而非分化阶段定义，且 `ISG+ Th`/`ISG+ CD8+ T`/`ISG+ Treg` 三者共属一个相关模块。此外两篇的 `CXCL13` 极性亦不一致：Liu 的 ISG15 簇被明确记为 `CXCL13` 低（与 Tex 区分），Zheng 未报告 ISG+ 簇的 `CXCL13` 状态，而是以 pTrans ~0.10 与 terminal Tex 相连。
- **涉及页面**: [[cd8_t_isg15]], [[pan_cancer_t_cell_atlas_zheng2021]], [[cd8_exhaustion_two_path_trajectory]], [[time_subtype_classification_nmf5]]
- **来源**: [Zheng 2021, Science, 10.1126/science.abe6474]；[Liu 2025, Cell, 10.1016/j.cell.2025.03.018]
- **Evidence**: Tier 3（两篇一手文献对同一名义簇的本体定性不同；Zheng 侧给出「mixture」原文表述，Liu 侧将簇作为独立 subtype 纳入 NMF 原型）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-01-14
- **消解路径**: **两说并存、按版面粒度分层**——页面前端保持 `granularity: cell_state` 并以 `+ISG15/+IFIT2/+IFIT3` 程序为门控；正文两节分别保留两篇的原始陈述并各自带 `[r1]`/`[r2]`。任何引用不得把 Liu 的「参与 NMF 原型分离」写成「独立分化分支」，也不得把 Zheng 的「混合激活态」写成「该簇不存在」。消解需：① 在两队列 ID 可得的公共轴上（`ISG15/IFIT2/IFIT3` 评分 + `GZMK`/`ZNF683`/`CXCR6`/`ENTPD1` + TCR clone）做逐细胞二次注释，量化「True ISG 状态」在各底层 Tem/Trm 中的分布；② 用克隆共享 + RNA velocity 检验其是否具备单向过渡性（Zheng 的 pTrans ~0.10 与「sits between」属相关性证据，非方向性证据）。

### 10. 小鼠星形胶质细胞是否存在 `Reln+`/`Slit1+` 背腹亚型：Zeisel 2018 图谱未回收 vs 既有背腹分区先验
- **矛盾点**: Zeisel 2018（[[mouse_nervous_system_cell_atlas_zeisel2018]]，[r4]）对 19 个脑区、160,796 curated cells 的小鼠全神经系统图谱给出 7 个**区域限制**星形胶质细胞类型（`ACBG` Gdf10+、`ACOB` Islr/Islr2+、`ACTE1/2` Mfge8+/Lhx2+、`ACNT1/2` Agt+、`ACMB` Myoc+），其判别轴为**区域**（Mfge8↔Agt 边界与端脑–间脑边界重合），而**未**回收 `Reln+`/`Slit1+` 的背腹（dorsoventral）亚型划分；既有星形胶质细胞背腹异质性先验（如 Reln/背侧 vs Slit1/腹侧）在本文数据中无对应簇。与此同时，`Gfap`-hi/`Gfap`-lo 切分被明确判为**环境驱动（纤维性/胶质界膜 vs 原浆性）」而非谱系**，与「Gfap-hi = 反应性/亚型」的常见用法张力明显。
- **涉及页面**: [[astrocyte]], [[mouse_nervous_system_cell_atlas_zeisel2018]], [[vglut1_vglut2_regional_transition]]
- **来源**: [Zeisel 2018, Cell, 10.1016/j.cell.2018.06.021] vs 既有星形胶质细胞背腹分区先验（未列单一来源）
- **Evidence**: Tier 4（作者自陈 astrocytes 在 osmFISH 中因分割问题被**低估**；cytograph 保守聚类、无 subclustering、每簇 2–3 个 marker 的辨识精度下限；且采样为 P12–30 青少年期，非成熟稳态）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、以「未回收 ≠ 不存在」措辞锚定**——[[astrocyte]] 页同时保留 7 个区域型（带 [r4]）与「本文未回收 Reln+/Slit1+ 背腹亚型」的自陈说明，并标注为采样/注释范围限制而非否证。判定 `Gfap`-hi 的门控语义时**必须**区分语境：在小鼠全神经系统图谱中 `Gfap`-hi 只作环境（纤维性/界膜）读取，在人/疾病语境中不得据 [r1]–[r3] 与 [r4] 互相覆盖。消解需：① 更高深度/亚聚类（subclustering）重算星形胶质细胞背腹轴；② osmFISH 之外的星形胶质细胞专用原位验证（RNAscope；本文仅对 astrocyte/neurogenesis 做了有限 RNAscope）；③ 补 Ret 视黄酸信号与分区 TF（Foxg1/En1/Pax3/Hoxc6）在单细胞层面的正交确认。

### 11. 成熟少突胶质细胞（MOL）是否存在区域特异亚型：Zeisel 2018「无新亚型」vs 区域特化预期
- **矛盾点**: Zeisel 2018（[r1]）明确报告：`OPC`、`COP`、`NFOL` 各仅为**单一全脑通用类型**，MOL 的多样性来自**次级环境/轴突信号**，并直接声明「**no new MOL subtypes** vs Marques 2016」；同时给出保留至 MOL 的**残余 Hox 位置记忆**（脊髓 Hox6–10、后脑 Hox1–5）。这与「MOL 存在按脑区/轴突类型划分的区域特异亚型」的常见预期构成张力：Hox 记忆的存在又暗示位置信息未被完全抹除。
- **涉及页面**: [[oligodendrocyte]], [[mouse_nervous_system_cell_atlas_zeisel2018]]
- **来源**: [Zeisel 2018, Cell, 10.1016/j.cell.2018.06.021]（与 Marques 2016 相对照，后者未在本库建页）
- **Evidence**: Tier 4（作者自陈：故意在后脑/脊髓**超采样** oligodendrocytes，>200,000 cells 被剔除以做平衡；并说明完整不平衡集合**未增加结构**。无 subclustering；P12–30 时期）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存分层**——[[oligodendrocyte]] 页把 MOL 定为「brain-wide common type」身份，`Hox` 记忆只作**位置读取**、不据此拆亚型（禁止把 Hox 表达写成区域 cell_type 证据）；同时保留「Hox 记忆存在」这一与完全同质化相反的观测。消解需：① 剔除超采样偏置后按脑区重算 MOL 亚聚类（region-matched、等细胞数抽样）；② `Hox` 记忆的蛋白层面验证（HOX 免疫定量）；③ 轴突来源信号（活动依赖/轴突类型）的扰动实验，以区分「无亚型」与「亚型被采样期/深度抹平」。

### 12. 小脑颗粒细胞的兴奋性递质归类：人脑图谱「`SLC17A7`(VGLUT1)+ 泛 Ex 程序」vs 小鼠图谱「`Slc17a6`(VGLUT2)+」
- **矛盾点**: Lake 2018（成人人脑 snDrop-seq）把**小脑颗粒细胞（Gran）**与皮层兴奋性神经元并入同一泛标记程序 **`SLC17A7`+ `GRM4`+**，即按 VGLUT1 归类小脑兴奋性；而 Zeisel 2018（小鼠全神经系统）对小脑 granule 的描述是 **`Slc17a6`(VGLUT2)+**，并明确「小脑兴奋性递质为 VGLUT2 而非 VGLUT1」。同一细胞类型在两个物种/图谱中的递质标志基因极性不一致。
- **涉及页面**: [[cerebellar_granule_cell]], [[purkinje_cell]], [[vglut1_vglut2_regional_transition]], [[adult_human_brain_integrative_sn_atlas_lake2018]]
- **来源**: [Lake 2018, Nature Biotechnology, 10.1038/nbt.4038]；[Zeisel 2018, Cell, 10.1016/j.cell.2018.06.021]
- **Evidence**: Tier 3（两篇一手文献的物种与模态不同：人核 snRNA vs 鼠全细胞 scRNA；双方均未在小脑侧做 VGLUT1/VGLUT2 蛋白层双标）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、各按物种与模态锚定**——人页保留 `SLC17A7+ GRM4+` 的泛 Ex/Gran 表述（并明记其与 Ex 亚型共享、**不具判别力**），鼠页保留 `Slc17a6+ Gabra6+ Cbln` 表述；禁止跨物种搬运，也不得把 `SLC17A7+` 当作 Gran 特异 marker。消解需：① 人小脑颗粒细胞 `SLC17A7`/`SLC17A6` 蛋白层双标（RNAscope/IHC）；② 以人小脑 snRNA 数据复核 `SLC17A6` 检出（浅覆盖下阴性可能为 dropout）；③ 明确人 Ex/Gran 的「泛泛兴奋性程序」是否只是 `GRM4` 一类共表达基因的粗门控。

### 13. 成人人寡突胶质是否存在「幼态/中间态」亚簇：Lake 2018「无小鼠式幼态亚聚类、以 iOli 连续状态呈现」vs 小鼠图谱的 OPC→COP→NFOL→MOL 离散四段
- **矛盾点**: Zeisel 2018（小鼠）把寡突胶质谱系离散地刻画为 `OPC → COP → NFOL → MOL` 四段，且每一段都是全脑通用的**单一类型**、并声明「无新 MOL 亚型」；Lake 2018（成人人视觉皮层）则**未**在成人人寡突胶质中回收小鼠式的「幼态状态」亚聚类，改以扩散映射伪时序的**连续中间态 iOli**（`TCF4`/Wnt 活跃、`GRIN2A`/`GRIN2B` 富集）呈现，并强调该签名**独立于实验批次**。两者对「成人/成年期寡突胶质谱系的分段性与存在方式」给出不同图景；同时 [Zeisel 2018] 明确在成年小鼠（P12–30）中保留 NFOL 离散簇，[Lake 2018] 却在成人人中找不到离散对应物。
- **涉及页面**: [[immature_oligodendrocyte_ioli]], [[oligodendrocyte]], [[adult_human_remyelination_glutamate_ontogeny]], [[adult_human_brain_integrative_sn_atlas_lake2018]]
- **来源**: [Lake 2018, Nature Biotechnology, 10.1038/nbt.4038]；[Zeisel 2018, Cell, 10.1016/j.cell.2018.06.021]
- **Evidence**: Tier 4（作者自陈原因不明：核分离、胶质测序深度低、取材/区域、归档效应，或成人人脑的真实限制；且双方深度均未饱和——人中位 928 UMI/719 基因每核）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按「离散簇 vs 连续态」措辞分层**——[[immature_oligodendrocyte_ioli]] 保持 `granularity: cell_state` 并注明「伪时序中间点、非离散类型」；[[oligodendrocyte]] 保留小鼠四段离散叙述与其「无新 MOL 亚型」自陈。任何页面不得用 iOli 的存在去否证小鼠 NFOL，也不得用小鼠 NFOL 簇名去等同人 iOli。消解需：① 等深度、等细胞数条件下的成人人 vs 成年鼠寡突胶质亚聚类对照；② iOli 的蛋白层（GRIN2A/GRIN2B、TCF4）与电生理验证；③ 更大样本（多供体、多脑区）以区分配套深度限制与真实物种差异。

### 14. 少突谱系区域身份：小鼠图谱「OPC committed 后区域身份丢失/单一全脑通用类型」vs 人胎脑「OPC 区域身份（AP TF）在 cycling 态即保留、仅衰减」
- **矛盾点**: Zeisel 2018（[[oligodendrocyte]]，[r1]）报告 `OPC`/`COP`/`NFOL` 各为**单一全脑通用类型**，区域身份在承诺后**丢失**（仅在成熟 MOL 残留 Hox 位置记忆）；La Manno 2021（[[glioblast]]、[[pre_opc_early_gliogenic]]）亦称 OPC/少突谱系 committed 后**丢失**区域身份（区域分类器仅可回收低水平 region-defining 基因）。Braun 2023（人胎脑 5.5–14 p.c.w.）则报告 **8 个 OPC 簇 / 6,190 cells 携带清晰的前–后轴身份**（前脑 `PRRX1`/`FOXG1`、中脑 `EN1`/`AGMO`、后脑 `HOXD3`/`ZNF703`），且 **cycling OPC 簇同样保留该身份**，即区域身份在 mitotic 之前建立。
- **涉及页面**: [[opc_regional_patterning_human_fetal]], [[cop_committed_oligodendrocyte_precursor_human]], [[oligodendrocyte]], [[glioblast]], [[pre_opc_early_gliogenic]], [[regional_glial_identity_retention_human_fetal]]
- **来源**: [Braun 2023, Science, 10.1126/science.adf1226]；[Zeisel 2018, Cell, 10.1016/j.cell.2018.06.021]；[La Manno 2021, Nature, 10.1038/s41586-021-03775-x]
- **Evidence**: Tier 3（跨物种 + 跨发育时期的图谱对比：小鼠侧为 P12–30 成年/近成年与 E12–E16 胚胎，人侧为 5.5–14 p.c.w. 第一孕期；两侧均未做区域等细胞数重采样，且人侧粗解剖跨神经解剖边界）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按「衰减 vs 丢失」措辞分层**——人胎脑页写「区域身份在 OPC 中**保留**并在 COP **衰减**（非抹除）」，小鼠页保留「committed 后丢失、区域身份以记忆形式残存于 MOL」。不得用其一覆盖另一方：物种（人 vs 鼠）、时期（第一孕期 vs 近成年）与采样（粗解剖 vs 显微解剖）三轴均不同。消解需：① 人胎脑 OPC 区域 TF 的蛋白层（FOXG1/EN1/HOXD3）原位验证；② 小鼠与人同时期（相当 5.5–14 p.c.w.）等深度等细胞数的区域重聚类；③ 明确区分「区域身份」的两个读出轴——TF 表达（人侧）vs 分类器可回收性（鼠侧）。

### 15. 人胎儿『COP 世系停滞、5.5–14 p.c.w. 无成熟少突胶质细胞』vs 小鼠图谱 OPC→COP→NFOL→MOL 四段离散且近成年期仍存 NFOL
- **矛盾点**: Braun 2023 在人胎脑 5.5–14 p.c.w. 窗口内观察到 `ENPP6+ MAG+` COP 累积、却**无 `MOG/MBP/MOBP` 成熟少突胶质细胞**，判为**世系停滞（lineage-arrested）**，并提出 COP 可能存在**非髓鞘化功能**（假说）。Zeisel 2018 在小鼠 P12–30 报告 OPC→COP→NFOL→MOL 的**离散四段**，且成年期仍保留 NFOL 离散簇；Lake 2018 成人人脑则以连续中间态 iOli 呈现。三条陈述对「少突谱系分段性与成熟推进」的时间学不一致。
- **涉及页面**: [[cop_committed_oligodendrocyte_precursor_human]], [[opc_regional_patterning_human_fetal]], [[oligodendrocyte]], [[immature_oligodendrocyte_ioli]]
- **来源**: [Braun 2023, Science, 10.1126/science.adf1226]；[Zeisel 2018, Cell, 10.1016/j.cell.2018.06.021]；[Lake 2018, Nat Biotechnol, 10.1038/nbt.4038]
- **Evidence**: Tier 4（Braun 自陈 13–14 p.c.w. 覆盖不全、14 p.c.w. 仅 1 例丘脑标本；且窗口止于 14 p.c.w.，髓鞘化在人类本就晚于此）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存并加窗口限定**——Braun 侧一律写「**限于 5.5–14 p.c.w.** 未见成熟少突」，不得外推为「人胎脑不髓鞘化」；小鼠侧保留四段离散叙述。潜在的**非时间冲突**解释：人类髓鞘化起始晚于 14 p.c.w.，故「停滞」可能是**窗口截断**而非生物学停滞。消解需：① >14 p.c.w.（第二孕期）人胎脑的连续采样，标定 MOL 出现时点；② `MOG`/`MBP` 蛋白层（IHC）确认；③ COP 非髓鞘化功能（代谢/轴突互作）的扰动实验；④ 人 `BMPER`（BMP 拮抗）功能实验以检验其对分化速率的调控假说。

### 16. 类群 `MAG+` 的成熟语义：COP 阶段即已阳性 vs 「`MAG` = 成熟髓鞘化少突」的常规读法
- **矛盾点**: 常规注释把 `MAG`（myelin-associated glycoprotein）当作成熟/髓鞘化少突胶质细胞的标志；Braun 2023 的人胎脑数据中 `MAG` 与 `ENPP6` 共同在 **COP（committed oligodendrocyte precursor）** 即达阳性，而 `MOG`/`MBP`/`MOBP` 仍阴。若沿用「`MAG+` = 成熟」的默认读法，会把整群 COP 系统性误注为 MOL。
- **涉及页面**: [[cop_committed_oligodendrocyte_precursor_human]], [[oligodendrocyte]]
- **来源**: [Braun 2023, Science, 10.1126/science.adf1226]；[Zeisel 2018, Cell, 10.1016/j.cell.2018.06.021]
- **Evidence**: Tier 3（单篇一手文献内部的 marker 时相与常规注释语义冲突；作者未就此给出 marker 层级表）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **以「marker 时相层级」替代单基因判型**——在发育窗口内，`MAG` 只可读作**少突谱系承诺（COP 及以上）**的标志，**不可**读作成熟；成熟判定须以 `MOG`/`MBP`/`MOBP` 三联阴性/阳性为界。任何页面凡提 `MAG+` 必须注明发育窗口与该限制。消解需 `MAG` 转录本与蛋白在不同 stage（OPC/COP/MOL）的定量对照。

### 17. 人肝 EPCAM+ 区室内部：离体「TROP2int 富集」vs 组织「KRT19high 真实占比更高」——簇比例不能读作组织丰度
- **矛盾点**: 同一篇文献内两处陈述的方向相反。[Aizarani 2019] 在同一图谱中把 EPCAM⁺ 区室刻画为以 `TROP2int KRT19low/−` 为主（中央簇 1,2,5,6,7），同时又指出**成熟胆管细胞需剧烈消化**，故解离方案「很可能富集 TROP2int KRT19low/− 幼稚胆管细胞」，**真实 KRT19high 组织占比应高于观测值**。即：观测簇比例（TROP2int 主导）与作者自陈的组织真实占比（TROP2high/KRT19high 被低估）**不能同时按字面读作丰度**。
- **涉及页面**: [[epcam_trop2int_bipotent_progenitor]], [[cholangiocyte_epcam_krt19_high]], [[cholangiocyte_cxcl8_mmp7_subset]], [[epcam_trop2low_hepatocyte_biased]], [[aizarani2019_human_liver_atlas]]
- **来源**: [Aizarani 2019, Nature, 10.1038/s41586-019-1373-2]
- **Evidence**: Tier 4（作者自陈的取样式 caveat；未做实验验证，亦无组织原位定量对照；且 EPCAM⁺ 与内皮区室均经**富集分选**，非无偏抽样）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按「观测组成 vs 组织丰度」分轴记账**——所有 TROP2 三极页面的比例陈述必须标注为「**enrichment-sorted mCEL-Seq2 观测组成**」，禁止当作组织占比；`KRT19high` 侧一律注明「被剧烈消化步骤系统性低估」。任何跨文献比较须先确认对方是否使用同样的富集分选与消化强度。消解需：① 以组织原位（RNAscope/IHC，如 KRT19/CFTR/TROP2 三标）直接定量 TROP2 三极的**组织占比**；② 用温和酶解 + 机械解离对照剧烈消化，量化 KRT19high 回收率；③ 报告各簇的**绝对细胞计数与每样本比例**（含协变量分层），而非仅 UMAP 簇大小。

### 18. `ACKR1+` 内皮状态：肝硬化瘢痕 EC（CD34+PLVAP+，肝）vs 直肠癌 TNT 后 HEV-like EC（SELP/SELE/IL33/MADCAM1+）——同一招募母题、两套共标 panel
- **矛盾点**: 两篇一手文献都把 `ACKR1`（DARC）当作**白细胞招募型内皮**的核心标记，但共标 panel、组织与疾病语境互不重合。[Ramachandran 2019] 的 SAEndo(2)/`Endo(7)`（[[saendo2_immunomodulatory_ackr1_scar]]）以 **`CD34+ PLVAP+ ACKR1+`** 定义，出现在**人肝硬化** CD45− NPC 分选组分、**瘢痕区限制**，携带「immunomodulatory metagene (signature B)」，功能上以**流式粘附实验**证明 ACKR1 依赖的白细胞跨内皮迁移（ACKR1 knockdown 可减弱）。[Gao 2025] 的 `Endo-ACKR1`（[[endothelial_ackr1_hev_like]]）以 **`ACKR1/SELP/SELE/IL33/MADCAM1+`、`-CHST4`** 定义，出现在**直肠癌（LARC）新辅助治疗（TNT）后**肿瘤，频率与 [[cd8_t_tem_ifng]] 正相关。**`ACKR1+` 共享，但 `PLVAP/CD34` 与 `SELP/SELE/MADCAM1/IL33` 两套 panel 无交集**，且一为瘢痕（纤维化）一为肿瘤治疗后。
- **涉及页面**: [[saendo2_immunomodulatory_ackr1_scar]], [[saendo1_profibrogenic_plvap_vwa1_scar]], [[endothelial_ackr1_hev_like]], [[endothelial_cell]]
- **来源**: [Ramachandran 2019, Nature, 10.1038/s41586-019-1631-3]；[Gao 2025, Cancer Cell, 10.1016/j.ccell.2025.10.008]
- **Evidence**: Tier 3（两篇一手文献的器官/疾病语境不同；两侧均未做跨语境 ACKR1+ EC 的直接比对，也均未给出 ACKR1 蛋白定量对照）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按器官+疾病锚定共标 panel，禁止合并为同一 `cell_state`**——肝侧一律以 `CD34+ PLVAP+ ACKR1+` + 瘢痕定位 + Signature B 判型；直肠侧一律以 `ACKR1/SELP/SELE/IL33/MADCAM1` + `-CHST4` + TNT 后肿瘤定位判型。`ACKR1` 单独阳性**既不是肝硬化瘢痕 EC 的充分条件，也不是 HEV-like EC 的充分条件**。两页均须显式声明该区别（已写入两页 `Distinguishing`）。消解需：① 肝与直肠标本的 `ACKR1` + `PLVAP` + `CD34` + `SELE/SELP` 多重 IF 共染，检查两套 panel 是否在任一常见于同一细胞；② `ACKR1` 蛋白定量（DARC 抗体，两篇均已使用）在两类组织的直接比较；③ 单细胞层面把两套数据投入同一 embedding 或做 CCA，检验是否存在共享的「ACKR1-high recruitment EC」超状态。

### 19. `RGS5+` 肝星状细胞：非患病肝图谱的「stellate cell / myofibroblast」合性标签 vs 肝硬化图谱的 `RGS5+` 稳态 HSC 明确缺席于纤维化生态位（**非冲突，为部分消解**）
- **矛盾点（实为层级补全，非方向相反）**: [Aizarani 2019] 在**非患病**肝（[[aizarani2019_human_liver_atlas]]）把间充质谱系解析为 **单一复合标签「hepatic stellate cell / myofibroblast」**，并自陈**静息 vs 激活未分辨**（该页 Notes 已把此点列为「待后续疾病肝图谱继承」）。[Ramachandran 2019] 在**肝硬化**肝供体上补上该划分：`Mes(2)` = **`RGS5+ IGFBP5+ ADAMTS1+ GEM+`** 稳态 HSC，**明确缺席于纤维化生态位**（[[hsc_rgs5_homeostatic_scar_excluded]]）；`Mes(3)` = **`PDGFRA+ COL1A1hi COL1A2hi COL3A1hi TIMP1+`** SAMes（[[sames_scar_associated_mesenchymal_pdgfra]]），且 **`HSC → SAMes` 假时空 + RNA velocity** 轨迹上 `RGS5/IGFBP5/ADAMTS1/GEM` **下调**。二者**方向一致**（都指向「稳态程序在纤维化中被熄灭」），但两篇的**标记层级与命名体系不同**：Aizarani 以 `COL1A1/ACTA2/DES` 门控并明确说这**不是**激活判据；Ramachandran 以 `RGS5` 程序 + 瘢痕定位判定稳态/瘢痕之分，`ACTA2` 不是本页判别轴。
- **涉及页面**: [[hepatic_stellate_cell]], [[hsc_rgs5_homeostatic_scar_excluded]], [[sames_scar_associated_mesenchymal_pdgfra]], [[aizarani2019_human_liver_atlas]], [[human_cirrhotic_liver_cd45_npc_ramachandran2019]]
- **来源**: [Aizarani 2019, Nature, 10.1038/s41586-019-1373-2]；[Ramachandran 2019, Nature, 10.1038/s41586-019-1631-3]
- **Evidence**: Tier 4（两侧**样本语境不同**：非患病切除边缘 vs 肝硬化肝；平台不同：mCEL-Seq2 vs 10x 3'；且「缺席于瘢痕」是**分选组分内的缺席**，不等于器官内缺席）
- **状态**: partially_resolved
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **以「两套判据并行、按语境取用」措辞锚定**——非患病肝语境继续用 Aizarani 复合标签 `COL1A1/ACTA2/DES`（且**不得**把 `ACTA2` 读作激活/纤维化判据）；肝硬化语境用 Ramachandran 的 `RGS5` 程序 vs `COL1A1/TIMP1` 双极。**禁止**把 `ACTA2` 或 `RGS5` 单基因跨语境搬运。`parent` 链已按此设置：`hsc_rgs5_homeostatic_scar_excluded.parent = hepatic_stellate_cell`，`sames_scar_associated_mesenchymal_pdgfra.parent = fibroblast`。消解需：① 同一份肝硬化标本中，**瘢痕外（结节内）**是否仍有 `RGS5+` 细胞——本文报告的缺席限于**纤维化生态位/分选组分**，不是器官内；② `RGS5` 蛋白（IF/IHC）在肝硬化 vs 非患病肝的定量；③ `ACTA2` 与 `RGS5` 共染，检验「ACTA2+ 且 RGS5+」的中间态是否存在。

### 20. 肝 LAM 的「成纤维细胞招募」假说 vs「脂质驱动」结论：同一篇论文内部的机制张力（Guilliams 2022）
- **矛盾点**: 同一篇论文给出两条互相牵制的 LAM 定位机制陈述。① 小鼠 Western-diet NASH（24–36 wk）中，**`Ccl2+ Cd44+ Vcam1+` 成纤维细胞在脂肪变性区域门管区周围富集**，被表述为**候选的 LAM 招募生态位**（[[hepatic_bileduct_fibroblast_clic5_reln]]）；② 但同一研究的 **Differential NicheNet 分析未发现任何保守的 LAM 特异性配体–受体对**，且体外用 **乙酰化 LDL（ac-LDL）+ CSF1** 即可在小鼠骨髓单核细胞中诱导 LAM 基因程序，作者据此判定 LAM 诱导为**脂质驱动、非生态位接触驱动**（[[lam_lipid_driven_induction_acetylated_ldl]]）。若诱导是纯脂质的，则 `Ccl2+` 成纤维细胞的招募作用缺少机制支撑；反之若招募成立，则「无 LAM 特异 LR 对」的阴性结果需要解释。
- **涉及页面**: [[hepatic_bileduct_fibroblast_clic5_reln]], [[lam_bile_duct_gpnmb_trem2_spp1]], [[lam_lipid_driven_induction_acetylated_ldl]]
- **来源**: [Guilliams 2022, Cell, 10.1016/j.cell.2021.12.018]
- **Evidence**: Tier 4（同篇内部的假说 vs 阴性结果；Differential NicheNet 为计算推断，ac-LDL 为体外实验；未做 LAM 招募的体内阻断实验，作者自陈 bile-duct LAM 的功能角色尚待定义）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、分别标注证据类型**——成纤维细胞页一律把 `Ccl2+ Cd44+ Vcam1+` 富集写为「**位置相关性 + 候选招募生态位（预测）**」，不得写成已证明的招募机制；LAM 页与脂质诱导 feature 页保留「无保守 LAM 特异 LR 对 + ac-LDL 可诱导」。两者**不互相删除**：脂质可能是诱导信号、趋化因子可能是定位/维持信号，二者在逻辑上不互斥。消解需：① 体内阻断 `CCL2`–`CCR2` 后量化 LAM 数量与定位（当前无此实验）；② 在 ac-LDL 诱导体系中加入/去除 `CCL2`、`VCAM1` 组分，检验其是否影响 LAM 基因程序；③ 报告人类稳态/脂肪变性肝中该成纤维亚群与 LAM 的空间共定位定量（MICS/Visium）。

### 21. `KC2` / `B cell2` 簇的解释：既往文献的「第二个 Kupffer 细胞群体」vs Guilliams 2022 的 LSEC 双体判定
- **矛盾点**: 既往研究报告存在第二个 Kupffer 细胞群体（`KC2`）及相关 `B cell2` 簇，与 [[kupffer_cell_cd163_vsig4]] 所记「Kupffer 区室在非患病肝中呈**异质性**、存在多个亚群」的早期读法相呼应；[Guilliams 2022] 的重分析判定这两个簇为 **LSEC 双体（doublet）**——共表达 `CD206/ESAM/CD26/CD31/CD38`（全部为 LSEC 标记）且**无任何独特 DEG**，结论是肝内**只有唯一一个真正的 Kupffer 细胞群体**（`VSIG4+ FOLR2+ CD5L+ CXCL13+`）。这是对本库既有「Kupffer 异质性 / 内皮共享程序」记录方向的实质性挑战。
- **涉及页面**: [[kupffer_cell_cd163_vsig4]], [[kc2_lsec_doublet_artifact_b_cell2]], [[kupffer_cell_timd4_marco_fibrosis_loss]]
- **来源**: [Guilliams 2022, Cell, 10.1016/j.cell.2021.12.018]；[Aizarani 2019, Nature, 10.1038/s41586-019-1373-2]
- **Evidence**: Tier 3（Guilliams 侧为重新聚类 + DEG 检验的阴性证据：无独特 DEG；Aizarani 侧为 mCEL-Seq2 板上法、无 doublet 专项校正，且其「内皮–Kupffer 共享通路」已被列入既有台账第 19 条之外的单独记录）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按「候选亚群 vs 已判定伪影」分层标注**——[[kupffer_cell_cd163_vsig4]] 保留其早期的「异质性 + 与内皮共享通路」原始记录（带其自身 [r1]），不得删改；同时任何新建的 Kupffer 亚群页都必须先通过 `KC2` 检查：若某簇的独有特征是 `CD206/ESAM/CD26/CD31/CD38` 类 LSEC 标记而无独特 DEG，则应判为 LSEC 双体而非 Kupffer 亚群。[[kupffer_cell_monocyte_derived_timd4_neg]]（`TIMD4−` moKC）与该冲突无关——它由 `TIMD4`/`MARCO` 判别并有疾病上下文支撑，**不可**用本冲突将其一并否定。消解需：① 在独立数据集中以 `CD31`/`ESAM` 蛋白通道 + 双体检测（scrublet/DoubletFinder/AMULET）复核既往 `KC2` 簇；② 以 `VSIG4` 蛋白 + 原位（MICS/confocal）确认所谓「第二群体」是否含有真正的 `VSIG4+ CD45+` 完整细胞。

### 22. 人肝基质细胞的可回收性：snRNA-seq「未见」vs MICS 蛋白成像「可见」（DESMIN+ 门管区成纤维细胞）
- **矛盾点**: 同一篇论文内部，人类肝基质区室出现两种互不兼容的可观测性。① snRNA-seq（19 例活检）**未回收**门管区 DESMIN+ 成纤维细胞，作者自陈人类基质细胞**仅由 snRNA-seq 获得、未获得其表面标记**、小成纤维细胞亚群被**欠采样**（[[hepatic_portal_fibroblast_desmin_human]]）；② 同一队列的 **MACSima 循环蛋白成像（100-plex）** 却直接显示出门管区 `DESMIN+` 成纤维细胞。即「测序口径的缺席」与「成像口径的存在」直接张力，且人类星状细胞**未获得表面标记**被作者列为关键限制。
- **涉及页面**: [[hepatic_portal_fibroblast_desmin_human]], [[hepatic_bileduct_fibroblast_clic5_reln]], [[hepatic_stellate_cell]], [[mics_macsima_cyclic_protein_imaging]]
- **来源**: [Guilliams 2022, Cell, 10.1016/j.cell.2021.12.018]；[Aizarani 2019, Nature, 10.1038/s41586-019-1373-2]
- **Evidence**: Tier 4（作者自陈的取样式限制：人类基质仅 snRNA-seq、无 CITE-seq 表面标记、小亚群欠采样；且 MICS 为 100-plex 人 panel，`DESMIN` 之外的可判别共标覆盖不全）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **「snRNA-seq 缺席 ≠ 细胞不存在」为强制措辞**——`hepatic_portal_fibroblast_desmin_human` 页把自身定义为 **assay-recovery 发现**（MICS-only），并明确声明不得以人类 snRNA-seq 阴性结果作为该细胞不存在的证据；[[hepatic_stellate_cell]] 页已记的「人类 HSC 静息 vs 激活未分辨」限制与此叠加，故**不得**将 MICS 的 `DESMIN+` 直接读作「激活态 HSC」或「门管区成纤维细胞 = HSC」。同时禁止跨物种搬运：小鼠门管区/胆管成纤维细胞以 `Clic5`/`Reln` vs `Mfap4`/`Svep1`（转录层面）判别，`DESMIN` 并非小鼠侧的判别轴。消解需：① 人类肝基质亚群的表面标记筛选（CITE-seq 或流式表面 panel）；② 人肝门管区/中央静脉区的多重 IF（`DESMIN` + `COL1A1` + `ACTA2` + `CD45`) 定位与计数；③ 建立人类基质细胞（含 HSC 与门管区成纤维细胞）的转录–蛋白对应表。

### 25. `GPNMB+ SPP1+` 巨噬程序：衰老肺 AM vs 肝 LAM / 瘢痕 SAMΦ / 肿瘤 TAM——同一程序在四种语境下被独立回收，细胞身份不可合并
- **矛盾点**: [Angelidis 2019] 在小鼠肺中把肺泡巨噬细胞的**年龄获得态**定义为 `lo:Ear1/lo:Ear2` × `+Spp1/+Gpnmb/+Mfge8`（+ `+Cebpb`），并把它描述为「**repair-efferocytosis 态**」（[[alveolar_macrophage_aged_gpnmb_spp1]]、[[aged_alveolar_macrophage_gpnmb_spp1_ear_loss]]）。该 `GPNMB/SPP1` 程序与既有三个**器官/疾病各异**的巨噬页面**表面重叠**：① [[lam_bile_duct_gpnmb_trem2_spp1]]（肝 LAM：`GPNMB+ TREM2+ SPP1+ CD207−`，胆管周围，**`TREM2+`**，由乙酰化 LDL 体外可诱导 / 脂质驱动）；② [[samphi_scar_associated_macrophage_trem2_cd9]]（肝硬化 SAMΦ：`TREM2+ CD9+ CD163+ TIMD4− SPP1+ IL1B+`，**瘢痕区限制**，单核来源，促纤维化）；③ [[macro_spp1_trem2_suppressive_tnbc]] / [[spp1_macrophage]]（肿瘤 TAM：`SPP1+ TREM2+ FN1+ C3+`，免疫抑制读数、治疗响应预测）。四者的**`Trem2` 极性不同**（肝/肿瘤页明确 `TREM2+`；Angelidis 未把 `Trem2` 列为 AM 年龄 DE 锚点）、**器官不同**（肺 vs 肝 vs 乳腺/泛癌）、**轴不同**（生理性衰老 vs NASH 脂肪变 vs 肝硬化 vs 肿瘤微环境）、**诱导机制不同**（衰老 vs ac-LDL 脂质 vs 单核招募 vs TME），且**无任一篇做过跨器官的直接比对**。若按「`GPNMB+ SPP1+` = 同一细胞类型」合并，会把四个不同语境下的实体系统性误读。
- **涉及页面**: [[alveolar_macrophage_aged_gpnmb_spp1]], [[lam_bile_duct_gpnmb_trem2_spp1]], [[samphi_scar_associated_macrophage_trem2_cd9]], [[macro_spp1_trem2_suppressive_tnbc]], [[spp1_macrophage]], [[angelidis2019_aging_mouse_lung_dropseq_proteomics]]
- **来源**: [Angelidis 2019, Nature Communications, 10.1038/s41467-019-08831-9]；[Guilliams 2022, Cell, 10.1016/j.cell.2021.12.018]；[Ramachandran 2019, Nature, 10.1038/s41586-019-1631-3]；[Zhang 2021, Cancer Cell, 10.1016/j.ccell.2021.09.010]
- **Evidence**: Tier 3（四篇一手文献的**物种、器官、疾病语境、平台**互不重合：小鼠 Drop-seq 全肺 vs 小鼠 scRNA/snRNA + Visium/MICS vs 人 10x 3′ CD45+ 分选 vs 人 10x 5′ + scTCR；且**无任一侧做过跨器官 CCA/整合或交叉门控验证**；Angelidis 侧更无蛋白层证据）
- **状态**: active
- **分类**: biological
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按「器官 + 语境 + 判别轴」三重锚定，禁止合并为同一 `cell_state`**——肺侧一律以 `lo:Ear1/lo:Ear2` + `+Cebpb` + 年龄轴（3 mo vs 24 mo）判型，且**必须**标注为转录组单层证据、无 `Trem2` 判别、无蛋白验证；肝 LAM 侧以 `+GPNMB +TREM2 +SPP1 -CD207` + 胆管周围定位 + ac-LDL 可诱导；肝 SAMΦ 侧以 `+TREM2 +CD9 +CD163 -TIMD4` + 瘢痕定位；肿瘤侧以免疫抑制/Pi 读数。**`GPNMB+ SPP1+` 单程序不具判别力**（四页均已写入 `Distinguishing`），任何页面凡提该程序必须写明器官与语境。本冲突与既有条目 21（`KC2` 双体）、条目 20（LAM 招募 vs 脂质驱动）**不互相覆盖**。消解需：① 在小鼠/人肺与肝数据上做**联合 embedding 或 CCA**，检验 `Gpnmb/Spp1` 高巨噬是否存在跨器官共享的「脂质/瘢痕相关超状态」；② `TREM2` 与 `GPNMB` 蛋白层（流式/IHC）在衰老肺 AM 上的定量——若衰老 AM 亦为 `TREM2+`，则「`Trem2` 极性差异」这一判别轴失效，须改以 `Ear` 家族与年龄轴锚定；③ 衰老肺 AM 的 `Mfge8` 依赖胞葬功能实验（区分「修复增强」与「负荷代偿」两种读法）；④ 小鼠 `Ear1/Ear2` 与人 `RNASE2/RNASE3` 的同源关系核实（当前无一一对应直系同源，禁止跨物种搬运）。

### 24. 小鼠肺 lipofibroblast 的存在性与 `Col14a1-low` 判别：Angelidis 2019（衰老共轴伙伴）vs Travaglini 2020「lipofibroblast 为人特异」
- **矛盾点**: [Angelidis 2019] 在小鼠肺（3 mo vs 24 mo）中把 **lipofibroblast 作为胆固醇生物合成共衰老伙伴**——与 [[at2_quiescent_wif1_hhip]] 之外**唯一**出现该通路年龄上调的细胞类型，构成 [[at2_lipofibroblast_cholesterol_coaging_axis]]；并给出操作性判别：**间质成纤维细胞与 mesothelium 为 `Col14a1+ Dcn+`，lipofibroblast 为 `Col14a1-low`**。而 [[lipofibroblast_human_lung]] 记录 [Travaglini 2020] 的判定：**lipofibroblast 为「人特异」类型**（homo sapiens only），小鼠侧脂质处理节目**并入肺泡成纤维细胞/肌成纤维细胞**，并被归入 [[human_lung_types_mouse_evolution_divergence]] 的「Type 3 表达模式切换」——即小鼠**无对应簇**。同一术语在一篇文中被当作小鼠可注释类型、另一篇判定为不存在于小鼠。
- **涉及页面**: [[at2_aged_high_cholesterol_lipid_loaded]], [[lipofibroblast_human_lung]], [[at2_lipofibroblast_cholesterol_coaging_axis]], [[angelidis2019_aging_mouse_lung_dropseq_proteomics]]
- **来源**: [Angelidis 2019, Nature Communications, 10.1038/s41467-019-08831-9]；[Travaglini 2020, Nature, 10.1038/s41586-020-2922-4]
- **Evidence**: Tier 3（两篇一手文献的**物种/平台/通量**均不同：小鼠 Drop-seq 全肺 ~14.8k cells vs 人 10x 3′ 65,662 cells + Smart-seq2 9,404 cells；两侧的「lipofibroblast」定义轴不同——Angelidis 以**胆固醇生物合成 + `Col14a1-low`** 定位，Travaglini 以 **`PLIN2+ APOE+` 脂质处理节目**定位；两侧均未做小鼠 `Plin2/Apoe` 对照门控）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按「物种 + 定义轴」双限定**——小鼠侧一律写「Angelidis 2019 的 `Col14a1-low` 胆固醇共衰老基质群体」（且注明该术语为**小鼠语境**、基于转录推断，无脂滴形态学/视黄酸功能验证）；人侧一律写「Travaglini 2020 的 `PLIN2+ APOE+` 人特异 lipofibroblast」。**禁止**用小鼠 `Col14a1-low` 判别去注释人 lipofibroblast，也**禁止**用「人特异」结论否证小鼠该群体的存在。二者可能测的是同一生物学对象的不同定义轴（分子定义 vs 程序整合），也可能是真实物种差异——当前不可判定。消解需：① 在小鼠数据中直接检查 `Plin2`/`Apoe` 共表达与 `Col14a1` 的关系，确认 Angelidis 的 `Col14a1-low` 群是否即 Travaglini 定义的 lipofibroblast 同源物；② 小鼠肺 `PLIN2` 蛋白 IHC + BODIPY/Oil-Red 脂滴形态学；③ 人肺中检验 `COL14A1-low` 是否也是 `PLIN2+ APOE+` 型的特征。

### 23. 人肝 `ACTA2+` 间充质细胞的归属：非患病肝图谱「stellate cell / myofibroblast」合性标签 vs 配对 sc/sn 图谱的 HSC / 成纤维细胞 / VSMC 三分
- **矛盾点**: [Aizarani 2019] 在**非患病**人肝（[[aizarani2019_human_liver_atlas]]）把间充质谱系压成**单一复合标签「hepatic stellate cell / myofibroblast」**，门控为 `COL1A1/DCN/ACTA2/DES`，并自陈**静息 vs 激活未分辨**（见本台账第 19 条）。[Andrews 2022] 在**配对 scRNA-seq + snRNA-seq**（4 例神经学正常移植供体，[[andrews2022_human_liver_paired_sc_sn_rna_atlas]]）上把同一区室拆为三段：**HSC**（Mes1/Mes5，`RBP1+ LRAT+ PDE3B+ HGF+`，~70% 间充质核）、**成纤维细胞**（Mes2 `AOX1+ PDE3D+ PDE4D+ TGFB1+ TGFBR2+`；Mes4 `ACTA2+ SPARC+ TAGLN+ COL1A1+ TIMP1+`）、**VSMC**（Mes3 `ACTA2+ MYL9+ TAGLN+`，**无胶原/HSC 基因**；Mes6 `CNN2+ MYL9+ TAGLN+ ACTA2+` fibrogenic contractile）。矛盾焦点：`ACTA2+` 群在 Aizarani 侧被读作 myofibroblast 候选（即 HSC 的激活臂），在 Andrews 侧被判为 **VSMC 而非活化 HSC**，并以 FACS 小鼠（健康/四氯化碳急性与慢性）跨物种相关性锚定（Mes1↔HSC、Mes2/Mes4↔fibroblast、**Mes3/Mes6↔VSMC**）。此外两篇的 DCN/COL1A1 与 RBP1/LRAT 门控**互不覆盖**：Aizarani 的 `COL1A1+ DCN+ ACTA2+ DES+` 门控若单独套用到 Andrews 数据，会同时命中 Mes1/Mes4/Mes6 三个不同细胞类型。
- **涉及页面**: [[hepatic_stellate_cell]], [[smooth_muscle_cell]], [[aizarani2019_human_liver_atlas]], [[andrews2022_human_liver_paired_sc_sn_rna_atlas]], [[hsc_rgs5_homeostatic_scar_excluded]], [[sames_scar_associated_mesenchymal_pdgfra]]
- **来源**: [Aizarani 2019, Nature, 10.1038/s41586-019-1373-2]；[Andrews 2022, Hepatology Communications, 10.1002/hep4.1854]
- **Evidence**: Tier 4（两侧**语境与判型体系不同**：Aizarani 为肿瘤切除边缘 mCEL-Seq2 + EPCAM/内皮富集分选、无疾病臂；Andrews 为神经学正常移植供体 caudate lobe 的配对 10x sc+sn，且**多数间充质 DE 基因仅在 snRNA-seq 达显著**；Aizarani 侧从未做过 `RBP1/LRAT/PDE3B` 门控，故"ACTA2+ 即激活 HSC"并非其明确主张而是标签外推）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按"标签粒度"与"门控面板"锚定**——(i) 非患病肝继续保留 Aizarani 的复合标签与 `COL1A1/DCN/ACTA2/DES` 门控，并沿用第 19 条规则：**`ACTA2` 不得单独读作激活/纤维化判据**；(ii) Andrews 侧一律以三面板区分：HSC = `RBP1+ LRAT+ PDE3B+ HGF+`、成纤维细胞 = `AOX1+ PDE3D+ PDE4D+ TGFB1+`（Mes2）或 `SPARC+ TIMP1+ COL1A1+`（Mes4）、VSMC = `MYL9+ TAGLN+` 且**无胶原/HSC 基因**（Mes3/Mes6）；(iii) **禁止**把 `ACTA2+` 群跨文献统一称为 myofibroblast 或活化 HSC。消解需：① 在同一份人肝标本上做 `RBP1/LRAT`（HSC）、`AOX1/PDE3D`（成纤维细胞）、`MYH11/MYL9`（VSMC）与 `ACTA2` 的多重 IF 共染，检验三类是否在 `ACTA2` 通道上真实可分；② 人类间充质亚群的**表面标记**筛选（CITE-seq 或流式表面 panel；Guilliams 侧已自陈人类 HSC 未获表面标记，见第 22 条）；③ snRNA-seq 侧"DE 基因仅在核达显著"是否由基因长度偏置驱动（见 [[hepatocyte_zonation_technology_discordance_interzonal]]）需按基因长度分层复算。

### 24. 人肝胆管谱系「双潜能祖细胞」的判型体系：TROP2^int 梯度祖细胞 vs ANPEP/CD133+ NOTCH2-模块 Chol-1
- **矛盾点**: [Aizarani 2019] 把 EPCAM+ 区室刻画为一条 **TROP2 连续梯度**，双潜能分叉点锚在 **`TROP2^int KRT19^low/−`**（`+HES1 +PROX1 +SFRP5 +FGFR2 +FGFR3`）的中央簇（clusters 1,2,5,6,7，[[epcam_trop2int_bipotent_progenitor]]）。[Andrews 2022] 在配对 sc/sn 图谱中提出的是 **Chol-1**（`ANPEP/CD133+ FGFR3+ SOX9+ POU5F1+ FOXO3+ GATA6+ RUNX2+ SOX6+`，**NOTCH2 模块 NOTCH2/RBPJ/MAML2-4 富集**，缺成熟胆管 marker，**621 nuclei vs 134 cells**，Visium + IHC 定位于胆管）——**该图谱完全未使用 TROP2 框架**。两者对"人肝双潜能祖细胞"给出两套**互不重叠的 marker 面板**（TROP2 梯度 vs ANPEP/NOTCH2 模块），且**共同 marker 仅 `FGFR3/SOX9`**；Aizarani 侧主张"此前无原位证据"的连续体，Andrews 侧则明确称**该祖细胞状态此前只在体外被观察到**。
- **涉及页面**: [[epcam_trop2int_bipotent_progenitor]], [[cholangiocyte_bipotent_progenitor_anpep_notch2]], [[cholangiocyte_epcam_krt19_high]], [[cholangiocyte_bipotent_progenitor_branching_pseudotime]], [[aizarani2019_human_liver_atlas]], [[andrews2022_human_liver_paired_sc_sn_rna_atlas]]
- **来源**: [Aizarani 2019, Nature, 10.1038/s41586-019-1373-2]；[Andrews 2022, Hepatology Communications, 10.1002/hep4.1854]
- **Evidence**: Tier 3（两篇一手文献的**平台、判型体系与采样设计不同**：mCEL-Seq2 + EPCAM 富集分选 vs 配对 10x sc/sn 无富集；且 Andrews 侧给出 `scmap-cell` 投影结果——投影到既往 scRNA-seq 参考**只回收 Chol-4 与 Chol-1**，说明两套体系之间不可互投）
- **状态**: active
- **分类**: technical
- **创建时间**: 2026-12-16
- **消解路径**: **两说并存、按数据集与 marker 面板锚定，禁止合并为同一 cell_identity**——Aizarani 侧一律以 `TACSTD2(TROP2)^int` + `KRT19^low/−` + `FGFR2/FGFR3/SFRP5/HES1/PROX1` 判型，且其比例陈述受第 17 条约束（富集分选观测组成 ≠ 组织丰度）；Andrews 侧一律以 `ANPEP(CD133)+ NOTCH2/RBPJ/MAML+` + 胆管定位判型。**`FGFR3`/`SOX9` 共享不足以判定同一实体**。另注：两侧的"祖细胞"主张均为**表达/定位相关性**，Andrews 侧的 Slingshot/diffusion 分支**无 RNA velocity 或谱系条码的方向性证据**。消解需：① 在同一份人肝标本上做 `TROP2` + `ANPEP/CD133` + `NOTCH2` 多重 IF，检验两套面板是否落在同一细胞；② 把两侧数据投入同一 embedding / CCA 并做 marker 共表达定量；③ `ANPEP` 与 `TACSTD2` 的蛋白层共染定量（当前 Aizarani 侧仅有 TROP2 IHC、Andrews 侧 `ANPEP` 仅有转录本 + 胆管定位 IHC）。

## 已解决矛盾
_(暂无记录)_

## 格式

- **矛盾点**: 描述具体的不一致之处
- **涉及页面**: [[page1]], [[page2]]
- **来源**: [paper1], [paper2]
- **Evidence**: Tier 1 到 Tier 5
- **状态**: active / resolved / partially_resolved
- **分类**: technical / biological / unknown
- **创建时间**: YYYY-MM-DD
- **消解路径**: 细化实体定义 / 触发研究 / 等待新数据
