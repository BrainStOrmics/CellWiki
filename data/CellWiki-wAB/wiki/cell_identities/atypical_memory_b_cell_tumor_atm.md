---
id: atypical_memory_b_cell_tumor_atm
type: cell_identity
granularity: cell_state
title: Tumor-Inflicted Atypical Memory B Cell (AtM B cell; DUSP4+ ITGAX+ FCRL5+ PDCD1+ — GC-Independent Exhausted-Like TIB)
aliases: [AtM, AtM B cell, B_09, B_09_AtM, atypical memory B cell (tumor), tumor-inflicted atypical memory B cell, exhausted-like B cell, 非典型记忆 B 细胞]
cl_id: CL:0000788
parent: age_associated_b_cell_itgax_tbx21
confused_with: [taab_b_abc_fcrl4, b_cell_memory_itgb1_crip2_tumor, b_cell_ifit3_interferon_naive_tib, b_cell_activated_acb_cd69_cd83_egr1_tib]
core_signature:
  rna:
    pos: [DUSP4, ITGAX, FCRL5, ZEB2, TBX21, PDCD1, CD274, TOX2, BATF]
    lo: [CD27, CD38, IRF8, SDC1]
  protein:
    pos: [CD20, CD11c, PD-L1, FCRL5]
    lo: [CD27]
  chromatin:
    motifs: [TBX21, BATF, FOSL2]
---

# Tumor-Inflicted Atypical Memory B Cell (AtM B cell)

