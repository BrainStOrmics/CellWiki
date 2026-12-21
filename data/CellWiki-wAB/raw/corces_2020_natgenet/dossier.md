# CellWiki Dossier — corces_2020_natgenet

**Corces, M. R., et al. (2020).** *Single-cell epigenomic analyses implicate candidate causal variants at inherited risk loci for Alzheimer's and Parkinson's diseases.* Nature Genetics. DOI: 10.1038/s41588-020-00721-x

---

## 1. Study Design & Reference Framework

A **postmortem, cognitively healthy adult human brain chromatin-accessibility reference** built to interpret non-coding AD/PD GWAS risk variants. Two complementary layers:

| Layer | Assay | n | Output |
|---|---|---|---|
| Bulk | Omni-ATAC nuclei (ENCODE DCC, IDR 0.05, 50k nuclei/replicate) | 39 donors, 7 regions | 186,559 reproducible peaks |
| Single-cell | 10x scATAC-seq v1 (ArchR iterative LSI + Harmony; Seurat clustering; MAGIC gene-activity imputation) | 70,631 cells | 359,022 union peaks; 24 broad clusters → 8 classes |
| 3D | H3K27ac HiChIP | 6 regions (PTMN excluded) | 833,975 predicted interactions; 333,730 reproducible in ≥2 regions (40%) |
| Linkage | scATAC co-accessibility | — | 2,822,924 pairs; only ~20% overlap with HiChIP |
| Variant effect | RASQUAL caQTLs (WASP/GATK ASEReadCounter, 10% FDR permutation) + gkm-SVM (GkmExplain, in silico mutagenesis, deltaSVM) | per-cluster models | Tier-1 TF-disruption predictions |

**Anatomical regions (all macrodissected, avg PMI 3.9 h):** isocortex (SMTG BA21/22, PARL BA39, MDFG BA9 — highly inter-correlated, treated as biological replicates), striatum (CAUD, PTMN, anterior commissure level), hippocampus (HIPP, lateral geniculate level), substantia nigra (SUNI, red nucleus level).

**Peak specificity:** 221,062 cell-type-specific peaks (>60%) and 172,111 single-cell-type peaks (48%); 89% of bulk peaks fall in the scATAC union but only 34% of sc peaks are in bulk — i.e. scATAC massively expands the accessible regulatory lexicon. 13/24 broad clusters are region-specific; no gender-segregated clusters (underpowered).

## 2. Cell-Type Resolution (24 broad clusters / 8 classes)

- **Microglia (cluster 24)** — IBA1/CD14/CD11C/PTGS1/PTGS2 accessibility; SPI1 motif/footprint. **Sparse (<20% of cells) yet the ONLY cell type with significant AD heritability enrichment by LDSC.**
- **Astrocytes (13–17)** — GFAP, FGFR3; SOX9/SOX10 shared glial motif; regionally heterogeneous.
- **Excitatory neurons (1, 3, 4)** — SLC17A6/SLC17A7.
- **Inhibitory neurons (2, 11, 12)** — GAD2, SLC32A1; **medium spiny neurons** dominate cluster 2 (DARPP32).
- **Oligodendrocytes (19–23)** — MAG, SOX10; SOX9/SOX10 motifs. Niche for the PICALM regulatory element and KCNIP3→MAL target.
- **OPCs (8–10)** — PDGFRA; ASCL1 motif.
- **Pan-neuronal** — NEFL, RBFOX3, VGF, GRIN1; JUN/FOS footprints.
- **Cluster 18 = putative doublets, excluded.**

Neuronal sub-clustering (1–7, 11, 12; N=21,116) yields **30 neuronal clusters**, resolving **striatopallidal MSNs (clusters 11–12)** vs **striatonigral MSNs (cluster 21)** and **substantia nigra dopaminergic neurons (cluster 7)** — refined TH+ DA subset N=403 from 2 SUNI samples. **No significant AD or PD heritability enrichment in any neuronal subclass peak set** — the disease signal is non-neuronal (microglia, oligodendrocyte) in this reference.

## 3. Variant-to-Regulatory-Element Framework

**9,707 SNPs tested** (3,245 across 44 AD loci; 6,496 across 86 PD loci; 1 shared locus with 34 SNPs). Three-tier evidence ladder:

- **Tier 3** — SNP falls inside an ATAC peak.
- **Tier 2** — peak maps to a target gene via HiChIP 3D interaction and/or co-accessibility.
- **Tier 1** — predicted functional disruption: gkm-SVM TF-motif disruption (GkmExplain, in silico mutagenesis, deltaSVM) and/or RASQUAL allelic imbalance (caQTL).

