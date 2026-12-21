# CellWiki v3 Dossier — `nowakowski_2017_science`

## Spatiotemporal Gene Expression Trajectories of the Human Developing Cortex (Nowakowski et al., 2017)

### Source & Scope

Nowakowski, T.J. et al. (2017) *Science* 358:1318–1323 (`10.1126/science.aap8809`). Single-cell RNA-seq of microdissected germinal zone (VZ + OSVZ) and cortical plate from **13 paired PFC–V1 specimens plus MGE**, sampled across the peak neurogenic window (~post-conception weeks 7–24). **4,261 cells** sequenced; unbiased clustering, PCA/t-SNE, and WGCNA network analysis. The study's central claim is that human cortical development is organized by three **orthogonal hierarchies** — topographical (dorsal vs ventral telencephalon; PFC vs V1), typological (cell type), and temporal (maturation) — and that these are separable in gene-expression space.

### The Three-Hierarchy Model

1. **Topographical hierarchy.** The first bifurcation in expression space separates *dorsal* telencephalic radial glia (**EMX1⁺ / NKX2-1⁻**) from *ventral* (MGE) radial glia (**NKX2-1⁺ / EMX1⁻**). Importantly, PFC and V1 dorsal radial glia **intermingle completely** — the primordia of the cortical protomap are not transcriptionally segregated at the progenitor level in this window. Area identity instead emerges progressively: area-related DEG counts are nonzero in every cell type but **increase monotonically along neuronal differentiation, peaking in maturing excitatory neurons**. The authors interpret this as a protomap that is *cascaded forward* rather than pre-formed, and conclude development is **cell-type-centric rather than lamina-centric**.

2. **Temporal hierarchy.** Two orthogonal pseudotime axes are computed from age-correlated coexpression networks: **"pseudoage"** (chronological maturation) and **"pseudolamina"** (a VZ→OSVZ→cortical-plate depth score), with a third **"pseudodifferentiation"** axis. Plotting these as 2-D gene-expression landscapes separates **temporally conserved trajectories** (e.g. the conserved `GLI3 → EOMES → STMN2` cascade, shared across areas and even with ventral lineages) from **temporally restricted trajectories**. A key finding: **PFC radial glia mature ~3 weeks ahead of V1 radial glia** in pseudoage — an anterior-accelerated developmental clock.

3. **Typological hierarchy.** Distinct radial-glia states are resolved by subcellular/positional anatomy rather than by classical markers alone (see below), plus discrete IPC, excitatory-neuron, and inhibitory-neuron clusters.

### Radial Glia Substate Taxonomy (the paper's most portable contribution)

| State | Defining anatomy | Discriminating readout |
|---|---|---|
| **vRG** (ventricular radial glia) | bipolar, pia-spanning fiber, soma in VZ, ventricle-contacting | **DAB1⁺**, **NFATC2⁺** (gap-junction / Ca²⁺ signalling), **pS6^low** |
| **oRG** (outer radial glia) | delaminated soma in OSVZ, basal fiber retains pial contact | **DAB1⁺**, **GLI2⁺** (Shh-linked, young oRG), **mTOR modulators enriched**, **pS6^high** |
| **tRG** (truncated radial glia) | soma in VZ, truncated basal fiber | **DAB1⁻**, pS6^low |
| **IPC** (intermediate progenitor) | germinal-zone, non-fiber | distinct cluster, pS6 < oRG |

The **pS6/mTOR axis** is the operational separator: oRG is selectively pS6-high relative to vRG, tRG and IPC, supporting the authors' argument that **oRG is the selectively mTOR-vulnerable human RG population** — mechanistically linking this state to autism and megalencephaly. Early rg is also split by **proneural TF enrichment (NEUROG2, NEUROD6, NEUROD1⁺)**; NEUROD1 was confirmed by IHC. Early RG additionally carries an **enriched Wnt-signalling network** with gliogenic genes low and rising later.

### Area-Restricted Excitatory Neuron Programs (PFC vs V1)

- **PFC-restricted** maturing excitatory neurons: **KCNJ6⁺**; upper-layer **CPNE8⁺**; subplate **HCRTR2⁺**. Critically, PFC neurons **coexpress SATB2 + BCL11B throughout maturation**, i.e. a **dual intracortical/subcortical projection phenotype** — PFC neurons are not cleanly segregated into CPN vs SCPN classes.
- **V1-restricted** neurons: **TENM2⁺**, with **SATB2 and BCL11B segregated into discrete populations as early as 13.3 p.c.w.**
- The transition between these regimes lies at a **rostral→caudal transition zone roughly midway along the cortical sheet**, suggesting an explicitly **distinct rostral (PFC) and caudal (V1) excitatory neuronal lineage**, not merely extremal ends of a smooth gradient.

