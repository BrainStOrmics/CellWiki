---
id: astrocyte
type: cell_identity
granularity: cell_type
title: Astrocyte
aliases:
- Astroglia
- CNS astrocyte
- Reactive astrocyte
- astrocyte_corces2020_scatac_reference
- Astrocyte — Corces 2020 scATAC Reference (clusters 13-17)
- Astrocyte (Corces 2020)
- Astro cluster 13-17
- GFAP+ astrocyte chromatin cluster
- FGFR3+ astrocyte
- allen_whb_astrocyte
- Human Whole-Brain Astrocyte (Allen WHB Siletti 2023)
- WHB Astrocyte
- Siletti 2023 Astrocyte
cl_id: CL:0000127
parent: null
confused_with:
- neuron
- microglia
- schwann_cell
- oligodendrocyte
core_signature:
  rna:
    pos:
    - AQP4
    - GFAP
    - SLC1A2
    - SLC1A3
    - ALDH1L1
    - SOX9
    - FGFR3
    - AC012405.1
    - OBI1-AS1
    - TNC
    - CD38
    neg:
    - SNAP25
    - PTPRC
    - P2RY12
  protein:
    pos:
    - GFAP
    neg:
    - CD45
  chromatin:
    motifs:
    - SOX9
    - NFIA
    - SOX10
    open:
    - GFAP
    - FGFR3
---

# Astrocyte

> Central nervous system macroglial cell maintaining blood-brain barrier homeostasis, neurotransmitter reuptake (`SLC1A2/3`), and reactive gliosis (`GFAP`).

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +AQP4[r1], +GFAP[r1], +SLC1A2[r1], +SLC1A3[r1], +ALDH1L1[r1], +SOX9[r1], -SNAP25[r1], -PTPRC[r1], -P2RY12[r1]
- **Protein** (`CITE-seq/mIHC`): +GFAP[r2], -CD45[r2]
- **Chromatin** (`scATAC`): motif:SOX9[r1], motif:NFIA[r1]

### Mus musculus · Nervous System (normal, P12–30)
- **RNA** (`10x Chromium scRNA`, brain-wide 19 regions): +Aqp4[r4] (all astrocytes; vascular endfeet), +Slc1a3[r4], +Aldh1l1[r4], +Sox9[r4], -Snap25[r4], -Ptprc[r4]
- **Regional types (region-restricted, 7 in total)**[r4]:
  - `ACBG` Bergmann glia — cerebellum, +Gdf10[r4]
  - `ACOB` olfactory glomerular/velate — +Islr[r4], +Islr2[r4]
  - `ACTE1` / `ACTE2` — telencephalon, +Mfge8[r4], +Lhx2[r4]
  - `ACNT1` / `ACNT2` — non-telencephalon, +Agt[r4]
  - `ACMB` — dorsal midbrain, +Myoc[r4]
- **Axes (cross-region, not lineage)**[r4]: `Gfap`-hi = fibrous / glia limitans vs `Gfap`-lo = protoplasmic — the split cuts across regions and is environment-driven, not a lineage split.
- **Retained patterning TFs**[r4]: +Foxg1 (telencephalon), +En1 / +Pax3 (midbrain), +Hoxc6 (spinal cord).
- **Boundary logic**: the `Mfge8` (ACte) / `Agt` (ACnt) boundary coincides sharply with the telencephalon–diencephalon border, in register with the VGLUT1/VGLUT2 transmitter transition (see [[vglut1_vglut2_regional_transition]])[r4].
- **Spatial** (`osmFISH` + RNAscope multiplex ISH): Aqp4/Aldh1l1 in situ validation; astrocytes are **undersampled** by osmFISH due to segmentation limits[r4].

