---
id: cd8_t_precursor_exhausted_texp
type: cell_identity
granularity: cell_state
title: Precursor Exhausted CD8+ T Cell (Texp, GZMK+/NR4A2+)
aliases:
- Texp
- precursor exhausted CD8
- Ttr01
- GZMK+ NR4A2+ CD8 T cell
- stem-like exhausted CD8
- Tex_prog
- Texp1
- Texp2
cl_id: CL:0002056
parent: cd8_t_cell
confused_with:
- cd8_t_exhausted_layn
- cd8_t_ttr_like_blood_associated
- cd8_t_tex_proliferative
- cd4_t_cxcl13_th1_tfh_mixed
core_signature:
  rna:
    pos:
    - GZMK
    - NR4A2
    - PDCD1
    - CXCL13
    - TCF7
    lo:
    - LAYN
    - ENTPD1
    - HAVCR2
    neg:
    - MKI67
---

# Precursor Exhausted CD8+ T Cell (Texp, GZMK+/NR4A2+)

> Precursor (stem-like) pole of the tumor-reactive-like CD8+ axis: `GZMK+ NR4A2+` with **minimal exhaustion** and the highest Texp score; the pool that is *reinforced* after PD-1 blockade in complete responders.

## Contexts

### Homo sapiens · Colorectum (CRC / neoadjuvant anti-PD-1)
- **RNA** (`10x 3' scRNA + scTCR-seq`): +GZMK[r1], +NR4A2[r1], +PDCD1[r1], +CXCL13[r1], +TCF7[r1], lo:LAYN[r1], lo:ENTPD1[r1], lo:HAVCR2[r1]
- **Substate label**: `Ttr01` within the [[cd8_t_ttr_like_tumor_reactive]] compartment; minimal exhaustion, highest established Texp score among Ttr01–Ttr06[r1]
- **Response-linked dynamics**:
  - **CR** — `Texp` is **reinforced post-treatment** while terminal [[cd8_t_exhausted_layn]] (Text) and proliferating Text are depleted → restored precursor reservoir[r1]
  - **PR** — `Texp` accumulates *alongside* `Text` (no clean separation of the two poles)[r1]
  - **SD** — Ttr-like compartment deficient, so `Texp` is scarce throughout[r1]
- **Clonal behaviour**: in CR, diminished clones dominate; expansion of newly emerged clones dominates in PR[r1]
- **NSCLC validation** (`scRNA` re-analysis): the proportion of `GZMK+ NR4A2+` cells tracks the same Texp→Text axis[r1]

### Homo sapiens · Lung (NSCLC / anti-PD-1 + chemotherapy, paired pre/post biopsy)
- **RNA** (`10x 5' scRNA + paired scTCR-seq`, 47 biopsies / 36 patients, 135,391 T cells, 43,713 clonotypes): Texp is one of **four transcriptionally distinct Tex-lineage states** (Texp1, Texp2, terminal Tex, proliferative Tex) resolved by TCR-based selection — terminal Tex plus non-exhausted CD8+ cells **sharing a TCR with terminal Tex** (20 tumors with >100 Tex cells)[r2]
- **Two Texp substates** (this page is the umbrella; see the child pages for the split):
  - **[[cd8_t_texp1_gzmk_nr4a2_neg]]** — `GZMK+ NR4A2-`, the most "circulating-like", least tissue-resident state[r2]
  - **[[cd8_t_texp2_gzmk_nr4a2_pos]]** — `GZMK+ NR4A2+`, intermediate/transitory Tex signature, intermediate tissue residency[r2]
- **Shared Texp features**: **low coinhibitory molecules** (low `PDCD1`-only gating; contrast the `PDCD1/CTLA4/HAVCR2`-high terminal state), retained `GZMK`[r2]
- **Tissue-residency gradient**: circulating-vs-residency signature increases monotonically `Texp1` < `Texp2` < terminal [[cd8_t_exhausted_layn]]; the residency-high pole is the terminal state, Texp sits at the circulating-leaning end[r2]
- **CXCL13 is TME- and treatment-dependent**: Texp `CXCL13` is **low in treatment-naive disease but high post-treatment** (33 pretreatment vs 9 post-treatment responsive vs 5 post-treatment nonresponsive biopsies); in treatment-naive external datasets `CXCL13` is restricted to terminal Tex and near-absent in Texp — see [[cxcl13_tme_context_dependent_induction]][r2]
- **Exhaustion score tracks CXCL13**: across pretreatment metacells the exhaustion score correlates with `CXCL13` (`P` < 2.2×10⁻¹⁶), so `CXCL13` is a graded exhaustion readout rather than a binary Texp marker (see [[metacell_in_silico_facs]])[r2]
- **Response-linked dynamics**:
  - **Responsive post-treatment tumors** — post-treatment Tex enriched for **Texp** (pretreatment Tex mostly terminal; reproduced in 6/8 responsive tumors, P029 excluded for <30 Tex cells); post-treatment Tex exhaustion signature **lower** than in nonresponsive[r2]
  - **Nonresponsive** — higher exhaustion signature in post-treatment Tex; terminal Tex proportion changes are **bidirectional**, rising in responsive tumors with low baseline terminal Tex and falling where baseline terminal Tex is high[r2]
