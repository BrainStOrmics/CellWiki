---
id: cd8_t_exhausted_layn
type: cell_identity
granularity: cell_state
title: Terminally Exhausted CD8+ T Cell (LAYN+/CXCL13+)
aliases:
- c23_CD8_Tex_LAYN
- c11_Tex-LAYN
- C4_CD8-LAYN
- Tex
- terminal exhausted CD8
- LAYN+ CXCL13+ CD8 T cell
- Text
- Ttr02
- terminal Tex
- CD8-Tex-CXCL13
- TTC exhausted CD8
- cd8_t_terminal_tex_entpd1_tox
- Terminal Exhausted CD8+ T Cell (TOX+ TIGIT+ CTLA4+ TNFRSF9+ ENTPD1+, effector IFNG/GZMB retained)
- CD8.c12
- terminal exhausted CD8 T cell
- TOX+ ENTPD1+ Tex
- pan-cancer terminal Tex
- Tex-terminal
cl_id: CL:0002054
parent: cd8_t_cell
confused_with:
- cd8_t_precursor_exhausted_texp
- cd8_t_ttr_like_blood_associated
- cd8_t_ttr_like_tumor_reactive
- cd8_t_texp2_gzmk_nr4a2_pos
- cd8_t_tex_proliferative
- cd8_t_gzmk_tex_transitional
- cd8_t_tcf7_stem_like_tex
- cd8_t_oxphos_low_tex
core_signature:
  rna:
    pos:
    - LAYN
    - CXCL13
    - ENTPD1
    - HAVCR2
    - TIGIT
    - LAG3
    - PDCD1
    - TOX
    - CTLA4
    - TNFRSF9
    - IFNG
    - GZMB
    lo:
    - CCR7
    - TCF7
    - LEF1
    - IL7R
    neg:
    - MKI67
    - CD4
---

# Terminally Exhausted CD8+ T Cell (LAYN+/CXCL13+)

> Terminal pole of the tumor-reactive-like (Ttr-like) CD8+ differentiation axis: `PDCD1/LAYN/ENTPD1/HAVCR2/TIGIT/LAG3/CXCL13`-high with `CCR7/TCF7/LEF1/IL7R`-low; tumor-enriched, negatively associated with therapeutic benefit.

## Contexts

### Homo sapiens · Colorectum (CRC / neoadjuvant anti-PD-1)
- **RNA** (`10x 3' scRNA + scTCR-seq`): +LAYN[r1], +CXCL13[r1], +ENTPD1[r1], +HAVCR2[r1], +TIGIT[r1], +LAG3[r1], +PDCD1[r1], lo:CCR7[r1], lo:TCF7[r1], lo:LEF1[r1], lo:IL7R[r1]
- **Cluster**: `c23_CD8_Tex_LAYN` (also referred to as `Text`, and `Ttr02` within the Ttr-like compartment)[r1]
- **Tissue distribution**: tumor-enriched relative to adjacent normal and blood[r1]
- **Response association**:
  - **Negative therapeutic index (Ti)** — abundance decreases in good responders; among TME cell types this cluster is the **top AUC discriminator of CR vs PR** at baseline[r1]
  - **Dynamics**: depleted post-treatment in **CR** (replaced by [[cd8_t_precursor_exhausted_texp]]), accumulates in **PR**[r1]
- **Program loading**: top-loading cluster of the tumor-enriched/immunosuppressive program ([[tme_program_tumor_enriched_nmf4]])[r1]
- **In situ** (`mIF`, `CXCL13+CD3+CD8+` % of `CD3+`): CR Pre ~0.62 → On ~0.15 → Post ~0.12 (`P`=2.8e-05); PR Pre ~0.20 → On ~0.33 → Post ~0.37[r1]
- **Stroma crosstalk**: recruited/positioned in a niche shared with [[lamp3_dendritic_cell]] (LAMP3+ DC) and [[cd4_treg_tnfrsf9]][r1]
- **External validation**: NSCLC re-analysis supports the same `GZMK+NR4A2+` Texp → `Text` axis; NSCLC stratification was high- versus low-baseline `Text` (CR/PR labels unavailable)[r1]

### Mus musculus · Colon (MC38-OVA / anti-PD-1)
- **RNA** (`scRNA`): peripheral `PD-1+CD8+` cells enriched for `TCF1+` precursors seed the tumor terminal-exhausted pool[r1]

### Homo sapiens · Rectum (LARC / total neoadjuvant therapy)
- **RNA** (`10x 5' scRNA + scTCR-seq`, 92 samples / 619,635 cells): the cognate LARC cluster is named `CD8-Tex-CXCL13` — a `CXCL13+` terminally exhausted CD8+ state, homologous to the `c23_CD8_Tex_LAYN` cluster of [r1][r2]
- **Position on the effector trajectory** (`scVelo` dynamical RNA velocity): `CD8-Tex-CXCL13` is the **downstream terminal state** of [[cd8_t_tem_ifng]], which itself derives from [[cd4_t_tem_cxcr4]] — i.e. an effector apex that then exhausts[r2]
- **Baseline enrichment**: `CD8-Tex-CXCL13` is **enriched pre-treatment** (baseline), alongside proliferative `CD4-T-MKI67`/`CD8-T-MKI67` and `CD4-Th17-IL17A`[r2]
- **Treatment dynamics**:
  - **Exhaustion marker expression decreases post-TNT** in tumour CD8+ T cells[r2]
  - `CD8-Tex-CXCL13` loads the exhaustion / anti-inflammatory module **CM1**, which **decreases post-TNT** (contrast [[tme_program_effector_module_cm2]], which rises post-TNT)[r2]
  - Post-TNT increases in T-cell subsets are attributed to **recruitment/retention**, not local expansion, because proliferation signals fall globally after treatment[r2]