### Mus musculus · Brain (normal, archived fresh-frozen; hippocampus + prefrontal cortex)
- **RNA** (`DroNc-seq` snRNA, adult archival frozen, n=4 mice): astrocyte nuclei **partition cleanly** as a distinct non-neuronal cluster despite low nuclear RNA content — mean **1,077 genes/nucleus** for non-neuronal nuclei vs 1,810 for neurons[r5]
- **Nuclear recovery is the point**: astrocyte identity survives the ~halving of per-nucleus gene detection that nuclear isolation imposes relative to whole-cell dissociation; glial clusters were not collapsed into a single low-quality bin[r5]. See [[nuclear_low_rna_non_neuronal_recovery]].
- **Nuclei vs cells readout**: nuclear libraries are 46.2% exonic / 41.8% intronic (vs 75.2% / 9.1% for cells), so astrocyte transcripts in nuclear data are dominated by nascent intronic reads — quantitation against exonic-only references undercounts them[r5]. See [[nuclear_vs_cellular_read_composition]].
- **No dissociation required**: nuclei are isolated from frozen tissue without enzymatic dissociation, so reactive-astrocyte programs (e.g. `GFAP`-linked gliosis signatures) cannot be dissociation-induced artifacts in this dataset[r5]. See [[dissociation_stress_signature]].
- **Assignment is unsupervised and not marker-tabled by the study**: the archiving paper reports astrocyte *cluster partition* (identifier retained) but does not publish a replacement marker panel; canonical astrocyte markers above therefore remain the gating anchor[r5].

### Homo sapiens · Brain (normal, archived post-mortem GTEx; hippocampus + prefrontal cortex)
- **RNA** (`DroNc-seq` snRNA, 7 frozen post-mortem specimens, adults 40–65 y, archived 3.5–5.5 y at GTEx): astrocyte nuclei recovered from **every** specimen; non-neuronal mean **607 genes/nucleus** (vs 1,238 for neurons)[r5]
- **Robustness**: recovery holds across donors of different age and post-mortem/freeze interval; the paper groups nuclei **by cell type rather than by donor**, indicating astrocyte signals are donor-independent[r5]
- **Caveat**: inter-individual variation (aging/pathology) was explicitly **not assessed**, and detection depth (~10k reads/nucleus) is below saturation — human astrocyte proportions here are not a quantitative reference[r5]

<!-- merged from astrocyte_corces2020_scatac_reference -->
### Homo sapiens · Multi-region Brain (cognitively healthy adult, postmortem)
- **Chromatin** (`10x scATAC-seq v1`, ArchR iterative LSI + Harmony, 70,631 cells / 359,022 union peaks, 39 donors, 7 regions): astrocyte compartment resolves as broad clusters **13–17**[r6]
- **Accessibility markers used for annotation**: open:GFAP[r6], open:FGFR3[r6] — these two genes are the astrocyte-anchoring accessible loci in this reference[r6]
- **Motif / footprint repertoire**: motif:SOX9[r6], motif:SOX10[r6] — **shared with oligodendrocytes** (see [[oligodendrocyte_picalm_regulatory_niche]]); the SOX9/SOX10 pair is the shared glial motif axis, not an astrocyte-specific discriminator[r6]
- **Regional heterogeneity**: clusters 13–17 are not a single homogeneous population — 13 of the atlas's 24 broad clusters are region-specific, and the astrocyte compartment contributes to region-differentiated clusters in the isocortex and hippocampus annotations[r6]. Regional peak differences must therefore be read as *region* effects entangled with astrocyte chromatin state[r6]
- **Gene activity**: MAGIC-imputed gene-activity scores were used in place of measured mRNA for marker-based annotation (as for all clusters in this reference)[r6]
- **Heritability**: enrichment testing across cluster peak sets (LDSC) found **no significant AD or PD heritability enrichment** in the astrocyte peak set — the enrichment signal in this reference is confined to microglia (see [[microglia_ad_pd_risk_element_spi1]])[r6]
- **Bulk-vs-single-call confound (explicitly acknowledged)**: bulk region-specific peaks correspond largely to the cell type most abundant in the sampled region; the astrocyte compartment in the isocortex/hippocampus is precisely where this confound bites hardest, and is corrected only by reference to this single-cell annotation[r6]


### Mus musculus & Homo sapiens · Brain (Allen Whole-Brain WMB & WHB Reference)

