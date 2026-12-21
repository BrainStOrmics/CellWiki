---
id: mait_cell_trav1_2_slc4a10_gzmk
type: cell_identity
granularity: cell_type
title: MAIT Cell (Chu c2; TRAV1-2+ SLC4A10+ GZMK+ KLRB1-hi) with MAIT-like c1 (TRAV1-2-low, SLC4A10-absent)
aliases:
- MAIT c2
- MAIT_c2
- MAIT-like c1
- MAIT-like
- TRAV1-2+ SLC4A10+ GZMK+ MAIT
- KLRB1-hi MAIT (Chu 2023)
- chu2023 MAIT
- cd8_t_c7_slc4a10_mait_like_nsclc
- CD8-C7-SLC4A10 MAIT-Like T Cell — SLC4A10+ with distinct αβ TCR; excluded from exhaustion trajectory
- CD8-C7-SLC4A10
- CD8-C7
- C7_CD8-SLC4A10
- SLC4A10+ MAIT-like CD8 T cell (NSCLC)
- t_cd8_mait_slc4a10
- SLC4A10+ MAIT-Like CD8+ T Cell
- T_CD8_c09-SLC4A10
- MAIT-like CD8 T cell
- SLC4A10+ CD8 T cell
cl_id: CL:0000911
parent: t_cell
confused_with:
- cd8_t_mait_klrb1
- nkt_cell_cd8_fcgr3a_cytotoxic
- nkt_cell_eomes_xcl1_tissue_resident
- cd8_t_cell
- cd8_t_c6_layn_exhausted_terminal_nsclc
- t_cd8_tnf_ifng
- t_cd8_naive_lef1
core_signature:
  rna:
    pos:
    - KLRB1
    - SLC4A10
    - GZMK
    - ZBTB16
    - RORC
    - CD40LG
    - LTB
    - CD8A
    - CD3D
    lo:
    - PDCD1
    - CXCL13
    neg:
    - CD4
    - LAYN
    - PDCD1
    - LEF1
  tcr:
    pos:
    - TRAV1-2
---

# MAIT Cell (Chu c2; TRAV1-2+ SLC4A10+ GZMK+ KLRB1-hi) with MAIT-like c1

> The **`c2` MAIT cluster** of the pan-cancer T-cell atlas of Chu et al.: MR1-restricted, innate-like T cells anchored on the semi-invariant TCRα **`TRAV1-2`**, the transporter **`SLC4A10`**, **`GZMK`** and **`KLRB1`-high**. The same atlas also resolves a companion **`c1` MAIT-like** cluster that is **`TRAV1-2`-low and `SLC4A10`-absent** — a state that must be kept apart from true MAIT[r1].

## Contexts