- **Ligand–receptor context**: the `CXCL13`-high exhausted state sits at the receiving end of the tumour EC axis; the recruitment-competent endothelium [[endothelial_ackr1_hev_like]] instead engages [[cd8_t_tem_ifng]] most strongly (see [[ifng_endothelial_feedforward_antigen_presentation]])[r2]
- **Cohort**: n=26 pMMR/MSS LARC, SYSUCC; arms nCT (FOLFOXIRI), nRT (5 × 5 Gy), TNT (RT → 6–8 cycles FOLFOXIRI) — see [[larc_total_neoadjuvant_therapy_gao2025]]; response by pCR/cCR (TNT arm 73% PR / 27% CR)[r2]

### Homo sapiens · Lung (NSCLC / anti-PD-1 + chemotherapy, paired pre/post biopsy)
- **RNA** (`10x 5' scRNA + paired scTCR-seq`, 47 biopsies / 36 patients, 135,391 T cells): terminal Tex is `PDCD1`-high, `CTLA4`-high, `HAVCR2`-high with **`ENTPD1`+ and `ITGAE`+** and a **tumor-reactive signature**; it carries the **highest exhaustion score and the highest tissue-residency score** of the Tex-lineage states[r3]
- **Position on the trajectory**: the **irreversible endpoint** of the unidirectional `Texp1 → Texp2 → terminal Tex` chain (RNA velocity on diffusion maps + GSEA); no evidence of terminal Tex reprogramming back to Texp — see [[texp_to_terminal_tex_blocked_transition_checkpoint]][r3]
- **Tissue distribution**: 13/14 post-treatment biopsies derive from primary lung (n=7) or lymph-node metastasis (n=6); Tex subsets are captured **equivalently at both sites**[r3]
- **CXCL13 is constitutive here**: unlike Texp (where `CXCL13` is induced only post-treatment), terminal Tex expresses `CXCL13` in **treatment-naive** disease and in external treatment-naive datasets; `CXCL13` is highly and exclusively expressed in Tex vs Tex-irrelevant CD8+ cells (n=20) — see [[cxcl13_tme_context_dependent_induction]][r3]
- **In situ protein readout** (`multicolor IHC`, CD8A/CXCL13/TIM3 on 4 naive + 3 on-treatment responsive biopsies): terminal Tex = **`CD8A+ CXCL13+ TIM3+`** (versus `CXCL13+ Texp` = `CD8A+ CXCL13+ TIM3-`); `scRNA` CD8+ proportions correlate with IHC (n=7) — see [[cxcl13_tim3_ihc_texp_terminal_tex_readout]][r3]
- **Response-linked dynamics**:
  - **Baseline**: pretreatment Tex are **mostly terminal** in responsive tumors; the terminal Tex **proportion change post-treatment is bidirectional** — it rises in responsive tumors with low baseline terminal Tex and falls where baseline terminal Tex is high[r3]
  - **Post-treatment exhaustion level**: responsive post-treatment Tex carry a **lower** exhaustion signature, nonresponsive a **higher** one[r3]
  - **Clonal behaviour**: Tex cells are more clonally expanded than Tex-irrelevant CD8+ (STARTRAC) and Tex-irrelevant clusters are not consistently expanded post-treatment → **Tex is the PD-1-responsive compartment**; 62.2% of post-treatment Tex carry clonotypes already present pretreatment in the same tumor[r3]
- **Texp → terminal Tex transition may be blocked by therapy**: because post-treatment `CXCL13+` Texp accumulate while terminal Tex does not uniformly rise, anti-PD-1 is proposed to **interrupt the Texp → terminal Tex step while permitting `CXCL13` expression**[r3]
- **Cross-cancer metacell comparison** (`MetaCell` in-silico FACS, `CXCL13` × exhaustion score): NSCLC and melanoma show `CXCL13+` Texp expansion post-treatment in responsive tumors, whereas **BCC and SCC show terminal Tex expansion with no detectable `CXCL13+` Texp** (interpreted as greater TME immunosuppression) — see [[metacell_in_silico_facs]][r3]
- **Replenishment**: new (87%) and re-emerged (63%) tumor Tex clonotypes are detected only in post-treatment blood → peripheral **clonal revival** feeding the terminal pool — see [[clonal_revival_peripheral_replenishment]], [[tcr_clonotype_tracing_shared_clonotypes]][r3]
- **Cohort**: [[nsclc_anti_pd1_temporal_tracing_liu2021]]; external re-validation in BCC, SCC, melanoma, liver cancer and mouse LCMV datasets[r3]

### Homo sapiens · Colorectum (CRLM / treatment-naive, multi-region)
- **RNA** (`10x 5' scRNA + scTCR-seq`, 17 patients / 101 matched samples across Pri.CT, Adj.Col, MLN, Liv.Mets, Adj.Liv, blood; 323,444 CD45+ cells + 5,004 Smart-seq2 cells): the cognate cluster is `c11_Tex-LAYN` — +CXCL13[r4], +HAVCR2[r4], +PDCD1[r4], +LAYN[r4]; homologous to the `c23_CD8_Tex_LAYN` cluster of [r1][r4]
- **Seed-vs-soil classification**: **M-type (malignancy-associated)** — PhenoAligner alignment index ≈ 0.5–0.65 to primary colorectal tumor (Pri.CT), permutation `p` < 0.001 — see [[phenoaligner]], [[seed_soil_malignant_associated_immune_module]][r4]
- **Tissue distribution**: enriched in **both** primary tumor (Pri.CT) and liver metastases (Liv.Mets) — i.e. the exhaustion state tracks the malignant compartment rather than the host organ[r4]
- **Trans-metastatic clonal sharing**: 42 of 172 Pri.CT clonotypes are shared with 149 Liv.Mets clonotypes (hypergeometric `p` = 9.66 × 10⁻¹⁸); replicated in the independent Smart-seq2 subset[r4]
- **Migration index**: STARTRAC-migr is low for this cluster overall, but its **Pri.CT ↔ Liv.Mets pairwise index is higher than every other tissue pair** (Kruskal-Wallis `p` = 1.42 × 10⁻¹⁵) — interpreted as **a shared precursor seeding both sites** rather than ongoing inter-site migration[r4]
- **Peripheral precursor**: Tex clonotypes are detected in **blood `Temra` cells**; RNA velocity gives a **bidirectional** blood Temra ↔ Tem transition (`p` = 0.018 / 0.037), whereas **Tem(`GZMK`) → Tex-LAYN is irreversible** — the blood Temra pool is proposed as the shared circulating precursor for both tumor sites (see [[cd8_t_temra_cx3cr1]])[r4]
- **Regulator candidates**: `BHLHE40`, `NKX3-1` proposed for the Tem → Tex-LAYN arm (versus `TBX21`, `KLF3` for the Tem ↔ Temra arm)[r4]
- **Cohort**: [[crc_liver_metastasis_multiregion_liu2022]]