## 4. Key Locus → Cell-Type Niches

| Locus | Trait | Cell-type element | Mechanism |
|---|---|---|---|
| **PICALM** | AD | Oligodendrocyte-specific, rs1237999 **35 kb upstream** | Disrupts FOS/AP-1 site; allele ↓ accessibility in bulk ATAC; HiChIP contact with PICALM and EED (PRC2) |
| **SLC24A4** | AD | Microglia-specific rs10130373 | Disrupts SPI1 motif; 3D contact to RIN3 promoter (endocytic pathway) |
| **BIN1 / MS4A6A** | AD | Microglial / regulatory | Same paradigm as SLC24A4 |
| **ITIH1–STAB1** (orphan PD) | PD | Microglia-specific intronic STAB1 element, rs181391313 | Disrupts **KLF4** motif |
| **KCNIP3** | PD | rs7585473 >250 kb upstream (oligo-specific, **SOX6** motif) → MAL; rs3755519 neuronal intronic peak → KCNIP3 promoter | KCNIP3 eQTL/caQTL in frontal cortex, hippocampus, cerebellum (95% credible set) |

Bulk region-specific peaks correspond largely to the cell type most abundant in that region — a confound explicitly acknowledged and corrected by the single-cell reference.

## 5. MAPT H1/H2 Haplotype Architecture (PD)

A 1.8-Mb LD block with a ~1-Mb inversion and >2,000 SNPs; 28 differentially accessible 500-bp bins (Wilcoxon signed-rank, FDR<0.01).

- **H1**: putative regulatory element **68 kb upstream** of MAPT promoter with increased intronic-element and promoter contact; additional long-distance (650 kb) contacts to multiple **neuron-specific** elements; H1-associated higher MAPT expression in GTEx.
- **H2**: 3D interactions between upstream domain boundary ("A") and KANSL1 promoter region ("B") (>600 kb, inside inversion breakpoints), plus differential KANSL1 promoter accessibility.
- **Caveat**: expression/3D differences may be a non-functional byproduct of the inversion.

## 6. Methodological Caveats

