---
id: oligodendrocyte
type: cell_identity
granularity: cell_type
title: Mature Oligodendrocyte (MOL)
aliases: [MOL, Mature Oligodendrocyte, Myelinating oligodendrocyte, Oligodendrocyte, OL, NFOL, COP, OPC]
cl_id: CL:0000128
parent: null
confused_with: [schwann_cell, astrocyte, opc_oligodendrocyte_precursor]
core_signature:
  rna:
    pos: [Cldn11, Mobp, Mog, Trf, Plp1, Sox10]
    neg: [Pmp22, Mpz, Cd9, Sparc, Aqp4, Foxj1]
---

# Mature Oligodendrocyte (MOL)

> CNS myelinating macroglia; brain-wide **common type** — a single cross-region identity whose residual diversity is patterning memory plus secondary environmental/axonal cues, not a lineage split.

## Contexts

### Mus musculus · Nervous System (normal, P12–30)
- **RNA** (`10x Chromium scRNA`, brain-wide 19 regions): +Cldn11[r1], +Mobp[r1], +Mog[r1], +Trf[r1], +Plp1[r1], +Sox10[r1], -Pmp22[r1], -Mpz[r1], -Cd9[r1], -Sparc[r1], -Aqp4[r1], -Foxj1[r1]
- **Lineage trajectory recovered in the same dataset**[r1]: `OPC` (oligodendrocyte precursor; a **single** cluster, `Sox10` induced) → `COP` (committed oligodendrocyte precursor, `Mog`+) → `NFOL` (newly formed oligodendrocyte) → `MOL` (mature)
- **Common-type status**: `OPC`, `COP` and `NFOL` are each a **single brain-wide common type** — regional identity is lost along the lineage and only re-emerges as residual patterning memory[r1]
- **Residual Hox patterning memory persisting to MOL**[r1]: spinal cord +Hox6–Hox10; hindbrain +Hox1–Hox5
- **Reverse-genetics anchor**: oligodendrocytes were deliberately **over-sampled** in hindbrain/spinal cord (>200,000 cells removed to balance the dataset); the complete unbalanced set added **no additional structure**, supporting MOL as one common type with regional modulation only[r1]
- **Spatial** (`osmFISH` + Allen ISH correlation): white-matter-restricted MOL maps confirmed[r1]

### Mus musculus · Brain (normal, archived fresh-frozen; hippocampus + prefrontal cortex)
- **RNA** (`DroNc-seq` snRNA, adult archival frozen, n=4 mice): oligodendrocyte nuclei — together with OPC — **partition cleanly** as distinct non-neuronal clusters, at a mean of **1,077 genes/nucleus** for non-neuronal nuclei (vs 1,810 for neurons)[r2]
- **Identity is nuclear-transposable**: the `Sox10`-lineage macroglial program is recoverable without enzymatic dissociation, from tissue frozen and archived rather than fresh[r2]. See [[nuclear_low_rna_non_neuronal_recovery]].
- **Depth caveat**: brain libraries were sequenced at relatively low depth (~10k reads/nucleus), leaving transcriptome saturation (estimated at 19,000–26,000 mapped reads/nucleus) unmet — MOL subtype resolution is therefore **not** tested by this dataset[r2]

### Homo sapiens · Brain (normal, archived post-mortem GTEx; hippocampus + prefrontal cortex)
- **RNA** (`DroNc-seq` snRNA, 7 frozen post-mortem specimens, adults 40–65 y, archived 3.5–5.5 y at GTEx): oligodendrocyte nuclei recovered from **every** specimen as part of the non-neuronal partition; non-neuronal mean **607 genes/nucleus** (vs 1,238 for neurons)[r2]
- **Donor-independence**: nuclei grouped **by cell type rather than by donor** across the 5 adult brains[r2]
- **Caveat**: inter-individual variation (aging/pathology) was explicitly **not assessed**; human MOL proportions from archived post-mortem nuclear data are not a quantitative reference[r2]

## Distinguishing

