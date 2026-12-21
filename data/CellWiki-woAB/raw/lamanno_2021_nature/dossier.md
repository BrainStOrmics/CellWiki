# Dossier: Molecular Architecture of the Developing Mouse Brain (La Manno et al. 2021, Nature)

## 1. Study Design & Technical Scope

| Attribute | Detail |
|---|---|
| **Reference** | La Manno G. et al., *Nature* 2021, DOI 10.1038/s41586-021-03775-x |
| **Assay** | Droplet scRNA-seq (10x Genomics Chromium Single Cell Kit v1) |
| **Scale** | 96 samples, 292,495 high-quality cells, 942 clusters |
| **Window** | Embryonic day E7 – E18, CD-1 mouse |
| **Depth** | Mean 5,766 UMIs / 1,934 genes per cell |
| **Spatial anchor** | HybISS in-situ sequencing (119 genes) at E10.5; Voxhunt mapping to Allen Developing Mouse Brain ISH (E11/E13) |
| **QC** | Modified DoubletFinder (cluster-avg score > 0.3); cells < 2,000 UMIs excluded; blood-contaminated clusters removed |
| **Annotation** | Cytograph trinarization rules (gene +/- definitions) — automated, rules-based annotation |
| **Visualization** | tSNE (perplexity=150, exaggeration=1.5) — visualization only |

**Technical caveats.** RNA content per cell declines with developmental age, except in the most mature neuronal clusters. Unspliced RNA fraction is elevated in postmitotic cells. Erythrocytes show extreme UMI-per-gene skew (very high UMI, very low gene count) and populate "disconnected non-neuroepithelial islets" in the embedding alongside microglia and vascular cells.

---

## 2. Early Embryo (E7–E8): Gastrulation → Neurulation

- **Primitive streak cells**: `Pou5f1+`, `T+` (brachyury).
- **Non-neural lineage-restricted progenitors**: `Foxa2+`, `Krt8+`.
- **Early neuroepithelial cells**: `Pax6+`, `Hes3+`.
- **Neuromesodermal progenitor (NMP)** cluster: `Cdx4+`, `Cdx1+`, caudal Hox genes — the posterior growth engine.
- **12 neuroepithelial clusters** share a common stem-gene module (`Fez1+`, `Sox3+`, `Pax6+`, `Pdzph1+`) while diverging in spatial patterning genes:
  - **NEpitA1–A3** — forebrain / anterior neural ridge / eye field
  - **NEpitMd** — midbrain; **NEpitMH** — midbrain–hindbrain boundary; **NEpitH** — hindbrain; **NEpitC** — spinal cord; **NEpitML** — midline; **NEpitB** — neural fold (mediolateral pattern)
- **Early neuroblasts (ENbl)**: `Nhlh1+`, `Nhlh2+`; transcriptomically heterogeneous, enriched for midbrain/hindbrain signature with low telencephalic genes — **the first-born neurons appear posteriorly**, a spatial-statistical reading of neurogenesis onset order.

**Feature — NEpit spatial-axis divergence.** A shared canonical neuroepithelial stem program plus octant-specific patterning repertoires means the earliest embryonic brain is a mosaic of regionalized stem pools rather than a uniform sheet.

---

## 3. Secondary Organizers (E9–E11)

Radial-glia-like, morphogen-secreting cells are resolved into functionally distinct organizer populations — the transcriptional validation of developmental organizer theory.

### Ventralizing organizers (`Shh+`, 4 clusters)

| Organizer | Discriminating markers |
|---|---|
| Hypothalamic floor plate | `Shh+`, `Dlk1+` (Notch ligand); notably `Spon1−`, `Ntn1−` (unique) |
| Zona limitans intrathalamica (ZLI) | `Wnt5a+`, `Wnt5b+`, `Lrtm1+`, `Pappa+` |
| Mesencephalic floor plate | `Wnt5a/Wnt5b/Lrtm1` shared + `Dkk2+` (discriminative) |