### Homo sapiens · Pan-cancer (primary tumor / metastasis / adjacent normal)
- **RNA** (`scRNA`, 308,048 T cells, 486 samples, 324 individuals, 27 datasets, 16 cancer types + 9 normal tissues; Seurat v4 rPCA integration, SNN clustering): +KLRB1[r1], +SLC4A10[r1], +GZMK[r1], +ZBTB16[r1], +RORC[r1], +TRAV1-2[r1], lo:PDCD1[r1], lo:CXCL13[r1], -CD4[r1]
- **Cluster label**: `c2` (MAIT) and `c1` (MAIT-like) within the MAIT compartment of the atlas' 6-lineage / 32-state vocabulary (CD4, CD8, Tgd, NKT, MAIT, proliferative) — the cluster strings stay in `aliases`, the identity `id` is the biological name[r1]
- **The MAIT-like caveat is the atlas' own**: `c1` is **`TRAV1-2`-low** and **`SLC4A10`-absent** — i.e. the two genes that carry the MAIT identity are missing. Treat `c1` as a MAIT-adjacent/MAIT-like state and **do not** use it to extend the MAIT gate; likewise do not use its marker absence to re-label it as NKT or CD8 effector memory[r1]
- **Effector polarity — `GZMK` high, not granzyme-B high**: `GZMK` with `KLRB1` and a `TCF7`/`IL7R`-leaning resting core is the MAIT pattern; the atlas' cytotoxic TEFF clusters (c2/c8/c10/c11) are `FGFBP2`/`CX3CR1`/`FCGR3A`/`KLRG1`-anchored and the CD8 TEX cluster (c1) is `HAVCR2`/`LAG3`/`TIGIT`/`PDCD1`/`CTLA4`/`LAYN`/`CXCL13`/`ENTPD1`/`TNFRSF9`-high — MAIT is `lo:PDCD1`/`lo:CXCL13` and is **not** part of that exhaustion axis[r1]
- **Trajectory placement**: the Monocle3 CD8 path runs TN (c3/c13) → t-TEFF (c0) → terminal TEFF | p-TEX → TEX | divergent TSTR; the MAIT compartment is a **separate lineage branch** in the atlas' hierarchical clustering and is not a node on that CD8 trajectory[r1]
- **Co-occurrence structure**: the atlas' positively co-occurring module is **TEX + TREG + TFH** (negatively correlated with **TN / TEFF / CD4 CTL** in primary tumors; TEX mutually exclusive with TN/TEFF in metastases) — MAIT, being innate-like and non-exhausted, is not a member of that block[r1]
- **Not a resistance state**: the immunotherapy-resistance axis of the atlas is **high CD4/CD8 TSTR + low CD4 TFH** (RCC, melanoma; not urothelial cancer); TSTR states are `HSPA1A`/`HSPA1B`-high and were confirmed in-situ in lymphocyte aggregates and near hypoxic cancer-cell domains. MAIT is not among the reported resistance or response states[r1]
- **No spatial, protein or clonality readout for MAIT in this atlas**: the spatial layers target `CD3D` + `HSPA1A`/`HSPA1B` (TSTR); paired scTCR-seq was limited across the 27 source datasets, so the `TRAV1-2` call here rests on transcript detection in the integrated scRNA matrix, not on VDJ sequencing[r1]
- **Cohort caveats**: 27 datasets integrated (batch/platform residual confounders remain); no paired primary–metastatic design; Visium lacks single-cell resolution; dissociation-induced heat-shock artifact was addressed for TSTR only[r1]

<!-- merged from cd8_t_c7_slc4a10_mait_like_nsclc -->
### Homo sapiens · Lung (NSCLC / treatment-naive; tumor, adjacent normal, peripheral blood)
- **RNA** (`plate-based deep full-length scRNA-seq` + paired αβ TCR, 12,346 T cells / 14 treatment-naive patients — 11 LUAD + 3 SqCC; 16 clusters via t-SNE + densityClust): +SLC4A10[r2]（簇名即由此基因而来）
- **Cluster label**: `CD8-C7-SLC4A10` —— 7 个 CD8 簇（C1-LEF1, C2-CD28, C3-CX3CR1, C4-GZMK, C5-ZNF683, C6-LAYN, C7-SLC4A10）之一；原簇字符串收入 `aliases`，`id` 去前缀[r2]
- **TCR repertoire**: 该簇携带**独特的 αβ TCR 谱系** —— 其 clonotype 与常规 CD8 簇（C1–C6）不构成共享池，是作者把它从轨迹推断中剔除的直接依据[r2]
- **被显式排除于轨迹**: **Monocle v2 CD8 轨迹（n=3,700）明确以排除本簇为前提**；轨迹节点为 C1（naïve）↔ C6（耗竭）两极为两端，C2/C4/C5 为中间节点 —— `C7` 不在其中[r2]
- **定位**: 属于 **non-conventional / innate-like T 细胞**分支（同批次另有 `CD4` 侧非传统群体），而非 CD8 效应—耗竭连续谱[r2]
- **克隆行为**: 不在「克隆扩增最高」的簇之列（克隆扩增与跨部位共享的极值见 [[cd8_t_c3_cx3cr1_effector_migratory_nsclc]]）[r2]
- **组织分布 caveat**: 本队列按 **CD3/CD4/CD8/CD25 FACS 分选**后建库，`SLC4A10+` MAIT 样细胞在 CD8 门内的实际捕获量受分选门与捕获深度限制；作者未给出该簇的逐部位定量（见 Annotation Pitfalls）[r2]

### Homo sapiens · Lung (NSCLC / treatment-naive)
- **跨队列对照（不复现门控，仅记录）**: 同队列的 `CD4-C3-GNLY`（[[cd4_t_c3_gnly_cytotoxic_effector_nsclc]]）等常规 CD4 簇与本簇共享「SLC4A10+ 非传统」以外的区室逻辑；**`SLC4A10` 在常规 CD8 效应—耗竭轨迹上不是节点标志**，不参与 [[cd8_t_c6_layn_exhausted_terminal_nsclc]] 的耗竭评分[r2]

