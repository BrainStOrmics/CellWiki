## Dossier: Temporal Single-Cell Tracing of Precursor Exhausted T Cells in NSCLC under Anti-PD-1

### 1. Study Design & Scope
Liu et al. (2021, *Nature Cancer*) profiled **47 tumor biopsies from 36 NSCLC patients** treated with anti-PD-1 + chemotherapy using droplet **5′ scRNA-seq + paired scTCR-seq** (135,391 T cells; 43,713 clonotypes; 75,735 CD4⁺ / 59,656 CD8⁺). The cohort is stratified into:
- **33 treatment-naïve** biopsies (baseline),
- **9 site-matched post-treatment responsive** biopsies (from 8 tumors),
- **5 post-treatment nonresponsive** biopsies.

13/14 post-treatment biopsies derive from primary lung (n=7) or lymph-node metastases (n=6), with Tex subsets captured equivalently at both sites. Complementary modalities: **bulk TCR-seq on matched pre/post blood** (P010, P013, P019, P030), **scRNA+scTCR on post-treatment P019 blood** (8,433 cells), **IHC / multicolor IHC** (CD8A/CXCL13/TIM3) on 4 naïve + 3 on-treatment responsive biopsies, plus external validation in BCC, SCC, melanoma, liver cancer, and mouse LCMV datasets. Analytical extras: **MetaCell in silico FACS**, **RNA velocity on diffusion maps**, permutation testing for CXCL13 dropout.

Authors' caveats: Tex used as a proxy for tumor-reactive cells (no direct in vitro specificity validation); small, consecutive-biopsy cohort; conclusions largely transcriptomic; trafficking direction into tumor inferred rather than proven; CXCL13 subject to dropout (mitigated by metacells/permutation).

### 2. CD4⁺ Compartment
Nine CD4⁺ clusters. **Tregs (FOXP3⁺)** slightly decrease post-treatment in responsive tumors but rise in nonresponsive vs responsive post-treatment. An **activated 4-1BB⁺ (TNFRSF9-high) Treg** subset is enriched pretreatment and in nonresponse, upregulates **IL1R2, REL, LAYN**, and correlates with poor prognosis in TCGA LUAD. **Th1-like CXCL13⁺ CD4⁺ cells** increase post-treatment in responsive tumors, carry markedly more expanded clonotypes (clone size >2) in responsive vs nonresponsive, and are enriched in external post-treatment responsive BCC data. Contraction of CD4⁺/Th1 changes tracks with tumor rejection.

### 3. CD8⁺ Compartment
Three broad groups: **terminal Tex** (PDCD1/CTLA4/HAVCR2-high, ENTPD1/ITGAE⁺, tumor-reactive signatures, highest exhaustion score), **non-exhausted CD8⁺** (low coinhibitory molecules), and **proliferative CD8⁺** (contains Texp by in silico FACS plus proliferative Tex). CD8⁺ T cells are more abundant in responsive tumors; scRNA-seq CD8 proportions correlate with IHC (n=7).

#### Tex/Texp Substates
Using TCR-based selection (terminal Tex + non-exhausted cells sharing TCR with terminal Tex; 20 tumors with Tex >100 cells), four transcriptionally distinct states emerge:

| State | Defining Markers | Notes |
|---|---|---|
| **Texp1** | GZMK⁺ NR4A2⁻, coinhibitory-lo | Most "circulating-like," least tissue-resident; closest to mouse Tex_prog2 / Beltra intermediate Tex |
| **Texp2** | GZMK⁺ NR4A2⁺ | Intermediate/transitory Tex signature; intermediate tissue residency |
| **Terminal Tex** | PDCD1/CTLA4/HAVCR2-high, ENTPD1, ITGAE, CXCL13 | Highest residency; irreversible endpoint |
| **Proliferative Tex** | Cell-cycle program | Includes proliferative Texp within pretreatment tumors |

RNA velocity + GSEA support a **one-directional trajectory Texp1 → Texp2 → terminal Tex**; no evidence of terminal Tex reprogramming to Texp (consistent with epigenetic stability). Tissue-residency vs circulating signature gradient increases Texp1 < Texp2 < terminal Tex.