Laminar refinement is staged: coarse laminar signatures (subplate/deep-layer markers in <15.5 p.c.w.-enriched clusters; upper-layer markers in mixed-age clusters) appear early, but **fine adult-like laminar/type transcriptional refinement appears only later** — mapping to adult layer markers is limited at this stage.

### Ventral Lineage & Interneurons

MGE radial glia (**NKX2-1⁺**) produce cortical interneurons that **share a conserved differentiation network with dorsal excitatory neurons** while retaining lineage-specific modules — supporting a common core neurogenic program with a superimposed lineage signature. Other broad clusters recovered: **astrocytes, OPCs, microglia, choroid plexus, mural cells, endothelial cells**.

### Methods, Assays & Caveats

- **Assay**: plate-based scRNA-seq of microdissected VZ/OSVZ + CP tissue (paired PFC–V1, plus MGE); unbiased clustering; WGCNA coexpression networks.
- **Readouts**: pseudoage / pseudolamina / pseudodifferentiation 2-D landscapes; **pS6 immunohistochemistry** for mTOR readout; **NEUROD1 IHC**.
- **Caveats stated by the authors**: substantial scRNA-seq dropout (motivating network- rather than gene-level analysis); all trajectories are computational inference, **not lineage tracing**; pseudoage is calibrated to sample age; immunofluorescence covers few markers. Data in an interactive browser (`bit.ly/cortexSingleCell`).

### Nomenclature Decisions for the Manifest

- `cortical_excitatory_pseudolineage` already exists and covers the Emx1→Eomes→Tbr1→Satb2 cascade; **reuse it as the parent** for the new rostral/caudal excitatory splits.
- `cortical_excitatory_pallial_lineage_emx1_human_fetal`, `neuroblast_nhlh1_human_developing`, `neuronal_ipc_human_developing`, `radial_glia_neurogenic`, `glioblast`, `cop_committed_oligodendrocyte_precursor_human`, `forebrain_gabaergic_radial_glia_dlx2_human_fetal` and `matthys`-based cortical neurons all already exist — this paper supplies **oRG/vRG/tRG states and the rostral-accelerated pseudoage axis**, which are new.
- New context page: human fetal neocortex PFC-V1-MGE scRNA-seq atlas (Nowakowski 2017). Distinct from `braun2023_first_trimester_human_brain_atlas` (5–14 p.c.w., full-brain) — this one is PFC/V1-paired, microdissected GZ/CP, 7–24 p.c.w.

### Discriminating Facts (for feature pages)

- **pseudoage ≠ age**: pseudoage is a network-derived maturation score whose offset (~3 wk anterior lead) is a *biological* finding, and it is separable from pseudolamina (depth) and pseudodifferentiation.
- **PFC-on intermingled, V1-on segregated** (SATB2/BCL11B) is a crisp binary area signature available from 13.3 p.c.w.
- **pS6 high in oRG only** is the operational assay for the mTOR-vulnerable state.
- Conserved core `GLI3 → EOMES → STMN2` is the temporally conserved reference cascade.

