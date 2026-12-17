---
id: tabula_muris_brain_endothelial_heterogeneous
type: cell_identity
granularity: cell_state
title: Brain Endothelial Cell — Transcriptionally Heterogeneous In Vivo (Tabula Muris 20-Organ Survey)
aliases: [Brain endothelial cell (Tabula Muris), Heterogeneous brain EC, Brain EC transcriptional heterogeneity, TM brain endothelial cell]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_tm4sf1_slc38a5_a_v_gradient, endothelial_interferon_antiviral_isg_state, endothelial_cytl1_arterial_remodeling, endothelial_neuron_vascular_ad_pfc, tabula_muris_endothelial_cell_crossorgan_cluster]
core_signature:
  rna:
    pos: [Pecam1, Cdh5, Cldn5]
    neg: [Ptprc, Epcam]
---

# Brain Endothelial Cell — Transcriptionally Heterogeneous In Vivo (Tabula Muris 20-Organ Survey)

> One of the paper's **four explicitly flagged notable discoveries**: **transcriptional heterogeneity among brain endothelial cells in vivo**[r1]. In the 20-organ adult mouse survey, brain ECs are not a single uniform compartment — they resolve into transcriptionally distinct subsets within the CNS vasculature. This page is the **container for the cross-organ endothelial comparison** in Tabula Muris: brain ECs sit inside the pooled endothelial clusters **3 and 48**, which aggregate endothelial cells from **≥5 organs**[r1].

## Contexts

### Mus musculus · Brain (normal, adult ~3 months, perfused)
- **RNA** (`scRNA`, FACS plate-based full-length + 10x droplet 3′): pan-endothelial backbone +Pecam1[r1], +Cdh5[r1], +Cldn5[r1], -Ptprc[r1], -Epcam[r1]
- **Brain sampling**: brain was dissected into **cerebellum, cortex, hippocampus and striatum**[r1] — heterogeneity reported here is pooled across these regions, **not** region-resolved
- **In-vivo heterogeneity claim**: the authors report **transcriptional heterogeneity among brain endothelial cells** as a standalone notable finding[r1]; the survey therefore does **not** treat "brain endothelial cell" as a single transcriptionally homogeneous type
- **Cross-organ EC aggregation**: **clusters 3 and 48** of the pooled FACS tSNE contain endothelial cells from **≥5 organs** — brain ECs are one of the contributing organs, so brain EC ≈ aorta EC ≈ lung EC at cluster level[r1] → [[tabula_muris_endothelial_cell_crossorgan_cluster]]
- **Worked mis-annotation example (cluster 3, n = 2,379)**: **10 thymus "leukocyte"-annotated cells** inside the 2,379-cell endothelial cluster 3 are actually **`Pecam1+` endothelium**, not leukocytes[r1] → [[tabula_muris_celltype_identity_dominates_batch]]
- **Design**: 7 C57BL/6JN mice (3 female, 4 male), 10–15 weeks, all 20 organs from the **same animals**, **perfused before dissociation** — a deliberate choice to recover tissue-resident rather than circulating cells[r1]

### Mus musculus · Brain (normal, adult) — KB cross-reference (different atlas)
- **Developmental brain EC subclusters (not this paper)**: the KB already holds **embryonic** mouse brain EC subclusters (`Cytl1+`, `Clu+`, `Fabp4+`) — see [[endothelial_cytl1_arterial_remodeling]], [[endothelial_artery_clu_low_collagen]], [[endothelial_vein_fabp4_mhc2]]. Those are **developmental** (>E11/E16 arteries/veins) and **single-organ**; Tabula Muris is **adult** and **whole-body**. Do **not** merge the two taxonomies[r1]
- **Adult mouse brain EC axes from another atlas**: [[endothelial_tm4sf1_slc38a5_a_v_gradient]] (continuous arteriovenous gradient) and [[endothelial_interferon_antiviral_isg_state]] (IC 10, cross-vessel-type ISG overlay) come from a **Drop-seq 9-region adult mouse brain atlas**, not Tabula Muris[r1]
- **Disease brain EC**: [[endothelial_neuron_vascular_ad_pfc]] is human AD prefrontal cortex — orthogonal species/disease frame[r1]

## Distinguishing

