---
id: suo2022_developing_human_immune_system_cross_organ_atlas
type: context
title: Human Fetal Immune System Cross-Organ Atlas (Suo 2022; 4–17 pcw, 25 donors, 908,178 cells, 127 populations)
species: Homo sapiens
tissue: Multi-tissue (embryo/fetus, cross-organ)
uberon_id: null
aliases: [Suo 2022 fetal immune atlas, Developing human immune system cross-organ atlas, fetal cross-organ immune atlas, 4-17 pcw immune atlas]
conditions: [fetal_developmental, cross_organ_panel]
---

# Human Fetal Immune System Cross-Organ Atlas (Suo 2022)

> 人类**胚胎/胎儿（4–17 post-conception weeks, pcw）**免疫系统的**跨器官**图谱：**25 例供体 / 221 个 scRNA-seq 文库 / 908,178 个 QC 通过细胞 / 127 个高质量细胞群体**；配 **αβTCR（28,739 细胞）/ γδTCR（813 细胞）/ BCR（14,506 细胞）** 配对谱系测序、**Visium 空间转录组**（肝、胸腺、脾，16 与 18 pcw），以及 **smFISH、ELISpot、iPSC 人工胸腺类器官（ATO）** 三条正交验证臂。全库中**「胎儿免疫发育」的跨器官先验池**，也是「非常规 T 细胞起源」与「髓外造血播散」两条命题的原始出处[r1]。

## Spatial Compartments

- **Thymus — inner medulla**（`mTEC` 邻近）: 常规 [[cd4_t_cell]] / [[cd8_t_cell]] 与 `mTEC` 共定位；[[cd4_treg]] 跨两个髓质微环境[r1]
- **Thymus — cortico-medullary junction**（`DC1` 邻近）: `CD8AA` 与 type 1 innate T 与 `DC1` 共定位，构成独立的「type 1」髓质边缘微环境（Visium + NMF）[r1]
- **Thymus — thymus-associated lymphoid aggregates**: 含 `B` 亚群、`ILC`、巨噬细胞；是胸腺内 B 细胞持续存在（见 [[b1_to_mature_b_ratio_gestational_decline_thymic_exception]]）的结构基础[r1]
- **Liver — 早/晚期红细胞空间分隔**: Visium 上早期与晚期红系签名落在不同区域 ⇒ 肝内存在**分区化的造血带**，同时回收肝细胞签名[r1]
- **Spleen — 血管化 lymphoid aggregates**: `B` 区与 `T` 区**部分重叠**（未成熟的白髓结构）[r1]
- **Gut — submucosa**: B 细胞前体位于**黏膜下层**（smFISH 验证 `VPREB1/RAG1/DNTT` 共表达）[r1]
- **细胞外/血管外二分（gut）**: B 细胞前体多数**位于血管外**，仅一小部分与血管相关（`CDH5+`）[r1]

## Cell Roster

### 4–17 pcw 跨器官先验池（127 populations）

- **HSC / progenitor（髓外）**: B 前体（[[extra_medullary_fetal_progenitor_dissemination_continuum]]：几乎所有器官）、巨核/红系前体（脾、皮肤）、髓系前体（胸腺/脾/皮肤/肾）、T 前体（**仅胸腺**）[r1]
- **Monocyte（3 态连续谱）**: `CXCR4hi`（骨髓滞留，`CXCL12` 响应）→ `CCR2hi`（增殖/出髓中间态）→ `IL1Bhi`（外周成熟，成人样）；**成人非淋巴组织无 `CXCR4hi` 对应物**[r1]
- **Macrophage（8 组）**: `LYVE1hi`（最早孕周、**全器官高增殖**，自我更新潜力）、`MHCIIhi`（晚孕周；MHC-II 约 **10–12 pcw** 起陡升）、铁循环/噬红细胞态（肝、脾；**唯一**有广泛成人对应物）、`Kupffer-like`、`microglia-like TREM2hi`、破骨细胞、增殖簇（卵黄囊最高）[r1]
- **Mast cell**: 卵黄囊、肝、皮肤；早期即携带 [[fetal_macrophage_proinflammatory_angiogenesis_morphogenesis_program]]（`CXCL3/CXCL2/CXCL8` → 招募内皮）[r1]
- **Dendritic cell**: `AS-DC`（`AXL+ SIGLEC6+`，罕见，**仅跨器官整合后可分辨**）；`DC1`、`DC2` 转录组成人 vs 胎儿**保守**，比例随孕周上升；**DC 相对丰度随孕周在多组织上升**[r1]
- **B lineage**: **Putative B1**（`CD5-hi CD27+ SPN(CD43)+`，CCR10 亚群特异、`IL7R-lo`、`IGHM-hi IGHD-lo`、**productive light chain**；胎儿限定、自我更新，见 [[b1_to_mature_b_ratio_gestational_decline_thymic_exception]]）＋ B 前体（几乎全器官）＋ naive/memory/plasma 的胎儿对应物[r1]
- **αβT**: [[cd4_t_cell]]、[[cd8_t_cell]]、[[cd4_treg]]；`ABT(entry)` 与 `CD8AA` **仅胸腺富集**；resident/effector memory T **无胎儿对应物**[r1]
- **Unconventional（3 个 `ZBTB16`/PLZF+ 亚型）**: type 1 innate T（`EOMES+ TBX21+`，NKT-like）、type 3 innate T（`RORC+ CCR6+`，TH17-like）、`CD8AA`（`PDCD1+` `CD8αα+`，**胸腺限制**）——三者均 **developmental-specific**，见 [[thymocyte_thymocyte_selection_unconventional_t_origin]][r1]
- **NK / ILC3**: 成人 vs 胎儿**高度相似**；<12 pcw 的肝/皮肤 NK 偏 TNF/炎性，晚孕周 NK 上调细胞因子信号与颗粒酶（效应成熟）→ 系统层面**固有 → 适应**的群体位移[r1]
- **Stroma / 非免疫（作为 niche 参照）**: 骨髓成纤维/成骨细胞（`CXCL12` 源）、BM 软骨细胞、gut 上皮、皮肤角质形成/黑素细胞（`CCL28` 源，B1 的候选定位线索）[r1]
- **排除/未回收**: **成熟粒细胞系**在本窗口未解析（与 [[fetal_liver_granulocyte_absence_caveat]] 的时序结论一致）；记忆 T 对应关系**未被判定**[r1]

