---
id: skin_langerhans_cell_lc1_proliferative
type: cell_identity
granularity: cell_state
title: Skin Langerhans Cell LC1 — Highest Cell-Cycle Enrichment (Langerin+ CD1a-lo CD11c-lo)
aliases: [LC1, Proliferative Langerhans cell, Ki67+ Langerin+ LC, LC1 (cell-cycle high)]
cl_id: CL:0000453
parent: dendritic_cell
confused_with: [skin_epidermal_mdc_cd1a_neg_cd1c_pos, dendritic_cell, skin_fetal_macrophage_dominant_first_trimester]
core_signature:
  rna:
    pos: [CD207, CD1A, MKI67]
    lo: [CD1A, ITGAX]
  protein:
    pos: [Langerin, Ki67, CD1a]
    lo: [CD11c]
---

# Skin Langerhans Cell LC1 — Highest Cell-Cycle Enrichment

> The **cell-cycle–enriched** Langerhans-cell state of human epidermis: `Langerin+ CD1a^lo CD11c^lo`, with the **highest cell-cycle gene enrichment** of the mononuclear-phagocyte compartment; the `Ki67+ Langerin+` pair is expanded in AD and psoriasis epidermis[r1].

## Contexts

### Homo sapiens · Skin (normal, adult — epidermis)
- **RNA** (`10x 3′ scRNA-seq` + `Smart-seq2` CD45+HLA-DR+ myeloid gate): +CD207 (Langerin)[r1], +CD1A (lo)[r1], +ITGAX (CD11c, lo)[r1], cell-cycle program (`MKI67` etc.) — **highest cell-cycle gene enrichment among the MP states**[r1]
- **Protein** (`flow / IF` context): **Langerin+ CD1a^lo CD11c^lo** is the reported surface phenotype of LC1 within the 14-state MP taxonomy[r1]
- **Spatial** (`whole-mount immunofluorescence`): +Ki67, +Langerin — double-positive cells are detectable in epidermis in situ[r1]
- **Niche**: LC1 sits in the **epidermal** compartment alongside the `HLA-DR+ CD1a− Langerin− CD11c+ CD1c+` population that the atlas assigns to [[skin_epidermal_mdc_cd1a_neg_cd1c_pos]][r1]

### Homo sapiens · Skin (atopic dermatitis and psoriasis — epidermis)
- **Protein / RNA** (`IF + scRNA-seq`): **Ki67+ Langerin+ cells are increased** in AD and psoriasis epidermis relative to healthy skin — i.e. local LC proliferation accompanies inflammatory epidermal hyperplasia[r1]

### Homo sapiens · Skin (first trimester, 7–10 PCW) — fetal counterpart
- **RNA** (`10x 3′ scRNA-seq`, fetal skin): **LCs are already present by 7 PCW** (with DC1 and DC2), before bone-marrow haematopoiesis[r1]
- **RNA**: fetal LCs are enriched for `C1QC`, `FCGR2A`, `CTSB` — and **correlate poorly with adult LCs**, a mismatch interpreted as a **yolk-sac / fetal-liver origin** rather than the adult bone-marrow-HSC origin[r1]

## Distinguishing

- **vs [[skin_epidermal_mdc_cd1a_neg_cd1c_pos]]**: that population is `CD1a− Langerin− CD11c+ CD1c+` and is predominantly **monocyte-derived DC**; LC1 is the mirror image (`Langerin+ CD1a^lo CD11c^lo`)[r1]. Langerin/CD207 is the clean discriminator.
- **vs other LC states in the same taxonomy (LC2–LC4, incl. the migratory LC4 state)**: LC1 is defined by **cell-cycle enrichment**, not by a distinct lineage; migratory LCs belong to the `CD83+ CCR7+ LAMP3+` migratory-DC program (see [[dendritic_cell]]). Do not treat LC1 as "the" LC[r1].
- **vs [[skin_fetal_macrophage_dominant_first_trimester]]**: fetal LCs are a separate, `CD207+` lineage; the fetal macrophage (`C1QC+ FCGR2A+ CTSB+`) shares the `C1QC/FCGR2A/CTSB` enrichment with fetal LCs — so that module **cannot** separate the two fetal populations[r1].
- **vs [[macrophage]] / adult macrophage states**: LCs are `CD1A+`/`CD207+` and `C1Q`-low, placing them with DCs rather than the 14-state macrophage axis[r1].

## Annotation Pitfalls

- **`CD1a`/`CD11c` are LOW, not absent**: LC1 is explicitly `CD1a^lo CD11c^lo`; requiring `CD1a-hi` will misassign LC1 to a conventional cDC2/moDC gate[r1].
- **Cell-cycle genes are not identity**: LC1's highest-in-compartment cell-cycle enrichment means `MKI67`-based doublet/cycling gates will preferentially capture it; conversely, proliferation must not be read as a distinct lineage[r1].
- **FOOTNOTE — surface markers cannot resolve MP/DC heterogeneity**: the authors state that FACS/surface phenotypes **inadequately resolve** this compartment; LC1's `CD1a^lo CD11c^lo` description is a transcriptional+protein summary, **not a validated sortable gate**[r1].
- **Cross-stage LC mismatch**: fetal LCs correlate poorly with adult LCs, so adult LC annotations (including LC1) must not be transferred onto the 7–10 PCW data without re-checking `C1QC/FCGR2A/CTSB`[r1].

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- **Companion context**: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]].
- **Method note**: myeloid resolution required **Smart-seq2** on a CD45+HLA-DR+ gate in addition to droplet 3′ scRNA-seq — see [[skin_facs_epidermis_dermis_contiguous_gate_sort]].
- **Sampling caveat**: interfollicular mammoplasty skin to top reticular dermis only; follicular-epidermis LC niches are not covered ([[skin_mammoplasty_top_reticular_dermis_sampling_caveat]]).