# CellWiki Dossier — Velmeshev et al. 2019 (Science)

## Single-nucleus transcriptomic atlas of ASD cortex: cell-type–specific molecular pathology

### 1. Study design & dataset provenance
- **Assay:** 10× Genomics droplet snRNA-seq of postmortem human cortex; **104,559 nuclei** (52,556 control / 52,003 ASD), median 1,391 genes and 2,213 transcripts per nucleus, 86% sequencing saturation.
- **Regions:** **prefrontal cortex (PFC)** and **anterior cingulate cortex (ACC)** — 41 samples total (15 ASD, 16 control), ages **4–22 years**, matched for age, sex, RIN, and postmortem interval (all P > 0.1).
- **Cohort:** ASD **without intellectual disability**; ~50% had a seizure history.
- **Comorbidity comparator:** sporadic epilepsy — 8 PFC samples + 7 age-matched controls, **21,984 nuclei**.
- **Clustering quality:** 17 cell types resolved with canonical markers; clusters were not driven by sample/batch. Layer 4 excitatory neuron representation differed by cortical region.
- **Public resources:** interactive browser `autism.cells.ucsc.edu`; supplementary S1 samples, S2 nuclei, S3 cluster markers, S4 DEGs, S5 WES variants.

### 2. Cell-type taxonomy (17 types)
- **Excitatory neurons:** L2/3, **L4**, L5/6 cortico-cortical (**L5/6-CC**), L5/6 corticofugal (**L5/6-CF**).
- **Interneurons:** **VIP+**, **SST+**, **PV+**.
- **NRGN (neurogranin)+ neurons** — a distinct glutamatergic population validated by in situ hybridization.
- **Glia:** **protoplasmic astrocytes** (multiple subtypes, ISH-validated), **microglia**; endothelial cells used as reference.
- **Marker caveat:** only **17% of DEGs** were canonical cell-type markers → ASD dysregulation hits predominantly ubiquitous genes.

### 3. Core results (ASD-associated molecular change)
- **692 differential expression events** (q < 0.05, ≥10% change) across **513 unique DEGs**; **79% (407/513) restricted to a single cell type**.
- **Largest DEG burden:** **L2/3 excitatory neurons** (downsampled, balanced), then **L4 excitatory neurons**, then **microglia**.
- **Directionality:** top neuronal DEGs are **down-regulated** (L2/3 excitatory, VIP interneurons); top non-neuronal DEGs are **up-regulated** (protoplasmic astrocytes, microglia).
- **Neuronal dysregulation programs:** synaptic genes *STX1A*, *SYN2*, *NRXN1*; transcription factors **TCF25**, **SOX5**, **RBFOX3** in L2/3 and L4. VIP interneurons: *TCF25* down, *AHI1* (TF) and *RAB3A* (synaptic) down.
- **Microglia:** enriched for **activation genes + developmental transcriptional regulators**.
- **Protoplasmic astrocytes:** dysregulated developmental TFs; **upregulation of cell-motility genes**; deconvolution indicates an **activated astrocyte state** with dysregulated **amino acid transport** genes.
- **Region specificity:** PFC vs ACC DEGs differ, enriched in neuron differentiation/migration programs across L2/3, L4, and interneurons.
- **Pathway convergence (GO):** neuronal DEGs → chemical synaptic transmission, axon guidance, neuronal migration, GABA signaling. Glial DEGs show **no significant GO terms** → molecular pathology converges on neuronal pathways.
- **Compositional change:** **increased protoplasmic astrocyte density in ASD**, confirmed by ISH (Fig S1H–I, S2A–C). Per-cell-type expressed-gene counts are uniform between ASD and control.

