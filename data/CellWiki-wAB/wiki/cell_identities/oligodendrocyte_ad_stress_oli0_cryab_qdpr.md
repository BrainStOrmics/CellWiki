---
id: oligodendrocyte_ad_stress_oli0_cryab_qdpr
type: cell_identity
granularity: cell_state
title: AD-Associated Oligodendrocyte Subpopulation Oli0 (CRYAB+ QDPR+ CADM2+ NLGN1+; female-enriched)
aliases: [Oli0, AD-associated oligodendrocyte Oli0, Oli-0, Stress oligodendrocyte (AD)]
cl_id: CL:0000128
parent: oligodendrocyte
confused_with: [oligodendrocyte, oligodendrocyte_progenitor_ad_opc1_mathys, astrocyte_ad_reactive_ast1_clu_glul, immature_oligodendrocyte_ioli]
core_signature:
  rna:
    pos: [CRYAB, QDPR, CADM2, NLGN1]
    lo: [HSP90AA1, HSPB1, HSPA1A]
  protein:
    pos: [CRYAB, QDPR]
---

# AD-Associated Oligodendrocyte Subpopulation Oli0

> 阿尔茨海默病（AD）**背外侧前额叶（BA10）** 核转录组中的**AD 富集型成熟少突胶质状态**：`CRYAB+ QDPR+ CADM2+ NLGN1+`，女性富集，并在 **AD 白质**经免疫组化（CRYAB / QDPR）验证。它同时载有跨细胞类型共享的**晚期病理蛋白稳态应激程序**（`CRYAB`/`HSPB1`/`HSP90AA1`），因此本页既是**亚群身份**也是**应激状态**页。

## Contexts

### Homo sapiens · Prefrontal cortex (AD / snRNA-seq, post-mortem BA10)
- **RNA** (`10x Chromium 3' v2 snRNA-seq`, ROSMAP; 48 例，24 有病理 / 24 无病理，男女各半，年龄匹配 ~86–87 岁；见 [[mathys2019_ad_pfc_snrna_rosmap]]): +CRYAB[r1], +QDPR[r1], +CADM2[r1], +NLGN1[r1]
- **分群位置**：`Oli0` 是本文 **5 个 Oli 亚群**之一（Oli 大类以 `MBP` 界定）；全图谱共 40 个亚群（13 Ex / 12 In / 4 Ast / 5 Oli / 3 Opc / 4 Mic + End + Per）[r1]
- **病理关联方向**：**AD 组富集**（`Oli0` 属 AD-associated subpopulations 一词之列），与高淀粉样、Braak、CERAD、NIA-Reagan 及认知下降同轴（同组另含 [[cortical_excitatory_neuron_ad_rich_ex4_lingo1]]、[[astrocyte_ad_reactive_ast1_clu_glul]]、[[microglia_ad_associated_mic1_apoe_c1qb]]）[r1]
- **性别偏倚**：**女性富集** —— 女性核在 AD 富集亚群（Ex4 / Ast1 / Oli0 / Mic1）中过表达；与之镜像的是**无病理亚群男性富集**（Ex6 / In2 / Ast0 / **Oli1**）[r1]。见 [[ad_sex_dimorphic_transcriptional_response]]
- **正交验证（蛋白层）**：`CRYAB` 与 `QDPR` 在**AD 白质**经**免疫组化**验证 —— 本页是整个 AD 亚群集合中少数具备蛋白层验证的成员之一[r1]
- **外显子核验链**：分选 `NeuN+` 核的 RT-qPCR（5/6 基因确认）、ROSMAP bulk 队列（n=484）、RNA 原位杂交（RNAscope）[r1]
- **晚期应激程序归属**：`CRYAB` 是**晚期病理**跨细胞类型共享上调模块（`HSP90AA1`/`HSPA1A`/`HSPB1`/`CRYAB` + 自噬/凋亡签名）的成员之一；早期病理阶段的扰动则**以细胞类型特异为主**[r1]。见 [[ad_early_late_pathology_transcriptional_two_phase]]
- **方向性（重要不对称）**：Oli 大类的差异表达**以上调为主**（与神经元侧相反：Ex ~75%、In ~95% 的 DEG 为**抑制**）—— 即 AD 病理呈「**神经元下调 / 胶质上调**」双向轴[r1]
- **性别 × 方向性（易误读项）**：随病理加重，**男性**在少突胶质呈**全局转录激活**（与神经原纤维缠结计数中位相关 r = 0.203；tangles 0.165；amyloid 0.108；plaques 0.101），而**女性**的 Oli 相关近于零（nft ≈ −0.04）。因此「**Oli0 女性富集**（组成学）」与「**Oli 全局激活男性更强**（方向性）」是两条不同层次的观测，**不得互相推演**[r1]
- **与髓鞘/轴突-胶质共享模块的关系**：`LINGO1`（轴突存活/髓鞘/少突分化负调控）在**兴奋性神经元与少突胶质中同时上调**，构成跨细胞类型汇聚的治疗候选；`CADM2`/`NLGN1` 属于本文复发出现的**髓鞘化 / 轴突-胶质模块**（`LINGO1`, `ERBB2IP`, `CNTNAP2`, `NEGR1`, `BEX1`, `NTNG1`）[r1]。见 [[ad_myelination_axon_glia_recurrent_module]]
- **统计功效注记**：低丰度胶质类型的 DEG 数显著更少（核数少 → 检出弱），Oli 侧的效应量因此被系统性压低[r1]

