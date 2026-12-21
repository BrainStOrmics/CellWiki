---
id: brain_endothelial_adult_mouse_pglyrp1_foxq1
type: cell_identity
granularity: cell_type
title: Adult Mouse Brain Endothelial Cell (Pglyrp1-unique, Foxq1 regulon, Mfsd2a capillary / Gkn3-Hey1 arterial / Slc38a5 vein)
aliases:
  - Brain EC (Kalucka 2020)
  - Adult mouse brain endothelial cell (B subclusters)
  - Pglyrp1+ brain EC
  - BBB endothelial cell (adult mouse, cross-tissue atlas)
  - brain endothelial cluster (B1-B9)
cl_id: CL:0000115
parent: endothelial_cell
confused_with:
  - tabula_muris_brain_endothelial_heterogeneous
  - brain_choroid_plexus_fenestrated_capillary
  - endothelial_tm4sf1_slc38a5_a_v_gradient
  - endothelial_arteriovenous_pseudotime_axis_adult_mouse
  - astrocyte
core_signature:
  rna:
    pos: [Pglyrp1, Foxq1, Mfsd2a, Rgcc, Gkn3, Hey1, Slc38a5, Slc2a1, Slc3a2, Slc7a5, Bsg]
    neg: [Prox1, Lyve1, Pdpn, Ptprc, Acta2]
---

# Adult Mouse Brain Endothelial Cell (Pglyrp1-unique, Foxq1 regulon)

> The **brain** compartment of the adult mouse cross-tissue endothelial atlas (Kalucka 2020): 78 EC subclusters across 11 organs group **by tissue**, and the brain's tissue-unique lead marker is **`Pglyrp1`**, with the SCENIC tissue-defining regulon **`Foxq1`**[r1]. The dominant GSVA signature is **transmembrane transport** — the molecular substrate of the **blood–brain barrier (BBB)** — with a barrier metabolic program (glucose `Slc2a1`, amino acids `Slc3a2`/`Slc7a5`, fatty acids `Bsg`)[r1]. Inside this tissue container sit the `Mfsd2a`+ capillary, the `Gkn3`/`Hey1`+ arterial and the `Slc38a5`+ venous bed states (see [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]])[r1].

## Contexts

### Mus musculus · Brain (normal, adult)
- **RNA** (`10x Genomics 3' scRNA-seq`, single tube, 5 healthy adult mice pooled across 11 tissues; 39,182 sequenced / 32,567 ECs at 83% on `Pecam1`+`Cdh5`; 86,766 reads/cell, 93% saturation, 1,308 genes/cell; Seurat res = 1, k = 10; limma DE; rank-product markers; GSVA vs 615 MSigDB vascular gene sets; SCENIC, RcisTarget mm9): +Pglyrp1[r1], +Mfsd2a[r1], +Rgcc[r1], +Gkn3[r1], +Hey1[r1], +Slc38a5[r1]
- **Tissue-unique lead marker**: **`Pglyrp1`** — one of only three tissue-unique lead markers in the atlas (with `Lcn2` testis, `Tmem100` lung)[r1]
- **SCENIC regulon**: **`Foxq1`** (brain tissue-defining TF module)[r1]
- **GSVA signature**: **transmembrane transport** — top-ranked vascular gene set; the barrier phenotype is a *transport* phenotype[r1]
- **Blood–tissue-barrier metabolic program**: +Slc2a1[r1] (glucose), +Slc3a2[r1] + +Slc7a5[r1] (amino acids), +Bsg[r1] (fatty acids)
- **Intra-tissue bed differences** (metabolic-gene layer, 1,180 metabolic genes reproduce tissue clustering)[r1]:
  - **Arterial** — `Alpl`[r1]
  - **Capillary** — `Glul`[r1] (and `Mfsd2a`/`Rgcc` at the marker layer)[r1]
  - **Vein / capillary / IFN-EC** — `Car4`[r1]
  - **Exception** — **choroid plexus** does not follow this pattern; see [[brain_choroid_plexus_fenestrated_capillary]][r1]
- **Bed ladder (brain, end-to-end)**: arterial `Gkn3`/`Hey1` → large artery `Fbln5`/`Cytl1` → capillary-arterial (arteriolar) `Tgfb2`/`Glul` → capillary `Mfsd2a`/`Rgcc` → capillary-venous (venular) `Tfrc`/`Car4` → vein `Slc38a5` → large vein `Lcn2`[r1] → [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]]
- **Hierarchical pairing**: brain clusters **hierarchically adjacent to testis** EC — the shared axis is the blood–tissue-barrier transport program ([[adult_mouse_testis_endothelial_hoxd9_lcn2]])[r1]
- **Intra-brain exceptions carried as separate pages**: [[brain_choroid_plexus_fenestrated_capillary]] (B9, 1.4%, `Plvap+ Esm1+`, BBB-exempt) and the cross-tissue IFN state [[endothelial_interferon_activated_isg15_cross_tissue]] (B8, `Isg15`+ IHC-validated)[r1]

