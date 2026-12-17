---
id: utricular_roof_epithelial_cell
type: cell_identity
granularity: cell_type
title: Utricular Roof / Transitional Epithelial Cell (REC1 Nell1+; REC2 Esrrb+; REC3 Vcan+ Ntn1+; TEC Rspo2+)
aliases:
- REC1
- REC2
- REC3
- TEC
- utricular roof epithelial cell
- roof epithelial cell
- transitional epithelial cell
- Nell1+ REC
- Esrrb+ REC
- Vcan+ Ntn1+ REC
cl_id: CL:0000066
parent: epithelial_cell
confused_with:
- utricle_supporting_cell
- cochlear_hensen_phalangeal_sulcus_cell
core_signature:
  rna:
    pos:
    - Nell1
    - Esrrb
    - Vcan
    - Ntn1
    - Rspo2
    neg:
    - Myo7a
    - Sox2
    - Tectb
---

# Utricular Roof / Transitional Epithelial Cell

> The non-sensory, non-supporting epithelium that roofs the mouse utricle (and, in part, the ampulla): **three molecularly discrete roof subtypes (REC1/REC2/REC3)** plus **Rspo2⁺ Kcnj16⁺ transitional epithelial cells (TEC)**[r1]. None of these express the hair-cell gate `Myo7a` nor the supporting-cell program (`Sox2`/`Tectb`), so they form a separate epithelial compartment rather than an SC substate[r1].

## Contexts

### Mus musculus · Utricle (normal, 3 / 12 / 24 mo; male C57BL/6J)
- **RNA** (`10x 3' v3.1 snRNA-seq`, 14,398 utricular nuclei, sctransform / 3,000 HVGs / top 30 PCs / Leiden res 0.5; see [[mouse_inner_ear_aging_snrna_xia2025]]): the roof resolves into three discrete subtypes, each with its own discriminator set[r1]
  - **REC1**: +Nell1[r1], +Rspo2[r1], +Itgb1[r1], +Slc26a4[r1] — `Nell1` is the REC1 discriminator; labels the REC1 roof domain **plus** a ventral saccular domain[r1]
  - **REC2**: +Esrrb[r1], +Rufy4[r1], +Kcne1[r1], +Lrfn5[r1], +Padi1[r1], +Gm20743[r1] — restricted to the **mid-roof and the utricle–ampulla transition**[r1]
  - **REC3**: +Vcan[r1], +Ntn1[r1], +Zfpm2[r1], +Gm40578[r1], +Bmp6[r1] — spans both the **utricular and the ampullary roof**[r1]; `Ntn1` is conjunct with REC2 in the roof region[r1]
  - **TEC (transitional epithelial cells)**: +Rspo2[r1], +Kcnj16[r1], +Lingo2[r1], +Slc25a21[r1] — `Rspo2` covers **TEC + REC1** and is therefore not a TEC-exclusive gate[r1]
- **Negative gates**: none of REC1/REC2/REC3/TEC is `Myo7a⁺` hair cell or `Sox2⁺ Tectb⁺` supporting cell[r1]; TEC's `Kcnj16` is shared with the striolar type I hair cell [[utricular_type_i_hair_cell_kcnj16]] and must not be used alone as a positional signature[r1]
- **Spatial conservation**: the roof's three-subtype spatiotemporal organization is **conserved across 3 / 12 / 24 mo**, i.e. the roof is not re-specified during aging[r1]

### Mus musculus · Utricle (aging, 12 / 24 mo)
- **Aging DEG burden**: **REC1** ranks among the highest utricular aging-DEG populations — the utricle's largest aging transcriptional changes are concentrated in hair-cell subtypes, **ESC**, UF1 and **REC1**[r1]
- **Heterogeneity**: the utricle increases transcriptional variance with age in **most** populations; the explicitly called-out extremes are [[utricular_type_i_hair_cell_kcnj16]] and [[utricular_type_ii_hair_cell_sox2]], not the roof pool[r1]
- **Bulk correlation**: whole-inner-ear bulk RNA-seq (542 up / 141 down persistent DEGs) shows an **immune/phagocytic/IL-6–TNF–IFN-β/γ** program shared with the roof-compartment-bearing tissues; the roof itself is not a known source of these cytosines in this dataset — attribution goes to [[inner_ear_macrophage_iba1]][r1] (see [[inner_ear_inflammaging_shared_signature]])
- **Shared across organs, up at 24 mo**: +Atp1a2[r1], +Slc1a3[r1], +Camk1d[r1], +Ddx60[r1], +Cdk8[r1], +Cntfr[r1], +Gabra2[r1]; **down at 24 mo**: -Gpc6[r1], -Lsamp[r1], -Rora[r1], -Foxp1[r1], -Txnip[r1] — organ-shared, not roof-specific[r1]

