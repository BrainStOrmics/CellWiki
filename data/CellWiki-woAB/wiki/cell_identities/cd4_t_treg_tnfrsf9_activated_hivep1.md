---
id: cd4_t_treg_tnfrsf9_activated_hivep1
type: cell_identity
granularity: cell_state
title: Activated TNFRSF9+ Regulatory T Cell (HIVEP1 late-phase)
aliases:
- TNFRSF9+ Treg
- CD4.c20
- CD4.c20-TNFRSF9
- activated Treg
- TNFRSF9+ Treg (Zheng)
- HIVEP1+ Treg
cl_id: CL:0000815
parent: cd4_treg
confused_with:
- cd4_treg_tnfrsf9
- cd4_t_ccr8_treg
- cd4_t_tfh_ifng_th1
core_signature:
  rna:
    pos:
    - TNFRSF9
    - TNFRSF4
    - HIVEP1
    - IL15RA
    - CAMK1
    - IGF2R
    - IL21R
    - FOXP3
    neg:
    - CCR7
  chromatin:
    motifs:
    - SOX4
    - HIVEP1
    - IRF4
    - FOXP3
---

# Activated TNFRSF9+ Regulatory T Cell (HIVEP1 late-phase)

> The **most abundant CD4+ T-cell population in tumours** in the Zheng 2021 pan-cancer atlas, and the terminal activated stage of a `TNFRSF9-` resting → `ISG+` → `TNFRSF9+` Treg trajectory. Its distinguishing feature is a **late activation transcriptional program run by HIVEP1**, layered on top of the canonical Treg `FOXP3`/`BATF` core.

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, minicluster + Harmony, 397,810 T cells / 316 donors / 21 cancer types): +TNFRSF9[r1], +TNFRSF4[r1], +HIVEP1[r1], +CAMK1[r1], +IGF2R[r1], +IL15RA[r1], +IFNAR2[r1], +TOP1[r1], +TGIF2[r1], +SELL[r1], +BCL3[r1], +ID3[r1], +IL21R[r1], +VDR[r1], -CCR7[r1]
- **Cluster label**: `CD4.c20` within the 24-metacluster CD4 vocabulary; the identity `id` drops the cluster index and the original label is kept in `aliases`[r1]
- **Abundance and tissue preference**: the **most abundant CD4 population in tumours**, and **significantly lower in blood and normal tissue (P<0.01)** — i.e. tumour-preferring (OR>1.5 class), the clearest tumour-compartment CD4 state in the atlas[r1]
- **Position in the Treg trajectory**: the atlas resolves a conserved Treg trajectory **`TNFRSF9-` (resting) → `ISG+` Treg (interferon-responsive intermediate) → `TNFRSF9+` (activated)**, and reports this ordering as conserved across cancers. TNFRSF9+ Treg is the trajectory terminus[r1]
- **`HIVEP1` is the late-phase master TF**: HIVEP1 is inferred as master regulator of **143 target genes** acting in the **late activation phase**, whereas **FOXP3 and BATF operate in the early phase** — so the `TNFRSF9+` state is not "more FOXP3" but "FOXP3/BATF plus a distinct HIVEP1-driven program"[r1]
- **Top regulons (SCENIC, effect size)**: `SOX4(+) 0.63`, `HIVEP1(+) 0.58`, `IRF4(+) 0.55`, `FOXP3(+) 0.51`, `POU2F2(+) 0.48`, `BACH1(+) 0.46`, `HLF(+) 0.43`, `BATF(+) 0.41`, `KDM5B(+) 0.38`, `NFAT5(+) 0.35`[r1]
- **Shared exhaustion module**: HIVEP1 is one of the **18 TFs shared among terminal Tex, IFNG+ Tfh/Th1, and TNFRSF9+ Treg** (325 shared genes overall) — see [[exhaustion_shared_module_tf_igf_niche]][r1]
- **Potentially tumour-reactive (pTRT)**: TNFRSF9+ Treg is, together with CD8+ terminal Tex, one of the **two most pTRT-enriched states** in the atlas — its clonotypes are shared with expanded tumour-infiltrating clonotypes and carry high TCR-signalling/proliferation signatures. Its clonal ancestry traces to ZNF683+ Trm / GZMK+ Tex clonotypes for the CD8 side[r1]
- **NicheNet input**: `IFNB1` is the top inferred shared ligand for the Treg/Tex/TFH-Th1 axis, and `TGFB1` the top candidate inducer of the shared Tex/TFH-Th1 program — the TNFRSF9+ Treg sits inside that ligand-receptor niche[r1]
- **Immunotyping role**: CD4.c20 (TNFRSF9+ Treg) contributes ~0.35 of the CD4 compartment in the **C1 and C2** tumour immune types — C1 is defined as high terminal Tex **+ the highest TNFRSF9+ Treg** (nearly half of ESCA and NPC tumours), C2 as high terminal Tex with lower TNFRSF9+ Treg (>half of melanomas). See [[t_cell_immunotype_c1_c8_tex_trm_axis]][r1]
- **Genetic correlate — `FAT1`**: `FAT1` mutation positively associates with TNFRSF9+ Treg frequency (**estimate 14.0, 95% CI 2.2–25.7, adjusted R²=0.26, P=0.02**), hypothesized to act via FAT1–Hippo–YAP1 dysfunction. See [[tmb_bmi_fat1_tcell_composition_correlates]][r1]
- **Treg ↔ conventional conversion is cancer-restricted**: TNFRSF9+ Treg shares TCRs/transitions with **CCR6+ Th17 and TFH/Th1 in B-cell lymphoma**, and with **TFH in UCEC and PACA**; by contrast there is no global conventional-Th → Treg induction[r1]
- **Correlated modules**: TNFRSF9+ Treg belongs to the module comprising the four Tex metaclusters + IFNG+ Tfh/Th1 + TNFRSF9+ Treg, and is **negatively correlated** with ZNF683+ Trm and GZMK+ Tem[r1]

