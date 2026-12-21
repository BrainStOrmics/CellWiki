---
id: cd4_treg_tnfrsf9
type: cell_identity
granularity: cell_state
title: Activated 4-1BB+ Regulatory T Cell (TNFRSF9+ Treg)
aliases:
- c13_CD4_Treg_TNFRSF9
- TNFRSF9+ Treg
- 4-1BB+ Treg
- activated tumor Treg
- regulatory_t_cell_chromatin_atac_cluster12_2
- Regulatory T Cell Chromatin State — T/NK Cluster 12.2 (site/gene specificity scores)
- cluster 12.2
- Louvain subcluster 12.2 (sci-ATAC mouse atlas)
- Treg cluster 12.2
- 调节性T细胞染色质簇 12.2
- regulatory_t_cell_foxp3_chromatin
- Regulatory T Cell (snATAC Chromatin State, FOXP3-Accessible)
- Treg snATAC cluster
- FOXP3-accessible Treg chromatin state
- PBMC Treg cluster
- cd4_t_treg_tnfrsf9
- CD4_C12-CTLA4 Tumour Treg (FOXP3+ CTLA4+; high-expansion subsets TNFRSF9+ TIGIT+)
- CD4_C12-CTLA4
- CD4_C12_CTLA4
- c27_CD4_Treg-CTLA4
- tumour Treg
- Treg-CTLA4
- TNFRSF9+ TIGIT+ Treg
- activated tumour Treg
cl_id: CL:0000815
parent: cd4_treg
confused_with:
- cd4_treg
- cd8_t_exhausted_layn
- nk_cell
- early_lymphoid_t_lymphocyte_gata3
- naive_t_cell_chromatin_t1d_enriched
- cd4_t_cell
- cd4_treg_il10_gut_niche
- cd4_t_treg_il17_rorc
- cd4_treg_klrb1
core_signature:
  rna:
    pos:
    - FOXP3
    - TNFRSF9
    - IL2RA
    - CTLA4
    - TIGIT
    - IKZF2
    lo:
    - KLRB1
    - IL7R
    neg:
    - CD8A
    - Ncr1
    - IL10
  chromatin:
    motifs:
    - FOXP3
    - IL2RA_enhancer
    open:
    - FOXP3_gene_body
    - treg_specific_cCRE
---

# Activated 4-1BB+ Regulatory T Cell (TNFRSF9+ Treg)

> Tumor-enriched, strongly activated Treg state expressing the 4-1BB costimulatory receptor `TNFRSF9`; a tumor-enriched-program member whose abundance decreases with good response.

## Contexts

### Homo sapiens · Colorectum (CRC / neoadjuvant anti-PD-1)
- **RNA** (`10x 3' scRNA + scTCR-seq`): +FOXP3[r1], +TNFRSF9[r1], +IL2RA[r1], +CTLA4[r1], +TIGIT[r1], lo:KLRB1[r1], lo:IL7R[r1], -CD8A[r1]
- **Cluster**: `c13_CD4_Treg_TNFRSF9`; contrasted with `c12_CD4_Treg_KLRB1` (resting / normal-tissue Treg)[r1]
- **Tissue distribution**: tumor-enriched relative to adjacent normal[r1]
- **Program loading**: member of the tumor-enriched / immunosuppressive program ([[tme_program_tumor_enriched_nmf4]]); also contributes to the lymphoid/stromal mixed program[r1]
- **Response association**: **negative therapeutic index (Ti)** — decreasing abundance tracks good response; program-level dynamics show NMF4 falling in CR and persisting/rising in PR (CR vs PR `P`=0.036; PR vs SD `P`=0.025; ANOVA `P`=0.013)[r1]
- **Niche**: co-enriched with [[lamp3_dendritic_cell]] and [[cd8_t_exhausted_layn]] inside the tumor-enriched program[r1]
- **Spatial context** (`mIF` TLS architecture): dense `CD20+` B cell follicle with perifollicular `CD8+` T cells and only **sparse intrafollicular `CD4+`** cells — activated Tregs are not a TLS-core component[r1]