- **vs [[endothelial_tm4sf1_slc38a5_a_v_gradient]]**: that page resolves adult mouse brain ECs along a **continuous arteriovenous gradient** (`Tm4sf1` ↔ `Slc38a5`, independent components); Tabula Muris reports heterogeneity **at the level of a notable finding**, without a marker-level arteriovenous axis — treat the two as **complementary resolutions of the same heterogeneity claim**, not competing markers[r1].
- **vs [[endothelial_interferon_antiviral_isg_state]]**: IC 10 is a **cross-vessel-type IFN/antiviral state** (`Ifit1/2/3`, `Isg15`, `Rsad2`); Tabula Muris does not report an ISG-defined brain EC subset. Absence here is a **detection-scope statement**, not evidence against IC 10[r1].
- **vs [[endothelial_cytl1_arterial_remodeling]] / [[endothelial_vein_fabp4_mhc2]] / [[endothelial_artery_clu_low_collagen]]**: those are **embryonic** mouse artery/vein subclusters; this page is **adult** tissue-resident brain endothelium. Different developmental stage — never merge[r1].
- **vs [[tabula_muris_endothelial_cell_crossorgan_cluster]]**: that page is the **cross-organ aggregation** (clusters 3 & 48, ≥5 organs); this page is the **brain-specific** reading of the same clustering — the heterogeneity claim on the CNS side. Same clusters, different annotation question[r1].
- **vs [[endothelial_cell]]**: the pan-endothelial gate (`PECAM1/CDH5/CLDN5/KDR`) is inherited; brain EC additionally has barrier-specific programs (`Cldn5`, plus BBB tight-junction machinery) which are **not** discriminators within the EC lineage[r1].
- **vs neurons / glia in the same dissociation**: the brain samples contain neurons, astrocytes, oligodendrocytes and microglia; `-Ptprc` excludes myeloid, and the endothelial gate (`Pecam1`/`Cdh5`) must be applied before any "brain EC" call. Note that **cluster 53** — astrocytes admixed with epithelial cells — showed the **highest heterogeneity score** in the atlas and is the paper's annotation warning case[r1].

## Annotation Pitfalls

- **Heterogeneity ≠ a named taxonomy**: the paper states heterogeneity as a discovery statement; it does **not** publish a brain-EC-subcluster marker table in the manner of the dedicated brain atlases. Any subtype name you read here (arterial, capillary, venous) must be sourced from the **brain atlases**, not from Tabula Muris[r1].
- **Cluster-level annotation only**: the survey annotates **clusters, not cells**; mis-annotation is confined to populations of **<30 cells** (<4% of the dataset)[r1]. Invisible singletons and <30-cell states mean brain-EC heterogeneity is likely **under-resolved**, so this page's `granularity: cell_state` reflects a **state-level container**, not a validated subtype.
- **Platform-by-organ gene-detection confound**: FACS yields **~2× more genes/cell** than droplet in seven organs (bladder, liver, lung, mammary gland, trachea, tongue, spleen), but the two platforms are **comparable in heart and marrow**[r1] → [[tabula_muris_gene_detection_platform_organ_confound]]. Always report which platform a brain-EC observation came from; gene-count differences are not biological[r1].
- **Perfusion depletes circulating cells**: this is intended (resident-immune recovery) but means **circulating** EC-adjacent populations are under-represented — do not read the absence of a blood-associated EC state as biological absence[r1].
- **Dissociation artifacts are organ-specific**: IEG/dissociation-associated transcripts appear in several organs with **organ-specific magnitude**; the authors argue artifacts do not compromise cell-type identification, but cross-organ DEG lists will carry organ-specific artifact structure — brain EC DEGs vs other organs are **not** artifact-free[r1].
- **The 10 "leukocyte" cells in cluster 3 are `Pecam1+` endothelium**: this is the canonical illustration that **cluster-level annotation mislabels small populations** — and, in the reverse direction, that a "leukocyte" label is not automatically trustworthy. Gate on `Pecam1`/`PtpRc` before trusting a leukocyte label in an EC cluster[r1].
- **No sample-size justification, no randomization, no blinding**: the authors state they were aware of all metadata; the atlas is a **descriptive reference**, not powered for rare-state discovery[r1].

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., ... & Wyss-Coray, T. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **Parent**: `parent: endothelial_cell` (`CL:0000115`). Filed at `granularity: cell_state` because this page is a **state/container** for brain EC heterogeneity in a whole-body atlas, not a validated `cell_type` — the paper names the heterogeneity but does not deliver a brain-EC subtype taxonomy[r1].
- **Distinct from the embryonic brain EC subclusters** already in the KB (`Cytl1+`, `Clu+`, `Fabp4+`), which are **developmental and single-organ**; Tabula Muris is **adult** and **whole-body**. Same CL anchor, different lifecycle stage — keep separate[r1].
- **Cross-organ anchor**: the brain-EC heterogeneity finding is best read together with [[tabula_muris_endothelial_cell_crossorgan_cluster]] (clusters 3 & 48, ≥5 organs) and [[tabula_muris_celltype_identity_dominates_batch]] (cell-type identity dominates tissue-of-origin)[r1].
- **Data resources**: tabula-muris.ds.czbiohub.org (browser), Figshare (counts/metadata), **GEO GSE109774** (raw), GitHub (code)[r1].
- **Open questions**: ① whether brain-EC heterogeneity in Tabula Muris corresponds to the arteriovenous `Tm4sf1`/`Slc38a5` gradient measured by Drop-seq — needs cross-dataset embedding, which the paper did not do[r1]; ② whether the reported heterogeneity is a **region** effect (cerebellum/cortex/hippocampus/striatum were pooled at analysis), an **arteriovenous** effect, or a **state** effect (e.g. ISG overlay)[r1]; ③ protein/in-situ validation — the survey is RNA-only (Smart-seq2 plate-based + 10x droplet), no CITE-seq, no spatial modality[r1].