# Pan-Cancer snATAC-seq Chromatin Accessibility Atlas — Epigenetic Regulation During Cancer Transitions (Terekhanova et al., 2023, *Nature*)

## 1. Study design and cohort architecture

Terekhanova et al. assemble a **pan-cancer chromatin accessibility atlas** spanning **1,019,175 nuclei from 225 snATAC-seq samples** (158 primary tumours, 52 metastases, 15 normal-adjacent tissue) derived from **201 patients** and **11 cancer types**: CRC, PDAC, SKCM, UCEC, ovarian carcinoma (OV), BRCA, HNSCC, cervical carcinoma (CESC), ccRCC, glioblastoma (GBM) and multiple myeloma (MM). Three companion modalities are layered on top:

- **Matched sc/snRNA-seq** for 206 samples (1,157,955 cells/nuclei).
- **Same-cell snMultiome** for 129 samples — permitting direct cis-regulatory-element–to–gene linkage in the *same* nucleus.
- **Bulk WES** for 195 samples (176 used in somatic analyses).

Annotated snATAC nuclei partition as **250,222 immune**, **69,684 stromal**, **69,506 normal epithelial**, and **588,895 cancer** cells. Per-sample accessibility regions number **~126,196 ACRs** (49.0% intronic, 30.8% distal intergenic, only 8.6% promoter) — i.e. the atlas is dominated by non-coding, distal regulation, and yields **56,001 tissue/cancer-cell-specific DACRs**.

A design choice with downstream consequences is that **BRCA basal and non-basal are treated as two separate cancer types**, because their closest normal counterparts differ.

## 2. Closest normal cell (CNC) reference per tumour — the epigenomic baseline

Each tumour is anchored to a lineage-matched **closest normal cell (CNC)**, which is the denominator for all cancer-vs-normal differential accessibility:

| Tumour | CNC |
|---|---|
| BRCA non-basal | luminal mature epithelial cells |
| BRCA basal | luminal progenitor cells |
| PDAC | ductal-like-2 cells |
| CRC | distal stem cells |
| UCEC, OV | secretory endometrial epithelial cells |
| HNSCC, CESC | normal squamous cells |
| SKCM | melanocytes |
| ccRCC | proximal tubule cells |
| GBM | oligodendrocyte precursor cells (OPCs) |
| MM | normal B cells |

**Lineage/subtype promoter DACRs** recover expected identities and resolve mislabelled samples: keratins (including the *KRT6A* promoter) define a shared squamous HNSCC/CESC program; *PAX8* marks OV/UCEC (and CEAD/ccRCC); *PAX3* marks SKCM; *PTPRZ1* marks GBM; *GATA3* marks BRCA non-basal. Two classification corrections follow directly from chromatin: **CESC non-squamous samples cluster with adenocarcinoma types and express adenocarcinoma markers → re-annotated CEAD**, and one PDAC metastasis expressed squamous markers while *lacking* adenocarcinoma markers.

## 3. Cancer-vs-CNC differential accessibility

**22,187 increased and 29,074 decreased cancer-cell DACRs** are recovered (53% enhancers, 37% promoters). ~**75% of DACRs match the direction of the nearest-gene expression change**, with positive DACR–gene correlation ranging from **ρ = 0.25 (BRCA basal) to ρ = 0.50 (PDAC)** — strong but far from complete, which is the central interpretive caveat of the atlas.

**Shared / pan-cancer increased accessibility:** *ABCC1* enhancer (ccRCC, GBM, UCEC; MRP1 efflux), *VEGFA* enhancer (ccRCC, CRC, UCEC), *SLC38A8*, *MAFA* (AP1-family TF), *TUBB3* (prognostic class III β-tubulin).

**Cancer-type-restricted DACRs:** *HOXA4* (GBM); *FGF19* (BRCA non-basal); *EGLN3*/HIF3 (ccRCC); *ASAP2* (PDAC — one proximal + two distal enhancers with the promoter *unchanged*, a clean illustration of distal-only regulation); *PPARG* (2 enhancers), *FLNB* (5 enhancers), *KLF6* (1 enhancer) in PDAC; *EN1* (−10 kb to +20 kb), *VIM*, *VEGFA* distal enhancers in BRCA basal; *EGFR* gene-body enhancer accessibility graded **HNSCC > CESC > BRCA basal/CRC** in CNV-neutral samples, showing the accessibility difference is not an artifact of amplification.