### Homo sapiens · Rectum (LARC / total neoadjuvant therapy)
- **RNA** (`10x 5' scRNA + scTCR-seq`, 92 samples / 619,635 cells): the cognate LARC cluster is `CD4-Treg-TNFRSF9` (4-1BB+), one of the two dominant Treg clusters alongside [[cd4_treg_klrb1]] (`CD4-Treg-KLRB1`)[r2]
- **TCR clonal dynamics**: Treg clonotypes are **expanded post-nRT**; Treg frequency itself **↑ post-nRT**[r2]
- **Treatment dynamics**:
  - **Decreases post-nCT** (FOLFOXIRI) and **post-TNT** (5 × 5 Gy → 6–8 cycles FOLFOXIRI), the paired pre/post TNT drop being driven by the `TNFRSF9+` subset[r2]
  - Distinct from [[cd4_treg_klrb1]], which is the second dominant Treg cluster in the same cohort[r2]
- **Denominator of the therapeutic ratio**: the **CD8/Treg ratio** — specifically **CD8 / `CD4-Treg-TNFRSF9`** — **falls post-nRT but rises post-TNT** (paired n=4), and is proposed as the immunological basis of the benefit of TNT over nRT/nCT (see [[cd8_treg_ratio_tnt_response_axis]])[r2]
- **Prognosis**: the `4-1BB+` Treg (TNFRSF9+) state is associated with **worse prognosis**[r2]
- **Context on proliferation**: proliferation signals fall globally post-treatment, so the rise in Treg frequency post-nRT and the fall post-TNT reflect recruitment/retention or selective loss rather than local expansion/contraction[r2]
- **Cohort**: n=26 pMMR/MSS LARC (SYSUCC), tumours <10 cm from the anal verge, treatment-naive at baseline; response by pCR/cCR — see [[larc_total_neoadjuvant_therapy_gao2025]]; TNT arm 73% PR / 27% CR[r2]

### Homo sapiens · Colorectum (CRLM / primary tumour + liver metastasis, treatment-naive)
- **RNA** (`10x 5' GEX + VDJ CD45+ scRNA`, 323,444 cells / 101 samples / 17 patients): the cognate CRLM cluster is `c27_CD4_Treg-CTLA4` — +FOXP3[r3], +CTLA4[r3], +CCR8[r3], +LAYN[r3], +TIGIT[r3]
- **PhenoAligner 分型**: **M-type**（表型对齐原发肿瘤 Pri.CT）[r3]
- **跨部位克隆共享（本簇最突出的性质）**: Pri.CT 与 Liv.Mets 之间 **188 unique Pri.CT / 252 shared / 316 unique Liv.Mets** 克隆型；超几何检验 **`p` = 5.32 × 10⁻⁷⁵** —— 全 T 细胞区室中**共享最强**的 CD4 簇[r3]
- **STARTRAC-migr**: 本簇是**唯一** Pri.CT↔Liv.Mets 迁移指数**高于**肿瘤↔非肿瘤配对的 CD4 簇 → 判读为**共享外周前体**而非持续迁移[r3]
- **RNA velocity** (`velocyto`/`scVelo`): **`c25_Treg-FOXP3`（血样/血源样）→ `c27_Treg-CTLA4`**（`p` < 0.001）→ 外周 `Treg-FOXP3` 被提议为两处病灶的共同前体[r3]
- **CRLM vs 非转移性 CRC**: 在 CRLM 患者 **Pri.CT 中显著高于非转移性 CRC**（one-tailed Wilcoxon `p` < 0.05）→ 转移性原发灶的免疫抑制生态位更强[r3]
- **与同队列 Treg 对照**: 与 [[cd4_treg_il10_gut_niche]]（`c26_CD4_Treg-IL10`）形成对照 —— 后者克隆型为**原发灶专属/与肝转移互斥**，属黏膜生态位诱导型[r3]
- **Cohort**: [[crc_liver_metastasis_multiregion_liu2022]]（17 treatment-naive CRLM；Pri.CT / Adj.Col / MLN / Liv.Mets / Adj.Liv / 外周血 6 部位配对；P0410 未纳入原发-转移比较）

