---
id: oligodendrocyte_progenitor_ad_opc1_mathys
type: cell_identity
granularity: cell_state
title: AD-Associated Oligodendrocyte Progenitor Subpopulation Opc1 (VCAN+; neuronal/necrotic-death signature)
aliases: [Opc1, AD-associated OPC Opc1, Opc-1, VCAN+ OPC (AD)]
cl_id: CL:0002086
parent: oligodendrocyte
confused_with: [oligodendrocyte_ad_stress_oli0_cryab_qdpr, oligodendrocyte, cerebellar_opc_oraov1_lrp6, immature_oligodendrocyte_ioli]
core_signature:
  rna:
    pos: [VCAN]
---

# AD-Associated Oligodendrocyte Progenitor Subpopulation Opc1

> 阿尔茨海默病（AD）**背外侧前额叶（BA10）** 核转录组中 `VCAN` 界定的 **OPC 区室**（本文共 3 个 Opc 亚群）里的 **AD 富集亚群**：其特征不是髓鞘程序，而是**神经元 / 坏死性死亡（neuronal / necrotic death）相关标志** —— 与「OPC 对**濒死神经元**的响应」一致，而非「OPC 自身大量死亡」。

## Contexts

### Homo sapiens · Prefrontal cortex (AD / snRNA-seq, post-mortem BA10)
- **RNA** (`10x Chromium 3' v2 snRNA-seq`, ROSMAP; 48 例，24 有病理 / 24 无病理，男女各半，年龄匹配 ~86–87 岁；见 [[mathys2019_ad_pfc_snrna_rosmap]]): +VCAN[r1]（OPC 大类门控）
- **分群位置**：全图谱 **40 个亚群**（13 Ex / 12 In / 4 Ast / 5 Oli / **3 Opc** / 4 Mic + End + Per）；`Opc1` 为 3 个 OPC 亚群之一，OPC 大类以 `VCAN` 界定[r1]
- **病理关联与方向**：**AD 组富集**，属 AD-associated subpopulations 之列（其余为 Ex4 / Oli0 / Ast1 / In0 / Mic1）[r1]
- **签名性质（关键）**：`Opc1` 捕获**神经元 / 坏死性死亡**的标志物集合，作者据此将其解释为 **OPC 对死亡/濒死神经元的响应**，而非 OPC 内部的程序性死亡输出[r1]
- **性别轴（方向性线索）**：**女性**在 OPC 中出现**下调偏移**，而**男性无此偏移** —— 与「女性在神经元侧呈强下调（Ex 中位 r = −0.272；In −0.225，远强于男性 Ex ≈ −0.01）」同向；男性侧则表现为**少突胶质全局激活**（tangle r = 0.203）[r1]。见 [[ad_sex_dimorphic_transcriptional_response]]
- **阴性/未报告项（务必如实）**：本文**未**公布 `Opc1` 除 `VCAN` 类 OPC 门控之外的完整 marker 面板；`Opc1` 亦**未**进入本文的免疫组化/RNAscope 验证链（IHC 验证对象为 `CRYAB`/`QDPR`，见 [[oligodendrocyte_ad_stress_oli0_cryab_qdpr]]）[r1]
- **统计功效注记**：低丰度胶质类型（含 OPC）核数少 → DEG 数被系统性压低，OPC 侧效应量为下限估计[r1]
- **非病理协变量阴性对照**：PMI 与死亡年龄基因集与 AD 病理模块**正交**，支持本文的 AD 模块追踪疾病而非死后间隔/年龄[r1]

### Homo sapiens · Prefrontal cortex (early vs late pathology stratification / same cohort)
- **两相结构**：**早期病理**（淀粉样负担主导、tangle 与认知损害轻）的扰动**以细胞类型特异为主**；**晚期病理**（高淀粉样 + tangle + 全局病理 + 认知损害）引入**跨细胞类型共享**的上调蛋白稳态应激模块（`HSP90AA1`/`HSPA1A`/`HSPB1`/`CRYAB` + 自噬/凋亡签名）[r1]。`Opc1` 的「神经元死亡」信号与**凋亡/坏死**层的邻接关系在此分层下才可判读
- **未单列**：本文未报告 `Opc1` 自身在早/晚两阶段的独立 DEG 目录 —— 不得把共享晚期模块当作 `Opc1` 的特征[r1]

## Distinguishing