## Distinguishing

- **vs [[utricle_supporting_cell]]**: supporting cells are `Sox2⁺` with `Tectb`/`Cyp26b1` (extrastriolar) or `Isl1` (striolar), and `Bmp6` marks the **extrastriolar SC domain**; roof RECs are `Sox2⁻ Tectb⁻` and only **REC3** carries `Bmp6`, confined to the roof rather than the sensory extrastriola[r1]. `Bmp6` therefore cannot be used as a pan-supporting-cell gate in the utricle the way it is a pan-nonsensory marker in the cochlea (see [[cochlear_hensen_phalangeal_sulcus_cell]])[r1].
- **vs [[utricular_type_ii_hair_cell_sox2]]**: that HC3 subtype is `Bmp6⁺ Sox2⁺` and `Myo7a⁺`; REC3 is `Bmp6⁺` but `Myo7a⁻ Sox2⁻` — an `Myo7a` (or `Ptprq`/`Otof`/`Tmc1`) check separates them[r1].
- **vs [[utricular_type_i_hair_cell_kcnj16]]**: `Kcnj16` is a **shared trap** — it marks the striolar type I hair cell AND the transitional epithelial cell; anchor the HC call on the pan-HC gate and the TEC call on `Rspo2`+`Lingo2`/`Slc25a21`[r1].
- **vs [[cochlear_hensen_phalangeal_sulcus_cell]]**: the cochlear nonsensory epithelium is anatomically distinct (organ of Corti flanking cells); `Slc26a4` is shared by REC1 and the cochlear Boettcher's/Claudius cells, so organ context must be fixed before using it[r1].
- **vs the re-assigned "REC4"**: the cluster originally called REC4 is **not a utricular roof subtype** — `Frem2`/`Slc26a7` co-localize in the **saccular** domain ventral to the utricle, i.e. a saccule / utricle-stroma boundary population[r1]. Do not report REC4 as a fourth roof subtype.

## Annotation Pitfalls

- **"REC4" is not utricular**: the single most consequential mis-annotation in this dataset. `Frem2`/`Slc26a7` co-localization places it in the saccule; the utricle has **three** roof subtypes (REC1/2/3) plus TEC, not four[r1]. Any downstream "utricular roof" claim built on REC4 is invalid.
- **`Rspo2` spans TEC and REC1** (and, in the cochlea, Boettcher's/Claudius cells): `Rspo2⁺` alone is not a TEC gate — pair with `Kcnj16`, and pair `Nell1` with `Itgb1`/`Slc26a4` for REC1[r1].
- **`Ntn1` is conjunct with REC2**: the roof-region `Ntn1` signal is shared by REC2 and REC3, so the REC3 call should rest on `Vcan`/`Zfpm2` and not on `Ntn1` alone[r1].
- **`Bmp6` polarity is organ-dependent**: in the **cochlea** `Bmp6` is a pan-nonsensory epithelial marker (present in every nonsensory EC type except pillar cells, absent in MYO7A⁺ HCs)[r1]; in the **utricle** it is restricted to the extrastriolar SC domain plus REC3[r1]. Do not transfer the cochlear rule.
- **snRNA-seq captures nuclei**: `Rspo2`, `Nell1` and `Slc26a4` are 3′-end nuclear counts with real dropout risk; treat a negative as weak evidence and prefer `+` calls from two independent discriminators (see [[snrna_seq]]).
- **No spatial readout for the roof**: subtype assignment is transcriptomic-cluster-based with **no in-situ validation of REC1/REC2/REC3** (unlike the RNAscope-validated cochlear Boettcher's/Claudius `Rspo2`/`Otoa`/`Slc26a4`); the domain assignments ("mid-roof", "utricle–ampulla transition") are author interpretations.

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000066` (epithelial cell), `parent: epithelial_cell`; the roof/transitional cells are generic non-sensory epithelium rather than a distinct CL type[r2].
- **Context**: [[mouse_inner_ear_aging_snrna_xia2025]] · **Assay**: [[snrna_seq]] · **Program feature**: [[inner_ear_hair_cell_aging_gene_modules]] (roof is not a hair-cell module carrier).
- **Neighbours**: [[utricle_supporting_cell]] (sensory-epithelium SC) · [[utricular_type_ii_hair_cell_sox2]] · [[utricular_type_i_hair_cell_kcnj16]].
- **Scope caveat**: male C57BL/6J only (carries the hypomorphic *Cdh23*^753A ARHL allele); utricle only — saccule, cristae and lagena were not profiled, which is precisely why the saccular "REC4" could not be resolved further[r1].
- **Aging note**: REC1 is the roof population to watch in aging DEG analyses; the other roof subtypes are comparatively quiet, and the roof's three-way organization is age-stable[r1].