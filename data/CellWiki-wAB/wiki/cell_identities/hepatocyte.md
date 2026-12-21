---
id: hepatocyte
type: cell_identity
granularity: cell_type
title: Hepatocyte (ALB+ PCK1+; 41% of expressed genes zonated)
aliases:
- Hepatocyte
- Liver parenchymal cell
- Hep
- Hepatocytes
- ALB+ hepatocyte
- PCK1+ hepatocyte
- hepatocyte_chromatin_atac_liver_cluster3
- Hepatocyte Chromatin State — Liver-Exclusive Cluster 3 (99% liver-derived; lipid-metabolism GO; strongest LDL/HDL/TG heritability)
- cluster 3
- Louvain cluster 3 (sci-ATAC mouse atlas)
- liver cluster 3
- 肝细胞染色质簇 3
cl_id: CL:0000182
parent: epithelial_cell
confused_with:
- epcam_trop2low_hepatocyte_biased
- hepatocellular_carcinoma_cell_akr1b10_il32
- cholangiocyte_epcam_krt19_high
- liver_endothelial_chromatin_cluster25_3_heart_attack
- erythroblast_chromatin_atac_beta_globin_cluster13
core_signature:
  rna:
    pos:
    - ALB
    - PCK1
    - CPS1
    - CYP1A2
    - CYP2E1
    - GLUL
    - Apoa1
    - Ppara
    neg:
    - EPCAM
    - KRT19
    - CD45
    - PTPRC
    - Pecam1
  protein:
    pos:
    - ALB
    neg:
    - EPCAM
  chromatin:
    motifs:
    - PPAR
---

# Hepatocyte

