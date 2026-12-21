---
id: cd8_t_tem_tnf_responsive_cm_restricted
type: cell_identity
granularity: cell_state
title: CD8T02 — CD8+ Effector Memory T Cell, Module-Restricted TNF-Responsive State
aliases: [CD8T02, CD8T02 Tem, CD8 Tem CD8T02, module-restricted TNF-responsive CD8 Tem, TNF-responsive effector memory CD8 T cell (CM-restricted)]
cl_id: CL:0000908
parent: cd8_t_cell
confused_with: [cd8_t_tem_ifng, cd8_t_temra_cx3cr1, t_cd8_tnf_ifng, cd8_t_isg15, cd8_t_trm_znf683]
core_signature:
  rna:
    pos: [CD8A, CD8B, CD3D, CD3E, GZMK, CCL5]
    lo: [CCR7, SELL, TCF7]
    neg: [CD4, FOXP3, LAYN, CXCL13]
---

# CD8T02 — CD8+ Effector Memory T Cell, Module-Restricted TNF-Responsive State

> Cross-tissue **effector memory CD8+ T cell** subset (`CD8T02`) of the Shi 2025 healthy human atlas. Its defining property is not a private marker but a **context-dependent functional readout**: within the Immune Dictionary stimulation framework, `CD8T02` scores as **TNF-responsive inside CM02 / CM08 / CM09 but not inside CM04 / CM06** — the canonical worked example that the *same* cell subset has different cytokine sensitivity depending on which multicellular module it sits in.

## Contexts

### Homo sapiens · Multi-tissue (healthy reference; 35 tissues, 706 samples, 317 donors)
- **RNA** (`10x 3' scRNA-seq` only, fresh adult tissue, no snRNA-seq; 2,293,951 cells; 21,812-gene shared annotation set): +CD8A[r1], +CD8B[r1], +CD3D[r1], +CD3E[r1], +GZMK[r1], +CCL5[r1], lo:CCR7[r1], lo:SELL[r1], lo:TCF7[r1], -CD4[r1], -FOXP3[r1], -LAYN[r1], -CXCL13[r1]
- **Annotation provenance**: `CD8T02` is one of 76 non-epithelial subsets defined on the healthy atlas (`scIB` benchmark → **BBKNN** integration → Leiden clustering → **CellTypist** `Immune_All_High`/`Immune_All_Low`)[r1]
- **Subset identity**: effector **memory** CD8+ T cell — memory (not naive, `lo:CCR7/SELL/TCF7`) with an effector program (`+GZMK`), i.e. the Tem compartment rather than Tcm, Trm or Temra[r1]
- **Module membership** (CoVarNet multicellular modules, see [[covarnet_multicellular_module_cooccurrence]]): `CD8T02` is a **component of the mucosa-effector modules CM02/CM03** and of the barrier/mucosal module **CM08**, and of the immune-organ module **CM09**; 67/76 subsets participate in ≥1 CM, 17 in more than one, with **no hub nodes** — `CD8T02` is a distributed (multi-module) component rather than a module anchor[r1]
- **Cytokine-responsiveness readout** (Immune Dictionary stimulations, scored per subset *within* each CM; CM-level FDR = the minimum subset FDR): `CD8T02` is **TNF-responsive in CM02, CM08 and CM09** and **not TNF-responsive in CM04 or CM06** — identical subset, opposite response call, purely as a function of the module context[r1] (mechanism page: [[cm_cytokine_responsiveness_module_specificity]])
- **Interpretation**: cytokine responsiveness is a property of the **module niche**, not of the cell subset alone; a subset-level cytokine score therefore cannot be transferred across modules without specifying the context[r1]
- **Ligand context**: endothelial and stromal subsets carry the **broadest ligand repertoires** (CellPhoneDB / CellChat) within modules, i.e. the TNF (and other) signals `CD8T02` reads out are supplied largely by non-immune module partners[r1]
- **Spatial support**: module-level colocalization on Visium peaks for **lymphocyte-rich** modules, so the CM02/CM08/CM09 assemblies in which `CD8T02` is TNF-responsive are also the ones with the strongest same-spot co-occurrence (see [[spatial_colocalization_vs_aggregation_score]])[r1]
- **Bulk portability**: module-activity scores built from these components are recoverable in GTEx bulk RNA-seq (23 tissues → 12 CMTs), so `CD8T02`-bearing modules can be scored on bulk cohorts (see [[gt_ex_gtex_bulk_module_classification_cmt]])[r1]

### Homo sapiens · Tumour-adjacent and tumour tissue (pan-cancer, 29 cancer types)
- **Transfer annotation**: cancer cells were annotated with the healthy-defined subsets by **TOSICA** (transformer transfer-learning, probability ≥0.5), so `CD8T02` identity is transferred, not re-clustered, in tumours [r1]
- **Cytokine milieu shift**: the dominant pan-cancer rewiring module **cCM02** (healthy → adjacent → tumour rising) is organized around **interferon, IL-18 and IL-15**, with CD8+ T-cell-derived IFNG emphasized — i.e. the TNF/interferon-responsive readout is re-hosted into a convergent cancer module (see [[ccm02_pan_cancer_rewiring_module]])[r1]
- **Module loss vs retention**: healthy modules can be lost in cancer (CM03 lost in CRC; CM08 lost in HNSC) or retained (CM08 retained in cSCC) — retention/loss is read at the module level, so `CD8T02`'s TNF-responsiveness travels with the module, not with the cell label (see [[cm_activity_loss_barrier_module_cm08]])[r1]
- **Caveat on this context**: no per-subset survival or response statistic is reported for `CD8T02` itself; cancer associations are module-level statements[r1]

## Distinguishing