Small n limits sex-stratified cluster analysis; most nominations are **predictions, not functionally validated**; bulk HiChIP is poorly suited to cell-type-specific loops (hence the low HiChIP/co-accessibility overlap); loci with coding-region LD SNPs were excluded from downstream analysis; primary tissue was unavailable for redistribution. Conclusion: AD/PD inherited risk converges on **microglial SPI1-driven and oligodendrocyte SOX-family regulatory elements** rather than neuronal enhancers in this healthy-brain reference.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "postmortem_human_brain_scatac_ad_pd_corces2020",
    "action": "create",
    "title": "Postmortem Cognitively Healthy Adult Human Brain scATAC-seq Reference (Corces 2020; 70,631 cells, 39 donors, 7 regions, AD/PD GWAS SNP catalog)",
    "cl_id": null,
    "parent": null,
    "notes": "Source context: bulk Omni-ATAC (39 donors, 7 regions, 186,559 peaks) + 10x scATAC (70,631 cells, 24 clusters, 359,022 peaks) + H3K27ac HiChIP (6 regions) + RASQUAL caQTL/gkm-SVM; 9,707 AD/PD GWAS SNPs in tiered framework; regions SMTG/PARL/MDFG/CAUD/PTMN/HIPP/SUNI; avg PMI 3.9 h."
  },
  {
    "type": "cell_identity",
    "id": "microglia_ad_pd_risk_element_spi1",
    "action": "create",
    "title": "AD/PD Risk-Enriched Microglia (SPI1-footprint chromatin state; sole LDSC heritability-enriched brain cell type)",
    "cl_id": "CL:0000129",
    "parent": "microglia",
    "notes": "Cluster 24 of Corces 2020 scATAC; IBA1/CD14/CD11C/PTGS1/PTGS2 accessibility, SPI1 motif/footprint; sparse (<20% of cells) yet only cell type with significant AD heritability enrichment (LDSC); hosts rs10130373 (SLC24A4, SPI1-disrupting) and rs181391313 (STAB1/ITIH1, KLF4-disrupting). Update line likely if a SPI1-state microglia page exists; otherwise create."
  },
  {
    "type": "cell_identity",
    "id": "oligodendrocyte_picalm_regulatory_niche",
    "action": "create",
    "title": "Oligodendrocyte (Corces 2020 scATAC niche: MAG/SOX10, SOX9/SOX10 motif; PICALM 35-kb upstream element + KCNIP3→MAL SOX6 element)",
    "cl_id": "CL:0000128",
    "parent": "oligodendrocyte",
    "notes": "Clusters 19-23; carries the oligodendrocyte-specific PICALM regulatory element (rs1237999, 35 kb upstream, FOS/AP1 disruption, HiChIP contact to PICALM and EED) and the KCNIP3 locus rs7585473 (SOX6 motif, >250 kb upstream) targeting MAL. Distinct chromatin-accessibility niche page subordinate to mature oligodendrocyte."
  },
  {
    "type": "cell_identity",
    "id": "striatopallidal_msn_striatonigral_reference",
    "action": "create",
    "title": "Striatal Medium Spiny Neurons — Striatopallidal (neuron cluster 11-12) vs Striatonigral (cluster 21) Chromatin Reference",
    "cl_id": "CL:0000751",
    "parent": "neuron",
    "notes": "Corces 2020 neuronal sub-clustering distinguishes striatopallidal vs striatonigral MSN chromatin (DARPP32/PPP1R1B, cluster 2 majority); no AD/PD heritability enrichment in any neuronal subclass peak set. Companion to direct-pathway striatal_spn_dspn."
  },
  {
    "type": "cell_identity",
    "id": "substantia_nigra_dopaminergic_neuron_scatac",
    "action": "create",
    "title": "Substantia Nigra TH+ Dopaminergic Neuron (Corces 2020 neuronal cluster 7; refined DA subset N=403 from SUNI)",
    "cl_id": "CL:0000700",
    "parent": "neuron",
    "notes": "Only neuronal subtype specific to SUNI substantia nigra in Corces 2020 scATAC; TH+ refined subset n=403 from 2 donors; no significant PD heritability enrichment in its peak set (despite PD DA-neuron biology)."
  },
  {
    "type": "feature",
    "id": "ad_pd_gwas_non_coding_variant_tier_framework",
    "action": "create",
    "title": "AD/PD GWAS Variant Tiering Framework (Tier 3 = ATAC peak; Tier 2 = HiChIP 3D + co-accessibility target gene; Tier 1 = gkm-SVM TF disruption + RASQUAL allelic imbalance)",
    "cl_id": null,
    "parent": null,
    "notes": "9,707 SNPs (3,245 across 44 AD loci; 6,496 across 86 PD loci; 1 shared locus, 34 SNPs). Tier 1 requires predicted TF-motif disruption (GkmExplain/deltaSVM) and/or caQTL allelic imbalance (WASP/GATK, 10% FDR). Loci with coding-region LD SNPs excluded from downstream analysis."
  },
  {
    "type": "feature",
    "id": "microglial_spi1_spi1_motif_pd_ad_risk_axis",
    "action": "create",
    "title": "Microglial SPI1 Motif Disruption Axis (rs10130373 SLC24A4→RIN3; rs181391313 STAB1→KLF4; AD/PD risk enrichment in microglia)",
    "cl_id": null,
    "parent": null,
    "notes": "Corces 2020: microglia is the only brain cell type with significant AD heritability enrichment (LDSC); rs10130373 in microglia-specific peak disrupts SPI1 site and 3D-contacts RIN3 promoter (endocytic pathway); orphan PD locus ITIH1/STAB1 rs181391313 disrupts KLF4 motif; BIN1 and MS4A6A show the same microglial paradigm."
  },
  {
    "type": "feature",
    "id": "oligodendrocyte_picalm_eed_regulatory_loop",
    "action": "create",
    "title": "Oligodendrocyte-Specific PICALM Regulatory Element (rs1237999, 35 kb upstream; FOS/AP1 disruption; HiChIP contact with PICALM + EED)",
    "cl_id": null,
    "parent": null,
    "notes": "Corces 2020 AD locus; allele decreases chromatin accessibility in bulk ATAC (allelic imbalance); 3D interaction with polycomb repressive EED. Oligodendrocyte-restricted element — the canonical demonstration that AD risk acts in non-neuronal glia."
  },
  {
    "type": "feature",
    "id": "mapt_h1_h2_haplotype_3d_regulatory_architecture",
    "action": "create",
    "title": "MAPT H1/H2 Haplotype 3D Regulatory Architecture (H1: 68-kb upstream element + 650-kb neuronal contacts, higher MAPT expression; H2: boundary A–KANSL1 promoter B >600 kb)",
    "cl_id": null,
    "parent": null,
    "notes": "1.8-Mb LD block, ~1-Mb inversion, >2,000 SNPs; 28 differentially accessible 500-bp bins (Wilcoxon, FDR<0.01). H1 shows increased MAPT promoter contact and GTEx MAPT expression; H2 shifts contacts to KANSL1 promoter inside inversion breakpoints. Caveat: may be non-functional byproduct of inversion."
  },
  {
    "type": "feature",
    "id": "hi_chip_vs_coaccessibility_loop_discordance",
    "action": "create",
    "title": "HiChIP vs scATAC Co-Accessibility Loop Discordance (~20% overlap; HiChIP = shared/bulk loops, co-accessibility = cell-type-specific loops)",
    "cl_id": null,
    "parent": null,
    "notes": "Corces 2020: 2,822,924 co-accessibility pairs vs 833,975 HiChIP predicted interactions (333,730 reproducible in >=2 of 6 regions, 40%); only ~20% overlap. Bulk HiChIP poorly suited to cell-type-specific regulatory loops — reason both are retained."
  },
  {
    "type": "assay",
    "id": "scatac_seq_archr_harmony",
    "action": "create",
    "title": "10x scATAC-seq with ArchR Iterative LSI + Harmony Integration and MAGIC Gene-Activity Imputation (Corces 2020)",
    "cl_id": null,
    "parent": null,
    "notes": "70,631 cells, 24 broad clusters, 359,022 union peaks; harmonic batch integration then Seurat clustering; MAGIC-imputed gene activity scores for marker expression; cluster 18 putative doublets excluded."
  },
  {
    "type": "assay",
    "id": "omniatac_bulk_atac_seq",
    "action": "create",
    "title": "Omni-ATAC-seq (Bulk Nuclei; ENCODE DCC Pipeline, IDR 0.05, 50,000 nuclei/replicate)",
    "cl_id": null,
    "parent": null,
    "notes": "Corces 2020 bulk arm: 39 donors, 7 brain regions, 186,559 reproducible peaks; 89% of bulk peaks overlap the scATAC union but only 34% of sc peaks are in bulk — scATAC expands the regulatory lexicon >2x."
  },
  {
    "type": "assay",
    "id": "hichip_h3k27ac",
    "action": "create",
    "title": "H3K27ac HiChIP (Chromatin Looping; 6 Brain Regions, 833,975 Predicted Interactions, 40% Reproducible)",
    "cl_id": null,
    "parent": null,
    "notes": "Corces 2020; PTMN excluded (overlaps CAUD), leaving 6 regions; 333,730 interactions reproducible in >=2 regions; used for Tier-2 SNP→gene assignment; weak for cell-type-specific loops."
  },
  {
    "type": "assay",
    "id": "rasqual_caqtl_allelic_imbalance",
    "action": "create",
    "title": "RASQUAL caQTL / Allelic-Imbalance Mapping (WASP + GATK ASEReadCounter, 10% FDR Permutation)",
    "cl_id": null,
    "parent": null,
    "notes": "Corces 2020 Tier-1 evidence: chromatin-accessibility QTLs and allele-specific accessibility at heterozygous GWAS SNPs (e.g. PICALM rs1237999 effect allele lowers accessibility)."
  },
  {
    "type": "assay",
    "id": "gkm_svm_motif_disruption_scoring",
    "action": "create",
    "title": "gkm-SVM TF-Motif Disruption Scoring (GkmExplain, In Silico Mutagenesis, deltaSVM; per-cluster ML models)",
    "cl_id": null,
    "parent": null,
    "notes": "Corces 2020: gapped k-mer SVM models trained per 24 scATAC clusters to predict SNP-induced TF-binding disruption (e.g. SPI1, KLF4, SOX6, FOS/AP1 motifs); used as Tier-1 variant-effect evidence."
  },
  {
    "type": "cell_identity",
    "id": "astrocyte_corces2020_scatac_reference",
    "action": "create",
    "title": "Astrocyte — Corces 2020 scATAC Reference (clusters 13-17; GFAP/FGFR3 accessibility, SOX9/SOX10 motif)",
    "cl_id": "CL:0000127",
    "parent": "astrocyte",
    "notes": "Regionally heterogeneous astrocyte chromatin clusters (13-17); SOX9/SOX10 shared glial motif; contributes bulk region-specific peaks in isocortex/hippocampus annotations; no significant AD/PD heritability enrichment in its peak set."
  }
]
```