---
id: endothelial_arteriovenous_pseudotime_axis_adult_mouse
type: cell_identity
granularity: cell_state
title: Adult Mouse Endothelial Artery -> Capillary -> Vein Pseudotime Axis (Vwf/Vcam1 trajectory poles; brain end-to-end marker ladder)
aliases:
  - EC arteriovenous pseudotime axis
  - artery-capillary-vein pseudotime continuum (Kalucka 2020)
  - adult mouse EC bed axis
  - capillary-arterial (arteriolar) / capillary-venous (venular) axis
  - EC bed-state ladder
cl_id: CL:0000115
parent: endothelial_cell
confused_with:
  - endothelial_tm4sf1_slc38a5_a_v_gradient
  - endothelial_cytl1_arterial_remodeling
  - brain_endothelial_adult_mouse_pglyrp1_foxq1
  - endothelial_artery_col1a1_activated
  - endothelial_vein_igfbp5_ephb4
core_signature:
  rna:
    pos: [Vwf, Vcam1, Gkn3, Hey1, Fbln5, Cytl1, Tgfb2, Glul, Mfsd2a, Rgcc, Tfrc, Car4, Slc38a5, Lcn2]
    neg: [Prox1, Lyve1, Pdpn, Ptprc]
---

# Adult Mouse Endothelial Artery -> Capillary -> Vein Pseudotime Axis

> The **vascular-bed axis** of the adult mouse endothelial atlas (Kalucka 2020; 11 tissues, 32,567 ECs, 78 subclusters): a pseudotime continuum running **artery → capillary → vein**, with **`Vwf` and `Vcam1` at the two large-conduit trajectory poles**[r1]. Unlike a categorical artery/capillary/vein split, this is a **continuous bed-position coordinate**; the deepest-resolved instance is the **brain** end-to-end ladder (`Gkn3/Hey1` → … → `Slc38a5` → `Lcn2`)[r1]. It is the load-bearing axis on which the atlas's cross-tissue conclusion rests (see [[tissue_dominant_over_vascular_bed_ec_identity]]).

## Contexts

### Mus musculus · Brain (normal, adult)
- **RNA** (`10x Genomics 3' scRNA-seq`, single-tube, 5 healthy adult mice pooled; 39,182 sequenced / 32,567 ECs at 83% after `Pecam1`+`Cdh5` gating; 86,766 reads/cell, 93% saturation, 1,308 genes/cell): pseudotime **artery → capillary → vein**[r1]
- **Trajectory poles**: `+Vwf` and `+Vcam1` mark the **large-conduit (artery / large-vein) ends** of the trajectory[r1]
- **Brain end-to-end marker ladder** (the deepest-resolved bed in this atlas)[r1]:

  | Bed state | Brain markers |
  |---|---|
  | Arterial | +Gkn3[r1], +Hey1[r1] |
  | Large artery | +Fbln5[r1], +Cytl1[r1] |
  | Capillary-arterial (arteriolar) transition | +Tgfb2[r1], +Glul[r1] |
  | Capillary | +Mfsd2a[r1], +Rgcc[r1] |
  | Capillary-venous (venular) transition | +Tfrc[r1], +Car4[r1] |
  | Vein | +Slc38a5[r1] |
  | Large vein | +Lcn2[r1] |

- **Nomenclature (explicit in the paper)**: **"capillary-arterial" = arteriolar** and **"capillary-venous" = venular**[r1] — the intermediate states are named by the vein/artery they adjoin, not as a separate capillary subtype. In a mixed-organ decomposition, do **not** rename arteriolar cells "artery" or venular cells "vein"[r1]
- **Conserved vs tissue-specific density**: artery / vein / lymphatic markers are **conserved across >80% of tissues (median rank <35)**, whereas **capillary markers are mostly tissue-specific (>65% threshold)** — the mechanistic basis for "capillary ECs are the most plastic compartment"[r1]
- **Bed axis ≠ tissue axis**: all 78 subclusters still group primarily by **tissue of origin** in hierarchical clustering; this bed ladder is the *second*, subordinate coordinate (see [[tissue_dominant_over_vascular_bed_ec_identity]])[r1]