## Distinguishing

- **vs [[cd4_t_treg_tnfrsf9]] (the prior-atlas TNFRSF9+ Treg page)**: the same nominal marker but a different definitional anchor. The Zheng 2021 state is defined by the **HIVEP1 late-activation program plus the TNFRSF9+/TNFRSF4+/IL21R+/VDR+ signature**, and by its position as the terminus of the `TNFRSF9-` → `ISG+` → `TNFRSF9+` trajectory; frequency and tissue-preference claims in this page are specific to the 21-cancer Zheng cohort[r1].
- **vs [[cd4_t_ccr8_treg]]**: CCR8 is a tumour-Treg marker in other cohorts; `CCR8` is **not** among the reported discriminating signature of CD4.c20 in this atlas — the anchor here is `TNFRSF9`/`TNFRSF4` + `HIVEP1`. Do not assume the two tumour-Treg definitions are interchangeable[r1].
- **vs [[cd4_treg]] (Treg lineage)**: this is a `cell_state` child of the Treg lineage; the parent's `FOXP3`/`IL2RA`/`CTLA4` core is retained, the discriminator is the activated late-phase program[r1].
- **vs `TNFRSF9-` Treg / `ISG+` Treg**: the resting Treg precedes the ISG+ intermediate, which precedes this activated terminus. The ISG+ Treg is highest in PACA, LC, OV, ESCA, BRCA, THCA, HCC and STAD — i.e. the intermediate is not simply a low-frequency version of the terminus[r1].
- **vs [[cd4_t_tfh_ifng_th1]]**: TFH/Th1 shares the 18-TF module and the Tex-side correlation structure with TNFRSF9+ Treg, but is defined by `CXCR5`→`IL21`→`IFNG` progression with a `TP73`-specific regulon and is the TMB correlate; TNFRSF9+ Treg is `FOXP3+`/`TNFRSF9+` and carries the `FAT1` association instead[r1].
- **vs CD8+ exhaustion states**: sharing the 18-TF module with terminal Tex does **not** make this a CD8 state — gate on `CD4`/`FOXP3` before transferring exhaustion labels[r1].