### Homo sapiens · Liver (HCC / treatment-naive, blood vs tumor vs adjacent normal)
- **RNA** (`Smart-Seq2 scRNA + paired scTCR-seq` via TraCeR, 6 treatment-naive HCC patients — 5/6 HBV+, stage I=3/II=1/IVB=2; 5,063 sequenced / **4,128 post-QC** cells, 4,032 with assembled TCRs, 3,792 with ≥1 productive αβ pair; CD3⁺CD8⁺, CD3⁺CD4⁺CD25⁻ and CD3⁺CD4⁺CD25ʰⁱ sort gates): the cognate cluster is **`C4_CD8-LAYN`** (tumor-infiltrating T cell, `TTC`) — +CTLA4[r5], +PDCD1[r5], +HAVCR2[r5], +LAYN[r5], +ENTPD1[r5], +TIGIT[r5], +TNFRSF9[r5], +CD27[r5], +PHLDA1[r5], +SNAP47[r5], +MYO7A[r5], +WARS[r5], +CXCL13[r5], +DUSP4[r5], lo:GZMB[r5], lo:GNLY[r5], lo:KLRG1[r5], neg:GZMK[r5]
- **LAG3 status is a marker split, not a free axis**: on activation-induced `LAYN` protein in healthy-donor PBMC, LAYN is present on **PD-1⁺ and PD-1⁻** cells but **exclusively on LAG-3⁻** cells → `LAYN` and `LAG3` mark **mutually exclusive exhaustion sub-programs** in this cohort; a `LAYN+` cell is expected to be `LAG3−`, and the `+LAG3` gate used in [r1]–[r4] must not be layered onto `+LAYN` as if co-linear[r5] (see [[layn_layilin_immunosuppressive_axis_hcc]])
- **Largest tumor CD8 fraction**: **mean 42.6%** of tumor CD8⁺ T cells (vs 35.17% `C5_CD8-GZMK`, 7.75% `C2_CD8-CX3CR1`) — the dominant CD8 state inside HCC tumors[r5]
- **Clonal architecture**: clonally expanded; **37% of tumor `C4` clones are shared with other CD8 clusters** (31% with `C5_CD8-GZMK`) → interpreted as **local tumor-resident origin/continuation** rather than peripheral recruitment; **~30% of tumor CD8⁺ cells are clonal vs ~10% in blood and adjacent normal** (`p`<0.05), and high clonality (>4 cells/clone) enriches for exhausted cells (`p`<0.01)[r5]
- **Stage association**: exhausted fraction is higher in **advanced-stage** disease (`p`=0.03; exhaustion-signature stage association `p`=0.02)[r5]
- **Shared exhaustion program**: an **82-gene exhaustion signature** (exhausted vs non-exhausted TTC) was derived; **22 of those 82 genes are also high in tumor Tregs** ([[cd4_t_treg_ctla4_tumor_enriched]]), including `CTLA4`, `TIGIT`, `LAYN`, `TNFRSF9` — see [[tumor_treg_exhausted_cd8_shared_gene_program]][r5]
- **Prognostic read-through (TCGA-LIHC)**: high `LAYN` → shorter disease-free survival (`p`=0.002 log-rank; **HR 1.62, 95% CI 1.19–2.21**) after CD3 normalization; `PHLDA1` and `SNAP47` (also `C4`-high) likewise poor-prognosis; **`CCR8` is not prognostic in HCC**[r5]
- **Spatial niche**: Opal multicolor IHC shows **CD8⁺ cells far fewer in the tumor core than in the outer cortex** (inefficient CD8 infiltration), while FOXP3⁺ Tregs are retained in the core — an immunosuppressive core[r5]
- **Cohort**: `hcc_infiltrating_t_cell_smartseq2_zheng2017`; `Smart-Seq2` full-length counting and `TraCeR` TCR assembly differ from the droplet platforms of [r1]–[r4] (see [[smartseq2_scRNA_seq]])[r5]