- **Mouse WMB** (`10x scRNA-seq / MERFISH`): Allen class `30 Astro-Epen` separates telencephalic `Astro-TE NN` (`+Aqp4`, `+Gja1`, `+Slc1a3`), non-telencephalic `Astro-NT NN` (`+Agt`, `+Slc6a11`), olfactory `Astro-OLF NN`, and cerebellar `Bergmann NN` (`+Gdf10`, `+Hopx`) — see [[allen_wmb_astro_epen]] and [[allen_wmb_sub_astro_te_nn]][r7][r8].
- **Human WHB** (`10x snRNA-seq`): Human `Astrocyte` (13 clusters) and `Bergmann glia` superclusters resolve regional telencephalic vs non-telencephalic astrocytic states — see [[astrocyte]] and [[allen_whb_bergmann_glia]][r9].

<!-- merged from allen_whb_astrocyte -->
### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +FGFR3[r9], +AC012405.1[r9], +OBI1-AS1[r9], +TNC[r9], +GFAP[r9], +CD38[r9]; neurotransmitter profile `non-neuronal / mixed`; enriched brain regions: Cerebral cortex, Hippocampus, Basal forebrain, Hypothalamus, Amygdala, Thalamus[r9].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Astro_52 | LINC01727, FGFR3, LINC00499, ZNF98, PRDM16-DT | Cerebral cortex: 90.3%, Hypothalamus: 3.9%, Hippocampus: 2.2% |
| Astro_53 | LINC00499, GLI3, OAF, ETNPPL, PRDM16-DT | Hippocampus: 96.3%, Cerebral cortex: 1.5%, Basal forebrain: 1.3% |
| Astro_54 | ETNPPL, LINC00499, GLI3, OBI1-AS1, FGFR3 | Cerebral cortex: 38.8%, Hippocampus: 33.1%, Amygdala: 22.1% |
| Astro_55 | ETNPPL, AC097518.2, PRDM16-DT, AL445259.1, CD38 | Basal forebrain: 82.4%, Thalamus: 7.0%, Hypothalamus: 5.0% |
| Astro_56 | TNC, GFAP, OBI1-AS1, FGFR3, GJA1 | Hypothalamus: 30.0%, Thalamus: 21.5%, Amygdala: 14.3% |
| Astro_57 | CD38, OBI1-AS1, FGFR3, AL627316.1, AC012405.1 | Hippocampus: 66.8%, Basal forebrain: 25.3%, Cerebral cortex: 4.0% |
| Astro_58 | ID3, AQP4, GFAP, FGFR3, MLC1 | Cerebral cortex: 57.1%, Hippocampus: 37.8%, Amygdala: 3.0% |
| Astro_59 | LGR6, SDC4, ITPRID1, FGFR3, SLC14A1 | Pons: 36.2%, Cerebellum: 36.1%, Medulla: 10.9% |
| Astro_60 | TNC, SLC14A1, GJA1, SDC4, OBI1-AS1 | Thalamus: 37.1%, Midbrain: 31.3%, Pons: 16.8% |
| Astro_61 | AC012405.1, TNC, GFAP, ID3, AC073941.1 | Hippocampus: 47.7%, Cerebral cortex: 21.1%, Basal forebrain: 19.2 |
| Astro_62 | TNC, ANGPTL4, AC012405.1, GFAP, CPAMD8 | Basal forebrain: 40.2%, Cerebellum: 19.3%, Midbrain: 16.2% |
| Astro_63 | LINC01094, CD44, GFAP, AC012405.1, APLNR | Medulla: 38.6%, Spinal cord: 20.0%, Pons: 15.4% |
| Astro_64 | AC112253.1, AC098656.1, NAA11, LINC01094, CD44 | Hypothalamus: 93.0%, Amygdala: 1.6%, Thalamus: 1.6% |

## Distinguishing

