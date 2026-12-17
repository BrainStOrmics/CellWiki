---
id: endothelial_tm4sf1_slc38a5_a_v_gradient
type: cell_identity
granularity: cell_state
title: Brain Endothelial Cell, Arteriovenous Gradient State (Tm4sf1/Slc38a5)
aliases: [Arteriovenous gradient endothelial cell, Tm4sf1+ endothelial cell, Slc38a5+ endothelial cell, Endothelial IC 5/20 arterial, Endothelial IC 3/12 venous]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_cytl1_arterial_remodeling, endothelial_interferon_antiviral_isg_state, pericyte]
core_signature:
  rna:
    pos: [Tm4sf1, Slc38a5]
    neg: [Vtn, Rgs5, Acta2, Cytl1]
---

# Brain Endothelial Cell, Arteriovenous Gradient State (Tm4sf1/Slc38a5)

> Brain endothelial cell (EC) positioned along a **continuous reciprocal arteriovenous gradient**; in the adult mouse brain atlas ECs were not split into categorical arterial vs venous types but into a gradient captured by mutually anti-correlated independent components.

## Contexts

### Mus musculus · Brain (normal, adult P60-70)
- **RNA** (`Drop-seq`, 9-region atlas): EC class n = 16,248 cells, 7 subclusters over 7 ICs[r1]
- **RNA** (`Drop-seq`, arterial pole): **IC 5 and IC 20** mark the arterial end (`+Slc38a5`-pole)[r1]
- **RNA** (`Drop-seq`, venous pole): **IC 3 and IC 12** mark the venous end (`+Tm4sf1`-pole)[r1]
- **RNA** (`Drop-seq`, gradient geometry): `Tm4sf1` and `Slc38a5` are **reciprocally anti-correlated** across individual ECs — a continuous gradient rather than a bipartite split[r1]

## Distinguishing

- **vs [[endothelial_cytl1_arterial_remodeling]]**: subcluster 6 is a distinct arterial-side state marked by exclusive `+Cytl1` plus arterial `+Bmx` and matrix-remodeling genes (`Mgp, Fbln5, Eln, Igfbp4, Clu`); it is not simply an extreme of the `Tm4sf1`/`Slc38a5` axis[r1].
- **vs [[endothelial_interferon_antiviral_isg_state]]**: IC 10 is a cross-vessel-type interferon/antiviral program (`Ifit1/2/3, Ifitm3, Iigp1, Irgm1, Gbp7, Isg15, Rsad2`) that overlays **both** arterial and venous ECs, independent of the arteriovenous position[r1].
- **vs [[pericyte]] / [[brain_mural_sma_acta2_cell]]**: mural cells are `-Pecam1/-Cldn5` and `+Vtn/+Rgs5` (pericyte) or `+Acta2` (SMA)[r1].

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular Diversity and Specializations among the Cells of the Adult Mouse Brain. Cell, 174(4), 1015-1030. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **Annotation pitfall (gradient, not category)**: do not hard-assign ECs to "arterial" vs "venous" from a single marker threshold. Score the `Slc38a5` (arterial IC 5/20) minus `Tm4sf1` (venous IC 3/12) axis continuously, and keep intermediate cells as gradient midpoints[r1].
- **IC-level not cluster-level**: the arteriovenous signal is carried by ICs (5, 20 vs 3, 12) computed over the 601 retained biological ICs, not by cleanly separated subclusters — this is why the atlas reports an EC gradient instead of an arterial/venous taxonomy[r1].
- **Orthogonal overlays**: the IFN/antiviral state (IC 10) and the `Cytl1+` remodeling state coexist on top of the gradient; annotation should record both the gradient position and any overlay state[r1].