<!-- merged from cd8_t_terminal_tex_entpd1_tox -->
### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, 397,810 T cells, 316 donors, 21 cancer types; minicluster + Harmony): +TOX[r6], +TIGIT[r6], +CTLA4[r6], +TNFRSF9[r6], +ENTPD1[r6], +IFNG[r6], +GZMB[r6], +MYO1E[r6], +MYO7A[r6], lo:TCF7[r6], lo:CCR7[r6], lo:IL7R[r6], -CD4[r6]
- **Cluster label**: `CD8.c12` within the 17 CD8+ metaclusters (shared by ≥80% of cancer types); the identity `id` drops the cluster prefix and the original label is kept in `aliases`[r6]
- **Pan-cancer frequency**: **~0.04** of CD8+ T cells (Shannon diversity of the CD8 compartment 0.67), i.e. a minor but ubiquitous component of the CD8 vocabulary[r6]
- **Tissue preference**: **tumor-enriched (OR > 1.5)** relative to adjacent normal and blood — the most tumor-enriched Tex endpoint of the four Tex states[r6]
- **Cancer-type dependence of abundance**: terminal Tex expansion is **highest in ESCA (median 26.64% of CD8+)** and **barely detectable in MM (0.15%)**; cancer type explains a large share of composition variance (ANOVA `P` = 0.00072, PVE 13.1%)[r6]
- **Effector program is retained**: expression of `IFNG`/`GZMB` is retained despite terminal exhaustion — the state is *exhausted but still armed* rather than a silent cell[r6]
- **Cancer-type-preferential genes**: `IL26`, `IL17A`, `RORC` are highest in esophageal/SCC/STAD; `IL26+` terminal Tex fraction — ESCA 0.10, SCC 0.08, BCC 0.08, STAD 0.05, PACA 0.04, LC/OV/CRC/NPC 0.02, CHOL/UCEC 0.01, HCC/MM/RC/THCA/BRCA/BCL 0.00[r6]
- **Expansion / proliferation**: terminal Tex expansion is **intermediate** (below [[cd8_t_temra_cx3cr1]]-class Temra and far below the `NME1+` outlier ~0.48)[r6]
- **Trajectory position**: the **common endpoint of the two exhaustion roads** — P1 (via [[cd8_t_gzmk_tex_transitional]], pTrans 0.32) and P2 (via [[cd8_t_trm_znf683]] `ZNF683+CXCR6+`, pTrans 0.15); weakly fed by [[cd8_t_oxphos_low_tex]] (0.08) and [[cd8_t_tcf7_stem_like_tex]] (0.055); [[cd8_t_isg15]] `ISG+` sits upstream (pTrans ~0.10) — see [[cd8_exhaustion_two_path_trajectory]][r6]
- **Regulation**: universal Tex TFs `RBPJ` (0.82), `TOX` (0.78), `ZBED2` (0.75), `TOX2` (0.65), `VDR` (0.60), `BATF` (0.52), `IKZF4` (0.48), `PRDM1` (0.48), `STAT3` (0.42), `IFI16` (0.35); `TOX` is significant in **every** cancer type; terminal-Tex-specific regulons `NR5A2` (0.49), `SOX4` (0.47), `ETV1` (0.44), `IRF5` (0.41), `GATA3` (0.39), `RXRA` (0.36), `ARID5B` (0.34), `TRPS1` (0.31), `FOXP3` (0.28), `MYB` (0.26); `SOX4` (downstream of TGF-β) is the likely driver of `ENTPD1` — see [[exhaustion_shared_module_tf_igf_niche]][r6]
- **Chromatin** (`scATAC` reanalysis, basal cell carcinoma): `TOX` promoter/intragenic enhancer accessibility aligns with `NR5A2`/`ETV1`/`ARID5B` motifs — i.e. the terminal-Tex regulon set has a matching accessibility footprint[r6]
- **Path-distinct TFs**: `BHLHE40`/`ZBTB32` mark the late P1 (GZMK) route, `STAT1`/`IKZF3` the late P2 (Trm) route; `TOX`/`RBPJ`/`ETV1` are shared by both[r6]
- **Tumor-reactivity**: terminal Tex is the **most frequent pTRT state** (potentially tumor-reactive T cells: clonotypes shared with expanded TILs with high TCR signaling/proliferation); pTRT ancestry traces to `ZNF683+` Trm / GZMK+ Tex clonotypes — see [[potentially_tumor_reactive_t_cell_ptrt_definition]][r6]
- **Correlated modules**: terminal Tex loads the four-Tex + [[cd4_t_tfh_ifng_th1]] + [[cd4_t_treg_tnfrsf9_activated_hivep1]] co-varying module (325 shared genes, 18 shared TFs) and is **negatively correlated** with `ZNF683+` Trm and GZMK+ Tem — see [[exhaustion_shared_module_tf_igf_niche]], [[t_cell_immunotype_c1_c8_tex_trm_axis]][r6]
- **Niche ligands** (`NicheNet`): `TGFB1` is the top candidate inducer of the shared Tex / TFH-Th1 program; `IFNB1` is the top shared ligand across Treg / Tex / TFH-Th1[r6]
- **Clinical framing**: high terminal Tex defines the **Tex^hi Trm^lo** immune-type pole (C1/C2, with the highest TNFRSF9+ Treg in C1); the opposing Trm-high pole is associated with better survival (pan-cancer HR 0.66, 0.49–0.88, `p` = 0.0048) — see [[t_cell_immunotype_c1_c8_tex_trm_axis]][r6]

### Homo sapiens · Ovary (OV / tumor)
- **RNA** (`scRNA` + paired TCR): terminal Tex in ovarian cancer contains two variant subsets — a **FOXP3+** CD8 (Treg-like) variant and a **KIR2DL3+/TXK+** variant — **both sharing TCRs with `CXCL13+` Tex**; RNA velocity runs `KIR2DL3+` → `CXCL13+`[r6]
- **Non-canonical transition**: this `KIR2DL3/TXK` link (ovary), the terminal Tex ↔ `KIR+TXK+` NK-like link (pancreas) and the terminal Tex ↔ [[cd8_t_tc17_mait_tcr]] link (breast) are the three reported off-canonical transitions into the terminal pool[r6]
- **FOXP3 regulon is significant in 47% of cancers**, linking the CD8+ `FOXP3+` state to Treg-exhaustion biology rather than to Treg lineage[r6]

## Distinguishing

