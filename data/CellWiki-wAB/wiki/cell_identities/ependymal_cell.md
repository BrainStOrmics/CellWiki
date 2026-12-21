---
id: ependymal_cell
type: cell_identity
granularity: cell_type
title: Ependymal Cell (Foxj1+)
aliases: [EPEN, EPMB, EPSC, HYPEN, CHOR, Ependymocyte, Tanycyte-like ependymal, Hypendymal cell, Choroid plexus epithelial cell]
cl_id: CL:0000065
parent: null
confused_with: [astrocyte, radial_glia_like_stem_cell, neuroblast_postnatal, ependymoma_tumor_cell]
core_signature:
  rna:
    pos: [Foxj1, Riiad1]
    neg: [Aqp4, Snap25, Ptprc]
---

# Ependymal Cell (Foxj1+)

> Ciliated lining of the brain ventricles and the spinal central canal; all ependymal cells are `Foxj1+` (motile-cilia program) with five region-restricted types in the mouse nervous system.

## Contexts

### Mus musculus · Nervous System (normal, P12–30)
- **RNA** (`10x Chromium scRNA`, brain-wide 19 regions): +Foxj1[r1] (all ependymal types; motile-cilia master TF), +Riiad1[r1] (shared with radial glia-like stem cells), -Aqp4[r1], -Snap25[r1], -Ptprc[r1]
- **`EPEN` — general ependymal**: rostrocaudal general ventricular lining; the default ependymal type across brain regions[r1]
- **`EPMB` — dorsal midbrain / hypothalamic ependymal**: +Gfap-hi[r1], +Efnb3[r1], lo:Foxj1[r1], +Nes[r1], +Vim[r1], +Rax[r1], +Gpr50[r1] — tanycyte-like (β-tanycyte program); `Foxj1`-low despite being ciliated[r1]
- **`EPSC` — spinal cord ependymal**: spinal-cord-specific; characterized by immediate-early genes +Fos[r1], +Junb[r1], +Egr1[r1]
- **`HYPEN` — hypendymal cell**: +Sspo[r1] (SCO-spondin, the Reissner's fiber component); subcommissural-organ-associated[r1]
- **`CHOR` — choroid plexus**: +Ttr[r1] (transthyretin); thyroxine and retinol transport function[r1]
- **Spatial** (`osmFISH` + ventricles): ependymal layer lining of ventricles/central canal validated in situ[r1]

## Distinguishing

- vs [[astrocyte]]: ependymal are `+Foxj1`, `-Aqp4`; astrocytes are `+Aqp4`, `-Foxj1`[r1]. `Gfap`-hi `EPMB` is an **exception** — `Gfap` alone cannot separate `EPMB` from astrocytes; use `Foxj1`/`Riiad1`[r1].
- vs [[neuroblast_postnatal]]: radial glia-like stem cells (`RGSZ`, `RGDG`) are the postnatal neurogenic stem cells and share `Riiad1` with ependymal; they retain cycling markers and give rise to neuroblasts, whereas ependymal are post-mitotic ciliated lining cells[r1].
- vs [[oligodendrocyte]]: `-Mog/-Cldn11`[r1].

## Annotation Pitfalls

- **`Foxj1`-low ≠ not ependymal**: `EPMB` tanycyte-like cells are `Foxj1`-low; gating on `Foxj1` high alone drops the dorsal midbrain/hypothalamus type[r1].
- **`Gfap`-hi ependymal vs astrocyte**: `Gfap` is not a discriminator for `EPMB`; annotate with `Foxj1` (even when low) + `Efnb3` + `Rax`/`Gpr50`[r1].
- **`Sspo` specificity**: `Sspo` marks the hypendymal (`HYPEN`) type specifically, not the general ependymal lining[r1].
- **`Ttr` is transport, not neural identity**: `CHOR` `Ttr+` reflects transthyretin thyroid-hormone/retinol transport — do not read `Ttr` as a neuronal or secretory-neuron marker in ventricular annotations[r1].
- **`Riiad1` is shared with stem cells**: `Riiad1+` cannot be used alone to assign ependymal identity across the ependymal/stem-cell boundary[r1].

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000065`.
- **Atlas label set**: `EPEN` (general), `EPMB` (midbrain/dorsal tanycyte-like), `EPSC` (spinal cord), `HYPEN` (hypendymal), `CHOR` (choroid plexus)[r1].
- **Subtype granularity caveat**: `EPMB` is grouped with the ependymal taxon on `Foxj1` positivity but is transcriptionally the most divergent member (tanycyte-like, `Foxj1`-low); if a tanycyte page is later built, `EPMB` should be cross-linked rather than treated as an independent discovery[r1].
- **`EPSC` IEG signal**: the `Fos`/`Junb`/`Egr1` signature may reflect dissection/droplet stress of spinal cord tissue as much as cell identity; treat as a candidate artifact until validated orthogonally[r1].