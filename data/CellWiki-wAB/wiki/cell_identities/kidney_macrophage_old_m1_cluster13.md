---
id: kidney_macrophage_old_m1_cluster13
type: cell_identity
granularity: cell_state
title: Old Kidney Macrophage — M1/Pro-Inflammatory-Like Cluster 13 (Hp+ Itgal+ Spex1+ Gngt2+; 18m–30m)
aliases: [Kidney macrophage cluster 13, TM Senis kidney macrophage cluster 13, old kidney macrophage, M1-like kidney macrophage, kidney macrophage age-shift old pole]
cl_id: CL:0000235
parent: macrophage
confused_with: [kidney_macrophage_young_m2_cluster10, macrophage, monocyte]
core_signature:
  rna:
    pos: [Hp, Itgal, Spex1, Gngt2]
  protein:
    pos: [CD68]
    neg: [CD3]
---

# Old Kidney Macrophage — M1/Pro-Inflammatory-Like Cluster 13

> **Old-predominant** kidney macrophage state resolved along the age axis of the Tabula Muris Senis lifespan atlas (23 organs, >350,000 cells, C57BL/6JN, 1m–30m)[r1]. Gated by a short, atypical panel — `Hp+` (haptoglobin), `Itgal+` (CD11a / integrin αL), `Spex1+`, `Gngt2+` — read by the authors as an **M1/pro-inflammatory-like** program[r1]. It is the **old pole** of the kidney macrophage age shift and the direct counterpart of [[kidney_macrophage_young_m2_cluster10]][r1].

## Contexts

### Mus musculus · Kidney (normal / aged, 18m, 21m, 24m, 30m)
- **RNA** (`10x droplet 3′ counting`): `Hp+`[r1], `Itgal+`[r1], `Spex1+`[r1], `Gngt2+`[r1]
- **Age axis**: this cluster is **predominant across 18m, 21m, 24m and 30m** — the old-predominant cluster of the kidney macrophage age shift[r1]. Droplet 3′ counting covers **all six age groups (1m, 3m, 18m, 21m, 24m, 30m)**; FACS Smart-seq2 full-length covers **3m/18m/24m only** ([[tabula_muris_dual_facs_droplet_paired_platform]])[r1]
- **Functional reading (author-level)**: an **M1/pro-inflammatory-like** program[r1]. The four markers are **not** the canonical M1 panel (`Nos2`/`Cd80`/`Cd86`/`Il1b`/`Tnf`) — the polarization label is a descriptive reading of the cluster's age association, not a mechanism
- **`Itgal` (CD11a, integrin αL)**: the β2-integrin αL chain — adhesion/leukocyte migration axis; consistent with the authors' reading of the aged kidney myeloid compartment as **pro-inflammatory** rather than simply rearranged[r1]
- **`Hp` (haptoglobin)**: a hemoglobin-scavenging acute-phase protein; an **acute-phase / stress** readout rather than a canonical macrophage-polarization gene, and note: no per-cell protein confirmation is provided by the atlas[r1]
- **`Spex1`, `Gngt2`**: low-prevalence, non-canonical markers — under 3′ counting these are **shallow** and should not be used as single-gene gates (see Annotation Pitfalls)[r1]

## Distinguishing

- **vs [[kidney_macrophage_young_m2_cluster10]]**: **the age axis itself.** Cluster 13 is old-predominant (18m–30m) with `Hp+ Itgal+ Spex1+ Gngt2+`; cluster 10 is young-predominant (1m, 3m) and `Il10+ H2-Aa/H2-Ab1/H2-Eb1+ Cd74+ C1qa/b+ Cxcl16+ Hexb+ Cd81+ Cd72+`[r1]. The two panels are **essentially disjoint** — assign by the age-of-origin axis **and** the panel; never by the `M1`/`M2` word alone[r1]
- **vs [[macrophage]]** (generic): the generic panel (`CD68/C1QA/C1QB/C1QC/APOE/MRC1`) is **shared** and therefore **not** discriminating. Notably cluster 13 is defined **without** the mature-macrophage complement core — so the generic `C1qa`-positivity check will neither confirm nor exclude it[r1]
- **vs [[monocyte]]**: no `S100a8/S100a9/Fcn1/Vcan` monocyte program is reported for this cluster; `Itgal` is shared with many leukocytes and is **not** a monocyte marker[r1]
- **`Hp` is not macrophage-specific**: haptoglobin is a hepatocyte acute-phase product (droplet ambient RNA hazard — an aged liver is `Alb`-low but immune-signature-high; see [[liver_aging_kupffer_il1b_double_positive_lsec_mrc1]])[r1]. A kidney droplet cluster carrying `Hp` should be read together with its other three markers before calling identity[r1]
- **Lineage exclusion**: `Cd3e`-negative (`-Cd3e`, i.e. no `CD3` T-cell receptor complex) — as with the young pole, this is a myeloid and not a lymphoid kidney inhabitant. The `-CD3` gate matters most in the aged kidney, where the wider ageing atlas reports T-cell compartment changes in other organs (`Cd3d`↓ in spleen, [[spleen_aging_t_cell_loss_plasma_cell_expansion]])[r1]; `Itgal+` alone (also on T cells) must not pull this cluster into the T-cell compartment[r1]
- **Age-restricted state, not a lineage**: no evidence is presented that cluster 13 is a separate lineage or a stably transmissible cell type; it is an age-associated state on the same [[macrophage]] parent[r1]

