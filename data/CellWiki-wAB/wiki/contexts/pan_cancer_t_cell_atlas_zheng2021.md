---
id: pan_cancer_t_cell_atlas_zheng2021
type: context
title: Pan-Cancer Tumor-Infiltrating T Cell Atlas (Zheng 2021; 397,810 T cells, 316 donors, 21 cancer types)
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases:
- Zheng 2021 pan-cancer T cell atlas
- pan-cancer CD8/CD4 T cell metacluster atlas
- Zheng pan-cancer TIL atlas
- pan-cancer T cell landscape (Science 2021)
conditions:
- normal
- tumor
- peripheral blood
- treatment-naive
- pan-cancer
- 21 cancer types
---

# Pan-Cancer Tumor-Infiltrating T Cell Atlas (Zheng 2021)

> **397,810 T cells / 316 donors / 21 cancer types** profiled across **three compartments** (tumor, adjacent normal tissue, peripheral blood) — the reference pan-cancer T-cell vocabulary of **17 CD8⁺ + 24 CD4⁺ metaclusters**, each shared by ≥80% of cancer types, with cancer-type-specific *proportional* shifts rather than private cell types. The organizing claim is that **cancer type dominates T-cell composition (PVE ≈ 13%)** while age, gender and stage do not associate tightly[r1].

## Spatial Compartments

- **Tumor (TIL) compartment**: the site of the tumor-enriched states — [[cd8_t_exhausted_layn]], [[cd8_t_gzmk_tex_transitional]], [[cd8_t_oxphos_low_tex]], [[cd8_t_tcf7_stem_like_tex]], [[cd8_t_isg15]], [[cd4_t_treg_tnfrsf9_activated_hivep1]], [[cd4_t_tfh_ifng_th1]] (tumor/adjacent-normal odds ratio > 1.5)[r1]
- **Adjacent normal tissue**: intermediate compartment; carries the resident pole ([[cd8_t_trm_znf683]]) at higher relative abundance than tumor, and is the reference against which tumor enrichment is computed[r1]
- **Peripheral blood (PBMC)**: the naive/effector-memory pole — naive and **Temra** cells of both lineages are blood-preferring; patients carry more blood CD8⁺ Temra than healthy donors, and Temra has the **highest STARTRAC migration index** between blood and tumor/normal[r1]
- **Compartment-restricted remodeling**: the three ISG⁺ states (ISG⁺ CD8, ISG⁺ Th, ISG⁺ Treg) are **tumor-preferring** despite being an activation overlay rather than a lineage[r1]
- **No physical micro-niche claims**: this atlas is a **dissociation-based** single-cell cohort (plus a reanalysis of BCC scATAC-seq); "compartment" here means anatomical site of sampling, not spatial neighbourhood — see [[harmony_minicluster_batch_integration]][r1]

## Cell Roster

### normal (adjacent non-malignant tissue)
- **CD8 memory/resident**: [[cd8_t_trm_znf683]] (ZNF683⁺CXCR6⁻ Tm counterpart is a *non-resident* memory state), IL7R⁺ Tm, Tn[r1]
- **CD4**: Tn, ADSL⁺ Tn, IL7R⁻ Tn, CAPG⁺ Tm, CREM⁺ Tm, TIMP1⁺ Tm, CCL5⁺ Tm, AREG⁺ Tm; resting Treg (TNFRSF9⁻) and S1PR1⁺ Treg[r1]
- **Compartment note**: normal is the reference arm for the tumor/normal odds-ratio tissue-preference test; CD8 normal n=82 / CD4 normal n=51 treatment-naive patients[r1]

### tumor (treatment-naive primary tumors, 21 cancer types)
- **CD8 exhaustion axis (4 states)**: [[cd8_t_exhausted_layn]], [[cd8_t_gzmk_tex_transitional]], [[cd8_t_oxphos_low_tex]], [[cd8_t_tcf7_stem_like_tex]] — all four are tumor-enriched (OR > 1.5)[r1]
- **CD8 non-canonical / innate-like**: [[cd8_t_tc17_mait_tcr]] (Tc17, ~half MAIT TCRα⁺), [[cd8_t_nme1_hyperproliferative]] (proliferation index ~0.48), KIR⁺TXK⁺ and KIR⁺EOMES⁺ NK-like[r1]
- **CD8 activation overlay**: [[cd8_t_isg15]] — an IFN-responsive *state*, not a lineage, positioned between non-exhausted and exhausted[r1]
- **CD4 Treg**: [[cd4_t_treg_tnfrsf9_activated_hivep1]] — the **most abundant CD4 population in tumors**, significantly lower in blood and normal (P < 0.01); sibling Treg states TNFRSF9⁻ (resting) and S1PR1⁺ Treg[r1]
- **CD4 helper**: [[cd4_t_tfh_ifng_th1]] (CXCR5⁺ pre-Tfh → IL21⁺ Tfh → IFNG⁺ Tfh/Th1 funnel), CCR6⁺ Th17, IL26⁺ Th17, GZMK⁺ Tem, Temra, ISG⁺ Th, NME1⁺CCR4⁺/NME1⁺CCR4⁻ T[r1]
- **Proportional, not private**: every metacluster is found in ≥80% of cancer types; the tumor compartment differs from normal/blood mainly in *proportion* (e.g. terminal Tex median 26.64% of CD8 in ESCA vs 0.15% in MM)[r1]

