---
id: cd8_nk_like_fgfbp2_cytotoxic
type: cell_identity
granularity: cell_state
title: FGFBP2+ Cytotoxic NK-like CD8+ T Cell (CD8T_NK-like_FGFBP2; CD3+/GNLY+/KLRD1+, PDCD1-)
aliases:
- CD8T_NK-like_FGFBP2
- NK-like CD8 T cell
- FGFBP2+ NK-like CD8 T
- cytotoxic NK-like CD8
- CD8 NK-like cytotoxic
cl_id: CL:0000625
parent: cd8_t_cell
confused_with:
- cd8_nk_like_tyrobp
- nk_fgfbp2_cd16hi_cytotoxic
- cd8_t_exhausted_layn
- cd8_t_precursor_exhausted_texp
core_signature:
  rna:
    pos:
    - FGFBP2
    - GNLY
    - KLRD1
    - PRF1
    - GZMB
    - NKG7
    - CD3D
    - CD8A
    lo:
    - PDCD1
    - CXCL13
    neg:
    - LAYN
    - PDCD1
    - CD4
---

# FGFBP2+ Cytotoxic NK-like CD8+ T Cell (CD8T_NK-like_FGFBP2; CD3+/GNLY+/KLRD1+, PDCD1-)

> **TCR⁺ hybrid T/NK** cytotoxic CD8⁺ state — T-cell identity (`CD3D/CD8A/TCR`) carrying the NK granule module (`GNLY/KLRD1/PRF1/GZMB/FGFBP2`) and **`PDCD1-`**. Clonally the most expanded state in **TIME-NK**, minimally TCR-sharing with terminal Tex, hence a **developmental lineage distinct from T-cell exhaustion** and plausibly reactive to **chemotherapy-stressed** tumour cells.

## Contexts

### Homo sapiens · Lung (NSCLC / neoadjuvant anti-PD-1 + chemotherapy)
- **RNA** (`10x 5' scRNA + paired scTCR-seq`, 234 patients, 1,254,749 CD45⁺ cells, 51 subtypes): +FGFBP2[r1], +GNLY[r1], +KLRD1[r1], +PRF1[r1], +GZMB[r1], +NKG7[r1], +CD3D[r1], +CD8A[r1], -PDCD1[r1], lo:CXCL13[r1], -LAYN[r1]
- **Hybrid gate**: T-cell module (`CD3D`, `CD8A`, productive paired TCRα/β) **plus** the NK module (`GNLY`, `KLRD1`) in the same cell — the defining combination[r1]
- **Clonal expansion — the headline result**: this state carries the **highest clonal expansion of any subtype in the TIME-NK archetype** (`expanded` = ≥3 cells per identical TCRα⁺β⁺ clonotype)[r1]
- **Minimal TCR sharing with terminal Tex**: shared-clonotype overlap with [[cd8_t_exhausted_layn]] is minimal → the population is placed on a **separate developmental lineage** from the T-cell exhaustion continuum ([[cd8_t_precursor_exhausted_texp]] → terminal Tex), not as an off-axis Tex state[r1]
- **`PDCD1-` polarity**: unlike the exhaustion continuum (`PDCD1/CXCL13/TOX/CTLA4/HAVCR2/TIGIT/LAYN`), this NK-like state is checkpoint-negative — the two arms of the tumour's cytotoxic response are independent fates[r1]
- **Response association — chemotherapy-driven**: enriched in **MPR with chemotherapy alone** (chemotherapy-only NSCLC sub-cohort n=9; corroborated by reanalysis of a TNBC chemo-only responder dataset)[r1]
- **Mechanistic experiment**: **in vitro carboplatin/cisplatin pretreatment of tumour lines (NCI-H460, NCI-H1299) increased NK92 killing and CD107a degranulation** → chemo-stressed cells become recognisable by NK-like cytotoxicity[r1]
- **Subtype distribution**: a top component of the **[[time_subtype_classification_nmf5|TIME-NK]]** archetype (n=29, MPR 75.9%, best RFS); the alternative "NK-like cytotoxic arm" dominates TIME-NK / TIME-BE responses in the paper's two-fate model[r1]
- **Contrast the exhaustion arm**: the CXCL13⁺ continuum is enriched in the worst-performing archetype (TIME-Treg, MPR 6.5%)[r1]
- **Cohort**: [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]] (234 patients, 334 followed; response by residual viable tumour, MPR ≤10% RVT = 57.2%)[r1]

## Distinguishing