### Mus musculus · Heart / Skeletal muscle / Kidney / Testis (normal, adult)
- **RNA** (`10x`, same pipeline): the same artery→capillary→vein pseudotime is recovered in each tissue; the **large-conduit poles remain `+Vwf`/`+Vcam1`**, while the capillary interior is tissue-idiosyncratic (`Mfsd2a` is a brain capillary marker and does not transfer)[r1]
- **Tissue-restricted capillary overlays** that sit *on top of* the axis: [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]] (K7/H7/EDL6/So7/T6) and [[endothelial_proliferating_mki67_li6_sp7]] (Li6/Sp7) — both are bed-independent states, not ladder positions[r1]

### Mus musculus · Brain (normal, adult) — choroid plexus exception
- **RNA** (`10x`): the **choroid plexus** subcluster (B9, 1.4%) breaks the ladder — it is `Plvap+ Esm1+` and BBB-exempt, i.e. a brain capillary that is **not** on the `Mfsd2a+` blood–brain-barrier rung; keep it separate (see [[brain_choroid_plexus_fenestrated_capillary]])[r1]

## Distinguishing

- **vs [[endothelial_tm4sf1_slc38a5_a_v_gradient]]**: that page is a **Drop-seq 9-region adult mouse brain** atlas that reports the arteriovenous axis as a **continuous reciprocal gradient** carried by independent components (`Tm4sf1` ↔ `Slc38a5`), and explicitly declines a categorical arterial/venous split[r2]. Kalucka 2020 instead gives a **pseudotime trajectory with discrete named rungs** plus large-conduit poles (`Vwf`/`Vcam1`)[r1]. Same biology, **two different formalizations** (gradient IC vs 7-rung ladder) — see Annotation Pitfalls and [[contradictions|contradictions.md]]
- **vs [[brain_endothelial_adult_mouse_pglyrp1_foxq1]]**: that page is the **tissue identity** (organ-level container, `Pglyrp1`-unique / `Foxq1` regulon); this page is the **bed coordinate** inside it. A brain EC needs both labels[r1]
- **vs [[endothelial_cytl1_arterial_remodeling]]**: `Cytl1`+ arterial remodeling is the **Drop-seq brain subcluster 6** state (`Cytl1/Bmx/Mgp/Fbln5/Eln/Igfbp4/Clu`)[r2]; here, `Fbln5`/`Cytl1` are the **large-artery rung** of the ladder[r1]. The shared `Fbln5`/`Cytl1` tokens argue these are the **same large-artery state** seen in two atlases — cross-linked, not merged
- **vs [[endothelial_artery_col1a1_activated]] / [[endothelial_vein_igfbp5_ephb4]] / [[endothelial_vein_sele_proinflammatory]] / [[endothelial_vein_fabp4_mhc2]]**: those are **human embryonic/fetal** artery- and vein-subcluster states (E15/E16 arteries, E08/E10/E06 veins); this page is the **adult mouse** bed ladder. Same CL anchor, different lifecycle stage and species — never merge[r1]
- **vs [[endothelial_interferon_activated_isg15_cross_tissue]]**: the IFN hub is a **bed-independent, cross-tissue overlay state** (`Isg15`+ validated) that can occur at any ladder position; the ladder says nothing about IFN status[r1]
- **vs [[endothelial_cell]]**: the pan-endothelial gate (`Pecam1`/`Cdh5`) is inherited from the lineage page; the ladder is an *intra-lineage position coordinate*[r1]
- **vs lymphatic EC (`CL:0002138`, e.g. [[endothelial_lyve1_lymphatic]])**: LECs were **sorted and pooled separately** from blood vascular ECs in this atlas and therefore are **not** part of this trajectory[r1]

## Annotation Pitfalls