### peripheral blood (PBMC)
- **Blood-preferring**: naive and Temra of both lineages; TCF7⁺ stem-like Tex and IL7R⁺ Tm sit at the circulating-leaning end[r1]
- **Temra as systemic carrier**: blood Temra dominate the potentially-tumor-reactive compartment in the periphery — see [[potentially_tumor_reactive_t_cell_ptrt_definition]]; the blood Temra partner state in other cohorts is [[cd8_t_temra_cx3cr1]][r2]
- **Blood Treg contrast**: TNFRSF9⁻ (resting) Treg and S1PR1⁺ Treg are the blood-preferring Treg states, opposite [[cd4_t_treg_tnfrsf9_activated_hivep1]][r1]

### tumor / immune-typed substates (C1–C8)
- **Tex^hi Trm^lo (C1–C2)**: terminal Tex-high tumors, split by TNFRSF9⁺ Treg burden — C1 highest (nearly half of ESCA and NPC), C2 lower (>half of melanomas) → see [[t_cell_immunotype_c1_c8_tex_trm_axis]][r1]
- **Tex^lo Trm^hi (C3–C8)**: Trm-high tumors with sub-variants C4 (Tc17/Th17-enriched, BCC/HCC), C5 (low TNFRSF9⁺ Treg), C6 (Temra-enriched), C7 (naive), C8 (naive-enriched); THCA and UCEC enrich C3[r1]
- **Clinical readout**: Tex^lo Trm^hi carries **pan-cancer HR = 0.66 (0.49–0.88), p = 0.0048** after age/gender/stage adjustment, and is enriched in melanoma anti-PD-1 responders (Fisher P = 0.025)[r1]

## Annotation Pitfalls

- **Metacluster, minicluster, cluster**: the atlas has three nested levels. "Miniclusters" are the overclustered units used for batch correction; the 17 CD8⁺/24 CD4⁺ **metaclusters** are the shared vocabulary — do not compare a minicluster label with a metacluster label (see [[harmony_minicluster_batch_integration]])[r1]
- **Compartment denominators**: composition statistics are computed on **treatment-naive** patients only — CD8 blood n=46 / normal n=82 / tumor n=197; CD4 blood n=15 / normal n=51 / tumor n=163. CD4 blood is very thin (n=15) and CD4 blood-vs-tissue claims are correspondingly weaker[r1]
- **The atlas is a re-integration, not a new cohort**: **46.4%** of profiles are newly generated and the remainder curated from published datasets; batch, platform and cell-selection differences across the 21 source cohorts remain a residual confounder even after Harmony (see [[harmony_minicluster_batch_integration]])[r1]
- **ISG⁺ states are an activation overlay**: [[cd8_t_isg15]] (CD8.c15), ISG⁺ Th and ISG⁺ Treg are mixtures of underlying Tem/Trm and other states in an IFN-responsive program; they must not be read as separate differentiation branches[r1]
- **Tumor-reactivity is a TCR-sharing proxy**: "potentially tumor-reactive" (pTRT) means clonotype sharing with expanded TILs plus high TCR signalling/proliferation — no antigen-specificity assay was performed (see [[potentially_tumor_reactive_t_cell_ptrt_definition]])[r1]
- **Cancer-type composition dominance**: because cancer type explains ~13% of composition variance while clinical variables do not associate tightly, any cross-cancer metacluster comparison must be conditioned on cancer type before attributing a difference to biology[r1]
- **Tissue-preference is an odds ratio, not an absolute abundance**: the "tumor-enriched OR > 1.5" calls contrast tumor with adjacent normal *within the same patients*, so states that are simply absent from normal (e.g. terminal Tex) inflate the OR (example: [[cd8_t_exhausted_layn]])[r1]
- **TCR coverage is partial**: paired TCR exists for **168,901 cells / 92,533 clonotypes / 87 donors / 15 cancer types**; the 21-cancer-type composition frame and the 15-cancer-type clonality frame are different denominators[r1]
- **Treg ↔ conventional conversion is cancer-restricted**: TNFRSF9⁺ Treg shares clonotypes with CCR6⁺ Th17 and TFH/Th1 in B cell lymphoma, and with TFH in UCEC/PACA — but there is **no global Treg induction** from conventional Th. Do not generalize the observation to a pan-cancer mechanism[r1]
- **LD vs bulk validation is asymmetric**: tumor-intrinsic correlates ([[tmb_bmi_fat1_tcell_composition_correlates]]) are validated in TCGA bulk, but the single-cell composition frame itself is not transferable[r1]
- **Chromatin layer is a single-cohort overlay**: TF-motif accessibility comes from a **reanalysis of BCC scATAC-seq**, not from the pan-cancer single-cell cohort; TF activity for the rest of the atlas is inferred from SCENIC regulon specificity, not measured[r1]
- **Metacluster labels are paper-internal** (`CD8.c12`, `CD4.c17`, `CD4.c20`): anchor identity on the marker panel, never on the cluster string; the original labels are kept in the child pages' `aliases`[r1]

