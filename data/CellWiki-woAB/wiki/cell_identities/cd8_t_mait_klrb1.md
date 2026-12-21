---
id: cd8_t_mait_klrb1
type: cell_identity
granularity: cell_type
title: MAIT Cell (CD8T_MAIT_KLRB1; KLRB1, CEBPD, LTB, IL7R, TCF7hi)
aliases:
- CD8T_MAIT_KLRB1
- MAIT cell
- Mucosal-associated invariant T cell
- MAIT
- KLRB1+ MAIT
- mait_traj33_trama_antigen_axis
- MAIT Cell — TRAV1-2+ SLC4A10+ with Tissue-Specific TRAJ Usage
- MR1-restricted MAIT
- TRAV1-2+ MAIT
- SLC4A10+ MAIT
- MAIT_TRAV1-2
cl_id: CL:0000911
parent: t_cell
confused_with:
- cd8_t_cell
- cd4_treg_klrb1
- cd8_t_trm_znf683
- cd8_t_precursor_exhausted_texp
- ilc3_pcdh9_nk_intermixed
- nk_cell
core_signature:
  rna:
    pos:
    - KLRB1
    - CEBPD
    - LTB
    - IL7R
    - TCF7
    - ZBTB16
    - RORC
    - TRAV1-2
    - SLC4A10
    lo:
    - GZMB
    - PRF1
    - CXCL13
    - PDCD1
    neg:
    - CD4
  tcr:
    pos:
    - TRAV1-2
    - TRAJ33
    - TRAJ12
    - TRAJ29
    - TRAJ36
---

# MAIT Cell (CD8T_MAIT_KLRB1; KLRB1, CEBPD, LTB, IL7R, TCF7hi)

> Mucosal-associated invariant T cell: `KLRB1(CD161)+ CEBPD+ LTB+ IL7R+ TCF7hi` with **`GZMK` medium** — an innate-like, MR1-restricted T cell that keeps a naive/central-memory-like transcriptional core. Enriched in the **TIME-Teff** archetype and in **MPR** (major pathological response).

## Contexts

### Homo sapiens · Lung (NSCLC / neoadjuvant anti-PD-1 + chemotherapy)
- **RNA** (`10x 5' scRNA + paired scTCR-seq`, 234 patients, 1,254,749 CD45⁺ immune cells, 51 subtypes): +KLRB1[r1], +CEBPD[r1], +LTB[r1], +IL7R[r1], hi:TCF7[r1], medium:GZMK[r1], lo:GZMB[r1], lo:PRF1[r1], -CD4[r1]
- **Cluster label**: `CD8T_MAIT_KLRB1`[r1]
- **Subtype distribution**: **enriched in the TIME-Teff archetype** (n=86, MPR 64.0%), one of the defining "early-activation program" CD8⁺ states of that archetype alongside effector memory (`CD8T_Tem_GZMK+NR4A1+`) and resident memory ([[cd8_t_trm_znf683]])[r1]
- **Response direction**: TIME-Teff carries the **best RFS** of the five archetypes together with TIME-NK and TIME-BE; the MAIT state is part of that favourable composition[−] ([[time_subtype_classification_nmf5]])[r1]
- **Early-activation/naive-like core**: `IL7R`, `TCF7`, `GZMK` shared with the effector-memory pole — consistent with a NOT-terminally-differentiated innate-like population rather than a exhausted one[−][r1]
- **Not on the exhaustion axis**: `PDCD1`-low and `CXCL13`-low, i.e. distinct from [[cd8_t_exhausted_layn]] / [[cd8_t_precursor_exhausted_texp]] which dominate for TIME-Treg[−][r1]
- **Cohort**: [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]] — prospective real-world neoadjuvant anti-PD-1 + platinum chemotherapy; response by residual viable tumour (`MPR ≤10% RVT` = 57.2%, pCR 39.2%)[r1]

### Homo sapiens · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +KLRB1 (CD161), +ZBTB16 (PLZF), +RORC, +IL7R, +TCF7 with `GZMK`-medium, and a **semi-invariant TCRα (TRAV1-2 / TRAJ33)** — the canonical MAIT core across tissues[r2]
- **Protein** (`FACS / mIF`): +CD161 (KLRB1), +IL-18Rα, +CD26, -CD3-negative excluded; MR1-restricted[r2]