<!-- merged from t_cd8_mait_slc4a10 -->
### Homo sapiens · PBMC (COVID-19 / severe)
- **RNA** (`10x 5' scRNA`): +SLC4A10[r3], +CD40LG[r3], +LTB[r3]；簇标签 `T_CD8_c09-SLC4A10`[r3]
- **Frequency**: COVID-19 中显著减少，**重症者减幅最大**；但论文的组成学分析表同时将本簇列入「进展期–重症高富集」组，需按比例表与富集表分开解读（见 Annotation Pitfalls）[r3]
- **TCR repertoire** (`STARTRAC`, 仅 >5 细胞的克隆): TCR 多样性随年龄强烈下降——**R=−0.54, p=1.26×10⁻¹²**；女性与年轻个体 TCR 多样性更高，进展期重症低于中症[r3]
- **Hyper-inflammatory calling**: 双阳性——cytokine score 与 `HALLMARK_INFLAMMATORY_RESPONSE` 均 p<0.0001（口径见 [[covid_cytokine_storm_scores]]）[r3]
- **Progression-severe enrichment**: 在患者亚型分层中与 `Mono_c1`/`T_CD8_c06`/`Mono_c3` 一同列为进展期–重症高富集簇[r3]

## Distinguishing

- **vs [[cd8_t_mait_klrb1]] (cross-tissue MAIT)**: the cross-tissue record is anchored on `TRAV1-2`/`SLC4A10`/`KLRB1`/`ZBTB16`/`RORC` with **tissue-biased TRAJ usage** (`TRAJ33` spleen/liver; `TRAJ12` liver; `TRAJ29`/`TRAJ36` jejunum) established from paired scVDJ-seq in 12 organ donors. Chu c2 shares the core markers but carries **no TRAJ-level evidence** — the tissue-skewed TRAJ claim belongs to the cross-tissue atlas only[r1].
- **vs [[cd8_t_mait_klrb1]] (NSCLC `CD8T_MAIT_KLRB1`)**: that record is the tumour-infiltrating MAIT of a neoadjuvant anti-PD-1 NSCLC cohort, `KLRB1⁺ CEBPD⁺ LTB⁺ IL7R⁺ TCF7-hi` with `GZMK` medium, and is enriched in the TIME-Teff archetype (best RFS). Chu c2 is the pan-cancer counterpart with `GZMK` as an explicit anchor and `KLRB1`-high; the `CEBPD`/`LTB` module and the TIME-archetype enrichment belong to the NSCLC cohort, not to this page[r1].
- **vs [[nkt_cell_cd8_fcgr3a_cytotoxic]] (NKT c0)**: the NKT c0 cluster is `FCGR3A⁺` with a full cytotoxicity + chemokine program and is decreased in primary tumors; MAIT is `GZMK⁺ KLRB1-hi` with no `FCGR3A` cytotoxic anchor and no `TRAV1-2`-independent effector module[r1].
- **vs [[nkt_cell_eomes_xcl1_tissue_resident]] (NKT c4)**: c4 is `EOMES⁺ CXCR6⁺ XCL1/XCL2⁺ TIGIT⁺ LAG3⁺` (inhibitory KIRs); MAIT carries `SLC4A10`/`TRAV1-2` and lacks the residency/XCL1 module[r1].
- **vs [[cd8_t_cell]] (conventional CD8)**: conventional CD8 memory/effector lacks the semi-invariant `TRAV1-2` TCRα and the `SLC4A10` transporter; both can be `GZMK⁺` — `GZMK` alone is never the discriminator[r1].
- **vs the `MAIT-like` c1 cluster of the same atlas**: `c1` is `TRAV1-2`-low and `SLC4A10`-absent; if a cell lacks both anchors it belongs to c1, and the MAIT gate must not be loosened to include it[r1].
- **vs CD8 TEX**: `KLRB1` can co-occur with exhaustion markers on other innate-like cells; the MAIT call requires `lo:PDCD1`/`lo:CXCL13` plus the `TRAV1-2`/`SLC4A10` anchors[r1].

