---
id: nk_cell
type: cell_identity
granularity: cell_type
title: Natural Killer (NK) Cell
aliases: [NK cell, Natural killer lymphocyte]
cl_id: CL:0000623
parent: immune_cell
confused_with: [cd8_t_cell, t_cell]
core_signature:
  rna:
    pos: [GNLY, NKG7, KLRD1, KLRF1, NCR1, NCAM1]
    neg: [CD3D, CD3E, TRAC]
  protein:
    pos: [CD56, CD16]
    neg: [CD3]
  chromatin:
    motifs: [EOMES, TBX21]
---

# Natural Killer (NK) Cell

> Innate cytotoxic lymphoid cell (`CD3- CD56+`) mediating MHC-unrestricted killing via perforin/granzymes and Fc-receptor (`CD16`) ADCC.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +GNLY[r1], +NKG7[r1], +KLRD1[r1], +KLRF1[r1], +NCR1[r1], +NCAM1[r1], +FCGR3A[r1], -CD3D[r1], -CD3E[r1], -TRAC[r1]
- **Protein** (`CITE-seq/mIHC`): +CD56[r2], +CD16[r2], -CD3[r2]
- **Chromatin** (`scATAC`): motif:EOMES[r1], motif:TBX21[r1]

## Distinguishing

- vs cytotoxic [[cd8_t_cell]]: strictly `-CD3D/-CD3E/-TRAC` (protein `-CD3`) while expressing `+KLRF1/+NCR1/+NCAM1(CD56)/+FCGR3A(CD16)`[r1,r2].
- Major subsets: `CD56bright CD16-` cytokine-producing vs `CD56dim CD16+` (`FCGR3A+ FGFBP2+`) cytotoxic NK[r2].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000623`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: nk_cell`.