<!-- merged from mait_traj33_trama_antigen_axis -->
### Homo sapiens · Multi-tissue (normal / deceased organ donors)
- **RNA** (`10x 5'/3' scRNA-seq` + paired `scVDJ-seq`/TCRαβ, 16 tissues, 12 organ donors, 357,211 QC-passed cells): +TRAV1-2[r4], +SLC4A10[r4], +KLRB1[r4], +ZBTB16[r4], +RORC[r4], -CD4[r4]
- **Cluster label**: the curated cross-tissue immune type `MAIT`; the cluster string is retained in `aliases`[r4]
- **Tissue-specific TRAJ bias**: **`TRAJ33`** in **spleen and liver**; **`TRAJ12`** in **liver**; **`TRAJ29`/`TRAJ36`** in **jejunum** — the invariant-chain junction itself is tissue-skewed[r4]
- **Interpretation**: TRAJ bias implies **different MR1-presented antigen pools per tissue**; because TRAJ determines the CDR3α loop contacting the MR1-presented riboflavin metabolite, the tissue bias is an antigen-selection readout rather than a lineage split[r4]
- **TCRβ diversity**: TCRβ V usage remains **diverse** in the MAIT compartment — the tissue bias is α-chain-restricted and does not extend to the β chain[r4]
- **TCR architecture**: 50–60% of cells yield a single productive αβ pair, 5–20% orphan chains, 5–10% extra chains; MAIT clones are not the compartment where the atlas' dominant clonal expansion sits (that is the CD4 Trm compartment, [[cd4_t_trm_ccr9_itgae_gut_th1_th17]])[r4]
- **Compartment neighbours**: MAIT sits among the unconventional T/ILC states alongside γδ T (`Tgd_CRTAM+`, `ITGAD+`), the `Trm_Tgd` gut γδ population (not TCR-confirmable), and the `PCDH9+` ILC3 ([[ilc3_pcdh9_nk_intermixed]])[r4]
- **Cohort caveat**: 6 donors uniform protocol vs 6 tissue-adapted protocol; critical-illness donors; no healthy-donor baseline for compartment comparisons; jejunum split into epithelium (JEJEPI) and lamina propria (JEJLP)[r4]

## Distinguishing

- **vs conventional [[cd8_t_cell]]**: MAIT retains an innate-like, `TCF7hi IL7R+` resting-like core with `+KLRB1/+CEBPD/+LTB`, and is not a granzyme-high CTL (`lo:GZMB/lo:PRF1`); conventional CD8⁺ effector memory (`GZMK+/NR4A1+`) lacks the `KLRB1/CEBPD` module[r1].
- **vs [[cd8_t_trm_znf683]]**: tissue-resident memory cells are `ZNF683/CXCR6/ITGAE`-high and cytotoxic-gene-leaning; the MAIT state is `KLRB1/CEBPD/IL7R/TCF7`-high and `GZMB/PRF1`-low[r1].
- **vs [[cd8_t_precursor_exhausted_texp]]**: both retain `TCF7/IL7R/GZMK`, but Texp co-expresses `PDCD1` (and `CXCL13` post-treatment) and is defined by **TCR sharing with terminal Tex**; MAIT is `PDCD1`-low and defined by the `KLRB1/CEBPD` module[r1].
- **vs [[cd4_treg_klrb1]]**: `KLRB1` is also a marker of a resting/`KLRB1+` Treg state — separate on `+CD8A/-FOXP3/-IL2RA` versus `+FOXP3/+IL2RA/-CD8A`; MAIT is a `CD4`-negative T-cell subset[r1].
- **vs gamma-delta / innate T cells**: both are innate-like, but MAIT identity rests on the **MR1-restricted semi-invariant TCRα** and `ZBTB16`/`RORC` programme[r2].

<!-- merged from mait_traj33_trama_antigen_axis -->
- **vs [[cd8_t_cell]] (conventional)**: MAIT retains an innate-like, `TCF7`/`IL7R`-leaning resting core with `+KLRB1/+ZBTB16(PLZF)/+RORC` and is defined by the **semi-invariant `TRAV1-2` TCRα** plus `SLC4A10`; conventional CD8 memory lacks the invariant TCRα and the `SLC4A10` transporter[r4].
- **vs [[cd8_t_mait_klrb1]]**: that page records a tumour-infiltrating `KLRB1+ CEBPD+ LTB+ IL7R+ TCF7hi` MAIT-like state defined in an NSCLC cohort; identity rests on the same `TRAV1-2`/`SLC4A10` axis, but the two records differ in context (tumour vs healthy multi-tissue) and in the markers reported — do not treat the tumour `CEBPD/LTB` module as a normal-tissue MAIT gate[r4].
- **vs [[ilc3_pcdh9_nk_intermixed]]**: ILC3 is `PCDH9+` with **no productive TCR chains**; MAIT carries a productive `TRAV1-2` αβ pair[r4].
- **vs [[nk_cell]]**: NK is `-CD3D/-CD3E/-TRAC` and `+NCAM1/+KLRF1/+NCR1`; MAIT is a TCR-bearing T cell[r4].
- **vs γδ T cells**: `Tgd_CRTAM+` is `CRTAM+ IKZF2+ ITGAD+` with γδ chains; MAIT uses the αβ TCR with `TRAV1-2`[r4].

## Annotation Pitfalls