> 泛癌肿瘤浸润 B 细胞图谱（Ma 2024）中 **B_09** 簇：`DUSP4+ ITGAX(CD11c)+ FCRL5+ PDCD1+`，伴 `ZEB2/FGR/PRDM1/IRF4/XBP1` 与一整套**免疫检查点/耗竭样**分子（`CD274`、`CTLA4`、`ENTPD1`、`LAG3`、`HAVCR2`、`TOX/TOX2`、`ZBED2`）；同时**保留 `IGHD/IGHM`**、而 `CD27-lo CD38-lo IRF8-lo SDC1-lo`。属**不依赖生发中心的（GC-independent）** 分化臂：由 naive 经 [[b_cell_ifit3_interferon_naive_tib]] 而来，低 SHM / 低 CSR、**寡克隆扩增**、产生自身抗体、以 IL-10/TGFβ + PD-L1 抑制 CD4/CD8 增殖[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): +DUSP4[r1], +ITGAX[r1], +FCRL5[r1], +FCRL2[r1], +FCRL3[r1], +FCRL4[r1], +ZEB2[r1], +FGR[r1], +PRDM1[r1], +IRF4[r1], +XBP1[r1], +TBX21[r1], +BATF[r1], +RBPJ[r1], +VDR[r1], +PDCD1[r1], +CD274[r1], +CTLA4[r1], +ENTPD1[r1], +LAG3[r1], +HAVCR2[r1], +TOX[r1], +TOX2[r1], +ZBED2[r1]; lo:CD27[r1], lo:CD38[r1], lo:IRF8[r1], lo:SDC1[r1]; 保留 +IGHD[r1], +IGHM[r1]
- **Protein** (`mIHC / 流式`): CD20+ CD11c+ PD-L1+；CD32A/B+、CD80/CD86+；CD27-lo[r1]
- **Chromatin** (`scATAC`, CD19+ 分选，53,428 TIB / 9 例 / 5 癌种): 亚群特异 motif 活性 **TBX21、FOSL2、BATF**[r1]；AtM identity peaks 在 glutamine 条件下被强激活并富集 TBX21/BATF motif（见 [[glutamine_alpha_kg_tbx21_batf_atm_epigenetic_axis]]）[r1]
- **Tissue preference**: **peripheral blood 中占比最高**；肿瘤内富集于 **EF-dominant 癌种**（LIHC、PAAD、CESC、HNSC）[r1]
- **Spatial** (`mIHC` + 20×20 µm TLS interface shells): 显著富集于 **immature TLS（stage I–II 淋巴聚集）的 TLS center**；TLS 成熟后迁向 **marginal periphery**[r1]
- **Niche** (`CellChat` + mIHC, LIHC TMA n=180): 与 **PD1^hi CXCL13+ CXCR5− CD4 Tph** 通过 **IL-21–IL-21R** 轴互作；Tph 在 AtM 20 µm 内密度显著更高；体外 Tph 诱导血 B 细胞成 AtM 效率高于 Th/Treg，anti-IL-21R 可减弱（见 [[tph_il21_atm_b_cell_niche_axis]]）[r1]
- **Trajectory** (`Monocle3`): naive 分叉为 **path 1（AtM）**——沿路耗竭评分（`PDCD1`/`ENTPD1`/`HAVCR2`）渐进升高、伴**低亲和力**签名；path 2 为 cycling GC（高亲和力 + `CD24/CD38/SELL` 上调）。path 1 上 **CSR 机器基因（`APEX1/APEX2/XRCC5/XRCC6/POLD2/AICDA`）渐次上调**——即**无 GC 的 CSR**[r1]
- **BCR lineage** (`scBCR-seq`, 166,733 cells): EF 来源 ASC 中 **47%** 与 AtM 共享 BCR（EF 路径中最高）；AtM 自身**寡克隆**（top-5 clonotype 占 11.51% vs GC 路径 3.20%）[r1]
- **SHM / isotype**: SHM 显著**低于** GC 派生 ASC（IGHA 4.65% vs 6.05%，P=2.5e-12；IGHM 0% vs 4.61%，P<2.2e-16）；伴 IFN 诱导的 IgG CSR、`IGHG4` 升高、未转换 `IGHM` 在 adjacent/blood 保留（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]
- **Functional output**: AtM 与其派生 ASC 产生**自身抗体**；Bm 派生 ASC 产生肿瘤相关抗原反应性 IgG/IgA/IgM[r1]
- **Immunoregulation**: 高 `IL10`/`TGFB`、高 PD-L1；抑制 CD4+/CD8+ T 增殖、降低 IFNγ/TNFα/granzyme B、促进 Treg 与耗竭 T 分化[r1]
- **Metabolism**: +GLS[r1], +GLA[r1], +PTGES3[r1]（glutamine/glutamate 与鞘脂代谢上调；Bm 反之升 arachidonic-acid 代谢）[r1]
- **Δ abundance**: 肿瘤 glutamine 在 EF-dominant 癌种（LIHC、CESC、RCC）高于 GC-dominant（STAD、LC）；LIHC 肿瘤 vs adjacent n=109 更高[r1]
- **Prognosis**: AtM 占 CD20+ B 细胞的比例与 **OS 更差**相关（COAD n=98、STAD、LC、LIHC n=358，mIHC）；anti-PD1 队列中 **AtM 签名预测耐药**（SKCM n=26；LC n=21 PFS）（见 [[atmb_regulatory_signature_anti_pd1_resistance]]）[r1]
- **In vitro** (`R848 + IFNγ` 或 `glutamine`): AtM 增加、Bm 减少；GLS 抑制剂 **CB839** 减弱该效应；**dimethyl-α-KG 单独即可诱导 AtM**；rapamycin 阻断 glutamine 诱导的 AtM[r1]
- **In vitro** (LIHC 分选 naive/Bm/AtM；R848 + IL-2 + IL-10 + IL-21, 11 d): 分化效率 **Bm > AtM > naive**（AtM vs naive P=0.035；AtM vs Bm P=0.0027）[r1]

### Homo sapiens · Pan-cancer (tumor-infiltrating) — tumor AtM vs 非肿瘤 AtM 对照
- **RNA** (`scRNA`, 与自身免疫/HBV 非典型 B 对照比较): 肿瘤 AtM 富集 **应激**（`FOSB`、`HSPA1A`）、**IFN 诱导**（`IFITM1`、`IFI30`）、**活化**（`CD83`、`NR4A1`、`CD69`）与炎症反应、低氧通路[r1]
- **对照侧**: 非肿瘤 AtM 保留 naive 基因（`TXNIP`、`IGHD`）、代谢基因（`MT-ATP6`、`NDUFB1`）与血管生成/代谢程序[r1]