<!-- merged from regulatory_t_cell_chromatin_atac_cluster12_2 -->
### Mus musculus · Spleen / lymphoid-rich samples (normal, adult 8-week male C57BL/6J)
- **Chromatin** (`sci-ATAC-seq`, combinatorial indexing): 簇 **12.2 判为 regulatory T cells**，判别依据为 **site/gene specificity scores**（不是单基因可及）[r4]
- **簇 12 的亚簇骨架（同批对照）**：**12.3 = NK 细胞**（见 [[nk_cell]]）；**12.5 = T 细胞发育态**（DA 位点最少，**359** 个；**GATA3** motif 高度 influential，见 [[early_lymphoid_t_lymphocyte_gata3]]）；12.1 与 12.2 同列于哮喘/过敏性鼻炎富集名单[r4]
- **遗传度富集（UK Biobank 405 性状扫描）**：**哮喘（asthma）与过敏性鼻炎（allergic rhinitis）→ T 细胞亚簇 12.1 / 12.2**；这是 273 个富集性状之一（N_eff ≥ 5,000，h² ≥ 0.01）[r4]
- **curated 32 表型侧**：**自身免疫（lupus、celiac、Crohn's）→ leukocytes**（泛白血球层，未细分到 Treg）；**IgA deficiency → T 细胞簇**成为 notable hit[r4]
- **簇内数据稀疏性**：sci-ATAC per-cell unique reads 中位数在 8,743（小脑）到 23,456（前额叶皮层）之间；全部分析基于**簇级 pseudo-bulk**，只有**常见细胞类型有统计效力**[r4]
- **Spatial**：无空间读出[r4]

### Mus musculus · Multi-tissue (cross-tissue identity scale)
- **髓系 vs 内皮的组织轴对照（重要语境）**：本图谱中**内皮**重聚类给出 9 个亚簇，**9/9 全部组织偏置**（5/9 >90% 单组织，见 [[tissue_biased_endothelium_chromatin_specialization]]），而**髓系/淋巴**染色质轮廓**总体跨组织共享**；淋巴侧（T/NK/ILC）在本图谱中**未按组织拆分**，说明**Treg 染色质态在本图谱中被视为组织通用**[r4]

<!-- merged from regulatory_t_cell_foxp3_chromatin -->
### Homo sapiens · PBMC (normal)
- **Chromatin** (`10x scATAC`): open:FOXP3_gene_body[r5], open:treg_specific_cCRE[r5], motif:FOXP3[r5]; T1D credible-set cCRE enrichment Z=3.26 (FDR-significant; below naive T 5.57, memory CD8+ 4.80, activated CD4+ 4.62, cytotoxic CD8+ 4.49 and adaptive NK 3.50)[r5]
- **Chromatin** (`scATAC` architecture): **448,142 cCREs** called across 28 clusters (mean 77,812/cluster), of which **25,436 are cell-type-specific**; **1,028,428 Cicero distal cCRE–promoter co-accessibility links** (score >0.05, ≤500 kb, promoter = ±500 bp of GENCODE v19 TSS) provide the regulatory wiring for this cluster[r5]
- **RNA** (`scRNA` reference, label transfer): annotation transferred from the 90,495-cell / 29-cluster public PBMC+islet scRNA reference; Treg identity itself is chromatin-established here[r5]