### 4. Genetic architecture & clinical severity
- **SFARI overlap:** 75/513 DEGs (13%) in the 851-gene SFARI list, **P = 1.9 × 10⁻¹⁷**; 26 top SFARI genes; overlap with high-confidence ASD WES risk factors. SFARI genes are most overrepresented in **L2/3 and L4 excitatory neurons**, then VIP and SST interneurons.
- **WES integration:** possibly deleterious variants correlate with reduced expression of the corresponding gene (Data S5).
- **Severity correlation:** ranked ADI-R scores correlate with patient-level DEG changes; **L2/3 neurons and microglia** are most predictive (**P < 0.05**). Magnitude of dysregulation ≠ severity correlation (severity genes are not the top ASD DEGs).
- **Recurrently affected across patients:** **L2/3** and **L5/6-CC cortico-cortical projection neurons**; **L5/6-CF not enriched** → convergence on cortico-cortical projection neurons.

### 5. Developmental inference
Hierarchical clustering of ASD-vs-control fold changes **groups cell types by developmental lineage**. Interpretation: fetal developmental gene-regulatory disturbance cascades into mature cell-type–specific pathology (e.g., synaptic/channelopathy programs in L2/3).

### 6. ASD vs sporadic epilepsy (comorbidity dissection)
- Epilepsy shares only **10%** of ASD cell-type–specific DEGs; **20%** of L2/3 neuronal DEGs.
- **ASD-only DEGs** enriched for synaptic transmission, axon guidance, brain development.
- **Epilepsy-comorbidity–associated** changes within the ASD cohort are enriched in **L5/6 corticofugal projection neurons** and **PV interneurons**.
- Conclusion: the majority of ASD molecular change is **primary pathogenesis**, not a seizure-activity artifact.

