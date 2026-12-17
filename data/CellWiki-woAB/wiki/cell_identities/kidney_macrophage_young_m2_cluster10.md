---
id: kidney_macrophage_young_m2_cluster10
type: cell_identity
granularity: cell_state
title: Young Kidney Macrophage — M2-Like Cluster 10 (Il10+ MHC-II-high homeostatic program; 1m, 3m)
aliases: [Kidney macrophage cluster 10, TM Senis kidney macrophage cluster 10, young kidney macrophage, M2-like kidney macrophage, kidney macrophage age-shift young pole]
cl_id: CL:0000235
parent: macrophage
confused_with: [kidney_macrophage_old_m1_cluster13, macrophage, monocyte]
core_signature:
  rna:
    pos: [Il10, Cd74, H2-Aa, H2-Ab1, H2-Eb1, C1qa, C1qb, Cxcl16, Hexb, Cd81, Cd72]
  protein:
    pos: [CD68]
    neg: [CD3]
---

# Young Kidney Macrophage — M2-Like Cluster 10

> **Young-predominant** kidney macrophage state resolved along the age axis of the Tabula Muris Senis lifespan atlas (23 organs, >350,000 cells, C57BL/6JN, 1m–30m)[r1]. Gated by an **M2-like, MHC-class-II-high homeostatic program**: `Il10+` with the antigen-presentation trio `H2-Aa`/`H2-Ab1`/`H2-Eb1` + `Cd74`, the complement/lysosomal core `C1qa`/`C1qb` + `Hexb`, and `Cxcl16`/`Cd81`/`Cd72`[r1]. It is the **young pole** of the kidney macrophage age shift and the direct counterpart of [[kidney_macrophage_old_m1_cluster13]][r1].

## Contexts

### Mus musculus · Kidney (normal / young-adult, 1m & 3m)
- **RNA** (`10x droplet 3′ counting`): `Il10+`[r1], `Cd74+`[r1], `H2-Aa+`[r1], `H2-Ab1+`[r1], `H2-Eb1+`[r1], `C1qa+`[r1], `C1qb+`[r1], `Cxcl16+`[r1], `Hexb+`[r1], `Cd81+`[r1], `Cd72+`[r1]
- **Age axis**: this cluster is **predominant at 1m and 3m** — the young-predominant cluster of the kidney macrophage age shift[r1]. Droplet 3′ counting covers **all six age groups (1m, 3m, 18m, 21m, 24m, 30m)**; FACS Smart-seq2 full-length covers **3m/18m/24m only** ([[tabula_muris_dual_facs_droplet_paired_platform]])[r1]
- **Functional reading (author-level)**: an **M2-like** program — `Il10` (anti-inflammatory cytokine) alongside high MHC class II (`H2-Aa`/`H2-Ab1`/`H2-Eb1`/`Cd74`) — i.e. the young kidney macrophage compartment is read as **homeostatic / antigen-presenting-capable**, not pro-inflammatory[r1]
- **`C1qa`/`C1qb` + `Hexb` + `Cxcl16`**: the mature tissue-resident macrophage core shared with the generic [[macrophage]] identity; `Cxcl16` and `Cd72` add the kidney-cluster-10-specific discrimination[r1]
- **Lineage exclusion**: `Cd3e`-negative (`-Cd3e`, i.e. no `CD3` T-cell receptor complex) — the cluster is a myeloid, not lymphoid, inhabitant of the kidney. In the kidney the neighbouring immune populations recovered in the same atlas include T cells (`Cd3d`/`Cd3e`+), whose decline is a *spleen* rather than kidney finding here ([[spleen_aging_t_cell_loss_plasma_cell_expansion]])[r1]; the `-CD3` gate keeps this cluster out of the T-cell compartment[r1]
- **`Cd81` polarity flips with age in the bladder leukocyte compartment**: in the bladder, old leukocytes **lose** the anti-inflammatory `Cd9`/`Cd81` signature[r1]. Do **not** transport the kidney `Cd81+` reading to aged bladder leukocytes as a supporting argument — the two organs report opposite directions of the same gene[r1]

## Distinguishing

