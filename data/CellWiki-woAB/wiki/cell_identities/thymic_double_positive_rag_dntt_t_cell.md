---
id: thymic_double_positive_rag_dntt_t_cell
type: cell_identity
granularity: cell_state
title: Thymic Double-Positive Uncommitted T Cell (Rag1+ Rag2+ Dntt/TdT+; Cd4+ Cd8a+; Tabula Muris T-cell cluster 0)
aliases: [Tabula Muris T-cell cluster 0, Cluster 0 thymic T, Rag1+ Rag2+ Dntt+ thymocyte, DP uncommitted thymocyte (TM), TdT+ thymic T cell, DN-DP recombinant thymocyte]
cl_id: CL:0000809
parent: t_cell
confused_with: [thymic_pre_t_cell_proliferating_post_vdj, thymic_cd5_high_positive_selection_t_cell, cd4_t_cell, cd8_t_cell]
core_signature:
  rna:
    pos: [Rag1, Rag2, Dntt, Cd4, Cd8a]
    neg: [Cd3e_highature]
---

# Thymic Double-Positive Uncommitted T Cell (Rag1+ Rag2+ Dntt/TdT+; Cd4+ Cd8a+; Tabula Muris T-cell cluster 0)

> **Cluster 0** of the Tabula Muris collective 5-cluster FACS T-cell analysis: **V(D)J recombination is ongoing** — `Rag1`, `Rag2` and `Dntt` (TdT) are high — while `Cd4` and `Cd8a` are **co-expressed**, i.e. an **uncommitted double-positive** thymocyte[r1]. It is the **earliest stage** on the Tabula Muris thymic T axis.

## Contexts

