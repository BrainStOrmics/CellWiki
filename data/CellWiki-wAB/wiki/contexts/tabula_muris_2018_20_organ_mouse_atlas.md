---
id: tabula_muris_2018_20_organ_mouse_atlas
type: context
title: Tabula Muris 20-Organ Adult Mouse Single-Cell Atlas
species: Mus musculus
tissue: Multi-organ
uberon_id: null
aliases: [Tabula Muris, Tabula Muris 20-organ atlas, TM 2018, tabula_muris_2018, Tabula Muris Senis, TM Senis, Tabula Muris lifespan atlas]
conditions: [normal, adult_steady_state, perfused_organs, ageing, lifespan_series]
---

# Tabula Muris 20-Organ Adult Mouse Single-Cell Atlas

> Umbrella context for the 2018 Tabula Muris survey: **20 organs from the same 7 C57BL/6JN mice (3 female / 4 male, 10–15 weeks)**, all **perfused before dissociation**, profiled by **two complementary assays** on the same tissue — plate-based FACS full-length and 10x droplet 3′ counting — yielding **100,605 retained cells** (44,949 FACS / 55,656 droplet)[r1].
>
> **Lifespan extension (Tabula Muris Senis, 2020)**: the same consortium re-sampled **23 tissues/organs** from male and female C57BL/6JN mice across **six age groups — 1m, 3m, 18m, 21m, 24m, 30m** — profiling **>350,000 cells**; of 529,823 sequenced cells, **110,824 FACS (Smart-seq2 full-length) and 245,389 droplet (10x 3′)** profiles passed QC and were annotated[r4]. Annotation was semi-automated (propagated from the 3m Tabula Muris reference for ~20% of cells, auto-annotation for >70%, then expert curation against the Cell Ontology), with cross-method batch correction by **bbknn** followed by graph-based clustering[r4].

## Spatial Compartments

The design is **organ-first at sampling, cell-type-first at analysis**. Because the pooled FACS tSNE shows cell-type identity dominating tissue-of-origin (see [[tabula_muris_celltype_identity_dominates_batch]]), the atlas is used as a **cross-organ cell-type reference**: e.g. endothelial cells from ≥5 organs co-cluster ([r1] clusters 3 and 48 → [[tabula_muris_endothelial_cell_crossorgan_cluster]]), mesenchymal/stromal cells co-cluster across ≥4 organs (clusters 1 and 24), and B cells co-cluster across fat, limb muscle, lung, spleen, marrow and liver (cluster 2)[r1].

- **Perfused vascular beds**: all organs were perfused prior to dissociation, deliberately enriching **tissue-resident immune populations** and depleting perfusion-borne circulating cells[r1] — this is what makes the activated T-cell MHC class II finding ([r1]) a *tissue-adjacent* result rather than blood contamination ([[mhc_class_ii_expression_activated_mouse_t_cell]]).
- **Thymic niche** (site of the T-cell maturation axis): [[thymic_double_positive_rag_dntt_t_cell]] → [[thymic_pre_t_cell_proliferating_post_vdj]] → [[thymic_cd5_high_positive_selection_t_cell]][r1].
- **Splenic / non-thymic periphery**: [[mature_splenic_t_cell_resting]] and [[activated_t_cell_mhc_class_ii_expression]][r1].
- **Limb-muscle interstitium**: a novel *Chodl*-expressing population ([[tabula_muris_lec_chodl_limb_muscle]]; [[tabula_muris_limb_muscle_chodl_novel_population]])[r1].
- **CNS vasculature**: in-vivo transcriptional heterogeneity among brain endothelial cells ([[tabula_muris_brain_endothelial_heterogeneous]])[r1].

### Ageing re-sampling (Tabula Muris Senis, 2020)
After **bbknn** cross-method correction, cell-type markers still co-cluster organism-wide (e.g. B cells, endothelial cells) **regardless of tissue or assay platform**, so the lifespan atlas is likewise used as a cross-organ, cross-age cell-type reference[r4].

