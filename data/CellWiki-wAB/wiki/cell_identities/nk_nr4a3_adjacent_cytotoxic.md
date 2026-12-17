---
id: nk_nr4a3_adjacent_cytotoxic
type: cell_identity
granularity: cell_state
title: NR4A3+ Highly Cytotoxic NK Cell (c7-NR4A3; Adjacent-Non-Tumor-Enriched, NR4A2/NR4A3-high)
aliases: [c7-NR4A3, NR4A3+ NK, NR4A2+ NR4A3+ NK, adjacent-tissue NK, highly cytotoxic NK, NK-c7-NR4A3]
cl_id: CL:0000623
parent: nk_cd56dim_cd16hi_cytotoxic
confused_with: [nk_tank_dnajb1_hsp40, nk_cd56dim_cd16hi_cytotoxic, nk_nfkbia_inflammatory, cd8_t_texp2_gzmk_nr4a2_pos]
core_signature:
  rna:
    pos: [NR4A3, NR4A2, FCGR3A, NCAM1, PRF1, GZMB]
    lo: [DNAJB1, HSPA1A]
    neg: [CD3D, CD3E, CD3G]
---

# NR4A3+ Highly Cytotoxic NK Cell (c7-NR4A3; Adjacent-Non-Tumor-Enriched, NR4A2/NR4A3-high)

> The **adjacent-non-tumor-enriched, highest-cytotoxicity** subset of the CD56^dim CD16^hi NK compartment: `NR4A2`/`NR4A3`-high with the top cytotoxicity score of the atlas[r1]. It is the reference comparator for the `NR4A1`-high tumor-associated NK state.

## Contexts

### Homo sapiens · Pan-cancer (adjacent non-tumor / tumor)
- **RNA** (`10x 5' v3 scRNA`, 160,011 NK cells, 716 patients, 24 cancer types, 1,223 samples + 60 healthy donors; BBKNN-integrated, two-round Leiden): +NR4A3[r1], +NR4A2[r1], +FCGR3A[r1], +NCAM1[r1], +PRF1[r1], +GZMB[r1], lo:DNAJB1[r1], lo:HSPA1A[r1], -CD3D[r1], -CD3E[r1], -CD3G[r1]
- **Cluster label**: `c7-NR4A3`, one of the nine subsets of the **CD56^dim CD16^hi (FCGR3A^hi)** compartment ([[nk_cd56dim_cd16hi_cytotoxic]]); `PRF1`/`GZMB`/`GZMA`/`GZMH` dominate this compartment while `GZMK` is exclusive to [[nk_cd56bright_cd16low]][r1]
- **Tissue-of-origin preference**: **enriched in adjacent non-tumor** tissue rather than tumor; its frequency **declines from HNSCC/thyroid toward esophageal/nasopharyngeal** carcinoma among cancer types[r1]
- **Highest cytotoxicity**: this subset carries the highest cytotoxicity score across NK subsets, consistent with the mature `KIR`/`FCGR3A`/`B3GAT1`(CD57) phenotype of the compartment[r1]
- **Reference comparator for TaNK**: the tumor-associated state [[nk_tank_dnajb1_hsp40|c6-DNAJB1]] expresses **`NR4A1`**, whereas this subset expresses **`NR4A2` and `NR4A3`** — the NR4A-family split separates the adjacent-tissue cytotoxic state from the intratumoral stress state[r1]
- **Mitochondrial gene level**: the TaNK mitochondrial gene level is reported as matching `c7-NR4A3`, the argument that the TaNK stress signature is not a dissociation artifact — making this subset the technical as well as the biological comparator[r1]
- **Tumor-vs-adjacent shifts**: tumor-vs-adjacent comparisons show reduced dim-compartment populations in lung and renal cancer, reversed dominance in breast and esophageal cancer, and mirror-symmetric composition in colorectal cancer; this subset's adjacent-tissue enrichment is part of that axis[r1]
- **RNA velocity (new data only)**: blood → tumor flow with `RGS1` rising and `c6-DNAJB1` as the terminal, lowest-cytotoxicity/highest-stress state — so the adjacent-tissue cytotoxic state is not the terminal state of that trajectory[r1]
- **Cohort**: [[pan_cancer_nk_atlas_tang2023]] (portal: pan-nk.cancer-pku.cn)[r1]

## Distinguishing