## References

- [r1] Zheng, L., et al. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science. 10.1126/science.abe6474 | year: 2021 | if: 44.7 | weight: 42.2
- [r2] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- **Cohort design in one line**: 397,810 T cells · 316 donors · 21 cancer types · 3 compartments (tumor / adjacent normal / blood) · 46.4% newly sequenced + published datasets · minicluster + Harmony → 17 CD8⁺ / 24 CD4⁺ metaclusters · paired TCR 168,901 cells / 92,533 clonotypes / 87 donors / 15 cancers (53.9% of TCR-reconstructed cells clonal, 14,631 expanded clonotypes)[r1]
- **Analytic stack**: STARTRAC (expansion, migration, pTrans indices), Monocle3 + RNA velocity + diffusion maps for trajectories, SCENIC for regulon specificity, NicheNet for ligand–target inference, BCC scATAC-seq reanalysis — all documented in [[harmony_minicluster_batch_integration]][r1]
- **Knowledge produced by this atlas** (each with its own page): the two-path exhaustion trajectory [[cd8_exhaustion_two_path_trajectory]]; the 18-TF shared exhaustion module and its niche ligands [[exhaustion_shared_module_tf_igf_niche]]; the C1–C8 immune typing and survival/ICB axis [[t_cell_immunotype_c1_c8_tex_trm_axis]]; tumor-intrinsic and systemic correlates [[tmb_bmi_fat1_tcell_composition_correlates]]; the pTRT definition [[potentially_tumor_reactive_t_cell_ptrt_definition]]
- **Adjacent existing pages** for the same biological concepts from other pan-cancer cohorts: [[cd8_t_exhausted_layn]] (terminal Tex, LAYN⁺/CXCL13⁺), [[cd8_t_precursor_exhausted_texp]] (GZMK⁺ precursor exhausted), [[cd4_treg_tnfrsf9]] (TNFRSF9⁺ Treg in CRC/LARC/CRLM), [[cd4_t_cxcl13_th1_tfh_mixed]] — see the per-page `Distinguishing` sections for how the Zheng metacluster boundaries differ from those cohorts' cluster definitions
- **CD8 metacluster frequency (pan-cancer, diversity 0.67)**: IL7R⁺ Tm 0.17, Temra 0.17, GZMK⁺ early Tem 0.16, ZNF683⁺CXCR6⁺ Trm 0.15, Tc17 0.08, uncharacterized 0.08, Tn 0.06, ZNF683⁺CXCR6⁻ Tm 0.06, KIR⁺TXK⁺ NK-like 0.06, GZMK⁺ Tem 0.05, ISG⁺ CD8 0.05, terminal Tex 0.04, KIR⁺EOMES⁺ NK-like 0.04, GZMK⁺ Tex 0.02, OXPHOS⁻ Tex 0.02, TCF7⁺ Tex 0.02, NME1⁺ T 0.02; diversity is **tumor > normal > blood** (P < 0.01, two-sided Wilcoxon)[r1]
- **CD4 metacluster vocabulary (diversity 0.76, 25 states)**: Tn, ADSL⁺ Tn, IL7R⁻ Tn, CXCR5⁺ pre-Tfh, IL21⁺ Tfh, IFNG⁺ Tfh/Th1, CCR6⁺ Th17, IL26⁺ Th17, TNFRSF9⁺ Treg, TNFRSF9⁻ Treg, S1PR1⁺ Treg, ISG⁺ Treg, ISG⁺ Th, GZMK⁺ Tem, Temra, CAPG⁺ Tm, CAPG⁺CREM⁻ Tm, TIMP1⁺ Tm, CREM⁺ Tm, CCL5⁺ Tm, AREG⁺ Tm, TNF⁺ T, NME1⁺CCR4⁺ T, NME1⁺CCR4⁻ T[r1]
- **Not yet covered**: whole-tissue spatial validation of the metacluster composition types, and any protein-level (CITE-seq/mIF) layer for this cohort, are absent — this is an scRNA-seq + scTCR-seq atlas with a scATAC reanalysis only[r1]