- **Marker-independent CXCL13+ Texp readout** (`multicolor IHC`, 4 naive + 3 on-treatment responsive biopsies): `CXCL13+ Texp` = **`CD8A+ CXCL13+ TIM3-`**, versus terminal Tex `CD8A+ CXCL13+ TIM3+`; the `TIM3-` fraction increased after treatment — see [[cxcl13_tim3_ihc_texp_terminal_tex_readout]][r2]
- **Clonal expansion**: Tex (terminal + Texp) cells are more clonally expanded than Tex-irrelevant CD8+ cells (STARTRAC), and Tex-irrelevant clusters are not consistently expanded post-treatment → **Tex is the PD-1-responsive compartment**; `CXCL13+ Texp` expansion post-treatment is the responsive-tumor signature in the metacell in-silico FACS of NSCLC and melanoma, whereas BCC/SCC show terminal Tex expansion with **no `CXCL13+ Texp`**[r2]
- **Replenishment mode**: Texp accumulation is consistent with local expansion of pre-existing clones **plus peripheral replenishment** — 87% of new and 63% of re-emerged tumor Tex clonotypes are detected only in post-treatment blood (bulk TCR-seq, P010/P013/P019/P030) — the proposed **clonal revival** model ([[clonal_revival_peripheral_replenishment]], [[tcr_clonotype_tracing_shared_clonotypes]])[r2]
- **Trafficking evidence**: post-treatment blood `scRNA + scTCR` (P019, 8,433 cells) contains **14 peripheral CD8+ T cells sharing TCR with intratumoral Tex** (peripheral Texp) but **not expressing `CXCL13`** (permutation test, n=1,000) — consistent with, but not proving, trafficking *into* tumor[r2]
- **Blocked transition model**: anti-PD-1 is proposed to **block the Texp → terminal Tex transition while permitting `CXCL13` expression**, so post-treatment `CXCL13+` Texp may be a *stalled* state rather than a new lineage — see [[texp_to_terminal_tex_blocked_transition_checkpoint]][r2]
- **Cohort**: [[nsclc_anti_pd1_temporal_tracing_liu2021]] (33 treatment-naive / 9 post-treatment responsive / 5 post-treatment nonresponsive biopsies; 13/14 post-treatment biopsies from primary lung or lymph-node metastasis, Tex captured equivalently at both sites)[r2]

## Distinguishing

- **vs [[cd8_t_exhausted_layn]]**: terminal Text is `LAYN/ENTPD1/TIGIT/LAG3`-hi with `lo:TCF7/IL7R` and low/absent `GZMK`; Texp retains `+GZMK/+NR4A2` and `+TCF7` with minimal exhaustion-score elevation[r1].
- **vs conventional [[cd8_t_cell]] effector memory**: Texp still carries `+PDCD1/+CXCL13` and shares TCR clones with terminal exhausted cells, but is not `LAYN/ENTPD1`-high[r1].
- **vs [[cd8_t_ttr_like_blood_associated]]**: blood-associated cells are less exhausted but distinguished by `HI GZMK/GZMH/CCL4/IFNG` plus MHC-II genes (`HLA-DRA/HLA-DRB1/DQB1/DQA1/CD74`) and by a blood-matching TCR[r1].
- **vs [[cd8_t_exhausted_layn]] (NSCLC framing)**: the NSCLC terminal state is `PDCD1/CTLA4/HAVCR2`-high with `ENTPD1/ITGAE`, the highest exhaustion **and** tissue-residency score, and is the irreversible endpoint of the `Texp1 → Texp2 → terminal Tex` trajectory; Texp states keep **low coinhibitory molecules** and lean circulating[r2].
- **vs [[cd8_t_tex_proliferative]]**: `MKI67`-negative by definition here; cycling Tex (including proliferative Texp captured by in-silico FACS inside the proliferative CD8+ broad group) is the separate proliferative state[r1,r2].
- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]**: `CXCL13` is not CD8-restricted — the CXCL13+ Th1-like CD4+ state is `FOXP3-` and expands post-treatment in responsive tumors; separate on `CD4`/`CD8A` and on lineage gating[r2].
- **Texp1 vs Texp2 (child pages)**: the split is set by **`NR4A2`** on a shared `GZMK+` background, and by position on the residency gradient — `Texp1` (`NR4A2-`) is the least resident, `Texp2` (`NR4A2+`) is intermediate[r2].