- **vs [[cd8_t_precursor_exhausted_texp]]**: `Texp` is `GZMK+ NR4A2+` with minimal exhaustion and the highest Texp score, whereas terminal `Text` is `LAYN/ENTPD1/TIGIT/LAG3`-hi with `lo:TCF7/IL7R`; the two are separated by a continuous exhaustion score, not by a hard marker boundary[r1].
- **vs [[cd8_t_ttr_like_blood_associated]]**: blood-associated Ttr-like cells retain `GZMK/GZMH/CCL4/IFNG` and MHC-II genes with `lo:ENTPD1/LAYN/LAG3`, i.e. less exhausted[r1].
- **vs Ttr04 proliferating exhausted**: this page excludes cycling cells (`-MKI67`); the proliferating state (`MKI67/PCLAF/RRM2`) is a distinct Ttr04 substate[r1].
- **Exhaustion score definition matters**: the study's exhaustion score uses `HAVCR2/ENTPD1/LAYN/LAG3`; alternative gene sets (e.g. `TOX`-centric) are not identical[r1].
- **vs [[cd8_t_tem_ifng]] (LARC, `CD8-Tex-CXCL13`)**: the effector subset is `IFNG`/`CD69`/`GZMH`/`GZMK`/`HLA-DRA`-high whereas this terminal state is `CXCL13`-high and `IFNG`-low; RNA velocity places them in sequence (`CD8-Tem-IFNG` → `CD8-Tex-CXCL13`), so the two are trajectory-linked rather than mutually exclusive[r2].
- **vs [[cd8_t_temra_cx3cr1]] / [[cd8_t_tm_gpr183]]**: these blood-resident states are TCR-sharing (clonotypic) partners of the effector subset rather than of the terminal exhausted pool; shared clone number/size tumour↔PBMC drops post-nRT (radiation lymphodepletion) and rises post-TNT[r2].
- **vs [[cd8_t_texp1_gzmk_nr4a2_neg]] / [[cd8_t_texp2_gzmk_nr4a2_pos]] (NSCLC split)**: the Texp states are `GZMK+` with **low coinhibitory molecules** and low-to-intermediate tissue residency, whereas this page is `PDCD1/CTLA4/HAVCR2`-high with `ENTPD1/ITGAE` and sits at the residency-high pole; on IHC the discriminator is **`TIM3`** (`TIM3+` terminal vs `TIM3-` Texp)[r3].
- **vs [[cd8_t_tex_proliferative]]**: the proliferating Tex state is defined by the cell-cycle program; this page's core signature is `MKI67`-negative[r1,r2].
- **vs terminal-Tex-like cells in treatment-naive BCC/SCC**: `CXCL13` is *constitutive* in terminal Tex across naive and treated NSCLC, so a naive `CXCL13+ TIM3+` CD8+ cell is terminal Tex rather than a therapy-induced state[r3].
- **vs [[cd8_t_trm_klrb1_liver]] / [[cd8_t_temra_cx3cr1]] (CRLM, soil-side CD8 clusters)**: in the same cohort `c10_Trm-KLRB1` and `c04_Temra-CX3CR1|RGS1` are **N-type** (aligned to adjacent liver), whereas `c11_Tex-LAYN` is **M-type** — organ-association ([[phenoaligner]]) separates them even though all are CD8+ T cells in the same liver lesion[r4].
- **vs [[cd4_t_cxcl13_th1_tfh_mixed]] (CRLM)**: `CXCL13` is shared between this terminal CD8 state and the M-type CD4 Th1-like cluster `c24_CD4_Th1-CXCL13`, and both show trans-metastatic clonotype sharing — separate them on `+CD8A/+CD8B` versus `+CD4/-CD8A/-CD8B`[r4].
- **M-type ≠ proven origin**: PhenoAligner scores measure *phenotypic similarity* to Pri.CT, not lineage; the shared-precursor reading of [r4] rests on TCR-sharing plus STARTRAC-migr, not on the alignment index itself[r4].
- **vs [[cd8_t_gzmk_tex_transitional]] (HCC, `C5_CD8-GZMK`)**: in the HCC Smart-Seq2 atlas these two are the **largest tumor CD8 fractions (42.6% vs 35.17%)** and form a TCR-linked pair (31% of `C4` clones shared with `C5`); the discriminator is **`-GZMK` for `C4` vs `+GZMK/+DUSP4/+PDCD1` for `C5`**, plus the `LAYN/ENTPD1/TNFRSF9/CTLA4` panel — the same `GZMK`-losing sequence that [r1] and the pan-cancer P1 path describe[r5].
- **vs [[cd8_t_emra_cx3cr1_blood_restricted]] (HCC, `C2_CD8-CX3CR1`)**: `C2` is the `CX3CR1/FCGR3A/FGFBP2`-high blood-enriched effector-memory entry point of the HCC pseudotime and is only 7.75% of tumor CD8⁺ cells; `C4` is tumor-dominant, `CX3CR1`-low and clonally expanded[r5].
- **vs [[cd8_t_foxp3_regulatory_like_exhausted]] (HCC)**: the rare `CD8⁺FOXP3⁺` regulatory-like cells are a subset of the exhausted compartment in this cohort (they **share TCRs with FOXP3⁻ exhausted CD8⁺**) and are tumor-only; do not treat `FOXP3` positivity as an alternative identity to terminal exhaustion[r5].
- **LAG3 polarity conflict across cohorts**: [r1]–[r3] define terminal Tex with `+LAG3` in the panel, while [r5] reports `LAYN` protein **exclusively on LAG-3⁻** cells — see `contradictions.md`; gate on the collective panel and never on `LAG3` alone[r1,r5].

