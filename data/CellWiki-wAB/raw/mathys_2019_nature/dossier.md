# Dossier: Mathys et al. 2019 — Single-Cell Transcriptomic Analysis of Alzheimer's Disease (snRNA-seq, Prefrontal Cortex)

## 1. Study Design & Cohort
- **Assay**: Droplet-based **10x Genomics Chromium 3' v2 snRNA-seq** of postmortem **prefrontal cortex (BA10)** — a nuclear readout, so the nuclear-vs-cellular read-composition caveat and snRNA/scRNA concordance benchmark are both relevant interpretive frames.
- **Scale**: **80,660 single-nucleus profiles**; **70,634 nuclei** retained after QC and doublet filtering, resolved into **~6 major cell types** and **40 subpopulations** (13 Ex, 12 In, 4 Ast, 5 Oli, 3 Opc, 4 Mic, plus End/Per).
- **Cohort**: **48 ROSMAP individuals**, split **24 AD-pathology vs 24 no-pathology**, sex-balanced (12F/12M), age-matched (~86–87 y). Crucially, the pathology axis is **graded** — an *early-pathology* group (amyloid-burden-dominant, modest tangles/cognitive impairment) and a *late-pathology* group (high amyloid + tangles + global pathology + cognitive impairment). This graded design is what makes the paper able to separate *early, cell-type-specific* molecular change from *late, shared proteostasis collapse*.
- **Pipeline**: hg38 alignment, 200-UMI cutoff, Scanpy preprocessing, PCA→kNN→spectral Louvain clustering.
- **Orthogonal validation**: RT-qPCR in FACS-sorted NeuN+ nuclei (5/6 genes confirmed), bulk ROSMAP cohort (n=484), RNA in situ hybridization (RNAscope), immunohistochemistry (CRYAB/QDPR in AD white matter), and PET/MRI white-matter hyperintensity (n=505).
- **Analytic backbone**: **1,031 unique DEGs** across major cell types, with **~95% cell-type specificity** — a finding that directly motivates the "single-cell perturbations are largely cell-type-private" interpretation and simultaneously exposes the bulk-tissue limitation (opposite-direction changes, e.g. **APOE up in microglia but down in astrocytes**, are invisible in bulk).

## 2. Major Cell Types and Published Markers
| Cell type | Positive marker(s) in this study | DEG directionality |
|---|---|---|
| **Excitatory neuron (Ex)** | `NRGN`, `SLC17A7` | ~75% of DEGs **repressed** |
| **Inhibitory neuron (In)** | `GAD1` | ~95% of DEGs **repressed** |
| **Astrocyte (Ast)** | `AQP4` | majority **upregulated** |
| **Oligodendrocyte (Oli)** | `MBP` | majority **upregulated** |
| **Microglia (Mic)** | `CSF1R`, `CD74` | majority **upregulated** |
| **OPC (Opc)** | `VCAN` | — |
| **Endothelial (End)** | `FLT1` | — |
| **Pericyte (Per)** | `ITI` | — |

The **bidirectional neuron-down / glia-up axis** is the paper's single most consequential structural observation: AD pathology drives a *coherent loss-of-function program in neurons* and a *coherent gain/activation program in glia*, which the graded-cohort design shows is already present at low pathology burden.

## 3. AD-Associated Subpopulations and Their Distinguishing Markers
- **Ex4** — AD-rich, *female-enriched*: `LINGO1`, `RASGEF1B`, `SLC26A3`. Correlates with high amyloid, Braak, CERAD, NIA-Reagan and cognitive decline. `LINGO1` is a negative regulator of axonal survival/myelin/oligodendrocyte differentiation and is up in **both** excitatory neurons and oligodendrocytes — a rare convergent, cell-type-crossing target.
- **Oli0** — AD-rich, *female-enriched*: `CADM2`, `QDPR`, `NLGN1`, `CRYAB`. Validated by IHC for CRYAB and QDPR in AD white matter.
- **Ast1** — AD-rich, *female-enriched*: `GLUL`, `CLU` (CLU is an AD risk gene and canonical reactive-astrocyte marker).
- **In0** — AD-rich: protein folding/stability markers.
- **Opc1** — AD-rich: markers of neuronal/necrotic death (a plausible OPC response to dying neurons).
- **Mic1** — AD-rich, *female-enriched*: MHC-II (`CD74`, `HLA-DRB1`), plus human-specific AD genes `C1QB`, `CD14`, `APOE`. Overlaps mouse disease-associated microglia (DAM) and human aged microglia **but is distinct from both** — includes genes such as `APOE` that a mouse-DAM-only reference would not capture. This is a critical caveat for any cross-species microglia-state mapping.
- **No-pathology, male-enriched** subpopulations: **Ex6, In2, Ast0, Oli1** — the mirror image of the female-skewed AD-associated subsets.