- **Terminology collision — `Slc38a5` polarity is OPPOSITE in the two brain atlases**: in Kalucka 2020 `Slc38a5` is the **vein** marker[r1]; in Saunders 2018 the `Slc38a5` pole is the **arterial** end of the `Tm4sf1`/`Slc38a5` gradient (IC 5/20 vs IC 3/12)[r2]. Both claims are preserved here and logged in `contradictions.md`. **Never** transfer a `Slc38a5+` = vein or `Slc38a5+` = artery call across datasets — always state which atlas and which axis formalization
- **Pseudotime is an in-silico ordering, not a lineage**: the trajectory is inferred from transcriptional similarity over pooled cells from **5 animals and 11 tissues**; no lineage tracing, no clonal barcoding, no spatial validation. A cell's pseudotime value is a **coordinate**, not evidence that the cell is transiting[r1]
- **Pooled-organ source of the trajectory**: the artery→capillary→vein ordering was computed on a pooled object, so part of the ordering can be driven by **tissue composition** rather than by bed position. Report pseudotime together with tissue of origin[r1]
- **`Vwf` / `Vcam1` are poles, not exclusive markers**: both are large-conduit (artery *and* large vein) markers, so either one alone cannot distinguish artery from vein; use the rung ladder (`Gkn3/Hey1` vs `Slc38a5/Lcn2`) instead[r1]
- **The rungs are brain-derived**: `Gkn3`, `Hey1`, `Tgfb2`, `Glul`, `Mfsd2a`, `Rgcc`, `Tfrc`, `Car4` are the **brain** ladder. Outside brain, the same bed position carries a different, tissue-specific marker set (that is the paper's central point) — do not port the brain ladder to liver, lung, muscle, or gut[r1]
- **`Lcn2` is not large-vein-exclusive across tissues**: `Lcn2` is also the **tissue-unique lead marker of testis EC** in the same atlas, so `Lcn2+` requires a tissue call before it can be read as "large vein"[r1]
- **Capillary markers are the unstable rungs**: because capillary markers are mostly tissue-specific (>65%), the *interior* of the ladder is the least transferable part; the arterial and venous ends are the conserved part[r1]
- **Dropout direction is not monotone along the axis**: 10x 3' SC RNA-seq captures are shallow (1,308 genes/cell), so an absent rung marker is far weaker evidence than a present one; score the ladder as a panel, not gene-by-gene[r1]
- **Only 4 protein validations exist in the whole atlas**: `AQP7`, `ESM1`, `ISG15`, `MKI67` by CD105/CD31 double immunostaining. **No rung of this bed ladder has protein or in-situ validation**[r1]
- **LEC under-profiling**: LECs were pooled/separately sorted and are under-represented, so the absence of a lymphatic rung in this trajectory is a **sampling statement**, not a biological claim[r1]
- **Cell-loss bias from FACS/dissociation**: large-conduit ECs and fragile capillary ECs differ in dissociation survivability, which can tilt pole:interior ratios independently of biology[r1]

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular diversity and specializations among the cells of the adult mouse brain. Cell, 174(4), 1015-1030.e16. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- `cell_state` child of [[endothelial_cell]]; `CL:0000115` anchor. The **bed-position coordinate** companion of the organ-level mouse EC pages ([[brain_endothelial_adult_mouse_pglyrp1_foxq1]], [[adult_mouse_liver_endothelial_gata4]], [[adult_mouse_lung_endothelial_tmem100_foxf1]], [[adult_mouse_testis_endothelial_hoxd9_lcn2]], [[adult_mouse_skeletal_muscle_endothelial_pparg]], [[adult_mouse_spleen_endothelial_gata6_nfic]]).
- Context page: [[kalucka2020_murine_endothelial_atlas]]; organizing principle: [[tissue_dominant_over_vascular_bed_ec_identity]].
- **Conflict registered** (`contradictions.md`): `Slc38a5` arterial-vs-venous polarity is opposite between [r1] (vein rung) and [r2] (arterial pole of the `Tm4sf1`/`Slc38a5` gradient). Both are retained.
- **Open questions**: ① whether the artery→capillary→vein pseudotime corresponds to anatomical flow direction in situ (needs spatial validation — none exists; topography here is purely in silico); ② whether the ladder's *interior* (arteriolar ↔ venular) is a continuum or discrete rungs — the atlas reports named rungs, the Drop-seq atlas reports a continuous gradient; ③ whether the `Vwf`/`Vcam1` pole assignment survives in tissues with very different conduit calibres (e.g. liver sinusoids, spleen).