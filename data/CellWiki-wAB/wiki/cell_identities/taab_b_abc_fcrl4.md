---
id: taab_b_abc_fcrl4
type: cell_identity
granularity: cell_state
title: Tumor-Associated Atypical B Cell (TAAB; c08_ABC_FCRL4; FCRL4+ ITGAX/TBX21+ CR2-low)
aliases: [TAAB, Tumor-associated atypical B cell, c08_ABC_FCRL4, c08_ABC-FCRL4, ABC_FCRL4, FCRL4+ atypical B cell, tumor-associated ABC, FCRL4-high memory B cell]
cl_id: CL:0000788
parent: b_cell
confused_with: [b_memory_abc_fgr, b_memory_classical_txnip, b_memory_ifn_response, b_memory_stress_response_hsp, germinal_center_b_lz_dz]
core_signature:
  rna:
    pos: [FCRL4, FCRL5, ITGAX, TBX21, CR2_core_low, CD86, BHLHE40, SPIB]
    neg: [CD3E, IGHD]
  protein:
    pos: [CD20, FCRL4, CD11c, CD86, CXCR3]
    neg: [CD3]
  chromatin:
    motifs: [SPIB, BHLHE40]
---

# Tumor-Associated Atypical B Cell (TAAB; c08_ABC_FCRL4)

> 肿瘤浸润 B 细胞中被重编程的「非典型」记忆 B 状态：`FCRL4+ ITGAX(CD11c)+ TBX21+ FCRL5+ CR2-low`，高 MHC-II 与高共刺激，空间上紧贴 `CXCL13+` CD4 T 细胞并接受最强 IL-21 信号；是体液免疫-T 细胞串磨的实验枢纽。

## Contexts

### Homo sapiens · Pan-cancer (tumor-infiltrating)
- **RNA** (`scRNA`, Yang 2024 pan-cancer B atlas): +FCRL4[r1], +FCRL5[r1], +ITGAX[r1], +TBX21[r1], +CD80[r1], +CD86[r1], +FAS[r1], +BHLHE40[r1], +SPIB[r1], lo:CR2[r1], lo:IGHD[r1], ~10% +PDCD1[r1]
- **MHC-II machinery**: elevated `HLA-DRA/HLA-DQB1/CD74` 与抗原加工呈递程序（高于其他 Bm 亚群）[r1]
- **Inflammatory receptors**: +IFNGR1[r1], +CXCR3[r1], +CCR1[r1]；**保留 `+CXCR5`**（与 CXCL13 轴上配体侧互配）[r1]
- **Protein** (`mIHC / 流式`, HCC 与 ICC, n=5): CD20+ FCRL4+；FCRL4+ 细胞较 FCRL4- 同伴 **CD11c、T-bet、CD86、HLA-DR、CXCR3 更高**[r1]
- **Chromatin** (`scATAC-seq`, BRCA 5 例术前/术后): 独立 scATAC 簇，TAAB marker 基因体 ±2 kb 处开放染色质；Seurat 跨模态 label transfer 解析 Bn / Bgc / FCRL4- Bm / **FCRL4+ Bm** / ASC[r1]
- **Δ abundance**: **tumor-enriched**（血、ANT 均低）；肿瘤内 B 细胞比例因癌种而悬殊（TIB 占 CD45+ 约 0% UM → 29.5% NPC）[r1]
- **Proliferation**: 循环 Bm 中 **52.6%** 被判为 TAAB；属增殖活跃 pool[r1]
- **Clonality** (`TRUST4` in silico BCR): 克隆扩增显著；SHM 与 CSR 水平 **高于 [[b_memory_abc_fgr]] 且赶上/超过 [[germinal_center_b_lz_dz]]**；与 TAAB 共享克隆的 ASC 呈 **IGHG1 偏倚**[r1]

### Homo sapiens · Pan-cancer (tumor-infiltrating) — 轨迹与空间 niche
- **Trajectory** (`STARTRAC pTrans`): 发育转移概率将 TAAB 与 [[b_memory_classical_txnip]] (c04) 及 [[b_memory_ifn_response]] (c07) 相连[r1]
- **Trajectory** (`RNA velocity / CellRank CFLARE`): c04/c07 → **c08 终末态**；driver-gene GAM 显示沿伪时间依次上调 ABC、共刺激、MHC-II 与炎症受体程序（见 [[scvelo_velocyto_cellrank_trajectory]]）[r1]
- **Spatial** (`mIHC` 4 panel, 12 tumors): TAAB 与 **CD4+ T 细胞中位距离 ~10 µm**（vs CD8+ T ~25 µm、CD68+ 髓系 ~25 µm）；<20 µm 内的 CD4 T **CD69 升高**，50–200 µm 者不高；TAAB–CD4 T 接合处 **HLA-DR** 富集[r1]
- **CellChat** (`CellChatDB.human`, 聚合 CXCL/CCL/XCR/CX3C 趋化网络): 与 CXCL13+ CD4 T 通过 `CD86–CD28`、`CD99–CD99`、`ADGRE5–CD55`、`ICAM1/ICAM2` 互作[r1]
- **IL-21 输入**: TAAB 在 Bm 各亚群中**接收最高的 IL-21 信号**；`IL21` 仅由 CXCL13+ CD4 T 表达（详见 [[il21_cxcl13_cd4_t_taab_axis]]）[r1]
- **Prognosis**: TAAB 签名 → **泛癌有利预后**，最强于 NSCLC、HCC、RCC、NPC；HNSC/COAD 呈相反趋势[r1]
- **Immunotherapy**: TAAB 签名在 **免疫治疗应答者**（NSCLC、黑色素瘤；anti-PD-1 / anti-CTLA-4 / 过继细胞治疗）中更高[r1]

