---
id: cd4_t_th1_cxcl13
type: cell_identity
granularity: cell_state
title: CXCL13+ Th1-Like CD4+ T Cell
aliases: [Th1-like CXCL13+ CD4, CXCL13+ Th1 CD4 T cell, Th1-like CD4, CD4-CXCL13]
cl_id: CL:0000545
parent: cd4_t_cell
confused_with: [cd4_tfh_il6st, cd4_treg, cd4_treg_tnfrsf9, cd8_t_exhausted_layn]
core_signature:
  rna:
    pos: [CXCL13, IFNG, TBX21]
    neg: [FOXP3, CD8A]
---

# CXCL13+ Th1-Like CD4+ T Cell

> `FOXP3`-negative, IFN-γ/Th1-programmed CD4+ T cell that produces `CXCL13`; in NSCLC it **expands after anti-PD-1 + chemotherapy in responsive tumors** and carries the most strongly expanded CD4 clonotypes, and it is proposed to support antitumor immunity and tumor rejection.

## Contexts

### Homo sapiens · Lung (NSCLC / anti-PD-1 + chemotherapy)
- **RNA** (`10x 5' scRNA-seq + paired scTCR-seq`, 47 biopsies / 36 patients): +CXCL13[r1], +IFNG[r1], +TBX21[r1], -FOXP3[r1], -CD8A[r1]
- **Cluster placement**: one of nine CD4+ clusters in the cohort; defined as a Th1-like, `CXCL13`-expressing conventional (non-Treg) CD4+ population[r1]
- **Response association — expansion**: the population **increases post-treatment in responsive tumors**; conversely, contraction of the CD4+/Th1 compartment tracks with tumor rejection[r1]
- **Clonal expansion**: carries **markedly more expanded clonotypes (clone size >2) in responsive versus nonresponsive** tumors — the sharpest CD4-side clonal difference reported[r1]
- **External validation**: the same population is **enriched in post-treatment responsive basal cell carcinoma (BCC) data**, supporting a cross-tumor-type association with response[r1]
- **Functional proposal**: IFN-γ/Th1 program plus `CXCL13` production → proposed to support antitumor immunity and tumor rejection; `CXCL13` from this population (with Tex/Texp-derived `CXCL13`) is further proposed to recruit immune cells and drive **tertiary lymphoid structure** formation[r1]

### Homo sapiens · Lung (NSCLC / anti-PD-1 nonresponse)
- **RNA**: comparatively **less expanded clonotypically** than in responsive tumors; the CD4+ compartment in nonresponsive post-treatment tumors instead shifts toward `FOXP3+` Tregs, including the activated [[cd4_treg_tnfrsf9]] state[r1]

## Distinguishing

- **vs [[cd4_treg]] / [[cd4_treg_tnfrsf9]]**: this state is `-FOXP3` and `lo:IL2RA`-type conventional CD4; Tregs are `+FOXP3/+IL2RA/+CTLA4` and dominate the *nonresponsive* direction, the opposite response polarity[r1].
- **vs [[cd4_tfh_il6st]]**: both can express `CXCL13`; Tfh identity requires the follicular program (`+IL6ST`, `+BCL6`, `+CXCR5`) and TLS localization, whereas this state is defined by the **IFN-γ/Th1** program with `-FOXP3` and no reported follicular program[r1].
- **vs [[cd8_t_exhausted_layn]] and the Texp axis**: `CXCL13` is shared across the CD8 tumor-reactive axis and this CD4 state, so `CXCL13` alone cannot separate them — use `+CD4/-CD8A/-CD8B` versus `+CD8A/+CD8B`[r1].
- **vs [[cd4_t_cell]] naive/central memory**: naive/Tcm CD4 cells lack `+CXCL13/+IFNG/+TBX21` and are not clonally expanded in the tumor[r1].

## Annotation Pitfalls

- **`CXCL13` alone is not the identity**: `CXCL13` is also the canonical marker of terminal [[cd8_t_exhausted_layn]] and of the Texp pole; in droplet scRNA-seq `CXCL13` is highly dropout-prone, so CD4-side calls must be gated with `+CD4/-CD8A/-CD8B` plus the Th1 program (authors mitigated dropout with MetaCell aggregation and permutation testing, see [[metacell_in_silico_facs]])[r1].
- **"Th1-like" is a program, not a lineage**: the Th1 designation rests on the IFN-γ/Th1 transcriptional program; no lineage-tracing or cytokine protein readout is provided[r1].
- **No dedicated protein/in situ panel for this state**: the multicolor IHC validation targeted `CD8A/CXCL13/TIM3` and therefore resolves CD8-side states only; the CD4 `CXCL13+` Th1-like call remains transcript-level (see [[cxcl13_tim3_ihc_texp_terminal_tex_readout]])[r1].
- **CD4 dropout in 10x 5′ data**: `CD4` transcript dropout can misassign CD4 cells; gate negatively on `-CD8A/-CD8B` plus `+CD3D/+CD3E` before claiming a CD4 identity.
- **Small non-responder stratum (5 post-treatment biopsies)**: the responsive-vs-nonresponsive clonal-size difference is under-powered on the nonresponsive side[r1].
- **Concomitant chemotherapy**: all patients received anti-PD-1 **plus chemotherapy**, so expansion of this population cannot be attributed to PD-1 blockade alone[r1].
- **Clonal expansion is a proxy, not a specificity assay**: tumor reactivity is inferred, with no direct in vitro antigen-specificity validation[r1].

## References

- [r1] Liu, B., et al. (2021). Temporal single-cell tracing reveals clonal revival and expansion of precursor exhausted T cells during anti-PD-1 therapy in lung cancer. Nature Cancer. 10.1038/s43018-021-00292-8 | year: 2021 | if: 23.5 | weight: 21

## Notes

- Child state of [[cd4_t_cell]]; response polarity is **opposite** to [[cd4_treg_tnfrsf9]] (which is enriched pretreatment and in nonresponse).
- CD4-side counterpart of the CD8 [[cd8_t_precursor_exhausted_texp]] expansion; `CXCL13` production is shared across both arms.
- Cohort frame: [[nsclc_anti_pd1_temporal_tracing_liu2021]]; clonotype tracing methodology: [[tcr_clonotype_tracing_shared_clonotypes]].