- **Bladder ageing niche**: mesenchymal/stromal loss (~3-fold) with urothelial expansion, endothelial decline and leukocyte increase ([[bladder_aging_mesenchymal_loss_urothelial_expansion]])[r4].
- **Kidney ageing niche**: mesangial + capillary endothelial + ascending-limb/TAL decline, tissue-wide *Egf*/*Atp1a1*/*Umod* loss with cell-intrinsic compensation in surviving cells ([[kidney_aging_nephron_abundance_loss_atp1a1_umod]])[r4]; age-shifted macrophages [[kidney_macrophage_young_m2_cluster10]] (young) → [[kidney_macrophage_old_m1_cluster13]] (old)[r4].
- **Brain myeloid niche**: aged microglia upregulating MHC-I + interferon-response modules ([[aged_microglia_h2k1_ifit_isg_state]])[r4].
- **Liver ageing niche**: hepatocyte loss with rising immune signature and a *Clec4f*+*Il1b*+ double-positive Kupffer state ([[liver_aging_kupffer_il1b_double_positive_lsec_mrc1]]; [[aged_kupffer_cell_clec4f_il1b_double_positive]])[r4].
- **Splenic / mammary age remodelling**: [[spleen_aging_t_cell_loss_plasma_cell_expansion]][r4].

## Cell Roster

Cell entities recorded across the atlas (umbrella roster; organ-level priors are deliberately not duplicated here — this page points to the cross-organ types the paper names):

### normal (adult steady state, perfused)
- **Endothelial**: [[endothelial_cell]], [[tabula_muris_endothelial_cell_crossorgan_cluster]] (FACS clusters 3 and 48, ≥5 organs), [[tabula_muris_brain_endothelial_heterogeneous]], [[tabula_muris_lec_chodl_limb_muscle]] [r1]
- **T-cell axis (collective 5-cluster FACS analysis)**: [[thymic_double_positive_rag_dntt_t_cell]] (cluster 0), [[thymic_pre_t_cell_proliferating_post_vdj]] (cluster 4), [[thymic_cd5_high_positive_selection_t_cell]] (cluster 3), [[activated_t_cell_mhc_class_ii_expression]] (cluster 2), [[mature_splenic_t_cell_resting]] (cluster 1) [r1]
- **Broadly shared cross-organ types named by the paper**: epithelial cells and leukocytes are the most abundant populations captured by **both** methods; FACS recovers broader cell-type diversity, while droplet uniquely recovers kidney mesangial cells and splenic dendritic / NK cells [r1] (see [[tabula_muris_dual_facs_droplet_paired_platform]])
- **Organ-level diversity (20 organs)**: aorta, bladder, bone marrow, brain (cerebellum, cortex, hippocampus, striatum), diaphragm, fat (brown, gonadal, mesenteric, subcutaneous), heart, kidney, large intestine, limb muscle, liver, lung, mammary gland, pancreas, skin, spleen, thymus, tongue, trachea [r1]

### normal — sex- and depot-stratified fat
- All four fat depots (**brown, gonadal, mesenteric, subcutaneous**) are sampled from the **same mice**, and **both sexes are represented in every organ** — supporting sex- and depot-stratified adipocyte subclustering (brown-fat and mesenteric-fat adipocyte heterogeneity) [r1]

