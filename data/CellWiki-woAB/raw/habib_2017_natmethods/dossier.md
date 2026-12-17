# DroNc-seq: Massively Parallel Single-Nucleus RNA-seq (Habib et al., 2017, Nat Methods)

## 1. Methodological Core

**DroNc-seq** fuses **sNuc-seq** (single-nucleus isolation) with **Drop-seq** (droplet barcoding via STAMP microfluidic co-encapsulation) to enable massively parallel nuclear transcriptomics from **fresh-frozen or lightly fixed archival tissues** without enzymatic dissociation. The protocol isolates intact nuclei (avoiding dissociation-induced stress signatures and cell-type bias in fragile/archived material), then barcodes nuclear mRNAs in nanoliter droplets alongside barcoded oligo-dT beads.

Key performance parameters from the paper:
- **Total nuclei profiled**: 39,111 (mouse + human); human dataset comprised 19,550 profiled / 14,963 retained nuclei from 7 frozen post-mortem specimens (5 adults, 40–65 y; GTEx-archived 3.5–5.5 y).
- **High-quality nucleus yield per library**: 78% (3T3), **89% (mouse brain)**, **95% (human brain)** vs 72% for Drop-seq cells — nuclear capture markedly more efficient for tissue-derived material.
- **Sensitivity** (~160k reads/nucleus): mean **3,295 genes / 4,643 transcripts** (3T3); **2,731 genes / 3,653 transcripts** (mouse brain); **1,683 genes / 2,187 transcripts** (human brain). Transcriptome saturation estimated at 19,000–26,000 mapped reads/nucleus.
- **Read composition** — a diagnostic signature of nuclear RNA: nuclei **46.2% exonic / 41.8% intronic** vs cells **75.2% exonic / 9.1% intronic**. Nascent (intronic) transcript enrichment is the hallmark of nuclear prep; the authors restricted main analyses to exonic reads but flagged intronic reads as untapped future leverage.
- **Compartment-enriched genes**: nuclei retain lncRNAs *Malat1*, *Meg3*; cells retain mitochondrial genes *Mt-nd1/2/4* (a QC discriminator, not an identity axis).
- Single-nucleus averages correlate with single-cell averages at **Pearson r = 0.87**, i.e. identity signals are preserved despite lower per-nucleus gene detection.

## 2. Datasets & Tissue Scope

| Dataset | Nuclei | Notes |
|---|---|---|
| 3T3 cell line | 5,636 | Benchmark vs Drop-seq cells (5,134 genes/cell vs 3,295/nucleus) |
| Mouse adult brain | 13,313 | Hippocampus (n=4 mice) + prefrontal cortex (n=4); filters >10,000 reads, >200 genes/nucleus; mean 1,810 genes (neurons), 1,077 (non-neuronal) |
| Human post-mortem brain | 14,963 (19,550 profiled) | 7 frozen hippocampus + PFC samples; mean 1,238 genes (neurons), 607 (non-neuronal) |

## 3. Cell-Type Resolution

**Mouse**: clusters recapitulate known types *and* anatomical sub-regions (CA1 vs CA3). **GABAergic neurons split into 8 subsets**, each with a distinct canonical marker combination. Non-neuronal cells — astrocytes, microglia, oligodendrocytes, OPCs — partition cleanly *despite their low nuclear RNA content*, a key validation that DroNc-seq does not collapse low-transcript populations. Critically, **same-class GABAergic neurons group across brain regions and across animals** (grouping by cell type, not donor) — an early demonstration of cross-sample integration robustness for snRNA-seq.

**Human**: recovery of neurons and glia from every archival specimen; **CA pyramidal subtypes** mirror intra-hippocampal anatomy; PFC glutamatergic subtypes carry cortical layer markers (**RORB**, layers 4–5); GABAergic subtypes carry canonical **PVALB / SST / VIP** assignments. A **hippocampal-restricted cluster 14** was inferred as a rare **neural stem cell** population — marker-based inference, flagged as tentative.

## 4. Cross-Dataset Congruence

A **multi-class random forest classifier** trained on DroNc-seq GABAergic sub-clusters mapped **near one-to-one** to prior sNuc-Seq hippocampus clusters and satisfactorily to scRNA-seq visual-cortex fine sub-clusters. Human GABAergic sub-clusters mapped to mouse hippocampus (sNuc-Seq), mouse visual cortex (scRNA-seq), and human cortex (snRNA-seq) with consistent PVALB/SST/VIP marker assignments — establishing DroNc-seq as concordant with both plate-based nuclear and droplet cellular references.