## 4. Functional Themes and Trajectory Structure
**Myelination / axon-glia module (the paper's dominant recurrent theme)**: `LINGO1` (up in Ex and Oli), `ERBB2IP` (remyelination), `CNTNAP2` (axon-myelin adhesion), `NEGR1` (myelin-stimulated axonal outgrowth), `BEX1` (axon regeneration), `NTNG1` (neurite outgrowth, downregulated in Ex; RNAscope-confirmed in `SLC17A7+` neurons). Because these recur across cell types, the authors interpret them as a *shared regulatory response to maintain myelin integrity* — and thus as a therapeutic handle centered on homogeneous-response genes like `LINGO1`.

**Early vs late divergence** (the key temporal architecture): **early pathology** perturbations are overwhelmingly **cell-type-specific**; **late pathology** introduces a **shared upregulated stress/proteostasis program** across cell types — `HSP90AA1`, `HSPA1A`, `HSPB1`, `CRYAB`, plus autophagy and apoptosis signatures. Downregulated genes remain cell-type-specific even late. This gives a clean two-phase model: *private* cell-type damage early, *shared* proteostasis collapse late.

## 5. Gene-Trait Modules (SOM)
- **M7** — positively correlated with pathology in microglia; immune/inflammatory + Aβ clearance; overlaps AD risk genes `APOE`, `TREM2`, `MEF2C`, `PICALM`, `HLA-DRB1`, `HLA-DRB5`.
- **M6** — overlaps AD risk factors.
- **M3** — overlaps cognition-associated genes; **negatively** correlated with pathology in neurons.
- PMI and age-at-death gene sets were **orthogonal** to the AD-pathology modules — an important negative control supporting that these modules track disease, not postmortem interval.

## 6. Sex-Specific Transcriptional Differences
- **Compositional**: female nuclei are overrepresented in AD-associated subsets (**Ex4, Ast1, Oli0, Mic1**); male nuclei are overrepresented in no-pathology subsets (**Ex6, In2, Ast0, Oli1**).
- **Directional**: at increased pathology, **males show global transcriptional activation in oligodendrocytes** (median correlation with neurofibrillary tangle count = 0.203; tangles 0.165; amyloid 0.108; plaques 0.101). **Females show near-zero Oli correlation** (nft ≈ −0.04) but **strong global downregulation in neurons** in response to amyloid (Ex median −0.272; In −0.225), far stronger than in males (Ex ≈ −0.01).
- **Opc**: females show a downregulation shift not seen in males.
- **Clinical correlate**: female **white-matter hyperintensity volume** (MRI, n=505) is significantly associated with lower cognition — **not** observed in males.
- **Interpretive ambiguity** (explicit in the paper): it remains unresolved whether the female pattern reflects *greater transcriptional disease burden* or *greater resilience*.

## 7. Caveats & Interpretive Limits
- **Statistical power**: DEG counts are smaller for low-abundance glial types (fewer nuclei → weaker calls).
- **Bulk deconvolution failure modes**: bulk RNA is dominated by Ex and Oli signal with microglia underrepresented, and cannot recover **opposite-directionality** changes (the APOE microglia-vs-astrocyte conflict is the canonical example).
- **State vs abundance**: snRNA-seq **cannot distinguish a cell-state change from a differential subtype abundance/vulnerability** shift — the analysis here cannot tell whether Ex4 is a new state or an expanded population.
- **Causality**: direction of effect (neuroprotective vs pathogenic; responding vs driving) is unresolved for any given gene module.
- **Cross-species microglia**: human Mic1 shares features with mouse DAM and with aged human microglia but contains unique genes, so mouse DAM references are insufficient templates.
- **Nuclear readout**: nuclear transcripts (intron-deficient relative to whole-cell) mean this study should be interpreted under the nuclear-vs-cellular read-composition caveat.

## 8. Niche / Intercellular Relationships
Extensive **neuron-glia interaction** is inferred from the recurrent myelination-related perturbations spanning Ex, Oli and beyond. The convergence of `LINGO1` up-regulation in both Ex and Oli, plus `NRXN1`/`CNTNAP2`/`NEGR1` perturbing axo-myelin adhesion and outgrowth, argues for a coordinated **myelin-integrity maintenance response** as the central niche-level program — and nominates homogeneous-response, multi-cell-type genes (LINGO1) over cell-type-private DEGs as the more translational axis. The synaptic/neuronal-downregulation coupling (`NTNG1` down in `SLC17A7+` neurons confirmed by RNAscope) links the myelin program back to synaptic maintenance.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "mathys2019_ad_pfc_snrna_rosmap",
    "action": "create",
    "title": "Alzheimer's Disease Prefrontal Cortex snRNA-seq Cohort (Mathys 2019; 48 ROSMAP individuals, 80,660 nuclei, 10x 3' v2)",
    "cl_id": null,
    "parent": null,
    "notes": "Postmortem BA10/PFC 10x 3' v2 snRNA-seq; 70,634 nuclei post-QC; 24 AD-pathology vs 24 no-pathology (balanced sex, age-matched); graded early- vs late-pathology stratification; 40 subpopulations (13 Ex, 12 In, 4 Ast, 5 Oli, 3 Opc, 4 Mic, End, Per); RT-qPCR (sorted NeuN+), bulk ROSMAP n=484, RNAscope, IHC (CRYAB/QDPR), MRI WMH (n=505) validation."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_neuron_ad_snrna_mathys",
    "action": "create",
    "title": "Cortical Excitatory Neuron (AD PFC snRNA-seq; NRGN+ SLC17A7+; ~75% DEGs repressed; 13 subpopulations)",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_pseudolineage",
    "notes": "Major cell type in Mathys 2019 PFC; NRGN/SLC17A7 positive; AD pathology causes net transcriptional REPRESSION (~75% of DEGs down); late-pathology shared upregulation limited to HSP90AA1/HSPA1A/HSPB1/CRYAB stress module; female neurons show strong amyloid-driven global downregulation (Ex median r=-0.272 vs male ~-0.01)."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_neuron_ad_rich_ex4_lingo1",
    "action": "create",
    "title": "AD-Rich Excitatory Neuron Subpopulation Ex4 (LINGO1+ RASGEF1B+ SLC26A3+; female-enriched)",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_neuron_ad_snrna_mathys",
    "notes": "One of 13 Ex subpopulations; among the most AD-pathology-associated; correlates with high amyloid, Braak, CERAD, NIA-Reagan and cognitive decline; female-enriched; LINGO1 up-regulation is shared with Oli, making it a cross-cell-type myelination-regulation candidate."
  },
  {
    "type": "cell_identity",
    "id": "cortical_interneuron_ad_snrna_mathys",
    "action": "create",
    "title": "Cortical Inhibitory Neuron (AD PFC snRNA-seq; GAD1+; ~95% DEGs repressed; 12 subpopulations)",
    "cl_id": "CL:0000118",
    "parent": "forebrain_gabaergic_lineage",
    "notes": "Major inhibitory compartment in Mathys 2019 (GAD1+); most strongly repressed compartment (~95% of DEGs downregulated); female amyloid-driven downregulation (In median r=-0.225) exceeds excitatory neurons; AD-rich In0 subset shows protein folding/stability markers."
  },
  {
    "type": "cell_identity",
    "id": "astrocyte_ad_reactive_ast1_clu_glul",
    "action": "create",
    "title": "Reactive AD-Associated Astrocyte Subpopulation Ast1 (CLU+ GLUL+; female-enriched)",
    "cl_id": "CL:0000127",
    "parent": "astrocyte",
    "notes": "AD-rich astrocyte state in Mathys 2019; CLU (AD risk gene) and GLUL positive; female-enriched; astrocytes are net-UPREGULATED in AD DEGs and show APOE DOWNregulation, the opposite direction to microglial APOE — the canonical demonstration that bulk tissue cannot recover opposite-directionality changes."
  },
  {
    "type": "cell_identity",
    "id": "oligodendrocyte_ad_stress_oli0_cryab_qdpr",
    "action": "create",
    "title": "AD-Associated Oligodendrocyte Subpopulation Oli0 (CRYAB+ QDPR+ CADM2+ NLGN1+; female-enriched)",
    "cl_id": "CL:0000128",
    "parent": "oligodendrocyte",
    "notes": "AD-rich mature oligodendrocyte state (Mathys 2019); IHC-validated in AD white matter for CRYAB and QDPR; female-enriched; carries the shared late-pathology proteostasis stress program (CRYAB/HSPB1/HSP90AA1); males show global oligodendrocyte transcriptional activation with pathology (tangle r=0.203) while females show ~zero."
  },
  {
    "type": "cell_identity",
    "id": "oligodendrocyte_progenitor_ad_opc1_mathys",
    "action": "create",
    "title": "AD-Associated Oligodendrocyte Progenitor Subpopulation Opc1 (VCAN+; neuronal/necrotic-death signature)",
    "cl_id": "CL:0002086",
    "parent": "oligodendrocyte",
    "notes": "VCAN+ OPC compartment (3 Opc subpopulations total in Mathys 2019); Opc1 captures markers of neuronal/necrotic death, consistent with OPC response to dying neurons; females show an Opc downregulation shift absent in males."
  },
  {
    "type": "cell_identity",
    "id": "microglia_ad_associated_mic1_apoe_c1qb",
    "action": "create",
    "title": "AD-Associated Microglia Subpopulation Mic1 (CD74+ HLA-DRB1+ C1QB+ CD14+ APOE+; female-enriched)",
    "cl_id": "CL:0000129",
    "parent": "microglia",
    "notes": "AD-rich microglial state (Mathys 2019); MHC-II-high (CD74/HLA-DRB1) overlapping mouse DAM and aged human microglia but DISTINCT from both, including unique human AD genes C1QB/CD14/APOE; APOE is UP in Mic1 and DOWN in astrocytes; female-enriched."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_neuron_vascular_ad_pfc",
    "action": "update",
    "title": "Endothelial Cell — AD Prefrontal Cortex (FLT1+; Mathys 2019)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Existing endothelial_cell page may be extended: in Mathys 2019 PFC snRNA-seq, brain endothelium is demarcated by FLT1; pericyte compartment demarcated by ITI; these vascular populations were used as major-type reference in the 40-subpopulation taxonomy."
  },
  {
    "type": "feature",
    "id": "ad_early_late_pathology_transcriptional_two_phase",
    "action": "create",
    "title": "AD Early-vs-Late Pathology Two-Phase Program (cell-type-specific early; shared HSP90AA1/HSPA1A/HSPB1/CRYAB proteostasis late)",
    "cl_id": null,
    "parent": null,
    "notes": "Graded early-pathology (amyloid-dominant) vs late-pathology (amyloid+tangles+global+cognitive impairment) stratification in Mathys 2019 reveals cell-type-PRIVATE perturbations early and a CONVERGENT upregulated proteostasis/stress module late (HSP90AA1, HSPA1A, HSPB1, CRYAB, plus autophagy/apoptosis); downregulated genes remain cell-type-specific at both stages."
  },
  {
    "type": "feature",
    "id": "ad_myelination_axon_glia_recurrent_module",
    "action": "create",
    "title": "AD Recurrent Myelination / Axon-Glia Module (LINGO1, ERBB2IP, CNTNAP2, NEGR1, BEX1, NTNG1)",
    "cl_id": null,
    "parent": null,
    "notes": "Dominant recurrent functional theme in Mathys 2019: LINGO1 up in BOTH excitatory neurons and oligodendrocytes (negative regulator of axonal survival/myelin/oligo differentiation), ERBB2IP (remyelination), CNTNAP2 (axon-myelin adhesion), NEGR1 (myelin-stimulated axonal outgrowth), BEX1 (axon regeneration), NTNG1 (neurite outgrowth, DOWN in SLC17A7+ Ex, RNAscope-confirmed). Proposed as the shared regulatory response to maintain myelin integrity."
  },
  {
    "type": "feature",
    "id": "ad_sex_dimorphic_transcriptional_response",
    "action": "create",
    "title": "AD Sex-Dimorphic Transcriptional Response (female neuronal downregulation vs male oligodendrocyte activation; female WMH-cognition link)",
    "cl_id": null,
    "parent": null,
    "notes": "Females: overrepresented in AD subsets (Ex4, Ast1, Oli0, Mic1), strong global neuronal DOWNregulation to amyloid (Ex -0.272, In -0.225), ~zero Oli correlation, Opc downregulation shift, and WMH volume associated with lower cognition (MRI n=505). Males: overrepresented in no-pathology subsets (Ex6, In2, Ast0, Oli1), global oligodendrocyte ACTIVATION with pathology (nft 0.203, tangles 0.165, amyloid 0.108). Interpretation (burden vs resilience) unresolved."
  },
  {
    "type": "feature",
    "id": "ad_gene_trait_module_m7_microglia_m3_neuronal",
    "action": "create",
    "title": "AD Gene-Trait Modules (SOM): M7 microglial immune/Aβ-clearance (APOE/TREM2/MEF2C/PICALM/HLA-DRB1/DRB5), M3 neuronal cognition-linked negative-correlation, M6 AD-risk",
    "cl_id": null,
    "parent": null,
    "notes": "M7 correlates positively with pathology in microglia, carries immune/inflammatory and Aβ-clearance genes and overlaps AD risk loci APOE/TREM2/MEF2C/PICALM/HLA-DRB1/HLA-DRB5. M3 overlaps cognition genes and correlates NEGATIVELY with pathology in neurons. M6 overlaps AD risk factors. PMI and age-at-death modules were orthogonal to clinically measured AD-pathology — a negative control."
  },
  {
    "type": "feature",
    "id": "cell_state_vs_subtype_abundance_confound",
    "action": "create",
    "title": "Cell-State Change vs Differential Subtype Abundance/Vulnerability Confound (snRNA-seq identifiability limit)",
    "cl_id": null,
    "parent": null,
    "notes": "Explicit interpretive caveat in Mathys 2019: compositional snRNA-seq cannot distinguish a genuine new cell state from differential subtype abundance or vulnerability (e.g., Ex4 could be a new state or an expanded surviving population). Companion caveats: reduced DEG power for low-abundance glia, bulk-signal dominance by Ex/Oli with microglia underrepresented, and inability of bulk RNA to recover opposite-directionality changes (APOE up in microglia / down in astrocytes)."
  },
  {
    "type": "assay",
    "id": "snrna_10x_3p_v2_postmortem_pfc",
    "action": "create",
    "title": "10x Genomics Chromium 3' v2 Droplet snRNA-seq of Postmortem Prefrontal Cortex (hg38, 200-UMI cutoff)",
    "cl_id": null,
    "parent": null,
    "notes": "Nuclear droplet RNA-seq workflow used in Mathys 2019: 80,660 nuclei -> 70,634 after QC/doublet removal; hg38 alignment; 200-UMI filter; Scanpy PCA->kNN->spectral Louvain clustering; orthogonal validation by sorted-NeuN+ RT-qPCR (5/6 genes), bulk ROSMAP n=484, RNAscope, IHC and MRI WMH (n=505). Subject to nuclear-vs-cellular read-composition and snRNA/scRNA concordance caveats."
  }
]
```