### 4. CXCL13 as Treatment-Dependent Exhaustion Readout
CXCL13 is highly and exclusively expressed in Tex (terminal Tex + Texp) versus Tex-irrelevant CD8⁺ (n=20). **Texp CXCL13 is high only post-treatment**, low pretreatment (33 pretreatment vs 9 post-rx responsive vs 5 post-rx nonresponsive biopsies). Exhaustion score correlates with CXCL13 across metacells in pretreatment NSCLC (P < 2.2×10⁻¹⁶). In treatment-naïve external datasets, CXCL13 is restricted to terminal Tex and absent/low in Texp, and rare in peripheral Tex-TCR-sharing Texp (P019 blood), indicating CXCL13 induction requires the TME context (concurrent TCR + TGFβ signaling). Interpretation: **CXCL13⁺ Texp post-treatment may reflect blocked transition to terminal Tex**, not a distinct lineage.

### 5. Response-Associated Dynamics
- Responsive tumors: post-treatment Tex enriched for **Texp**; pretreatment Tex mostly terminal (reproduced in 6/8 responsive tumors; P029 excluded, Tex <30).
- Post-treatment Tex in responsive tumors show **lower exhaustion signatures**; nonresponsive show higher.
- Terminal Tex proportion changes are **bidirectional**: increases in responsive tumors with low baseline terminal Tex; decreases where baseline terminal Tex is high.
- Tex cells are more clonally expanded than Tex-irrelevant (STARTRAC); Tex-irrelevant clusters not consistently expanded post-treatment → **Tex is the PD-1-responsive compartment**.
- In silico FACS (metacell CXCL13 × exhaustion score): NSCLC and melanoma show CXCL13⁺ Texp expansion post-treatment in responsive (near-absent in nonresponsive melanoma); BCC/SCC show terminal Tex expansion with **no CXCL13⁺ Texp detected** (interpreted as greater TME immunosuppression).
- IHC confirmation: **CXCL13⁺ Texp = CD8A⁺CXCL13⁺TIM3⁻**; **terminal Tex = CD8A⁺CXCL13⁺TIM3⁺**; CXCL13⁺ Texp more abundant after treatment.

### 6. Origin of Texp — Clonal Revival
Three candidate modes were tested: (1) terminal Tex reprogramming — **rejected** (RNA velocity one-directional; epigenetic stability); (2) local expansion of pre-existing Texp; (3) peripheral replenishment.
- **Local expansion**: 62.2% of post-treatment Tex carry clonotypes also present pretreatment in the same tumor; **re-emerged clonotypes (n=152)** are significantly larger than pretreatment-specific (n=98) or post-specific (n=159).
- **Clonal revival**: bulk TCR-seq blood–tumor overlap (P010/P013/P019/P030) shows clone size correlation between blood and tumor; **87% of new tumor Tex clonotypes appear only in post-treatment blood**; **63% of re-emerged clonotypes also appear only in post-treatment blood**, often large in pretreatment tumor — indicating peripheral activation/expansion of tumor-reactive clones.
- P019 post-treatment blood scRNA+scTCR: **14 peripheral CD8⁺ T cells share TCR with intratumoral Tex** (peripheral Texp) but do **not** express CXCL13 (permutation test vs intratumoral Texp, n=1,000) → supports trafficking *into* tumor (direction not directly proven).
- Combined NSCLC + BCC + SCC: **frequency of re-emerged Tex clones increases monotonically with pretreatment Tex clone number** — BCC (low baseline) is clonal-replacement-dominant, NSCLC "hot tumors" have many pre-existing clones.
- Authors propose **"clonal revival"**, extending the earlier "clonal replacement" concept to include replenishment of both new and pre-existing clonotypes from periphery.