- **vs [[nk_tank_dnajb1_hsp40]] (the key contrast)**: TaNK is `DNAJB1`/`HSPA1A`(HSP40)-high, cytotoxicity-**low**, `NR4A1`-high, tumor-enriched, and terminal in RNA velocity (KLF6/EGR3 regulons); this page is `NR4A2`/`NR4A3`-high, cytotoxicity-**highest**, adjacent-non-tumor-enriched — the NR4A1 vs NR4A2/3 polarity plus the heat-shock module is the practical separator[r1].
- **vs [[nk_cd56dim_cd16hi_cytotoxic]] (parent compartment level)**: the compartment gate is `hi:FCGR3A` with the shared cytolytic module; this page adds `NR4A2`/`NR4A3` positivity, the top cytotoxicity score and the adjacent-tissue enrichment[r1].
- **vs [[nk_nfkbia_inflammatory]]**: `c4-NFKBIA` carries the **highest inflammatory score** (`CCL3`/`CCL4`/`CCL4L2`-high) and shares the HNSCC/thyroid → esophageal/nasopharyngeal decline gradient, but is anchored on the inflammatory/NF-κB axis rather than the NR4A family[r1].
- **vs [[nk_proliferative_mki67]]**: the cycling subset is `MKI67`/`STMN1`-high; use the cell-cycle module to separate it, not the NR4A family[r1].
- **vs [[cd8_t_texp2_gzmk_nr4a2_pos]]**: `NR4A2` is also a marker of precursor-exhausted CD8⁺ T cells; the separator is the NK gate (`-CD3D/-CD3E/-CD3G`, `+KLRF1`, no productive TCR) versus `+CD8A/+CD8B`[r1].
- **vs [[nk_cd56bright_cd16low]] compartment subsets**: `GZMK` exclusivity to the CD56^bright CD16^lo compartment and higher `KLRC1`(NKG2A) there vs `hi:FCGR3A` here[r1].

## Annotation Pitfalls

- **NR4A family members are not interchangeable**: `NR4A1`, `NR4A2` and `NR4A3` are separate immediate-early transcription factors with distinct subset assignments in this atlas — do not collapse them into a single "NR4A+" label; `NR4A1` belongs to the TaNK comparison[r1].
- **"Highest cytotoxicity" is an AUCell signature score, not a functional assay**: the claim is a module score over a gene signature, not a killing assay; the functional granzyme B/perforin and CD158a/CD158e measurements reported in the atlas were performed for the TaNK state[r1].
- **Adjacent-non-tumor enrichment is a composition statistic**: the tumor-vs-adjacent comparisons are per cancer type on unequal sample numbers, and composition may be non-mirror-symmetric (colorectal) or reversed (breast, esophageal); this subset's adjacent enrichment cannot be generalized to all 24 cancer types[r1].
- **NR4A proteins are nuclear receptors with low transcript abundance**: in droplet data the NR4A transcripts are low-to-moderate and dropout-prone, so an `NR4A3`-negative call in a sparse cell does not exclude this subset — corroborate with the compartment markers and the cytotoxicity module[r1].
- **Computational gating bias is unassessed**: in-silico `CD3⁻` plus `NCAM1`/`KLRF1` gating may exclude some NK cells, with bias across tissue states explicitly not evaluated (see [[computational_cell_gating_scrna]])[r1].
- **BBKNN integration across patients**: `batch_key = patient` correction on 40 PCs may attenuate patient- and tissue-origin-specific signal; adjacent-vs-tumor contrasts are retained but individual-level proportions are not reliable (see [[bbknn_batch_integration]])[r1].
- **No protein-level validation of this subset**: the mIF/flow validation targets TaNK (`CD56^dim CD16^hi HSP40⁺`) in liver cancer (6 HCC, 1 ICC); this subset is transcript-level only in the pan-cancer cohort[r1].
- **No subset-specific survival/ICB claim**: the prognostic and ICB-response associations in the atlas belong to the TaNK signature ([[tank_survival_icb_nonresponse_axis]]) and the CD56^bright CD16^hi hypomature state; none is reported for `c7-NR4A3`[r1].
- **Cluster labels are cohort-internal**: the identity `id` drops the `c7-` label; keep `NR4A2`/`NR4A3` plus the CD56^dim CD16^hi backbone and the adjacent-tissue context in the claim[r1].

## References

- [r1] Tang, F., et al. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell. 10.1016/j.cell.2023.07.034 | year: 2023 | if: 45.5 | weight: 44

## Notes

- Child state of [[nk_cd56dim_cd16hi_cytotoxic]] (itself a child of [[nk_cell]]); the adjacent-non-tumor, highest-cytotoxicity `NR4A2`/`NR4A3` subset of [[pan_cancer_nk_atlas_tang2023]].
- Paired comparator: [[nk_tank_dnajb1_hsp40]] (`NR4A1`-high, stress-high, cytotoxicity-low, tumor-enriched).
- Compartment siblings: [[nk_cx3cr1_tissue_enriched]], [[nk_nfkbia_inflammatory]], [[nk_proliferative_mki67]], [[nk_klrc2_adaptive_mhc2]].
- Related axes: [[tank_survival_icb_nonresponse_axis]], [[rgs1_tissue_infiltrating_nk_marker]], [[anxa1_nk_myeloid_suppression_axis]].