<!-- merged from cd8_t_terminal_tex_entpd1_tox -->
- **vs [[cd8_t_gzmk_tex_transitional]]**: GZMK+ Tex is the dominant *bridge* (pTrans 0.32 to terminal Tex) and retains `GZMK`; terminal Tex is `ENTPD1+`/`TOX`-high and `GZMK`-low — the pair is a precursor→endpoint axis, not two parallel subtypes[r6].
- **vs [[cd8_t_tcf7_stem_like_tex]]**: the TCF7+ stem-like Tex keeps `+TCF7/+CCR7/+SELL` with `lo:HAVCR2/LAG3`; terminal Tex is `lo:TCF7/CCR7/IL7R` — the stem-like pole is the proliferative reserve, this page is the endpoint[r6].
- **vs [[cd8_t_oxphos_low_tex]]**: OXPHOS− Tex is defined by its **metabolic** lesion (low oxidative phosphorylation) and feeds terminal Tex only weakly (pTrans 0.08); terminal Tex is defined by `ENTPD1`/`TOX`/inhibitory receptors[r6].
- **vs [[cd8_t_exhausted_layn]]**: LAYN+ Tex of CRC/NSCLC/LARC cohorts is the homologous `LAYN/ENTPD1/HAVCR2/CXCL13`-high terminal state; Zheng 2021 adds the pan-cancer frequency (0.04), the retained `IFNG`/`GZMB` effector potential and the two-path convergence. Cluster names differ across cohorts (`CD8.c12` vs `c23_CD8_Tex_LAYN` vs `CD8-Tex-CXCL13`) — never anchor on the cluster string[r6].
- **vs [[cd8_t_cxcl13_exhausted_effector]]**: in TNBC the `CXCL13+` exhausted-effector is *de-exhaustable* and positively associated with response to PD-L1 blockade + paclitaxel; this pan-cancer terminal state is the endpoint of an exhaustion trajectory and is negatively positioned with respect to benefit. Read both with their treatment context (see `contradictions.md`)[r6].
- **vs [[cd8_t_trm_znf683]]**: Trm is `+ZNF683/+CXCR6/+ITGAE` and negatively correlated with terminal Tex; terminal Tex can also carry `ITGAE`/`CXCR6`, so residency markers alone do not separate them — require `+ENTPD1/+TOX/+TIGIT/+CTLA4`[r6].
- **vs [[cd8_t_tc17_mait_tcr]]**: `IL17A`/`RORC`/`IL26` can appear in terminal Tex (cancer-type-preferential, ESCA/SCC/STAD) and Tc17 can transition into terminal Tex in breast cancer; separate on the type-17 program dominance vs the `ENTPD1`/`TOX` exhaustion program[r6].
- **vs [[cd8_t_isg15]]**: ISG+ CD8 sits *between* non-exhausted and exhausted cells (pTrans ~0.10) and is an interferon-response overlay, not an endpoint[r6].

## Annotation Pitfalls

- **`PDCD1` dropout in 10x 3' scRNA-seq**: terminal exhaustion must be gated on the collective `+LAYN/+ENTPD1/+TIGIT/+LAG3/+CXCL13` panel rather than on `PDCD1` alone (see [[scrna_10x_3p]])[r1].
- **Malignant vs non-malignant epithelium not separated** in the original clustering, which affects apparent tumor-enrichment estimates of exhaustion clusters[r1].
- **Small SD group (n=3)** — the "negative Ti / poor-response" direction is robust for CR vs PR but under-powered against SD[r1].
- **Correlative program loadings**: NMF4 membership is co-variation, not proven causal immunosuppression[r1].
- **Cluster name differs across cohorts** (`c23_CD8_Tex_LAYN` + `Ttr02` in [r1] vs `CD8-Tex-CXCL13` in [r2]): both are `LAYN/CXCL13/PDCD1/ENTPD1`-high terminal states and are merged onto this page, but the naming conventions are not identical — never use the cluster string alone as the identity anchor[r1,r2].
- **Exhaustion decrease is expression-level, not composition-level**: [r2] reports that *exhaustion marker expression* falls post-TNT in tumour CD8+ T cells, which is not the same claim as a drop in `CD8-Tex-CXCL13` cell frequency; the two readouts must not be conflated[r2].
- **CM1 module assignment is from WNN/co-variation modules** on a 26-patient cohort; post-TNT CR/non-CR strata are very small, and post-TNT inflammatory changes may reflect combined chemoradiotherapy or delayed radiation effects rather than TNT specificity[r2].
- **Terminal Tex as a proxy for tumor-reactive cells** [r3]: the NSCLC definition of this state is **TCR-sharing with a shared clonotype plus the `PDCD1/CTLA4/HAVCR2/ENTPD1/ITGAE` panel**; no in vitro antigen-specificity validation was performed, so terminal Tex should be read as a *proxy* rather than a proven tumor-reactive phenotype[r3]
- **`TIM3` protein ≠ `HAVCR2` transcript gate**: the IHC readout uses TIM3 protein while the scRNA signature uses `HAVCR2` mRNA; 10x 5′ dropout of `HAVCR2` and antibody clone/epitope differences mean the two are not interchangeable, and only 7 biopsies (4 naive, 3 on-treatment responsive) were stained[r3]
- **Small nonresponsive stratum**: only 5 post-treatment nonresponsive biopsies support the "higher exhaustion signature in nonresponsive" claim, and the sampling is consecutive-clinical rather than randomized[r3]
- **"Irreversible endpoint" is inferred from RNA velocity + GSEA only** — no chromatin or lineage-tracing evidence was generated in this cohort; the supporting epigenetic argument is imported[r3]
- **`CXCL13` dropout is a real risk** (`CXCL13` is low-abundance in 10x 5′), mitigated by MetaCell aggregation and permutation testing; single-cell `CXCL13-` calls alone should not demote a terminal Tex[r3]
- **Site-of-biopsy mixing**: primary lung and lymph-node metastases are pooled, and Tex are captured equivalently at both sites — a lymph-node metastasis is not the same compartment as a lung lesion, so "tumor Tex" here spans two anatomies[r3]
- **PhenoAligner M-type assignment is a similarity score, not lineage evidence** [r4]: the M/N/C classification is k-NN/PCA alignment with permutation testing, so a `c11_Tex-LAYN` call of "seed-driven" means *phenotypically aligns with Pri.CT*; origin claims require the TCR-sharing / STARTRAC evidence, which is reported separately[r4]
- **STARTRAC-migr paradox in CRLM** [r4]: this cluster has *low* overall migration index yet the *highest* pairwise Pri.CT ↔ Liv.Mets index — the elevated pairwise value reflects a shared clone pool, so it must not be reported as evidence of active cell trafficking[r4]
- **Hypergeometric TCR-sharing tests assume adequate clonotype capture** [r4]: the `p` = 9.66 × 10⁻¹⁸ value is a function of the number of recovered clonotypes per site (172 Pri.CT / 149 Liv.Mets) and is not comparable in magnitude across clusters with different sequencing depth[r4]
- **Two Treg-CXCL13 populations coexist in CRLM** [r4]: CD4 `CXCL13+` cells in this cohort split into conventional Th1-like (`c24_CD4_Th1-CXCL13`, shared clonotypes) and Treg-type (`c27_CD4_Treg-CTLA4`, massive sharing), so `CXCL13` positivity alone does not imply the Th1-like state[r4]
- **Irreversible Tem → Tex-LAYN transition is velocity-only** [r4]: the directionality comes from RNA velocity (`velocyto`/`scVelo`) on a cross-sectional, treatment-naive cohort — no lineage tracing or chromatin data were generated, and "irreversible" should be read as trajectory-inferred[r4]
- **Shared-precursor inference rests on the blood compartment** [r4]: blood Temra clonotypes matching Tex are detected, but blood sampling is a single timepoint per patient, so a *circulating precursor* cannot be distinguished from *recirculating tumor-experienced cells* (see [[clonal_revival_peripheral_replenishment]])[r4]
- **`BHLHE40`/`NKX3-1` are candidate regulators from co-variation** [r4]: no perturbation or motif-accessibility validation was performed; treat them as hypotheses, not gates[r4]
- **Patient-level confounding** [r4]: 15 of 17 patients were adenocarcinoma with 2 neuroendocrine tumors, and 16/17 were AJCC stage IV; one patient (P0410) was excluded from primary-vs-metastatic comparisons, so cluster frequencies are not a clean stage-IV estimate[r4]
- **Tiny HCC cohort, no healthy-liver control** [r5]: n=6 treatment-naive HCC patients (stage I=3/II=1/IVB=2; 5/6 HBV⁺) sampled by FACS into CD8 / CD4CD25⁻ / CD4CD25ʰⁱ gates — the "42.6% of tumor CD8" estimate is a **sorted-gate** fraction, not a whole-T-cell-tumor fraction, and the 2–4-sample-per-group functional assays (LAYN FACS, IFNγ ELISA) are underpowered[r5]
- **Cell-cycle sub-clusters were removed** [r5]: the proliferating sub-clusters of `C4`, `C8` and `C10` (62 cells) were excluded from the t-SNE and DEG analyses — this page therefore reports a non-cycling terminal state, and the cycling exhausted pool is not represented here[r5]
- **Mostly transcript-level marker evidence in HCC** [r5]: nearly all markers are `Smart-Seq2`-only; protein confirmation exists for `LAYN`, PD-1, LAG-3 and Helios/FOXP3, so `HAVCR2`/`ENTPD1`/`TIGIT` positivity in this cohort is inferred from mRNA[r5]
- **`Smart-Seq2` full-length counts are not interchangeable with droplet UMI counts** [r5]: higher sensitivity (and the Tang2010 protocol for patient P1202, 3′-biased, no TCR assembly) means apparent "negative" calls from droplet cohorts ([r1]–[r4]) cannot be cross-checked against this dataset without re-gating[r5]
- **`LAG3`/`LAYN` mutual exclusivity is a protein-level observation in healthy-donor PBMC** [r5]: the "`LAYN+` cells are `LAG-3−`" statement derives from activation-induced surface staining in 2–4 healthy donors, not from tumor-infiltrating cells, and no tumor co-staining was reported — use it as a hypothesis about sub-programme exclusivity, not as a cohort-defined gate[r5]
- **Clonotype sharing ≠ lineage proof** [r5]: the 37% cross-cluster clone sharing (and the 31% with `C5`) rests on identical paired αβ reconstruction by TraCeR in 5 HBV⁺ patients; sampling depth per cell is high but the number of patients is small, and this cannot separate local continuation from common peripheral seeding[r5]
- **`LAYN` prognosis is from bulk TCGA-LIHC** [r5]: the HR 1.62 (95% CI 1.19–2.21) comes from bulk tumour expression normalized to `CD3`, so it conflates tumour-Treg and exhausted-CD8 contribution (both are `LAYN`-high) and cannot attribute the signal to this cluster[r5]

