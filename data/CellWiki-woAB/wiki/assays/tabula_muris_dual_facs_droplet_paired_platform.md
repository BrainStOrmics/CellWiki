---
id: tabula_muris_dual_facs_droplet_paired_platform
type: assay
title: Tabula Muris Dual-Platform Design — FACS Plate-Based Full-Length + 10x Droplet 3' Counting on the Same Tissue
modality: rna
aliases: [Tabula Muris dual-platform, FACS + droplet paired design, TM FACS/droplet, tabula_muris_dual_platform, Tabula Muris Senis dual-platform, TM Senis FACS/droplet]
---

# Tabula Muris Dual-Platform Design — FACS Plate-Based Full-Length + 10x Droplet 3′ Counting

> Two complementary single-cell RNA-seq assays applied to the **same perfused organ, same animal**: FACS index-sorting into 96-well plates with full-length (Smart-seq2-style) chemistry, in parallel with 10x droplet 3′ counting. Paired design trades **depth per cell** (rare types, lowly expressed genes, isoform/variant resolution) against **breadth** (thousands of cells per organ, populations missed by plate sorting)[r1].

## Detection Biases

- **Per-cell depth asymmetry**: FACS averages **~814,488 reads/cell** vs droplet **~7,709 UMIs/cell**; FACS yields **~2× more genes/cell** in bladder, liver, lung, mammary gland, trachea, tongue and spleen, yet yields are **comparable in heart and bone marrow**. Because libraries were **near saturation**, the authors argue sequencing depth is *not* the cause of the gap ([[tabula_muris_gene_detection_platform_organ_confound]])[r1].
- **Worked organ magnitudes**: bladder ~4,900 genes/cell (FACS) / ~2,900 (droplet); kidney ~1,400 (FACS) / ~1,900 (droplet) — i.e. the direction of the gap itself is organ-dependent[r1].
- **Droplet-unique recoveries**: kidney **mesangial cells**, splenic **dendritic cells** and splenic **NK cells** are recovered by droplet but missed by plate-based FACS[r1].
- **FACS-unique recoveries**: broader cell-type diversity overall; the most abundant populations captured by *both* methods are epithelial cells and leukocytes[r1].
- **Plate sorting is index-sorted without marker-based pre-gating** in the comparisons reported below, so composition differences are not attributable to marker selection[r1].
- **Droplet 3′ counting** loses isoform/full-length information — cross-reference [[scrna_10x_3p]] for the generic 3′-end bias profile[r1].

### Lifespan (Tabula Muris Senis) schedule — platform × age asymmetry

Senis re-used the pairing but **not on every age**: droplet 10x 3′ at **all six ages (1m, 3m, 18m, 21m, 24m, 30m)**, FACS plate-based Smart-seq2 full-length at **3m, 18m and 24m only**, and **not every tissue at every timepoint**[r4].

- **Cell yield asymmetry**: of 529,823 sequenced cells, **110,824 FACS** and **245,389 droplet** profiled[r4] — droplet contributes ~69% of the retained dataset.
- **Where FACS is irreplaceable in Senis**: full-length coverage enables **TCR/BCR assembly** (TraCeR on 6,000 cells; singlecell-ige on 6,050 cells) and **GATK SNP/mutation discovery** ([[aged_t_cell_b_cell_clonality_expansion_lifespan]], [[age_related_transcriptome_inferred_mutation_burden]])[r4].
- **Where droplet dominates in Senis**: breadth across six ages is what makes age-regression possible for composition, senescence fraction and cluster-assignment diversity ([[cdkn2a_p16_senescence_fraction_increase_aging]], [[immune_cell_diversity_score_brain_kidney_age]])[r4].
- **Both platforms reproduce the senescence result**: the >2-fold age rise in *Cdkn2a*-expressing fraction was observed on **both** FACS and droplet, which is the pairing's strongest cross-platform validation in the ageing dataset[r4].

## QC & Artifact Signals

| Layer | Specification |
|---|---|
| **Plate-based (FACS)** | Single cells index-sorted into 96-well plates; Smart-seq2-style full-length; **≥50,000 reads** cutoff; ~814,488 reads/cell average [r1] |
| **Droplet** | 10x microfluidic 3′ end counting; **≥1,000 UMI** cutoff; ~7,709 UMIs/cell average; ~5,000 cells/sample/channel target [r1] |
| **Common QC floor** | **≥500 genes per cell** [r1] |
| **Normalization / features** | Log-normalization; standardized log-dispersion **≥0.5** variable-gene threshold [r1] |
| **Clustering** | Seurat **v2.2.1**; PCA → shared nearest-neighbor graph → **Louvain** (resolution parameter) → **tSNE** [r1] |
| **Annotation** | **Cluster-level**, not per-cell — mis-annotation confined to populations <30 cells (<4% of dataset) [r1] |