<!-- merged from cd4_t_treg_tnfrsf9 -->
### Homo sapiens · Colorectum (CRC, treatment-naive)
- **RNA** (`plate-based full-length scRNA + paired TCRαβ`, 10,805 post-QC T cells / 12 patients; 8 MSS + 4 MSI-H): +FOXP3[r6], +CTLA4[r6], +IL2RA[r6], +TNFRSF9[r6], +TIGIT[r6]
- **Cluster (Zhang 2018)**: `CD4_C12-CTLA4`（12 个 CD4 簇之一，Treg 门 `CD4+CD25^hi` 分选后富集）[r6]
- **Cross-cohort alias**: 同一细胞类型在 Liu 2022 整合图谱中编号为 `c27_CD4_Treg-CTLA4`（`+CTLA4/+CCR8/+LAYN/+TIGIT`）—— 见 [[crc_liver_metastasis_multiregion_liu2022]]
- **克隆结构**: **88% 的克隆性肿瘤 Treg 具 private clonotype**（仅见于肿瘤），克隆型总库 7,274 / 其中 870 个被 ≥2 细胞共享[r6]
- **扩增亚群**: 簇内 **克隆扩增最高**的细胞为 `+TNFRSF9+`/`+TIGIT+`，转录表型近似 **natural (thymic) Treg**；tTreg 与 iTreg 在同一肿瘤 Treg 簇内共存[r6]
- **STARTRAC-expa / -dist**: 肿瘤 Treg 的扩增与分布峰值位于肿瘤而非血/正常黏膜[r6]
- **跨部位 TCR 共享（次要）**: 与血 `CD4_C10-FOXP3`、正常黏膜 `CD4_C11-IL10` 共享量级低 → 肿瘤 Treg 主体为**原位诱导/原位扩增**而非黏膜 Treg 招募[r6]
- **STARTRAC-tran**: 一部分肿瘤 Treg 与肿瘤 TH 共享克隆，其中 TH17 共享支为 [[cd4_t_treg_il17_rorc]]（`+RORC`）、Th1-like 共享支用 `BACH2`[r6]

### Homo sapiens · Colorectum (adjacent normal mucosa / blood)
- **RNA** (`full-length scRNA`): Treg 在此两腔室中以 `CD4_C11-IL10`（滤泡/黏膜）与 `CD4_C10-FOXP3`（血）为主；`CD4_C12-CTLA4` 型在肿瘤中扩增[r6]

## Distinguishing

- **vs [[cd4_treg]] (resting / `c12_CD4_Treg_KLRB1`)**: `TNFRSF9`+ with `lo:KLRB1`, tumor-enriched and negative-Ti, whereas the `KLRB1+` Treg state is normal-tissue/resting and loads the mixed lymphoid/stromal program[r1].
- **vs [[cd8_t_exhausted_layn]]**: both are NMF4 tumor-enriched and negative-Ti, but exhausted CD8 cells are `+CD8A/+CD8B/+CXCL13/+LAYN` while this state is `+FOXP3/+CD8A-`[r1].
- **vs activated conventional CD4 T cells**: persistent `+FOXP3/+IL2RA/+CTLA4` with `lo:IL7R` retains the Treg identity; `TNFRSF9` marks activation, not lineage[r1].
- **vs [[cd4_treg_klrb1]]**: the two dominant Treg clusters of the LARC cohort [r2]; `KLRB1+` Treg is the resting / normal-tissue state, while this page is the `TNFRSF9` (4-1BB)+ activated tumour state — the same polarity as the `c12_CD4_Treg_KLRB1` vs `c13_CD4_Treg_TNFRSF9` split of [r1][r2].
- **vs [[cd8_t_tem_ifng]]**: these two sit on opposite sides of the TNT response axis — the effector CD8 subset rises post-TNT and in CR, whereas the `TNFRSF9+` Treg falls post-TNT; their ratio is the reported response axis[r2].
- **vs [[cd4_treg_il10_gut_niche]]（`c26_CD4_Treg-IL10`）**: the two Treg programs of the CRLM atlas differ in *origin logic*, not just markers — this page (`c27_CD4_Treg-CTLA4`) shares 252 TCR clonotypes across primary tumour and liver metastasis (`p`=5.32e-75) with a blood `Treg-FOXP3` precursor, whereas `Treg-IL10` is `+IL10/+IL23R/+IL1R1/+BATF`, gut-resident, abundant in Adj.Col/Pri.CT but **rare in Liv.Mets**, and its clonotypes are mutually exclusive between the two tumour sites[r3].

