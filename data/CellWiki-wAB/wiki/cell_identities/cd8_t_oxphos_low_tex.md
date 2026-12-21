---
id: cd8_t_oxphos_low_tex
type: cell_identity
granularity: cell_state
title: OXPHOS-Low Exhausted CD8+ T Cell (OXPHOS- Tex, metabolic-dysfunction Tex state)
aliases:
- CD8.c13
- OXPHOS- Tex
- OXPHOS-low Tex
- metabolic-dysfunction Tex
- OXPHOS low exhausted CD8 T cell
cl_id: CL:0002054
parent: cd8_t_cell
confused_with:
- cd8_t_exhausted_layn
- cd8_t_gzmk_tex_transitional
- cd8_t_tcf7_stem_like_tex
- cd8_t_tm_gpr183
core_signature:
  rna:
    pos:
    - PDCD1
    - TOX
    - TIGIT
    - CTLA4
    - TNFRSF9
    lo:
    - OXPHOS_gene_set
    neg:
    - CD4
---

# OXPHOS-Low Exhausted CD8+ T Cell (OXPHOS- Tex, metabolic-dysfunction Tex state)

> A rare, tumor-preferring exhausted CD8+ state (`CD8.c13` in Zheng 2021) whose defining lesion is **metabolic**: low oxidative-phosphorylation transcriptional activity on an otherwise `PDCD1`/`TOX`/`TIGIT`/`CTLA4` exhausted backbone, with moderate proliferation but low clonal expansion.

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, 397,810 T cells, 316 donors, 21 cancer types; minicluster + Harmony): +PDCD1[r1], +TOX[r1], +TIGIT[r1], +CTLA4[r1], +TNFRSF9[r1], `lo:` the oxidative-phosphorylation gene set[r1], -CD4[r1]
- **Cluster label**: `CD8.c13` within the 17 CD8+ metaclusters; the identity `id` drops the cluster prefix, the original label stays in `aliases`[r1]
- **Pan-cancer frequency**: **~0.02** of CD8+ T cells (Shannon diversity of the CD8 compartment 0.67)[r1]
- **Tissue preference**: **tumor-enriched (OR > 1.5)**, together with the other three Tex states and with ISG+ CD8+ T[r1]
- **Metabolic profile**: the state is defined by **low OXPHOS activity** rather than by a single marker — the pan-Tex surface (`TOX/TIGIT/CTLA4/TNFRSF9`) is intact, the metabolic axis is the discriminator[r1]
- **Expansion / proliferation**: **moderate proliferation with low expansion** — alongside [[cd4_t_treg_tnfrsf9_activated_hivep1]], one of the two states reported in this combination; the hyper-proliferative outlier of the atlas is [[cd8_t_nme1_hyperproliferative]] (~0.48 proliferation index) with only moderate expansion[r1]
- **Trajectory position**: enters the terminal pool only weakly — **pTrans 0.08 to terminal Tex**, the second-lowest of the four Tex states (GZMK+ Tex 0.32, TCF7+ Tex 0.055); it is therefore a **side** exhaustion axis rather than the main road — see [[cd8_exhaustion_two_path_trajectory]][r1]
- **Module correlations**: member of the four-Tex correlated module (with [[cd4_t_tfh_ifng_th1]] and [[cd4_t_treg_tnfrsf9_activated_hivep1]], 325 shared genes / 18 shared TFs) — see [[exhaustion_shared_module_tf_igf_niche]]; the module sits within the Tex^hi Trm^lo immune-type pole of [[t_cell_immunotype_c1_c8_tex_trm_axis]][r1]
- **Regulatory frame**: the pan-Tex universal TFs (`RBPJ`, `TOX`, `ZBED2`, `TOX2`, `VDR`, `BATF`, `IKZF4`, `PRDM1`) apply across the Tex compartment, with `TOX` significant in every cancer type; the terminal-specific regulons (NR5A2, SOX4, ETV1, IRF5, ARID5B …) describe the terminal endpoint rather than this state[r1]
- **Statistical caveat**: cancer type dominates composition variance (PVE ≈ 13%), and age, gender and clinical stage show no tight association with the CD8 compartment composition[r1]

## Distinguishing