<!-- merged from cd8_t_terminal_tex_entpd1_tox -->
- **`ENTPD1` (CD39) is the terminal gate, but not a solo gate**: `ENTPD1` is also expressed on Tregs and on some Trm; require the collective `+TOX/+TIGIT/+CTLA4/+TNFRSF9/+ENTPD1` panel and `-CD4`/`-FOXP3`(lineage-level) — noting that a **FOXP3+ CD8 variant exists** in ovarian cancer[r6].
- **Frequency is cancer-type dominated**: 26.64% of CD8+ in ESCA versus 0.15% in MM (ANOVA `P` = 0.00072) — a cross-cancer frequency comparison of this state is mostly a statement about cancer type (PVE 13.1%), not about the patient[r6].
- **Composition, not abundance**: all frequencies are per-sample composition proportions over treatment-naive samples (CD8+ from blood n=46, normal n=82, tumor n=197); no absolute cell counts are modelled[r6].
- **Metaclusters are shared structures, not patient-specific states**: each of the 17 CD8+ metaclusters is present in ≥80% of cancer types, so a missing `CD8.c12` population in one tumor is a sampling/composition effect[r6].
- **Regulon specificity is SCENIC co-expression, not perturbation**: the TFs (NR5A2, SOX4, ETV1, ARID5B …) are inferred from regulon specificity scoring; only `TOX` locus accessibility was orthogonally checked (BCC scATAC, 5-sample-scale data)[r6].
- **Path-TF assignments (BHLHE40/ZBTB32 vs STAT1/IKZF3) are correlational**; no chromatin or lineage-tracing validation was generated[r6].
- **pTRT is a proxy**: tumor-reactivity is defined as clonotype-sharing with expanded TILs plus high TCR signaling/proliferation — no in vitro antigen-specificity assay[r6].
- **Two-path trajectory is trajectory-inferred**: Monocle3 + RNA velocity + STARTRAC pTrans on cross-sectional data; "endpoint" means the sink of the inferred graph, not a proven irreversible state[r6].
- **`IL26`/`IL17A`/`RORC` presence is cancer-type-preferential**, not a lineage shift: do not re-annotate a terminal Tex as Tc17 on the strength of `IL17A` alone[r6].
- **Tissue-preference odds ratios (OR > 1.5) are composition-based** and depend on the tumor/normal/blood sampling design (blood n=46, normal n=82, tumor n=197 for CD8)[r6].
- **Non-canonical variants are cohort-specific observations** (FOXP3+/KIR2DL3+ in ovary, KIR+TXK+ in pancreas, Tc17 in breast) reported for single cancer types; treat them as hypotheses about state plasticity[r6].

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3
- [r3] Liu, B., et al. (2021). Temporal single-cell tracing reveals clonal revival and expansion of precursor exhausted T cells during anti-PD-1 therapy in lung cancer. Nature Cancer. 10.1038/s43018-021-00292-8 | year: 2021 | if: 23.5 | weight: 21
- [r4] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8
- [r5] Zheng, C., et al. (2017). Landscape of Infiltrating T Cells in Liver Cancer Revealed by Single-Cell Sequencing. Cell. 10.1016/j.cell.2017.05.035 | year: 2017 | if: 45.5 | weight: 41
- [r6] Zheng, L., Qin, S., Si, W., Wang, A., Xing, B., Gao, R., ... & Zhang, Z. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science, 374(6574), abe6474. 10.1126/science.abe6474 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- Member of the [[cd8_t_ttr_like_tumor_reactive]] compartment (terminal pole, Ttr02); see also [[tme_program_tumor_enriched_nmf4]] and [[crc_neoadjuvant_pd1_blockade]].
- Co-enriched with [[cd4_treg_tnfrsf9]], [[lamp3_dendritic_cell]], and [[spp1_macrophage]] in the tumor-enriched program that decreases in CR and persists in PR.
- In the LARC TNT cohort [r2] this state is the terminal node `CD8-Tex-CXCL13` of the [[cd4_t_tem_cxcr4]] → [[cd8_t_tem_ifng]] → `CD8-Tex-CXCL13` velocity chain, a member of module CM1 (exhaustion / anti-inflammatory, ↓ post-TNT); see [[larc_total_neoadjuvant_therapy_gao2025]].
- In the CRLM multi-region atlas [r4] this is `c11_Tex-LAYN`, an **M-type** cluster ([[phenoaligner]]) whose Pri.CT ↔ Liv.Mets clonotype sharing (`p` = 9.66 × 10⁻¹⁸) makes it a member of the seed-driven malignancy module ([[seed_soil_malignant_associated_immune_module]]) together with [[spp1_macrophage]], [[cd4_treg_tnfrsf9]] and [[cdc2_c1qa_dc3]]; the proposed shared peripheral precursor is blood [[cd8_t_temra_cx3cr1]].
- Contrast the soil-side CD8 clusters of the same cohort: [[cd8_t_trm_klrb1_liver]] (N-type, liver niche) — Tex-LAYN is seed-shaped while Trm-KLRB1 is soil-shaped.
- In the HCC Smart-Seq2 atlas [r5] this is `C4_CD8-LAYN`, the **largest tumor CD8 cluster (mean 42.6%)**, clonally expanded with 37% of tumor clones shared across CD8 clusters; it is the terminal node of the HCC CD8 pseudotime `C1_CD8-LEF1` ([[t_cd8_naive_lef1]]) → `C2_CD8-CX3CR1` ([[cd8_t_emra_cx3cr1_blood_restricted]]) → `C5_CD8-GZMK` ([[cd8_t_gzmk_tex_transitional]]) → `C4_CD8-LAYN`; frame: hcc_infiltrating_t_cell_smartseq2_zheng2017.
- `LAYN` is the shared tumor-Treg / exhausted-CD8 gene of this cohort (`C4_CD8-LAYN` + `C8_CD4-CTLA4`, [[cd4_t_treg_ctla4_tumor_enriched]]); see [[layn_layilin_immunosuppressive_axis_hcc]] and [[tumor_treg_exhausted_cd8_shared_gene_program]] (22 of 82 exhaustion-signature genes also high in tumor Tregs)[r5].
- 22/82-gene overlap includes `CTLA4`, `TIGIT`, `LAYN`, `TNFRSF9`; the HCC `LAYN`–`LAG3` mutual exclusivity and the pan-cohort `+LAG3` gate are logged as a conflict in `contradictions.md`.

