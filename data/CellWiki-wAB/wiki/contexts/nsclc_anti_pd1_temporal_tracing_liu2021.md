---
id: nsclc_anti_pd1_temporal_tracing_liu2021
type: context
title: NSCLC Anti-PD-1 + Chemotherapy Temporal scRNA/scTCR Cohort (Liu 2021; 47 biopsies, 36 patients)
species: Homo sapiens
tissue: Lung
uberon_id: UBERON:0002048
aliases:
- Liu 2021 NSCLC temporal tracing cohort
- NSCLC anti-PD-1 paired biopsy cohort
- Liu 2021 Texp temporal single-cell tracing
conditions:
- non-small cell lung cancer
- anti-PD-1
- chemotherapy
- treatment-naive
- on-treatment
- responsive
- nonresponsive
---

# NSCLC Anti-PD-1 + Chemotherapy Temporal scRNA/scTCR Cohort (Liu 2021)

> **Temporally paired** single-cell atlas of **NSCLC under anti-PD-1 + chemotherapy**: 47 tumor biopsies from 36 patients profiled by `5' scRNA-seq + paired scTCR-seq`, with matched pre/post blood TCR tracing. Main thesis: anti-PD-1 acts on the **precursor exhausted (Texp) → terminal Tex** axis — accumulating `CXCL13+` Texp in responsive tumors by **blocking the transition** to terminal Tex, with the Texp pool reinforced by **clonal revival** (peripheral replenishment of both new and pre-existing clonotypes).

## Cohort Frame

- **N=36 patients, 47 tumor biopsies**[r1].
- **Biopsy strata**:
  - **33 treatment-naïve** (baseline)[r1]
  - **9 site-matched post-treatment responsive** biopsies (from 8 tumors)[r1]
  - **5 post-treatment nonresponsive** biopsies[r1]
- **Anatomic sites**: 13/14 post-treatment biopsies come from **primary lung (n=7)** or **lymph-node metastases (n=6)**; Tex subsets are captured equivalently at both sites[r1].
- **Assays**: droplet **`5' scRNA-seq` + paired `scTCR-seq`** — 135,391 T cells (75,735 CD4⁺ / 59,656 CD8⁺), **43,713 clonotypes**, 56.6% of T cells carrying a productive paired TCRα/β[r1].
- **Blood layers**: **bulk TCR-seq on matched pre/post blood** (patients P010, P013, P019, P030) and **`scRNA + scTCR-seq` on post-treatment blood of P019** (8,433 cells)[r1].
- **Protein / in situ layer**: **multicolor IHC (CD8A / CXCL13 / TIM3)** on 4 treatment-naïve + 3 on-treatment responsive biopsies — see [[cxcl13_tim3_ihc_texp_terminal_tex_readout]][r1].
- **Analytical extras**: **MetaCell in silico FACS** (2D gating on `CXCL13` × exhaustion score), **RNA velocity on diffusion maps**, GSEA, permutation testing for `CXCL13` dropout[r1].
- **External validation layers**: BCC, SCC, melanoma and liver-cancer cohorts; **mouse LCMV** datasets re-analysed for the same `GZMK/NR4A2` Texp axis; TCGA LUAD prognosis for the 4-1BB⁺ Treg signature[r1].

## Spatial Compartments

- **Tumor core / exhaustion niche**: [[cd8_t_exhausted_layn]] (terminal Tex), [[cd8_t_precursor_exhausted_texp]] (Texp), proliferative [[cd8_t_tex_proliferative]], [[cd4_treg_tnfrsf9]] — the compartment whose balance shifts after anti-PD-1[r1]
- **Texp ↔ terminal Tex transition zone**: the `Texp1 → Texp2 → terminal Tex` continuum, graded by tissue-residency signatures (Texp1 < Texp2 < terminal Tex) — see [[texp_to_terminal_tex_blocked_transition_checkpoint]][r1]
- **Peripheral blood compartment**: the peripheral Texp pool whose TCR clonotypes overlap intratumoral Tex — [[clonal_revival_peripheral_replenishment]]; direction of trafficking **into** the tumor is inferred, not directly proven (no paired blood–tumor migration assay)[r1]
- **Tertiary lymphoid structure (proposed)**: `CXCL13` from Tex/Texp is proposed to recruit immune cells and drive TLS formation — a model, not an in-situ finding in this cohort[r1]