<!-- merged from regulatory_t_cell_chromatin_atac_cluster12_2 -->
- **vs [[nk_cell]]**（姊妹簇）：两者同属簇 12，靠 **site/gene specificity score** 分开；NK 侧 chromatin 对应 `Cd3`- / `Ncr1`、`Klrb1c`(NK1.1) 类程序，Treg 侧为 `Foxp3`/`Il2ra` 程序。**本图谱未报告两簇的 marker 基因表**，故不得引用本页作为 `Foxp3` 转录本层面的证据[r4]
- **vs [[early_lymphoid_t_lymphocyte_gata3]]**：12.5 的判别是 **DA 位点数最少（359）+ GATA3 motif 高度 influential** —— 它是**未成熟/胸腺 T 程序**的染色质态，不是 Treg；不得把 GATA3 主导簇读作 Treg[r4]
- **vs 表达层 [[cd4_treg]]**：表达层门控为 `+FOXP3 +IL2RA(CD25)hi +CTLA4 +TIGIT +IKZF2`、`-CD8A`；本页为**染色质层**（site/gene specificity），二者**未经本图谱对齐验证**（本图谱无表达再读）[r4]
- **vs snATAC 的 Treg 状态页**：本页是**造血 ATAC 层**的 Treg 簇，与其它 snATAC Treg 状态（如 `regulatory_t_cell_foxp3_chromatin`）**不是同一数据体系的同名簇**；跨体系引用须写明「Cusanovich 2018 簇 12.2」[r4]

<!-- merged from regulatory_t_cell_foxp3_chromatin -->
- **vs parental [[cd4_treg]]**: the lineage page defines Treg by `FOXP3`/`IL2RA`/`CTLA4`/`IKZF2` expression; this page records the **chromatin-accessible** definition — open `FOXP3` promoter/gene body within snATAC — which the authors use to demonstrate that Tregs are separable from other CD4+ clusters in open-chromatin space[r5].
- **vs [[naive_t_cell_chromatin_t1d_enriched]] and activated CD4+ clusters**: those lack `FOXP3` gene-body accessibility and carry naive (`TCF7/LEF1`) or activation programs instead[r5].
- **vs conventional [[cd4_t_cell]]**: Treg-specific cCREs are a distinct cell-type-specific set; conventional CD4 clusters do not open them[r5]. The expression-level Treg panel on the matched reference is `+FOXP3`, `+IL2RA`, `+CTLA4`, `+TIGIT`, `+IKZF2`, and `-CD8A`[r5].

<!-- merged from cd4_t_treg_tnfrsf9 -->
- **vs [[cd4_treg]]（泛门控）**: 泛 Treg 为 `+FOXP3/+IL2RA/+CTLA4/+TIGIT/+IKZF2`；本页是**肿瘤富集、克隆扩增**的激活状态，叠加 `+TNFRSF9/+CTLA4` 与 private 克隆型[r6]。
- **vs [[cd4_treg_il10_gut_niche]]（CD4_C11-IL10 / c26）**: 后者 `+IL10/+IL23R/+IL1R1/+BATF`、滤泡/正常黏膜驻留；本页 `+CTLA4/+TNFRSF9/+CCR8`、肿瘤扩增；且克隆行为相反（本页跨部位共享，c26 为原发灶专属）[r6]。
- **vs [[cd4_t_treg_il17_rorc]]**: 后者为 TH17 共享克隆的 iTreg（`+RORC/+SATB1`）；本页的 `+TNFRSF9/+TIGIT` 高扩增亚群为 **tTreg 样**。二者属肿瘤 Treg 的**两个来源支**，不可互换[r6]。
- **vs [[cd4_treg_klrb1]]**: `KLRB1+` 静息型 Treg 偏 `lo:TNFRSF9`、为正常组织常驻程序；本页为肿瘤激活/扩增程序[r6]。
- **vs [[cd8_t_exhausted_layn]]**: 同为肿瘤富集且 `+PDCD1/+TIGIT`，但后者 `+CD8A/+CXCL13/+LAYN`、无 `FOXP3`[r6]。

## Annotation Pitfalls

