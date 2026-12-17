---
id: b_cell_memory_itgb1_crip2_tumor
type: cell_identity
granularity: cell_state
title: Tumor-Infiltrating Memory B Cell (Bm; CRIP2+ ITGB1+ CD27+ CD38+ IRF8+ SDC1+ — Mature-TLS, Favorable-Prognosis)
aliases: [Bm, Bm (ITGB1+/CRIP2+ memory), tumor-infiltrating memory B cell, CRIP2+ ITGB1+ Bm, mature-TLS Bm, 肿瘤浸润记忆 B 细胞]
cl_id: CL:0000787
parent: b_cell
confused_with: [atypical_memory_b_cell_tumor_atm, b_cell_naive_tcl1a_fcer2_tib, b_plasma_cell_gc_derived_dusp5_hspa1a_spink2, b_cell_memory_classical_txnip]
core_signature:
  rna:
    pos: [CRIP2, ITGB1, CD27, CD38, IRF8, SDC1, IGHA1, IGHG2]
    neg: [ITGAX, PDCD1, MKI67]
  protein:
    pos: [CD20, CD27, CD38, IRF8]
  chromatin:
    motifs: [BCL11A, SPIB, STAT6, ELF2]
---

# Tumor-Infiltrating Memory B Cell (Bm)

> 泛癌 TIB 图谱（Ma 2024）中的 **Bm** 簇：`CRIP2+ ITGB1+`，`CD27-hi CD38-hi IRF8-hi SDC1-hi`，Ig 谱以 `IGHA1/IGHA2/IGHG2` 为主并伴 `CD24/CD38/SELL` 上调；是 **GC 派生 ASC 路径（66% BCR 共享）** 的中枢节点，**成熟 GC 样 TLS（fDC+）** 中占优，产**肿瘤抗原反应性** IgG/IgA/IgM，与 **OS 更佳**、**anti-PD1 应答**相关[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): +CRIP2[r1], +ITGB1[r1], +IGHA1[r1], +IGHA2[r1], +IGHG2[r1], +CD24[r1], +CD38[r1], +SELL[r1]; hi:CD27[r1], hi:CD38[r1], hi:IRF8[r1], hi:SDC1[r1]; -ITGAX[r1], -PDCD1[r1], -MKI67[r1]
- **Protein** (`mIHC`, COAD / STAD / LC / LIHC TMA): CD20+ CD27-hi；核 IRF8-hi；与 AtM 的 `CD11c+ PD-L1+` 互补定位[r1]
- **Chromatin** (`scATAC`, CD19+ 分选): 与 naive / ACB 共享 `BCL11A, ELF2, SPIB, STAT6` 可达性；EF-dominant 癌种中 Bm/AtM 的 **AP-1（FOS、JUN）** motif 活性升高，GC-dominant 癌种中 **NF-κB（REL/RELA/RELB）** 升高[r1]
- **Tissue preference**: GC-dominant 癌种中占优——**COAD、THCA、GBC、STAD、LC、THYM**；LN_Mets 与非转移组织差异见上下文页[r1]
- **Spatial** (`mIHC` 20×20 µm TLS interface shells): **成熟 TLS（stage III–IV，CD21-long/CD23/CD35+ fDC）** 中 **Bm 占优**；AtM 在 TLS 成熟后迁向 marginal periphery，Bm 补位[r1]
- **BCR lineage** (`scBCR-seq`, 166,733 cells): GC 派生 ASC 中 **66%** 与 Bm 共享 BCR（GC 路径中最高份额）；其余与 cycling GC（13%）、GC LZ（12%）、GC DZ（7%）共享（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]
- **Isotype / SHM**: GC 派生 ASC 为**多克隆**、SHM 更高（IGHA 6.05% vs EF 4.65%，P=2.5e-12；IGHM 4.61% vs 0%，P<2.2e-16）、`IGHA2/IGHG2` CDR 上呈正选择；`IGHA1/IGHA2` 扩增伴 CSR；IGHV 偏 `IGHV1-8`、`IGHV1-24`[r1]
- **Trajectory** (`Monocle3`): naive 分叉的 **path 2（cycling GC）** 一侧伴**高亲和力**签名与 `CD24/CD38/SELL` 上调；Bm 为该臂的成熟记忆输出[r1]
- **Functional output**: Bm 派生 ASC 产生**肿瘤相关抗原反应性** IgG/IgA/IgM（对照：AtM 派生 ASC 产自身抗体）[r1]
- **Metabolism**: 与 AtM 的 glutamine/鞘脂程序相反，Bm 上调 **arachidonic-acid** 代谢；R848 + IFNγ/glutamine 条件下 Bm 减少（[[glutamine_alpha_kg_tbx21_batf_atm_epigenetic_axis]]）[r1]
- **Prognosis**: Bm 占 CD20+ B 细胞的比例与 **OS 更佳**相关（COAD n=98、STAD、LC、LIHC n=358，mIHC）[r1]
- **Immunotherapy**: anti-PD1 队列中 **Bm 签名**与更好应答及更长生存相关（SKCM n=26；LC n=21 PFS）（[[atmb_regulatory_signature_anti_pd1_resistance]]）[r1]
- **In vitro** (LIHC 分选 naive/Bm/AtM；R848 + IL-2 + IL-10 + IL-21, 11 d): 向 ASC 分化效率 **Bm > AtM > naive**（AtM vs Bm P=0.0027）[r1]

## Distinguishing