### Homo sapiens · White matter (AD / immunohistochemistry)
- **Protein** (`IHC`): +CRYAB[r1], +QDPR[r1] —— 在 **AD 白质**验证；本页是 `CRYAB`/`QDPR` 由核转录组推断走向组织学的最直接锚点[r1]

## Distinguishing

- **vs [[oligodendrocyte]]（成熟少突胶质大类）**：大类由 `MBP` 界定、呈「上调为主」的 DEG 极性；`Oli0` 是其中的**AD 富集应激态**，判别轴为 `+CRYAB/+QDPR/+CADM2/+NLGN1`，不可用泛髓鞘基因（`MBP`/`PLP1`/`MOG`）判别[r1]。
- **vs [[oligodendrocyte_progenitor_ad_opc1_mathys]]（Opc1）**：Opc 大类由 `VCAN` 界定、位于不同的前体区室（本文 3 个 Opc 亚群）；Opc1 携带**神经元/坏死性死亡**签名，`Oli0` 是**成熟**少突胶质侧的蛋白稳态应激态 —— 两者**不得合并**（前体 vs 成熟态）[r1]。
- **vs [[astrocyte_ad_reactive_ast1_clu_glul]]**：同为 AD 富集、女性富集的胶质应激态，但 Ast1 为 `CLU+ GLUL+` 星形胶质程序；且星形胶质在 AD 中 `APOE` **下调**，而小胶质 `APOE` **上调**（见 [[microglia_ad_associated_mic1_apoe_c1qb]]）[r1]。
- **vs [[immature_oligodendrocyte_ioli]]（成人再髓鞘化中间态）**：iOli 是 `GRIN2A/GRIN2B` + `TCF4` 的**分化中间态**（伪时序中间点，`-PLP1/-MOG` 方向）；`Oli0` 是**成熟谱系内的疾病应激态**，无再髓鞘化/幼态程序证据，两者概念不同源、来源队列亦不同（[r1] vs 成人脑整合图谱）[r1]。
- **vs 无病理侧镜像亚群 `Oli1`**：`Oli1` 为**男性富集、无病理富集**，是 `Oli0` 的镜像对手方；两者在组成学上对立，但 `Oli1` 的 marker 未在本页文献中给出[r1]。

## Annotation Pitfalls