- **vs [[cd8_t_exhausted_layn]]**: terminal Tex is `ENTPD1+` with retained `IFNG`/`GZMB` and is the sink that receives most of the flux (GZMK+ Tex 0.32); OXPHOS− Tex is downstream-shared `PDCD1`/`TOX` but only contributes 0.08 pTrans and lacks the terminal `ENTPD1` anchor[r1].
- **vs [[cd8_t_gzmk_tex_transitional]]**: GZMK+ Tex retains `GZMK` and is the quantitative bridge; OXPHOS− Tex is defined by the metabolic axis and is a minor feeder[r1].
- **vs [[cd8_t_tcf7_stem_like_tex]]**: the TCF7+ stem-like Tex is `+TCF7/+CCR7/+SELL` with `lo:HAVCR2/LAG3` and a strong linkage to [[cd8_t_nme1_hyperproliferative]]; OXPHOS− Tex is a `TCF7`-low, metabolically compromised state[r1].
- **vs [[cd8_t_exhausted_layn]]**: LAYN+ Tex is anchored on `LAYN/CXCL13/ENTPD1/HAVCR2`; the discriminant here is the OXPHOS-low program, not the canonical exhaustion markers (which are shared)[r1].
- **vs [[cd8_t_tm_gpr183]] / [[cd8_t_temra_cx3cr1]]**: those blood memory/Temra states are not tumor-enriched and are not exhausted; residency/effector programs differ[r1].
- **Metabolic state ≠ clonotype size**: this state combines moderate proliferation with **low** expansion, so neither the proliferation index nor the expansion index alone identifies it — report both[r1].

## Annotation Pitfalls

- **OXPHOS scoring is a gene-set readout**: "OXPHOS−" is defined by the oxidative-phosphorylation transcriptional signature score, which is sensitive to the gene set used (and to mitochondrial-ribosomal contamination); it is not a flux measurement, no protein or Seahorse validation was performed[r1].
- **Metabolic scores are confounded with dissociation stress**: tumor dissociation and ischemic time suppress mitochondrial/OXPHOS transcripts; a low OXPHOS score in a tumor-enriched state can partly reflect tissue handling rather than intrinsic metabolic failure[r1].
- **Rare state, thin evidence**: at ~0.02 pan-cancer frequency the per-cancer frequency estimates for `CD8.c13` are noisy, and the reported phenotype comes from pooled pan-cancer metaclusters (shared by ≥80% of cancer types) rather than from a dedicated per-cohort analysis[r1].
- **Trajectory role is inferred**: the low pTrans (0.08) is a STARTRAC transition-preference statistic from cross-sectional data — "side axis" is a hypothesis about pathway usage, not lineage evidence[r1].
- **Shared module is co-variation**: the four-Tex + TFH/Th1 + TNFRSF9+ Treg module (325 genes, 18 TFs) is a correlation structure over metacluster profiles; membership does not imply shared regulation by any single TF[r1].
- **Moderate proliferation with low expansion** should not be read as "non-proliferative": it contrasts with Temra (<2% tumor proliferation but the highest expansion index) and with the NME1+ outlier (~0.48)[r1].
- **Cluster labels are internal to Zheng 2021** (`CD8.c13`) and must not be treated as a cross-cohort identifier; anchor on the marker/metabolic description with `[r1]`[r1].
- **Composition, not abundance**: frequencies are per-sample composition proportions (treatment-naive: CD8+ from blood n=46, normal n=82, tumor n=197); no absolute counts, no survival association for this state specifically[r1].

## References

- [r1] Zheng, L., Qin, S., Si, W., Wang, A., Xing, B., Gao, R., ... & Zhang, Z. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science, 374(6574), abe6474. 10.1126/science.abe6474 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- Child state of [[cd8_t_cell]]; the **metabolic branch** of the four-state Tex axis of Zheng 2021 — see also [[cd8_t_exhausted_layn]], [[cd8_t_gzmk_tex_transitional]], [[cd8_t_tcf7_stem_like_tex]].
- Low-contributing feeder of [[cd8_exhaustion_two_path_trajectory]] (pTrans 0.08 to terminal Tex).
- Shared program: [[exhaustion_shared_module_tf_igf_niche]]; immune-typing context: [[t_cell_immunotype_c1_c8_tex_trm_axis]]; atlas frame: [[pan_cancer_t_cell_atlas_zheng2021]].
- Proliferation/expansion contrast states: [[cd8_t_nme1_hyperproliferative]], [[cd8_t_temra_cx3cr1]].
- Method: [[harmony_minicluster_batch_integration]].