- **vs [[atypical_memory_b_cell_tumor_atm]]（决定性鉴别）**: 本图谱的核心对偶——Bm 为 **`CD27-hi CD38-hi IRF8-hi SDC1-hi`**、`CRIP2+ ITGB1+ IGHA1/IGHA2/IGHG2`、成熟 TLS、GC 派生（66% BCR 共享）、SHM 高、多克隆、**预后有利**；AtM 为 `CD27-lo CD38-lo IRF8-lo SDC1-lo`、`DUSP4+ ITGAX+ FCRL5+ PDCD1+`、immature TLS center、EF 派生（47% BCR 共享）、SHM 低、寡克隆、**预后差 / anti-PD1 耐药**。四字口诀：**IRF8/SDC1 高者为 Bm**[r1]。
- **vs [[b_cell_memory_classical_txnip]]（Yang 2024 c04）**: c04 以 `TXNIP` 为门控、ABC signature 低、**血/过渡富集**、被推为 TAAB 的上游候选；本页 Bm 是 **GC 派生记忆**中枢、以 `CRIP2/ITGB1` 为门控、成熟 TLS 富集。**两套"Bm"来自两篇文献的不同分型体系，不得互替**（`TXNIP+ classical` vs `CRIP2+ ITGB1+`）。
- **vs [[b_cell_naive_tcl1a_fcer2_tib]]**: naive 为 `TCL1A+ FCER2(CD23)+ IGHD+`、`ETS1` motif 活性、TLS center 且**不随成熟迁移**；Bm 为 `+CD27/+CD38/+IRF8/+SDC1`、已发生 CSR（`IGHA1/IGHA2/IGHG2`）[r1]。
- **vs [[b_cell_activated_acb_cd69_cd83_egr1_tib]]**: ACB 以 `CD69/CD83` 为门控、属 EF 臂（贡献 EF 派生 ASC 的 29%）；Bm 属 GC 臂[r1]。
- **vs [[plasma_cell]] / [[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]]**: Bm 仍 `+MS4A1(CD20)/+PAX5` 并保留 `SDC1` 于 hi 但**非**分泌主导；GC 派生成熟 PC（PC03 DUSP5 / PC04 HSPA1A / PC10 SPINK2）已获高 Ig 输出、糖酵解/OXPHOS/FA 代谢，mIHC **RUNX2+** 56.89%（GC）vs 26.11%（EF），P<0.0001[r1]。
- **vs [[b_cell_stressed_hsp_hif_hnfkb_tib]]**: HSP-Hi 应激态为 `HSP/HIF1A/NFE2L2/NFKB1-2` 通用程序，与 Bm 的 `CRIP2/ITGB1` 记忆骨架正交[r1]。

## Annotation Pitfalls

- **"Bm" 跨文献同形异义**：本页 Bm（Ma 2024）≠ [[b_cell_memory_classical_txnip]]（Yang 2024 c04，TXNIP+）≠ 泛 CD27+ 记忆 B。引用时必须带论文前缀与门控基因。
- **`CD27` 不能单用**：CD27 是 Bm 与 T 细胞共享的表面分子，且 3' scRNA dropout 高；判定须复合 `+MS4A1/+CD19` + `+CRIP2/+ITGB1` + `+IRF8/+SDC1`（与 AtM 的 `-IRF8/-SDC1` 形成对偶）。
- **`SDC1`(CD138) 双读**：Bm 为 `SDC1-hi`，浆细胞亦高表达 `SDC1`；须以 `+MS4A1(CD20)/+PAX5`（浆细胞为 `-MS4A1/-PAX5`）区分，mIHC 层面以 `CD20+ CD138+` 的双阳性解释。
- **`CRIP2`/`ITGB1` 并非 B 谱系特异**：`ITGB1`(CD29) 广谱表达、`CRIP2` 亦见于间质/内皮；簇身份靠 B 骨架 + 对偶门控（IRF8/SDC1 高低）。
- **TLS 分期混淆**：Bm 的「成熟 TLS 占优」与 AtM 的「immature TLS center 占优」在同一张切片上同时存在；不做 TLS 分期直接统计 Bm/AtM 比值会得出癌种依赖的矛盾读数。
- **预后方向由 mIHC 定量给出**：Bm 有利 / AtM 不利是 **CD20+ B 细胞内的比例**读数（COAD n=98、LIHC n=358），不是 B 细胞绝对密度；不得改写为「B 细胞越多越好」。
- **癌种依赖**：Bm 优势在 GC-dominant 癌种（COAD、THCA、GBC、STAD、LC、THYM）；在 EF-dominant 癌种（LIHC、PAAD、CESC、HNSC）系统性低估。
- **体外诱导效率不可外推**：Bm > AtM > naive 的分化梯度来自 LIHC 分选细胞 + R848/IL-2/IL-10/IL-21 11 d 体系，不代表体内动力学。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] Yang, Y., et al. (2024). Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes. Cell. 10.1016/j.cell.2024.06.038 | year: 2024 | if: 45.5 | weight: 44.5
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] http://pancancer.cn/B/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点 `CL:0000787`（memory B cell）[r3]；Ma 2024 未给 Bm 独立 CL 号。`parent: [[b_cell]]`。
- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；交互查询 http://pancancer.cn/B/[r4]。
- 配套特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]、[[atmb_regulatory_signature_anti_pd1_resistance]]、[[glutamine_alpha_kg_tbx21_batf_atm_epigenetic_axis]]。
- 与 [[b_cell_memory_classical_txnip]]（Yang 2024 c04）的关系**未建立等价性**：两篇的分型轴不同（TXNIP vs CRIP2/ITGB1；血富集 vs 成熟 TLS），且 c04 被推为 TAAB 的前体、本页 Bm 是 GC 派生记忆——不得互换引用[r1,r2]。
- 待补：Bm 的 `CRIP2/ITGB1` 蛋白层验证；Bm 与 fDC 的空间邻接定量；GC 派生 ASC 亲和力成熟的正选择强度（IGHV 层）；Bm 在不同癌种 TLS 成熟度谱上的占比曲线。