## 5. Caveats & Limitations

- Lower genes detected per nucleus vs whole cells (expected from nuclear RNA content).
- Brain datasets at relatively low depth (~10k reads) leave sensitivity unsaturated.
- Archived post-mortem human samples varied in quality; inter-individual variation (aging/pathology) was explicitly **not assessed** — flagged as future work.
- Intronic reads not exploited (would raise sensitivity substantially).
- No negative markers reported; lineage/niche relationships not explicitly inferred beyond anatomical/regional grouping.

## 6. KB Placement Rationale

- **DroNc-seq** is a new droplet **single-nucleus** assay distinct from existing `snrna_seq` (plate-based/sNuc-seq-adjacent) and `scrna_10x_3p` — it needs its own assay page, with the exonic/intronic read-ratio signature formalized as a **feature** (nuclear-vs-cellular transcriptome discriminator, also an assay-QC axis).
- The study defines a **mouse + human archival brain context** that is not covered by any existing brain atlas context (Saunders is fresh-tissue Drop-seq; La Manno is embryonic) — this is the first archival-frozen adult human/mouse post-mortem snRNA-seq context in the catalog.
- A **cross-species nuclear-vs-cellular concordance benchmark feature** captures the r=0.87 correlation plus random-forest one-to-one mapping result.
- All cell types observed are already cataloged (astrocyte, microglia, oligodendrocyte, cortical excitatory/pseudolineage, forebrain GABAergic lineage, etc.) — no new identity pages are warranted, but their **nuclear transposability** is a reusable annotation statement worth updating as a feature rather than duplicating identities.

