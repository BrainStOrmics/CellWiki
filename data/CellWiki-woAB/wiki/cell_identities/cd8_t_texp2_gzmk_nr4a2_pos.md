---
id: cd8_t_texp2_gzmk_nr4a2_pos
type: cell_identity
granularity: cell_state
title: "Texp2: GZMK+ NR4A2+ Intermediate Precursor Exhausted CD8+ T Cell"
aliases: [Texp2, Tex Texp2, GZMK+ NR4A2+ Texp, intermediate Tex, transitory Tex]
cl_id: null
parent: cd8_t_precursor_exhausted_texp
confused_with: [cd8_t_texp1_gzmk_nr4a2_neg, cd8_t_exhausted_layn, cd8_t_tex_proliferative]
core_signature:
  rna:
    pos: [GZMK, NR4A2, PDCD1, CXCL13]
    lo: [LAYN, ENTPD1, HAVCR2]
    neg: [MKI67]
---

# Texp2: GZMK+ NR4A2+ Intermediate Precursor Exhausted CD8+ T Cell

> Intermediate/transitory state of the tumor-reactive CD8+ exhaustion axis: retains the `GZMK`-high precursor program **with** `NR4A2`-positive TCR/activation signalling, but sits *between* the circulating-like [[cd8_t_texp1_gzmk_nr4a2_neg]] and the terminally exhausted [[cd8_t_exhausted_layn]] on both the residency gradient and the exhaustion-score gradient.

## Contexts

### Homo sapiens · Lung (NSCLC / anti-PD-1 + chemotherapy)
- **RNA** (`10x 5' scRNA-seq + paired scTCR-seq`, 47 biopsies / 36 patients): +GZMK[r1], +NR4A2[r1], +PDCD1[r1], lo:LAYN[r1], lo:ENTPD1[r1], lo:HAVCR2[r1], -MKI67[r1]
- **How the state is defined**: not by a cluster boundary — cells were **pre-selected by TCR** (terminal Tex plus non-exhausted CD8+ cells sharing a TCR with terminal Tex; 20 tumors with Tex >100 cells) and then decomposed into four transcriptionally distinct states: `Texp1`, `Texp2`, terminal Tex, proliferative Tex[r1]
- **Position on the trajectory** (`RNA velocity` on diffusion maps + GSEA): the **middle node** of the one-directional `Texp1 → Texp2 → terminal Tex` chain; no trajectory evidence for terminal Tex reprogramming back to a Texp state[r1]
- **Tissue-residency gradient**: `Texp1 < Texp2 < terminal Tex` — i.e. intermediate residency signature, below terminal Tex but above the circulating-like Texp1 (see [[tissue_residency_vs_circulating_cd8_gradient]])[r1]
- **Coinhibitory molecules**: kept **low** relative to terminal Tex (`lo:HAVCR2`, `lo:ENTPD1`) — the exhaustion score, not a single marker, separates the two[r1]
- **`CXCL13` behaviour**: Texp-pool `CXCL13` is **high only post-treatment** and low in treatment-naïve tumors; the induction requires the TME context (concurrent TCR + TGFβ signalling) rather than a lineage-specific program (see [[cxcl13_tme_context_dependent_induction]], [[texp_to_terminal_tex_blocked_transition_checkpoint]])[r1]
- **Cross-species similarity**: Texp2 is the query-side counterpart of the mouse `Tex_intermediate`/`Tex_prog2` middle state; the Texp1 pole is the closest match to mouse intermediate Tex (Beltra) and transitory Tex (Hudson)[r1]
- **External datasets** (treatment-naïve NSCLC / other cancers): `CXCL13` is restricted to terminal Tex and absent/low in the Texp pole, so a `CXCL13+` Texp2 call is a post-treatment, TME-resident observation[r1]