- **`TNFRSF9` is activation-marked, not Treg-exclusive**: activated conventional `CD8+`/`CD4+` T cells can also express 4-1BB, so `FOXP3`/`IL2RA` co-gating is mandatory[r1].
- **Cluster label carries a marker in its name** (`c13_CD4_Treg_TNFRSF9`) — do not propagate the cluster prefix into the identity `id`; the original label belongs in `aliases`[r1].
- **Negative Ti is correlational**: Ti is computed from composition dynamics across a small cohort (SD n=3); it is not a demonstrated causal immunosuppressive effect[r1].
- **Paired `scRNA`-only evidence**: no protein-level 4-1BB validation was reported; mIF was limited to `CD3/CD8/CD20` and `CD3/CD8/CXCL13` panels[r1].
- **Both studies are scRNA-only for this state**: the LARC cohort's mIF panel was `CD8/CD31/DARC(ACKR1)/IFNG/CD69` and the TLS panel `CD20/CD4/CD8/BCL6/DC-LAMP` — neither resolves `TNFRSF9`/4-1BB protein, so the `CD4-Treg-TNFRSF9` call remains transcript-level[r2].
- **The CD8/Treg ratio claim rests on paired n=4**: the pre/post TNT ratio increase comes from only four patients, and the ratio is a two-population composite that inherits the dropout properties of both `CD8A` and `FOXP3`[r2].
- **"Worse prognosis" is a bulk/TCGA-level association**, not a single-cell survival model; it does not establish that depleting 4-1BB+ Tregs improves outcome[r2].
- **Confounded treatment attribution**: post-TNT samples follow a 11–18 d gap and 6–8 chemotherapy cycles, so the Treg drop could reflect consolidation chemotherapy or delayed radiation effects rather than a TNT-specific mechanism[r2].
- **Cluster label equivalence is marker-based, not name-based**: `c27_CD4_Treg-CTLA4` (CRLM atlas) is merged onto this page on the strength of `FOXP3/CTLA4/CCR8/LAYN/TIGIT` — it lacks the `TNFRSF9` marker that names the `c13` cluster, so the two cohort labels are *homologous activated tumour-Treg states*, not a literal marker-identical cluster; keep both labels in `aliases` and never anchor on the cluster string[r1,r3].
- **Clonal sharing ≠ provenance**: the `p`=5.32e-75 TCR-sharing result places a shared peripheral precursor in the blood, but PhenoAligner's M-type call is *phenotypic* alignment only — the authors explicitly caution that origin claims need TCR/genetic lineage tracing, and the blood `Treg-FOXP3` precursor is inferred from velocity direction, not from a matched blood TCR overlap test[r3].
- **Hypergeometric test is driven by the shared 252-clone block**: the test assumes random clonotype distribution and is sensitive to sequencing depth, tissue cell-number differences (316 vs 188 unique clones) and to the number of shared clones; it does not by itself distinguish "seeding both sites" from "convergent recruitment of a common peripheral pool"[r3].
- **STARTRAC-migr is a composition-weighted index**, not a per-cell migration readout; a single winning CD4 cluster in a 78-cluster atlas is a low-multiplicity observation[r3].
- **CRLM-vs-non-metastatic comparison is one-tailed and integration-dependent**: differences in Pri.CT frequency are computed on a SciBet-integrated atlas of 201 samples, so batch/position effects from the added non-metastatic cohorts are not fully separable[r3].
- **No protein-level readout for this state in the CRLM atlas**: validation IHC/IF was limited to CD68/MARCO and CD1C/CD14/CD163 panels; `CCR8`/`CTLA4`/`LAYN` remain transcript-level[r3].