## Distinguishing

- **vs [[age_associated_b_cell_itgax_tbx21]]（parent）**: 共享 `ITGAX+ TBX21+ FCRL5+` 骨架，但 parent 页的 ABC 为 **`FCRL2+`、`CR2`-low、`CD27−`、IgM 主导、健康供体不克隆扩增、随衰老/挑战扩张**；本页 AtM 是**肿瘤语境下的重编程状态**，额外携带 `DUSP4/ZEB2/FGR` + 整套检查点（`PDCD1/CD274/CTLA4/ENTPD1/LAG3/HAVCR2`）+ `TOX/TOX2/ZBED2`，并**寡克隆扩增**、产生自身抗体、在 immature TLS center 富集。二者为**语境分层**关系，不得互标[r1,r2]。
- **vs [[taab_b_abc_fcrl4]]**: 同为 `FCRL5+ ITGAX+ TBX21+` 的肿瘤非典型 B，但 TAAB（Yang 2024 体系中 **c08**）为 **`FCRL4`-high、`CD86`-high、克隆扩增强、SHM 高（可达/超过 Bgc 水平）、预后有利、免疫治疗应答者更高**；本页 AtM 为 `FCRL4` 伴 `FCRL3` 共表达但以 `DUSP4` 为独立门控，**SHM 低、寡克隆、预后更差、anti-PD1 耐药**。**关键区分轴是 SHM/克隆性 + 预后方向**（两者方向相反），不得据 `FCRL5+ ITGAX+` 单独互判[r1,r3]。
- **vs [[b_cell_memory_itgb1_crip2_tumor]]（Bm）**: 本图谱给出的**核心鉴别对**——AtM 为 **`CD27-lo CD38-lo IRF8-lo SDC1-lo`** 且保留 `IGHD/IGHM`；Bm 为 **`CD27-hi CD38-hi IRF8-hi SDC1-hi`** 并以 `CRIP2/ITGB1/IGHA1/IGHA2/IGHG2` 为门控。空间上 AtM → immature TLS center，Bm → mature TLS；预后方向相反[r1]。
- **vs [[b_cell_ifit3_interferon_naive_tib]]**: IFIT3+ 为 **naive→AtM 的过渡态**（共享 BCR，LN_Mets 富集），未开启耗竭评分；AtM 为 path 1 的下游终末态[r1]。
- **vs [[b_cell_activated_acb_cd69_cd83_egr1_tib]]（ACB）**: ACB 以 `CD69/CD83` 为门控、无检查点程序；ACB 贡献 EF 派生 ASC 的 29%，AtM 贡献 47%，二者是 EF 臂上的**平行**节点而非先后[r1]。
- **vs [[b_cell_stressed_hsp_hif_hnfkb_tib]]**: HSP-Hi 应激态以 `HSP/HIF1A/NFE2L2/NFKB1-2` 为核心，为 digestion-部分诱导的通用状态；AtM 的 `HSPA1A` 升高仅是**肿瘤 AtM vs 非肿瘤 AtM** 的对照差异，不构成 HSP-high 亚群[r1]。
- **vs [[plasma_cell]] / [[b_plasma_cell_cd83_irf8_ef_early_pc]]**: AtM 保留 `+MS4A1(CD20)/+PAX5`、`lo:SDC1`，无分泌程序；EF 派生早期 PC（PC07 CD83）是其下游，已 `+IRF8-hi/+HLA-DR/+FOXP1/+IGHM`[r1]。

## Annotation Pitfalls