- **vs [[kidney_macrophage_old_m1_cluster13]]**: **the age axis itself.** Cluster 10 is young-predominant (1m, 3m) and `Il10+ H2-Aa/H2-Ab1/H2-Eb1+ Cd74+ C1qa/b+ Cxcl16+ Hexb+ Cd81+ Cd72+`; cluster 13 is old-predominant (18m–30m) with `Hp+ Itgal+ Spex1+ Gngt2+` and an M1/pro-inflammatory-like reading[r1]. The two marker panels are **essentially disjoint** — assign by the age-of-origin axis **and** the panel, never by `M2/macrophage` alone[r1]
- **vs [[macrophage]]** (generic): the generic panel (`CD68/C1QA/C1QB/C1QC/APOE/MRC1`) is **shared** and therefore **not** discriminating; the discriminatory part is the age axis + `Il10`/`Cd74`/`Cxcl16`/`Cd72`[r1]
- **vs [[monocyte]]**: monocytes are `S100a8/S100a9/Fcn1/Vcan`-high and lack the mature macrophage `C1qa`/`C1qb` complement core; cluster 10 sits firmly on the mature-macrophage side (`C1qa`/`C1qb`+`Hexb`+)[r1]
- **`Il10+` alone is not a state marker**: `Il10` is a low-abundance cytokine transcript with heavy dropout under 3′ counting; require the MHC-II module (`H2-Aa`/`H2-Ab1`/`H2-Eb1`/`Cd74`) co-positive before calling cluster 10[r1]

## Annotation Pitfalls

- **Relative composition only**: the authors explicitly caution that **dissociation efficiency differs by cell type**, so only **relative** composition shifts with age are interpretable (see [[composition_vs_cell_intrinsic_aging_change_interpretation]])[r1]. Do not quote an absolute kidney-macrophage percentage at 1m or 3m[r1]
- **Cluster-level annotation only**: annotation was cluster-level, propagated from the 3m Tabula Muris reference (~20%), auto-annotated (>70%) then expert-curated against the Cell Ontology; mis-annotation is confined to populations **<30 cells**[r1]. A rare `Il10+` state inside the 3m reference is therefore **invisible**, and absence of a finer state is not evidence of absence[r1]
- **Cross-method batch correction**: bbknn was used to align the two platforms; cluster numbering here is Senis-specific and must be prefixed by the atlas name — `cluster 10` means nothing outside this atlas[r1]
- **Don't leak kidney-macrophage markers into kidney epithelium**: the kidney ageing program is dominated by epithelia (mesangial, capillary EC, ascending limb/TAL decline; tissue-wide `Egf`/`Atp1a1`/`Umod` loss — [[kidney_aging_nephron_abundance_loss_atp1a1_umod]])[r1]; `Atp1a1`/`Umod` per-cell changes are epithelial and are **not** macrophage readouts[r1]
- **Diversity-score context**: the age-regressed Shannon diversity of cluster assignment reports significant change in **immune cells originating from brain and kidney** — i.e. the kidney immune compartment (this cluster's compartment of origin) is one of only two organs with a significant diversity change ([[immune_cell_diversity_score_brain_kidney_age]])[r1]

## References

- [r1] The Tabula Muris Consortium. (2020). A single-cell transcriptomic atlas characterizes ageing tissues in the mouse. Nature, 583(7817), 590-595. 10.1038/s41586-020-2496-1 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **Age-shift pair**: page-level complement is [[kidney_macrophage_old_m1_cluster13]]; the *pair* (young M2-like → old M1-like) is the transferable ageing result, not either single cluster[r1].
- **M1/M2 labels are the authors' shorthand, not a molecular classification**: `M2-like` / `M1/pro-inflammatory-like` are descriptive readings of the two clusters' marker panels; no polarization perturbation (LPS/IFNγ/IL-4) was performed, and no `Mrc1`/`Nos2`/`Arg1` polarization axis is reported for the kidney clusters[r1].
- **Platform**: droplet 3′ counting at all six ages, FACS Smart-seq2 full-length at 3m/18m/24m only — this cluster's age *trajectory* rests on the droplet arm; the FACS arm contributes depth (lowly-expressed `Il10`) at three timepoints only ([[tabula_muris_dual_facs_droplet_paired_platform]])[r1].
- **Caveat (author-level)**: no sample-size justification, no randomization and no blinding; the atlas is a descriptive reference and is not powered for rare-state discovery[r1].
- **Mouse-only**: no human counterpart page; the generic human tissue-macrophage page is [[macrophage]] — do not transport `Il10+ H2-Eb1+` cluster-10 gating to human kidney macrophages without re-derivation.
- Related: [[macrophage]], [[monocyte]], [[kidney_macrophage_old_m1_cluster13]], [[kidney_aging_nephron_abundance_loss_atp1a1_umod]], [[immune_cell_diversity_score_brain_kidney_age]], [[composition_vs_cell_intrinsic_aging_change_interpretation]]; context [[tabula_muris_2018_20_organ_mouse_atlas]]; assay [[tabula_muris_dual_facs_droplet_paired_platform]].