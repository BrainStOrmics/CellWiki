---
id: neuronal_ipc_human_developing
type: cell_identity
granularity: cell_type
title: Neuronal Intermediate Progenitor (EOMES/NHLH1/NEUROD4+; radial-glia-like vs neuron-like; mostly S phase)
aliases: [Neuronal IPC, IPC, Intermediate progenitor, EOMES+ IPC, Tbr2+ IPC, nIPC]
cl_id: null
parent: neuroblast_nhlh1_human_developing
confused_with: [neuroblast_nhlh1_human_developing, radial_glia_neurogenic, immature_neuron_migrating_human_fetal]
core_signature:
  rna:
    pos: [EOMES, NHLH1, NEUROD4, SOX2, BCL11B, NEUROD6, INA]
    lo: [HES1]
  protein:
    pos: [EOMES]
---

# Neuronal Intermediate Progenitor (EOMES/NHLH1/NEUROD4+; radial-glia-like vs neuron-like; mostly S phase)

> Transit-amplifying progenitor between region-specific radial glia and [[neuroblast_nhlh1_human_developing]]; scored by `EOMES/NHLH1/NEUROD4`, **mostly in S phase**, and split into a radial-glia-like (`SOX2+`) and a neuron-like (`BCL11B+/NEUROD6+/INA+`) subtype[r1].

## Contexts

### Homo sapiens · Brain (normal / first trimester, 5–14 p.c.w.)
- **RNA** (`10x Chromium 3' v2/v3 scRNA`, 26 embryos, 1.67M cells): +EOMES[r1], +NHLH1[r1], +NEUROD4[r1], lo:HES1[r1]; cell-cycle distribution **skewed to S phase**, with a **longer S phase than radial glia**[r1]
- **Two subtypes**[r1]:
  - **Radial-glia-like IPC**: +SOX2[r1] — retains the progenitor program
  - **Neuron-like IPC**: +BCL11B[r1], +NEUROD6[r1], +INA[r1] — differentiation program already engaged
- **Fate-decision locus**: the radial-glia-like→neuron-like switch is resolved at the **late-G1 / early-S** boundary, marked by **72 differentiation-associated genes** (`INA`, `STMN2`, `SNAP25`, `BCL11B`) and **`SOX2` loss**; neuron-like IPCs carry **higher total UMI across the whole cycle**, and the differentiation transition occurs shortly after M phase[r1]. See [[g1_to_s_ipc_fate_decision_umi_and_72_gene_program]].
- **Non-cycling IPCs**: the atlas allows that non-cycling IPCs may represent **direct radial-glia→neuron differentiation** rather than a stalled cycle state[r1].
- **Regional patterning retained**: IPCs from different regions keep their source radial-glia identity, so IPC clusters are region-definable[r1]. See [[regional_glial_identity_retention_human_fetal]].
- **Age dynamics**: the neuronal IPC fraction **rises with age** across 5–14 p.c.w. while radial glia decline[r1]. See [[radial_glia_to_glioblast_switch_timing_cascade]].
- **Subtype marker on the temporal axis**: `HOPX` marks late radial glia/IPC; `NHLH2` marks early neuroblast[r1]. See [[radial_glia_late_early_human_fetal_program]].
- **In the excitatory lineage**: IPCs form their own **cell-cycle loop** within the EMX1+ pallial lineage, with an inside-out maturation gradient (older cells at the loop periphery)[r1]. See [[cortical_excitatory_pallial_lineage_emx1_human_fetal]].
- **Spatial** (`EEL FISH`, 440 genes): EEL FISH domains were used to place cluster-derived IPC populations back onto SVZ anatomy[r1]. See [[eel_fish_spatial]].
- **Protein**: not assayed (dissociation scRNA + EEL FISH RNA only); `EOMES`/`TBR2` immunostaining is not part of this atlas[r1].

## Distinguishing

- **vs [[neuroblast_nhlh1_human_developing]]**: the neuroblast is the `NHLH1+/PPP1R17+/NEUROD4+` SVZ output state, largely non-cycling and `SOX2`-low; the IPC is transit-amplifying, **mostly S phase** (`MKI67`-positive cycling fraction), and carries the `EOMES` score[r1]. `EOMES` + cycle phase is the operative split.
- **vs [[radial_glia_neurogenic]]**: neurogenic radial glia are `HES1+ SOX2+` and **predominantly G1**; IPC show reduced `HES1` and a **longer S phase** than radial glia[r1].
- **vs [[immature_neuron_migrating_human_fetal]]**: the neuron-like IPC already carries `BCL11B/NEUROD6/INA` but still sits in the germinal compartment; the immature neuron is `+DAB1/+VLDLR/+DSCAM` and mantle-zone (`STMN2+`)[r1].
- **Do not read `SOX2+` as "still radial glia"**: the radial-glia-like IPC subtype is the deliberate boundary case — `SOX2` is retained there while the neuron-like subtype loses it, and the atlas treats the two as IPC subtypes rather than separate types[r1].

## Annotation Pitfalls

- **UMI content is a confounder, not a nuisance**: neuron-like IPCs have higher total UMI **across the cell cycle**, so library size complicates naive cluster boundaries between the two IPC subtypes; the authors resolve the split by the 72-gene differentiation program in a cycle-controlled analysis[r1]. Do not re-derive the split from raw UMI alone.
- **Short-window artifact risk**: total UMI and the differentiation program both shift shortly after M phase — a cluster harvested at one cycle phase will look "more differentiated" than the same biology sampled at another[r1].
- **Granularity boundary is arbitrary**: the atlas itself notes the radial-glia→glioblast boundary was drawn arbitrarily; the same caution applies when deciding whether a cell is "radial-glia-like IPC" versus "neurogenic radial glia"[r1].
- **Cell-cycle removal before clustering hides the axis**: IPCs are mostly S phase, so cell-cycle-regressed embeddings flatten exactly the state the annotation depends on — inspect cycle phase explicitly alongside cluster identity[r1].

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- No `cl_id` assigned: the atlas reports neuronal IPC as an EOMES/NHLH1/NEUROD4-scored state with two subtypes rather than a single Cell Ontology term; `parent` is set to [[neuroblast_nhlh1_human_developing]] to encode the lineage position (radial glia → IPC → neuroblast → neuron).
- **Cycle architecture is the discriminative feature**: longer S phase than radial glia + mostly-S distribution + higher total UMI in the neuron-like subtype together separate this compartment from both its parent and its child state[r1].
- **Regional identity is preserved through the IPC**, which is why region-matched neurons can be produced from region-specific radial glia ([[regional_glial_identity_retention_human_fetal]]).