## Cell Roster

### treatment-naïve (baseline)
- **CD8 compartment**: [[cd8_t_exhausted_layn]] (terminal Tex, `PDCD1/CTLA4/HAVCR2`-high, `ENTPD1`/`ITGAE`⁺), [[cd8_t_precursor_exhausted_texp]] (Texp1 `NR4A2-` / Texp2 `NR4A2+`), [[cd8_t_tex_proliferative]], plus non-exhausted CD8⁺ (low coinhibitory molecules) and Tex-irrelevant CD8⁺[r1]
- **CD4 compartment**: [[cd4_t_cell]], [[cd4_treg]] (`FOXP3⁺`), [[cd4_treg_tnfrsf9]] (activated 4-1BB⁺, enriched pretreatment), [[cd4_t_cxcl13_th1_tfh_mixed]] (`Th1`-like, `CXCL13⁺`)[r1]
- **Other lineages**: B/plasma, myeloid and stromal compartments are captured by the CD45⁺ sort but are **not** the subject of the paper's subtype-level analysis — treat this roster as T-cell-centric[r1]
- **Ordering on the axis**: pretreatment Tex are **mostly terminal**, with Texp present at lower frequency; `CXCL13` in Texp is **low** at baseline[r1]

### post-treatment responsive
- **Tex shift**: post-treatment Tex are **enriched for Texp** — reproduced in **6/8** responsive tumors (P029 excluded, Tex <30 cells)[r1]
- **CD4 shift**: [[cd4_t_cxcl13_th1_tfh_mixed]] increases; total [[cd4_treg]] fraction slightly decreases; [[cd4_treg_tnfrsf9]] is depleted[r1]
- **Exhaustion level**: post-treatment responsive Tex carry **lower exhaustion signatures** than nonresponsive[r1]
- **Clonal shape**: Tex cells more clonally expanded than Tex-irrelevant CD8⁺ (STARTRAC); Tex-irrelevant clusters are **not** consistently expanded post-treatment → **Tex is the PD-1-responsive compartment**[r1]
- **Bidirectional terminal-Tex change**: terminal Tex proportion rises in responsive tumors with **low** baseline terminal Tex, and falls where baseline terminal Tex is **high**[r1]

### post-treatment nonresponsive
- **CD4 shift**: total [[cd4_treg]] fraction rises (vs responsive post-treatment); [[cd4_treg_tnfrsf9]] persists/enriched[r1]
- **Exhaustion level**: higher exhaustion signatures in Tex than responsive[r1]
- **CD4 clonality**: [[cd4_t_cxcl13_th1_tfh_mixed]] carries notably **fewer expanded clonotypes** (clone size >2) than in responsive tumors[r1]
- **In silico FACS**: `CXCL13⁺` Texp expansion seen in responsive NSCLC/melanoma is **near-absent** in nonresponsive melanoma[r1]

## Annotation Pitfalls

