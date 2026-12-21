---
id: limb_aer_like_sp8_wnt6_fgf8
type: cell_identity
granularity: cell_type
title: Embryonic Limb AER-Like Epithelial Cluster (SP8+ WNT6+; 9 FGF8+ cells, PCW5–PCW6)
aliases: [AER-like epithelial cluster, Apical ectodermal ridge-like cell, SP8+ WNT6+ limb epithelial cell, FGF8+ AER cell]
cl_id: null
parent: epithelial_cell
confused_with: [limb_fibroblast_dermal_f10_hoxc5_neural_foxs1, limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]
core_signature:
  rna:
    pos: [SP8, WNT6, FGF8]
---

# Embryonic Limb AER-Like Epithelial Cluster (SP8+ WNT6+)

> A single epithelial cluster at the limb ectoderm defined by `SP8` and `WNT6`, containing only **9 `FGF8+` cells** restricted to PCW5–PCW6 and confirmed by RNA-ISH[r1]. It is the cellular substrate of the canonical FGF8–FGF10–FGFR2 limb-outgrowth loop, but the FGF8-producing pool it represents is remarkably small[r1].

## Contexts

### Homo sapiens · Limb (embryonic, PCW5–PCW6)
- **RNA** (`scRNA 10x 3' v2`): +SP8[r1], +WNT6[r1]; `FGF8` detected in only **9 cells** across the atlas, all at PCW5–PCW6[r1]
- **Spatial / in situ** (`RNA-ISH`): `FGF8+` AER-like cells confirmed in the limb ectoderm[r1]
- **Temporal**: the `FGF8+` pool is **restricted to PCW5–PCW6**; no `FGF8+` AER-like cells are reported at later timepoints[r1]
- **Compartment**: one of only **3 limb epithelial clusters** in the atlas, and the only AER-like one[r1]

## Distinguishing

- **vs the other 2 limb epithelial clusters**: the atlas's 3 epithelial clusters separate the AER-like `SP8+ WNT6+` cluster from the other two epithelial populations; the other epithelial clusters are not AER-like[r1]. (The dossier names only one of the three, so no full marker panel is available for the others from this page.)
- **vs [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]**: `SP9` is a **mesenchymal** distal-autopod marker and is a different gene from `SP8`; do not conflate `SP8` (AER, epithelial) with `SP9` (distal mesenchyme)[r1].
- **vs [[limb_fibroblast_dermal_f10_hoxc5_neural_foxs1]]**: dermal fibroblasts are co-located with basal and periderm epithelial cells but are `F10+`/`HOXC5+` mesenchymal cells; the AER-like cluster is `SP8+ WNT6+` epithelial[r1].
- **FGF8 is not AER-exclusive in this atlas**: `FGF8` is also reported in **proximal mesenchyme**, in both human and mouse — a finding previously reported only in urodeles. So `FGF8+` alone is not an AER gate[r1].

## Annotation Pitfalls

- **Rarity breaks gate semantics**: 9 `FGF8+` cells total means FGF8 is a low-power marker for this cluster; annotate on `SP8`/`WNT6` plus epithelial identity, and treat the `FGF8+` count as the biological readout rather than as a classifier[r1].
- **"AER-like" ≠ AER**: the cluster is named *AER-like*; there is no morphologically confirmed apical ectodermal ridge in the human limb at these stages, so the label is transcriptional[r1].
- **Do not equate `FGF8` detection with the AER**: the proximal-mesenchyme `FGF8` signal must be excluded before interpreting any `FGF8+` cell as AER[r1].
- **`-EPCAM` in `core_signature` should not be read as EPCAM-negative epithelium**: EPCAM is not queried for this cluster in the dossier; the listed negative reflects the general epithelial-gate caution under 3′ end bias, and should be verified per dataset[r1].
- **3′ end bias + QC**: the atlas used ≥200 genes/cell, ≤10% mitochondrial reads, and 10x 3′ v2 chemistry — the 5′-proximal `FGF8` transcript is comparatively under-sampled, so the 9-cell count is a lower bound[r1].

## References

- [r1] Zhang, B., et al. (2024). A human embryonic limb cell atlas resolved in space and time. Nature. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **The FGF8–FGF10–FGFR2 loop**: see [[limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop]] for the spatial quantification (FGFR2–FGF8 colocalization 0.62, FGFR2–FGF10 0.89, same-pixel FGF8+FGF10 = 0.05) that makes the small `FGF8+` pool paradoxical.
- **Neighbour**: [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]] (distal autopod mesenchyme receiving the FGF signal).
- **Lineage parent**: `parent: epithelial_cell` (the generic epithelial lineage page); the AER-like cluster is not a Cell Ontology term.
- **Atlas context**: [[human_embryonic_limb_atlas_pcw5_pcw9]].
- **Sampling limitation**: the atlas states no earliest-stage limb samples, so pre-PCW5 AER states are not represented[r1].