- **vs [[oligodendrocyte_ad_stress_oli0_cryab_qdpr]]（Oli0）**：`Oli0` 是 **5 个 Oli 亚群**中的成熟少突胶质 AD 应激态（`CRYAB+ QDPR+ CADM2+ NLGN1+`，白质 IHC 验证）；`Opc1` 在 **3 个 Opc 亚群**中、`VCAN` 前体区室侧。**前体 vs 成熟** 是硬边界，两者不可合并[r1]。
- **vs [[oligodendrocyte]]（成熟少突胶质大类）**：大类以 `MBP` 界定；OPC 以 `VCAN` 界定，不同区室[r1]。
- **vs [[immature_oligodendrocyte_ioli]]**：iOli 是成人皮层的**再髓鞘化中间态**（`GRIN2A`/`GRIN2B` + `TCF4`，伪时序中间点）；`Opc1` 是 AD 队列中 `VCAN+` 前体区室内的**AD 富集亚群**。两者**来源队列不同、注释体系不同**，不得互推（见 `contradictions.md` 的成人寡突胶质分段性条目）[r1]。
- **vs [[cerebellar_opc_oraov1_lrp6]]（小脑 OPC）**：后者是**小脑特异** OPC（`ORAOV1+ LRP6+ RCN2+`），并按脑区与小脑/皮层成对划分；`Opc1` 是**前额叶 + AD 病理轴**上的 OPC 亚群 —— **区域 + 疾病轴双重不同**，不可跨库套用[r1]。
- **vs 其它两个 OPC 亚群（`Opc0`/`Opc2`，本文未单立页）**：本文仅把 `Opc1` 标为 AD 富集；判别须靠**AD 富集性 + 神经元死亡签名**，而非 `VCAN`（`VCAN` 为 OPC 大类泛门控，**不具亚群判别力**）[r1]。

## Annotation Pitfalls

- **`VCAN` 不是 Opc1 的亚群 marker**：它是**整个 OPC 区室**的门控（3 个 OPC 亚群共享）——把 `VCAN+` 直接读作 `Opc1` 会把 OPC 全体误判为该亚群[r1]
- **「坏死性死亡签名」的归属方向易反读**：本页记录的是 **OPC 侧捕获到神经元/坏死性死亡相关标志**，合理解释是**对濒死神经元的响应**；**不得**写成「OPC1 自身在死亡」或「OPC 是神经元死亡的来源」[r1]
- **单核阴性不作排除**：核捕获 dropout（本文为核模态）使低表达基因在单核层面频繁缺失；`Opc1` 判定须**簇级**，且胶质亚群核数少、DEG 检验功效低[r1]
- **状态 vs 丰度不可辨识（本文自陈）**：snRNA-seq **不能区分「新细胞状态」与「差异亚群丰度 / 易损性」** —— `Opc1` 究竟是 AD 中**新出现的响应态**还是**选择性存活/扩增的既存亚群**无法判定[r1]。见 [[cell_state_vs_subtype_abundance_confound]]
- **性别不可笼统合并**：OPC 的**女性下调偏移在男性缺失**；把两性合并会抹掉该信号，也会与「男性少突胶质全局激活」混淆[r1]
- **因果未定**：作者明确不判定方向（响应 vs 驱动、保护 vs 致病）[r1]
- **「AD 富集」是组成学陈述**：与 marker 层面的 DEG 方向**分开记录**，不可互代[r1]

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **主 context 页**：[[mathys2019_ad_pfc_snrna_rosmap]]；`parent = oligodendrocyte`（本文 OPC 区室挂少突胶质谱系锚点，与 [[cerebellar_opc_oraov1_lrp6]] 同体例）。
- **本体借用**：`cl_id = CL:0002086`（oligodendrocyte precursor cell）仅作层级锚定；粒度取 `cell_state` —— 本页是**病理富集亚群**而非已确立的独立 `cell_type`。
- **命名**：`id` 用「AD + OPC + 亚群名 + 队列后缀」；原论文聚类标签 `Opc1` 已收入 `aliases`。
- **`core_signature` 落库口径（如实留白）**：本文对 `Opc1` 只给出 `VCAN`（OPC 区室泛门控）+「神经元/坏死性死亡标志」的**程序性描述**，未公布逐基因 marker 列表，因此 `core_signature` **只写 `VCAN`**，不臆造具体死亡通路基因。补全需回到原文 Data（逐簇 marker 表）后再增补。
- **同批相关页**：[[ad_sex_dimorphic_transcriptional_response]]（女性 OPC 下调偏移）、[[ad_early_late_pathology_transcriptional_two_phase]]（凋亡/坏死与蛋白稳态两相结构）、[[cell_state_vs_subtype_abundance_confound]]、[[ad_gene_trait_module_m7_microglia_m3_neuronal]]（本文 SOM 模块：M7 小胶质免疫/Aβ 清除正向、M3 神经元认知关联**负**向、M6 AD 风险）。
- 待补：`Opc1` 逐簇 marker 表（`PDGFRA`/`CSPG4`/`SOX6` 等泛 OPC 程序在该亚群的相对水平）；神经元死亡标志的**蛋白层/原位**验证；OPC 三亚群在 AD vs 对照中的逐样本组成学比例。