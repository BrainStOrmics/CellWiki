# CellWiki Page Contract (v3)

> This file is the workspace's single page contract and template specification (user-owned, agent read-only).
> `lint` parses only the `yaml cellwiki-schema` block below and enforces minimal L0 gates on frontmatter, path/ID consistency, and `[rN]` citation integrity.
> Body templates are WYSIWYG examples (**no hidden HTML/XML directive comments**): custom sections (e.g. `## Annotation Pitfalls`) and soft `[[wikilink]]` references (unresolved targets emit L1 warnings only) are allowed.
>
> To enable this contract in a new KB directory, copy this file to its root as `schema.md` (or run `cellwiki kb seed`). If missing or invalid, the gate blocks new page publication while read-only queries keep working.

```yaml cellwiki-schema
schema_version: 3
pages:
  cell_identity:
    path: wiki/cell_identities/{id}.md
    identity: id
    recommended_sections: [Contexts, Distinguishing, References, Notes]
    frontmatter:
      required:
        id:
          type: string
          pattern: '^[a-z0-9_]+$'
        type:
          type: string
          const: cell_identity
        granularity:
          type: string
          enum: [lineage, cell_type, cell_state]
        title:
          type: string
      optional:
        aliases:
          type: list
        cl_id:
          type: string
          nullable: true
        parent:
          type: string
          nullable: true
        confused_with:
          type: list
        core_signature:
          type: mapping

  context:
    path: wiki/contexts/{id}.md
    identity: id
    recommended_sections: [Spatial Compartments, Cell Roster, Annotation Pitfalls, References, Notes]
    frontmatter:
      required:
        id:
          type: string
          pattern: '^[a-z0-9_]+$'
        type:
          type: string
          const: context
        title:
          type: string
        species:
          type: string
        tissue:
          type: string
      optional:
        uberon_id:
          type: string
          nullable: true
        aliases:
          type: list
        conditions:
          type: list

  feature:
    path: wiki/features/{id}.md
    identity: id
    recommended_sections: [Composition / Mapping, Cross-modal Behavior, Specificity & Pitfalls, References, Notes]
    frontmatter:
      required:
        id:
          type: string
          pattern: '^[a-z0-9_]+$'
        type:
          type: string
          const: feature
        feature_kind:
          type: string
          enum: [gene, protein, motif_region, program, spatial_niche]
        title:
          type: string
        modalities:
          type: list
          min_length: 1
      optional:
        aliases:
          type: list
        key_cells:
          type: list

  assay:
    path: wiki/assays/{id}.md
    identity: id
    recommended_sections: [Detection Biases, QC & Artifact Signals, Cross-modal Alignment, References, Notes]
    frontmatter:
      required:
        id:
          type: string
          pattern: '^[a-z0-9_]+$'
        type:
          type: string
          const: assay
        title:
          type: string
        modality:
          type: string
          enum: [rna, protein, chromatin, spatial, multiome, repertoire]
      optional:
        aliases:
          type: list
```

## Shared Rules (All Four Page Types)

1. **Single Source of Truth & Page Creation Rules**
   - `cell_identity`: Canonical source for cell identities, multi-omics signatures, and distinguishing logic. Lineages hold shared gates + subtype indices; specialized subtypes/states get separate pages. `id` must be a cross-paper biological slug (strip paper-specific cluster prefixes such as `s02_`/`m08_`/`t14_`; store original cluster labels in `aliases`).
   - `context`: Integrated at `{species}_{tissue}` granularity across physiological/disease/developmental states; record spatial compartments, prior `Cell Roster`, and population deltas only — **never copy single-cell marker tables**. Cell entities inside `## Cell Roster` and `## Spatial Compartments` use `[[cell_identity_id]]` links.
   - `feature`: **Create on demand only** for (a) multi-gene/multi-feature programs or spatial niches, or (b) molecules with cross-modal decoupling, isoform/antibody mapping, or frequent annotation pitfalls. Do not create pages for ordinary single-gene markers.
   - `assay`: Reusable platform handbooks capturing detection biases, QC artifacts, and cross-modal alignment rules (~10–15 pages per KB).
2. **`core_signature` Grounding & Ordering**: Include 3–8 core gates only — **subtype/state-specific markers first, broad lineage markers last**. Every entry must be supported by citations in `## Contexts` (ungrounded entries trigger L1 `ungrounded_core_signature` warnings).
3. **Inline Feature Micro-Syntax**:
   - Polarity prefixes: `+` (positive), `-` (negative exclusion), `hi:` (high), `lo:` (low).
   - Non-gene prefixes (plain genes/proteins take no prefix): `motif:`, `open:`, `prog:`, `niche:`, `near:` (e.g. `near:[[cell_id]]`), `tcr:` / `bcr:`.
   - Species casing: follow standard casing inside each `### Species · Tissue (Condition)` section (e.g. human `FOXP3`, mouse `Foxp3`). Substates use `Primary / Substate` (e.g. `PDAC / high-NI`).
   - Single-hop inheritance: derived contexts may use `*inherits <baseline>*` plus deltas (**strictly max 1 hop**).
