---
id: skin_epidermal_mdc_cd1a_neg_cd1c_pos
type: cell_identity
granularity: cell_type
title: Epidermal HLA-DR+ CD1a− Langerin− CD11c+ CD1c+ Monocyte-Derived DC (moDC)
aliases: [Epidermal moDC, Epidermal CD1a- Langerin- DC, HLA-DR+CD1a-CD11c+CD1c+ epidermal DC, Skin moDC, Epidermal HLA-DR+ myeloid cell]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [skin_langerhans_cell_lc1_proliferative, dendritic_cell, macrophage]
core_signature:
  rna:
    pos: [HLA-DRA, HLA-DPA1, ITGAX, CD1C, ITGAM]
    neg: [CD1A, CD207]
  protein:
    pos: [HLA-DR, CD11c, CD1c]
    neg: [CD1a, Langerin]
---

# Epidermal HLA-DR+ CD1a− Langerin− CD11c+ CD1c+ Monocyte-Derived DC

> The **monocyte-derived dendritic cell** population of human epidermis, defined by the surface phenotype `HLA-DR+ CD1a− Langerin− CD11c+ CD1c+`; functionally **T-cell stimulatory** and reported as **HIV-transmitting**[r1].

## Contexts

### Homo sapiens · Skin (normal, adult — epidermis)
- **Protein** (`flow / IF` surface panel): +HLA-DR[r1], +CD11c (ITGAX)[r1], +CD1c[r1], -CD1a[r1], -Langerin (CD207)[r1]
- **RNA** (`10x 3′ scRNA-seq` + `Smart-seq2` CD45+HLA-DR+ myeloid gate): **+HLA-DRA/+HLA-DPA1** (MHC-II), +ITGAX, +CD1C, +ITGAM; **-CD1A**, **-CD207**[r1]
- **Lineage assignment**: within the 14-state mononuclear-phagocyte taxonomy of the skin atlas, **epidermal `HLA-DR+ CD1a− Langerin− CD11c+ CD1c+` cells are predominantly monocyte-derived DCs (moDCs)** rather than cDC2 or Langerhans cells[r1]
- **Function**: **T-cell stimulatory**; the population is also reported as **HIV-transmitting** (i.e. capable of presenting/transmitting virus to T cells)[r1]
- **Position**: **epidermal**, i.e. intermingled with [[skin_langerhans_cell_lc1_proliferative]] (the `Langerin+ CD1a^lo CD11c^lo` counterpart) and with the `CD1c+` dermal cDC2 pool[r1]

### Homo sapiens · Skin (inflammatory — atopic dermatitis, psoriasis)
- **RNA / Protein** (`scRNA-seq` + `IF` context): this is the epidermal myeloid gate that must be **excluded** when scoring `Langerin+` LC expansions in AD/psoriasis epidermis — the `Ki67+ Langerin+` expansion belongs to LC1, not to this population[r1]
- **Migratory counterpart**: activated myeloid DCs enter the `CD83+ CCR7+ LAMP3+` migratory program (moDC3 / LC4 / Mig. DC in this atlas; see [[dendritic_cell]]); that state **loses subset-identity genes**, so a migratory cell can be `LAMP3+ CCR7+` while `CD1c`-low[r1]

## Distinguishing

- **vs [[skin_langerhans_cell_lc1_proliferative]]**: **Langerin (CD207)** is the clean discriminator — LC1 is `Langerin+ CD1a^lo CD11c^lo`, this population is `Langerin− CD1a− CD11c+ CD1c+`[r1]. Note both are `HLA-DR+` and both sit in epidermis.
- **vs cDC2 (`CD1C+ FCER1A+` blood/dermal DC)**: the atlas assigns **epidermal** `CD1a− Langerin− CD11c+ CD1c+` cells predominantly to **moDC**, i.e. a `CD1c+` phenotype does **not** imply bona fide cDC2 in epidermis[r1].
- **vs [[macrophage]] / [[skin_macrophage_f13a1_nr4a1_mac2_lesional]]**: macrophages are `CD68+ C1Q+` and lack `CD1C`/`HLA-DR^hi` antigen-presenting phenotype; moDC sits on the DC side of the taxonomy[r1].
- **vs [[dendritic_cell]] migratory (`LAMP3+`) states**: mature/migratory DCs downregulate `CD1C` and upregulate `CCR7/LAMP3/CD83`; use the migratory program, not `CD1c`, once maturation is underway[r1].

## Annotation Pitfalls

- **"`CD1c+` = cDC2" is wrong in epidermis**: this is the atlas's explicit correction — epidermal `HLA-DR+ CD1a− Langerin− CD11c+ CD1c+` cells are **predominantly moDC**[r1].
- **Negative CD1a/Langerin must be assessed jointly**: `CD1a` alone can drop out in droplet data; `-CD1a` **and** `-CD207` protein-level negatives are what define the gate[r1].
- **Surface-marker limits**: the authors state that FACS/surface markers **inadequately resolve** mononuclear-phagocyte heterogeneity, so `CD11c+ CD1c+` should be treated as a coarse gate, not a definitive subset assignment[r1].
- **HIV-transmission wording**: this is a functional annotation carried in the atlas; it should be cited as reported rather than extended to all epidermal myeloid cells[r1].

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- **Companion context**: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]].
- **Method note**: the `CD45+ HLA-DR+` myeloid sort gate used for Smart-seq2 is described in [[skin_facs_epidermis_dermis_contiguous_gate_sort]].
- **Sampling caveat**: interfollicular mammoplasty skin to top reticular dermis only ([[skin_mammoplasty_top_reticular_dermis_sampling_caveat]]); epidermal appendage-associated DC niches are not sampled.