- **"atypical memory B" 不是单一实体**：本库中至少三套口径并存——正常组织 ABC（[[age_associated_b_cell_itgax_tbx21]]，Domínguez Conde 2022）、肿瘤 TAAB（[[taab_b_abc_fcrl4]]，Yang 2024 c08）、本页 AtM（Ma 2024 B_09）。三者共享 `ITGAX/TBX21/FCRL5` 骨架但 **SHM 档、克隆性、预后方向与起源叙事互不一致**，跨图谱引用必须带论文前缀。
- **`PDCD1` 在 B 细胞中是状态而非谱系**：AtM 的 `PDCD1/CD274/CTLA4/ENTPD1/LAG3/HAVCR2` 是**耗竭样程序**的共读数；不得因 `PDCD1+` 判为 T 细胞污染（须带 `+CD19/+MS4A1/-CD3E`），也不得把该程序当作 AtM 的唯一门控。
- **`DUSP4` 双义**：`DUSP4` 既是本页 AtM 的门控基因，也是 GC 派生 PC 簇 **PC03** 的簇名（[[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]] 中的 DUSP5 为其近缘磷酸酶）。两者不是同一细胞，**共享基因名不是共享身份**。
- **低 SHM ≠ 未活化**：AtM 的 SHM 低但**沿 path 1 渐进上调 CSR 机器（`AICDA/APEX1/APEX2/XRCC5/XRCC6/POLD2`）** —— 「无 GC 的类别转换」是本页的关键生物学主张，不能用「SHM 低 ⇒ 未转换」反推。
- **起源是轨迹推断而非谱系示踪**：`naive → IFIT3+ → AtM` 出自 Monocle3 + BCR 共享几何，**未做体内谱系条形码**；且与既有小鼠 Tfh 依赖的 AtM 诱导报告相左（Tph–IL-21 轴见 [[tph_il21_atm_b_cell_niche_axis]]）。
- **TLS 分期依赖**：AtM 的「center 富集」是 **immature TLS 专属**；在 mature TLS 样本中 AtM 位于 marginal periphery —— 不做 TLS 分期就统计 AtM 空间位置会得到相互矛盾的读数。
- **血液占比最高**：blood 中 AtM 比例高于肿瘤/adjacent；tumor-only 取样会系统低估该状态，跨区室比较须三分区一致采样。
- **`ITGAX`/`TBX21` 的跨谱系共享**：DC/巨噬与 T/NK 亦表达，判型必须带 B 谱系门（`+CD19/+MS4A1/-CD3E/-CD68`）。
- **glutamine 扰动为体外系统**：CB839 / dimethyl-α-KG / rapamycin 与 ¹³C 示踪均为**体外或离体**代谢实验，未做体内验证；不得写成临床可干预结论。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7
- [r3] Yang, Y., et al. (2024). Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes. Cell. 10.1016/j.cell.2024.06.038 | year: 2024 | if: 45.5 | weight: 44.5
- [r4] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r5] http://pancancer.cn/B/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点沿用 B cell（`CL:0000788`）[r4]；Ma 2024 未给 B_09 独立 CL 号。
- `parent` 指向 [[age_associated_b_cell_itgax_tbx21]]（共享 `ITGAX+ TBX21+ FCRL5+` 骨架的非典型 B 谱系），但**其肿瘤语境下的重编程状态**。本页 `granularity: cell_state`。
- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；交互查询 http://pancancer.cn/B/[r5]。
- 配套特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]（EF vs GC 分岔）、[[tph_il21_atm_b_cell_niche_axis]]（Tph–IL-21 生态位）、[[glutamine_alpha_kg_tbx21_batf_atm_epigenetic_axis]]（代谢–表观控制）、[[atmb_regulatory_signature_anti_pd1_resistance]]（AtM/Bm 预后与免疫治疗轴）。
- 与 [[taab_b_abc_fcrl4]]（Yang 2024 c08）的**冲突未消解**：AtM 侧「低 SHM、寡克隆、预后差、anti-PD1 耐药」与 TAAB 侧「高 SHM、克隆扩增、预后好、应答者更高」直接相反，已在 contradictions.md 台账登记；两说并存，禁止互相替代。
- 待补：AtM 的蛋白层四标（CD11c/FCRL5/PD-L1/CD27）FACS 定量；AtM 自身抗体的抗原特异性鉴定；AtM 与 TAAB 在同一供体中的共现关系；EF→GC 转换（以 B 细胞 glutamine 代谢为靶）的体内验证。