```json entity-manifest
[
  {
    "type": "assay",
    "id": "droncseq_single_nucleus_dropseq",
    "action": "create",
    "title": "DroNc-seq — Massively Parallel Single-Nucleus RNA-seq (Droplet/STAMP + sNuc-seq; archival frozen tissue)",
    "cl_id": null,
    "parent": null,
    "notes": "Droplet barcoding of isolated nuclei; no dissociation; 89-95% high-quality nucleus yield; ~160k reads gives 1,683-3,295 genes/nucleus; 39,111 nuclei across 3T3/mouse/human brain; distinct from plate snrna_seq and whole-cell scrna_10x_3p."
  },
  {
    "type": "context",
    "id": "archived_postmortem_brain_droncseq_habib2017",
    "action": "create",
    "title": "Archived Frozen Post-Mortem Adult Mouse & Human Brain snRNA-seq Context (Habib 2017; GTEx 3.5-5.5 y, hippocampus + PFC)",
    "cl_id": null,
    "parent": null,
    "notes": "5 adults 40-65 y; 14,963 human nuclei retained of 19,550; 13,313 mouse nuclei (hippocampus+PFC, n=4 each); grouped by cell type not donor; cross-species GABAergic random-forest mapping."
  },
  {
    "type": "feature",
    "id": "nuclear_vs_cellular_read_composition",
    "action": "create",
    "title": "Nuclear vs Cellular Read-Composition Signature (Intronic 41.8% vs 9.1%; Malat1/Meg3-nuclear, Mt-nd-mitochondrial-cellular)",
    "cl_id": null,
    "parent": null,
    "notes": "Exonic/intronic split 46.2/41.8% (nuclei) vs 75.2/9.1% (cells); nascent-transcript enrichment; QC discriminator between snRNA and scRNA libraries; intronic reads unexploited in Habib 2017."
  },
  {
    "type": "feature",
    "id": "snrna_scrna_identity_concordance_benchmark",
    "action": "create",
    "title": "snRNA-vs-scRNA Transcriptome Concordance Benchmark (Pearson r=0.87; near-1:1 random-forest mapping of GABAergic sub-clusters)",
    "cl_id": null,
    "parent": null,
    "notes": "Validates nuclear transposability of cell-identity markers; multi-class random forest maps DroNc-seq GABAergic subsets to sNuc-Seq hippocampus and scRNA-seq cortex; supports using snRNA-seq annotation vocabularies."
  },
  {
    "type": "feature",
    "id": "nuclear_low_rna_non_neuronal_recovery",
    "action": "create",
    "title": "Low-RNA Non-Neuronal Nuclear Recovery (astrocyte/microglia/oligodendrocyte/OPC partition cleanly despite 607-1,077 genes/nucleus)",
    "cl_id": null,
    "parent": null,
    "notes": "Demonstrates that glial identity survives minimal transcript capture; counters dropout-based loss of non-neuronal nuclei; supports glial cell_identity annotations under nuclear capture."
  },
  {
    "type": "feature",
    "id": "gabaergic_interneuron_subtype_marker_panels",
    "action": "create",
    "title": "GABAergic Interneuron Subtype Marker Panels (PVALB/SST/VIP; 8 mouse subsets; human hippocampus & PFC layer-marker glutamatergic subtypes incl. RORB)",
    "cl_id": null,
    "parent": null,
    "notes": "Marks intra-regional resolution (CA1 vs CA3; cortical layers 4-5 via RORB); establishes the marker-panel convention used across subsequent snRNA brain atlases."
  },
  {
    "type": "feature",
    "id": "neural_stem_cell_cluster14_hippocampal",
    "action": "create",
    "title": "Hippocampal-Restricted Rare Neural-Stem-Cell-Like Cluster (human cluster 14, marker-based inference)",
    "cl_id": "CL:0002322",
    "parent": null,
    "notes": "Rare archival-recovered population; explicitly tentative marker-based inference in Habib 2017; not a confirmed stem-cell identity — treat as candidate discovery."
  },
  {
    "type": "assay",
    "id": "snrna_seq",
    "action": "update",
    "title": "Single-nucleus RNA-seq (snRNA-seq)",
    "cl_id": null,
    "parent": null,
    "notes": "Add DroNc-seq as a droplet-based nuclear modality sibling; note 41.8% intronic read composition and archival-frozen input as defining nuclear-mode capabilities; cross-reference nuclear_vs_cellular_read_composition and snrna_scrna_identity_concordance_benchmark."
  },
  {
    "type": "feature",
    "id": "dissociation_stress_signature",
    "action": "update",
    "title": "Dissociation-Induced Stress Signature",
    "cl_id": null,
    "parent": null,
    "notes": "Add Habib 2017 as primary evidence anchor: dissection-mediated dissociation is avoided entirely by nuclear isolation, making snRNA-seq the reference-control modality for artifact assessment."
  },
  {
    "type": "cell_identity",
    "id": "astrocyte",
    "action": "update",
    "title": "Astrocyte",
    "cl_id": "CL:0000127",
    "parent": null,
    "notes": "Confirmed recoverable from archival frozen brain nuclei (Habib 2017 mouse + human) despite low nuclear RNA; supports glial identity retention under snRNA; cross-ref nuclear_low_rna_non_neuronal_recovery."
  },
  {
    "type": "cell_identity",
    "id": "microglia",
    "action": "update",
    "title": "Microglial Cell",
    "cl_id": "CL:0000129",
    "parent": null,
    "notes": "Partitioned cleanly in DroNc-seq archival-brain nuclei (Habib 2017) at ~1,077 genes/nucleus; add nuclear recovery evidence and cross-ref nuclear_low_rna_non_neuronal_recovery."
  },
  {
    "type": "cell_identity",
    "id": "oligodendrocyte",
    "action": "update",
    "title": "Mature Oligodendrocyte (MOL)",
    "cl_id": "CL:0000128",
    "parent": null,
    "notes": "Recovered from archival-frozen mouse and human brain nuclei (Habib 2017); add snRNA cross-modality concordance note and intronic-read caution for nascent MBP transcripts."
  },
  {
    "type": "cell_identity",
    "id": "forebrain_gabaergic_lineage",
    "action": "update",
    "title": "Forebrain GABAergic Neuronal Lineage (Dlx2+ radial-glia precursor; Nhlh1-negative)",
    "cl_id": "CL:0000118",
    "parent": null,
    "notes": "Habib 2017 resolves 8 GABAergic nuclear subsets with PVALB/SST/VIP panels, mapping near-1:1 across species; add as validation source for lineage granularity and cross-species mapping."
  },
  {
    "type": "cell_identity",
    "id": "cortical_excitatory_pseudolineage",
    "action": "update",
    "title": "Cortical Excitatory Neuron Pseudolineage (Emx1 -> Eomes -> Tbr1 -> Satb2; E11-E18 ordered program)",
    "cl_id": "CL:0002609",
    "parent": null,
    "notes": "Adult PFC-layer laminar subtypes (RORB, layers 4-5) recovered from archived human nuclei in Habib 2017; add adult nuclear laminar-marker note as complement to developmental pseudolineage."
  }
]
```