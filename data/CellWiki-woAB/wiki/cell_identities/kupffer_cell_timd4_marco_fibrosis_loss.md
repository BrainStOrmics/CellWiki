---
id: kupffer_cell_timd4_marco_fibrosis_loss
type: cell_identity
granularity: cell_state
title: Kupffer Cell Fibrotic-Loss Substate — TIMD4− MARCO+ KC(2) Selectively Depleted in Cirrhosis (KC(1) TIMD4+ Retained)
aliases: [KC(2), KC2, TIMD4− Kupffer cell, MARCO+ TIMD4− KC, Kupffer cell fibrotic-loss substate, MP(7)b]
cl_id: CL:0000863
parent: kupffer_cell_cd163_vsig4
confused_with: [samphi_scar_associated_macrophage_trem2_cd9, monocyte, kupffer_cell_cd163_vsig4]
core_signature:
  rna:
    pos: [CD163, MARCO, CD68, VSIG4]
    neg: [TIMD4, TREM2, CD9]
  protein:
    pos: [CD163, CD68, MARCO]
    neg: [TREM2, CD9]
---

# Kupffer Cell Fibrotic-Loss Substate — TIMD4− MARCO+ KC(2)

> The **cirrhosis-depleted pole** of the human Kupffer cell compartment: `CD163+ MARCO+`, **`TIMD4−`**. In cirrhosis the **`TIMD4+` KC(1) compartment is numerically retained**, whereas the `TIMD4− MARCO+` **KC(2)** compartment is **selectively lost** — i.e. Kupffer attrition in human fibrosis is subpopulation-specific, not a global macrophage-pool decline[r1]. Refines [[kupffer_cell_cd163_vsig4]] by adding the `TIMD4`/`MARCO` stratification.

## Contexts

### Homo sapiens · Liver (cirrhosis)
- **RNA** (`10x 3' v2`, CD45+ sorted): +CD163[r1], +MARCO[r1], +CD68[r1], +VSIG4[r1], -TIMD4[r1]
- **Cluster origin**: MP compartment clusters **MP(6)/MP(7) → KC(1)/KC(2)**; the two Kupffer clusters are separated by **`TIMD4`** and `MARCO`[r1]
- **`KC(1)` = `CD163+ MARCO+ TIMD4+`** — the **retained** homeostatic fraction; **absolute `TIMD4+` cell numbers are equal between healthy and cirrhotic liver**[r1]
- **`KC(2)` = `CD163+ MARCO+ TIMD4−`** — the **selectively depleted** fraction in fibrosis[r1]
- **Signature assignment**: the Kupffer compartment corresponds to **metagene signature C**, transcriptionally distinct from the SAMΦ signatures (A/B)[r1]
- **Topography**: KC distribution is **topographically distinct from [[samphi_scar_associated_macrophage_trem2_cd9]]** — Kupffer cells occupy the sinusoid/parenchyma, SAMΦ the collagen-positive septae[r1]
- **No KC↔SAMΦ transition**: trajectory/RNA-velocity analysis finds **no KC→SAMΦ and no SAMΦ→KC** edge, and a higher transition probability from tissue monocytes than from Kupffer cells into SAMΦ — so the fibrotic compartment is not fed by Kupffer transdifferentiation[r1]
- **Interpretation**: the loss of `TIMD4−` KC(2) with retention of `TIMD4+` KC(1) separates **homeostatic KC retention** from a **fibrosis-associated attrition** axis (see [[kupffer_timd4_marco_selective_fibrotic_loss]])[r1]

### Homo sapiens · Liver (healthy / non-cirrhotic comparison arm)
- **RNA** (`10x 3' v2`, CD45+ sorted, n=5 healthy livers): the `TIMD4+` KC(1) cluster is present at equal numbers to the cirrhotic arm; the `TIMD4−` KC(2) cluster is present in health and reduced in cirrhosis[r1]

## Distinguishing

- **vs [[kupffer_cell_cd163_vsig4]] (parent, CD163+ VSIG4+)**: the parent page captures the liver-resident `CD163+ VSIG4+` gate without a sub-taxonomy; this page adds the explicit **`TIMD4`/`MARCO` split** and the **selective fibrotic loss** direction[r1]
- **vs [[samphi_scar_associated_macrophage_trem2_cd9]]**: SAMΦ is `+TREM2 +CD9 +SPP1 +IL1B`, **`-TIMD4` too** — so `TIMD4` negativity alone cannot separate the two. Use `+TREM2/+CD9/+SPP1` (SAMΦ) versus `+MARCO/+VSIG4`, `-TREM2`, `-CD9` (KC(2)), plus spatial compartment (septae vs sinusoid)[r1]
- **vs [[monocyte]] / TMo**: monocytes are the SAMΦ precursor (metagene signatures D/E) and lack the Kupffer `MARCO/VSIG4` scavenger program[r1]
- **`MARCO` alone is not the discriminator**: both KC(1) and KC(2) are `MARCO+`; the split is on **`TIMD4`**[r1]

## Annotation Pitfalls

- **Do not read `TIMD4−` as "not a Kupffer cell"**: KC(2) is a genuine Kupffer subpopulation in this atlas; `TIMD4` marks the *retained* fraction, not Kupffer identity as such[r1]
- **Do not read `TIMD4−` as SAMΦ**: SAMΦ is likewise `TIMD4−`; the discriminators are `TREM2/CD9/SPP1` and the scar-vs-sinusoid address[r1]
- **Abundance direction is the whole claim**: the "equal numbers of `TIMD4+` cells" statement is an absolute-count comparison across n=5 healthy vs n=5 cirrhotic livers with heterogeneous aetiologies (viral, alcohol). Cluster proportions from a FACS-enriched, 10x 3' dataset are **not** tissue abundances; treat the direction as robust and the magnitude as uncertain (see [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]])[r1]
- **`TIMD4` is a low-abundance transcript** in droplet 3' data: negative calls require the co-negative `-TREM2/-CD9` panel and, where available, protein corroboration, rather than a single-gene zero[r1]
- **KC–endothelial program sharing** (documented on the parent page, [[kupffer_cell_cd163_vsig4]]) is an annotation hazard that also applies here: shared sinusoidal scavenger pathways do not license re-labelling a KC(2) cluster as endothelial[r1]

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., ... & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. 10.1038/s41586-019-1631-3 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Assay / cohort**: 10x Genomics Chromium 3′ v2, FACS `CD45+`/`CD45−` fractions, 66,135 liver-resident cells (5 healthy, 5 cirrhotic livers)[r1]
- **Context page**: [[human_cirrhotic_liver_cd45_npc_ramachandran2019]]; non-diseased counterpart context [[aizarani2019_human_liver_atlas]] (mCEL-Seq2, where the Kupffer compartment was reported as heterogeneous without a named sub-taxonomy — the `TIMD4`/`MARCO` split here completes that gap)[r1]
- **Granularity rationale**: recorded as `cell_state` (not a new `cell_type`) because KC(1)/KC(2) are two states inside the same `CD163+` Kupffer gate, both `MARCO+`, differing on `TIMD4` and on disease direction[r1]
- Related features: [[kupffer_timd4_marco_selective_fibrotic_loss]], [[fibrotic_niche_three_cell_scar_core]], [[samphi_profibrogenic_metagene_module1]]
- **Conflict status**: no marker-polarity contradiction with `[r1]` of the parent page; the parent's "heterogeneous Kupffer, no named sub-taxonomy" statement and this page's named KC(1)/KC(2) split differ by **dataset**, so both are kept (see `contradictions.md`)[r1]