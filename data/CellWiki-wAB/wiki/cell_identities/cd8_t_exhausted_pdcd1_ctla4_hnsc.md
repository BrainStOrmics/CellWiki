---
id: cd8_t_exhausted_pdcd1_ctla4_hnsc
type: cell_identity
granularity: cell_state
title: HNSCC Tumor-Infiltrating Exhausted CD8+ T Cell (PDCD1/PD-1+ CTLA4+, co-inhibitory-receptor-high, exhaustion-associated gene program)
aliases: [Texhausted, exhausted CD8 T cell (HNSCC), HNSCC Tex, PDCD1+ CTLA4+ CD8 T cell, Tex-CD8 HNSCC]
cl_id: CL:0002054
parent: cd8_t_cell
confused_with: [cd8_t_exhausted_layn, cd4_treg, cd8_t_cell]
core_signature:
  rna:
    pos: [PDCD1, CTLA4, CD8A, CD8B]
    lo: [CCR7, TCF7, IL7R]
    neg: [CD4, FOXP3]
---

# HNSCC Tumor-Infiltrating Exhausted CD8+ T Cell (PDCD1/CTLA4-High)

> HNSCC tumor-infiltrating CD8+ T cell in the **exhaustion state**: co-inhibitory-receptor-high (`PDCD1/PD-1+`, `CTLA4+`) with an exhaustion-associated gene program. One of only four T-cell subclusters resolved in the Puram 2017 head-and-neck ecosystem, and the earliest patient-level demonstration that intratumoral T-cell exhaustion is a **variable per-patient feature** rather than a fixed TME component[r1].

## Contexts

### Homo sapiens · Head and Neck (HNSCC / treatment-naïve, primary + matched lymph-node metastasis)
- **RNA** (`full-length plate-based scRNA-seq`, Puram 2017): +PDCD1[r1], +CTLA4[r1], +CD8A[r1], +CD8B[r1], lo:CCR7[r1], lo:TCF7[r1], lo:IL7R[r1], -CD4[r1], -FOXP3[r1]
- **Compartment scale**: ~**1,000 T cells** total across the cohort, resolved into **4 T-cell subclusters** — [[cd4_treg]] (`FOXP3/CTLA4`), CD4+ conventional T cells, [[cd8_t_cell]], and this exhausted CD8+ state[r1]
- **Patient-level variance (defining feature)**: the **proportion of exhausted CD8+ T cells varies dramatically between patients** — i.e. exhaustion burden is a patient-level variable, not a cohort-constant TME component[r1]
- **Cohort**: 18 treatment-naïve HNSCC patients (oral-cavity predominance), ~5,902 cells; 2,215 malignant + 3,363 non-malignant; 5 patients with matched primary tumor / lymph-node metastasis; 10 tumors deeply characterized — see [[hnsc_head_and_neck_squamous_carcinoma_puram2017]], [[scrna_full_length_hnscc_with_infercnv_malignant_calling]][r1]
- **Site of biopsy**: T cells were retrieved from both primary tumors and lymph-node metastases; the exhausted fraction is reported per patient rather than per site, so site-specific exhaustion frequencies are not separately established in this cohort (see [[hnsc_site_of_biopsy_tme_compartment_differences]])[r1]

## Distinguishing

- **vs [[cd8_t_exhausted_layn]]**: the later pan-cancer Tex page is defined by the *terminal* `LAYN/CXCL13/ENTPD1/HAVCR2/TIGIT/LAG3`-high panel; the Puram 2017 HNSCC state is called on the much smaller **`PDCD1` + `CTLA4` co-inhibitory-receptor panel** from full-length scRNA-seq of ~1,000 T cells. The two are the same biological axis read at different resolution — do **not** treat `LAYN`/`CXCL13` as gates for the HNSCC cluster, and do **not** merge the two pages' marker sets[r1].
- **vs [[cd8_t_cell]]**: the non-exhausted CD8+ cluster of the same cohort retains naive/memory-associated `CCR7/TCF7/IL7R` and lacks the co-inhibitory-receptor program[r1].
- **vs [[cd4_treg]]**: Tregs share `CTLA4` (and `FOXP3`), so `CTLA4+` alone cannot split the two; require `+CD8A/+CD8B -CD4 -FOXP3`[r1].
- **Co-inhibitory receptors are shared across T-cell states**: `PDCD1` and `CTLA4` are also induced on activated conventional CD4/CD8 T cells, so the exhaustion call here is a *program-level* (co-inhibitory-receptor-high + exhaustion-associated genes) call, not a single-receptor gate[r1].

## Annotation Pitfalls

- **`PDCD1` dropout is expected**: full-length plate-based scRNA-seq of ~1,000 T cells split over 4 subclusters leaves each cluster small; gate on the collective co-inhibitory panel (`+PDCD1 +CTLA4` plus the exhaustion-associated program) rather than on `PDCD1` alone[r1].
- **Cluster granularity ceiling**: with only 4 T-cell subclusters, no precursor-exhausted (`TCF7+`/`GZMK+` Texp), proliferating Tex, or `LAYN+` terminal Tex substate can be resolved here; absence of those substates in this page is a **resolution limit, not a biological negative**[r1].
- **Patient-level denominator**: because the exhausted fraction swings widely between patients, a cohort-level "exhausted CD8 frequency" is not a meaningful number; always report per-patient proportions[r1].
- **`CTLA4` is not Treg-specific** in this dataset — it is part of the exhausted CD8 program, so any Treg/exhausted-CD8 split must use `CD4`/`FOXP3` and `CD8A`/`CD8B`[r1].
- **No functional or clinical readout**: this cohort provides no treatment-response, TCR-clonotype, or in-vitro re-stimulation data for the exhaustion state; the "exhausted" label rests on transcript-level co-inhibitory receptor expression only[r1].
- **Small per-tumor cell numbers**: shallow patients (8 of 18 not deeply characterized) contribute few T cells each, so per-patient exhaustion proportions from shallow tumors are unstable[r1].

## References

- [r1] Puram, S. V., Tirosh, I., Parikh, A. S., Patel, A. P., Yizhak, K., Gillespie, S., ... & Bernstein, B. E. (2017). Single-cell transcriptomic analysis of primary and metastatic tumor ecosystems in head and neck cancer. Cell, 171(7), 1611-1624. 10.1016/j.cell.2017.10.044 | year: 2017 | if: 45.5 | weight: 41

## Notes

- HNSCC is the **origin point in this KB** for the lymphoid exhaustion state that recurs in the pan-cancer T-cell atlases ([[cd8_t_exhausted_layn]] and its cohort-specific aliases); cite Puram 2017 as the first patient-level demonstration of inter-patient variability in Tex abundance[r1].
- Retrieval cost of the exhausted fraction is dominated by the **patient**, not by the cluster definition — pair any statement about Tex frequency with the per-patient variance caveat[r1].
- Cohort context: [[hnsc_head_and_neck_squamous_carcinoma_puram2017]]; assay caveats: [[scrna_full_length_hnscc_with_infercnv_malignant_calling]].