### Mus musculus · Brain (normal, adult) — atlas cross-reference (different platform)
- **RNA** (`Drop-seq`, 9-region atlas, 690,207 cells; EC n = 16,248, 7 subclusters, 601 retained biological ICs): the arteriovenous axis is a **continuous reciprocal gradient** (`Tm4sf1` ↔ `Slc38a5`, ICs 5/20 vs 3/12), plus the `Cytl1+` arterial remodeling subcluster 6 and the cross-vessel-type IFN state IC 10[r2] → [[endothelial_tm4sf1_slc38a5_a_v_gradient]], [[endothelial_cytl1_arterial_remodeling]], [[endothelial_interferon_antiviral_isg_state]]
- **Note on polarity**: `Slc38a5` is the **vein** rung in [r1] but the **arterial** pole of the gradient in [r2] — see Annotation Pitfalls and `contradictions.md`[r1,r2]
- **Tabula Muris comparison**: the 20-organ adult mouse survey reports brain EC transcriptional heterogeneity **as a finding without a marker-level subtype taxonomy**[r3] → [[tabula_muris_brain_endothelial_heterogeneous]]
- **Atlas-as-reference projection**: `scmap` with the atlas's top-10 markers/phenotype successfully maps **Tabula Muris brain** ECs plus the **Vanlandewijck** brain EC dataset onto this atlas, with no sex bias in phenotype assignment and no evidence of non-EC contamination[r1]

## Distinguishing

- **vs [[tabula_muris_brain_endothelial_heterogeneous]]**: that page is the Tabula Muris **container for a heterogeneity claim** (FACS plate-based + 10x droplet; brain dissected into cerebellum/cortex/hippocampus/striatum and pooled; no brain-EC subtype marker table)[r3]. This page carries an **explicit marker-level identity** (`Pglyrp1` unique, `Foxq1` regulon, `Mfsd2a`/`Gkn3`/`Slc38a5` bed rungs)[r1]. The two are complementary resolutions of the same heterogeneity claim — **do not merge on the shared "brain endothelial" label**
- **vs [[endothelial_tm4sf1_slc38a5_a_v_gradient]]**: that page is the **continuous arteriovenous gradient** formalization (IC-based, brain-only, Drop-seq)[r2]; this page is the **organ-level tissue identity** of brain EC in a 11-tissue atlas, with the bed ladder as a subordinate coordinate[r1]. They differ in granularity (organ identity vs bed position) and in formalization (named rungs vs continuous gradient)
- **vs [[brain_choroid_plexus_fenestrated_capillary]]**: the choroid plexus subcluster (B9, 1.4%) is `+Plvap`, `+Esm1`, BBB-exempt, and is the **explicit exception** to the brain barrier program; this page is the BBB-intact parenchymal brain EC. `Mfsd2a`+ vs `Plvap`+ is the cleanest separator[r1]
- **vs [[endothelial_interferon_activated_isg15_cross_tissue]]**: the IFN hub (B8) is an **overlay state** present in brain, heart, muscle and spleen, not a brain-specific identity; it is `Isg15`+ IHC-validated and can occur on any bed rung[r1]
- **vs [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]]**: that page is the **bed coordinate**; this page is the **tissue container** it applies to. Both labels are needed for a full annotation[r1]
- **vs [[endothelial_cytl1_arterial_remodeling]]**: `Cytl1`+ brain arterial remodeling is a defined Drop-seq subcluster (`Cytl1/Bmx/Mgp/Fbln5/Eln/Igfbp4/Clu`)[r2]; here the `Fbln5`/`Cytl1` pair is the **large-artery rung** of the ladder[r1] — the same state seen twice
- **vs [[endothelial_capillary_tmem100_scavenging]] / [[adult_mouse_lung_endothelial_tmem100_foxf1]]**: `Tmem100` is the **lung** tissue-unique marker, not brain; `Pglyrp1` is brain-unique. Do not swap the two organ lead markers[r1]
- **vs [[astrocyte]] / [[pericyte]] / mural cells**: endfeet and pericytes share the neurovascular unit but are `Pecam1`-negative; this page requires `+Pecam1`+`+Cdh5` and `-Ptprc`, `-Acta2`, `-Pdgfrb`, `-Rgs5`[r1]
- **vs [[endothelial_cell]]**: the pan-endothelial gate is inherited; `Pglyrp1` + `Foxq1` + the transporter module is the added tissue definition[r1]

## Annotation Pitfalls