### Homo sapiens · Lung (NSCLC / P019 post-treatment blood)
- **RNA** (`scRNA + scTCR-seq`, 8,433 cells): the peripheral CD8+ cells that share a TCR with intratumoral Tex (14 cells, "peripheral Texp") do **not** express `CXCL13` (permutation test vs intratumoral Texp, n=1,000)[r1]
- **Interpretation**: the circulating counterpart carries the precursor program without the TME-induced `CXCL13`, supporting the "peripheral replenishment → intratumoral maturation" model rather than an intratumoral-only origin (see [[clonal_revival_peripheral_replenishment]])[r1]

## Distinguishing

- **vs [[cd8_t_texp1_gzmk_nr4a2_neg]]**: both are `GZMK+` with low coinhibitory molecules, but Texp1 is `NR4A2-` and the most "circulating-like"/least tissue-resident, whereas Texp2 is `NR4A2+` with an intermediate residency signature[r1]. `NR4A2` (plus the residency-vs-circulating score) is the discriminating axis, not `GZMK`[r1].
- **vs [[cd8_t_exhausted_layn]]**: terminal Tex is `PDCD1/CTLA4/HAVCR2`-high with `+ENTPD1/+ITGAE` and the highest exhaustion score; Texp2 retains `lo:HAVCR2/lo:ENTPD1` and residual `GZMK`[r1].
- **vs [[cd8_t_tex_proliferative]]**: proliferative Tex is defined by the cell-cycle program (`+MKI67`); this page explicitly excludes cycling cells[r1].
- **vs conventional [[cd8_t_cell]] effector/memory**: Texp2 cells were only assigned after TCR matching to terminal Tex, so TCR sharing — not marker overlap — is the operational definition of membership in this axis[r1].

## Annotation Pitfalls

- **The three-state Texp decomposition is TCR-defined, not marker-defined**: applying `GZMK`/`NR4A2` gating to a naive re-clustering without TCR-based pre-selection will pull in unrelated `GZMK+` effectors and inflate apparent Texp2 abundance[r1].
- **`NR4A2` is a signalling indicator, not an exhaustion marker**: it reports recent TCR/activation signalling; a `NR4A2+` cell is not thereby more exhausted than a `NR4A2-` one, which is why the trajectory uses a continuous score plus RNA velocity[r1].
- **`CXCL13` dropout**: `CXCL13` is strongly dropout-prone in droplet scRNA-seq; the authors addressed this with MetaCell aggregation and a permutation test, so a `CXCL13-` Texp2 call cannot be used to exclude TME exposure[r1].
- **Texp is only a proxy for tumor reactivity**: no direct in vitro specificity assay was performed; "tumor-reactive" here is inferred from TCR sharing with terminal Tex[r1].
- **Small non-responder stratum (5 biopsies)**: comparative statements about response groups are under-powered[r1].
- **Primary tumor and lymph-node metastases pooled**: 13/14 post-treatment biopsies derive from primary lung (n=7) or lymph-node metastases (n=6), and Tex subsets were captured equivalently at both sites, so site is not a usable covariate for this state[r1].
- **`NR4A2` positivity is a continuous property**: the Texp1/Texp2 split is a threshold on a graded axis; report the threshold alongside the label[r1].

## References

- [r1] Liu, B., et al. (2021). Temporal single-cell tracing reveals clonal revival and expansion of precursor exhausted T cells during anti-PD-1 therapy in lung cancer. Nature Cancer. 10.1038/s43018-021-00292-8 | year: 2021 | if: 23.5 | weight: 21

## Notes

- Child state of [[cd8_t_precursor_exhausted_texp]]; sibling of [[cd8_t_texp1_gzmk_nr4a2_neg]]; the downstream node is [[cd8_t_exhausted_layn]].
- Cohort frame and timepoint strata: [[nsclc_anti_pd1_temporal_tracing_liu2021]].
- Analytical machinery: [[tcr_clonotype_tracing_shared_clonotypes]] (TCR-based selection of the Tex axis) and [[metacell_in_silico_facs]] (`CXCL13` × exhaustion-score metacell gating).
- The claim that anti-PD-1 *blocks* the Texp → terminal Tex transition while permitting `CXCL13` expression is the model-level reading of this state's post-treatment accumulation ([[texp_to_terminal_tex_blocked_transition_checkpoint]]).