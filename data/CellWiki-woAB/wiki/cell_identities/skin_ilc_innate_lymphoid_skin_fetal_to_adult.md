---
id: skin_ilc_innate_lymphoid_skin_fetal_to_adult
type: cell_identity
granularity: cell_type
title: Skin Innate Lymphoid Cell (ILC1/ILC2/ILC3) and Skin NK Cell
aliases: [Skin ILC, Cutaneous innate lymphoid cell, ILC2, ILC1, ILC3, ILC1/NK, Fetal skin ILC, Skin NK]
cl_id: CL:0001069
parent: immune_cell
confused_with: [nk_cell, cd8_t_cell, skin_t_cell_epidermal_resident_memory_poised]
core_signature:
  rna:
    pos: [KLRB1, IL7R, PTGDR2, GATA3, KLRD1, GNLY]
    neg: [CD3D, CD3E, CD3G, TRAC]
  protein:
    pos: [CD161, CD127]
    neg: [CD3]
---

# Skin Innate Lymphoid Cell (ILC1/ILC2/ILC3) and Skin NK Cell

> CD161(`KLRB1`)+ CD3− innate lymphoid compartment of human skin, spanning ILC2 (`IL7R+ PTGDR2+ GATA3+`), a plastic ILC1/ILC3 continuum, and cytotoxic NK (`KLRD1+ GNLY+ PRF1+ GZMB+ FCGR3A+`); in first-trimester skin this compartment **dominates the lymphoid pool before thymus/bone-marrow/spleen seeding**[r1].

## Contexts

### Homo sapiens · Skin (normal, adult)
- **RNA** (`10x 3′ scRNA-seq`, adult interfollicular skin): +KLRB1 (CD161)[r1], +IL7R[r1], -CD3D[r1], -CD3E[r1], -CD3G[r1], -TRAC[r1]
  - **ILC2** (most distinct ILC state): +IL7R[r1], +PTGDR2 (CRTH2)[r1], +GATA3[r1]
  - **ILC1 / ILC3**: transcriptionally **plastic and mutually overlapping** — the authors do not resolve ILC1 and ILC3 as cleanly separable clusters; ILC1 also overlaps NK[r1]
  - **NK (skin)**: +KLRD1 (CD94)[r1], +GNLY[r1], +PRF1[r1], +GZMB[r1], +FCGR3A (CD16)[r1], -CD3E[r1]
- **Protein** (`flow / CyTOF` context): +CD161[r1], -CD3[r1] — the `CD161+ CD3−` gate is the practical enrichment criterion for the whole compartment[r1]

### Homo sapiens · Skin (first trimester, 7–10 PCW)
- **RNA** (`10x 3′ scRNA-seq`, fetal skin): the **lymphoid compartment is predominantly ILCs** — sampled **before** thymic, bone-marrow and splenic haematopoietic niches are established, so ILCs are the dominant skin-resident lymphoid population at this stage[r1]
- **Fetal ILC**: +IL7R[r1], +RORC[r1], +KIT[r1] → profile **resembles adult ILC3** rather than adult ILC2[r1]
- **Fetal NK**: +GZMM[r1], +GZMK[r1] (vs adult skin NK dominated by `GZMB/GNLY`) — an immature/`GZMK`-skewed cytotoxic program[r1]
- **Developmental reading**: the shift from fetal `RORC+ KIT+ IL7R+` ILCs to the adult ILC2/ILC1/ILC3 + NK mix is presented as an **innate→adaptive lymphoid transition** in developing skin[r1]

## Distinguishing

- **vs [[nk_cell]] (blood/canonical NK)**: the skin atlas treats "ILC1/NK" as an overlapping continuum — only `+KLRD1/+GNLY/+PRF1/+GZMB/+FCGR3A` with `-CD3E` anchors the cytotoxic pole; `KLRB1` alone cannot separate ILC1 from NK[r1].
- **vs [[cd8_t_cell]] / [[t_cell]]**: all ILC states are strictly `-CD3D/-CD3E/-CD3G/-TRAC` (protein `-CD3`)[r1]. Note that cytotoxic `GZMB/GNLY/NKG7` genes are **shared** and cannot be used as the discriminator — CD3 is.
- **vs [[skin_t_cell_epidermal_resident_memory_poised]]**: epidermal T cells are CD3+ and carry a resident-memory program (`RGS1`, `CD44`, `ID2`); ILCs lack both CD3 and the TCR-driven residency signature[r1].
- **ILC2 vs ILC3 within the page**: ILC2 is the separable state (`PTGDR2/IL7R/GATA3`); fetal ILCs are `RORC+ KIT+` (ILC3-like) and are **not** interchangeable with adult ILC2[r1].

## Annotation Pitfalls

- **Plasticity, not three clean clusters**: ILC1/ILC3 (and ILC1/NK) overlap in the feature space of this atlas; do **not** report `ILC1` and `ILC3` percentages as independent, mutually exclusive axes without a stated gating convention[r1].
- **`KLRB1` (CD161) is not ILC-specific**: it is also expressed by `IL17`-producing T cells such as [[skin_cd8_tc17_th17_psoriasis_epidermal]], so `CD161+ CD3−` (both terms) is the required gate[r1].
- **Age-stage confounder**: "ILC-dominant skin lymphoid pool" is a **7–10 PCW** statement. Do not carry it to adult skin, where the lymphoid pool is T-cell dominated[r1].
- **Platform sensitivity**: `IL7R` and `GATA3` are low-copy transcripts; in droplet 3′ data their absence should not be read as ILC2 exclusion without checking `PTGDR2`/`KLRB1`[r1].

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- **Companion context**: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]] (adult + 7–10 PCW skin, 528,253 cells, n=19).
- **Ontology caution**: `CL:0001069` is used here as the closest Cell-Ontology anchor for the ILC (innate lymphoid cell) class; the skin NK pole has its own anchor at [[nk_cell]] (`CL:0000623`).
- **Fetal haematopoiesis implication**: ILC presence at 7 PCW — alongside [[skin_fetal_macrophage_dominant_first_trimester]], [[skin_langerhans_cell_lc1_proliferative]] and moDC — supports pre-bone-marrow, yolk-sac/fetal-liver-derived haematopoiesis in human skin[r1].