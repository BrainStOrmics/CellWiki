---
id: nk_fgfbp2_cd16hi_cytotoxic
type: cell_identity
granularity: cell_state
title: FGFBP2+ CD16hi Cytotoxic NK Cell (NK_CD16hi_FGFBP2; PRF1hi GZMBhi PDCD1-)
aliases:
- NK_CD16hi_FGFBP2
- CD16hi FGFBP2+ NK
- CD56dim CD16+ cytotoxic NK
- FGFBP2+ NK
- cytotoxic CD16hi NK
- mature cytotoxic NK
cl_id: CL:0000623
parent: nk_cell
confused_with:
- nk_cd56bright_cd16low
- cd8_nk_like_fgfbp2_cytotoxic
- cd8_t_cell
core_signature:
  rna:
    pos:
    - FCGR3A
    - FGFBP2
    - PRF1
    - GZMB
    - GNLY
    - NKG7
    lo:
    - NCAM1
    - CD3D
    - CD3E
    - TRAC
    neg:
    - PDCD1
---

# FGFBP2+ CD16hi Cytotoxic NK Cell (NK_CD16hi_FGFBP2; PRF1hi GZMBhi PDCD1-)

> Mature **cytotoxic NK** pole of the NK compartment: `FCGR3A(CD16)hi PRF1hi GZMBhi FGFBP2+` and **`PDCD1-`**; ADCC- and perforin-competent and, unlike the CD8+ exhaustion continuum, **never tumor-antigen-specific**. The hallmark NK state of the **TIME-NK** patient archetype.

## Contexts

### Homo sapiens · Lung (NSCLC / neoadjuvant anti-PD-1 + chemotherapy)
- **RNA** (`10x 5' scRNA + paired scTCR-seq`, 234 patients, 1,254,749 CD45⁺ immune cells, 51 subtypes): +FCGR3A[r1], +FGFBP2[r1], +PRF1[r1], +GZMB[r1], +GNLY[r1], +NKG7[r1], lo:NCAM1[r1], lo:CD3D[r1], lo:CD3E[r1], lo:TRAC[r1], -PDCD1[r1]
- **Cluster label**: `NK_CD16hi_FGFBP2`[r1]
- **Subtype anchor**: one of the two NK subtypes that define the **[[time_subtype_classification_nmf5|TIME-NK]]** archetype (n=29, MPR **75.9%**, best RFS of the five TIME subtypes)[r1]
- **Paired NK partner**: the cognate `CD56bright CD16lo` state is [[nk_cd56bright_cd16low]] (`FCGR3A-lo GZMK+`); the two are the NK-compartment axis resolved in this atlas[r1]
- **PDCD1 negativity is the defining contrast**: NK-lineage cells here do **not** enter the `PDCD1/CXCL13` CD8⁺ exhaustion continuum — the `PDCD1-` cytotoxic arm is a **separate regulatory axis** from [[cd8_t_exhausted_layn]] / [[cd8_t_precursor_exhausted_texp]][r1]
- **Cytotoxic arm, not exhaustion arm**: the tumour's cytotoxic response resolves into (i) `PDCD1-` FGFBP2⁺ NK / NK-like cytotoxicity and (ii) the antigen-specific CXCL13⁺ exhaustion continuum; this page sits in arm (i)[r1]
- **ADCC competence**: `hi:FCGR3A` makes CD16-mediated killing (anti-tumour antibody effector function) plausible, but the paper's functional experiments target the NK-like T arm ([[cd8_nk_like_fgfbp2_cytotoxic]]) rather than NK cells themselves[r1]
- **Maturity read**: in the `lo:NCAM1(CD56)` / `hi:FCGR3A(CD16)` configuration this maps onto the canonical **CD56dim CD16+** mature NK pole of the [[nk_cell]] compartment[r1]
- **Patient-level distribution**: NK-subtype frequencies are the input features of the NMF rank=5 subtype model — 222 patients with ≥500 immune cells are classified into TIME-NK / TIME-BE / TIME-Teff / TIME-Treg / TIME-Mye — so `NK_CD16hi_FGFBP2` abundance is a **driving composition variable** for the TIME-NK call ([[time_subtype_classification_nmf5]])[r1]
- **Cohort**: [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]] — prospective real-world neoadjuvant anti-PD-1 (pembrolizumab / nivolumab / sintilimab / camrelizumab / tislelizumab) + platinum chemotherapy, 2–4 cycles; response by residual viable tumour (`MPR ≤10% RVT`, 57.2%)[r1]

### Homo sapiens · Multi-tissue Reference (normal)
- **Protein** (`FACS / IHC`): +CD56 (dim-to-negative) +CD16, -CD3 — the CD56dim CD16+ mature NK phenotype classically assigned to this pole of the [[nk_cell]] lineage[r2]

## Distinguishing

