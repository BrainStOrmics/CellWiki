---
id: gata_combinatorial_code_cardiac_chambers
type: feature
feature_kind: program
title: GATA Combinatorial Motif Code in Cardiac Cell Types (GATA2 / GATA4 / GATA6 paralog usage)
aliases: [GATA code, GATA4/GATA6 combinatorics, GATA paralog usage, GATA2-GATA4-GATA6 code]
modalities: [chromatin]
key_cells: [endothelial_cell, fibroblast, cardiomyocyte, cardiac_endocardial_cell_nrg3_npr3]
---

# GATA Combinatorial Motif Code in Cardiac Cell Types

> A **paralog-usage code** rather than a binary on/off switch: the three cardiac GATA factors are used in different *combinations* by different cardiac cell types, even though the per-type gene expression programs are distinct[r1].

## Composition / Mapping

| Cell type | GATA motif usage |
|---|---|
| Endothelial cell | **GATA2** only[r1] |
| Cardiac fibroblast | **GATA6** only[r1] |
| Cardiomyocyte | **GATA4 + GATA6**[r1] |
| Endocardial cell | **GATA2 + GATA4 + GATA6** (all three)[r1] |

- Derived from **chromVAR** motif activity over **870 motifs**, with **Bonferroni P < 1e-11** as the significance floor for the 231 cell-type-dependent signatures; HOMER used for de novo confirmation[r1].
- The code is **relational**: no single GATA paralog marks a cell type; only the *subset* does. GATA2 and GATA6 each appear in ≥2 cell types, GATA4 in ≥2[r1].

## Cross-modal Behavior

- **Motif enrichment is much more similar across cell types than gene expression is**: the paper's point is precisely that motif-level similarity coexists with very distinct expression programs, so motif enrichment cannot be used as a cell-type classifier on its own[r1].
- **Chromatin-only feature**: the code lives in accessibility/motif space. A cell type can carry `GATA4+GATA6` motif signature without the two genes being equally expressed; motif activity is not protein abundance.
- **Combinatorial reading requires joint testing**: any claim of "GATA2+GATA4+GATA6" must come from a joint per-cell motif score, since marginal enrichments for each paralog individually are shared.
- **Functional correlate for the endocardial triple**: only the endocardium uses all three — the same cell type that snATAC cannot resolve from vascular endothelium (see [[cardiac_endocardial_cell_nrg3_npr3]])[r1].

## Specificity & Pitfalls

- **GATA motifs are not paralog-specific in the strict sense**: the GATA consensus (WGATAR) is highly similar across paralogs, so chromVAR/HOMER "GATA4 vs GATA6 vs GATA2" calls rest on subtle PWM differences and co-binding context — treat paralog attribution as **inferred**, not base-resolved[r1].
- **Uncorrected figure P-values**: the paper explicitly notes that motif P-values shown in figures are **not corrected for multiple testing** (hypergeometric); only the 231 signature list carries the Bonferroni threshold[r1].
- **Not a lineage hierarchy**: the code does not order the cell types. Fibroblast `GATA6`-only and cardiomyocyte `GATA4+GATA6` are not "more differentiated" versions of one another; the code is a per-type regulatory state, not a trajectory.
- **Do not read the code as a marker panel**: `GATA6` motif activity in a fibroblast is not the same statement as `GATA6` mRNA in a fibroblast — for gating use the expression markers in the corresponding `cell_identity` pages.
- **Cross-tissue transfer is untested here**: the four combinations were defined within a healthy adult heart atlas; whether the same combinatorics hold in fetal heart, DCM, or noncardiac tissues is not established[r1].

## References

- [r1] Hocker, J. D., Mok, T., Sridhar, A., Moreno, A., Yu, C., Chung, B., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- Part of the motif dictionary framework in [[cardiac_cell_type_tf_motif_dictionary_231]].
- Companion context: [[human_heart_sci_atac_snrna_hocker2021]].
- **Transferable analytic idea**: when a TF family is expanded into paralogs with overlapping PWMs, "which paralog combination" can carry more cell-type information than "is the motif enriched" — the same logic applies to other paralogous cardiac/TF families whose members show near-identical motifs.