4. **`## References` & Three-Source Weighting** (in-page IDs `r1, r2...` are **append-only**, never reordered; cite inline as `[r1]` or `[r1,r3]`):
   - **Journal articles (APA)**: `- [r1] Author, A., & Author, B. (YYYY). Full title. Journal, Vol(Issue), Pages. | year: YYYY | if: XX | weight: YY`
     Formula: `weight = max(alpha * if - beta * (current_year - year), 0)` (preprints / unindexed journals: `if: na | weight: 1`).
   - **Authoritative web URLs**: `- [r2] https://... | year: na | if: na | weight: 20`
   - **Local primary notes/files**: `- [r3] /abs/path/to/file.ext | year: na | if: na | weight: 40`

## Incremental Merge & Conflict Rules

1. **Deduplicate before creating**: Reuse existing `id` for biologically equivalent entities (record paper-specific labels in `aliases`).
2. **Append-only `[rN]`**: Never delete, modify, or renumber existing `[r1]..[rK]`; append new sources as `[r(K+1)]`.
3. **Strict context slot separation**: Slot 2 in `### Species · Tissue (Condition)` holds **anatomical tissue/organ only**; put disease/substate inside parentheses using `Primary / Substate`.
4. **Closed `parent` lineage**: `cell_identity.parent` must reference another `cell_identity` or `null`, never a `context`.
5. **Non-destructive conflict retention**: Keep **both** conflicting statements with their `[rN]` citations and log them in root `contradictions.md`.
6. **Page size & splitting**: Keep pages under ~220 lines where practical; split out `cell_state` subpages linked via `parent` when >4 major substates accumulate.

## Page Template Examples

```markdown cellwiki-template cell_identity
---
id: cd4_treg
type: cell_identity
granularity: cell_type
title: CD4+ Regulatory T Cell
aliases: [Treg, CD4+ Treg, Regulatory T cell]
cl_id: CL:0000815
parent: cd4_t_cell
confused_with: [cd4_tconv_activated, tr1_cell]
core_signature:
  rna:       { pos: [CD3D, CD3E, CD4, FOXP3, IL2RA, IKZF2], lo: [IL7R], neg: [CD8A, CD8B] }
  protein:   { pos: [CD45, CD3, CD4, CD25], lo: [CD127] }
  chromatin: { motifs: [FOXP3, RUNX1], open: [FOXP3_CNS2] }
---

# CD4+ Regulatory T Cell

> Immunosuppressive CD4+ T cell subset; core gate: `CD3+ CD4+ FOXP3+ IL2RA(CD25)hi IL7R(CD127)lo`.

## Contexts

### Homo sapiens · PBMC (normal)
- **RNA** (`scRNA`): +CD3D[r1], +CD3E[r1], +CD4[r1], +FOXP3[r1], +IL2RA[r1], +IKZF2[r1], +CTLA4[r2], lo:IL7R[r1], -CD8A[r2], -CD8B[r2]
- **Protein** (`CITE-seq`): +CD45[r2], +CD3[r2], +CD4[r2], hi:CD25[r2], lo:CD127[r2]
- **Chromatin** (`scATAC`): motif:FOXP3[r3], motif:RUNX1[r3], open:FOXP3_CNS2[r3]

### Homo sapiens · Lung (normal)
- **RNA** (`scRNA`): *inherits PBMC (normal)* + +CCR8[r4], +BATF[r4]
- **RNA** (`snRNA` diff): Nuclear FOXP3 drops out easily; prioritize +IKZF2[r4], +IL2RA[r4]
- **Spatial** (`Xenium/Visium`): niche:bronchus_associated_lymphoid_tissue[r4]

### Homo sapiens · Lung (LUAD)
- **RNA** (`scRNA`): *inherits Lung (normal)* + +TNFRSF9[r1], +LAYN[r1], hi:TIGIT[r1]

## Distinguishing

- **vs [[cd4_tconv_activated]]**: Activated human conventional CD4+ T cells can transiently upregulate `FOXP3`/`IL2RA`; prefer `scATAC` `open:FOXP3_CNS2`[r3] or sustained `lo:IL7R/CD127` + `+IKZF2`[r1].
- **vs [[tr1_cell]]**: Tr1 is `-FOXP3`, `+IL10`, `+LAG3`, `+ITGA2`[r1].

## References

- [r1] Zheng, L., Qin, S., Si, W., Wang, A., Xing, B., Gao, R., ... & Zhang, Z. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science, 374(6574), abe6474. | year: 2021 | if: 44.7 | weight: 40.7
- [r2] https://www.proteinatlas.org/ENSG00000049768-FOXP3 | year: na | if: na | weight: 20
- [r3] /path/to/notes/lung_treg_gating_2026.md | year: na | if: na | weight: 40
- [r4] Author, A. (2025). Example preprint title. bioRxiv. | year: 2025 | if: na | weight: 1

## Notes

- **Cross-modal decoupling**: `CD4` suffers high dropout in 10x 3' scRNA-seq, while surface protein signal is robust.
```

