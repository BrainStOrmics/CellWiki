---
id: endothelial_artery_clu_low_collagen
type: cell_identity
granularity: cell_state
title: CLU+ Collagen-Low Artery EC (E15-arteries-CLU)
aliases: [E15-arteries-CLU, E15-arteries-clu, CLU+ artery EC, CLUhi collagen-low arterial EC, arterial CLU+ state]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_artery_col1a1_activated, endothelial_vein_clu_mhc2, endothelial_capillary_tmem100_scavenging]
core_signature:
  rna:
    pos: [CLU, PECAM1, CDH5, VWF, JAG1, EFNB2, HEY1, HES1]
    neg: [COL1A1, COL4A1, COL4A2, ACKR1, SELE, PROX1]
  protein:
    pos: [CD31]
---

# CLU+ Collagen-Low Artery EC (E15-arteries-CLU)

> Arterial endothelial state of the pan-cancer tumor endothelial cell (TEC) compendium, defined by `CLU`-high expression with a **collagen-low** extracellular-matrix program[r1]. It carries the **lowest angiogenesis AUCell scores** of the E01–E18 subsets and is **normal-tissue (NT)-enriched**, i.e. depleted in tumor — the opposite collagen polarity and opposite T/NT behaviour to the tumor-enriched [[endothelial_artery_col1a1_activated]] (E16-arteries-COL1A1)[r1].

## Contexts

### Homo sapiens · Pan-cancer (Pan-cancer / NT-enriched artery)
- **RNA** (`scRNA-seq`, 149,854 ECs from 19 solid tumor types, 575 patients, 723 T/NT samples; two-round unsupervised clustering): +CLU[r1], +PECAM1[r1], +CDH5[r1], +VWF[r1], -COL1A1[r1], -COL4A1[r1], -COL4A2[r1], -ACKR1[r1], -SELE[r1], -PROX1[r1]
- **Cluster label**: `E15-arteries-CLU` — one of six arterial subsets ([[endothelial_artery_col1a1_activated]] E16, `E14-arteries-DNAJB1`, `E13`-series capillaries and the `E04`/`E03` tip subsets share the CLU-high/arterial axis only partially); full taxonomy in [[pan_cancer_tec_atlas_li2024]][r1]
- **T/NT polarity**: **NT-enriched** (negative residual in the tumor-vs-normal abundance model), i.e. relatively lost from the tumor vasculature alongside the other capillary/arterial/lymphatic compartments[r1]
- **Functional axis (AUCell)**: **lowest angiogenesis score** of the fine EC subsets; collagen-formation score low by definition of the cluster name — the state is therefore the natural low–low anchor for the [[angiogenesis_collagen_formation_coupling]] axis[r1]
- **Compartment context**: arteries as a compartment are **depleted NT→T** overall; the arterial collagen-low state is the NT-resting pole of that compartment, whereas the collagen-high [[endothelial_artery_col1a1_activated]] is the tumor-expanded pole[r1]
- **Arterial identity backbone**: conserved arterial morphogenesis markers `JAG1`, `EFNB2`, `HEY1`, `HES1` are retained, so the arterial/venous lineage call does not depend on `CLU` alone[r1]
- **No clinical axis membership**: this state is **not** one of the two clinical poles — the survival/AAT/ICB associations are carried by [[endothelial_tip_cxcr4_angiogenic]] (E02) and [[endothelial_vein_sele_proinflammatory]] (E06); see [[e02_e06_ratio_therapeutic_selection_axis]][r1]
- **Organ retention**: arterial identity programs are retained but diminished in tumor (see [[organ_specific_ec_program_retention]])[r1]

## Distinguishing

