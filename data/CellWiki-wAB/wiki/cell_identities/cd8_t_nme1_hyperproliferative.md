---
id: cd8_t_nme1_hyperproliferative
type: cell_identity
granularity: cell_state
title: NME1+ Hyper-Proliferative T Cell
aliases:
- NME1+ T
- NME1+ CD8 T cell
- NME1+CCR4+ T
- NME1+CCR4- T
- CD8.c14-NME1
- hyper-proliferative T cell
cl_id: CL:0000625
parent: cd8_t_cell
confused_with:
- cd8_t_tcf7_stem_like_tex
- cd8_t_gzmk_tex_transitional
- cd8_t_cell
core_signature:
  rna:
    pos:
    - NME1
    - MKI67
    - CDK1
    - TOP2A
    - CD8A
    - CD3D
    lo:
    - TCF7
---

# NME1+ Hyper-Proliferative T Cell

> A **cycling state** rather than a lineage: the pan-cancer outlier for proliferation, carrying `NME1` plus a full cell-cycle program on a CD8+ T-cell backbone. Its proliferation index (~0.48) is the highest of any T-cell metacluster in the Zheng 2021 pan-cancer atlas, yet its clonal expansion index is only moderate — a proliferation-without-expansion dissociation.

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, minicluster + Harmony integration, 397,810 T cells / 316 donors / 21 cancer types): +NME1[r1], +CD8A[r1], +CD3D[r1], +CD4 (CD4 counterpart states)[r1]
- **Frequency**: `~0.02` of all CD8+ T cells pan-cancer — among the rarest CD8 metaclusters, alongside `GZMK+ Tex`, `OXPHOS- Tex` and `TCF7+ Tex`[r1]
- **STARTRAC proliferation index**: **~0.48**, the maximum across metaclusters; by comparison the Temra metaclusters sit at ~0.02–0.28 and terminal Tex is intermediate[r1]
- **STARTRAC expansion index**: **moderate** — the clone-expansion signal is far below the proliferation signal. NME1+ T is the clearest case in the atlas of a state that proliferates without being the dominant clonally expanded pool[r1]
- **Tissue comparison**: frequencies are not among the most extreme tumor-preferring states; the dominant tumor preference of the CD8 atlas is carried by the four Tex metaclusters and ISG+ CD8+ T (OR>1.5), whereas CD8 diversity is higher in tumor than normal than blood (P<0.01, two-sided Wilcoxon)[r1]
- **Trajectory context**: NME1+ T shows **strong transition with TCF7+ Tex** in the Pan-cancer trajectory/diffusion analyses, and is proposed as the entry point for a **possible TCF7-independent route to exhaustion** — i.e. proliferation-driven entry into the Tex compartment bypassing the canonical `TCF7+` stem-like gate[r1]
- **CD4 counterparts**: the CD4+ side of the atlas resolves two parallel NME1+ metaclusters, **NME1+CCR4+ T** and **NME1+CCR4- T**, within the 24-metacluster CD4 vocabulary — the NME1/proliferation program is thus not CD8-restricted[r1]
- **Not a TMB correlate**: the only metacluster with a strong TMB association is [[cd4_t_tfh_ifng_th1]] (FDR<0.001, PVE>26.3%); NME1+ T is not part of that correlate set, nor of the IL21+ Tfh/BMI association[r1]
- **Shared modules**: NME1+ T is **not** a member of the correlated transcriptional module comprising the four Tex + IFNG+ Tfh/Th1 + TNFRSF9+ Treg, nor of the three-ISG-metacluster module[r1]
- **Patient stratification**: NME1+ T is not one of the composition drivers used to define the C1–C8 pan-cancer immune types — the C1/C2 axis is carried by terminal Tex and TNFRSF9+ Treg, and the C3–C8 axis by ZNF683+CXCR6+ Trm ([feat: t_cell_immunotype_c1_c8_tex_trm_axis])[r1]
- **`NME1` function caveat**: `NME1` (NM23-H1) is a nucleoside-diphosphate kinase family member with a long-standing metastasis-suppressor literature; in this atlas it is used purely as a **cluster-resolving transcript anchored to cycling cells**, not as a mechanistic claim about metastasis[r1]

## Distinguishing