```json entity-manifest
[
  {
    "type": "context",
    "id": "human_fetal_cortex_pfc_v1_mge_scrna_nowakowski2017",
    "action": "create",
    "title": "Human Fetal Telencephalon PFC/V1/MGE scRNA-seq Atlas (Nowakowski 2017; 13 paired PFC–V1 + MGE, 4,261 cells, ~7–24 p.c.w., microdissected VZ/OSVZ + cortical plate)",
    "cl_id": null,
    "parent": null,
    "notes": "New context. Peak-neurogenesis human cortical atlas; paired rostral (PFC) vs caudal (V1) plus ventral (MGE) sampling. Not the same as braun2023_first_trimester_human_brain_atlas (full brain, 5-14 pcw) — this is microdissected germinal zone + cortical plate with area pairing and WGCNA pseudoage/pseudolamina axes. Interactive browser at bit.ly/cortexSingleCell. Key caveats: scRNA dropout, computational (not lineage-traced) pseudotime, limited IHC."
  },
  {
    "type": "cell_identity",
    "id": "radial_glia_outer_org_pS6_mtor",
    "action": "create",
    "title": "Outer Radial Glia (oRG) — DAB1+ GLI2+ pS6-high, mTOR-Pathway-Enriched, OSVZ-Delaminated",
    "cl_id": "CL:0000681",
    "parent": "radial_glia_neurogenic",
    "notes": "New cell state. Distinctive: delaminated soma in OSVZ with retained pial basal fiber; DAB1(+), GLI2(+) (young oRG, Shh-linked); enriched mTOR pathway modulators and selectively pS6-high vs vRG/tRG/IPC. Proposed human-specific population selectively vulnerable to mTOR-pathway mutations (autism, megalencephaly). pS6 IHC is the operational discriminator."
  },
  {
    "type": "cell_identity",
    "id": "radial_glia_ventricular_vrg_nfatc2",
    "action": "create",
    "title": "Ventricular Radial Glia (vRG) — DAB1+ NFATC2+ pS6-low, Ventricle-Contacting Bipolar",
    "cl_id": "CL:0000681",
    "parent": "radial_glia_neurogenic",
    "notes": "New cell state. Ventricle-contacting bipolar pia-spanning fiber, soma in VZ; DAB1(+), NFATC2(+) (gap-junction / calcium signaling); pS6 low relative to oRG. Early vRG additionally carries enriched Wnt-signaling network with gliogenic genes low-then-rising; a proneural-TF-enriched early subset is NEUROG2+/NEUROD6+/NEUROD1+ (NEUROD1 IHC-confirmed)."
  },
  {
    "type": "cell_identity",
    "id": "radial_glia_truncated_trg_dab1_neg",
    "action": "create",
    "title": "Truncated Radial Glia (tRG) — VZ-Restricted, Truncated Basal Fiber, DAB1-negative, pS6-low",
    "cl_id": "CL:0000681",
    "parent": "radial_glia_neurogenic",
    "notes": "New cell state. Distinguished from vRG by loss of the pial-spanning fiber (DAB1-negative) and from oRG by VZ retention and pS6-low status. Completes the vRG/tRG/oRG triplet defined in Nowakowski 2017."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_l23_pfc_cpne8_kcnj6",
    "action": "create",
    "title": "PFC-Restricted Maturation-Stage Excitatory Neuron — KCNJ6+ CPNE8+ (dual SATB2+/BCL11B+ co-expression)",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_pallial_lineage_emx1_human_fetal",
    "notes": "New area-restricted state. Rostral/PFC maturing excitatory neurons: KCNJ6(+) signature, upper-layer CPNE8(+); subplate variant HCRTR2(+). Defining property: SATB2 and BCL11B co-expressed throughout maturation (dual intracortical/subcortical projection phenotype) — contrasts with caudal V1 where the two are cleanly segregated by 13.3 pcw."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_v1_temm2_segregated_satb2_bcl11b",
    "action": "create",
    "title": "V1-Restricted Maturation-Stage Excitatory Neuron — TENM2+, SATB2/BCL11B Segregated (from 13.3 p.c.w.)",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_pallial_lineage_emx1_human_fetal",
    "notes": "New area-restricted state. Caudal/V1 maturing excitatory neurons: TENM2(+); SATB2 and BCL11B occupy discrete, non-overlapping populations as early as 13.3 pcw. Marks the caudal pole of the rostro-caudal excitatory lineage split; the transition zone sits roughly midway along the cortical sheet."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_rostral_caudal_area_lineage_split",
    "action": "create",
    "title": "Rostral (PFC) vs Caudal (V1) Excitatory Neuronal Lineage Split — Protomap Cascade with Progressive Area-DEG Amplification",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_pallial_lineage_emx1_human_fetal",
    "notes": "New lineage-level entity. Area-related transcriptional differences exist in every cell type (including intermingled PFC/V1 dorsal radial glia) but DEG counts climb along neuronal differentiation, peaking in maturing excitatory neurons — argued to be genuinely distinct rostral and caudal excitatory lineages rather than ends of a gradient. Laminar refinement is staged: coarse subplate/deep-layer signatures early, fine adult-like layer/type refinement late."
  },
  {
    "type": "cell_identity",
    "id": "cortical_interneuron_mge_conserved_core_network",
    "action": "create",
    "title": "MGE-Derived Cortical Interneuron — Conserved Differentiation Network Shared with Dorsal Excitatory Lineage",
    "cl_id": "CL:0000118",
    "parent": "forebrain_gabaergic_radial_glia_dlx2_human_fetal",
    "notes": "New state-level framing. NKX2-1(+) MGE lineage interneurons share a conserved differentiation network with dorsal (EMX1+) excitatory neurons while retaining lineage-specific modules — a common core neurogenic program with a superimposed lineage signature. Complements cortical_interneuron_sst_velmeshev_asd / _vip_ and the PVALB/SST/LAMP5-like entries already in KB."
  },
  {
    "type": "cell_identity",
    "id": "cortical_plate_newborn_excitatory_neuron_human_fetal",
    "action": "create",
    "title": "Newborn Cortical-Plate Excitatory Neuron — Newborn Clusters Sequentially Enrich Laminar Markers over Pseudoage",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_pallial_lineage_emx1_human_fetal",
    "notes": "New transitional state. Excitatory neurons born in the germinal zone migrate to the cortical plate and form a sequential newborn series whose laminar marker enrichment scales with pseudoage. Distinct from mature-area-restricted neurons above; provides the temporal anchor for the protomap cascade."
  },
  {
    "type": "feature",
    "id": "pseudoage_pseudolamina_pseudodifferentiation_axes",
    "action": "create",
    "title": "Tri-Axis Trajectory Decomposition — Pseudoage (maturation), Pseudolamina (VZ→OSVZ depth), Pseudodifferentiation",
    "cl_id": null,
    "parent": null,
    "notes": "New method/feature. WGCNA-derived orthogonal trajectory scores plotted as 2-D gene-expression landscapes. Enables separation of temporally CONSERVED trajectories (e.g. GLI3 -> EOMES -> STMN2, shared across areas and even with ventral lineages) from TEMPORALLY RESTRICTED ones. Explicitly computational inference, not lineage tracing; pseudoage is calibrated to sample age."
  },
  {
    "type": "feature",
    "id": "pfc_radial_glia_accelerated_maturation_pseudoage_lead",
    "action": "create",
    "title": "PFC Radial Glia Mature ~3 Weeks Ahead of V1 (Anterior-Accelerated Pseudoage Trajectory)",
    "cl_id": null,
    "parent": null,
    "notes": "New quantitative finding. PFC radial glia show an ~3-week pseudoage lead over V1 radial glia despite intermingled PFC/V1 dorsal radial glia at the progenitor stage. Provides the temporal substrate for the anterior-first protomap cascade."
  },
  {
    "type": "feature",
    "id": "pS6_mtor_readout_oRG_selective_vulnerability",
    "action": "create",
    "title": "pS6 / mTOR Readout — Selective Activation in oRG (vs vRG, tRG, IPC)",
    "cl_id": null,
    "parent": null,
    "notes": "New assay-readout feature. pS6 immunohistochemistry is the operational discriminator of oRG (pS6-high, mTOR modulators enriched relative to vRG/tRG/IPC). Mechanistic argument for selective oRG vulnerability to mTOR-pathway mutations causing autism and megalencephaly."
  },
  {
    "type": "feature",
    "id": "protomap_cascade_area_deg_amplification_along_differentiation",
    "action": "create",
    "title": "Protomap Cascade — Area-Identity DEGs Amplify Along Neuronal Differentiation (Cell-Type- Rather Than Lamina-Centric Cortical Organization)",
    "cl_id": null,
    "parent": null,
    "notes": "New framework feature. Area-related transcriptional differences are present in every cell type but their count rises monotonically with differentiation, peaking in maturing excitatory neurons; PFC neurons co-express SATB2+BCL11B while V1 neurons segregate them from 13.3 pcw. Rostro-caudal transition zone sits midway along the cortical sheet."
  },
  {
    "type": "feature",
    "id": "conserved_neurogenic_core_network_gli3_eomes_stmn2",
    "action": "create",
    "title": "Temporally Conserved Neurogenic Core Cascade GLI3 → EOMES → STMN2 (area- and lineage-shared)",
    "cl_id": null,
    "parent": null,
    "notes": "New feature. Reference conserved trajectory surfaced by the pseudoage/pseudolamina landscapes; shared across rostral and caudal areas and across dorsal excitatory and ventral interneuron lineages — the baseline against which temporally restricted trajectories are identified."
  },
  {
    "type": "assay",
    "id": "wna_coexpression_network_microdissected_cortex_scrna",
    "action": "create",
    "title": "Plate-based scRNA-seq of Microdissected Germinal Zone (VZ/OSVZ) + Cortical Plate with WGCNA Coexpression Network Analysis",
    "cl_id": null,
    "parent": null,
    "notes": "New assay/protocol entry. Microdissected VZ/OSVZ + CP from 13 paired PFC-V1 specimens plus MGE, 4,261 cells; unbiased clustering + PCA/t-SNE; WGCNA used to mitigate scRNA-seq dropout; network-derived age-correlated and lamina-correlated modules generate the pseudoage/pseudolamina scores. Paired with pS6 and NEUROD1 immunohistochemistry."
  }
]
```