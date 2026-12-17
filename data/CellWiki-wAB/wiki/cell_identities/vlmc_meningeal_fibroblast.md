---
id: vlmc_meningeal_fibroblast
type: cell_identity
granularity: cell_type
title: VLMC-Like Mesothelial Fibroblast Family
aliases: [VLMC, VLMC1, VLMC2, ABC, Arachnoid barrier cell, ENMFB, Enteric mesothelial fibroblast, Vascular leptomeningeal cell]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast, pericyte, vascular_smooth_muscle_cell, ens_glia]
core_signature:
  rna:
    pos: [Col1a1, Col1a2, Lum, Dcn, Pdgfra]
    neg: [Pecam1, Acta2, Rgs5]
---

# VLMC-Like Mesothelial Fibroblast Family

> Organ-spanning protective-membrane fibroblast family of the nervous system (leptomeninges, arachnoid barrier, enteric mesothelium); canonical `Col1a1+ Col1a2+ Lum+ Dcn+ Pdgfra+`.

## Contexts

### Mus musculus · Nervous System (normal, P12–30)
- **RNA** (`10x Chromium scRNA`, brain-wide 19 regions): +Col1a1[r1], +Col1a2[r1], +Lum[r1], +Dcn[r1], +Pdgfra[r1], -Pecam1[r1], -Acta2[r1], -Rgs5[r1]
- **`VLMC1`**: +Il33[r1] — pro-inflammatory alarmin-expressing leptomeningeal fibroblast[r1]
- **`VLMC2`**: +Ptgds[r1] — leptomeningeal (pia/arachnoid) fibroblast subset[r1]
- **`ABC` — arachnoid barrier cell**: +Abcg2[r1], +Abcb1b[r1] (P-glycoprotein/Pgp), +Slc47a1[r1] (MATE1), **-Lum**[r1], lo:Pdgfra[r1] — CSF detoxification barrier; the transporter cassette defines the blood/CSF-barrier phenotype[r1]
- **`ENMFB` — enteric mesothelial fibroblast**: exclusively enteric; **neural-crest-derived** (labelled by `Wnt1-Cre;R26Tomato`)[r1]
- **Spatial**: leptomeningeal and enteric-mesothelial localisation consistent with a protective-membrane family spanning CNS and gut[r1]

## Distinguishing

- vs [[fibroblast]] (q.v. parent page): VLMC-like cells are the nervous-system-restricted mesothelial derivatives; the `ABC` subtype loses `Lum` and has very low `Pdgfra`, so canonical fibroblast gating would misassign it[r1].
- vs pericyte: `-Rgs5`, `-Pdgfrb`-high mural profile; VLMC are `Pdgfra+` matrix cells[r1].
- vs [[smooth_muscle_cell]]: `-Acta2`, `-Tagln`[r1].
- vs [[ens_glia]]: `ENMFB` is a fibroblast-lineage enteric cell (neural-crest-derived mesothelium) and `-Sox10`/`-Sox9`; enteric glia are `Sox10+`/`Sox9+`[r1].

## Annotation Pitfalls

- **`Abcg2`/`Abcb1b`/`Slc47a1` transporter program is the `ABC` identity, not contamination**: these are barrier efflux transporters (BCRP, Pgp, MATE1); high transporter expression in a `Lum`-negative, `Pdgfra`-low cluster is a true arachnoid barrier cell, not an endothelial doublet[r1].
- **`Lum`-negative fibroblasts exist**: `ABC` breaks the "all fibroblasts are `Lum+`" rule[r1].
- **`ENMFB` is not brain VLMC**: an enteric `Col1a1+` population with neural-crest label must not be merged into brain leptomeningeal VLMC; origin differs (neural crest vs mesoderm-derived meninges within the neural-crest-labelled enteric wall)[r1].
- **`Il33`/`Ptgds` split is subtype, not state**: `VLMC1` vs `VLMC2` is a stable identity split, not an activation gradient[r1].

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000057` (fibroblast); `parent: fibroblast`.
- **Family membership (Zeisel 2018)**: `VLMC1`, `VLMC2`, `ABC`, `ENMFB` — treated as one "VLMC-like" family of organ-spanning protective membranes[r1].
- **Cross-reference**: this family is the source of the "vascular leptomeningeal cell" terminology now standard in mouse brain atlases; the `Il33`/`Ptgds` names should be preserved in `aliases` for cross-study mapping[r1].