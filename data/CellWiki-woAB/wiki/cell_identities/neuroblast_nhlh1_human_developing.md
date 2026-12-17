---
id: neuroblast_nhlh1_human_developing
type: cell_identity
granularity: cell_type
title: Human Developing-Brain Neuroblast (NHLH1+ PPP1R17+ NEUROD4+; subventricular zone)
aliases: [Neuroblast, NHLH1+ neuroblast, SVZ neuroblast, NRXN3+ neuroblast, Nb]
cl_id: CL:0000233
parent: neuron
confused_with: [early_neuroblast_nhlh, immature_neuron_migrating_human_fetal, neuronal_ipc_human_developing, neuroblast_postnatal]
core_signature:
  rna:
    pos: [NHLH1, PPP1R17, NEUROD4, NRXN3, STMN2]
    lo: [SOX2, HES1, EMX1]
    neg: [DLX2, MKI67]
  protein:
    pos: [STMN2]
---

# Human Developing-Brain Neuroblast (NHLH1+ PPP1R17+ NEUROD4+; subventricular zone)

> First-trimester human neuroblast: post-progenitor, pre-migratory output of region-specific radial glia, occupying the **subventricular zone (SVZ)** between ventricular zone and mantle zone; gated by `+NHLH1/+PPP1R17/+NEUROD4` with loss of the radial-glia program[r1].

## Contexts

### Homo sapiens · Brain (normal / first trimester, 5–14 p.c.w.)
- **RNA** (`10x Chromium 3' v2/v3 scRNA`, 26 embryos, 1.67M cells, 616 clusters): +NHLH1[r1], +PPP1R17[r1], +NEUROD4[r1], +NRXN3[r1], +STMN2[r1], lo:SOX2[r1], lo:HES1[r1], -MKI67[r1]
- **Regional patterning retained**: neuroblasts inherit the regional identity of the radial glia they came from, so the compartment is regionally heterogeneous rather than a single brain-wide type[r1]. See [[regional_glial_identity_retention_human_fetal]].
- **Temporal marker**: `NHLH2` defines the **early** neuroblast state within this compartment (`HOPX` marks late radial glia/IPC instead)[r1]. See [[radial_glia_late_early_human_fetal_program]].
- **Age dynamics**: neuroblast and neuron fractions stay roughly **constant** across 5–14 p.c.w. while radial glia decline and neuronal IPCs rise with age[r1].
- **Spatial** (`EEL FISH`, 440 genes, 3 sagittal sections): NHLH1-family clusters map to the SVZ band between the ventricular zone and the mantle zone; cluster-to-domain mapping via BoneFight/FISHscale[r1]. See [[eel_fish_spatial]].
- **Protein**: not assayed in this atlas (dissociation scRNA + EEL FISH RNA only); `STMN2` is recorded at transcript level[r1].

### Homo sapiens · Forebrain, ventral / ganglionic eminence (normal / first trimester)
- **RNA** (`scRNA`, DLX2+ lineage subclustering): **NHLH1 not detected** in the ventral forebrain GABAergic trajectory — the GABAergic lineage does not pass through an `NHLH1+` neuroblast state in this dataset[r1]. See [[forebrain_gabaergic_radial_glia_dlx2_human_fetal]] and [[cortical_interneuron_ganglionic_eminence_arrival_timing]].
- **Compensatory marker**: `NRXN3` — not `NHLH1` — labels the late GABAergic neuroblast population already at 5 p.c.w.[r1].

## Distinguishing

- **vs [[neuronal_ipc_human_developing]]**: IPCs carry an `EOMES/NHLH1/NEUROD4` *score* and are **mostly in S phase** (`MKI67`+ cycling, radial-glia-like `SOX2+` or neuron-like `BCL11B+/NEUROD6+/INA+` subtypes); the neuroblast is the post-progenitor, largely non-cycling, `SOX2`-low output state[r1]. Use cell-cycle phase plus `SOX2` to split them; the fate decision itself sits at the late-G1/early-S boundary ([[g1_to_s_ipc_fate_decision_umi_and_72_gene_program]])[r1].
- **vs [[immature_neuron_migrating_human_fetal]]**: the immature/migrating neuron is further differentiated — `+INA/+DAB1/+VLDLR/+DSCAM`, `+STMN2` in the **mantle zone**; neuroblast is SVZ-localised and lacks the post-migratory Reelin-pathway reception program[r1].
- **vs [[early_neuroblast_nhlh]] (mouse)**: the mouse `Nhlh1+ Nhlh2+` ENbl state is defined in a different species and atlas generation; the human page here is anchored on the human 5–14 p.c.w. atlas and must not be merged by name alone[r1].
- **vs [[forebrain_gabaergic_radial_glia_dlx2_human_fetal]]**: `NHLH1`-negativity in the `DLX2+ FOXG1+ EMX1−` ventral forebrain lineage is a **lineage discrimination feature**, not a dropout artifact — the same atlas resolves `NHLH1+` neuroblasts readily elsewhere in the brain[r1].

## Annotation Pitfalls

- **Do not equate `NHLH1+` with a single lineage**: `NHLH1` marks the pallial/excitatory neuroblast output and other non-GABAergic trajectories; it is *absent* from the GE GABAergic trajectory, so `-NHLH1` in a DLX2+ cluster is expected, not evidence of failed clustering[r1].
- **`NEUROD4` is a germinal-zone gene, not a neuron marker**: within the neuroblast it reads as a progenitor-output/germinal-zone module together with `PPP1R17`; do not use it to call maturing neurons[r1].
- **Cluster count is not the sampling unit**: the atlas resolves 616–617 clusters over 617-level granularity across uneven temporal sampling (5–14 p.c.w., incomplete 13–14 p.c.w. coverage) and coarse dissection crossing neuroanatomical boundaries — grab a marker rather than a cluster number[r1].
- **Assay note**: dissociation single cells (10x 3' v2/v3) were used here, not nuclei; the atlas's own caveats include variable dissociation delay/temperature, so stress-linked transcripts are not lineage evidence[r1]. See [[dissociation_stress_signature]].

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Canonical Cell Ontology anchor: `CL:0000233` (neuroblast); `parent: neuron` is a **lineage-level** anchor, not a claim that neuroblasts are post-mitotic neurons.
- **Regional identity is the second axis**: region-matched neurons arise because intermediate neuroblast states retain the region-specific program of their source radial glia — see [[regional_glial_identity_retention_human_fetal]].
- **Glioblast-first context**: the radial-glia→glioblast switch cascades caudal-to-rostral (hindbrain ~7.5 → midbrain ~9.5 → forebrain ~10.5 p.c.w.) yet neuroblasts/neurons hold roughly constant proportions, so neurogenesis is not simply replaced by gliogenesis on this window ([[radial_glia_to_glioblast_switch_timing_cascade]]).