<!-- merged from cd8_t_c7_slc4a10_mait_like_nsclc -->
- **vs [[mait_cell_trav1_2_slc4a10_gzmk]]（COVID-19 PBMC 的 `T_CD8_c09-SLC4A10`）**: 同一 `SLC4A10` MAIT-like 语义，但该页来自 **PBMC + COVID-19** 语境并叠加 `+CD40LG/+LTB` 与 `-LEF1`；本页来自 **NSCLC 肿瘤/癌旁/血** 语境，判别依据是**非重叠 αβ TCR**与「被排除于 CD8 轨迹」这一操作性判据。两页为不同队列的独立记录，簇名不得互认[r2]。
- **vs [[cd8_t_mait_klrb1]]（NSCLC neoadjuvant anti-PD-1 的 `CD8T_MAIT_KLRB1`）**: 该页以 `KLRB1/CEBPD/LTB/IL7R/TCF7hi` 为门控、并在 TIME-Teff 中富集；本页的锚点是 `SLC4A10` + 独特 TCR，且该队列**未报告 CEBPD/LTB/IL7R 模块**。二者都属 MAIT/MAIT-like 家族，但**标记面板不同、队列不同**，不可互相替代[r2]。
- **vs [[cd8_t_mait_klrb1]]（父页，`TRAV1-2+ SLC4A10+` 多组织 MAIT）**: 父页定义依赖**半恒定 `TRAV1-2` TCRα + 组织特异的 TRAJ 使用**；本页在 Guo 2018 中**只以 `SLC4A10` + 独特 TCR 谱系**描述，作者未报告 TRAV1-2/TRAJ33 的逐细胞读数 —— 因此本页挂接父页是**实体归并（inference）**，不是对该簇半恒定 TCRα 的直接证明[r2]。
- **vs [[cd8_t_c6_layn_exhausted_terminal_nsclc]]（C6 终末耗竭）**: C6 为 `LAYN+ ITGAE-hi PDCD1/CTLA4/HAVCR2/LAG3/TIGIT-hi`、肿瘤**专属**、耗竭轨迹**终点**；本簇被排除于该轨迹、`PDCD1`-low，且 TCR 池与 C1–C6 不重叠[r2]。
- **vs [[cd8_t_c4_gzmk_pre_exhausted_trm_like]] / [[cd8_t_c5_znf683_pre_exhausted_trm_like]]**: 这两个「pre-exhausted Trm-like」是轨迹**中央节点**；`C7` 因 TCR 独特性被移出轨迹，故不得用 C4/C5 的 Trm 门控（`ITGAE/PDCD1` 极性）判读 C7[r2]。
- **vs [[cd8_t_cell]]（常规 CD8 谱系门控）**: 常规 CD8 以 `CD8A/CD8B/CD3D/CD3E` + 细胞毒/记忆程序定义；本簇在同样的 CD8 分选门内，但凭 `SLC4A10` 与独特 αβ TCR 归为非传统分支[r2]。

<!-- merged from t_cd8_mait_slc4a10 -->
- **vs [[cd8_t_cell]]（基线）**: 保留 `CD8A/CD3D`，叠加 `+SLC4A10/+CD40LG/+LTB` 且 `-LEF1`[r3]。
- **vs [[t_cd8_naive_lef1]]**: 该簇 `+LEF1` 且为 naive/中央记忆态，`SLC4A10-`[r3]。
- **vs [[t_cd8_tnf_ifng]]**: 本簇 `SLC4A10+ CD40LG+`，不以 `TNF/CCL4/IFNG` 为定义特征[r3]。
- **TCR Vα7.2 佐证**: `SLC4A10` 为 MAIT 谱系相关的转运体标志，与 `tcr:Vα7.2` 及 `KLRB1/CD161` 类特征是常用补充门控（本数据集未逐细胞报告 TRAC/VDJ 恒定链）。

## Annotation Pitfalls