- vs [[microglia]]: `+AQP4/+ALDH1L1/+SLC1A2/+SOX9` and negative for hematopoietic `PTPRC/P2RY12/CSF1R`[r1,r2].
- vs [[neuron]]: lacks synaptic machinery `SNAP25/SYT1/RBFOX3`[r1].
- vs [[oligodendrocyte]] / [[ependymal_cell]]: mouse CNS, `+Aqp4` (astrocyte-specific within macroglia), `-Foxj1` (excludes ependymal)[r4].
- **Regional subtype caution**: `Reln+` / `Slit1+` dorsoventral astrocyte subtypes reported elsewhere were **not** recovered in the Zeisel 2018 mouse taxonomy — absence here is a sampling/annotation-scope note, not a refutation[r4].
- **Under nuclear capture**: the discrimination above is preserved in snRNA-seq — astrocyte nuclei separate from microglia / oligodendrocyte / OPC nuclei even at 607–1,077 genes per nucleus, so `+Aqp4`-type gating remains usable without whole-cell input[r5].

<!-- merged from astrocyte_corces2020_scatac_reference -->
- **vs [[oligodendrocyte_picalm_regulatory_niche]]**: both share motif:SOX9[r6] and motif:SOX10[r6]; the split rests on `MAG`/`SOX10`-anchored accessibility in oligodendrocytes versus `GFAP`/`FGFR3` in astrocytes — the SOX pair alone is **not** discriminative in this reference[r6].
- **vs [[microglia_ad_pd_risk_element_spi1]]**: microglia carry the `SPI1` motif/footprint and `IBA1`/`CD14`/`CD11C` accessibility; astrocyte clusters do not — and are separated from microglia by both motif and marker axis[r6]. See [[microglia]] for the RNA/protein identity anchor.
- **vs neurons**: pan-neuronal accessibility (`NEFL`, `RBFOX3`, `VGF`, `GRIN1`) with `JUN`/`FOS` footprints is absent from astrocyte clusters; the astrocyte compartment is a non-neuronal cluster class[r6].
- **Clusters 13–17 are one identity, five clusters**: the study treats astrocyte as one cell class spanning five broad clusters that differ by region, not by lineage; do not split this page into `cell_state` children on cluster number alone[r6].

<!-- merged from allen_whb_astrocyte -->
- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (FGFR3, AC012405.1, OBI1-AS1, TNC, GFAP) and regional enrichment in Cerebral cortex, Hippocampus, Basal forebrain, Hypothalamus[r9].

## Annotation Pitfalls