- **vs [[cd8_nk_like_tyrobp]]**: that LARC/blood NK-like CD8⁺ state is defined by `TYROBP/FCER1G` and is **blood-resident**, TCR-sharing with intratumoral [[cd8_t_tem_ifng]]; this state is `FGFBP2/PRF1/GZMB`-high, **tumour-resident**, and expanded in the NK archetype — the two are convergent "NK-like CD8" phenotypes rather than the same entity (shared `KLRD1/NKG7/GNLY`, different dominant genes and compartments)[r1,r2].
- **vs [[nk_fgfbp2_cd16hi_cytotoxic]]**: true NK cells are `-CD3E/-TRAC` and TCR-less; this hybrid retains `+CD3D/+CD3E/+CD8A` and a productive TCRα/β clone[r1].
- **vs [[cd8_t_exhausted_layn]] / [[cd8_t_precursor_exhausted_texp]]**: the exhaustion axis is `+PDCD1/+CXCL13` (`+TOX/+CTLA4/+HAVCR2/+TIGIT`, `LAYN`/`ENTPD1` in terminal cells) with TCR sharing between its states; this state is **`-PDCD1`**, `FGFBP2`-high, and shows **minimal** TCR sharing with terminal Tex[r1].
- **vs [[cd8_t_temra_cx3cr1]]**: Temra is `CX3CR1/KLRG1/FGFBP2`-high with `+CD45RA` and no dependence on NK receptors; this page is `KLRD1/GNLY`-dominant and defined by its TCR-sharing/TIME-NK association[r1].
- **vs cytotoxic gamma-delta / MAIT-like CD8**: MAIT cells ([[cd8_t_mait_klrb1]]) are `KLRB1/CEBPD/LTB/IL7R/TCF7`-high and `GZMK`-medium, and sit in TIME-Teff, not TIME-NK; `FGFBP2`/`PRF1`/`GZMB` polarity separates them here[r1].

## Annotation Pitfalls

- **NK-like T cells are the archetypal doublet suspect** (`NK` + `T`): a legitimate call requires `+CD3D` **and** `+CD8A` **and** the NK module in one cell, not merely `NKG7`/`GNLY` — the study removes doublets with Scrublet before clustering ([[scrna_tcr_10x_5p_paired]])[r1].
- **`NKG7`/`GNLY` are shared across all cytotoxic states** (NK, Temra, Tex, CTL); they cannot define this population on their own[r1].
- **`FGFBP2` is expressed by both NK cells and terminally differentiated CD8⁺ T cells** — the CD3/TCR gate, not `FGFBP2`, does the lineage work[r1].
- **TCR sharing alone is a weak lineage argument**: "minimal TCR sharing with terminal Tex" is a negative result bounded by clonotype capture efficiency (214 patients passed high-quality TCR QC); absence of sharing is consistent with — but does not prove — separate lineages[r1].
- **`PDCD1` is agent-dependent in 10x 5′ data**: `PDCD1` transcript is low-abundance and dropout-prone, so the `PDCD1-` call should be corroborated with the full checkpoint panel (`TOX/CTLA4/HAVCR2/TIGIT/LAYN`) before declaring this arm checkpoint-negative (see [[scrna_tcr_10x_5p_paired]])[r1].
- **Cross-cancer transfer of the chemo-only claim is thin**: the "enriched in MPR with chemotherapy alone" result rests on **n=9 NSCLC chemotherapy-only patients** plus reanalysis of a TNBC dataset; the cohort overall is anti-PD-1 + chemotherapy, so the response attribution is not treatment-randomised[r1].
- **The carboplatin/cisplatin → NK92 killing experiment is an in vitro surrogate**: NK92 is an IL-2-dependent NK line, not the tumour-infiltrating FGFBP2⁺ CD8⁺ T cell itself; the link from stressed-cell recognition to this subtype's enrichment is inferred, not directly tested[r1].
- **No in situ protein readout for this state**: IHC (CD8, PD-L1, CD20, CD68, CCR8, cytokeratin, α-SMA) and mIF (CD21, DC-LAMP, FOXP3, CCR8) do not resolve `FGFBP2`/`KLRD1` — the hybrid gate is transcript-level only[r1].
- **Pre-treatment biopsy absent**: the sequencing layer is post-resection only, so changes in this population cannot be time-resolved within a patient (see [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]])[r1].
- **Sampling bias**: from Feb 2023 only LUAD was sequenced (LUSC mainly response-rate documentation), and EGFR-mutant / ALK-rearranged LUAD, large cell, mucinous and adeno-squamous histologies were excluded — subtype frequencies are not a population estimate[r1].

## References

- [r1] Liu, Z., et al. (2025). A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer. Cell. 10.1016/j.cell.2025.03.018 | year: 2025 | if: 45.5 | weight: 45
- [r2] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Child state of [[cd8_t_cell]]; the **cytotoxic NK-like arm** of the two-fate model in [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]] — the second arm being the antigen-specific CXCL13⁺ exhaustion continuum ([[cd8_t_exhausted_layn]], [[cd8_t_precursor_exhausted_texp]])[r1].
- **Archetype partner**: drives the [[time_subtype_classification_nmf5|TIME-NK]] archetype together with [[nk_fgfbp2_cd16hi_cytotoxic]] and [[nk_cd56bright_cd16low]][r1].
- **Distinct from the KB's existing NK-like CD8⁺ page** [[cd8_nk_like_tyrobp]] (LARC blood, `TYROBP/FCER1G`-defined, TCR-sharing with [[cd8_t_tem_ifng]]): same FGFBP2/KLRD1/PRF1/GZMB granule module and same "TCR⁺ + NK module" gate, but a distinct `TYROBP`-low, tumour-infiltrating, clonally expanded state in a different treatment context — the two pages must **not** be merged[r1,r2].
- **Chemo-stressed-cell recognition** is the paper's proposed mechanism for this arm: platinum pretreatment of NCI-H460 / NCI-H1299 increased NK92 killing and CD107a degranulation[r1].
- Canonical Cell Ontology anchor of the parent lineage: `CL:0000625`[r3].