### 7. Caveats
- Smaller DEG effect sizes than bulk RNA-seq — likely snRNA-seq **dropout**.
- DEG count does not correlate with number of genes expressed per cell type (r = 0.27, P = 0.3).
- Half of ASD patients had seizures (mitigated by the epilepsy comparator cohort).
- Nuclear-vs-cytoplasmic concordance: positive for 93% of genes, significant for 37% (Pearson r ≥ 0.31).

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "asd_cortex_postmortem_snrna_velmeshev2019",
    "action": "create",
    "title": "Autism Spectrum Disorder Postmortem Prefrontal + Anterior Cingulate Cortex snRNA-seq Cohort (Velmeshev 2019; 104,559 nuclei, 15 ASD / 16 control, sporadic-epilepsy comparator)",
    "cl_id": null,
    "parent": null,
    "notes": "10x snRNA-seq of PFC and ACC from 41 postmortem samples (15 ASD without intellectual disability, 16 controls; ages 4-22 yr; matched age/sex/RIN/PMI). Sporadic-epilepsy comparator: 8 PFC + 7 age-matched controls, 21,984 nuclei. Resource: autism.cells.ucsc.edu. Anchor context for all Velmeshev 2019 cell-type and DEG entities."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_l23_velmeshev_asd",
    "action": "create",
    "title": "Cortical Layer 2/3 Excitatory Neuron (ASD snRNA-seq; largest DEG burden, synaptic/TF down-regulation, ADI-R severity predictive)",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_pseudolineage",
    "notes": "Largest ASD DEG burden (downsampled, balanced analysis). Down-regulated synaptic genes STX1A, SYN2, NRXN1 and TFs TCF25, SOX5, RBFOX3. SFARI-enriched; recurrently affected across patients (with L5/6-CC); one of two cell types most predictive of ADI-R severity (P<0.05). Regional PFC vs ACC DEG differences in neuron differentiation/migration."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_l4_velmeshev_asd",
    "action": "create",
    "title": "Cortical Layer 4 Excitatory Neuron (ASD; second-largest neuronal DEG burden, subtype-specific, SFARI-enriched)",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_pseudolineage",
    "notes": "Subtype-specific ASD DEGs for STX1A/SYN2/NRXN1 and TCF25/SOX5/RBFOX3. SFARI overrepresentation after L2/3. Layer 4 excitatory neuron frequency differs between cortical regions, so region of origin must be tracked. Region-specific DEGs map to neuron differentiation and cell migration."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_l56_cc_velmeshev_asd",
    "action": "create",
    "title": "Cortical Layer 5/6 Corticocortical Projection Neuron (L5/6-CC; recurrently ASD-affected, converges with L2/3)",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_pseudolineage",
    "notes": "Recurrently altered across ASD patients along with L2/3 — supports convergence of ASD pathology on cortico-cortical projection neurons. Distinct from L5/6 corticofugal neurons, which are instead enriched for epilepsy-comorbidity genes."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_l56_cf_velmeshev_epilepsy",
    "action": "create",
    "title": "Cortical Layer 5/6 Corticofugal Projection Neuron (L5/6-CF; NOT enriched for ASD DEGs, enriched for epilepsy-comorbidity DEGs)",
    "cl_id": "CL:0002609",
    "parent": "cortical_excitatory_pseudolineage",
    "notes": "Not recurrently enriched in ASD. Instead, seizure-comorbidity-associated DEGs within the ASD cohort are enriched in this population and in PV interneurons — the basis of the ASD-vs-epilepsy dissociation."
  },
  {
    "type": "cell_identity",
    "id": "cortical_interneuron_vip_velmeshev_asd",
    "action": "create",
    "title": "VIP+ Cortical Interneuron (ASD; TCF25 down, AHI1 and RAB3A down, SFARI-enriched)",
    "cl_id": "CL:0000118",
    "parent": "forebrain_gabaergic_lineage",
    "notes": "Among top neuronal DEG populations (mostly down-regulated). TCF25 down; transcription factor AHI1 and synaptic RAB3A down. SFARI-enriched after L2/3 and L4. Region-specific (PFC vs ACC) DEGs in neuron differentiation/migration."
  },
  {
    "type": "cell_identity",
    "id": "cortical_interneuron_sst_velmeshev_asd",
    "action": "create",
    "title": "SST+ Cortical Interneuron (ASD; SFARI-enriched subtype)",
    "cl_id": "CL:0000118",
    "parent": "forebrain_gabaergic_lineage",
    "notes": "SFARI risk-gene overrepresentation after L2/3 and L4. Degeneracy: only 20% of L2/3 neuronal ASD DEGs shared with sporadic epilepsy."
  },
  {
    "type": "cell_identity",
    "id": "cortical_interneuron_pvalb_velmeshev_epilepsy",
    "action": "create",
    "title": "PVALB+ Cortical Interneuron (ASD; enriched for seizure-comorbidity-dependent DEGs)",
    "cl_id": "CL:0000118",
    "parent": "forebrain_gabaergic_lineage",
    "notes": "Along with L5/6 corticofugal neurons, PV interneurons carry the seizure-comorbidity signature within the ASD cohort — key evidence that most ASD DEGs are primary pathogenesis, not seizure fallout."
  },
  {
    "type": "cell_identity",
    "id": "nrgn_cortical_neuron_velmeshev",
    "action": "create",
    "title": "NRGN (Neurogranin)+ Cortical Neuron (ISH-validated subtype in Velmeshev ASD atlas)",
    "cl_id": "CL:0000540",
    "parent": "neuron",
    "notes": "Distinct neurogranin-expressing neuronal population resolved in the 17-type ASD cortical taxonomy and validated by in situ hybridization. Neurogranin is a calmodulin-binding synaptic plasticity marker; included as a standalone identity node."
  },
  {
    "type": "cell_identity",
    "id": "protoplasmic_astrocyte_asd_activated",
    "action": "create",
    "title": "Protoplasmic Astrocyte, ASD-Activated State (TFs dysregulated, motility up, amino acid transport dysregulated, ISH-confirmed density increase)",
    "cl_id": "CL:0000127",
    "parent": "astrocyte",
    "notes": "Top non-neuronal DEG population with up-regulation. Dysregulated developmental TFs; up-regulated cell motility; deconvolution indicates an activated astrocyte state with dysregulated amino acid transport genes. Increased protoplasmic astrocyte density in ASD validated by in situ hybridization (Fig S1H-I, S2A-C). Glial DEGs yield no significant GO terms."
  },
  {
    "type": "cell_identity",
    "id": "microglia_asd_activated_velmeshev",
    "action": "create",
    "title": "Microglia, ASD-Activated State (activation genes + developmental transcriptional regulators; third-largest DEG burden; ADI-R severity predictive)",
    "cl_id": "CL:0000129",
    "parent": "microglia",
    "notes": "Top non-neuronal DEG population with up-regulation. Enriched for microglial activation genes plus developmental transcriptional regulators. Together with L2/3 excitatory neurons, the most predictive of ranked ADI-R clinical severity (P<0.05); patients cluster by severity using L2/3 + microglia DEGs."
  },
  {
    "type": "feature",
    "id": "asd_cell_type_specific_degs_513",
    "action": "create",
    "title": "ASD Cell-Type-Specific DEG Set (692 events / 513 unique DEGs; 79% single-cell-type-specific; 13% SFARI, P = 1.9e-17)",
    "cl_id": null,
    "parent": null,
    "notes": "q<0.05 with >=10% expression change. 407/513 DEGs are restricted to one cell type. Only 17% are canonical cell-type markers, implying dysregulation of ubiquitously expressed genes. DEG count does not correlate with genes expressed per cell type (r=0.27, P=0.3), so dropout does not explain the burden pattern."
  },
  {
    "type": "feature",
    "id": "asd_adi_r_severity_deg_correlation",
    "action": "create",
    "title": "ADI-R Severity vs Patient-Level DEG Correlation (L2/3 neuron and microglia programs most predictive; P<0.05)",
    "cl_id": null,
    "parent": null,
    "notes": "Ranked combined ADI-R scores correlate with per-patient DEG changes. Crucially, severity-correlated genes are NOT the top-magnitude ASD DEGs — magnitude of dysregulation is decoupled from clinical severity."
  },
  {
    "type": "feature",
    "id": "asd_vs_sporadic_epilepsy_deg_dissociation",
    "action": "create",
    "title": "ASD vs Sporadic Epilepsy DEG Dissociation (10% overall, 20% of L2/3 DEGs shared; epilepsy-comorbidity maps to L5/6-CF + PV)",
    "cl_id": null,
    "parent": null,
    "notes": "ASD-only DEGs are enriched for synaptic transmission, axon guidance, and brain development. Epilepsy-comorbidity-associated changes concentrate in L5/6 corticofugal neurons and PVALB+ interneurons, establishing that the majority of ASD molecular change is primary pathogenesis rather than seizure activity."
  },
  {
    "type": "feature",
    "id": "asd_developmental_lineage_cascade_model",
    "action": "create",
    "title": "Developmental Lineage Cascade Model (ASD fold-change clustering groups cell types by fetal lineage; corticocortical convergence)",
    "cl_id": null,
    "parent": null,
    "notes": "Hierarchical clustering of ASD-vs-control fold changes recovers developmental lineage structure: fetal gene-regulatory disturbance cascades into mature cell-type-specific pathology. Recurrently affected across patients: L2/3 and L5/6-CC cortico-cortical projection neurons (L5/6-CF excluded)."
  },
  {
    "type": "feature",
    "id": "nuclear_cytoplasmic_asd_deg_concordance",
    "action": "create",
    "title": "Nuclear-vs-Cytoplasmic ASD DEG Concordance (positive for 93% of genes, significant for 37%; r>=0.31; snRNA-seq dropout caveat)",
    "cl_id": null,
    "parent": null,
    "notes": "DEGs with high nuclear-RNA/mRNA correlation reproduce the same synaptic pathways. Smaller DEG magnitudes than bulk RNA-seq are attributed to snRNA-seq dropout. Textured caveat: nuclear readouts underreport cytoplasmic transcript levels."
  }
]
```