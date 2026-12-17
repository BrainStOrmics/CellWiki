---
id: cochlear_hensen_phalangeal_sulcus_cell
type: cell_identity
granularity: cell_type
title: Cochlear Nonsensory Epithelium — Hensen's (Lockd+), Inner Phalangeal/Border (Gpc2+ Cpa6+), Sulcus (Itg9+ Cd44+), Boettcher/Claudius (Rspo2+ Slc26a4+), Reissner's Membrane & Tympanic Border
aliases:
- Hensen's cell
- HeC
- inner phalangeal cell
- IPhC
- inner border cell
- IBC
- inner sulcus cell
- ISC
- outer sulcus cell
- OSC
- Boettcher cell
- Claudius cell
- BC
- CC
- Reissner's membrane epithelial cell
- RMEC1
- RMEC2
- tympanic border cell
- TBC1
- TBC2
- cochlear nonsensory epithelial cell
cl_id: CL:0002169
parent: epithelial_cell
confused_with:
- cochlear_pillar_deiters_cell
- utricular_roof_epithelial_cell
- utricle_supporting_cell
core_signature:
  rna:
    pos:
    - Lockd
    - Gpc2
    - Cpa6
    - Itg9
    - Cd44
    - Rspo2
    - Slc26a4
    - Bmp6
    neg:
    - Myo7a
---

# Cochlear Nonsensory Epithelium (Hensen's · Phalangeal/Border · Sulcus · Boettcher/Claudius · Reissner's Membrane · Tympanic Border)

> The **six** non-sensory, non-supporting epithelial populations of the mouse cochlea, unified by **`Bmp6`** — the pan-nonsensory epithelial marker that is absent in `MYO7A⁺` hair cells and absent in pillar cells[r1]. Each subtype carries one or two specific discriminators; together they dominate the cochlear aging-DEG landscape (RMEC1 has the **largest aging DEG scale** in the organ, and the tympanic border cells are also prominent)[r1].

## Contexts

### Mus musculus · Cochlea (apical + middle turns; 3 / 12 / 24 mo; male C57BL/6J)
- **RNA** (`10x 3' v3.1 snRNA-seq`, 12,355 cochlear nuclei → 21 cochlear cell types; sctransform / 3,000 HVGs / top 30 PCs / Leiden res 0.7; see [[mouse_inner_ear_aging_snrna_xia2025]]):
  - **Hensen's cells (HeC)**: +Lockd[r1] (primary discriminator), +Dpysl4[r1], +Cobl[r1], +Gpc2[r1], +Bmp6[r1]
  - **Inner phalangeal / inner border cells (IPhC/IBC)**: +Gpc2[r1], +Cpa6[r1], **-Lockd**[r1], **-Klhl14**[r1], +Bmp6[r1]
  - **Inner / outer sulcus cells (ISC/OSC)**: +Itg9[r1], +Eypc[r1], +Cd44[r1], +Bmp6[r1]
  - **Boettcher's / Claudius cells (BC/CC)**: +Rspo2[r1], +Otoa[r1], +Slc26a4[r1] — **age-stable**, RNAscope-validated[r1]
  - **Reissner's membrane epithelial cells (RMEC1 / RMEC2)**: +Bmp6[r1]
  - **Tympanic border cells (TBC1 / TBC2)**: +Bmp6[r1]
- **Pan-nonsensory rule**: `Bmp6` is expressed by **all** cochlear nonsensory epithelial types **except pillar cells**, and is **entirely absent in `MYO7A⁺` hair cells**[r1] — a usable exclusion gate for hair-cell purity (see [[cochlear_inner_hair_cell]], [[cochlear_outer_hair_cell]])
- **Protein / in-situ**: **`Rspo2`, `Otoa`, `Slc26a4` were RNAscope-validated** for the Boettcher's/Claudius population, and this subtype is **age-stable** — no significant age-related compositional shift[r1]. The other five subtypes rest on snRNA-seq alone
- **Anatomical neighbours**: pillar cells and Deiters' cells flank and underlie the hair cells and are the `Bmp6⁻` exception ([[cochlear_pillar_deiters_cell]])[r1]

### Mus musculus · Cochlea (aging, 12 / 24 mo)
- **Largest aging-DEG scale in the cochlea**: **RMEC1**, then [[cochlear_inner_hair_cell]] (378 aging DEGs), the **tympanic border cells**, and the cochlear **glial cells**[r1]
- **Heterogeneity increase at 24 mo**: **HeC, OHC, macrophage, astrocyte/AC, ISC/OSC, cochlear fibroblast 2 (CF2)** — i.e. two of this page's subtypes (Hensen's, inner/outer sulcus) are transcriptional-variance extremes[r1]
- **DEG specificity**: 62.1% of cochlear aging DEGs are restricted to a **single cell type** — nonsensory epithelial aging genes are largely subtype-private, so pooling them into one "nonsensory" module hides the signal[r1]
- **OHC contrast**: OHC carries **very few** aging DEGs despite sharing modules with IHC — the classic IHC-vulnerability readout; RMEC1's large burden sits at the opposite end of the same scale[r1]
- **Organ-shared aging genes** (cochlea ∩ utricle; not subtype-restricted): up at 12 mo *Ptgds, Apoe, Atp1a2, Otos, Apod, Rplp1, Hsp90aa1, Hsp90ab1, Rpl13, Tcf25, Tpt1*; down at 24 mo *Gpc6, Cdh18, Lsamp, Msi2, Rora, Grip1, Foxp1, Syn3, Ptprt, Txnip*; up at 24 mo *Atp1a2, Slc1a3, Camk1d, Ddx60, Cdk8, Cntfr, Gabra2*; **rise-then-fall**: *Apod, Apoe, Ptgds* (shared), *Hsp90aa1/Hsp90ab1* (cochlea only — monotonic in utricle), *Srrm2*[r1]
- **Inflammaging**: the shared up-gene set across ≥3 cell types (`Tnfsf8, Ly86, Il33, Il2rb, Hspb1, Hsp1a1, H2aa, Cxcl13, Cxcr1, Cd74, Ccl5, C1qa`) includes `Il33`, a barrier-epithelium alarmin — see [[inner_ear_inflammaging_shared_signature]]; the primary cytokine source in this study is the macrophage ([[inner_ear_macrophage_iba1]])[r1]

