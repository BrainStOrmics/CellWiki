---
id: cd8_t_tstr_hspa1a_stress_response
type: cell_identity
granularity: cell_state
title: CD8+ T Cell Stress-Response State (TSTR; c4; HSPA1A/HSPA1B-high, highest NF-κB signaling)
aliases:
- TSTR
- CD8 TSTR
- CD8.c4
- c4
- T cell stress response state
- CD4/CD8 TSTR
- HSPA1A+ HSPA1B+ CD8 T cell
- stress response CD8 T cell
cl_id: CL:0000625
parent: cd8_t_cell
confused_with:
- cd8_t_cell
- cd8_t_isg15
- cd8_t_senescent_tsen_state
- cd8_t_exhausted_layn
- cd8_t_precursor_exhausted_texp
core_signature:
  rna:
    pos:
    - HSPA1A
    - HSPA1B
    - HSP90AA1
    - CD3D
    - CD8A
    neg:
    - CD4
  protein:
    pos:
    - CD3
    - CD8A
    neg:
    - CD4
---

# CD8+ T Cell Stress-Response State (TSTR; c4; HSPA1A/HSPA1B-high, highest NF-κB signaling)

> A **cellular-stress-response state** of CD8+ tumour-infiltrating T cells — `HSPA1A`/`HSPA1B`-high with the **highest NF-κB signalling** among CD8 states — resolved as cluster **c4** of the 14-cluster CD8 partition of Chu et al. 2023, and the state whose abundance (together with [[cd4_t_tstr_hspa1a_stress_response]]) predicts **poor immune-checkpoint-blockade (ICB) response**[r1].

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, 308,048 high-quality T cells / 486 samples / 324 individuals / 27 datasets / 16 cancer types + 9 normal tissues; Seurat v4 rPCA + SNN): hi:HSPA1A[r1], hi:HSPA1B[r1], +CD3D[r1], +CD8A[r1], -CD4[r1]; the state carries the **highest NF-κB signalling** activity of the CD8 partition[r1]
- **Cluster label**: `c4` within the **14-cluster CD8 partition** (TN c3/c13 · t-TEFF c0 · TEFF c2/c8/c10/c11 · TCM c6 · TRM c12 · **TSTR c4** · TISG c5 · TSEN c9 · p-TEX c7 · TEX c1); the identity `id` drops the cluster index and the original label is kept in `aliases`[r1]
- **Trajectory position**: Monocle3 CD8 paths run `TN → t-TEFF` and then branch three ways — (1) terminal TEFF, (2) `p-TEX → TEX`, and (3) **TSTR as a divergent branch**, i.e. TSTR is *not* an intermediate of the exhaustion road[r1]
- **Co-occurrence** (Ro/e): CD8 **TSTR co-occurs with CD4 TSTR and with CD4/CD8 TISG**, and does **not** load the `TEX + TREG + TFH` co-occurrence module[r1]
- **Tissue / disease association**: fractions of the TSTR state are associated with **aggressive phenotypes** — TNBC, rectal adenocarcinoma, HCC, HNSC, and NSCLC in smokers[r1]
- **Spatial** (`RNAscope`, LN metastasis, melanoma): `HSPA1B` signal in **peritumoral lymphocytes** and in melanoma cells[r1]
- **Spatial** (`CosMx`, NSCLC and HCC, subcellular): `CD3D+ HSPA1A/HSPA1B+` T cells localise **mainly within lymphocyte aggregates (LAs)** near the tumour bed / myeloid-enriched stroma[r1]
- **Spatial** (`Visium/SRT`, melanoma, LUAD, BCC, CSCC, ccRCC, GAC; 33 sections): TSTR maps to **LAs or likely tertiary lymphoid structures**, within tumour beds/edges, predominantly near or within **hypoxic cancer-cell domains** (`HSPA1A/B`–hypoxia-TF correlation in a subset of cancer types)[r1]
- **ICB cohorts** (`6 scRNA-seq cohorts`, 247 samples / 133 patients / 4 cancer types): **no single-state difference at baseline between responders and non-responders**; the discriminating readout is the **combination of high CD4/CD8 TSTR + low CD4 TFH** (RCC and melanoma; not urothelial cancer) — see [[tstr_state_immunotherapy_resistance_signature]][r1]
  - **BCC**: CD4/CD8 TSTR enriched in non-responders pre- and especially post-ICB; `HSPA1A/B` up in NR vs R and post vs pre (FDR < 2.2e-16)[r1]
  - **NSCLC**: CD8 TSTR enriched in lymph-node metastases vs primary tumours pre-ICB; CD4/CD8 TSTR greater in non-responders during treatment[r1]
  - **RCC**: CD8/CD4 TSTR enriched in ICB-exposed tumours; CD4 TSTR enriched in non-responders[r1]
  - **Breast cancer**: CD4/CD8 TSTR fractions increased **2–3×** in on-treatment tumours with limited/no clonal expansion (p = 0.015, p = 0.026)[r1]
  - **TNBC**: `HSPA1A/B` up in non-responders to paclitaxel alone, not to paclitaxel + anti-PD-L1[r1]
  - **Neoantigen-specific (MANA) CD8 T cells**: CD8 TSTR enriched in non-MPR tumours, `HSPA1A/B` significantly higher in non-MPR vs MPR (FDR < 2.2e-16) — **not** seen in viral-specific CD8[r1]