**Enriched hallmark pathways among DACRs** recapitulate tumour biology: downregulated UV-response in 5/7 cancers (collagens, growth-factor receptors, MAPK/ERK kinases); **hypoxia** (ccRCC, BRCA, PDAC, UCEC); **TNF signalling** (ccRCC, CRC, MM, PDAC); metastasis-upregulated EMT/myogenesis/apical-junction programs across three cohorts; oestrogen response along pseudotime. Metastasis-specific DACRs include **LAMA5 (CRC liver metastases)** and **GNA13 (metastatic SKCM)**.

## 4. Enhancer ACR–to–gene linkage

Enhancer accessibility is **more tissue- and cancer-type-specific than promoter accessibility** and better reflects expression. Most significant links involve **EpiMap** enhancers and are cancer-type specific; **25–35% were previously catalogued in GeneHancer**, i.e. the majority are novel. In PDAC primary tumours alone, **397 linked ACRs gain accessibility**. A recurring methodological caution stated in the paper: most ACR–gene links are **correlation-based** and many are absent from existing databases, so enhancer-annotation reliance on EpiMap/GeneHancer should be treated as a dependency rather than ground truth.

## 5. Regulon landscape

**258 concordant regulons** (20–4,310 targets; median 372) are defined; **87 are highly specific**, split into **41 tissue-specific** and **46 cancer-cell-specific**.

- **Tissue-specific:** FOXA1 and GATA3 (BRCA non-basal); KLF4 and FOSL1 (CESC/HNSCC); HNF1A and KLF9 (ccRCC); HNF4G and GATA6 (CRC/PDAC).
- **Cancer-cell-enhanced:** MYBL1 (BRCA basal, OV, UCEC); TP73 (CESC, HNSCC); KLF6 (PDAC, ccRCC); NRF1 (PDAC, GBM, SKCM); PDAC-specific PPARG, KLF3, FOXL1, MAFK, GLI2; TP63, FOSL1 and ELK3 (PDAC, shared with squamous).
- **Decreased in cancer vs CNC:** GATA6 (UCEC, OV, PDAC, CRC) — the recurring "differentiation program loss" axis.

**Regulon validation:** 21 TFs show target genes enriched for ACRs containing their own motif, and **51/53 TFs are validated by ENCODE ChIP-seq**; NRF1 was additionally validated by **CUT&RUN in U251 GBM**.

**Metastasis regulators:** increased motif accessibility of **TWIST1** (EMT master regulator) and **PBX3** in CRC; trajectory analyses show rising **SNAI1** (UCEC/CRC) and PBX3 (CRC). Decreased in metastasis: **ELF3 and GATA6** in PDAC, **GRHL1** in UCEC, and multiple **FOX-family** motifs pan-cancer (consistent with FOXA1 repressing EMT; FOXN3).

## 6. Genetic–epigenetic interactions

- **BRCA TP53:** missense/truncation vs WT DACRs converge on a TP53 ChIP-seq peak and TP53 motif; a shared ACR at **GDF15** (a TP53 target); **FGD3** (pro-motility inhibitor) differentiates WT vs missense.
- **TERT promoter:** C228T is found mainly in GBM cancer cells and C250T mainly in SKCM cancer cells (25 samples with TERTp mutation). Critically, **mutant alleles are preferentially accessible in cancer cells and inaccessible in normal cells**, with concordant high *TERT* snRNA expression — direct chromatin evidence for allele-specific promoter activation.
- **Oncogene enhancer linkage:** the strongest enhancer-linked oncogenes are **EGFR, KRAS, ERBB2, CTNNB1, MET**, with 30 oncogenes overall showing enhancer-linked expression.

## 7. Clinical associations

- **PITX3 regulon** increased in GBM (FDR 0.002) → poor PFS/OS in TCGA-GBM.
- **KLF6 regulon** increased in PDAC → poor PFS/OS in TCGA-PDAC.
- **E2F8 (CRC)** and **BACH2 (GBM)** are higher in CNCs → associated with better survival.
- **HPV-positive HNSCC:** markedly decreased **KLF4** regulon activity (validated in TCGA-HNSCC); **TBX21** high = better OS; **CDX1/EGR1** high = poorer OS.
- **Druggable candidates:** ESR1 (BRCA, UCEC); VEGFA (ccRCC, CRC); off-label accessibility-based nominations including **EGFR (ccRCC)**, **TOP1 (UCEC, MM, ccRCC)**, **FGFR2 (GBM, ccRCC, basal BRCA)**.