## Distinguishing

- **vs [[cochlear_pillar_deiters_cell]]**: pillar cells (`Liph⁺ Fgfr3⁺`) and Deiters' cells (`Klhl14⁺ Gpc2⁺ Fgfr3⁺`) are the **`Bmp6⁻`** pair; everything on this page is `Bmp6⁺`. `Gpc2` is cross-shared (DC, HeC, IPhC) and `Klhl14` is the DC-specific separator[r1]
- **Hensen's vs inner phalangeal/inner border**: `Lockd` (HeC) vs `Cpa6` (IPhC/IBC); the IPhC/IBC is explicitly `Lockd⁻ Klhl14⁻`, which is what separates it from both Hensen's and Deiters'[r1]
- **Hensen's vs sulcus cells**: `Lockd`/`Dpysl4`/`Cobl` vs `Itg9`/`Eypc`/`Cd44`[r1]
- **Boettcher's/Claudius vs everything else**: `Rspo2`/`Otoa`/`Slc26a4`, RNAscope-validated; additionally the only subtype reported **age-stable**[r1]
- **vs [[utricular_roof_epithelial_cell]]**: the utricular REC1 shares `Rspo2` and `Slc26a4` with cochlear Boettcher's/Claudius, and REC3 shares `Bmp6`; these are **separate organs** and the shared markers are exactly why organ context must be established before gating[r1]
- **vs [[cochlear_inner_hair_cell]] / [[cochlear_outer_hair_cell]]**: hair cells are `Myo7a⁺`/`Ptprq⁺`/`Otof⁺`/`Tmc1⁺` and `Bmp6⁻`[r1]

## Annotation Pitfalls

- **`Bmp6` is the pan-nonsensory gate — but with two exceptions**: pillar cells are `Bmp6⁻` (a nonsensory type that breaks the rule), and in the **utricle** `Bmp6` is regional (extrastriolar SC + REC3) rather than pan-epithelial. Never transfer the cochlear rule to the utricle, and never call `Bmp6⁻` cells "hair cells" without `Myo7a`/`Ptprq`[r1]
- **`Rspo2` is not Boettcher/Claudius-specific**: it is also a utricular marker (TEC + REC1) and it is shared with the cochlear `Rspo2`-positive Boettcher/Claudius domain — organ must be fixed; within the cochlea `Rspo2`+`Otoa`+`Slc26a4` together identify the subtype[r1]
- **`Gpc2` triple-sharing**: Deiters' cells, Hensen's cells and inner phalangeal/border cells all express `Gpc2`. `Gpc2` alone does not discriminate any of the three[r1]
- **`Slc26a4` is not exclusive**: shared with utricular REC1; in the cochlea use it with `Otoa`/`Rspo2`[r1]
- **Cluster/name-level traps**: `ISC`/`OSC` here mean *inner/outer sulcus* cells, **not** the utricular "SSC" or the otocyst *otic* clusters; `TBC` = tympanic border cells, not T-cell/B-cell[TBC is an organ-specific abbreviation in this study][r1]
- **RNAscope validation is one-sided**: only the Boettcher's/Claudius markers (`Rspo2`, `Otoa`, `Slc26a4`) got in-situ validation; the `Lockd`/`Cpa6`/`Itg9`/`Cd44` and RMEC/TBC calls rest on snRNA-seq alone[r1]
- **"Reissner's membrane" and "tympanic border" are anatomical labels applied to clusters**, not spatially confirmed populations; the study did not perform in-situ mapping for RMEC1/RMEC2 or TBC1/TBC2[r1]
- **Basal cochlear turn excluded**: the aging-DEG ranking (RMEC1 top, TBCs prominent) applies to **apical + middle turns only**[r1]
- **Nuclei, not cells**: snRNA-seq under-detects cytosolic transcripts; see [[snrna_seq]][r1]

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0002169` (supporting cell of the inner ear / nonsensory epithelium), `parent: epithelial_cell`; this page is a **composite page for the six cochlear nonsensory epithelial populations** (not a single CL type) — treat each bullet as its own gate[r2].
- **Context**: [[mouse_inner_ear_aging_snrna_xia2025]] · **Assay**: [[snrna_seq]] · **Features**: [[inner_ear_hair_cell_aging_gene_modules]], [[inner_ear_inflammaging_shared_signature]].
- **Neighbours**: [[cochlear_pillar_deiters_cell]] · [[cochlear_inner_hair_cell]] · [[cochlear_outer_hair_cell]] · [[inner_ear_macrophage_iba1]] · [[utricular_roof_epithelial_cell]].
- **Scope caveat**: male C57BL/6J only (hypomorphic *Cdh23*^753A ARHL allele); fibroblasts not profiled; only apical + middle turns[r1].
- **Split note**: this page exceeds the 4-substate rule (six populations) and is a deliberate **composite** rather than a single identity — the discriminators and their pitfalls are the point of the page; split into per-subtype pages if any one subtype becomes the focus of its own literature[r1].