## Annotation Pitfalls

- **`TNFRSF9` (4-1BB) is also a CD8 activation/exhaustion marker**: `TNFRSF9` is a pan-Tex marker on the CD8 side in this same atlas. A `TNFRSF9+` gate without `CD4`/`FOXP3` will pull in terminal Tex, so the Treg call requires the lineage gate first[r1].
- **The activated state is not "FOXP3-higher"**: HIVEP1, not FOXP3, drives the late activation phase (143 targets); FOXP3/BATF are early-phase. Sorting on FOXP3 intensity will not separate TNFRSF9+ from TNFRSF9- Treg[r1].
- **Frequency comparisons must be compartment-matched**: the claim "most abundant CD4 population in tumours, significantly lower in blood and normal (P<0.01)" is a **three-compartment** comparison at the metacluster level. Per-sample proportions need the same denominator (CD4+ T cells) and are confounded by cancer-type composition (cancer type alone explains ~13% of compositional variance)[r1].
- **HIVEP1 activity is regulon-inferred, not measured**: `HIVEP1` regulon weight comes from SCENIC on scRNA; no chromatin evidence for HIVEP1 motifs is presented in the BCC scATAC reanalysis (which instead matched TOX accessibility to NR5A2/ETV1/ARID5B motifs). Treat HIVEP1 as a computational master-regulator candidate[r1].
- **The `FAT1` association is a mutation-frequency regression, not a mechanism**: estimate 14.0 with a wide CI (2.2–25.7) in a modest cohort; the FAT1–Hippo–YAP1 link is a stated hypothesis. It should not be reported as a validated causal axis[r1].
- **Trajectory direction is pseudotime-inferred**: the conserved `TNFRSF9-` → `ISG+` → `TNFRSF9+` ordering comes from trajectory inference on snapshot data; the ISG+ intermediate sits between two states but is not proven to be a transitional cell[r1].
- **Treg ↔ conventional-T conversion is cancer-type-restricted**: TCR sharing with Th17/TFH is reported only in specific cancers (B-cell lymphoma, UCEC, PACA). Reporting it as a general phenomenon overstates the data[r1].
- **CD4.c20's `SELL` positivity is counter-intuitive**: despite being a tumour-enriched activated state, the signature includes `SELL` (CD62L); do not use `SELL` to exclude activation, and do not use it alone to call a naive Treg[r1].
- **Do not conflate C1 vs C2**: both C1 and C2 are terminal-Tex-high; the discriminator between them is precisely the TNFRSF9+ Treg level. The immunotype label must be assigned with the Treg axis, not the Tex axis alone[r1].
- **`IL21R` positivity does not make this a Tfh cell**: the signature includes `IL21R`, and TNFRSF9+ Treg transitions with TFH/Th1 in UCEC/PACA, but the `CXCR5`/`IL21` funnel belongs to the Tfh side[r1].

## References

- [r1] Zheng, L., et al. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science. 10.1126/science.abe6474 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- Child state of [[cd4_treg]]; the **activated, tumour-resident Treg terminus** of [[pan_cancer_t_cell_atlas_zheng2021]].
- Companion states of the same atlas: [[cd4_t_tfh_ifng_th1]], [[cd4_t_cxcl13_th1_tfh_mixed]], [[cd8_t_exhausted_layn]], [[cd8_t_trm_znf683]], [[cd8_t_nme1_hyperproliferative]].
- Upstream intermediate in the Treg trajectory: the `ISG+` Treg metacluster (unresolved in this KB).
- Related programs: [[exhaustion_shared_module_tf_igf_niche]], [[tmb_bmi_fat1_tcell_composition_correlates]], [[t_cell_immunotype_c1_c8_tex_trm_axis]], [[potentially_tumor_reactive_t_cell_ptrt_definition]].
- Overlapping prior-cohort page: [[cd4_treg_tnfrsf9]] — see Distinguishing for the definitional difference; both are retained.