## 8. Reagents, data provenance and caveats

snATAC-seq (225 samples), sc/snRNA-seq (206, of which 129 same-cell multiome), and bulk WES (195; 176 in mutational analysis). **Provenance heterogenity is substantial:** some ccRCC and GBM snATAC/snRNA derive from prior studies and CPTAC; MM scRNA-seq (n=14), PDAC snRNA-seq (n=10) and GBM snRNA-seq (n=14) re-use prior data. This matters because DACR and regulon contrasts across tumour types are therefore confounded by differing batch, chemistry and depth regimes.

Four explicit interpretive limits: (i) enhancer/promoter annotation depends on EpiMap/GeneHancer; (ii) ACR–gene links are largely correlative and often absent from existing databases; (iii) **GATA6 loss in PDAC metastasis** was independently validated by multiplex IHC in *p48-cre;LSL-KrasG12D;Trp53flox* mice (CK19+ carcinoma cells; fewer GATA6+/GATA6-high cells in matched liver metastases) but with marginal statistics (**paired t-test P = 0.066 and P = 0.057**), so the mouse validation is directional rather than definitive; (iv) ~25% of DACRs do not match nearest-gene expression direction.

## 9. Synthesis and what this atlas changes

The principal contribution is not a new cell taxonomy but a **regulatory layer** over cancer-cell states: it shows that malignant identity transitions (lineage switching, squamous/glandular re-annotation, metastasis) are refracted through **distal enhancers that outnumber promoter changes ~6:1**, and that these enhancers are far more cancer-type-specific than promoters. It delivers three validated resource classes: (a) a **56,001-DACR catalogue** with CNC-matched baselines across 11 tumour types; (b) **258 concordant regulons** with 87 highly specific and 51/53 ChIP-validated, plus a CUT&RUN-validated NRF1 axis; and (c) **allele-specific TERT promoter accessibility** as direct coupling of somatic mutation to chromatin state. The 129-sample same-cell multiome is the technical fulcrum: it upgrades correlation-based ACR–gene linkage into within-nucleus evidence. Its weaknesses are equally consequential — the dominance of correlation-based enhancer annotation, cross-study sample provenance, and the marginal GATA6 mouse validation mean the atlas is best read as a **hypothesis-generating regulatory map with strong locus-level validation** rather than a definitive causal model of malignant state change.