- **「女性富集」≠「女性在 Oli 转录方向上更强」**：组成学偏倚（Oli0 女性核更多）与方向性（男性 Oli 全局激活更强，r = 0.203）是**两个独立层次**；把它们混读为「女性少突胶质更受累」是本文最容易犯的误读[r1]。见 [[ad_sex_dimorphic_transcriptional_response]]
- **状态 vs 丰度不可辨识（本文自陈）**：snRNA-seq **无法区分「新细胞状态」与「差异亚群丰度/易损性」** —— 不能判定 `Oli0` 是 AD 中**新出现的应激态**还是**相对存活扩张的既存亚群**[r1]。见 [[cell_state_vs_subtype_abundance_confound]]
- **`CRYAB` 不是 Oli0 专属**：`CRYAB` 属**晚期病理跨细胞类型共享上调**的蛋白稳态模块成员（与 `HSP90AA1`/`HSPA1A`/`HSPB1` 同类），把它当作 Oli0 特异身份 marker 会在其它细胞类型（含 In0 蛋白折叠/稳定性信号侧）误召[r1]。判别 `Oli0` 须靠 `QDPR`/`CADM2`/`NLGN1` 与该共享应力场组合。
- **早期 vs 晚期要分层读**：共享应激模块是**晚期病理**特征；早期（淀粉样主导、tangle 与认知损害轻）阶段扰动**细胞类型特异**。未做病理分层时不得把 `CRYAB` 高读作早期事件[r1]。见 [[ad_early_late_pathology_transcriptional_two_phase]]
- **bulk 去卷积失效的两个理由**：① bulk RNA 被 Ex 与 Oli 信号主导、**小胶质代表性不足**；② bulk **不能恢复反向变化**（`APOE` 在小胶质上调 / 星形胶质下调即为典型）。因此 Oli0 的丰度/方向结论不能由 bulk 复核[r1]
- **核读出口径（nuclear readout）**：本文为**核**转录组（10x 3' v2 snRNA-seq，hg38，200-UMI 阈值），核内转录本组成与全细胞不同 —— 髓鞘类长基因呈**新生 intron 型**读取，与 scRNA 定量不可直接比[r1]。见 [[snrna_10x_3p_v2_postmortem_pfc]]
- **低丰度功效**：胶质亚群的核数偏少，DEG 数被压低；「Oli0 无某基因」的**单核阴性不作排除**，须簇级判读[r1]
- **PMI/年龄阴性对照已做**：PMI 与死亡年龄基因集与 AD 病理模块**正交** —— 支持 `CRYAB`/`QDPR` 轴追踪疾病而非死后间隔/年龄[r1]
- **因果未定**：模块是**神经保护还是致病、是响应还是驱动**均未解决[r1]；不得把 `CRYAB+` 读作保护性表型。

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **主 context 页**：[[mathys2019_ad_pfc_snrna_rosmap]]；`parent = oligodendrocyte`（谱系/大类锚点）。
- **本体借用**：`cl_id = CL:0000128`（oligodendrocyte）仅作层级锚定；本页粒度取 `cell_state`（AD 富集的成熟少突胶质应激态），非独立 `cell_type`。
- **命名**：`id` 用「AD + 组织学 + 亚群名 + 核心 marker」组织；原论文聚类标签 `Oli0` 已收入 `aliases`。
- **镜像亚群**：`Oli1`（无病理、男性富集）是 `Oli0` 的对侧；本页不建页（未获 marker 面板），由 context 页 roster 提及。
- **同批相关页**：[[ad_early_late_pathology_transcriptional_two_phase]]（共享晚期蛋白稳态应激）、[[ad_myelination_axon_glia_recurrent_module]]（`LINGO1` 跨细胞类型上调 + `CADM2/NLGN1`）、[[ad_sex_dimorphic_transcriptional_response]]、[[ad_gene_trait_module_m7_microglia_m3_neuronal]]（SOM 模块 M6/M7 与 AD 风险因子的对应；M3 为神经元侧且与病理**负**相关）。
- **核心签名口径**：`core_signature.rna.lo` 收录 `HSP90AA1`/`HSPB1`/`HSPA1A` 表示「本亚群所处的**共享晚期应激场**，非亚群特异身份基因」—— 排序上放在 `pos` 之后；不得把这三基因当作 Oli0 判别 marker。
- 待补：`Oli0` 的 `MBP`/`PLP1` 类成熟髓鞘程序在本亚群中的相对水平；`LINGO1` 蛋白层在白质少突胶质的验证；Oli0 vs Oli1 的逐核构成学前瞻性定量。