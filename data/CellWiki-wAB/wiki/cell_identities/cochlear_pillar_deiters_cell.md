---
id: cochlear_pillar_deiters_cell
type: cell_identity
granularity: cell_type
title: Cochlear Pillar Cell (Liph+ Fgfr3+) & Deiters' Cell (Klhl14+ Gpc2+)
aliases:
- PC
- DC
- pillar cell
- Deiters' cell
- Deiters cell
- Liph+ pillar cell
- Klhl14+ Deiters cell
- organ of Corti pillar cell
- phalangeal Deiters cell
cl_id: CL:0002169
parent: epithelial_cell
confused_with:
- cochlear_hensen_phalangeal_sulcus_cell
- utricle_supporting_cell
core_signature:
  rna:
    pos:
    - Liph
    - Klhl14
    - Fgfr3
    - Gpc2
    neg:
    - Bmp6
    - Myo7a
---

# Cochlear Pillar Cell (PC) & Deiters' Cell (DC)

> The two **rigid, `Bmp6`-negative** supporting-cell types of the mouse organ of Corti, jointly separable from the rest of the cochlear nonsensory epithelium by sharing **`Fgfr3`** while each carries a single specific discriminator: **`Liph` for pillar cells**, **`Klhl14` for Deiters' cells**[r1]. They are the **only** cochlear nonsensory epithelial types that lack `Bmp6`, which makes `Bmp6` an effective negative gate for this pair[r1].

## Contexts

### Mus musculus · Cochlea (apical + middle turns; 3 / 12 / 24 mo; male C57BL/6J)
- **RNA** (`10x 3' v3.1 snRNA-seq`, 12,355 cochlear nuclei → 21 cochlear cell types; sctransform / 3,000 HVGs / top 30 PCs / Leiden res 0.7; see [[mouse_inner_ear_aging_snrna_xia2025]]):
  - **Pillar cell (PC)**: +Liph[r1] (specific), +Fgfr3[r1] (shared with DC), **-Bmp6**[r1]
  - **Deiters' cell (DC)**: +Klhl14[r1] (specific), +Fgfr3[r1], +Gpc2[r1], **-Bmp6**[r1]
- **Bmp6 polarity (organ-level rule)**: `Bmp6` is a **pan-nonsensory epithelial marker** of the cochlea — present in every nonsensory EC type **except pillar cells**, and entirely absent from `MYO7A⁺` hair cells[r1]. Note the asymmetry: pillar cells are the only `Bmp6⁻` nonsensory type, while Deiters' cells are reported `Bmp6⁻` as well and thus also fall outside the default pan-nonsensory rule — use `Fgfr3` (PC/DC shared) rather than `Bmp6` to confirm this pair[r1]
- **Hair-cell boundary**: both PC and DC are `Myo7a⁻` at the protein level and sit between/under the hair cells; `Liph`/`Klhl14` should be read against the hair-cell gates of [[cochlear_inner_hair_cell]] and [[cochlear_outer_hair_cell]] (shared HC set `Ptprq`/`Otof`/`Tmc1`, candidate pan-HC `Ap3b2`/`Ankfn1`)[r1]
- **Cochlear region caveat**: only **apical and middle turns** were dissected — the basal turn (the most age-vulnerable region) is not represented, so PC/DC aging signatures here are apex/middle-turn signatures[r1]

### Mus musculus · Cochlea (aging, 12 / 24 mo)
- **Aging DEG landscape**: the cochlea's **largest** aging-DEG populations are [[cochlear_hensen_phalangeal_sulcus_cell]] (RMEC1), [[cochlear_inner_hair_cell]] (IHC, 378 DEGs), the tympanic border cells and the cochlear glial cells; PC/DC are **not** among the top-burden populations[r1]
- **Heterogeneity at 24 mo** (increase in transcriptional variance): **Hensen's cells, OHC, macrophage, astrocyte/AC, inner/outer sulcus cells and cochlear fibroblast 2 (CF2)** — again PC/DC are not listed[r1]
- **Organ-shared aging genes** (cochlea ∩ utricle; not PC/DC-restricted): up at 12 mo *Ptgds, Apoe, Atp1a2, Otos, Apod, Rplp1, Hsp90aa1, Hsp90ab1, Rpl13, Tcf25, Tpt1*; down at 24 mo *Gpc6, Cdh18, Lsamp, Msi2, Rora, Grip1, Foxp1, Syn3, Ptprt, Txnip*; up at 24 mo *Atp1a2, Slc1a3, Camk1d, Ddx60, Cdk8, Cntfr, Gabra2*[r1]
- **DEG specificity**: 62.1% of cochlear aging DEGs occur in a **single** cell type — so most PC/DC DEGs (where present) are not shared and must be read per-type[r1]