```json entity-manifest
[
  {
    "type": "context",
    "id": "terekhanova2023_pancancer_snatac_11_tumor_atlas",
    "action": "create",
    "title": "Pan-Cancer snATAC-seq Chromatin Atlas — 11 Tumour Types, 225 Samples, 1,019,175 Nuclei (Terekhanova 2023)",
    "cl_id": null,
    "parent": null,
    "notes": "158 primary / 52 metastatic / 15 NAT from 201 patients across CRC, PDAC, SKCM, UCEC, OV, BRCA (basal vs non-basal treated separately), HNSCC, CESC, ccRCC, GBM, MM. Matched sc/snRNA-seq for 206 samples (1,157,955 cells), same-cell snMultiome for 129, bulk WES for 195 (176 somatic). Annotated nuclei: 250,222 immune, 69,684 stromal, 69,506 normal epithelial, 588,895 cancer. ~126,196 ACRs/sample; 56,001 tissue/cancer-cell-specific DACRs. Caveat: heterogeneous provenance (prior ccRCC/GBM snATAC, CPTAC, MM n=14, PDAC n=10, GBM n=14 scRNA)."
  },
  {
    "type": "feature",
    "id": "closest_normal_cell_cnc_dacr_baseline_assignment",
    "action": "create",
    "title": "Closest Normal Cell (CNC) Reference Assignment per Tumour — Lineage-Matched Baseline for Cancer-vs-Normal Differential Accessibility",
    "cl_id": null,
    "parent": null,
    "notes": "BRCA non-basal=CD34+CD49f+/luminal mature cells; BRCA basal=CD138+/CD44 high luminal progenitor cells; PDAC=CD66+CD24+ pancreatic duct cells; CRC=CD44+CD31MSR1 distal stem cells; UCEC/OV=PAX8+ endometrial cells; HNSCC/CESC=EGFR+MCM2+ squamous cells; SKCM=CD22+CD24+CD117+ melanocytes; ccRCC=CD13+CD26+CD63+ proximal tubule cells; GBM=NG2+ OPCs; MM=polyclonal plasma cells. Denominator for all 51,261 cancer-vs-CNC DACRs."
  },
  {
    "type": "feature",
    "id": "distal_enhancer_dominance_cancer_dacr_architecture",
    "action": "create",
    "title": "Distal-Enhancer Dominance of Cancer DACRs — 49.0% Intronic / 30.8% Intergenic / 8.6% Promoter (~6:1 Distal-to-Promoter); ~75% Concordant With Nearest-Gene Expression",
    "cl_id": null,
    "parent": null,
    "notes": "Distal enhancers including ASAP2 distal enhancers (PDAC), FGD1/EGR2, PIK3R3, RGS2, SLC22A5; 3'UTR rarely linked (~1.5%). Cancer DACRs: 22,187 increased / 29,074 decreased; 53% enhancer, 37% promoter. Enhancer accessibility more tissue/cancer-type specific and better reflects expression than promoter accessibility; most significant links involve EpiMap enhancers, cancer-type specific; 25-35% previously in GeneHancer. Enriched hallmarks: UV-response down (5/7 cancers), hypoxia (ccRCC/BRCA/PDAC/UCEC), TNF signalling (ccRCC/CRC/MM/PDAC). Explicit caveat: ~25% of DACRs do not match gene expression direction; correlation-based links."
  },
  {
    "type": "feature",
    "id": "tert_promoter_mutation_allele_specific_chromatin_accessibility",
    "action": "create",
    "title": "TERT Promoter Mutation (C228T/C250T) Allele-Specific Chromatin Accessibility — Mutant Allele Accessible Only in Cancer Cells",
    "cl_id": null,
    "parent": null,
    "notes": "C228T mainly GBM cancer cells, C250T mainly SKCM cancer cells; 25 samples carrying TERTp mutations; mutant alleles preferentially accessible in cancer cells and absent from normal cells, with concordant high TERT snRNA expression. Direct chromatin evidence for allele-specific promoter activation; indicates 5mC loss at the mutant allele."
  },
  {
    "type": "feature",
    "id": "cancer_cell_type_of_origin_plasticity_goblet_like_crc",
    "action": "create",
    "title": "Cancer-Cell Types of Origin and Chromatin-Level Lineage Re-Annotation (CESC→CEAD, CRFS, squamous PDAC metastasis)",
    "cl_id": null,
    "parent": null,
    "notes": "CESC non-squamous samples clustered with adenocarcinoma types and expressed adenocarcinoma markers → re-annotated as CEAD/cervical adenocarcinoma; PDAC CRFS (chromatin-remodelling, fibrosis, and squamous) defined by MPC2; PDAC metastasis expressing squamous markers without adenocarcinoma markers; CRC basal-like AT2; OV-type cells (possible CRC metastasis) by WNT + mucin enriched chromatin via pooled FRiP. Illustrates promoter-DACR-driven correction of lineage labels."
  },
  {
    "type": "assay",
    "id": "snatac_seq",
    "action": "create",
    "title": "Single-Nucleus ATAC-seq (snATAC-seq) — Droplet-Based Nuclei Chromatin Accessibility Profiling",
    "cl_id": null,
    "parent": null,
    "notes": "Used for all 225 samples in Terekhanova 2023; 1,019,175 nuclei. ArchR processing (TF-IDF, LSI coords 2-30 for clustering, 2-40 for UMAP; iterative LSI with gene-score and cell-cycle scores at projection; tile matrix 499 bp). Lower tissue specificity of TF motifs at high LSI2 loadings; similar TF motif scores from gene scores and peak matrix; LSI feature correlation demonstrates distinct motif co-occurrence."
  },
  {
    "type": "assay",
    "id": "same_cell_snmultiome_linking_enhancers_to_genes",
    "action": "create",
    "title": "Same-Cell snMultiome (snATAC + snRNA) Linking Enhancers to Genes — 129 Samples",
    "cl_id": null,
    "parent": null,
    "notes": "ArchR addGeneIntegrationMatrix to establish gene expression scores and same-cell accessibility-expression links; 129 samples with same-cell multiome. Enables direct cis-regulatory-element-to-gene linkage in the same nucleus rather than correlation-only inference, addressing the paper's stated limitation that most ACR-gene links are correlation-based."
  },
  {
    "type": "assay",
    "id": "archr_pancancer_snatac_epigenome_processing",
    "action": "create",
    "title": "ArchR Pan-Cancer snATAC Processing — Iterative LSI, Tile-Matrix Clustering, Enhancer-Linked Gene Integration and Marker-Score Module Calling",
    "cl_id": null,
    "parent": null,
    "notes": "Peak calling via MACS2 per cluster; iterative LSI with gene-score and cell-cycle scores; cell-type annotation via marker gene scores and peak-to-gene links; differential accessibility vs CNC by Wilcoxon; marker scores (e.g. HALLMARK_TNFA_SIGNALING_VIA_NFKB) for within-cluster heterogeneity; Epimap enhancer-gene and GeneHancer annotation; GeneScoreMatrix activity comparison for CRC and OV-type cells; ArchR addModuleScore on gene integration matrix."
  },
  {
    "type": "feature",
    "id": "tissue_vs_cancer_specific_tf_regulon_178_chip_validated",
    "action": "create",
    "title": "258 Concordant Regulons (87 Highly Specific: 41 Tissue-Specific / 46 Cancer-Cell-Specific) With 51/53 TFs ChIP-Seq Validated and Candidate Target TFs",
    "cl_id": null,
    "parent": null,
    "notes": "Regulons 20-4,310 targets (median 372). Tissue-specific: FOXA1/GATA3 (BRCA non-basal), KLF4/FOSL1 (CESC/HNSCC), HNF1A/KLF9 (ccRCC), HNF4G/GATA6 (CRC/PDAC). Cancer-enhanced: MYBL1 (BRCA basal, OV, UCEC), TP73 (CESC/HNSCC), KLF6 (PDAC/ccRCC), NRF1 (PDAC/GBM/SKCM), PDAC-specific PPARG/KLF3/FOXL1/MAFK/GLI2, TP63/FOSL1/ELK3 (PDAC + squamous). Decreased vs CNC: GATA6 (UCEC/OV/PDAC/CRC). 21 TFs target genes enriched for own motif; 51/53 TFs validated by ENCODE ChIP-seq; NRF1 validated by CUT&RUN in U251 GBM. Metastasis: TWIST1 and PBX3 up (CRC), SNAI1 up (UCEC/CRC); ELF3/GATA6 down (PDAC), GRHL1 down (UCEC), FOX-family down pan-cancer. Clinical: PITX3 up in GBM (FDR 0.002, poor PFS/OS TCGA-GBM); KLF6 up in PDAC (poor PFS/OS TCGA-PDAC); E2F8 (CRC) and BACH2 (GBM) higher in CNCs → better survival."
  },
  {
    "type": "feature",
    "id": "tumour_metastasis_chromatin_dacr_itga4_vs_oe9_1_fib_axis",
    "action": "create",
    "title": "Metastasis Chromatin Remodelling — ITGA4/en_4_326_cancer-cell and OPPOSING OPPOSING Cancer-Vs-CNC DACRs (ITGA4 CRC, GNA13 SKCM, LAMA5 CRC Liver Mets)",
    "cl_id": null,
    "parent": null,
    "notes": "ITGA4 defined as an oncogenic oncogene; en_4_326_cancer-cell in PDAC paired with LAMA5 and 69.1-layers in human PDAC; ITGA4_CAF and CRC primary vs metastatic comparisons. Additionally ITGA4, CRC: FLIP (-482 bp), LAMA5, GNA13 — metastatic DACRs. Metastasis-upregulated GO: EMT, myogenesis, apical junction (3 cohorts); oestrogen response in pseudotime pseudotime comparison."
  },
  {
    "type": "feature",
    "id": "single_normal_epithelial_enhancer_element_cancer_vs_cnc_gene_linkage_candidates",
    "action": "create",
    "title": "Enhancer-Linked Oncogenes — EGFR, KRAS, ERBB2, CTNNB1, MET (30 Oncogenes With Enhancer-Linked Expression)",
    "cl_id": null,
    "parent": null,
    "notes": "EGFR gene-body enhancer accessibility highest in HNSCC > CESC > basal BRCA/CRC (CNV-neutral samples). EGFR enhancer-linked cancer-cell accession in ccRCC on chr7 without copy-number elevation, absent in normal proximal tubule cells — suggesting precursor-cell-origin mechanism. PSC primary predicts targeted EGFR inhibition in CRC/PDAC; TA and WES differences across subclones; ERBB2 in CRC subclone; CTNNB1 and MET linked enhancers; 10/35 CCRCC tumour promoter accessibility with no CNV presence (CpG-gene); EGFR exon-level enhancer region in E097 in ccRCC; 30 oncogenes with enhancer-linked expression; top enhancer-linked oncogenes EGFR, KRAS, ERBB2, CTNNB1, MET."
  },
  {
    "type": "feature",
    "id": "genetic_epigenetic_interaction_tp53_missense_wt_brca",
    "action": "create",
    "title": "Genetic–Epigenetic Interaction: TP53 Missense/Truncation vs WT in BRCA (TP53 Motif + ChIP Peak, GDF15 Shared ACR, FGD3)",
    "cl_id": null,
    "parent": null,
    "notes": "Nonsense / truncating mutations and missense mutations vs WT in BRCA non-basal: DACRs and genes reflect TP53 status, independent of patient. TP53 ChIP-seq peak and motif; shared ACR at GDF15 (TP53 target); FGD3 (pro-motility inhibitor) in WT vs missense comparison. Links driver mutation to chromatin state beyond the mutation site."
  },
  {
    "type": "feature",
    "id": "tumour_denoising_remove_scree_normalization_projection_framework",
    "action": "create",
    "title": "Tumour Denoising Framework: Adversarial Tumour-Normal Projection (Adversarial tumourt-normal) With Leave-One-Chromosome-Out Weighting",
    "cl_id": null,
    "parent": null,
    "notes": "Tumour-specific ACRs discovered by adversarial cancer-vs-normal linear projection of LSI coords, removing normal-cell orientation; weights assigned via leave-one-chromosome-out (LOCO) weighting to ensure epigenetic changes are not driven by copy-number; also checks on CN-projected. ccRCC GBM tumour-DACRs: 4,532 ccRCC; 2,839 breast; ACRs identified at loci significantly correlated (partial Spearman ρ ≥ 0.25, FDR-corrected right-tailed partial Spearman p-value ≤ 0.05) with gene promoter expression changes."
  },
  {
    "type": "feature",
    "id": "cancer_specific_enhancer_gene_links_epimap_genehancer_fraction",
    "action": "create",
    "title": "Cancer-Type-Specific Enhancer–Gene Links — Most Involve EpiMap Enhancers; Only 25–35% Previously in GeneHancer",
    "cl_id": null,
    "parent": null,
    "notes": "Enhancer accessibility more tissue/cancer-type specific than promoter and better reflects expression. Most significant links involve EpiMap enhancers and are cancer-type specific; 25-35% previously catalogued in GeneHancer. PDAC primary: 397 gene-linked ACRs gaining accessibility. Explicit caveat: most ACR-gene links are correlation-based and many are absent from existing databases; annotation depends on EpiMap/GeneHancer."
  },
  {
    "type": "context",
    "id": "terekhanova2023_pancancer_snatac_atlas_dacr_resource",
    "action": "create",
    "title": "Pan-Cancer snATAC-seq Atlas — 56,001 Tissue/Cancer-Cell-Specific DACRs (Terekhanova 2023)",
    "cl_id": null,
    "parent": null,
    "notes": "Separate context record for the derived DACR/regulon resource layer, distinct from the primary cohort context. Deliverable classes: (a) 56,001 DACR catalogue with CNC-matched baselines across 11 tumour types; (b) 258 concordant regulons (87 highly specific, 51/53 ChIP-validated) incl. CUT&RUN-validated NRF1; (c) allele-specific TERT promoter accessibility. Cross-references the 129-sample same-cell snMultiome as the technical fulcrum upgrading correlation-based ACR-gene linkage to within-nucleus evidence."
  }
]
```