<!-- merged from regulatory_t_cell_chromatin_atac_cluster12_2 -->
- **簇 12 的切分依据是「特异性得分」而非 marker 极性**：12.2 的 Treg 判定来自 site/gene specificity 计算；若以经典 `Foxp3+ Il2ra+` 免疫学门控去复核，须注意本页**未报告蛋白层或表达层验证**[r4]
- **作者自陈标签为 preliminary**：85 簇中 **69 个**被赋值（51 个 marker activity、12 个 classifier 训练转移），**7 个 probable collisions/mixtures**、**9 个 unknown**；注释**分辨率依赖**
- **Treg 与 Tconv 的染色质边界在此粒度下未拆**：簇 12 的亚簇划分止于 12.1/12.2/12.3/12.5 等，**未**给出 Treg-vs-Tconv 的 FOXP3 CNS 级判定（如 `open:FOXP3_CNS2`）[r4]
- **遗传度富集的对象是「簇」不是「细胞」**：哮喘/过敏性鼻炎 → 12.1/12.2 是**该簇可及染色质**中的遗传度集中，非「Treg 是哮喘致病细胞」的因果结论[r4]
- **环境 RNA 不适用（无表达）**：本图谱为纯染色质模态，不存在 ambient RNA 问题，但存在**启动子可及性 dropout**——单个位点不可及不等于该基因在 Treg 中失活[r4]

<!-- merged from cd4_t_treg_tnfrsf9 -->
- **"Treg 高扩增"不等于"全簇同一克隆"**：88% 克隆性 Treg 是 **private** → 肿瘤内是**多克隆局部扩增**，不能用单一 dominant clone 描述整簇[r6]。
- **`TNFRSF9` 只是"最高扩增亚群"的标签，不是整簇门控**：`TNFRSF9/4-1BB` 在簇内呈**梯度**（高扩增亚群阳性），把它当全簇 marker 会低估簇量[r6]。
- **`CD4`/`CTLA4` 在 scRNA 上的可检出性差异**：plate-based full-length 优于 3′ 液滴，但 `FOXP3` 仍需蛋白层（IHC）确认；跨平台套用时优先看 `+CTLA4/+TNFRSF9/+TIGIT`[r6]。
- **tTreg-like 是转录组"近似"**：作者以 `TNFRSF9/TIGIT` 相似性类比胸腺 Treg，**未做谱系溯源**（无 Rag2/TSA 类追踪），不能写成"证明为胸腺来源"[r6]。
- **TCR 共享推断为相关性**：`STARTRAC-tran` 的连接是 clonotype 共享的相关性证据，作者明确 caveat 为**非直接谱系追踪**[r6]。
- **跨癌种注意**：CRC 与 HCC 肿瘤同为 Treg-rich（NSCLC 则 TRM 富集），别把 CRC 的 Treg 优势外推到所有实体瘤[r6]。

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3
- [r3] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8
- [r4] Cusanovich, D. A., Hill, A. J., Aghamirzaie, D., Daza, R. M., Pliner, H. A., Berletch, J. B., ... & Trapnell, C. (2018). A single-cell atlas of in vivo mammalian chromatin accessibility. Cell, 174(5), 1309-1324. | year: 2018 | if: 45.5 | weight: 41.5
- [r5] Chiou, J., Geusz, R. J., Okino, M.-L., Han, J. Y., Miller, M., Melton, R., ... & Gaulton, K. J. (2021). Interpreting type 1 diabetes risk with genetics and single-cell epigenomics. Nature, 594(7863), 398-402. | year: 2021 | if: 50.5 | weight: 48
- [r6] Zhang, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- Child state of [[cd4_treg]]; drives the tumor-enriched program together with [[cd8_t_exhausted_layn]], [[lamp3_dendritic_cell]], [[spp1_macrophage]] ([[tme_program_tumor_enriched_nmf4]]).
- Cohort design and response strata: [[crc_neoadjuvant_pd1_blockade]].
- In the CRLM atlas [r3] this state (`c27_CD4_Treg-CTLA4`) carries the strongest trans-metastatic clonal sharing of any CD4 cluster and is proposed to arise from a **shared peripheral precursor** (`c25_Treg-FOXP3`, blood-like) — a clonality-based argument rather than the NMF4-program-based argument of [r1]. Both readings coexist: same shared peripheral precursor (see [[cd8_t_exhausted_layn]], which shows the analogous blood-Temra → Tex logic), both M-type, both enriched in tumour over non-tumour tissue.
- Seed/soil classification context: [[seed_soil_malignant_associated_immune_module]], [[crc_liver_metastasis_multiregion_liu2022]].

