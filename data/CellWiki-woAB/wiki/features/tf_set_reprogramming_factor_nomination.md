---
id: tf_set_reprogramming_factor_nomination
type: feature
feature_kind: program
title: TF-Set Nomination of New Cellular Reprogramming Schemes
aliases: [reprogramming TF nomination, TF-set reprogramming, direct conversion TF cocktail nomination, reprogramming factor recovery]
modalities: [rna]
key_cells: [hepatocyte, satellite_cell, oligodendrocyte]
---

# TF-Set Nomination of New Cellular Reprogramming Schemes

> The actionable corollary of the Tabula Muris TF framework ([[transcription_factor_grammar_136_tf_atlas_entanglement]]): the atlas **recovers published reprogramming cocktails** and, for **hepatocytes, satellite cells and oligodendrocytes**, the published reprogramming TFs are the **top variables** segregating those cell types — which in turn nominates **untested** cocktails[r1].

## Composition / Mapping

- **Recovery arm**: published reprogramming factor sets are recapitulated from the atlas TF profiles — i.e. a cocktail derived from the literature already appears among the top distinguishing TFs of its target type[r1].
- **Nomination arm**: **hepatocytes**, **satellite cells** and **oligodendrocytes** are the called-out cases where the *published* reprogramming TFs are the top variables segregating the type, making those same rankings usable as a candidate generator for **new** direct-conversion schemes[r1].
- **Ranking unit**: TF-level variable importance from the random-forest selection that produced the 136-TF sufficient set (see [[transcription_factor_grammar_136_tf_atlas_entanglement]])[r1].
- **Generalization claim** (inherited from the parent feature): per-type distinguishing TF sets span **2–813 TFs** and are **not unique** to a type — nomination must therefore be read as a *ranked candidate list*, not a cocktail specification[r1].

## Cross-modal Behavior

- **RNA only**: nominations come from averaged scRNA-seq cell-type profiles (plate-based + droplet arms of [[tabula_muris_dual_facs_droplet_paired_platform]]); no chromatin, protein or functional reprogramming assay was performed in this paper[r1].
- **No perturbation validation**: the paper nominates; it does not transfect, knock in, or show conversion efficiency for the nominated sets[r1].

## Specificity & Pitfalls

- **Design heuristic, not a protocol**: treat this as a **prior over TF candidates** for direct-conversion experiments. The absence of a TF from a type's top list is not evidence it cannot reprogram; conversely, a top-variable TF may act in a cocktail only alongside partners (the "TF sets are not unique" caveat)[r1].
- **Ranking is relative to the atlas's cell-type set and annotation**: the variable-importance ranking is fit to Tabula Muris's cluster vocabulary (cluster-level annotation, <4% mis-annotation; [[tabula_muris_celltype_identity_dominates_batch]])[r1].
- **Cross-organ confounding**: TF expression rankings are computed across organs; organ-restricted programs (e.g. hepatic zonation, adipocyte heterogeneity) contribute to variable importance and should be controlled when the target conversion is organ-specific[r1].
- **Do not conflate with identity-page markers**: these are nominate-for-experiment candidates, not validated identity markers. Cite cell pages for identity gates, e.g. [[satellite_cell]] for muscle satellite cells[r1].
- **Species transfer unverified**: mouse nominations; do not port TF lists to human reprogramming without ortholog + expression corroboration[r1].

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., et al. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **Reuse pattern**: cite when proposing a reprogramming/transdifferentiation experiment "guided by atlas TF rankings"; always pair with the parent feature's entanglement number and caveats.
- **Parent feature**: [[transcription_factor_grammar_136_tf_atlas_entanglement]].
- **Context page**: [[tabula_muris_2018_20_organ_mouse_atlas]].
- **Open resolution path**: test nominated top-variable TF sets for the three called-out types in vitro/in vivo; compare with published cocktail efficiencies head-to-head; re-fit the selection in human multi-organ atlases.