### Dorsalizing organizers (`Wnt/Bmp+`, 4 clusters)
Shared module: `Wnt9a+`, `Wnt3a+`, `Rspo1+`, `Rspo3+`, `Bmp6+`.
- **Cortical hem**: `Wnt7b+`, `Rspo2+`
- **Roof plate**: `Wnt3+`, `Fzd10+`
- **Mesencephalic roof plate**: `Ntf3+`
- **Rhombencephalic roof plate**: `Sost+`

### Additional organizer classes
- **Fgf-expressing boundary inducers** (3 clusters) at regional boundaries.
- **Neuregulin-expressing antihem organizers** (2 clusters), appearing later in development.

**Validation.** HybISS in-situ sequencing at E10.5 resolves 40 embryonic territories, each with a unique signaling/patterning repertoire — the spatial ground truth for the organizer census.

---

## 4. Radial Glia → Glioblast Transition (E12–E16)

- **Neurogenic radial glia**: `Neurog2+`, `Dlx2+`; ~89% of 600+ cell-cycle genes enriched here. Regionally split into discrete clusters — neurogenic radial glia **retain** positional identity.
- **Glioblasts (glial-committed)**: `Tnc+`, `Egfr+`, `Olig1+`, `Olig2+`, `Aqp4+`, `Stat3+`, plus glutamate and GABA receptor genes. ~6,000 genes enriched in the glioblast-vs-radial-glia contrast — the largest transcriptional divergence event in embryonic brain development.
  - **Telencephalic-biased glioblasts** → support the astrocyte lineage.
  - **Non-telencephalic glioblasts / OPCs** are of mixed forebrain/midbrain/hindbrain origin.
- **Pre-OPC state (earliest gliogenic, ~E12–E13)**: `Egfr+` with Notch ligands `Dll1+`, `Dll3+`, `Dll4+`; high `Olig1`, `Olig2`, `Crlf1+` (soluble Cntfr pathway). Closely related to OPCs.
- **Astrocytes** first appear ~E15: `Gfap+`, `Agt+`, `Aqp4+`.

**Lineage-regionalization asymmetry.** OPCs/oligodendrocyte lineage **lose** regional identity once committed; neurogenic radial glia retain region-specific clusters. A TF-based region classifier trained on glioblasts/OPCs still recovers low-level region-defining genes, implying regional identity is *attenuated*, not erased.

---

## 5. Neuronal Lineages

### Pan-neuronal neuroblast state
At and just after cell-cycle exit (all lineages except glial): `Nhlh1+`, `Nhlh2+`, `Ebf1+`, `Ebf2+`, `Ebf3+`. Ebf1–3 and HPF are shared across lineages; the **forebrain GABAergic lineage lacks Nhlh1** (and shows low Nhlh2) — a lineage-specific exception to the pan-neuronal neuroblast program.

### Cortical excitatory pseudolineage (E11–E18, ordered program)
`Emx1` → `Eomes` → `Tbr1` → `Satb2`. Timing validated orthogonally against the Allen ISH atlas. Forebrain excitatory vs all other neurons are transcriptionally separate clades — mirroring the adult Zeisel 2018 separation, i.e. the forebrain excitatory clade is an early-emerging, conserved transcriptional division.

### Forebrain GABAergic pseudolineage
Derived from `Dlx2`-positive radial glia; lacks `Nhlh1`. Core lineage marker axis: `Dlx2+` → `Gad1/2+` interneuron precursors.

---

## 6. Non-Neural & Meningeal Lineages

- **Neural crest → VLMC / brain fibroblast-like / meningeal lineage**: emerges E8–E10, differentiates E10–E16, and forms the two meningeal layers (**pia** and **arachnoid**).
- **Disconnected non-neuroepithelial islets** in the embedding: microglia, erythrocytes (primitive vs definitive erythropoiesis as separate islets), and vascular cells — non-neural lineages that should not be merged with the neuroepithelial manifold.
- **Pseudolineage (RNN geodesic tree; early NEpit root)**: pia and arachnoid descend from cranial neural crest; astrocytes and OPCs descend from distinct but closely related radial glia.