### 孕周趋势（4–17 pcw）
- **最早孕周（4–8 pcw）**: B1 频率最高；`LYVE1hi` 巨噬细胞主导；早孕周巨噬/肥大细胞的血管生成-形态发生程序最显著[r1]
- **7–9 → 10–12 pcw**: 非常规 T 三型的**比例下降**；MHC-II 在巨噬细胞上约 **10–12 pcw** 起陡升，与适应性淋巴细胞扩张同期（候选「巨噬–淋巴共成熟」轴）[r1]
- **1st → 2nd trimester**: 髓系前体在**肝下降、骨髓上升**（肝→BM 造血转移）；DC 比例在多组织上升[r1]
- **全孕周（7–17 pcw）**: 谱系定向前体在多器官共现，见 [[extra_medullary_fetal_progenitor_dissemination_continuum]][r1]
- **比值的器官例外**: **B1 : mature B** 比值在胸腺**持续存在**（唯一例外），见 [[b1_to_mature_b_ratio_gestational_decline_thymic_exception]][r1]

## Annotation Pitfalls

- **跨器官整合是分辨罕见亚群的前提**：`AS-DC` 只有在跨器官整合后才被解析——单器官分析会漏检；跨器官合并前请勿据「某器官未见」判为「不存在」[r1]
- **配对 TCR/BCR 只覆盖子集**：αβTCR 28,739 / γδTCR 813 / BCR 14,506 细胞；凡用 `TRAV/TRAJ` 近端度（见 [[thymocyte_thymocyte_selection_unconventional_t_origin]]）判型必须写明这是**有配对 TCR 子集**的结论[r1]
- **空间定位有外源参考依赖**：Visium 反卷积**需要外部胸腺上皮参考集**才能定位非常规 T，故髓质位置结论带参考依赖；`cell2location` 只给 spot 级比例，不给单细胞坐标[r1]
- **FACS 分选组成必须校正**：本图谱 **未分选 / `CD45+` / `CD45−`** 三种分级分别上机，作者以 **FACS 校正因子作为 Milo 混杂因子**；未做该校正的簇比例**不可比**[r1]
- **Milo 的孕周分箱缺失**：卵黄囊、MLN、肾、gut **少于 3 个连续 2-pcw 分箱**，其孕周回归/差异丰度**不做**；这些器官的「随孕周变化」结论一律缺失[r1]
- **2.5%（23,156）细胞被剔除**：双细胞、**母源污染**、高线粒体；母源污染在胎儿样本中不可忽略——器官名写「fetal」并不保证样本纯净[r1]
- **`IL1Bhi` 单核的「成人对应物」是相似而非同一**：成人非淋巴组织只含 `IL1Bhi` 与 `CCR2hi` 的类似物，**没有 `CXCR4hi` 滞留态**；不要把成人单核注释直接搬为胎儿三态序列[r1]
- **大多数成人巨噬细胞与胎儿巨噬细胞不在同一簇**：匹配发生在**发育态（state-matched）层面**而非全局保守；跨发育期「同一巨噬细胞类型」的假设不成立[r1]
- **记忆 T 对应关系不确定（作者自陈）**：故「无胎儿对应物」应读作**本窗口内未检出**，不能读作「该状态不存在」（可能在 17 pcw 之后出现）[r1]
- **差异表达的过滤阈值**：排除在 **>70% 受检细胞**中表达的基因（避免泛家系基因抢占），阈值 `logFC>1` + `FDR<0.1%`；因此**低差异倍数的状态间差别不在产物中**[r1]
- **与胎肝图谱口径不可互替**：本页为 10x 3′ droplet + 跨器官整合；[[popescu2019_human_fetal_liver_haematopoiesis]] 为肝单器官 + Harmony 分孕周窗 + Smart-seq2 验证；两者共享器官但**分箱与整合口径不同**，比例不可交叉校准[r1]
- **信号通路推断属轨迹关联**：`ABT(entry) → 胸腺成熟 T → 外周成熟 T` 的「先 I 型 IFN、后 TNF/NF-κB」是**沿推断轨迹的基因程序变化**，非方向性因果证据[r1]