- vs [[schwann_cell]] (PNS myelinating glia): MOL are `+Cldn11/+Mobp/+Mog/+Trf` and `-Pmp22/-Mpz/-Cd9/-Sparc`; Schwann cells show the mirror image[r1]. This is the sharpest CNS↔PNS glia discriminator in the mouse nervous system taxonomy.
- vs [[astrocyte]]: `-Aqp4`, no vascular endfeet program[r1].
- vs [[ependymal_cell]]: `-Foxj1` (no motile-cilia program)[r1].
- vs OPC: OPC retain `Pdgfra`/`Cspg4`-type precursor programs; MOL are `+Mog/+Trf` mature[r1].
- **Under nuclear capture**: the MOL-vs-OPC distinction is still resolved as separate non-neuronal clusters in DroNc-seq — nuclear transcript loss does not merge the oligodendrocyte lineage stages[r2].

## Annotation Pitfalls

- **Abundance artifact**: oligodendrocyte over-sampling (hindbrain/spinal cord) is the single largest compositional distortion in the Zeisel 2018 dataset; do **not** read raw MOL proportions as biological enrichment without rebalancing[r1].
- **No new MOL subtypes**: contrary to expectations of extensive region-specific mature oligodendrocyte subtypes, this atlas reports **no MOL subtypes beyond** those already described (cf. Marques et al. 2016); MOL diversity is attributed to secondary environmental/axonal cues rather than distinct molecular types[r1].
- **Hox memory is not regional identity**: `Hox` expression in MOL is a *memory* of developmental position that survives to the mature state — it does not license splitting MOL into regional cell types[r1].
- **Intronic-read caution for myelin genes in nuclear data**: nuclear libraries are 46.2% exonic / 41.8% intronic (vs 75.2% / 9.1% for cells), so `Mbp`/`Plp1`-type myelin transcripts detected in nuclei are substantially **nascent, intron-containing** reads[r2]. Two consequences: (a) exonic-only reference quantitation systematically undercounts MOL in snRNA-seq; (b) high intronic myelin signal marks active transcription, not mature-compartment transcript abundance — do not compare nuclear myelin levels directly against whole-cell scRNA values. See [[nuclear_vs_cellular_read_composition]].
- **Nuclear depth is not saturation**: the archived-brain runs (overall human brain mean ~1,683 genes/nucleus; non-neuronal mean 607) sit well below the study's own 19,000–26,000 mapped-read saturation estimate, so a missing MOL marker per nucleus is weak evidence, and the absence of fine MOL subtypes here is a depth/scope note, not a refutation of Marques-type heterogeneity[r2].

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular architecture of the mouse nervous system. Cell, 174(4), 999-1014.e22. 10.1016/j.cell.2018.06.021 | year: 2018 | if: 45.5 | weight: 41.5
- [r2] Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., ... & Regev, A. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nature Methods, 14(10), 955-958. 10.1038/nmeth.4407 | year: 2017 | if: 36.1 | weight: 31.6

## Notes

- Canonical Cell Ontology anchor: `CL:0000128`.
- **Taxonomy position (Zeisel 2018)**: the oligodendrocyte lineage sits under the CNS (neural-tube-derived) branch, distinct from the PNS neural-crest-like glia taxon (Schwann, satellite, enteric glia, OECs)[r1]. `OPC` is nevertheless grouped with the neural-crest-like glia taxon on shared `Sox10`/`Sox9` dependence and migratory behavior — a transcriptional-similarity grouping, **not** a developmental-origin claim[r1].
- Regional `MOL` cluster labels carry `Hox`-code prefixes in the original atlas; the `enriched` codes reported are spinal cord `Hox6–10` / hindbrain `Hox1–5`[r1].
- **Cross-modality concordance benchmark**: single-nucleus and single-cell expression averages correlate at Pearson **r = 0.87**, i.e. identity-level marker signals are preserved under nuclear capture even though absolute gene numbers drop (e.g. 1,683 genes/nucleus in human archival brain vs several thousand per whole cell). Use this when justifying transfer of scRNA-derived MOL annotation vocabularies onto snRNA data[r2]. See [[snrna_scrna_identity_concordance_benchmark]].
- **Archived-frozen input**: MOL are confirmed recoverable from brain tissue that was frozen and stored (GTEx archival, 3.5–5.5 y at collection) — no fresh-tissue requirement, and no dissociation-induced stress program contaminating the myelin readout[r2]. See [[droncseq_single_nucleus_dropseq]] and [[dissociation_stress_signature]].
- **Do not conflate with nuclear low-RNA partition**: oligodendrocyte *and* OPC nuclei both resolve cleanly at 607–1,077 genes/nucleus, so this lineage is a positive control for low-RNA non-neuronal recovery rather than a dropout casualty[r2]. See [[nuclear_low_rna_non_neuronal_recovery]].