- **vs [[cd8_t_tem_ifng]]**: both are effector memory CD8 states, but `cd8_t_tem_ifng` is defined by a **transcriptional effector apex** (`hi:IFNG`, `+CD69`, `+GZMH`, `+HLA-DRA`, AP-1 regulon activity) in tumour tissue, whereas `CD8T02` is defined by a **functional, module-context-dependent TNF response** and is a *healthy cross-tissue* subset. `CD8T02` is called from module-resolved stimulation scoring, not from `IFNG` abundance[r1].
- **vs [[cd8_t_temra_cx3cr1]]**: Temra is `+CX3CR1/+KLRG1/+GZMB/+FGFBP2`, terminally differentiated and (in the LARC cohort) blood-resident; `CD8T02` is a multi-tissue effector memory state without that terminal cytolytic / `CD45RA` re-expression program[r1].
- **vs [[t_cd8_tnf_ifng]]**: that PBMC cluster `T_CD8_c06-TNF` is `TNF^hi CCL4^hi IFNG^hi` and is defined by *intrinsic* `TNF` transcription in severe COVID-19; `CD8T02` is defined by **response to exogenous TNF stimulation**, and responder status flips by module (CM02/08/09 vs CM04/06). A cell can be `CD8T02` without being a top `TNF` transcript producer[r1].
- **vs [[cd8_t_isg15]]**: ISG15+ is a type-I interferon **program overlay**; `CD8T02` is a differentiation state (`lo:CCR7/SELL/TCF7`) whose *functional* readout is TNF. Do not read an ISG program as the same axis[r1].
- **vs [[cd8_t_trm_znf683]]**: Trm is anchored by `+ZNF683/+CXCR6/+ITGAE` residency; `CD8T02` is an effector memory state without the residency transcription factor program[r1].
- **vs the CM04/CM06 `CD8T02` state**: this is the *deliberate* same-label/different-behaviour pair — the subset is `CD8T02` in both, and only the module context (CM02/08/09 vs CM04/06) separates TNF-responsive from refractory. This is **not** a marker difference and cannot be resolved by re-clustering[r1].

## Annotation Pitfalls

- **The label is a healthy-atlas subset name, not a private marker**: `CD8T02` was assigned by BBKNN integration + Leiden + CellTypist transfer; there is no `CD8T02`-exclusive gene. Do not build gates from a single gene of the signature list[r1].
- **Platform homogeneity is deliberate**: only fresh-tissue 10x **single-cell** RNA-seq was admitted (no snRNA-seq; no frozen tissue) precisely to avoid nuclear-vs-cytoplasmic composition bias, and a fixed 21,812-gene set was used. Labels transferred onto other platforms (snRNA-seq, Visium deconvolution) inherit this bias and are not interchangeable[r1].
- **`GZMK` is a graded effector-memory marker, not a subset gate**: it is shared with precursor-exhausted states ([[cd8_t_precursor_exhausted_texp]]) and with cytotoxic NK-like states; always co-gate on `+CD8A/+CD8B/+CD3D` and `-CD4`[r1].
- **Responder status must be reported with its module**: quoting "`CD8T02` is TNF-responsive" without the CM02/08/09 qualifier is a misreading; equally, the CM04/CM06 non-response is **not** evidence that the cells are inert to TNF in general — it is a statement about that module's stimulation context[r1].
- **CM-level FDR is a minimum, not a per-subset p-value**: the module FDR is the *minimum* subset FDR within a CM, so module-level significance can be driven by one responsive subset and does not imply every constituent is responsive[r1].
- **CM construction is co-occurrence-based, not proximity-based**: modules encode local **and distal** co-occurrence; a "module" is not a contiguous spatial niche, so `CD8T02`'s module memberships must not be read as physical contact [r1].
- **Epithelial cells, ECM genes and microbiome signals are excluded** from the CM framework; any module statement about `CD8T02` therefore carries no epithelial-program information (see [[excluded_subsets_single_tissue_caveats]])[r1].
- **Age/sex and tissue imbalance of the donor pool** (317 donors, 35 tissues, unequal samples per tissue) is a known confounder; the atlas documents cross-tissue ageing axes (CM05 up, CM06 down, thymic CM09 decline) but does not provide a `CD8T02`-specific age term[r1].
- **Cancer labels are transferred, not verified**: TOSICA transfer (prob ≥0.5) can misassign states at low confidence; a tumour `CD8T02` call should be treated as a projection against the healthy reference[r1].

## References

- [r1] Shi, Q., et al. (2025). Cross-tissue multicellular coordination and its rewiring in cancer. Nature. 10.1038/s41586-025-09053-4 | year: 2025 | if: 50.5 | weight: 50

## Notes

- Child state of [[cd8_t_cell]]; `granularity: cell_state` because the identity is a differentiation state read out by module-context-dependent function rather than a lineage.
- Framework pages: [[covarnet_multicellular_module_cooccurrence]] (how the CMs are built), [[cm_cytokine_responsiveness_module_specificity]] (the Immune Dictionary responsiveness call), [[cm_activity_loss_barrier_module_cm08]] (retention vs loss of the barrier module in cancer).
- Cancer-side counterpart of the rewiring: [[ccm02_pan_cancer_rewiring_module]]; healthy atlas context: [[cross_tissue_human_healthy_atlas_shi2025]]; cancer atlas context: [[pan_cancer_cross_tissue_rewiring_atlas_shi2025]].
- Spatial readout of the modules: [[spatial_colocalization_vs_aggregation_score]]; bulk portability: [[gt_ex_gtex_bulk_module_classification_cmt]].
- Key takeaway for annotation practice: **cytokine responsiveness is a module-level phenotype** — the same `CD8T02` label is TNF-responsive in CM02/CM08/CM09 and refractory in CM04/CM06[r1].