### 7. Niche & Mechanistic Synthesis
CXCL13 from Tex/Texp is proposed to recruit immune cells and drive **tertiary lymphoid structure** formation. Anti-PD-1 is proposed to act by **blocking the Texp→terminal Tex transition** while permitting CXCL13 expression; Texp accumulate via local expansion plus peripheral replenishment. The peripheral Texp pool feeds the tumor; lymphoid organs are suggested as an additional untested source.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "nsclc_anti_pd1_temporal_tracing_liu2021",
    "action": "create",
    "title": "NSCLC Anti-PD-1 + Chemotherapy Temporal scRNA/scTCR Cohort (Liu 2021; 47 biopsies, 36 patients)",
    "cl_id": null,
    "parent": null,
    "notes": "Paired pre/post tumor biopsies (33 treatment-naive, 9 post-treatment responsive, 5 post-treatment nonresponsive), matched blood bulk TCR-seq and P019 post-treatment blood scRNA+scTCR; external BCC/SCC/melanoma/liver cancer and mouse LCMV reanalysis; IHC CD8A/CXCL13/TIM3 confirmation."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_precursor_exhausted_texp",
    "action": "update",
    "title": "Precursor Exhausted CD8+ T Cell (Texp, GZMK+/NR4A2+)",
    "cl_id": "CL:0002056",
    "parent": "cd8_t_cell",
    "notes": "Liu 2021 splits Texp into Texp1 (GZMK+ NR4A2-, most circulating-like) and Texp2 (GZMK+ NR4A2+); both have low coinhibitory molecules; post-treatment CXCL13 induction in Texp requires TME context (TCR + TGFb signaling); residency gradient Texp1 < Texp2 < terminal Tex."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_exhausted_layn",
    "action": "update",
    "title": "Terminally Exhausted CD8+ T Cell (LAYN+/CXCL13+)",
    "cl_id": "CL:0002054",
    "parent": "cd8_t_cell",
    "notes": "Liu 2021: PDCD1/CTLA4/HAVCR2-high, ENTPD1/ITGAE+ tumor-reactive signature; highest tissue-residency and exhaustion score; irreversible endpoint in Texp1->Texp2->terminal Tex trajectory; IHC phenotype CD8A+CXCL13+TIM3+; CXCL13 constitutively expressed in treatment-naive disease."
  },
  {
    "type": "cell_identity",
    "id": "cd4_treg_tnfrsf9",
    "action": "update",
    "title": "Activated 4-1BB+ Regulatory T Cell (TNFRSF9+ Treg)",
    "cl_id": "CL:0000815",
    "parent": "cd4_treg",
    "notes": "Liu 2021: enriched in pretreatment and post-treatment nonresponsive NSCLC; upregulates IL1R2, REL, LAYN; associated with poor prognosis in TCGA LUAD; total Treg fraction increases in nonresponse post-treatment."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_texp1_gzmk_nr4a2_neg",
    "action": "create",
    "title": "Texp1: GZMK+ NR4A2- Precursor Exhausted CD8+ T Cell (Circulating-Like)",
    "cl_id": null,
    "parent": "cd8_t_precursor_exhausted_texp",
    "notes": "Liu 2021 Tex state; low coinhibitory molecules, GZMK-high, NR4A2-negative; strongest similarity to mouse Tex_prog2 / intermediate Tex (Beltra) and transitory Tex (Hudson); most 'circulating-like', least tissue-resident; pretreatment CXCL13-low; origin state of Texp1->Texp2->terminal Tex trajectory."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_texp2_gzmk_nr4a2_pos",
    "action": "create",
    "title": "Texp2: GZMK+ NR4A2+ Intermediate Precursor Exhausted CD8+ T Cell",
    "cl_id": null,
    "parent": "cd8_t_precursor_exhausted_texp",
    "notes": "Liu 2021 Tex state; GZMK high with NR4A2 positive; intermediate/transitory Tex signature; intermediate tissue residency between Texp1 and terminal Tex; CXCL13 induced post-treatment in the TME."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_tex_proliferative",
    "action": "create",
    "title": "Proliferative Exhausted CD8+ T Cell (Proliferative Tex)",
    "cl_id": null,
    "parent": "cd8_t_exhausted_layn",
    "notes": "Liu 2021: Tex state defined by proliferation gene program; includes proliferative Texp (progenitor-like) within pretreatment tumors; captured in the proliferative CD8+ broad group alongside Texp."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_th1_cxcl13",
    "action": "create",
    "title": "CXCL13+ Th1-Like CD4+ T Cell",
    "cl_id": "CL:0000545",
    "parent": "cd4_t_cell",
    "notes": "Liu 2021: expands post-treatment in responsive NSCLC tumors; markedly more expanded clonotypes (clone size >2) in responsive vs nonresponsive; enriched in external post-treatment responsive BCC data; IFN-g/Th1 program, FOXP3-negative; proposed to support antitumor immunity and tumor rejection."
  },
  {
    "type": "assay",
    "id": "tcr_clonotype_tracing_shared_clonotypes",
    "action": "create",
    "title": "Paired scTCR-seq Clonotype Tracing (Shared-Clonotype Discovery Across Sites & Timepoints)",
    "cl_id": null,
    "parent": null,
    "notes": "Liu 2021 method: paired TCRa/b clonotypes across pre/post tumor biopsies and matched blood (bulk TCR-seq + scRNA+scTCR) to define re-emerged, pretreatment-specific, post-specific and blood-overlapping clonotypes; STARTRAC clonal expansion metrics; 56.6% of 135,391 T cells carried productive paired TCR; 43,713 clonotypes."
  },
  {
    "type": "assays",
    "id": "metacell_in_silico_facs",
    "action": "create",
    "title": "MetaCell In Silico FACS (Metacell-Based 2D Marker Gating, CXCL13 vs Exhaustion Score)",
    "cl_id": null,
    "parent": null,
    "notes": "Liu 2021 analytical method: MetaCell aggregation of scRNA-seq followed by FACS-like 2D gating on CXCL13 x exhaustion score to compare CXCL13+ Texp across NSCLC, melanoma, BCC, SCC and to mitigate CXCL13 dropout."
  },
  {
    "type": "feature",
    "id": "clonal_revival_peripheral_replenishment",
    "action": "create",
    "title": "Clonal Revival (Peripheral Replenishment of New and Pre-Existing Tex Clonotypes)",
    "cl_id": null,
    "parent": null,
    "notes": "Liu 2021: 87% of new tumor Tex clonotypes and 63% of re-emerged clonotypes detected only in post-treatment blood; clone size correlates blood-tumor; 62.2% of post-treatment Tex share clonotypes with pretreatment tumor of same patient; re-emerged clones (n=152) larger than pretreatment-specific (n=98) or post-specific (n=159); frequency of re-emerged clones increases monotonically with pretreatment Tex clone number (BCC replacement-dominant vs NSCLC hot tumors); extends 'clonal replacement' concept."
  },
  {
    "type": "feature",
    "id": "texp_to_terminal_tex_blocked_transition_checkpoint",
    "action": "create",
    "title": "Texp1 -> Texp2 -> Terminal Tex Unidirectional Trajectory & Anti-PD-1 Blocked Transition Model",
    "cl_id": null,
    "parent": null,
    "notes": "Liu 2021: RNA velocity + GSEA support one-directional Texp1->Texp2->terminal Tex; no evidence of terminal Tex reprogramming to Texp (epigenetic stability); anti-PD-1 proposed to block Texp->terminal Tex transition while permitting CXCL13 expression; terminal Tex proportion changes bidirectionally by baseline Tex level; post-treatment responsive Tex lower exhaustion signatures than nonresponsive."
  },
  {
    "type": "feature",
    "id": "cxcl13_tme_context_dependent_induction",
    "action": "create",
    "title": "CXCL13 Induction Restricted to the Tumor Microenvironment (TME-Context-Dependent Texp Modulation)",
    "cl_id": null,
    "parent": null,
    "notes": "Liu 2021: CXCL13 highly and exclusively expressed in Tex vs Tex-irrelevant CD8; Texp CXCL13 high only post-treatment, low pretreatment; absent in treatment-naive external datasets and in peripheral Tex-TCR-sharing Texp (P019 blood, permutation P vs intratumoral Texp); exhaustion score correlates with CXCL13 across metacells (P<2.2e-16); requires concurrent TCR + TGFb signaling in TME; CXCL13 proposed to recruit immune cells and drive tertiary lymphoid structures."
  },
  {
    "type": "feature",
    "id": "cxcl13_tim3_ihc_texp_terminal_tex_readout",
    "action": "create",
    "title": "CXCL13/TIM3 IHC Readout: CD8A+CXCL13+TIM3- (Texp) vs CD8A+CXCL13+TIM3+ (Terminal Tex)",
    "cl_id": null,
    "parent": null,
    "notes": "Liu 2021 multicolor IHC on 4 treatment-naive and 3 on-treatment responsive NSCLC biopsies; CXCL13+ Texp (TIM3-) more abundant after anti-PD-1 treatment; scRNA-seq CD8 proportion correlates with IHC."
  }
]
```