---

## 7. Human Glioblastoma Comparison

Five GBM + one anaplastic astrocytoma profiled against a combined reference of 942 developmental + 265 adolescent clusters.

| Compartment | Ploidy | Transcriptional match |
|---|---|---|
| **Proliferating tumor progenitors** | Aneuploid | **Embryonic** types (radial glia, neuroblasts); proliferating progenitors present in every tumor |
| **Differentiated tumor cells** | Aneuploid | Adult astrocytes — phenotypically close to embryonic progenitors |
| **Immune cells** | Euploid | Adult immune cells |
| **Oligodendrocytes** | Euploid | Adult |
| **Vascular cells** | Euploid | **Embryonic** vascular type — indicative of ongoing angiogenesis |

**Sample-level heterogeneity.** Anaplastic astrocytoma uniquely exhibited a B/T-cell response. The most proliferative GBM (SF11215) was nearly devoid of immune cells. One exception (SF11159) showed neural matching to an adult type.

**Interpretation.** Tumor aneuploid cells recapitulate an *embryonic* developmental state (progenitor-like), whereas the euploid stroma is largely adult — except vasculature, which reverts to an embryonic angiogenic program. This makes the developmental atlas a direct classification reference for tumor cell state, not merely a descriptor of normal biology.

---

## 8. Entities Grounded in This Paper

### Assays
- **10x 3' scRNA-seq** (`scrna_10x_3p`) — the primary droplet platform (Chromium v1).
- **In-situ sequencing (HybISS)** — 119-gene targeted spatial readout at E10.5; nearest catalog assay family is `xenium_spatial` (padlock-probe ISS). Needs a new assay entity for HybISS.
- **Voxhunt** — computational spatial mapping to Allen Developing Mouse Brain ISH (E11/E13). New assay/feature.
- **Cytograph trinarization auto-annotation** — rules-based gene+/- annotation engine. New assay/feature.
- **Modified DoubletFinder + UMI threshold QC** — extends `computational_cell_gating_scrna`.

### Cell identities (new)
1. `neuroepithelial_early_embryo` — 12-cluster NEpit family (Fez1+/Sox3+/Pax6+/Pdzph1+), regionally split.
2. `neuromesodermal_progenitor` — Cdx1/Cdx4+, caudal Hox.
3. `early_neuroblast_nhlh` — ENbl; Nhlh1/2+, posteriorly first.
4. `secondary_organizer_shh_floor_plate` — hypothalamic floor plate / ZLI / mesencephalic floor plate.
5. `secondary_organizer_wnt_dorsal` — cortical hem / roof plate / mesencephalic roof plate / rhombencephalic roof plate.
6. `radial_glia_neurogenic` — Neurog2+/Dlx2+, 89% cell-cycle genes, regionally retained.
7. `glioblast` — Tnc+/Egfr+/Olig1/2+/Aqp4+/Stat3+.
8. `pre_opc_early_gliogenic` — Egfr+ Dll1/3/4+ Olig1/2+ Crlf1+.
9. `forebrain_gabaergic_lineage` — Dlx2+ radial-glia-derived; Nhlh1-negative.
10. `cortical_excitatory_pseudolineage` — Emx1 → Eomes → Tbr1 → Satb2.
11. `meningeal_vlmc_neural_crest` — pia/arachnoid from cranial neural crest (updates `vlmc_meningeal_fibroblast`).

