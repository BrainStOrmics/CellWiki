---
id: clonal_revival_peripheral_replenishment
type: feature
feature_kind: program
title: Clonal Revival (Peripheral Replenishment of New and Pre-Existing Tex Clonotypes)
aliases:
- clonal revival
- peripheral replenishment of Tex
- clonal replacement extension
- re-emerged clonotypes
modalities:
- repertoire
- rna
key_cells:
- cd8_t_precursor_exhausted_texp
- cd8_t_exhausted_layn
- cd4_t_cxcl13_th1_tfh_mixed
---

# Clonal Revival (Peripheral Replenishment of New and Pre-Existing Tex Clonotypes)

> **"Clonal revival"** = the post-anti-PD-1 repopulation of the intratumoral Tex pool from the **periphery**, involving **both new clonotypes and pre-existing tumor clonotypes that re-emerge**. Proposed by Liu 2021 as an extension of "clonal replacement": the peripheral blood acts as the proximate source of the renewed tumor-reactive pool, not local expansion alone.

## Composition / Mapping

- **Three tested candidate modes** for the Texp origin after anti-PD-1[r1]:
  1. **Reprogramming of terminal Tex back to Texp** — **rejected** (RNA velocity is one-directional; epigenetic stability argued from literature) — see [[texp_to_terminal_tex_blocked_transition_checkpoint]].
  2. **Local expansion of pre-existing Texp** — partially supported: **62.2%** of post-treatment Tex carry clonotypes already present in the *pretreatment* tumor of the same patient.
  3. **Peripheral replenishment (clonal revival)** — supported: the blood-overlap evidence below.
- **Clonotype classes defined** (within patient, paired α/β TCR)[r1]:
  - **re-emerged** (n=152): present in pretreatment tumor, absent/undetected at the post timepoint in some comparisons and re-appearing post-treatment
  - **pretreatment-specific** (n=98)
  - **post-specific / "new"** (n=159)
- **Definition of the peripheral signal**: `bulk TCR-seq` on matched pre/post blood in patients **P010, P013, P019, P030**, plus `scRNA + scTCR-seq` on **post-treatment P019 blood** (8,433 cells)[r1].
- **Mechanism proposed**: peripheral activation/expansion of tumor-reactive clones that then traffic **into** the tumor — the direction of trafficking is **inferred, not directly observed**[r1].
- **Contrast with "clonal replacement"**: replacement implies old clones out, new clones in; revival includes **replenishment of pre-existing (re-emerged) clones** as well as new ones[r1].

## Cross-modal Behavior

- **Bulk TCR-seq (blood ↔ tumor clone size)**: clone size **correlates between blood and tumor**, establishing the peripheral pool as a size-scaled mirror of the intratumoral repertoire[r1].
- **Origin of new clonotypes**: **87%** of new tumor Tex clonotypes appear **only in post-treatment blood** — i.e. detectable only after therapy began[r1].
- **Origin of re-emerged clonotypes**: **63%** of re-emerged clonotypes likewise appear **only in post-treatment blood** — often already **large** in the pretreatment tumor, arguing for peripheral re-activation of previously exhausted/receding clones[r1].
- **Clone size ranking**: re-emerged clones (**n=152**) are **significantly larger** than pretreatment-specific (**n=98**) or post-specific (**n=159**) clones[r1].
- **Single-cell phenotype (P019 post-treatment blood)**: **14 peripheral CD8⁺ T cells** share a TCR with intratumoral Tex — a "peripheral Texp" phenotype — but they **do not express `CXCL13`** (permutation test vs intratumoral Texp, n=1,000 permutations) → `CXCL13` needs the TME context, see [[cxcl13_tme_context_dependent_induction]][r1].
- **Baseline-dependence across cohorts** (NSCLC + BCC + SCC): the **frequency of re-emerged Tex clones increases monotonically with the pretreatment Tex clone number** — BCC (low baseline) is **clonal-replacement-dominant**, whereas NSCLC "hot tumors" already contain many pre-existing clones[r1].
- **Clonality-versus-compartment check**: Tex are more clonally expanded than Tex-irrelevant CD8⁺ (`STARTRAC`); Tex-irrelevant clusters are **not** consistently expanded post-treatment, supporting Tex as the PD-1-responsive compartment[r1].
- **CD4 parallel**: [[cd4_t_cxcl13_th1_tfh_mixed]] also carries markedly more expanded clonotypes (clone size >2) in responsive than nonresponsive tumors[r1].

## Specificity & Pitfalls

- **Not "clonal replacement"**: do not label reviving clones as fully new; a majority of the peripheral signal (63%) belongs to clones already present in the pretreatment tumor[r1].
- **Detection-floor caveat**: "appears only in post-treatment blood" is bounded by **bulk TCR-seq sensitivity and the single post-treatment timepoint**; a clone undetected pre-treatment cannot be called absent[r1].
- **n=1 patient for the peripheral-Texp phenotype**: the `CXCL13⁻` peripheral Texp evidence comes from **P019 blood only** (8,433 cells, 14 TCR-sharing cells); treat it as an existence proof, not a population estimate[r1].
- **Directionality is unproven**: no migration assay, no paired lymph-node samples; lymphoid organs are a suggested but **untested** additional source[r1].
- **Traceability limit**: scTCR-seq capture of circulating cells per patient is small, so clonotype-sharing estimates are systematically **underestimated**, not inflated, by this design — but any reported percentage is a floor, not a ceiling[r1].
- **Response-stratification confound**: responsive vs nonresponsive comparisons of clonotype classes are drawn from a small nonresponsive arm (5 post-treatment biopsies)[r1].
- **Permutation test needed for `CXCL13`**: comparing peripheral vs intratumoral Texp on `CXCL13` without dropout-aware testing is unreliable — the paper specifically used a permutation scheme (n=1,000)[r1].
- **Does not imply antigen specificity**: TCR sharing across blood and tumor is lineage evidence, not epitope evidence (see [[tcr_clonotype_tracing_shared_clonotypes]])[r1].

## Notes

- **Assay anchor**: [[tcr_clonotype_tracing_shared_clonotypes]]; **cohort**: [[nsclc_anti_pd1_temporal_tracing_liu2021]].
- Complementaries: [[texp_to_terminal_tex_blocked_transition_checkpoint]] (the block that leaves Texp in place) and [[cxcl13_tme_context_dependent_induction]] (why peripheral Texp are `CXCL13⁻`).
- **Two-step model** proposed by the authors: anti-PD-1 **blocks** `Texp → terminal Tex` in the tumor while Texp accumulate via **local expansion + peripheral replenishment**; `CXCL13⁺` Texp are then positioned to recruit immune cells and support tertiary lymphoid structure formation[r1].
- Comparable but distinct programmes in other cohorts: [[cd8_t_ttr_like_blood_associated]] (CRC, Chen 2024) and [[circulating_cd8_mhc2_predictive_signature]] — both are blood-arm readouts of a tumor-reactive-like compartment[r1].

## References

- [r1] Liu, B., et al. (2021). Temporal single-cell tracing reveals clonal revival and expansion of precursor exhausted T cells during anti-PD-1 therapy in lung cancer. Nature Cancer. 10.1038/s43018-021-00292-8 | year: 2021 | if: 23.5 | weight: 21