## Distinguishing

- **vs [[cochlear_hensen_phalangeal_sulcus_cell]]**: Hensen's cells are `Lockd⁺ Dpysl4⁺ Cobl⁺ Gpc2⁺ Bmp6⁺`; the inner phalangeal/inner border cells are `Gpc2⁺ Cpa6⁺` but **`Lockd⁻ Klhl14⁻`**; the sulcus cells are `Itg9⁺ Eypc⁺ Cd44⁺ Bmp6⁺`. So `Gpc2` is **shared by DC, Hensen's and inner phalangeal cells** — `Gpc2⁺` alone cannot call a Deiters' cell; use `Klhl14` (DC-specific) plus `Fgfr3`[r1]
- **vs [[cochlear_inner_hair_cell]] / [[cochlear_outer_hair_cell]]**: hair cells are `Myo7a⁺` and `Ptprq⁺/Otof⁺/Tmc1⁺`; IHC adds `Atp2a3`, `Chrm3`, `Nrxn1`, `Dnm1`, `Ripor3`; OHC adds `Slc26a5`, `Dnm3`, `Chrna10`, `Ocm`, `Atp2b2`. PC/DC carry none of these[r1]
- **vs [[utricle_supporting_cell]]**: the utricular SC pair is `Tectb⁺`-based with `Bmp6` **regional** (extrastriolar); in the cochlea `Bmp6` is **pan-nonsensory except PC** (and DC). The same gene flips polarity between organs — anchor organ context first[r1]
- **vs cochlear glial cells (GC1/GC2)**: glia have a **conspicuous aging DEG scale** and are not epithelial; they are not part of this page[r1]

## Annotation Pitfalls

- **`Fgfr3` is a PC/DC *shared* marker, not a discriminator**: it is the one gene the two types have in common; `Liph` (PC) and `Klhl14` (DC) do the separating. Using `Fgfr3⁺` to "call a pillar cell" is the standard error here[r1]
- **`Gpc2` is heavily cross-shared**: it appears in Deiters' cells, Hensen's cells and inner phalangeal/border cells — a `Gpc2⁺` cell cannot be assigned without `Klhl14`/`Lockd`/`Cpa6`[r1]
- **Pillar cells are the `Bmp6` exception that defines the rule**: `Bmp6` is a pan-nonsensory epithelial marker **except** in pillar cells. Treating `Bmp6⁻` as "hair cell" will mis-call pillar cells as hair cells — always confirm with `Myo7a`/`Ptprq`[r1]
- **`Bmp6` is absent in MYO7A⁺ hair cells**, making it a useful HC-purity exclusion gate in the cochlea — but only in the cochlea (see the utricular `Bmp6` caveat in [[utricle_supporting_cell]])[r1]
- **No protein-level validation for `Liph`/`Klhl14`** in this study (unlike the RNAScope-validated `Rspo2`/`Otoa`/`Slc26a4` of Boettcher's/Claudius cells): both PC and DC rest on snRNA-seq only[r1]
- **Basal turn absent**: PC is the structural element whose loss/remodelling is classically basal-turn-linked in ARHL; the exclusion of the basal turn limits any anatomical extrapolation[r1]
- **Nuclei, not cells**: `Liph`/`Klhl14` nuclear counts are dropout-prone (see [[snrna_seq]]); require two-gene support (`Liph`+`Fgfr3` or `Klhl14`+`Gpc2`+`Fgfr3`)[r1]

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0002169` (supporting cell), `parent: epithelial_cell`; pillar cells and Deiters' cells are the rigid, mechanically load-bearing supporting cells of the organ of Corti[r2].
- **Context**: [[mouse_inner_ear_aging_snrna_xia2025]] · **Assay**: [[snrna_seq]] · **Feature**: [[inner_ear_hair_cell_aging_gene_modules]].
- **Neighbours**: [[cochlear_hensen_phalangeal_sulcus_cell]] · [[cochlear_inner_hair_cell]] · [[cochlear_outer_hair_cell]] · [[utricle_supporting_cell]].
- **Scope caveat**: male C57BL/6J only (hypomorphic *Cdh23*^753A ARHL allele); apical + middle cochlear turns only; fibroblasts and some stromal compartments were not profiled[r1].
- **Aging note**: PC/DC are a low-aging-DEG, low-heterogeneity pair relative to the Hensen's/sulcus/RMEC1/IHC populations — a useful negative comparator when ranking cochlear aging vulnerability[r1].