- **vs [[nk_cd56bright_cd16low]]**: the paired `CD56bright CD16lo` NK state of the same atlas is `lo:FCGR3A`, `+GZMK`, and cytokine-leaning; this page is `hi:FCGR3A`, `+FGFBP2`, `hi:PRF1/GZMB` and **excluded from `GZMK`-dominance** — separate on `FCGR3A`/`FGFBP2` before falling back on `NCAM1`[r1,r2].
- **vs [[cd8_nk_like_fgfbp2_cytotoxic]]**: the NK-like CD8⁺ T cell shares the whole `FGFBP2/GNLY/KLRD1/PRF1/GZMB` module and is also `PDCD1-`, but retains **`+CD3D/+CD3E/+TRAC` plus `+CD8A` and a productive TCR**; true NK cells are `-CD3E/-TRAC` and TCR-less[r1].
- **vs [[cd8_t_cell]]**: cytotoxic-gene overlap (`NKG7/GNLY/PRF1`) does not make an NK cell a CD8⁺ T cell — the discriminating axis is the **CD3–TCR complex**, not the granule program[r1,r2].
- **vs naive/immature NK**: `FGFBP2` plus `hi:PRF1/hi:GZMB` and `hi:FCGR3A` mark terminal maturation; `FGFBP2`-low `NCAM1`-high cells are the [[nk_cd56bright_cd16low]] pole[r1].
- **`PDCD1-` is part of the gate**: this state must not be merged with any `PDCD1+` CD8+ state; `PDCD1` negativity plus `+FCGR3A/+FGFBP2` is the readout separating NK-lineage cytotoxicity from the exhaustion lineage[r1].

## Annotation Pitfalls

- **NK ↔ NK-like T cell is the classic doublet boundary**: `FGFBP2/GNLY/NKG7` are shared between NK cells and [[cd8_nk_like_fgfbp2_cytotoxic]]; call NK only when the CD3–TCR module (`CD3D/CD3E/TRAC`) is absent, and screen heterotypic doublets before labelling (see [[scrna_tcr_10x_5p_paired]])[r1].
- **`FGFBP2` is highly expressed in both NK and terminally differentiated CD8+ cells** — `FGFBP2+` alone does not separate the two arms[r1].
- **`FCGR3A` (CD16) is a low-abundance transcript** in 10x 5′ libraries; a `FCGR3A`-low call can be dropout rather than a true CD16lo phenotype, so the `CD16hi` vs `CD16lo` split should be corroborated with `FGFBP2`/`GZMK` polarity rather than `FCGR3A` alone (see [[scrna_tcr_10x_5p_paired]])[r1].
- **No protein-level validation for the NK subtypes in this atlas**: the FFPE IHC panel (CD8, PD-L1, CD20, CD68, CCR8, cytokeratin, α-SMA) and the 6-colour mIF panel (CD21, DC-LAMP, FOXP3, CCR8) do **not** resolve CD16/NK; the NK split is transcript-level only[r1].
- **`PDCD1-` calling bias**: NK cells express little `PDCD1` under any condition, so `-PDCD1` is a weak discriminator against exhaustion when ambient T-cell transcript is present in the droplet[r1].
- **No in vitro functional validation for the NK arm** — the carboplatin/cisplatin pretreatment and CD107a degranulation experiments were performed on the NK92 line in the NK-like T-cell context, not on primary tumour NK cells ([[cd8_nk_like_fgfbp2_cytotoxic]])[r1].
- **Post-treatment only**: all sequencing comes from the surgically resected, post-treatment specimen; no routine pre-treatment biopsy exists, so subtype frequency cannot be tied to baseline composition (see [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]])[r1].
- **Chemotherapy is co-administered** (platinum backbone) — the platinum-stressed-cell axis ([[cd8_nk_like_fgfbp2_cytotoxic]]) means "anti-PD-1-associated" NK composition is inseparable from chemotherapy effect[r1].

## References

- [r1] Liu, Z., et al. (2025). A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer. Cell. 10.1016/j.cell.2025.03.018 | year: 2025 | if: 45.5 | weight: 45
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Child state of [[nk_cell]]; the cytotoxic pole that pairs with [[nk_cd56bright_cd16low]] on the `FCGR3A`/`FGFBP2` axis of the NK compartment[r1].
- **Archetype partner**: defines the [[time_subtype_classification_nmf5|TIME-NK]] patient archetype together with [[nk_cd56bright_cd16low]] (TIME-NK MPR 75.9%, best RFS of the five subtypes)[r1].
- **Contrast the CD8 cytolytic arm**: the NK-like partner is [[cd8_nk_like_fgfbp2_cytotoxic]] (TCR⁺ hybrid, highest clonal expansion in TIME-NK, minimal TCR sharing with terminal Tex) — same granule module, different lineage gate (`CD3`/TCR)[r1].
- **Lineage placement**: `PDCD1-` FGFBP2⁺/GZMB⁺ cytotoxicity is a **separate fate** from the antigen-specific CXCL13⁺ exhaustion continuum ([[cd8_t_exhausted_layn]], [[cd8_t_precursor_exhausted_texp]]) in this atlas' biological model[r1].
- Canonical Cell Ontology anchor of the parent lineage: `CL:0000623`[r3]. Cohort frame: [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]].