- **vs [[cd8_t_tcf7_stem_like_tex]]**: both are rare (~0.02) and strongly connected in the transition graph, but the polarity is opposite. TCF7+ Tex is `TCF7-high` with low `HAVCR2`/`LAG3` and lymph-node homing (`CCR7`, `SELL`), plus elevated `TOX`/`PDCD1`/`TIGIT`/`CTLA4`; NME1+ T is a **cycling** state (`MKI67`/`CDK1`/`TOP2A` high) rather than a quiescent stem-like pool[r1].
- **vs [[cd8_t_gzmk_tex_transitional]]**: GZMK+ Tex is the dominant bridge to terminal Tex in the P1 route (pTrans 0.32) and is `GZMK`-anchored; NME1+ T carries no such `GZMK` anchor and its claim to the exhaustion axis rests on **proliferation plus transition with TCF7+ Tex**[r1].
- **vs [[cd8_t_exhausted_layn]]**: terminal Tex is the tumor-enriched exhaustion endpoint with `TOX`/`TIGIT`/`CTLA4`/`TNFRSF9`/`ENTPD1` and retained `IFNG`/`GZMB`; NME1+ T is defined by cell cycle, not by the exhaustion TF/checkpoint module[r1].
- **vs [[cd8_t_cell]] (naive/memory)**: naive/memory retain `TCF7`/`IL7R`/`CCR7` without a cell-cycle program; NME1+ T's call requires the `+NME1` + proliferation signature[r1].
- **vs a generic "proliferating T cell" gate (`MKI67`-only)**: `MKI67`-high cells are scattered across many metaclusters in tumour scRNA-seq; NME1+ T is specifically the metacluster where proliferation *defines* the cluster, so a bare `MKI67` gate will pool cells from Temra, Tex and Treg compartments[r1].
- **Not a CD4-vs-CD8 discriminator**: the CD4 NME1+CCR4+ / NME1+CCR4- states mirror the CD8 state, so requiring `+CD8A`/`-CD4` is necessary before calling this the CD8 identity[r1].

## Annotation Pitfalls

- **`NME1` is a hyper-proliferation proxy, not a lineage marker**: `NME1` expression tracks cycling cells across the CD8 and CD4 lineages. Do not treat `NME1+` as an identity gate without an independent T-lineage gate (`CD3D`, `CD8A`, `-CD4`) and a cell-cycle readout[r1].
- **Disrupted cell-cycle regression removes the cluster**: standard `CellCycleScoring`-based regression (S/G2M) will suppress the very program that defines this metacluster. If cell-cycle regression is applied, NME1+ T cells are redistributed into neighbouring metaclusters and the frequency (~0.02) drops further — the ~0.02 value assumes no explicit cell-cycle removal[r1].
- **Proliferation index ≠ expansion index**: the STARTRAC proliferation and expansion indices are **different statistics** and are reported as discordant for this state (~0.48 proliferation, moderate expansion). Reporting only one of them yields opposite readings ("the most proliferative metacluster" vs "a minor clonal pool"); both must be given together[r1].
- **Proliferation index is a per-cell transcriptional estimate**: STARTRAC proliferation is derived from proliferation marker gene sets on scRNA data, not from clonal dynamics or label retention. It estimates how many cells in a metacluster are cycling, not how fast the compartment turns over[r1].
- **Doublet/ambient risk for cycling clusters**: cycling cells have high RNA content and sit in a transcriptionally distinct pocket, so they preferentially attract doublets and are more sensitive to QC threshold choices; aggressive QC can collapse the state[r1].
- **Rare-state frequency instability**: at ~0.02 of CD8+ T cells, per-cancer-type proportions of NME1+ T are dominated by sampling noise; do not read cancer-type preference off small denominators. The atlas's reported per-cancer permutation p-values for NME1+ T are correspondingly weak[r1].
- **Trajectory edge ≠ causal route**: the "possible TCF7-independent exhaustion route" is a **candidate** proposal from transition/diffusion structure, explicitly hedged in the source. Treat it as a hypothesis, not an established pathway, and do not draw a directed arrow in a figure without labelling it speculative[r1].
- **TCF7+ Tex in this atlas is not the classical stem-like Tex of other cohorts**: the labels overlap with prior atlases by name only; the Zheng TCF7+ Tex is `TCF7-high`, low `HAVCR2`/`LAG3`, and is explicitly described as a *committed* stem-like state — read it on its own page rather than importing the classical definition[r1].
- **Cell-cycle scoring is species- and chemistry-sensitive**: the proliferation index was not re-derived per chemistry; the atlas merges newly generated and curated published datasets (new profiles = 46.4%), whose chemistries and cell-cycle gene-set coverage differ[r1].

## References

- [r1] Zheng, L., et al. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science. 10.1126/science.abe6474 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- Child state of [[cd8_t_cell]]; the **cycling counterpart** of the CD8 compartment of [[pan_cancer_t_cell_atlas_zheng2021]].
- Companion CD8 states of the same 17-metacluster taxonomy: [[cd8_t_exhausted_layn]], [[cd8_t_gzmk_tex_transitional]], [[cd8_t_oxphos_low_tex]], [[cd8_t_tcf7_stem_like_tex]], [[cd8_t_tc17_mait_tcr]], [[cd8_t_trm_znf683]], [[cd8_t_isg15]].
- CD4-side NME1+ counterparts (`NME1+CCR4+ T`, `NME1+CCR4- T`) are unresolved in this KB and are recorded here as aliases of the CD4 NME1 program.
- Related programs: [[cd8_exhaustion_two_path_trajectory]], [[t_cell_immunotype_c1_c8_tex_trm_axis]], [[harmony_minicluster_batch_integration]].