## Annotation Pitfalls

- **`TCF7`/`IL7R` are not sufficient**: naive/memory `TCF7+` CD8 T cells share these markers; require the co-presence of `+PDCD1/+CXCL13` and Ttr-compartment TCR sharing to call Texp[r1].
- **Continuous, not discrete**: Ttr01↔Ttr02 assignment depends on the exhaustion gene set (`HAVCR2/ENTPD1/LAYN/LAG3`) and score threshold; the authors describe a graded axis[r1].
- **`GZMK` dropout** and gene-set choice can move cells between Ttr01 and Ttr03; report the score definition alongside the label (see [[scrna_10x_3p]])[r1].
- **NSCLC comparison lacks CR/PR labels** — the external validation supports subtype proportions (high vs low baseline Text strata) rather than response discrimination[r1].
- **"Texp" is not a phenotype of tumor-reactivity proven in vitro**: the NSCLC Tex/Texp definition is **TCR-sharing with terminal Tex** (plus the PDCD1/exhaustion panel); no direct antigen-specificity assay was performed, so Tex should be read as a *proxy* for tumor-reactive cells[r2].
- **`CXCL13` dropout**: `CXCL13` is a low-abundance transcript in 10x 5′ data and dropout can move cells across the Texp/terminal axis; the authors mitigate this with MetaCell aggregation and a permutation test (see [[metacell_in_silico_facs]], [[scrna_10x_3p]])[r2]
- **Treatment-context dependence of the marker panel**: calling a cell `CXCL13+` Texp requires knowing **when** the biopsy was taken — pretreatment Texp is `CXCL13`-low, so a pretreatment `CXCL13-` `GZMK+` cell is still Texp, not "not Texp"[r2]
- **Trafficking direction is inferred, not observed**: the 14 peripheral Tex-TCR-sharing cells support a peripheral Texp pool feeding the tumor, but no lineage tracing was done; the authors also leave lymphoid organs as an untested additional source[r2]
- **Small nonresponsive stratum and consecutive-biopsy design**: only 5 post-treatment nonresponsive biopsies; response strata are not randomized and the sampling is consecutive-clinical rather than protocolized[r2]
- **NSCLC `CXCL13+ Texp` vs BCC/SCC discrepancy**: the absence of `CXCL13+ Texp` in BCC/SCC post-treatment is interpreted as greater TME immunosuppression, but it could equally reflect platform/cohort differences or lower baseline Tex burden — treat as hypothesis-generating[r2]
- **Terminal Tex is an irreversible endpoint on transcript evidence only** (RNA velocity + GSEA, no epigenetic profiling here); the "epigenetic stability" argument is imported from prior work rather than measured[r2]

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] Liu, B., et al. (2021). Temporal single-cell tracing reveals clonal revival and expansion of precursor exhausted T cells during anti-PD-1 therapy in lung cancer. Nature Cancer. 10.1038/s43018-021-00292-8 | year: 2021 | if: 23.5 | weight: 21

## Notes

- `Ttr01` of the [[cd8_t_ttr_like_tumor_reactive]] compartment; see [[crc_neoadjuvant_pd1_blockade]] for the cohort frame.
- Post-treatment CR enrichment of the Texp pool coexists with the tissue-reconstruction program ([[tme_program_tissue_reconstruction_nmf5]]) and depletion of the tumor-enriched program ([[tme_program_tumor_enriched_nmf4]]).
- **Umbrella page for the NSCLC Texp split** [r2]: child states [[cd8_t_texp1_gzmk_nr4a2_neg]] (`GZMK+ NR4A2-`) and [[cd8_t_texp2_gzmk_nr4a2_pos]] (`GZMK+ NR4A2+`); the terminal partner is [[cd8_t_exhausted_layn]] and the cycling partner is [[cd8_t_tex_proliferative]]. Trajectory and checkpoint model: [[texp_to_terminal_tex_blocked_transition_checkpoint]].
- Concordance across the two independent cohorts [r1][r2]: both place a `GZMK+` **non-terminally-exhausted** precursor pool upstream of a `LAYN/CXCL13/ENTPD1/HAVCR2`-high terminal state, and both associate the precursor pool with response to PD-1 blockade — the NSCLC cohort adds the `Texp1`/`Texp2` split, the TME-restricted `CXCL13` induction, and the peripheral **clonal revival** mechanism.
- Cohort frame for the NSCLC data: [[nsclc_anti_pd1_temporal_tracing_liu2021]]; clonotype bookkeeping: [[tcr_clonotype_tracing_shared_clonotypes]]; IHC readout: [[cxcl13_tim3_ihc_texp_terminal_tex_readout]].