- **`KLRB1`(CD161) is not MAIT-specific**: it is on NK cells, `KLRB1⁺` Tregs ([[cd4_treg_klrb1]]) and other innate-like T cells — never gate MAIT on `KLRB1` alone.
- **`SLC4A10` is a low-copy transporter and drops out** in droplet data; where a `TRAV1-2` signal exists, assign on the pair and record the dropout risk; where neither is detected, the cell is `MAIT-like` (c1) by this atlas' own definition — the two must be kept as separate labels.
- **No VDJ confirmation**: the `TRAV1-2` call here is transcript-level from the integrated scRNA matrix, not from paired scTCR-seq (TCR coverage was limited across the 27 datasets); the cross-tissue `TRAJ` evidence ([[cd8_t_mait_klrb1]]) cannot be transferred to this cohort.
- **`GZMK` is a shared memory-T gene**: `GZMK` marks t-TEFF (c0), TCM (c6) and CD8 effector-memory cells in the same atlas; a `GZMK⁺KLRB1⁺` cell still requires the lineage/TCR anchor decision.
- **`ZBTB16`(PLZF) and `RORC` are shared with other innate-like populations** (γδ T, ILC3, some NKT) — they support, but do not define, the MAIT call.
- **Cluster numbering collides across lineages**: `c2` is the MAIT cluster here, but `c2` is also the **TEFF** cluster in the CD8 partition, the **activated Treg** in the CD4 Treg sub-partition, and `c2` appears in the TFH sub-partition as a transitional state — always qualify the cluster string with its lineage.
- **`MAIT-like` is not "MAIT with dropout"**: the atlas defines c1 by the *absence* of the two anchors; a cluster-level absence in the integrated matrix is a different statement from a per-cell dropout. Do not silently relabel c1 cells as MAIT.
- **Integration-driven boundaries**: Seurat v4 rPCA over 27 datasets with cell-cycle genes removed from HVG selection, cycling cells clustered separately, SNN clustering, ROGUE purity scoring — the MAIT/MAIT-like boundary and the MAIT/CD8-effector-memory boundary are resolution- and integration-sensitive.
- **Automatic annotation dependence**: labels were assigned with TCellMap automatic alignment against reference atlases; the reference vocabulary decides whether a `KLRB1⁺GZMK⁺` cell lands in c2, c1 or a CD8 memory cluster.
- **Dissociation heat-shock confound**: `HSPA1A`/`HSPA1B` overlay clusters across the atlas and are the TSTR discriminator — a MAIT cell with heat-shock signal is not thereby a TSTR cell (see [[dissociation_heat_shock_artifact_in_situ_control]])[r1].
- **No functional/antigen validation**: no MR1-tetramer, metabolite-presentation or MR1-blocking assay is reported; the MR1-restricted reading is inherited from the marker definition of `TRAV1-2`/`SLC4A10`, not demonstrated in this cohort.

<!-- merged from cd8_t_c7_slc4a10_mait_like_nsclc -->
- **「被排除于轨迹」是操作性决定，不是「不参与肿瘤免疫」**: 作者剔除 C7 的理由是**其 TCR 不与常规 CD8 簇共享**（无法用 clonotype 支持状态转换），而非证明该簇与肿瘤无关。引用时不得写成「C7 与 NSCLC 无关」[r2]。
- **`SLC4A10` 是低拷贝转运体，droplet/plate 均易 dropout**: 单细胞 `SLC4A10-` 不足以排除 MAIT-like 身份；反过来，`SLC4A10+` 单基因也不足以判定本簇 —— 须联合**独特 αβ TCR**（本队列可用的关键判据）[r2]。
- **`KLRB1`(CD161) 不是 MAIT 特异**: 见 [[cd8_t_mait_klrb1]] 与 [[cd8_t_mait_klrb1]] 的同类警告；NK 细胞与部分 Treg 亦表达，绝不可作为唯一门控[r2]。
- **C7 的组织分布未被定量报告**: 该队列的「血/癌旁富集或肿瘤富集」结论主要建立在 C3、CD4-C3 等簇上（R_O/E 统计）；本簇未被列入该富集分析的显著项，故**不得为 C7 编造组织偏倚**（包括「癌旁主导」）[r2]。
- **分选门会裁剪 MAIT 区室**: 建库来自 `CD3/CD4/CD8/CD25` FACS 门；MAIT 群体有一部分为 `CD8⁻`/`CD4⁻` 双阴性或 `CD8lo`，会被 CD8 门漏掉 → 本簇的丰度不是 MAIT 在肺内的真实丰度[r2]。
- **原簇名不得泄漏进 `id`**: `CD8-C7-SLC4A10` 属 `aliases`；`cd8_t_c7_slc4a10_mait_like_nsclc` 已去簇编号前缀[r2]。
- **跨队列 MAIT 记录已有多页并存**: [[cd8_t_mait_klrb1]]（多组织健康）、[[mait_cell_trav1_2_slc4a10_gzmk]]（COVID-19 PBMC）、[[cd8_t_mait_klrb1]]（NSCLC neoadjuvant）与本页（NSCLC treatment-naive）各自保留；**禁止**据其中一页的门控否定另一页的簇归属，亦**禁止**将其合并为单簇[r2]。
- **全长 plate-based 与 10x UMI 数据不可直接比**: 本队列为 plate-based 全长测序（~1.04M read pairs/细胞），与 10x 的检出灵敏度不同；跨平台比较 `SLC4A10` 阳性率须先做平台校正[r2]。
- **簇数 16 来自一次性密度聚类**: t-SNE + densityClust 的 16 簇划分（9,055 cells）为作者一次性命名，`C7` 与 C6 的边界未报告逐细胞可信度；重建注释时应重跑聚类而非硬套 7 个 CD8 标签[r2]。