### Features (new)
- NEpit octant spatial-patterning divergence.
- Organizer morphogen repertoire taxonomy (Shh-ventral vs Wnt/Bmp-dorsal, Fgf boundary inducers, Neuregulin antihems).
- Glioblast-vs-radial-glia 6,000-gene divergence transition.
- Regional identity loss in OPC commitment (early gliogenicity).
- Cortical excitatory temporal program (Emx1→Eomes→Tbr1→Satb2).
- Neuronal "first-birth posterior" gradient.
- Aneuploid-embryonic / euploid-adult tumor-reference mapping (GBM dedifferentiation signature).
- Embryonic vascular program reactivation in GBM (angiogenesis).

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "mouse_embryonic_brain_development_lamanno2021",
    "action": "create",
    "title": "Mouse Embryonic Brain Developmental scRNA-seq Atlas (La Manno 2021; E7-E18, 292,495 cells, 942 clusters)",
    "cl_id": null,
    "parent": null,
    "notes": "Droplet scRNA-seq (10x Chromium v1) of 96 samples across E7-E18 CD-1 mouse brain; HybISS 119-gene in-situ sequencing at E10.5; Voxhunt mapping to Allen Developing Mouse Brain ISH (E11/E13); Cytograph trinarization auto-annotation; modified DoubletFinder QC. Includes 5 GBM + 1 anaplastic astrocytoma comparison."
  },
  {
    "type": "cell_identity",
    "id": "neuroepithelial_early_embryo",
    "action": "create",
    "title": "Early Embryonic Neuroepithelial Cell (12-cluster NEpit family; Fez1+ Sox3+ Pax6+ Pdzph1+, E7-E9)",
    "cl_id": "CL:0002320",
    "parent": "epithelial_cell",
    "notes": "Twelve regionally distinct clusters NEpitA1-3 (forebrain/ANR/eye field), NEpitMd (midbrain), NEpitMH (midbrain-hindbrain), NEpitH (hindbrain), NEpitC (spinal cord), NEpitML (midline), NEpitB (neural fold). Shared stem module (Fez1/Sox3/Pax6/Pdzph1) with divergent spatial patterning genes. Plus primitive streak (Pou5f1+ T+) and non-neural lineage-restricted (Foxa2+ Krt8+) progenitors."
  },
  {
    "type": "cell_identity",
    "id": "neuromesodermal_progenitor",
    "action": "create",
    "title": "Neuromesodermal Progenitor (NMP; Cdx1+ Cdx4+ caudal Hox+, posterior growth engine)",
    "cl_id": "CL:0002321",
    "parent": "neuron",
    "notes": "E7-E8 posteriorly positioned bipotent progenitor expressing Cdx4, Cdx1 and caudal Hox genes. Distinct from neuroepithelial clusters and from mesoderm-derived tissue."
  },
  {
    "type": "cell_identity",
    "id": "early_neuroblast_nhlh",
    "action": "create",
    "title": "Early Embryonic Neuroblast (ENbl; Nhlh1+ Nhlh2+, post-mitotic, posterior-first)",
    "cl_id": "CL:0000233",
    "parent": "neuron",
    "notes": "E8-E10 heterogeneous early neuroblast population; enriched midbrain/hindbrain signature, low telencephalic genes -> first-born neurons appear posteriorly. Shared module across all lineages: Nhlh1, Nhlh2, Ebf1-3."
  },
  {
    "type": "cell_identity",
    "id": "secondary_organizer_shh_ventral",
    "action": "create",
    "title": "Shh+ Ventralizing Secondary Organizer (ZLI, hypothalamic floor plate, mesencephalic floor plate; E9-E11)",
    "cl_id": "CL:0002320",
    "parent": "neuroepithelial_early_embryo",
    "notes": "Radial-glia-like morphogen-secreting organizers. Hypothalamic floor plate Shh+ Dlk1+ Spon1- Ntn1-; ZLI Wnt5a+ Wnt5b+ Lrtm1+ Pappa+; mesencephalic floor plate shares Wnt5a/Wnt5b/Lrtm1 + Dkk2+."
  },
  {
    "type": "cell_identity",
    "id": "secondary_organizer_wnt_bmp_dorsal",
    "action": "create",
    "title": "Wnt/Bmp+ Dorsalizing Secondary Organizer (cortical hem, roof plate, mesencephalic/rhombencephalic roof plate)",
    "cl_id": "CL:0002320",
    "parent": "neuroepithelial_early_embryo",
    "notes": "Shared module Wnt9a/Wnt3a/Rspo1/Rspo3/Bmp6. Cortical hem Wnt7b+ Rspo2+; roof plate Wnt3+ Fzd10+; mesencephalic roof plate Ntf3+; rhombencephalic roof plate Sost+. Accompanied by 3 Fgf boundary-inducer clusters and 2 later Neuregulin antihem organizers."
  },
  {
    "type": "cell_identity",
    "id": "radial_glia_neurogenic",
    "action": "create",
    "title": "Neurogenic Radial Glia (Neurog2+ Dlx2+; regionally retained, ~89% cell-cycle genes enriched)",
    "cl_id": "CL:0000082",
    "parent": "neuroepithelial_early_embryo",
    "notes": "E12-E16 neurogenic radial glia; regionally split into distinct clusters retaining positional identity (contrast: OPC lineage loses regional identity). Enriched for ~89% of 600+ cell-cycle genes. Forebrain GABAergic lineage descends from Dlx2+ radial glia."
  },
  {
    "type": "cell_identity",
    "id": "glioblast",
    "action": "create",
    "title": "Glioblast (glial-committed progenitor; Tnc+ Egfr+ Olig1+ Olig2+ Aqp4+ Stat3+, ~6,000 genes enriched vs radial glia)",
    "cl_id": "CL:0002086",
    "parent": "radial_glia_neurogenic",
    "notes": "E12-E16 glial-committed progenitors carrying glutamate and GABA receptor genes. Telencephalic-biased glioblasts support astrocyte lineage; non-telencephalic glioblasts/OPCs mixed forebrain/midbrain/hindbrain origin. ~6,000 genes differ from neurogenic radial glia - the largest transition in embryonic brain."
  },
  {
    "type": "cell_identity",
    "id": "pre_opc_early_gliogenic",
    "action": "create",
    "title": "Pre-OPC (Earliest Gliogenic Progenitor; Egfr+ Dll1+ Dll3+ Dll4+ Olig1+ Olig2+ Crlf1+)",
    "cl_id": "CL:0002086",
    "parent": "glioblast",
    "notes": "E12-E13 earliest gliogenic state; Notch-ligand-high (Dll1/3/4) and Crlf1+ (soluble Cntfr pathway); closely related to OPCs. Marks the onset of oligodendrocyte-lineage commitment and the loss of regional identity in the OPC lineage."
  },
  {
    "type": "cell_identity",
    "id": "forebrain_gabaergic_lineage",
    "action": "create",
    "title": "Forebrain GABAergic Neuronal Lineage (Dlx2+ radial-glia precursor; Nhlh1-negative)",
    "cl_id": "CL:0000118",
    "parent": "neuron",
    "notes": "Derived from Dlx2-positive radial glia; notable exception to the pan-neuronal neuroblast program: lacks Nhlh1 (low Nhlh2), whereas Ebf1-3/HPF remain shared. Distinguished from the transcriptionally separate forebrain excitatory clade."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_pseudolineage",
    "action": "create",
    "title": "Cortical Excitatory Neuron Pseudolineage (Emx1 -> Eomes -> Tbr1 -> Satb2; E11-E18 ordered program)",
    "cl_id": "CL:0002609",
    "parent": "neuron",
    "notes": "Temporal transcription-factor cascade Emx1 -> Eomes -> Tbr1 -> Satb2; timing validated by Allen Developing Mouse Brain ISH. Forebrain excitatory neurons form a clade transcriptionally separate from all other neurons, matching the adult Zeisel 2018 separation."
  },
  {
    "type": "cell_identity",
    "id": "meningeal_vlmc_neural_crest",
    "action": "create",
    "title": "Meningeal VLMC / Brain Fibroblast-Like Lineage (cranial neural crest-derived; pia and arachnoid, E8-E16)",
    "cl_id": "CL:0000057",
    "parent": "vlmc_meningeal_fibroblast",
    "notes": "Neural crest origin E8-E10, differentiating E10-E16, forming the two meningeal layers (pia and arachnoid). RNN geodesic pseudolineage rooted in early neuroepithelium recovers pia/arachnoid descent from cranial neural crest."
  },
  {
    "type": "feature",
    "id": "neuroepithelial_octant_spatial_divergence",
    "action": "create",
    "title": "Neuroepithelial Octant Spatial-Patterning Divergence (shared Fez1/Sox3/Pax6/Pdzph1 stem module + octant-specific repertoire)",
    "cl_id": null,
    "parent": null,
    "notes": "Twelve NEpit clusters share a canonical neuroepithelial stem program while diverging across forebrain/midbrain/hindbrain/spinal-cord/midline/neural-fold positional genes; spatial ground truth from HybISS 119-gene E10.5 in-situ sequencing (40 embryonic territories)."
  },
  {
    "type": "feature",
    "id": "secondary_organizer_morphogen_repertoire",
    "action": "create",
    "title": "Secondary Organizer Morphogen Repertoire Taxonomy (Shh-ventral vs Wnt/Bmp-dorsal; Fgf boundary inducers; Neuregulin antihems)",
    "cl_id": null,
    "parent": null,
    "notes": "Transcriptional classification of morphogen-secreting radial-glia-like organizers: 4 ventralizing Shh+ (hypothalamic floor plate, ZLI, mesencephalic floor plate), 4 dorsalizing Wnt/Bmp+ (cortical hem, roof plate, mesencephalic roof plate, rhombencephalic roof plate), 3 Fgf boundary inducers, 2 later Neuregulin antihem organizers."
  },
  {
    "type": "feature",
    "id": "glioblast_radial_glia_transition_program",
    "action": "create",
    "title": "Radial Glia -> Glioblast Transition Program (~6,000 genes; Tnc/Egfr/Olig1/Olig2/Aqp4/Stat3) with Regional-Identity Loss in OPC",
    "cl_id": null,
    "parent": null,
    "notes": "Largest transcriptional transition in embryonic brain; neurogenic radial glia retain regional clusters while the OPC/oligodendrocyte lineage loses regional identity (region-defining genes attenuated, not erased; TF region classifier still recovers low-level signals). Pre-OPC (Egfr+/Dll1,3,4+/Olig1,2+/Crlf1+) marks earliest gliogenicity."
  },
  {
    "type": "assay",
    "id": "hybiss_in_situ_sequencing",
    "action": "create",
    "title": "HybISS Targeted In-Situ Sequencing (119-gene spatial panel, E10.5 mouse brain)",
    "cl_id": null,
    "parent": null,
    "notes": "Padlock-probe ISS variant used for spatial validation of the embryonic atlas; 119 genes resolved across 40 embryonic territories at E10.5, mapped against the Allen Developing Mouse Brain ISH Atlas via Voxhunt."
  },
  {
    "type": "feature",
    "id": "aneuploid_embryonic_euploid_adult_tumor_reference_mapping",
    "action": "create",
    "title": "Glioblastoma Embryonic-State Mapping (aneuploid tumor cells -> radial glia/neuroblasts/astrocytes; euploid stroma -> adult; embryonic vasculature)",
    "cl_id": null,
    "parent": null,
    "notes": "Reference-mapping of 5 GBM + 1 anaplastic astrocytoma against 942 developmental + 265 adolescent clusters: aneuploid tumor cells match embryonic progenitors (proliferating progenitors present in every tumor); euploid immune/oligodendrocyte cells match adult; euploid vascular cells match embryonic vascular type, indicating ongoing angiogenesis. Anaplastic astrocytoma uniquely shows B/T-cell response; SF11215 nearly immune-devoid; SF11159 uniquely matches an adult neural type."
  }
]
```