- **Cross-method concordance** (the pairing's validation): **33 shared populations** with bulk profile **Pearson r = 0.74–0.90**; for spleen and kidney the **cell-type proportion correlation reaches r = 0.99** between platforms without marker-based sorting — i.e. no systematic FACS composition bias[r1].
- **Dissociation artifacts**: IEG / dissociation-associated transcripts appear in several organs (including limb muscle) but are **organ-specific in magnitude**; most organs show little activation, and artifacts are argued not to compromise cell-type identification (see [[dissociation_stress_signature]])[r1].
- **No randomization or blinding**, no sample-size justification — authors had access to all metadata; both platforms share the same limitation[r1].
- **Senis-specific QC/specification deltas** (beyond the [r1] table above): cross-method batch correction by **bbknn** before graph-based (Louvain/Leiden) clustering; annotation semi-automated — propagated from the 3m Tabula Muris reference (~20% of cells), auto-annotated (>70%), then expert-curated against the **Cell Ontology**[r4].
- **Age-cohort imbalance is the dominant Senis confound, not platform depth**: FACS exists only at 3m/18m/24m while droplet covers all six ages, and tissue×age coverage is incomplete — age×platform is partially confounded, so age effects must be estimated **within platform and within tissue**[r4].
- **Dissociation-efficiency bias by cell type**: the authors state explicitly that only **relative** composition differences with age are interpretable, not absolute proportions at a given age[r4] — this constrains every platform-level composition claim in the lifespan atlas.
- **Transcriptome-derived mutation calls are indirect**: mutation numbers from GATK on FACS full-length data are inflated by the indirect inference, and were controlled for coverage, expression level and technical error using **ERCC spike-ins**[r4].

## Cross-modal Alignment

- **Do not compare per-cell gene counts across organs or platforms** — the platform × organ confound is the dominant technical axis ([[tabula_muris_gene_detection_platform_organ_confound]])[r1].
- **Use the pairing to decouple biology from method**: a population recovered by *both* assays (33 shared populations, r = 0.74–0.90 bulk profiles) is robust; a population unique to one assay is a candidate method artifact (droplet-only: mesangial cells, splenic DC, splenic NK) — but depth-limited, since FACS is more per-cell genes/cell in 7 organs and droplet more in kidney[r1].
- **Pooled analysis is legitimate**: cell-type identity dominates batch/tissue/dissociation ([[tabula_muris_celltype_identity_dominates_batch]]), which is the empirical warrant for cross-organ clustering; tissue-of-origin must still enter differential models as a covariate[r1].
- **Perfusion is a shared pre-step**: circulating lineages are depleted in both platforms, so blood-associated states cannot be compared between platforms in this atlas (see [[tabula_muris_2018_20_organ_mouse_atlas]])[r1].
- **Senis alignment practice**: **bbknn** cross-method batch correction was used so that, after correction, cell-type markers co-cluster organism-wide (e.g. B cells, endothelial cells) **regardless of tissue or assay platform**[r4]. This is the empirical warrant for pooling FACS and droplet cells into a single lifespan reference — but it does **not** license pooling across ages without an age term, because platform coverage is age-dependent[r4].
- **Match the modality to the question**: repertoire clonality and mutation burden → FACS full-length only; age-regression of composition / senescence fraction / diversity → droplet (six ages) with FACS as the 3m/18m/24m confirmation[r4].
- **Depth-sensitive age claims need per-cell checks**: a tissue-level age DEG list mixes composition with per-cell change, so cross-check against within-cell-type expression before attributing an ageing effect to a platform or a program ([[composition_vs_cell_intrinsic_aging_change_interpretation]])[r4].

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., et al. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5
- [r2] https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE109774 | year: na | if: na | weight: 20
- [r3] https://tabula-muris.ds.czbiohub.org/ | year: na | if: na | weight: 20
- [r4] The Tabula Muris Consortium. (2020). A single-cell transcriptomic atlas characterizes ageing tissues in the mouse. Nature, 583(7817), 590-595. 10.1038/s41586-020-2496-1 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **Reuse pattern**: cite this page whenever a claim requires the *pairing* argument (FACS depth vs droplet breadth; r = 0.74–0.90 / r = 0.99 concordance; droplet-only recoveries). Cite [[scrna_10x_3p]] for generic 3′-end bias and [[snrna_seq]] for nuclear-tissue bias — this page is the **two-assay-on-one-tissue** manual, not a chemistry manual.
- **Retained cell totals**: 100,605 cells (44,949 FACS / 55,656 droplet) across 20 organs from the same 7 mice (3F/4M C57BL/6JN, 10–15 weeks, perfused)[r1]; raw data GSE109774[r2], browser portal[r3].
- **Interpretation guard**: differences in gene-detection between the two assays are explicitly *not* biological; the authors' own framing is that libraries were near saturation, so the ~2× gap in 7 organs remains mechanistically unresolved (candidate explanations: capture efficiency, RNA content per cell, cell-size bias in plate sorting) — treat as an open technical confound rather than a finding[r1].
- **Paired-design precedent** in mice; the human counterpart surveys (e.g. Tabula Sapiens) use a different platform mix, so cross-species platform alignment is not valid at gene-count resolution.