## References

- [r1] Suo, C., Dann, E., Goh, I., Jardine, L., Kleshchevnikov, V., Park, J.-E., ... & Haniffa, M. (2022). Mapping the developing human immune system across organs. Science, 376(6597), eabo0510. 10.1126/science.abo0510 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- **规模与取材**: 25 例胚胎/胎儿，**4–17 pcw**；**221 个 scRNA-seq 文库**；**908,178** QC 通过细胞；**127** 个高质量群体（另有 2.5% / 23,156 细胞因双细胞、母源污染、高线粒体剔除）[r1]
- **器官覆盖（9 个）**: 造血——**卵黄囊、肝、骨髓**；淋巴——**胸腺、脾、肠系膜淋巴结（MLN）**；非淋巴外周——**皮肤、肾、gut**[r1]
- **多模态层级**:
  - **scRNA-seq（10x 3′）**: 主体；**未分选 / `CD45+` / `CD45−`** 三路分级上机 + FACS 校正因子[r1]
  - **配对 V(D)J**: αβTCR **28,739** 细胞、γδTCR **813** 细胞、BCR **14,506** 细胞[r1]
  - **Visium 空间转录组**: 肝、胸腺、脾，**16 与 18 pcw**；NMF 解析微环境[r1]
  - **smFISH**: `VPREB1/RAG1/DNTT`（gut、脾、胸腺）；巨核/红系与髓系前体的原位验证[r1]
  - **ELISpot**: 见 [[elispot_spontaneous_igm_secretion_sorted_b_intermediates]]（胎儿脾，B1 样 `CCR10hi` 组分自发分泌 IgM）[r1]
  - **iPSC-ATO**: 见 [[ipsoid_artificial_thymic_organoid_ato]]（无胸腺上皮的 T 分化）[r1]
- **计算工作流**: **scVI** 跨器官/跨孕周整合；**scArches** 查询映射（把成人数据投到胎儿参考上做类比）；**CellTypist** 自动注释；**cell2location** 反卷积（Visium）；**Milo** 差异丰度（FACS 校正因子为混杂因子）；**Palantir / CellRank** 命运预测[r1]
- **本页派生 feature 索引**: [[fetal_macrophage_proinflammatory_angiogenesis_morphogenesis_program]]、[[extra_medullary_fetal_progenitor_dissemination_continuum]]、[[b1_to_mature_b_ratio_gestational_decline_thymic_exception]]、[[thymocyte_thymocyte_selection_unconventional_t_origin]] [r1]
- **派生 `cell_identity`（本批同批建页，`parent` 分别为 `monocyte` / `macrophage` / `b_cell` / `t_cell` / `dendritic_cell`）**: `fetal_b1_b_cell_cd5_ccr10_self_renewing`、`unconventional_t_cell_type1_innate_eomes_tbx21`、`unconventional_t_cell_type3_innate_rorc_ccr6`、`unconventional_t_cell_cd8aa_pdcd1_thymic`、`fetal_monocyte_cxcr4_hi_bm_retention`、`fetal_monocyte_ccr2_hi_proliferative_egress`、`fetal_macrophage_lyve1hi_proliferative_selfrenewal`、`fetal_macrophage_mhcii_hi_late_gestation`、`fetal_as_dc_axl_siglec6` [r1]
- **对照 context**: [[popescu2019_human_fetal_liver_haematopoiesis]]（单器官胎肝；本页器官覆盖更广但单器官深度更浅）
- **Conflict status**: 本批为单篇文献入库；与既有页在 marker 极性/富集方向上**无直接矛盾**（胎肝页的 `VCAM1+` 红系岛巨噬 ↔ 本页的巨噬 8 组为**互补粒度**，非冲突），故未在 `contradictions.md` 登记新条目[r1]
- **待补**: 17 pcw 之后的孕周（resident/effector memory T 的出现时点）；成熟粒细胞系的覆盖；成体–胎儿巨噬细胞「发育态匹配」的蛋白层验证；母源污染比例的逐器官报告 [r1]