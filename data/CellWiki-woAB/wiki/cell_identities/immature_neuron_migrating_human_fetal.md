---
id: immature_neuron_migrating_human_fetal
type: cell_identity
granularity: cell_type
title: Immature / Migrating Human Fetal Neuron (INA+ DAB1+ VLDLR+ DSCAM+; STMN2+ mantle zone)
aliases: [Immature neuron, Migrating neuron, IMN, Migrating immature neuron, NRXN3+ mantle-zone neuron]
cl_id: CL:0000678
parent: neuron
confused_with: [neuroblast_nhlh1_human_developing, neuronal_ipc_human_developing, neuron, dlpfc_laminar_excitatory_layer_gradient]
core_signature:
  rna:
    pos: [INA, DAB1, VLDLR, DSCAM, STMN2, NRXN3]
    lo: [SOX2, EOMES]
    neg: [DLX2]
---

# Immature / Migrating Human Fetal Neuron (INA+ DAB1+ VLDLR+ DSCAM+; STMN2+ mantle zone)

> Post-migratory-by-program, pre-mature neuron of the first-trimester human brain: `+INA/+DAB1/+VLDLR/+DSCAM` with a `+STMN2` mantle-zone occupancy; the first differentiated neuronal state downstream of [[neuroblast_nhlh1_human_developing]][r1].

## Contexts

### Homo sapiens · Brain (normal / first trimester, 5–14 p.c.w.)
- **RNA** (`10x Chromium 3' v2/v3 scRNA`, 26 embryos, 1.67M cells): +INA[r1], +DAB1[r1], +VLDLR[r1], +DSCAM[r1], +STMN2[r1], +NRXN3[r1], lo:SOX2[r1], lo:EOMES[r1]
- **Spatial occupancy**: **mantle zone** — the differentiated compartment external to the SVZ; `STMN2`/`NRXN3` mantle-zone population is already present at **5 p.c.w.**, the earliest timepoint of the atlas[r1]. See [[eel_fish_spatial]].
- **Reelin-pathway reception program**: `DAB1` (Reelin signal transducer) and `VLDLR` (Reelin receptor) are co-expressed by the post-migratory neuron — i.e. the receptive apparatus, not the Cajal–Retzius `RELN` source[r1]. The pontine `RELN+` Cajal–Retzius branch is a separate minor lineage within the pallial EMX1+ compartment ([[cortical_excitatory_pallial_lineage_emx1_human_fetal]])[r1].
- **Migration/axon-guidance module**: `DSCAM` plus `INA`(internexin) and `STMN2` — the same ECM/axon-guidance shift that defines the late radial-glia/glioblast program reappears here[r1]. See [[radial_glia_late_early_human_fetal_program]].
- **Age dynamics**: neuron fraction stays roughly **constant** across 5–14 p.c.w. while radial glia decline and neuronal IPCs rise[r1]. See [[radial_glia_to_glioblast_switch_timing_cascade]].
- **Regional identity retained**: immature neurons are region-definable — region-matched neurons are the endpoint of a region-specific radial-glia lineage[r1]. See [[regional_glial_identity_retention_human_fetal]].
- **Spatial** (`EEL FISH`, 440 genes, 3 sagittal sections; `10x Visium`, 8 sections): used to validate cluster identity against anatomical domains[r1].
- **Protein**: not assayed — the atlas is RNA-only for its own data (no CITE-seq / immunostaining arm)[r1].

## Distinguishing

- **vs [[neuroblast_nhlh1_human_developing]]**: neuroblast is `+NHLH1/+PPP1R17/+NEUROD4`, SVZ-localised, `-DAB1/-VLDLR`; immature neuron drops the germinal-zone module and takes up the Reelin-reception + axon-guidance program while moving into the mantle zone[r1].
- **vs [[neuronal_ipc_human_developing]]**: the neuron-like IPC (`+BCL11B/+NEUROD6/+INA`) already expresses `INA` but is still germinal-zone, cycling (mostly S phase) and `EOMES`-scored; the immature neuron is post-mitotic, `EOMES`-low, and mantle-zone[r1]. Because `INA` is shared, **use cycle phase + zone/marker combination**, not `INA` alone.
- **vs [[neuron]] (mature)**: this page is the *pre-mature* state; pan-neuronal `SNAP25/SYT1/SYP/RBFOX3` gating belongs to the mature neuron page and is not the discriminator used here[r1].
- **vs the Cajal–Retzius branch**: `RELN+` Cajal–Retzius cells are a minor pallial lineage of their own; `DAB1+/VLDLR+` marks the *receiving* neuron, so the two are complementary, not redundant[r1].
- **vs the GABAergic (DLX2+) interneuron lineage**: the pallial excitatory immature neuron is `-DLX2`; `DLX2` is the ganglionic-eminence lineage gate and is also the reason the ventral forebrain trajectory is tracked separately (it is `NHLH1`-negative as well)[r1]. See [[forebrain_gabaergic_radial_glia_dlx2_human_fetal]].

## Annotation Pitfalls

- **`INA` is shared across three states**: neuron-like IPC, immature neuron, and maturing neurons all read `INA+`; the atlas explicitly used a **72-gene differentiation program** (`INA`, `STMN2`, `SNAP25`, `BCL11B`) plus total-UMI behaviour to place the transition — a single `INA+` call cannot place a cell on that axis[r1]. See [[g1_to_s_ipc_fate_decision_umi_and_72_gene_program]].
- **`STMN2+` mantle-zone does not mean "mature"**: this is a 5–14 p.c.w. fetal compartment; there is no laminar/sublaminar maturity grading here, and adult layer-marker logic ([[dlpfc_laminar_excitatory_layer_gradient]]) does not transfer to first-trimester tissue[r1].
- **Zone assignment depends on the spatial arm**: SVZ vs mantle occupancy is asserted by EEL FISH domain mapping (440 genes, 3 sagittal sections) and Visium (8 sections); sagittal-only sampling plus damaged regions are explicit atlas caveats, so a cluster with weak zone signal may simply lack spatial support[r1].
- **Donor and sampling asymmetry**: 26 embryos across 5–14 p.c.w. with **uneven temporal sampling** and incomplete 13–14 p.c.w. coverage; do not read a per-age ratio difference as biology without checking per-age cluster support[r1].

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Canonical Cell Ontology anchor: `CL:0000678` (immature neuron); `parent: neuron` is the lineage anchor, consistent with `CL:0000540` for [[neuron]].
- **Program-level summary**: this state = Reelin-pathway reception (`DAB1`/`VLDLR`) + migration/axon guidance (`DSCAM`, `INA`, `STMN2`) + mantle-zone placement, on top of regional identity inherited from radial glia[r1].
- **Zonal logic of the atlas**: VZ (radial glia) → SVZ (IPC, neuroblast) → mantle zone (immature/migrating neuron) is the spatial backbone that EEL FISH domains independently support[r1].