```markdown cellwiki-template context
---
id: human_lung
type: context
title: Human Lung
species: Homo sapiens
tissue: Lung
uberon_id: UBERON:0002048
aliases: [HLCA]
conditions: [normal, luad]
---

# Human Lung

> Multi-omics cell-identity prior roster for human lung in homeostasis and lung adenocarcinoma (LUAD).

## Spatial Compartments

- **Alveolar parenchyma**: [[at1_cell]], [[at2_cell]], [[alveolar_macrophage]] [r1]
- **BALT / Peribronchial niche**: [[cd4_treg]], [[b_cell]], [[plasma_cell]] [r1]

## Cell Roster

### normal
- **Epithelial**: [[at1_cell]] (fragile in scRNA), [[at2_cell]], [[basal_cell]], [[ionocyte]] (rare) [r1]
- **Immune**: [[alveolar_macrophage]], [[cd4_t_cell]], [[cd4_treg]], [[cd8_t_cell]], [[nk_cell]] [r1]

### LUAD
- **Expanded / Emergent**: [[spp1_macrophage]], [[cd8_exhausted_t]], [[cd4_treg]] (TNFRSF9+) [r1]
- **Depleted / Remodeled**: [[at1_cell]] reduced; [[alveolar_macrophage]] reprogrammed toward [[tumor_associated_macrophage]] [r1]

## Annotation Pitfalls

- **AT1 capture bias**: [[at1_cell]] is large and fragile, frequently depleted in enzymatic scRNA-seq but preserved in snRNA-seq (see [[snrna_seq]])[r1].

## References

- [r1] Sikkema, L., Ramírez-Suástegui, C., Strobl, D. C., Gillett, T. E., Zappia, L., Madissoon, E., ... & Theis, F. J. (2023). An integrated cell atlas of the lung in health and disease. Nature Medicine, 29(6), 1563-1577. | year: 2023 | if: 58.7 | weight: 56.7

## Notes

- Fetal lung not yet ingested.
```

```markdown cellwiki-template feature
---
id: cd45_isoforms
type: feature
feature_kind: protein
title: CD45 Isoforms (CD45RA / CD45RO)
aliases: [PTPRC, CD45, CD45RA, CD45RO]
modalities: [rna, protein]
key_cells: [cd4_naive_t, cd4_memory_t, cd8_temra]
---

# CD45 Isoforms (CD45RA / CD45RO)

> Core surface protein isoforms distinguishing naive from memory T cells; classic RNA–protein decoupling feature.

## Composition / Mapping

- Both `CD45RA` and `CD45RO` arise from alternative splicing of `PTPRC`[r1].

## Cross-modal Behavior

- **RNA (`10x 3' / 5' scRNA`)**: Standard short-read quantification measures total `PTPRC` only and cannot resolve isoforms[r1].
- **Protein (`CITE-seq / FACS`)**: Epitope antibodies reliably separate `CD45RA` from `CD45RO`[r1].

## Specificity & Pitfalls

- **TEMRA trap**: [[cd8_temra]] re-expresses `CD45RA+`; never label `CD45RA+` alone as naive T without checking `-CCR7`, `-SELL`, `+GZMB`[r1].

## References

- [r1] Hao, Y., Hao, S., Andersen-Nissen, E., Mauck, W. M., Zheng, S., Butler, A., ... & Satija, R. (2021). Integrated analysis of multimodal single-cell data. Cell, 184(13), 3573-3587. | year: 2021 | if: 45.5 | weight: 41.5

## Notes

- In pure 10x 3' scRNA-seq, substitute `CCR7/SELL/TCF7` vs `S100A4/ANXA1/IL7R`.
```

```markdown cellwiki-template assay
---
id: snrna_seq
type: assay
title: Single-nucleus RNA-seq (snRNA-seq)
modality: rna
aliases: [snRNA, Single-nucleus RNA sequencing]
---

# Single-nucleus RNA-seq (snRNA-seq)

> Profiles nuclear pre-mRNA and nuclear RNA; suited to frozen tissues and large/fragile cell types.

## Detection Biases

- **Nuclear enrichment**: Enriches long non-coding RNAs (`MALAT1`, `NEAT1`) and intronic genes; enable include-introns during alignment[r1].
- **Cytoplasmic depletion**: Mitochondrial, ribosomal, and short-lived cytoplasmic immune transcripts are lower than in scRNA-seq[r1].

## QC & Artifact Signals

- **Stricter mitochondrial cutoff**: Normal nuclei typically show very low mitochondrial fraction (<1%–5%)[r1].

## Cross-modal Alignment

- When transferring scRNA-seq markers to snRNA-seq, do not treat absent cytoplasmic markers as negative exclusions without checking the page's `snRNA diff` section[r1].

## References

- [r1] Slyper, M., Porter, C. B. M., Ashenberg, O., Waldman, J., Drokhlyansky, E., Wakiro, I., ... & Regev, A. (2020). A single-cell and single-nucleus RNA-Seq toolbox for fresh and frozen human tumors. Nature Medicine, 26(5), 792-802. | year: 2020 | if: 58.7 | weight: 53.7

## Notes

- Shares these bias patterns with the RNA modality of `10x Multiome`.
```