<!-- merged from regulatory_t_cell_chromatin_atac_cluster12_2 -->
- **Context page**：[[sci_atac_mouse_cell_atlas_cusanovich2018]]；**Assay**：[[sci_atac_seq_polyploid_nucleus_workflow]]。
- **与表达层 Treg 的接口**：跨图谱整合以 **PCA on combined scRNA-seq expression + sci-ATAC gene activity scores** + **KNN label transfer** 完成（scRNA 参考来自 Han et al. 2018 与 Tabula Muris）——见 [[scatac_scrna_knn_label_transfer_integration]]。**整合在类失衡组织（如胸腺）上不可靠**[r4]
- **粒度**：`granularity: cell_state` —— `parent: cd4_treg` 借用 `CL:0000815` 本体锚点；本页记录**染色质状态**（site/gene specificity 层的簇 12.2），**不表示**与表达层 Treg 亚型等价。
- **核心数字**：簇 12 亚簇判别 = site/gene specificity · 12.3 = NK · 12.5 = T 发育（359 DA sites、GATA3）· 哮喘/过敏性鼻炎 → 12.1/12.2 · 自身免疫 → leukocytes。
- **Conflict status**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[cd4_treg]], [[nk_cell]], [[early_lymphoid_t_lymphocyte_gata3]], [[ldsc_cell_type_heritability_enrichment_gwas_lift]], [[scatac_scrna_knn_label_transfer_integration]]
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `regulatory_t_cell_chromatin_atac_cluster12_2` (`Regulatory T Cell Chromatin State — T/NK Cluster 12.2 (site/gene specificity scores)`) into `cd4_treg_tnfrsf9` with lossless `[rN]` preservation.

<!-- merged from regulatory_t_cell_foxp3_chromatin -->
- **Annotation pitfall**: in snATAC data, `FOXP3` is called from *accessibility* of its promoter/gene body, not from transcript counts — a scRNA-era expectation of `FOXP3` RNA dropout does not apply, and conversely `FOXP3` accessibility alone should not be equated with a `FOXP3` transcript-positive cell in a matched scRNA dataset[r5].
- **Enrichment context**: the strongest T1D cCRE enrichments in this atlas are T/NK-compartment clusters; Treg Z=3.26 is real but the weakest of the FDR-significant lymphocyte set. Cross-type ranking in [[t1d_gwas_ccre_cell_type_enrichment_lymphocyte]]; variant-annotation logic in [[chou2021_t1d_ccre_variant_annotation]][r5].
- **Supporting coding signal**: `AIRE` (thymic Treg development) and `BATF3` nonsynonymous signals among the 21/136 coding credible signals are consistent with Treg/thymic-tolerance biology; see [[t1d_coding_rare_variant_signals]][r5].
- Context page: [[chiou2021_t1d_gwas_snatac_pancreas_pbmc]].
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `regulatory_t_cell_foxp3_chromatin` (`Regulatory T Cell (snATAC Chromatin State, FOXP3-Accessible)`) into `cd4_treg_tnfrsf9` with lossless `[rN]` preservation.

<!-- merged from cd4_t_treg_tnfrsf9 -->
- 子状态，父页 [[cd4_treg]]；与 [[cd4_treg_il10_gut_niche]] 构成"肿瘤扩增 vs 黏膜驻留"对照，与 [[cd4_t_treg_il17_rorc]] 构成"tTreg 样 vs iTreg(TH17 共享)"对照。
- 上游语境：[[crc_t_cell_lineage_tracking_zhang2018]]；克隆指标定义见 [[startrac_lineage_indices]]。
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `cd4_t_treg_tnfrsf9` (`CD4_C12-CTLA4 Tumour Treg (FOXP3+ CTLA4+; high-expansion subsets TNFRSF9+ TIGIT+)`) into `cd4_treg_tnfrsf9` with lossless `[rN]` preservation.