- **`Pglyrp1` is a tissue-unique marker, NOT a BBB functional marker**: peptidoglycan-recognition protein 1 is an innate-immunity gene, and its brain-EC restriction here is **transcript-level only** — no protein validation was performed for it (the atlas's only 4 validations are `AQP7`, `ESM1`, `ISG15`, `MKI67`)[r1]. Do not read `Pglyrp1+` as "barrier-competent"
- **`Slc38a5` polarity is atlas-dependent**: vein rung in [r1], arterial pole in [r2]. Never transfer the call; always state the atlas and axis formalization[r1,r2]
- **The brain ladder is brain-only**: `Gkn3`, `Hey1`, `Tgfb2`, `Glul`, `Mfsd2a`, `Rgcc`, `Tfrc`, `Car4` were derived in brain; the same bed position in other tissues carries different markers. Porting the ladder across tissues is exactly what the atlas's central result forbids[r1]
- **Capillary rungs are the most tissue-specific (>65% threshold), not the conserved ones**: within the brain container the `Mfsd2a`+ capillary is brain-idiosyncratic; the conserved (across >80% of tissues) markers belong to artery/vein/lymphatic[r1]
- **Choroid plexus breaks the brain rule**: a `Plvap+ Esm1+` brain EC that is BBB-exempt is not an annotation error — it is a genuine, IHC-validated (ESM1 protein) exception. Do not "correct" it into a barrier capillary[r1]
- **Intra-tissue metabolic markers are not bed labels**: `Alpl` (arterial), `Glul` (capillary), `Car4` (vein/capillary/IFN-EC) come from a **1,180-metabolic-gene** sub-analysis; they are metabolic-gene readouts, not standard bed gating panels, and `Car4` additionally marks the IFN state (i.e. is **not** vein-exclusive)[r1]
- **`Car4` is not vein-exclusive**: the same gene is flagged for vein, capillary **and** IFN-EC — a three-way overlap that makes `Car4+` unusable as a single-rung gate[r1]
- **Transcriptome-only identity, in-silico topography**: no spatial validation; the bed axis is a pseudotime ordering from transcriptional similarity on **pooled cells from 5 animals and 11 tissues**. Report brain-of-origin and deduplicate against tissue composition[r1]
- **Dissociation/FACS cell loss**: dissociation survivability differs between large-conduit and capillary ECs; brain EC proportions inherit that bias[r1]
- **Ambient/BBB-gene caution**: `Slc2a1` (GLUT1) is hypoxia-inducible and widely expressed outside endothelium; `Slc7a5`/`Slc3a2` are generic amino-acid transporters. The BBB call needs the **panel** plus the pan-endothelial backbone, never a single transporter[r1]
- **`Pglyrp1` has a rodent-specific expansion** (peptidoglycan recognition genes are duplicated/expanded in mouse relative to human) — do not assume a 1:1 human ortholog gate without an ortholog check[r1]

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular diversity and specializations among the cells of the adult mouse brain. Cell, 174(4), 1015-1030.e16. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5
- [r3] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., ... & Wyss-Coray, T. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- `cell_type` child of [[endothelial_cell]]; `CL:0000115`.
- Context: [[kalucka2020_murine_endothelial_atlas]]; organizing principle: [[tissue_dominant_over_vascular_bed_ec_identity]]; **bed coordinate** page: [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]].
- **Sister organ pages from the same atlas**: [[adult_mouse_liver_endothelial_gata4]], [[adult_mouse_lung_endothelial_tmem100_foxf1]], [[adult_mouse_testis_endothelial_hoxd9_lcn2]], [[adult_mouse_skeletal_muscle_endothelial_pparg]], [[adult_mouse_spleen_endothelial_gata6_nfic]]. Brain is hierarchically paired with **testis** (shared blood–tissue-barrier transport program)[r1].
- **Carried exceptions inside the brain container**: [[brain_choroid_plexus_fenestrated_capillary]] (BBB-exempt), [[endothelial_interferon_activated_isg15_cross_tissue]] (IFN hub), [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]] / [[endothelial_proliferating_mki67_li6_sp7]] (bed-independent states).
- **Human cross-reference**: the retained organ program `FOXQ1`/`FOXF2`/`ZIC1-3` + BBB transporters appears as a **glioma** retention program in the human pan-cancer EC compendium ([[organ_specific_ec_program_retention]]) — an independent, species-crossing corroboration of the `Foxq1` brain regulon and the transporter-based BBB identity.
- **Open questions**: ① whether `Pglyrp1+` brain EC corresponds to any of the Drop-seq IC-defined states (needs cross-dataset embedding, which neither paper did); ② whether the `Alpl`/`Glul`/`Car4` metabolic-bed pattern reproduces in human brain EC; ③ protein/in-situ validation of the brain rung markers (`Gkn3`, `Hey1`, `Mfsd2a`, `Slc38a5`) — none exists in this atlas.