<!-- merged from cd8_t_terminal_tex_entpd1_tox -->
- Child state of [[cd8_t_cell]]; endpoint of [[cd8_exhaustion_two_path_trajectory]].
- The **four-state Tex axis** of Zheng 2021: this page (terminal) alongside [[cd8_t_gzmk_tex_transitional]], [[cd8_t_oxphos_low_tex]] and [[cd8_t_tcf7_stem_like_tex]]; the atlas frame is [[pan_cancer_t_cell_atlas_zheng2021]].
- Cross-cohort homologues already in the KB: [[cd8_t_exhausted_layn]] (LAYN+/CXCL13+ terminal Tex of CRC/NSCLC/LARC) and [[cd8_t_cxcl13_exhausted_effector]] (TNBC exhausted-effector, opposite response polarity).
- Shared regulatory/niché program: [[exhaustion_shared_module_tf_igf_niche]]; tumor-reactivity proxy: [[potentially_tumor_reactive_t_cell_ptrt_definition]]; clinical axis: [[t_cell_immunotype_c1_c8_tex_trm_axis]].
- Integration and trajectory methodology: [[harmony_minicluster_batch_integration]].
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `cd8_t_terminal_tex_entpd1_tox` (`Terminal Exhausted CD8+ T Cell (TOX+ TIGIT+ CTLA4+ TNFRSF9+ ENTPD1+, effector IFNG/GZMB retained)`) into `cd8_t_exhausted_layn` with lossless `[rN]` preservation.