- **vs [[endothelial_artery_col1a1_activated]] (E16-arteries-COL1A1)**: same arterial compartment, **opposite collagen polarity** — E16 is `+COL1A1` collagen-high and **tumor-enriched**, this state is `CLU`-high and collagen-low and **NT-enriched**[r1]. Do not collapse the two into one "artery EC" label; the collagen program is the discriminating axis and is the target of [[pan_cancer_tec_signature]].
- **vs `E14-arteries-DNAJB1`**: the DNAJB1 arterial subset is a **stress-activated** arterial state (heat-shock/ER-stress program), paralleling the stress tip subset `E03-tip-DNAJB1`; this state is a resting CLU-high program without the DNAJB1 stress module[r1].
- **vs [[endothelial_vein_clu_mhc2]] (E07-veins-CLU)**: `CLU` is shared between the arterial and venous CLU-high clusters; the vein counterpart is **MHC-II-high** and additionally NT-enriched, whereas this is the arterial, MHC-II-low, collagen-low cluster — arterial identity must be resolved with the `JAG1/EFNB2/HEY1/HES1` arterial module[r1].
- **vs [[endothelial_capillary_tmem100_scavenging]] (E11-capillaries-TMEM100)**: both are NT-enriched, low-angiogenesis capillary/arterial states, but E11 is defined by the lung scavenging-capillary program (`TMEM100`, `HPGD`) plus complement/MHC-I genes, not by `CLU`[r1].
- **vs [[endothelial_cell]] lineage**: pan-endothelial gating (`PECAM1/CDH5/VWF`) is shared; the state definition adds `CLU`-high, collagen-low, arterial module, NT enrichment[r1].

## Annotation Pitfalls

- **`CLU` (clusterin) is not endothelial-specific** and is not even compartment-specific here: it is expressed by vein ECs (`E07`), stressed cells, and many epithelial/stromal compartments. Never call this state on `CLU` alone — require the pan-EC backbone plus the arterial module and `-COL1A1`[r1].
- **Cluster names carry markers**: `E15-arteries-CLU` is a 15-character figure label, not a formal taxonomy; keep it in `aliases` and anchor identity on markers[r1].
- **"Collagen-low" is a relative statement** within the EC compartment (collagen-formation AUCell score), not absence of basement-membrane collagen; endothelial cells still express `COL4A1/COL4A2` at baseline in other states[r1].
- **EC scarcity drives the analysis**: median EC abundance in the TME is only **~2.8%** (range ~0.5% NPC to ~6.6% LIHC) with no prior cell sorting, so per-subset proportions carry platform-level capture variability — NT/T residual estimates for rare subsets like this one are the least stable part of the atlas[r1].
- **Residual integration bias**: sample sizes are imbalanced across cancers and platforms differ in rare-cell capture, so a "NT-enriched" call can partly reflect which cancer types contributed the NT samples[r1].
- **Arteries are a small compartment**: the arterial subsets are low-abundance overall, so `E15` vs `E16` proportions per cancer type are noisy and no per-cancer effect size is claimed[r1].
- **No protein or spatial validation at subset level**: the atlas is scRNA-only for fine subsets; MERFISH spatial validation was used for the two clinical poles (CXCR4⁺ tip vs ICAM1⁺ vein), not for the arterial collagen-low state[r1].
- **Not a clinical biomarker**: do not report this state as prognostic — the clinical associations belong to E02/E06 alone, and even compartment-level (tip vs vein) signatures showed no significant clinical association[r1].

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- Child state of [[endothelial_cell]]; member of the E01–E18 pan-cancer TEC taxonomy registered in [[pan_cancer_tec_atlas_li2024]].
- **Polarity partner**: [[endothelial_artery_col1a1_activated]] (E16) — the two arterial states define the collagen polarity axis inside one compartment, which is why [[angiogenesis_collagen_formation_coupling]] treats collagen formation as a *state transition* axis rather than a fixed lineage property.
- **Resource**: pan-cancer EC portal `http://pan-endo.cancer-pku.cn/`[r1].
- **Open question**: whether the CLU-high collagen-low state represents a quiescent arterial phenotype selectively lost during tumor angiogenesis, or relative dilution by expansion of the tumor-enriched arterial/collagen state, cannot be resolved from compositional data alone.