- **Tex is a proxy for tumor reactivity** — no direct in vitro neoantigen-specificity validation was performed; "Tex"/"Texp" here are transcriptional-compositional labels, not proven tumor-reactive clones[r1].
- **Texp is defined by TCR-based selection, not by markers alone**: terminal Tex plus non-exhausted CD8⁺ cells **sharing a TCR with terminal Tex** were used to define the Tex/Texp analysis set (restricted to the 20 tumors with >100 Tex cells) — a marker-only reimplementation will not reproduce the four-state split[r1].
- **`CXCL13` dropout is severe**: baseline `CXCL13` in Texp can be missed at the single-cell level; the paper therefore reports **MetaCell aggregation** and a **permutation test** rather than per-cell zeros. Treat per-cell `CXCL13-` Texp as *low-confidence negative*, not absence (see [[scrna_10x_3p]], [[cxcl13_tme_context_dependent_induction]])[r1].
- **`Texp1` vs `Texp2` is a `NR4A2` threshold call**: the split is driven by `NR4A2` positivity on a `GZMK⁺` background; `NR4A2` is a low-abundance TF and its dropout moves cells between states — the velocity ordering (`Texp1` upstream) should be quoted alongside[r1].
- **No epigenome data**: "terminal Tex cannot reprogramme back to Texp" rests on RNA velocity directionality plus *literature* on epigenetic stability, not on scATAC in this cohort (see [[scatac_seq]])[r1].
- **Blood–tumor trafficking direction is inferred**: overlapping clonotypes between post-treatment blood and tumor support a peripheral source, but the direction of movement was not observed directly[r1].
- **Small nonresponsive arm (n=5 biopsies)** and a **single-patient blood scRNA sample (P019, 8,433 cells)** carry the peripheral-Texp argument — the permutation test mitigates but does not remove the n=1 patient caveat[r1].
- **Primary lung vs lymph-node metastases pooled**: Tex subsets are reported as equivalently captured at both sites, so site-of-biopsy should not be used as a covariate post hoc without re-checking[r1].
- **Chemotherapy is co-administered**: "anti-PD-1 effect" in this cohort is inseparable from the platinum/chemo backbone[r1].
- **Response labels are per-tumor, and 6/8 responsive tumors reproduce the Texp-enrichment** — P029 fails the Tex >30-cell floor; do not treat the enrichment as universal[r1].

## References

- [r1] Liu, B., et al. (2021). Temporal single-cell tracing reveals clonal revival and expansion of precursor exhausted T cells during anti-PD-1 therapy in lung cancer. Nature Cancer. 10.1038/s43018-021-00292-8 | year: 2021 | if: 23.5 | weight: 21

## Notes

- **Main thesis**: anti-PD-1 expands `CXCL13⁺` **Texp** by blocking the `Texp → terminal Tex` transition ([[texp_to_terminal_tex_blocked_transition_checkpoint]]) and by **clonal revival** from the periphery ([[clonal_revival_peripheral_replenishment]])[r1].
- **Method anchor**: paired clonotype tracing across sites and timepoints — [[tcr_clonotype_tracing_shared_clonotypes]][r1].
- **`CXCL13` is TME-restricted**: induction in Texp requires the tumor microenvironment (concurrent TCR + TGFβ signalling) — [[cxcl13_tme_context_dependent_induction]][r1].
- **Protein readout**: `CD8A⁺CXCL13⁺TIM3⁻` = Texp vs `CD8A⁺CXCL13⁺TIM3⁺` = terminal Tex — [[cxcl13_tim3_ihc_texp_terminal_tex_readout]][r1].
- **Distinct from the CRC neoadjuvant cohort** [[crc_neoadjuvant_pd1_blockade]] (Chen 2024): that cohort is 3′ scRNA + scTCR in CRC with CR/PR/SD strata and a TME-program framework; here the axis is the *temporal* `Texp ↔ terminal Tex` balance with blood clonotype tracing, and the response contrast is responsive vs nonresponsive[r1].
- **Distinct from the LARC TNT cohort** [[larc_total_neoadjuvant_therapy_gao2025]] (Gao 2025): chemo/radiation only, pMMR/MSS, `IFNγ⁺ CD8⁺ Tem ↔ ACKR1⁺ endothelium` axis rather than Texp/Tex[r1].
- Limitations self-reported by the authors: small consecutive-biopsy cohort; conclusions largely transcriptomic; no direct tumor-reactivity assay[r1].