- **Do not read cluster 13 vs 15 as subtypes**: with region of dissection as the dominant driver and no marker-level validation, cluster-to-cluster differences within 13–17 should be read as region/composition effects[r6].
- **Cluster 18 is a doublet artifact, not an astrocyte state**: the atlas flags cluster 18 as putative doublets and **excludes** it — do not merge it into the astrocyte or any other rosters[r6].
- **SOX9/SOX10 overlap is a known ambiguity**: an astrocyte-vs-oligodendrocyte call based on `SOX9`/`SOX10` footprint alone will be ambiguous here; require `GFAP`/`FGFR3` (astrocyte) versus `MAG`/`SOX10`-anchored accessibility (oligodendrocyte)[r6].
- **ATAC ≠ expression**: this page reports chromatin accessibility and imputed gene-activity scores. `GFAP` accessibility is not `GFAP` protein level, and the reactive-gliosis literature's GFAP-high state cannot be read off this reference[r6].
- **No enrichment ≠ no role**: LDSC non-enrichment is measured against 9,707 tested AD/PD GWAS SNPs (3,245 AD / 44 loci; 6,496 PD / 86 loci) in a cognitively healthy cohort; loci with coding-region LD SNPs were excluded from downstream analysis, further limiting power[r6]. See [[ad_pd_gwas_non_coding_variant_tier_framework]].
- **Assay route**: bulk-vs-scATAC peak overlap is asymmetric (89% of bulk peaks fall in the scATAC union but only 34% of sc peaks are in bulk), so an astrocyte element absent from bulk data is not thereby absent from astrocytes[r6].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5
- [r5] Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., ... & Regev, A. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nature Methods, 14(10), 955-958. 10.1038/nmeth.4407 | year: 2017 | if: 36.1 | weight: 31.6
- [r6] Corces, M. R., Shcherbina, A., Kundu, S., Gloudemans, M. J., Frésard, L., Granja, J. M., ... & Greenleaf, W. J. (2020). Single-cell epigenomic analyses implicate candidate causal variants at inherited risk loci for Alzheimer's and Parkinson's diseases. Nature Genetics, 52(11), 1158-1168. 10.1038/s41588-020-00721-x | year: 2020 | if: 31.7 | weight: 28.7
- [r7] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r8] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r9] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Canonical Cell Ontology anchor: `CL:0000127`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: astrocyte`.
- **Naming convention (Zeisel 2018)**: cluster labels follow `AC<region>` — `ACBG` (Bergmann), `ACOB` (olfactory bulb), `ACTE1/2` (telencephalon), `ACNT1/2` (non-telencephalon), `ACMB` (midbrain)[r4].
- **`Gfap`-hi is not a state lineage marker**: `Gfap` high vs low reflects local environment (fibrous/glia limitans vs protoplasmic) and cuts across all 7 regional types; do not treat `Gfap`-hi as an activated/reactive-only readout in mouse whole-nervous-system data[r4].
- **Region-restricted markers are the discriminative axis** (`Mfge8`/`Agt`/`Gdf10`/`Myoc`/`Islr`), not dorsoventral markers; the `Mfge8`↔`Agt` boundary is the sharpest regional switch in the astrocyte taxon and maps onto the telencephalon–diencephalon border[r4].
- **Cross-species caution**: the mouse `Mfge8`/`Agt` telencephalic split is documented in `Mus musculus` only; do not transfer it onto the human `Multi-tissue Reference` section above without matched human data[r4].
- **Nuclear transposability (Habib 2017)**: astrocyte is confirmed recoverable from archival fresh-frozen brain nuclei in **both** mouse and human, at 1,077 / 607 genes per nucleus respectively — a low-RNA population that nonetheless partitions cleanly[r5]. Do not discard astrocyte nuclei as "failed libraries"; see [[nuclear_low_rna_non_neuronal_recovery]] and [[droncseq_single_nucleus_dropseq]].
- **Expected marker dropout in nuclear data**: nuclear RNA is ~half the detected gene count of whole cells and is ~42% intronic, so absence of a canonical astrocyte marker in a single nucleus is weak evidence of non-identity; require cluster-level, not nucleus-level, negatives[r5]. See [[nuclear_vs_cellular_read_composition]].
- **Ploidy/segmentation note is orthogonal to nuclear prep**: astrocyte undersampling in Zeisel 2018 osmFISH was a *segmentation* limit[r4]; DroNc-seq undersampling is a *transcript-capture* limit — different failure modes, do not conflate[r5].

<!-- merged from astrocyte_corces2020_scatac_reference -->
- Canonical Cell Ontology anchor: `CL:0000127`; lineage `parent: astrocyte`. The RNA/protein-level astrocyte identity and its nuclear-capture caveats live on [[astrocyte]] — this page holds the **chromatin-accessibility reference** for the Corces 2020 adult human brain atlas[r6].
- **Granularity rationale**: `cell_type` (not `cell_state`) — clusters 13–17 are one astrocyte identity sampled across regions, with no marker-anchored substate claim[r6].
- **Related assay pages**: [[scatac_seq_archr_harmony]] (ArchR iterative LSI + Harmony, MAGIC imputation), [[omniatac_bulk_atac_seq]] (bulk arm), [[hichip_h3k27ac]] (3D layer), [[gkm_svm_motif_disruption_scoring]] (per-cluster motif models), [[rasqual_caqtl_allelic_imbalance]][r6].
- **Where the disease signal sits instead**: microglial `SPI1`-driven elements ([[microglial_spi1_spi1_motif_pd_ad_risk_axis]]) and oligodendrocyte `SOX`-family elements ([[oligodendrocyte_picalm_eed_regulatory_loop]]) — the astrocyte compartment is not among them in this reference[r6].
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `astrocyte_corces2020_scatac_reference` (`Astrocyte — Corces 2020 scATAC Reference (clusters 13-17)`) into `astrocyte` with lossless `[rN]` preservation.

<!-- merged from allen_whb_astrocyte -->
- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `allen_whb_astrocyte` (`Human Whole-Brain Astrocyte (Allen WHB Siletti 2023)`) into `astrocyte` with lossless `[rN]` preservation.
