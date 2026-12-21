---
id: cd8_t_senescent_tsen_state
type: cell_identity
granularity: cell_state
title: CD8+ Senescent T Cell State (TSEN; cluster c9; senescence signature-high, CD27-low, cytotoxicity-low)
aliases:
- TSEN
- CD8 TSEN
- CD8.c9
- c9
- senescent CD8 T cell
- T cell senescence state
- replicative-senescence CD8 state
cl_id: CL:0000625
parent: cd8_t_cell
confused_with:
- cd8_t_cell
- cd8_t_tstr_hspa1a_stress_response
- cd8_t_isg15
- cd8_t_exhausted_layn
- cd8_t_tcm_gzmk_ccr7_dkk3
core_signature:
  rna:
    pos:
    - CDKN2A
    - CDKN1A
    - CD3D
    - CD8A
    lo:
    - CD27
    - GZMB
    - PRF1
    - NKG7
    - IFNG
    neg:
    - CD4
---

# CD8+ Senescent T Cell State (TSEN; cluster c9; senescence signature-high, CD27-low, cytotoxicity-low)

> The **senescence pole** of the 14-cluster CD8 partition of Chu et al. 2023 (cluster **c9**): the **highest T-cell senescence signature** among CD8 states, with **low `CD27`** and **low cytotoxicity** — i.e. an exhausted-adjacent but effector-silenced state[r1].

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, 308,048 T cells / 486 samples / 324 individuals / 27 datasets / 16 cancer types + 9 normal tissues; Seurat v4 rPCA + SNN): senescence signature **highest among CD8 states**[r1], lo:CD27[r1], low cytotoxicity program[r1], +CD3D[r1], +CD8A[r1], -CD4[r1]
- **Cluster label**: `c9` within the **14-cluster CD8 partition** (TN c3/c13 · t-TEFF c0 · TEFF c2/c8/c10/c11 · TCM c6 · TRM c12 · TSTR c4 · TISG c5 · **TSEN c9** · p-TEX c7 · TEX c1); the identity `id` drops the cluster index and the original label is kept in `aliases`[r1]
- **Position on the trajectory**: TSEN is **not** one of the Monocle3 fates of the `TN → t-TEFF` backbone (the three reported fates are terminal TEFF, `p-TEX → TEX`, and the divergent TSTR branch) — the senescence state is read as a separate state, not an exhaustion endpoint[r1]
- **Co-occurrence**: the state belongs to neither reported correlate block (the TSTR/TISG block or the `TEX + TREG + TFH` module) — see [[tex_treg_tfh_tumor_cooccurrence_module]][r1]
- **Relationship to exhaustion**: the terminally exhausted state (c1, anchored on `HAVCR2`/`LAG3`/`TIGIT`/`PDCD1`/`CTLA4`/`LAYN`/`CXCL13`/`ENTPD1`/`TNFRSF9`) is the **antigen-experienced** endpoint with retained effector potential; TSEN is defined by **absence** of the cytotoxicity program rather than by coinhibitory load[r1]
- **Spatial layer**: no TSEN-specific in situ readout was reported (the CosMx/Visium/RNAscope probes targeted `HSPA1A/HSPA1B`), so TSEN's spatial localisation is unresolved in this atlas[r1]
- **Bulk association**: no per-state TCGA survival association is reported for TSEN; the reported TCGA/survival readouts concern CD8 TEX, CD4 TCM and the TSTR/TISG axis — see [[cd8_t_tex_tmb_msi_correlation]], [[tstr_state_immunotherapy_resistance_signature]][r1]

## Distinguishing

- **vs [[cd8_t_tstr_hspa1a_stress_response]] (TSTR, c4)**: TSTR is `HSPA1A/HSPA1B`-high with the highest NF-κB signalling and is enriched in hypoxic niches and lymphocyte aggregates; TSEN is senescence-signature-high and is not an HSPA-anchored state. "Stressed" ≠ "senescent" — the two were resolved as separate clusters in the same partition[r1].
- **vs [[cd8_t_isg15]] (TISG, c5)**: TISG is the IFN-response overlay; TSEN is not ISG-anchored[r1].
- **vs [[cd8_t_exhausted_layn]] (TEX, c1)**: terminal Tex is `TOX`/`TIGIT`/`CTLA4`/`TNFRSF9`/`ENTPD1`+ and **retains** `IFNG`/`GZMB` effector output; TSEN is defined by **low cytotoxicity** and **low `CD27`**, so a `GZMB-` CD8 cell is the TSEN-side signal, not the Tex-side one[r1].
- **vs [[cd8_t_tcm_gzmk_ccr7_dkk3]] (TCM, c6)**: TCM has an anti-apoptosis signature with `CCR7`/`GZMK`/`DKK3` and low `NKG7`/`PRDM1`/`ID2`/`HOPX`/`FGFBP2`; TSEN is senescence-anchored — both have low cytotoxicity genes, so use the senescence signature and `CD27` polarity rather than the cytotoxicity term alone[r1].
- **vs [[cd8_t_cell]] (naive)**: naive cells are `CD27+`; TSEN is `lo:CD27`[r1].
- **vs a dissociation/ambient artifact**: a `GZMB`-low, `CD27`-low CD8 cluster can arise from stressed or poorly captured cells; TSEN is a transcriptional signature-based state and should be confirmed on the senescence gene set rather than on the absence of effector genes alone[r1].

## Annotation Pitfalls

- **"Senescent" here is a transcriptional signature, not a validated functional state**: the senescence call comes from a senescence gene signature score across CD8 states; no SA-β-gal assay, no proliferation-arrest experiment, and no `CDKN2A`/`TP53` perturbation is performed in this atlas — treat TSEN as a signature-defined state and state so when citing[r1].
- **Senescence vs exhaustion vs quiescence**: `lo:CD27` and low cytotoxicity are shared with several states (including poorly captured cells); require the senescence score plus `+CD3D/+CD8A/-CD4` before assigning this label[r1].
- **Do not read `CD27` loss alone as senescence**: `CD27` is downregulated in several chronic-stimulation states; the polarity is informative but not sufficient[r1].
- **Dropout amplifies the "low cytotoxicity" term**: `GZMB`/`PRF1`/`NKG7` are moderately expressed transcripts whose dropout can make an effector cell look senescent — report the signature score alongside the label[r1].
- **No spatial/survival validation**: TSEN has neither an in situ readout nor a reported TCGA association; do not import the TSTR spatial or survival claims onto TSEN[r1].
- **Cluster string is paper-internal** (`c9`): anchor the identity on the marker panel, not on the cluster number[r1].
- **Cancer-type composition dominates**: cross-cancer TSEN-fraction comparisons must be conditioned on cancer type[r1].

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2

## Notes

- Child state of [[cd8_t_cell]]; cluster **c9** of the 14-cluster CD8 partition of [[pan_cancer_t_cell_atlas_chu2023]].
- **No equivalent CD8 senescence state exists elsewhere in this KB** — this page is the first senescence-anchored CD8 state recorded here.
- Companion states: [[cd8_t_tstr_hspa1a_stress_response]] (c4), [[cd8_t_isg15]] (c5), [[cd8_t_tcm_gzmk_ccr7_dkk3]] (c6), [[cd8_t_trm_il7r_prdm1_itga1]] (c12), plus the exhaustion pole (c1/c7) authored elsewhere.
- Integration/trajectory methodology: [[seurat_v4_rpca_pancancer_t_cell_integration]].