- **MAIT is often merged with CD8 effector-memory clusters** because both are `GZMK+ IL7R+ TCF7+`; the discriminating evidence is `+KLRB1/+CEBPD/+LTB` together with `-MBL`-type幼稚 markers and the semi-invariant TCRα (TRAV1-2/TRAJ33) where the scTCR data allow ([[scrna_tcr_10x_5p_paired]])[r1,r2].
- **`KLRB1` is not MAIT-specific**: it is expressed by NK cells, `KLRB1+` Tregs ([[cd4_treg_klrb1]]), and other innate-like T cells — never use `KLRB1` alone as the gate[−][r1].
- **MAIT requires a TCR-based or MR1/PLZF-based confirmation**; the study's cluster name embeds the marker (`CD8T_MAIT_KLRB1`) — do not propagate the cluster string into the identity `id`[r1].
- **`GZMK` medium, not high**: `GZMK` dropout/ambient effect can push MAIT cells into a `GZMK`-high effector-memory cluster; report the whole `KLRB1/CEBPD/LTB/IL7R/TCF7` panel alongside[−][r1].
- **No in situ protein readout for MAIT cells in this atlas**: the IHC panel (CD8, PD-L1, CD20, CD68, CCR8, cytokeratin, α-SMA) and mIF panel (CD21, DC-LAMP, FOXP3, CCR8) do not resolve CD161/IL-18Rα — the MAIT call is transcript-level only[r1].
- **Post-treatment-only sequencing**: no routine pre-treatment biopsy exists in the cohort, so MAIT frequency cannot be mapped to a baseline state (see [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]])[r1].
- **Composition-level inference**: MAIT frequency differences are patient-level correlations within an NMF subtype, not causal evidence of MAIT-mediated response[r1].
- **No antigen-specificity assay**: as with the other T-cell states, tumour reactivity is not demonstrated in vitro[r1].

<!-- merged from mait_traj33_trama_antigen_axis -->
- **`KLRB1`(CD161) is not MAIT-specific**: it is expressed by NK cells, `KLRB1+` Tregs and other innate-like T cells — never gate MAIT on `KLRB1` alone; require `TRAV1-2`/`SLC4A10`[r4].
- **`SLC4A10` dropout**: low-copy transporter; assign with `TRAV1-2` where the paired TCR data exist and note the 50–60% single-productive-pair ceiling of the VDJ data[r4].
- **TRAJ bias is a proportion claim across donors**: reported from paired scVDJ data per tissue; with 12 donors and tissue-adapted vs uniform protocols, a per-donor TRAJ skew can reflect donor rather than tissue. Treat "tissue-specific TRAJ" as a compositional enrichment, not a clonal replacement[r4].
- **Don't read TRAJ as a lineage marker**: `TRAJ12` (liver) and `TRAJ29/TRAJ36` (jejunum) are junction-level usage, not separate cell types; no separate identity pages are warranted by TRAJ alone[r4].
- **Jejunum fraction splitting**: MAIT cells in jejunum are read across JEJEPI and JEJLP fractions; epithelial-fraction MAIT cells may be intraepithelial and behave differently from lamina-propria ones[r4].
- **No MR1-tetramer or metabolite-presentation validation** in the atlas: the antigen-pool interpretation is inferred from TRAJ usage, not from tetramer staining or microbial-metabolite measurement[r4].
- **Critical-illness and protocol confounds** apply to all compartment proportions, including MAIT frequency (MAIT cells are known to drop in acute illness in other cohorts)[r4].
- **Cluster string must not leak into `id`**: `MAIT` belongs in `aliases`[r4].
- **Annotation transfer**: this type is one of the 41 curated cross-tissue immune types in the 101-label [[celltypist_logistic_regression_annotation]] reference[r4].

## References

- [r1] Liu, Z., et al. (2025). A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer. Cell. 10.1016/j.cell.2025.03.018 | year: 2025 | if: 45.5 | weight: 45
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S. B., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- Child of [[t_cell]] (innate-like T cell branch); the cognate effector-memory and resident-memory CD8⁺ states of the same TIME-Teff archetype are `CD8T_Tem_GZMK+NR4A1+` and [[cd8_t_trm_znf683]][r1].
- **Archetype placement**: enriched in [[time_subtype_classification_nmf5|TIME-Teff]] (MPR 64.0%, best RFS); compare the NK archetype ([[time_subtype_classification_nmf5|TIME-NK]], [[nk_fgfbp2_cd16hi_cytotoxic]]) and the antagonistic [[time_subtype_classification_nmf5|TIME-Treg]] (MPR 6.5%, worst RFS)[r1].
- Canonical Cell Ontology anchor: `CL:0000911`[r3]. Cohort frame: [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]].

<!-- merged from mait_traj33_trama_antigen_axis -->
- Child of [[t_cell]] (innate-like / unconventional T branch); tumour-context counterpart at [[cd8_t_mait_klrb1]].
- The tissue-skewed TRAJ usage is the atlas' strongest evidence that the MR1 antigen pool is tissue-dependent, while TCRβ usage stays diverse[r4].
- Atlas frame: [[dominguezconde2022_cross_tissue_immune_cell_atlas]]; annotation transfer: [[celltypist_logistic_regression_annotation]].
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `mait_traj33_trama_antigen_axis` (`MAIT Cell — TRAV1-2+ SLC4A10+ with Tissue-Specific TRAJ Usage`) into `cd8_t_mait_klrb1` with lossless `[rN]` preservation.