### ageing (Tabula Muris Senis — 1m / 3m / 18m / 21m / 24m / 30m)
- **Age-emergent myeloid states**: [[aged_microglia_h2k1_ifit_isg_state]] (brain, clusters 10/12/14 at 18m/24m; young = clusters 1/6 at 3m), [[kidney_macrophage_old_m1_cluster13]] (18m–30m), [[aged_kupffer_cell_clec4f_il1b_double_positive]] [r4]
- **Young/homeostatic counterparts that shift with age**: [[kidney_macrophage_young_m2_cluster10]] (1m, 3m) [r4]
- **Panel-scale ageing hallmarks (not cell identities)**: [[cdkn2a_p16_senescence_fraction_increase_aging]], [[aged_t_cell_b_cell_clonality_expansion_lifespan]], [[age_related_transcriptome_inferred_mutation_burden]], [[immune_cell_diversity_score_brain_kidney_age]] [r4]
- **Organ-level ageing programs**: [[bladder_aging_mesenchymal_loss_urothelial_expansion]], [[kidney_aging_nephron_abundance_loss_atp1a1_umod]], [[liver_aging_kupffer_il1b_double_positive_lsec_mrc1]], [[spleen_aging_t_cell_loss_plasma_cell_expansion]] [r4]
- **Interpretation rule across all tissues**: [[composition_vs_cell_intrinsic_aging_change_interpretation]] [r4]
- **Tissue panel (23 tissues/organs)**: bladder, bone marrow, brain (cerebellum, cortex, hippocampus, striatum), fat (brown, gonadal, mesenteric, subcutaneous), heart, aorta, kidney, large intestine, limb muscle, diaphragm, liver, lung, mammary gland, pancreas, skin, spleen, thymus, tongue, trachea [r4]
- **Platform-by-age coverage**: droplet at all six ages; FACS/Smart-seq2 only at 3m/18m/24m, and not every tissue at every timepoint ([[tabula_muris_dual_facs_droplet_paired_platform]]) [r4]

## Annotation Pitfalls