- **Bulk genomics** (`CPI1000+`, 1,008 patients): clonal TMB positively correlates with CD4/CD8 TSTR frequency (alongside CD8 TEX and CD8 TISG) — see [[cd8_t_tex_tmb_msi_correlation]][r1]

## Distinguishing

- **vs [[cd8_t_cell]] (naive / resting memory)**: TSTR is on a CD8+ T cell backbone (`+CD3D/+CD8A/-CD4`) but is defined by the **heat-shock program** `hi:HSPA1A/hi:HSPA1B` plus the highest NF-κB signalling; naive/memory cells retain `TCF7`/`IL7R`/`CCR7` without the HSPA program[r1].
- **vs [[cd8_t_isg15]] (TISG, c5)**: TISG is the IFN-response state (ISG signature) and is a separate cluster in the same partition; TSTR's anchor is `HSPA1A/HSPA1B`. The two **co-occur** (Ro/e) in the same tumours, so an HSPA-high cell is not automatically "ISG-high" and vice versa — read both programs jointly before assigning one label[r1].
- **vs [[cd8_t_senescent_tsen_state]] (TSEN, c9)**: TSEN has the **highest T-cell senescence signature** with low `CD27` and low cytotoxicity; TSTR is stress-response-anchored and is not the senescence pole[r1].
- **vs [[cd8_t_exhausted_layn]] / [[cd8_t_precursor_exhausted_texp]] (TEX, p-TEX)**: exhaustion states are anchored on `HAVCR2`/`LAG3`/`TIGIT`/`PDCD1`/`CTLA4`/`LAYN`/`CXCL13`/`ENTPD1`/`TNFRSF9`; TSTR branches **off** the `TN → t-TEFF` path in Monocle3 rather than sitting on the `p-TEX → TEX` road, and its anchor is heat-shock, not coinhibition[r1].
- **vs [[cd8_t_tcm_gzmk_ccr7_dkk3]] (TCM, c6)** and **[[cd8_t_trm_il7r_prdm1_itga1]] (TRM, c12)**: memory states are defined by `GZMK/CCR7/DKK3` and `IL7R/PRDM1/TGFBR2/ITGA1`, respectively; neither is HSPA-anchored[r1].
- **vs non-T HSPA1A/HSPA1B signal (tumour cells, myeloid, stromal)**: the heat-shock genes are **not T-cell-restricted** — the same transcripts are robustly expressed by melanoma cells in the RNAscope validation[r1]. Always gate on `CD3D`/`CD8A` before calling this a T-cell state, and see [[dissociation_heat_shock_artifact_in_situ_control]] for the bulk-deconvolution consequence[r1].
- **vs a dissociation-induced heat-shock artifact**: this state survives **in situ** confirmation (RNAscope, CosMx, Visium), which is what separates it from the technical artifact described in [[dissociation_stress_signature]][r1].

## Annotation Pitfalls