### Homo sapiens · In vitro induction (CEA + CpG + anti-CD40)
- **Perturbation** (`体外刺激`): 人 B 细胞经 **癌胚抗原（CEA）+ CpG + anti-CD40** 联合刺激后诱导 `FCRL4`，即 ABC 表型可被「肿瘤抗原 + TLR9 + CD40 共刺激」三联再现[r1]

## Distinguishing

- **vs [[b_memory_abc_fgr]] (c09_ABC_FGR)**: 二者共享 ABC 签名（`+FCRL5/+ITGAX/+TBX21`），但 c09 为 **FCRL4-low**、**血富集**、SHM 低于 Bgc 且 CSR 低；c08 为 **FCRL4-high**、肿瘤富集、克隆扩增强。**FCRL4 是二者的关键区分点，且仅在肿瘤语境下显著上调**（见 [[abc_signature_fcrl4_fcrl5_itgax_tbx21]]）[r1]。
- **vs [[b_memory_classical_txnip]] (c04) / [[b_memory_ifn_response]] (c07)**: 二者被推为 TAAB 的前体（pTrans / velocity / CellRank），表现为 `-FCRL4`、ABC 签名低、血/过渡偏向；TAAB 为**终末态**[r1]。
- **vs [[germinal_center_b_lz_dz]]**: GCB 为 `+BCL6/+AICDA/+MKI67`、Bgc 限于 TLS 中心；TAAB 无 GC 程序、位于 TLS 外围邻近 CD4 T。注意 c08 的 SHM/CSR 水平可超 Bgc，**不能据 SHM 高低反推 GC 来源**（该起源问题仍悬而未决）[r1]。
- **vs [[b_memory_stress_response_hsp]] (c06)**: c06 为 `HSPA1A/HSPA1B/DNAJB1`-high、BCR 信号下调、**预后差**；TAAB 为 ABC 程序、预后好，二者方向相反[r1]。
- **vs [[plasma_cell]] / [[b_plasma_cell_ighg_mature]]**: TAAB 仍 `+MS4A1/+PAX5`、无 `SDC1/MZB1` 分泌程序；克隆共享的 ASC 已为 IGHG1+ 成熟浆细胞[r1]。

## Annotation Pitfalls

- **`FCRL4` 的语境依赖**：FCRL4 在非肿瘤 ABC（SLE/RA/HIV/疟疾/疫苗 comparator atlas, 370,451 cells）中仅**边际**上调，在肿瘤中才是 TAAB 的主导 marker。跨语境套用 FCRL4 门控会漏检或错判[r1]。
- **`TBX21`/`ITGAX` 的 3′ 端 dropout**：TF 与低丰度转录本在 10x 3′ 数据中高零膨胀，判定必须用亚群级 signature 而非单基因；蛋白层（T-bet、CD11c）证据来自 mIHC/流式[r1]。
- **`CR2` 判读为「低」而非阴性**：本状态为 `lo:CR2`，与 Bn/Bgc 的 CR2 高表达区分；不能用 `-CR2` 硬门控（会与部分活化 Bm 混淆）[r1]。
- **增殖簇的归属**：循环 B 簇（`MKI67+`）未单建类型，而是**按亲本谱系重新归派**；TAAB 占循环 Bm 的 52.6%——不要把 TAAB 当作「增殖态 B 细胞」的别名[r1]。
- **`IL10+` 不是谱系**：10x 中 `IL10` 几乎检不到；SMART-seq2 显示 IL10+ B 细胞**散布于各谱系**，属状态而非 TAAB 的专属特征[r1]。
- **scATAC 为跨样本迁移而非配对多组学**：TAAB 的 FCRL4+ 染色质证据来自 BRCA 独立 scATAC + label transfer，未做同细胞 RNA+ATAC 配对，属 Tier 裁量[r1]。
- **治疗与取样偏置**：主要分析限于**治疗未启动（treatment-naive）且 B 细胞 >50** 的样本；NPC/AML/CTCL 为活检取材；scRNA-seq 无配对 TLS 标注[r1]。

## References

- [r1] Yang, Y., et al. (2024). Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes. Cell. 10.1016/j.cell.2024.06.038 | year: 2024 | if: 45.5 | weight: 44.5
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点 `CL:0000788`（非典型 B 细胞)的借用[r2]；lineage 父级为 [[b_cell]]，本页 `granularity: cell_state`（组织/疾病语境下的 Bm 重编程状态）。
- 上游祖先与上下文：[[pan_cancer_b_cell_atlas_yang2024]]；特征页：[[abc_signature_fcrl4_fcrl5_itgax_tbx21]]、[[il21_cxcl13_cd4_t_taab_axis]]；克隆与轨迹方法页：[[trust4_bcr_reconstruction]]、[[scvelo_velocyto_cellrank_trajectory]]。
- 未决问题：**ABC 的 GC 来源 vs 濾泡外来源**（本例 c08 的 SHM/CSR 甚至超过 Bgc）[r1]。