- **Platform-by-organ detection confound**: genes/cell differs by *both* organ and platform (FACS ~2× droplet in bladder, liver, lung, mammary gland, trachea, tongue, spleen; comparable in heart and marrow), so gene-count differences must not be read as biology ([[tabula_muris_gene_detection_platform_organ_confound]])[r1].
- **Cluster-level annotation only**: annotation was performed at cluster level, so mis-annotation is confined to populations **<30 cells** (<4% of the dataset); the worked example is 10 thymus 'leukocyte'-annotated cells inside the 2,379-cell endothelial cluster 3, which are *Pecam1*+ endothelium ([[tabula_muris_celltype_identity_dominates_batch]])[r1]. Singletons and <30-cell states are therefore invisible; finer states require re-clustering within organ.
- **Perfusion is an intended depleting step**: circulating blood lineages are under-represented, so blood-associated states (circulating B/T) cannot be quantified from this atlas[r1].
- **Dissociation/IEG profiles are organ-specific in magnitude** and do not prevent cell-type identification; cross-organ DEG lists will still contain organ-specific artifact structure[r1].
- **Mixed-organ clusters are the design, not a defect**: endothelial/mesenchymal/B-cell co-clustering is the empirical justification for cross-organ aggregation, but tissue-of-origin effects remain and require organ covariates in differential models[r1].
- **Method caveats (author-level)**: no sample-size justification, **no randomization and no blinding** (authors were aware of all metadata); the atlas is a descriptive reference, not powered for rare-state discovery[r1].
- **Dissociation efficiency differs by cell type (Senis caveat)**: absolute cell-type proportions at any single age are *not* interpretable — only **relative composition shifts with age** are[r4]. Apply this whenever an ageing proportion change is reported (e.g. bladder stromal loss, kidney TAL decline).
- **Bulk vs per-cell deconvolution (Senis caveat)**: ageing bulk-tissue gene-expression change is driven by **both** composition shifts and per-cell changes — never read a tissue-level DEG as cell-intrinsic without checking per-cell expression ([[composition_vs_cell_intrinsic_aging_change_interpretation]])[r4].
- **Age-cohort and platform imbalance**: FACS exists at 3m/18m/24m only, droplet at all six ages, and tissue×age coverage is incomplete — age comparisons must be matched within platform and tissue[r4] ([[tabula_muris_dual_facs_droplet_paired_platform]]).
- **Transcriptome-inferred mutation rates are indirect and inflated**: transcriptome-derived mutation counts are computed under indirect assumptions and were controlled only for coverage, expression level and technical error via ERCC spike-ins ([[age_related_transcriptome_inferred_mutation_burden]])[r4].
- **Semi-automated annotation**: ~20% of Senis cells carry reference-propagated labels and >70% carry auto-annotated labels before expert curation against the Cell Ontology — novel/rare ageing states may inherit parent-cluster labels[r4].
- **Diversity score is a cluster-assignment statistic**: the Shannon-entropy diversity score depends on the clustering resolution used, so cross-tissue comparisons inherit cluster-granularity bias ([[immune_cell_diversity_score_brain_kidney_age]])[r4].

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., et al. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5
- [r2] https://tabula-muris.ds.czbiohub.org/ | year: na | if: na | weight: 20
- [r3] https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE109774 | year: na | if: na | weight: 20
- [r4] Tabula Muris Consortium. (2020). A single-cell transcriptomic atlas characterizes ageing tissues in the mouse. Nature, 583(7817), 590-595. 10.1038/s41586-020-2496-1 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **Data resources**: interactive browser at `tabula-muris.ds.czbiohub.org`[r2], normalized counts + metadata on Figshare, raw reads at GEO **GSE109774**[r3], analysis code on GitHub[r1].
- **Umbrella scope**: this page is the *context* anchor only. Do not copy per-cell marker tables here — per-cell-type gates live on the linked `cell_identity` pages; assay bias lives on [[tabula_muris_dual_facs_droplet_paired_platform]]; the paper's transferable analytical results live on [[transcription_factor_grammar_136_tf_atlas_entanglement]] and [[tf_set_reprogramming_factor_nomination]].
- **Notable new biology flagged by the paper** (4 explicit discoveries): potential new roles for *Neurog3*, *Hex3* and *Prss53* in adult pancreas ([[adult_pancreas_neurog3_hex3_prss53_novel_roles]]); a *Chodl*-expressing population in limb muscle ([[tabula_muris_limb_muscle_chodl_novel_population]]); transcriptional heterogeneity among brain endothelial cells; MHC class II expression by adult mouse T cells ([[mhc_class_ii_expression_activated_mouse_t_cell]])[r1].
- **Mouse analogue of the human multi-organ atlases**; cell-type-level priors are shared, but platform mix (FACS plate + droplet) and perfusion differ from droplet-only human surveys — compare cell-type presence, not absolute per-cell gene counts.
- **Two papers, one context page**: [r1] is the 2018 adult 20-organ baseline (100,605 cells, 7 mice, 10–15 weeks); [r4] is the 2020 lifespan extension (Tabula Muris Senis: 23 tissues, >350,000 cells, 6 age groups, 110,824 FACS + 245,389 droplet QC-passed). Report which paper a claim comes from — adult-only statements are [r1], age-stratified statements are [r4].
- **Global ageing hallmarks recorded from Senis** (mostly *not* cell identities, hence `feature` pages): cellular senescence ([[cdkn2a_p16_senescence_fraction_increase_aging]]), TCR/BCR clonality expansion ([[aged_t_cell_b_cell_clonality_expansion_lifespan]]), genomic instability ([[age_related_transcriptome_inferred_mutation_burden]]), immune diversity score ([[immune_cell_diversity_score_brain_kidney_age]])[r4].
- **Age-axis cell states created from Senis** (age-shifted clusters, not new cell types): [[kidney_macrophage_young_m2_cluster10]], [[kidney_macrophage_old_m1_cluster13]], [[aged_microglia_h2k1_ifit_isg_state]], [[aged_kupffer_cell_clec4f_il1b_double_positive]][r4].
- **Overlap caveat with Alzheimer's signatures**: 55 of the top 200 old-vs-young microglial DEGs overlap an Alzheimer's-disease-specific microglial signature — treat MHC-I/IFN-response ageing microglia as a shared ageing/degeneration program, not AD-exclusive[r4].