## Annotation Pitfalls

- **Relative composition only**: the authors explicitly caution that **dissociation efficiency differs by cell type**, so only **relative** composition shifts with age are interpretable (see [[composition_vs_cell_intrinsic_aging_change_interpretation]])[r1]. Do not quote an absolute kidney-macrophage percentage at 18m–30m, and do not read the young→old cluster shift as a net gain of macrophages[r1]
- **Thin marker panel**: only **four** discriminative genes; `Spex1` and `Gngt2` in particular are low-prevalence under 3′ counting, so per-cell absence is weak evidence. Treat the cluster call as **cluster-level**, and use the age association as the primary anchor[r1]
- **Cluster-level annotation only**: annotation was propagated from the 3m Tabula Muris reference (~20% of the dataset), auto-annotated (>70%), then expert-curated against the Cell Ontology; mis-annotation is confined to populations **<30 cells**[r1]
- **Cross-method batch correction**: bbknn was used to align the two platforms; `cluster 13` is a **Senis-specific** number and must always be atlas-qualified[r1]
- **Don't confuse with the organ's dominant ageing signal**: the kidney ageing story is dominated by **epithelial/stromal abundance loss** — mesangial cells, capillary endothelial cells, and ascending-limb/TAL decline, with tissue-wide `Egf`/`Atp1a1`/`Umod` loss ([[kidney_aging_nephron_abundance_loss_atp1a1_umod]])[r1]. A myeloid cluster-level shift is a **separate axis** and must not be offered as the explanation for the nephron-abundance decline[r1]
- **Diversity-score context**: the age-regressed Shannon diversity of cluster assignment is significant **specifically in immune cells originating from brain and kidney** — the kidney immune compartment is one of only two organs with a significant diversity change ([[immune_cell_diversity_score_brain_kidney_age]])[r1]
- **Old-age endpoints are not monotonic elsewhere in this atlas**: systemically, the `Cdkn2a`/p16-expressing fraction at **30m is lower than at 24m** ([[cdkn2a_p16_senescence_fraction_increase_aging]])[r1] — so a 30m-old kidney macrophage cluster should not be assumed to be the most extreme state[r1]

## References

- [r1] The Tabula Muris Consortium. (2020). A single-cell transcriptomic atlas characterizes ageing tissues in the mouse. Nature, 583(7817), 590-595. 10.1038/s41586-020-2496-1 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **Age-shift pair**: page-level complement is [[kidney_macrophage_young_m2_cluster10]]; the *pair* (young M2-like → old M1-like) is the transferable ageing result, not either single cluster[r1].
- **M1/M2 labels are the authors' shorthand, not a molecular classification**: no polarization perturbation (LPS/IFNγ/IL-4) was performed and no `Nos2`/`Arg1`/`Mrc1` axis is reported for the kidney clusters; `M1/pro-inflammatory-like` is a reading of the age association + `Itgal`/`Hp`[r1].
- **Platform**: droplet 3′ counting at all six ages (so the four old timepoints 18m/21m/24m/30m are droplet-only); FACS Smart-seq2 full-length at 3m/18m/24m contributes depth for lowly-expressed genes at three timepoints ([[tabula_muris_dual_facs_droplet_paired_platform]])[r1].
- **Caveat (author-level)**: no sample-size justification, no randomization and no blinding; the atlas is a descriptive reference and is not powered for rare-state discovery[r1].
- **Mouse-only**: no human counterpart page; the generic human tissue-macrophage page is [[macrophage]] — do not transport `Hp+ Itgal+` cluster-13 gating to human aged kidney macrophages without re-derivation.
- **Cross-tissue parallel worth watching**: aged liver shows a `Clec4f+ Il1b+` double-positive Kupffer-cell increase with **unchanged** total Kupffer number ([[aged_kupffer_cell_clec4f_il1b_double_positive]], [[liver_aging_kupffer_il1b_double_positive_lsec_mrc1]])[r1] — the same pattern of "fraction rises, compartment size does not" applies to the kidney macrophage clusters and is the reason composition-vs-cell-intrinsic decomposition matters here ([[composition_vs_cell_intrinsic_aging_change_interpretation]])[r1].
- Related: [[macrophage]], [[monocyte]], [[kidney_macrophage_young_m2_cluster10]], [[kidney_aging_nephron_abundance_loss_atp1a1_umod]], [[immune_cell_diversity_score_brain_kidney_age]], [[composition_vs_cell_intrinsic_aging_change_interpretation]]; context [[tabula_muris_2018_20_organ_mouse_atlas]]; assay [[tabula_muris_dual_facs_droplet_paired_platform]].