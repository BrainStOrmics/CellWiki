---
id: intestinal_eec_hormone_agnostic_taxonomy
type: feature
feature_kind: program
title: EEC Hormone-Agnostic Taxonomy Revision
aliases: [EEC re-clustering, hormone-agnostic EEC classes, S-I-L-K taxonomy revision, SILA / SIK / EC-Reg4 classification]
modalities: [rna, spatial]
key_cells: [intestinal_enteroendocrine_cell, intestinal_eec_progenitor_neurog3, intestinal_eec_sila_ghrl_gcg_cck, intestinal_eec_gip_ffar4_sik, intestinal_enterochromaffin_cell, intestinal_enterochromaffin_reg4]
---

# EEC Hormone-Agnostic Taxonomy Revision

> Clustering of 533 mouse small-intestinal enteroendocrine cells shows that the classical one-hormone-one-cell-type taxonomy (S/I/L/K) is not supported: the canonical hormones span multiple clusters rather than mapping onto single types, so clusters defined by transcription-factor and signature programs supersede hormone names.

## Composition / Mapping

- **12 EEC clusters (533 cells, n = 8 mice)**: 4 precursors (Neurog3+ Neurod1+ Sox4+) plus 8 mature subsets [r1].
- **Canonical hormones are not cluster-defining**: `Sct` (secretin) is detected in **all** mature subsets and `Cck` in **5** of them — the classical S/I/L/K taxonomy does not partition the data [r1].
- **Novel subtype hormones**: `Gal` marks the SILA supertype; `Nts` the SIN subset; `Nucb2` (nesfatin-1) the SA subset; `Iapp`/`Sst` the SAKD subset [r1].
- **Triple-positive subsets**: `Cck`/`Ghrl`/`Gcg` co-expression in one cluster ([[intestinal_eec_sila_ghrl_gcg_cck]]) confirms that hormone combinations, not single hormones, define identity [r1].
- **GPCR chemosensing map**: `Ffar1` highest in SIN and Cck+ subsets; `Ffar4` highest in the GIP subsets ([[intestinal_eec_gip_ffar4_sik]]); `Gpr119` highest in SILA; `Ffar2` in precursors and enterochromaffin cells but absent from GIP cells; >10 enriched GPCRs per subset including `Gpbar1` [r1].
- **Enterochromaffin split**: `Reg4` barely detectable in canonical EC ([[intestinal_enterochromaffin_cell]]) versus `Reg4+ Afp+ Tph1+` cells ([[intestinal_enterochromaffin_reg4]]) [r1].
- **Regional bias of subsets**: `Ghrl`/`Gcg` proximal (duodenum) enrichment (FDR < 0.25) vs `Pyy`-expressing subsets (SIL-P, SIK-P) ileal enrichment (FDR < 0.1) [r1].

## Cross-modal Behavior

- **RNA (`10x 3' droplet`)**: 533 EECs after removal of 16 `Chga`/`Chgb+ Lyz1/Defa5/Defa22+` doublets; subtype-enriched genes reported at FDR < 0.01 [r1].
- **Spatial (`smFISH/RNAscope`)**: triple co-expression `Cck`/`Ghrl`/`Gcg` in one cell validated in situ; `Reg4` vs `Tph1` dual smFISH with `ChgA` IFA separates the two EC subsets [r1].
- **Full-length (`SMART-Seq2`)**: independent confirmation of subtype signatures and regional hormone distribution [r1].

## Specificity & Pitfalls

- **Do not annotate EECs by hormone alone**: a `Sct+` cell is not a specific subtype; `Cck+` covers 5 subsets and `Sct+` all mature ones [r1].
- **Doublet traps**: `Lyz1`/`Defa+` secretory transcripts in an EEC cluster indicate Paneth–EEC doublets, not a hybrid cell type [r1].
- **Low-abundance dropout**: many of these clusters are near or below the atlas detection-power floor, so clustering must be done on pooled EEC-enriched cells rather than whole-epithelium data (see [[negative_binomial_sampling_power_model_iec]]) [r1].
- **Regional comparisons rest on n = 2 mice per segment**; treat proximal/distal subset skews as hypotheses [r1].
- **Hormone names after this revision**: `SILA`, `SIK`, `SIK-P`, `SIN`, `SA`, `SAKD`, `EC-Reg4` are cluster labels of this atlas, not established Cell Ontology types [r1].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- The revision is a taxonomy-level claim about how EEC diversity should be partitioned; the identity-level consequences live on [[intestinal_enteroendocrine_cell]] and its child pages [r1].
- Practical gating: use TF/signature programs (`Neurog3`/`Neurod1`/`Sox4` for precursors) plus hormone combinations and GPCR panel expression rather than single-hormone labels [r1].