- **Is it real or a dissociation artifact?** Enzymatic dissociation induces heat-shock transcription in all cells, so `HSPA1A/HSPA1B` is a classic technical signature. This paper explicitly addresses it: `HSPA1B` is confirmed by **RNAscope** in peritumoral lymphocytes and melanoma cells, `CD3D+ HSPA1A/HSPA1B+` T cells are resolved by **CosMx**, and TSTR maps to LAs/hypoxic domains in **Visium** — i.e. the state is not dismissed as a whole-artifact (see [[dissociation_heat_shock_artifact_in_situ_control]])[r1]. The converse caution also applies: an HSPA-high cluster in a dataset *without* in situ confirmation should still be treated as potentially artifactual[r1].
- **Bulk deconvolution is unreliable for TSTR**: heat-shock genes are expressed by cancer cells and by other lineages, so signature-based deconvolution of TSTR from bulk RNA-seq is confounded — this is stated as a limitation of the study[r1].
- **No single-state baseline separation** — do not report TSTR as a standalone baseline predictor of ICB response: at baseline there was **no single-state difference** between responders and non-responders; the signal only appears as the **ratio combination** `high CD4/CD8 TSTR + low CD4 TFH`, and in RCC/melanoma but **not** urothelial cancer (where a TGF-β fibroblast mechanism dominates) — see [[tstr_state_immunotherapy_resistance_signature]][r1].
- **`HSPA1A`/`HSPA1B` are duplicated, near-identical paralogs**: short-read 10x quantification cannot cleanly separate them, and ambient RNA from lysed HSPA-high cells contaminates droplets — treat the two genes as one readout and check for ambient across clusters[r1].
- **Visium lacks single-cell resolution**: TSTR localisation to LAs / hypoxic domains is a **spot-level** statement; diffuse infiltrates may be missed, so "TSTR is in LAs" is not "TSTR is always in LAs"[r1].
- **Hypoxia attribution is correlative**: the `HSPA1A/B`–hypoxia-TF correlation holds in a **subset** of cancer types only; hypoxia as the driver of TSTR is a hypothesis, not a demonstrated mechanism[r1].
- **Limited paired scTCR-seq and no paired primary–metastatic data**: TSTR's clonal relationship to other CD8 states and its primary↔metastasis dynamics are not resolved in this atlas — do not infer clonal sharing from the cluster label[r1].
- **Region/deconvolution caveat for the spatial claim**: TSTR is a *state*, so it co-occupies the same LAs as other T-cell states; a lymphoid aggregate containing TSTR is not a "TSTR structure"[r1].
- **Cancer-type composition dominates**: as in other pan-cancer T-cell atlases, cross-cancer comparisons of TSTR fraction must be conditioned on cancer type before attributing differences to biology[r1].
- **Treatment-exposure confound**: the ICB-cohort readouts compare pre- vs post-treatment samples (e.g. breast on-treatment increase 2–3×), and dissociation-induced HSPA induction is itself treatment-adjacent — on-treatment TSTR increases are not necessarily expansion of pre-existing TSTR cells[r1].

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2

## Notes

- Child state of [[cd8_t_cell]]; the CD8 counterpart of [[cd4_t_tstr_hspa1a_stress_response]] in the 14-cluster CD8 partition of [[pan_cancer_t_cell_atlas_chu2023]].
- Companion states of the same partition: [[cd8_t_isg15]] (c5), [[cd8_t_senescent_tsen_state]] (c9), [[cd8_t_tcm_gzmk_ccr7_dkk3]] (c6), [[cd8_t_trm_il7r_prdm1_itga1]] (c12), plus the exhaustion pole (TEX c1 / p-TEX c7) and TEFF clusters (c2/c8/c10/c11) authored elsewhere in the KB.
- **Downstream knowledge**: [[tstr_state_immunotherapy_resistance_signature]] (the TSTR-high / TFH-low resistance axis), [[dissociation_heat_shock_artifact_in_situ_control]] (in situ confirmation strategy), [[cd8_t_tex_tmb_msi_correlation]] (clonal-TMB correlate).
- **Co-occurrence module**: TSTR co-occurs with CD4/CD8 TISG, *not* with [[tex_treg_tfh_tumor_cooccurrence_module]] (TEX + TREG + TFH) — the two correlate blocks are distinct[r1].
- Integration/trajectory methodology: [[seurat_v4_rpca_pancancer_t_cell_integration]].