> Liver parenchymal cell; core gating `ALB+ PCK1+ CPS1+`, `-EPCAM -KRT19`, with **41% (1,384/3,395) of expressed genes significantly zonated** along the porto-central axis[r1]. In mouse, spatial reconstruction raises the figure to **~50% (3,496/7,277)** of expressed genes, partitioned over a **9-layer** lobular axis and graded rather than binary[r2].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`, plate-based): +ALB[r1], +PCK1[r1], +CPS1[r1], +CYP1A2[r1], +CYP2E1[r1], +GLUL[r1], -EPCAM[r1], -KRT19[r1], -PTPRC/CD45[r1]
- **Zonation axis** (BH-ANOVA, P<0.01; 1,384/3,395 genes significantly zonated)[r1]:
  - **Periportal pole**: `hi:ALB`, `hi:PCK1`, `hi:CPS1` (peak at the portal triad end)[r1]
  - **Midzonal / central pole**: `hi:CYP1A2`, `hi:CYP2E1`[r1]
  - **Central-restricted**: `hi:GLUL` (glutamine synthetase, tight pericentral rim)[r1]
- **Spatial** (`in situ` reference axis): portal triad (portal vein / hepatic artery / bile duct) → periportal → midzonal → central[r1]
- **Sorting note**: the hepatocyte fraction is recovered by *unbiased* sorting (no enrichment needed) — the inverse of the endothelial and EPCAM+ compartments[r1]
- **SnRNA/scRNA caveat**: hepatocytes are large, binucleate and fragile; see the atlas context note on capture bias ([[aizarani2019_human_liver_atlas]])

### Mus musculus · Liver (fasted, normal lobule)
- **Spatial reconstruction** (`MARS-seq` + smFISH landmarks, >1,500 cells, 9 layers): hepatocytes are one of the three recovered liver populations, and are **ND-filter enriched** in 3 of 4 mice to compensate for dissociation loss[r2]
- **Purity check**: `Ass1` (periportal) and `Glul` (pericentral) are **mutually exclusive** in single cells, confirming that inferred positions are not doublet-driven[r2]
- **Landmark-defined poles**: pericentral `+Glul`, `+Cyp2e1`; periportal `+Ass1`, `+Asl`, `+Alb`, `+Cyp2f2`[r2] (see [[smfish_single_molecule_rna_fish_landmarks]])
- **Genome-wide zonation** (Kruskal–Wallis q<0.2; 3,496/7,277 genes ≈ 50%): spans **>4 orders of magnitude** of expression, including lowly expressed pericentral `+Axin2` and periportal `+Sox9`[r2]
- **Signaling inputs** (zonated gene sets): pericentral Wnt dominates (APC-KO up-regulated genes peak at layer 1, 810/3,496; APC-KO down-regulated genes periportal, median layer 6, 193/3,496, p<10⁻³¹), chronic-hypoxia genes bias pericentral (p=0.022), `Ha-ras`-hyperactive genes bias periportal (p=0.0001), hypopituitary genes pericentral (p=0.0054); **~2/3 (2,314/3,496) remain unexplained**[r2] → [[liver_zonation_regulatory_axes_wnt_hypoxia_ras_pituitary]]
- **Pathway level** (25/186 KEGG pathways, q<0.1): periportal `prog:oxidative_phosphorylation`, `prog:coagulation_cascade`, `prog:gluconeogenesis`; pericentral `prog:xenobiotic_metabolism`, `prog:glutathione_metabolism`, `prog:proteasome`[r2] → [[liver_pathway_level_zonation_kegg]]
- **Non-monotonic mid-lobule class** (new profile type, no GO enrichment): `+Hamp`, `+Hamp2`, `+Igfbp2`, `+Mup3`, `+Cyp8b1` peaking at intermediate layers — the `Igf1` (periportal) → `Igfbp2` (mid) → `Igfbp1` (pericentral) endocrine axis[r2] → [[liver_nonmonotonic_midlobule_zonation_program]]
- **Bile-acid biosynthesis is spatially ordered**: `+Cyp7a1`, `+Hsd3b7` in layer 1 → `+Cyp8b1` in layers 2–3, with `Baat` depleted in layer 1 (anti-Cyp8b1 IHC validation)[r2] → [[liver_bile_acid_spatial_enzyme_cascade]]
- **Inverse pole**: the pericentral Wnt field is supplied by **pericentral/central-vein endothelial cells**[r2] → [[endothelial_cell]], [[liver_pericentral_wnt_morphogen_field_ec_source]]
- **Caveat**: all zonation values were measured in **fasted** mice and are dynamic under circadian/feeding state[r2]

### Homo sapiens · Liver (HCC)
- **Tumor cells**: lose the differentiated hepatocyte program — `-CYP2E1`, `-CYP2C8`, periportal `-CPS1`, loss of the general metabolic signature; gain `+AKR1B10`, `+IL32` and WNT + Hedgehog signaling[r1]
- **Interpretation**: this is a *transformation* state, annotated separately as [[hepatocellular_carcinoma_cell_akr1b10_il32]] and not used to redefine the normal hepatocyte identity[r1]

### Homo sapiens-derived · FRG humanized mouse liver (engraftment)
- **RNA** (`mCEL-Seq2`, 311 cells): engrafted human hepatocytes retain `+ALB`, `+PCK1` (core identity retained) but `+AKR1B10`, down-regulate hemostasis genes and up-regulate WNT/Hedgehog + cell-cycle genes[r1]
- **Caveat**: this model-adaptation program is shared with HCC cells and with liver organoids — see [[hepatocyte_lsec_cozonation_scavenger_module]] for the zonation side and the shared-program warning in [[aizarani2019_human_liver_atlas]][r1]

<!-- merged from hepatocyte_chromatin_atac_liver_cluster3 -->
### Mus musculus · Liver (normal, adult 8-week male C57BL/6J)
- **Chromatin** (`sci-ATAC-seq`, combinatorial indexing): 簇 3 占肝样本细胞 **91%**，**99% 的成员源自肝脏** → 组织独占簇[r3]
- **Identity 判据 — GO/MPO 富集而非单基因**：本簇的注释来自 **Cicero gene activity score** 所驱动的 **GO / MPO（Mammalian Phenotype Ontology）** 富集，读出为**脂质代谢**程序[r3]
- **TF 语法** (`Basset CNN`，每簇独立训练；600 first-layer filter / 278 TomTom-assigned motif；filter ablation + per-cell motif score): **PPAR filter influential** [r3]
- **PPAR 的跨簇复用（caveat）**：同一 PPAR filter 亦在**肠上皮（enterocytes）与肾上皮**中 influential → PPAR 基序是「脂质/代谢上皮」的共享语法，**不是肝特异判别器**[r3]
- **Broadly-influential novel filter**：除**非小脑神经元、精子**等少数簇外，存在一个**未匹配到已知 motif 的广谱 influential filter** 主导全场——说明「每簇一个主导 TF」的叙事不完整[r3]
- **Heritability** (`LDSC` on mouse→human ortholog lifts, 436,206 peaks): **LDL / HDL / 甘油三酯** 是本簇富集最强的性状；32 个 curated 表型中 **55/85 簇**富集于 ≥1 性状，**28/32** 表型在 ≥1 细胞类型富集，且这些富集**在 bulk-tissue peak set 中大多不成立**[r3]
- **UK Biobank 405 性状扫描**（N_eff ≥ 5,000，h² ≥ 0.01）：**273 性状**在 ≥1 细胞类型富集，**74/85 簇**驱动 ≥1 性状；**BMI/体型 → 脑细胞类型**、**哮喘与过敏性鼻炎 → T 细胞亚簇 12.1/12.2**、**心梗 → 仅肝内皮簇 25.3**、**痛风 → 肾近端小管**[r3]
- **Spatial / zonation**：本图谱**无空间读出**；本页记录的簇 3 是**整块肝组织**的单一染色质簇，**未分辨门管–中央 zonation**（对照：表达层 zonation 见 [[hepatocyte]]）[r3]

## Distinguishing

- **vs [[epcam_trop2low_hepatocyte_biased]]**: the hepatocyte-biased TROP2^low/− EPCAM+ cell shares `+ALB`, `+HP`, `+HNF4A`, `+ASGR1` but is `+EPCAM` and sits inside the EPCAM+ sorting gate; mature hepatocytes are `-EPCAM -KRT19` and fall outside it[r1]
- **vs [[cholangiocyte_epcam_krt19_high]]**: cholangiocytes are `+EPCAM +KRT19` hi `+CFTR` with `-ALB`; periportal hepatocytes can show low-level ductal-adjacent transcripts, so require the `ALB/PCK1/CPS1` vs `KRT19/CFTR` pair rather than a single gene[r1]
- **vs [[hepatocellular_carcinoma_cell_akr1b10_il32]]**: HCC cells are `+AKR1B10 +IL32` with `-CPS1/-CYP2E1/-CYP2C8`; use the loss of the metabolic program plus the AKR1B10/IL32 gain, not `ALB` alone (tumor cells remain ALB+)[r1]
- **Zonation is not a subtype claim**: the porto-central gradient is a *continuous* within-type axis (41% of genes), not evidence for discrete periportal/central cell types[r1]. The mouse 9-layer reconstruction reinforces this — **most profiles are graded, not binary**, so lobule position must be annotated as a continuous `niche:`/coordinate variable rather than a cell_type split[r2]
- **vs neighbouring lobule populations** (mouse): the other two recovered populations are [[endothelial_cell]] (`+Pecam1`, pericentral Wnt source) and [[kupffer_cell_cd163_vsig4]] (`+Cd163`, `+Vsig4`); hepatocytes are the only `Alb+` parenchymal fraction[r2]

<!-- merged from hepatocyte_chromatin_atac_liver_cluster3 -->
- **vs [[liver_endothelial_chromatin_cluster25_3_heart_attack]]**：同为「肝来源染色质簇」，但**同为肝内的两个不同谱系**——簇 3 = 肝实质（91% 肝细胞），簇 25.3 = **肝内皮亚簇**，且是 **心梗遗传度在全库 85 簇中唯一的富集点**。**不得**把心梗归因搬到肝细胞簇 3，反之亦然[r3]
- **vs [[cholangiocyte_epcam_krt19_high]]**：胆管细胞为 `EPCAM+ KRT19hi`、`-ALB`；本页门控为**染色质层**（PPAR motif + 脂质代谢 GO），非表达层，两者的 `ALB/KRT19` 判别在染色质数据中**未直接测量**[r3]
- **vs [[alveolar_macrophage_chromatin_atac_pparg]]**：**同名 PPAR 轴的第二个细胞**——肺泡巨噬亦为 `Pparg` activity-high（且为肺独占）。PPAR motif / Pparg activity **不可单独判肝细胞**，必须联合「组织来源」（99% 肝 vs 肺独占）与谱系层（上皮 vs 髓系）[r3]
- **vs 内皮簇的「组织偏置」模式**：肝内皮被分到 **2 个**组织偏置 subcluster（见 [[tissue_biased_endothelium_chromatin_specialization]]），而肝实质**不分**——单一簇 3 吸收 91%，是「超大单簇」一类[r3]
- **vs [[hepatocyte]] 表达层 zonation**：表达层有 **41%（人）/ ~50%（鼠）** 的基因显著 zonated（见 [[hepatocyte]] 页 [r3]/[r2]），本页染色质簇**未做 zonation 拆分** → 「簇 3 单一」不能作为「肝细胞染色质无 zonation」的证据[r3]

## Annotation Pitfalls

- **91% 是「样本占比」，不是「生物学比例」 claim**：sci-ATAC 的占比受核提取效率与 FFT 条带过滤影响；作者自陈数据稀疏，全部分析基于**簇级 pseudo-bulk**，只有**常见细胞类型有统计效力**[r3]
- **标签为「可能的」细胞类型**：原文对簇 3 的表述为「likely hepatocytes」，由脂质代谢 GO 与 LDL/HDL/TG 遗传度富集支撑；作者明确声明标签为 **preliminary / resolution-dependent**[r3]
- **肝细胞在核法中的特有风险（多倍体）**：肝（与心）为 polyploid 实质器官；若沿用「>2n 过滤」的常规 scATAC 流程会**优先摧毁实质区室**并制造「纯非实质」图谱——本图谱**保留** 2–8n 核（polyploid-nucleus tolerant 流程见 [[sci_atac_seq_polyploid_nucleus_workflow]]）。**报告细胞类型占比前必须先声明 ploidy 策略**[r3]
- **PPAR filter 非肝特异**：见上（肠上皮、肾上皮）[r3]
- **遗传度富集 ≠ 致病细胞类型**：LDSC 富集是**该簇可及染色质**中的遗传度集中，不等于该簇是疾病的**致病细胞**；且**bulk-tissue peak set 中富集大多消失**，说明这是**细胞分辨率**才可见的信号[r3]
- **孤立富集点须谨慎**：「心梗 → 仅肝内皮 25.3」这类单一强富集点的生物学解释未做功能验证，作者亦未给出机制[r3]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47
- [r2] Halpern, K. B., Shenhav, R., Matcovitch-Natan, O., Toth, B., Lemze, D., Golan, M., ... & Itzkovitz, S. (2017). Single-cell spatial reconstruction reveals global division of labour in the mammalian liver. Nature, 542(7641), 352-356. 10.1038/nature21065 | year: 2017 | if: 50.5 | weight: 46
- [r3] Cusanovich, D. A., Hill, A. J., Aghamirzaie, D., Daza, R. M., Pliner, H. A., Berletch, J. B., ... & Trapnell, C. (2018). A single-cell atlas of in vivo mammalian chromatin accessibility. Cell, 174(5), 1309-1324. | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **Zonation metrics**: 41% (1,384/3,395) of hepatocyte-expressed genes are significantly zonated (BH-ANOVA P<0.01); the matching LSEC figure is 67% (806/1,198), and the shared pericentral scavenger-uptake module is documented in [[hepatocyte_lsec_cozonation_scavenger_module]][r1]
- **Mouse counterpart metric**: ~50% (3,496/7,277) of expressed liver genes are zonated (Kruskal–Wallis q<0.2) — **~10× prior estimates**; the discrepancy with the human 41% figure reflects different platform (MARS-seq vs mCEL-Seq2), species, and statistic (KW q<0.2 vs BH-ANOVA P<0.01), not a contradiction[r1,r2]
- **Assay**: plate-based mCEL-Seq2, ~150–200k reads/cell; 10,372 QC-passed cells from 9 donors of non-diseased resection margins[r1]. Mouse side: MARS-seq with FACS (130 µm nozzle, PI dead-cell exclusion, pulse-width doublet removal, ND-filter hepatocyte enrichment), >1,500 cells, 9 inferred layers — see [[mars_seq_single_cell_rnaseq]] and [[mfphosphor_landmark_positional_registration_scrnaseq_smfish]][r2]
- **Cross-dataset comparison** is DGE-based only (datasets clustered separately, no joint embedding)[r1]; the mouse atlas is likewise a *separate* coordinate system (9 probabilistically inferred layers, not shared with the human 4-zone axis)[r2]
- Fresh vs cryopreserved suspensions co-cluster without pronounced differential signatures — an important QC reassurance for this identity[r1]
- **Layer-reliability caveat**: coordinate accuracy depends mainly on how strongly the landmark genes are themselves zonated, and only weakly on intra-layer cell-to-cell variability; reliability saturates at 6 landmark genes[r2]
- **Division-of-labour framing**: the graded multi-layer map is best read as an optimal partitioning of metabolic labour (not a binary portal/central switch) — see [[liver_metabolic_division_of_labour_multilayer_grading]][r2]

<!-- merged from hepatocyte_chromatin_atac_liver_cluster3 -->
- **Context page**：[[sci_atac_mouse_cell_atlas_cusanovich2018]]。
- **Zonation 侧伙伴**：本页只承载**染色质簇**层；肝门管–中央 zonation 的表达层框架见 [[hepatocyte]]（41% 人 / ~50% 鼠基因 zonated）与 [[lssec_clec4g_lyve1]]（内皮侧 67% 基因 zonated）——**两套坐标系统不可互换**（本图谱未做空间推断）[r3]
- **Assay 依赖**：gene activity score 的构建依赖 **Cicero 共可及**（4.4M connections；64% distal sites promoter-linked；29% 只连到一个簇的启动子）——簇 3 的注释语义直接继承该方法的边界[r3]
- **粒度**：`granularity: cell_state` —— 记录**染色质状态**层（可及位点 + PPAR 语法 + 遗传度富集），`parent: hepatocyte` 借用 `CL:0000182` 本体锚点，**不表示**与表达层 zonation 亚群等价。
- **Conflict status**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[hepatocyte]], [[liver_endothelial_chromatin_cluster25_3_heart_attack]], [[alveolar_macrophage_chromatin_atac_pparg]], [[cardiomyocyte_chromatin_atac_heart_cluster7]], [[tissue_biased_endothelium_chromatin_specialization]], [[ldsc_cell_type_heritability_enrichment_gwas_lift]], [[basset_cnn_tf_motif_filter_grammar_per_cluster]], [[cicero_coaccessibility_gene_activity_atac]]
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `hepatocyte_chromatin_atac_liver_cluster3` (`Hepatocyte Chromatin State — Liver-Exclusive Cluster 3 (99% liver-derived; lipid-metabolism GO; strongest LDL/HDL/TG heritability)`) into `hepatocyte` with lossless `[rN]` preservation.