<!-- merged from t_cd8_mait_slc4a10 -->
- **「分数双阳性」与「频率下降」并不矛盾**: 该簇细胞在重症中被判定为高炎症，同时其**比例**在重症中下降；两者分别描述细胞内在程序与群体组成[r3]。
- **论文内部富集方向不一致（组成表 vs 富集表）**: 该簇在「COVID-19 中减少、重症最显著」的叙述下，又被列入 progression-severe 高富集组；这是论文两套统计口径（簇比例 ANOVA vs 组成组别富集）未对齐所致，**两说并存**（见 contradictions.md）。
- **STARTRAC 排除小克隆**: 仅统计 >5 细胞克隆，TCR 多样性绝对值可能高估[r3]。

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2
- [r2] Guo, X., et al. (2018). Global characterization of T cells in non-small-cell lung cancer by single-cell sequencing. Nature Medicine. 10.1038/s41591-018-0045-3 | year: 2018 | if: 58.7 | weight: 54.7
- [r3] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Zhang, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. | year: 2021 | if: 45.5 | weight: 43

## Notes

- `cell_type` child of [[t_cell]] (innate-like / unconventional T branch); one of the 6 lineages (CD4, CD8, Tgd, NKT, MAIT, proliferative) of the pan-cancer atlas context [[pan_cancer_t_cell_atlas_chu2023]].
- Cross-cohort MAIT records retained alongside this page: [[cd8_t_mait_klrb1]] (cross-tissue, TRAJ-level), [[cd8_t_mait_klrb1]] (NSCLC tumour-infiltrating, TIME-Teff-enriched). All three share `cl_id` `CL:0000911` but differ in cohort and in the marker/TCR evidence available — state the cohort when gating.
- Companion unconventional states of the same atlas: [[nkt_cell_cd8_fcgr3a_cytotoxic]] (c0), [[nkt_cell_eomes_xcl1_tissue_resident]] (c4).
- Contrast states: [[cd8_t_trm_il7r_prdm1_itga1]] (c12 TRM), [[cd8_t_tcm_gzmk_ccr7_dkk3]] (c6 TCM), [[cd8_t_tstr_hspa1a_stress_response]] (c4 TSTR).

<!-- merged from cd8_t_c7_slc4a10_mait_like_nsclc -->
- 队列语境：[[guo2018_nsclc_t_cell_scrnaseq_atlas]]（12,346 T cells / 14 treatment-naive NSCLC；血–癌旁–肿瘤配对 + 8,038 cells 配对 αβ TCR）。
- 轨迹方法学与「MAIT 被剔除」的操作定义见 [[monocle2_branched_exhaustion_trajectory_nsclc]]。
- 同区室伙伴：[[cd8_t_c3_cx3cr1_effector_migratory_nsclc]]、[[cd8_t_c4_gzmk_pre_exhausted_trm_like]]、[[cd8_t_c5_znf683_pre_exhausted_trm_like]]、[[cd8_t_c6_layn_exhausted_terminal_nsclc]]。
- 与其他队列 MAIT 记录的边界见 `## Distinguishing`（本页为 NSCLC treatment-naive 的 `SLC4A10+` 独特-TCR 记录）。
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `cd8_t_c7_slc4a10_mait_like_nsclc` (`CD8-C7-SLC4A10 MAIT-Like T Cell — SLC4A10+ with distinct αβ TCR; excluded from exhaustion trajectory`) into `mait_cell_trav1_2_slc4a10_gzmk` with lossless `[rN]` preservation.

<!-- merged from t_cd8_mait_slc4a10 -->
- 谱系共性门控见 [[cd8_t_cell]]；同论文的年龄–TCR 多样性结论在本簇最强（R=−0.54），可作为一般趋势的上界参考。
- γδ T 细胞簇 `T_gdT_c14-TRDV2` 在重症同样下降，但与本簇谱系不同。
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `t_cd8_mait_slc4a10` (`SLC4A10+ MAIT-Like CD8+ T Cell`) into `mait_cell_trav1_2_slc4a10_gzmk` with lossless `[rN]` preservation.