### Mus musculus · Thymus (normal, adult ~3 months, perfused)
- **RNA** (`scRNA`, FACS plate-based full-length, T-cell re-analysis): hi:Rag1[r1], hi:Rag2[r1], hi:Dntt(TdT)[r1], +Cd4[r1], +Cd8a[r1]
- **Interpretation (authors')**: **uncommitted, V(D)J-recombination-active** thymocytes — the T-cell receptor loci are still being rearranged[r1]
- **Position on the Tabula Muris thymic T axis**: **cluster 0 (this page)** → [[thymic_pre_t_cell_proliferating_post_vdj]] (cluster 4, proliferating pre-T, post-V(D)J expansion) → [[thymic_cd5_high_positive_selection_t_cell]] (cluster 3, Cd5-high, positive-selection-like) → mature clusters 1/2 ([[mature_splenic_t_cell_resting]], [[activated_t_cell_mhc_class_ii_expression]])[r1]
- **Collective T-cell analysis frame**: the FACS T cells were re-analysed as **5 clusters (0–4)**; clusters 1–3 are predominantly **single-positive** (`Cd4+` or `Cd8a+`) mature T cells, so **this DP cluster 0 is the exception** — it is the only one retaining both `Cd4` and `Cd8a`[r1]
- **Design**: 7 C57BL/6JN mice (3 female, 4 male), 10–15 weeks; all 20 organs from the **same animals**, **perfused before dissociation** — relevant because it excludes circulating T cells and makes these **tissue-resident** thymocytes[r1]
- **Scope of the FACS track**: 44,949 FACS cells retained (vs 55,656 droplet); the T-cell cluster analysis reported here is on the FACS track[r1] → [[tabula_muris_dual_facs_droplet_paired_platform]]

## Distinguishing

- **vs [[thymic_pre_t_cell_proliferating_post_vdj]] (cluster 4)**: cluster 4 is the **post-V(D)J expansion burst** and is defined by a **cell-cycle program**; this page (cluster 0) is the **recombination-active, non-expansion** stage with `Rag1/Rag2/Dntt` high[r1] → [[cell_cycle_program]]. Do not use proliferation markers to call this cluster.
- **vs [[thymic_cd5_high_positive_selection_t_cell]] (cluster 3)**: cluster 3 is **`Cd5`-high**, predominantly **single-positive**, read as **positive-selection-like**; this page is `Cd5`-not-high, **double-positive** (`Cd4+ Cd8a+`) and reads as uncommitted[r1].
- **vs [[cd4_t_cell]] / [[cd8_t_cell]]**: mature T lineages are **single-positive**; `Cd4` + `Cd8a` co-expression with high `Rag1/Rag2/Dntt` is the gate that keeps these out of the mature lineages[r1].
- **vs [[mature_splenic_t_cell_resting]] (cluster 1) / [[activated_t_cell_mhc_class_ii_expression]] (cluster 2)**: clusters 1/2 are **mature**, predominantly single-positive; cluster 2 additionally carries `Il2ra`/`Il2rb` and MHC class II (`H2-Aa`, `H2-Ab1`) — none of that belongs to this DP thymocyte[r1].
- **vs peripheral naive T cells in the same atlas**: the survey used **perfused** organs, so this is thymic (tissue-resident) `Rag1+` recombination biology, not blood-borne naive T contamination[r1].

## Annotation Pitfalls

- **`Dntt` (TdT) is the discriminating gene, not `Cd4`/`Cd8a`**: DP co-expression alone is shared with other thymocyte states in other atlases; `Rag1`/`Rag2`/`Dntt` high is what makes this **recombination-active** cluster[r1].
- **Cluster-level annotation only**: Tabula Muris annotates **clusters, not cells**; populations **<30 cells** are invisible (mis-annotation is confined to <30-cell populations, **<4%** of the dataset)[r1]. A **stage on a 5-cluster axis** is therefore coarse — the thymic T axis is resolved into 5 clusters over the whole atlas, not a full DN1–DN4 → DP → SP series[r1].
- **No DN/DP numbering**: the paper reports cluster 0 as "double-positive, uncommitted, V(D)J ongoing". It does **not** publish a DN1/2/3/4 or DP-to-SP resolution, so DN/DP stage labels must **not** be imported from other thymocyte atlases[r1].
- **Platform-by-organ gene-detection confound**: FACS yields ~2× more genes/cell than droplet in **seven organs** (bladder, liver, lung, mammary gland, trachea, tongue, spleen) but is **comparable in heart and marrow**; the thymus is not in the ~2× list[r1] → [[tabula_muris_gene_detection_platform_organ_confound]]. Report the platform for any gene-count statement; depth is not the explanation (libraries were near saturation)[r1].
- **Perfused organs deplete circulating lineages**: intended for resident analysis, but **circulating** naive T states are under-represented — an absence claim about peripheral T is not supported by this design[r1].
- **No randomization, no blinding, no sample-size justification**: authors were aware of all metadata; the atlas is a descriptive reference[r1].
- **Dissociation artifacts are organ-specific**: IEG/dissociation-associated transcripts vary by organ in magnitude; cross-organ DEG lists carry organ-specific artifact structure (thymocyte dissociation profile ≠ limb-muscle profile)[r1].

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., ... & Wyss-Coray, T. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **Parent**: `parent: t_cell` (`CL:0000084`); `cl_id: CL:0000809` = double-positive thymocyte (`CD4+ CD8+` αβ T cell). `granularity: cell_state` — this is a **stage** on a differentiation axis, not a terminal cell type.
- **Axis order (verbatim from the paper's cluster table)**: **cluster 0** (this page; `Rag1/Rag2/Dntt`, DP, uncommitted) → **cluster 4** ([[thymic_pre_t_cell_proliferating_post_vdj]]; proliferating pre-T) → **cluster 3** ([[thymic_cd5_high_positive_selection_t_cell]]; `Cd5` high) → clusters 1/2 ([[mature_splenic_t_cell_resting]], [[activated_t_cell_mhc_class_ii_expression]])[r1].
- **Assay**: FACS plate-based **full-length** Smart-seq2-style (~814,488 reads/cell average; ≥50,000 reads cutoff; QC ≥500 genes/cell) — this is why lowly expressed genes such as `Rag1`/`Dntt` are measurable here, unlike a 3′-counting droplet track[r1] → [[tabula_muris_dual_facs_droplet_paired_platform]].
- **No protein/chromatin modality**: the survey is RNA-only (no CITE-seq, no scATAC). Surface CD4/CD8 protein co-expression is **not** measured; the DP call is transcript-level[r1].
- **Open questions**: ① the exact within-cluster cell numbers and organ distribution of the 5 T-cell clusters (the paper reports cluster identity and markers, not per-organ counts for these clusters)[r1]; ② whether cluster 0 contains both DN and DP cells (cluster-level annotation compresses the pre-DP stages); ③ cross-dataset alignment to DN1–DN4/DP thymocyte taxonomies from dedicated thymus atlases was not performed[r1].