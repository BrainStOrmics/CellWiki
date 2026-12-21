---
id: samphi_scar_associated_macrophage_trem2_cd9
type: cell_identity
granularity: cell_state
title: Scar-Associated Macrophage (SAMΦ) — TREM2+ CD9+ CD163+ TIMD4− SPP1+ IL1B+ (Cirrhosis-Expanded)
aliases: [SAMΦ, SAMphi, Scar-associated macrophage, SAM, TREM2+ CD9+ scar macrophage, MP(4), MP(5), SAMΦ(1), SAMΦ(2)]
cl_id: CL:0000235
parent: macrophage
confused_with: [kupffer_cell_cd163_vsig4, kupffer_cell_timd4_marco_fibrosis_loss, monocyte, macro_spp1_trem2_suppressive_tnbc, spp1_macrophage]
core_signature:
  rna:
    pos: [TREM2, CD9, SPP1, IL1B, LGALS3, CCR2, TNFSF12, CD163]
    neg: [TIMD4, MNDA]
  protein:
    pos: [TREM2, CD9, CD163, CD68]
---

# Scar-Associated Macrophage (SAMΦ)

> Cirrhosis-expanded, **scar-restricted** monocyte-derived macrophage gating `TREM2+ CD9+ CD163+`, `-TIMD4`, with an inflammatory/pro-fibrogenic secretome (`SPP1 IL1B LGALS3 CCR2 TNFSF12`)[r1]. One of the three cell types of the hepatic fibrotic niche, together with [[saendo1_profibrogenic_plvap_vwa1_scar]] / [[saendo2_immunomodulatory_ackr1_scar]] and [[sames_scar_associated_mesenchymal_pdgfra]] (see [[fibrotic_niche_three_cell_scar_core]])[r1].

## Contexts

### Homo sapiens · Liver (cirrhosis / fibrotic niche)
- **RNA** (`10x 3' v2`, CD45+ sorted): +TREM2[r1], +CD9[r1], +SPP1[r1], +IL1B[r1], +LGALS3[r1], +CCR2[r1], +TNFSF12[r1], +CD163[r1], -TIMD4[r1]
- **Cluster origin**: MP compartment clusters **MP(4)/MP(5) → SAMΦ(1)/SAMΦ(2)**; expanded **per-liver in cirrhosis** relative to healthy controls (n=5 healthy / 5 cirrhotic livers)[r1]
- **Hybrid marker phenotype**: `+CD163` (a Kupffer-cell-shared marker) combined with tissue-monocyte features — an apparent TMo + KC hybrid that must **not** be read as Kupffer identity[r1]
- **`MNDA` RNA-protein decoupling**: `MNDA` is **downregulated at the RNA level** in SAMΦ but detectable at protein level; do not use `MNDA` RNA as a positive gate[r1]
- **Topography** (`smFISH` RNAscope `Hs-TREM2`, ACD 420498; multiplex IF with tyramide Cy3/Cy5/Fluorescein; collagen): SAMΦ are **restricted to collagen-positive scar regions / fibrotic septae** and absent from the parenchymal regenerative nodules[r1]
- **Ontogeny**: **monocyte-derived and terminally differentiated**. RNA-velocity/PAGA-style trajectory places PBMC → SAMΦ (or PBMC → cDC) with a **higher transition probability from tissue monocytes (TMo) than from Kupffer cells**; there is **no KC→SAMΦ and no SAMΦ→KC** trajectory[r1]
- **Putative TFs / regulons**: **HES1**, **EGR2**[r1]
- **Cycling subpopulation**: MP subclustering of cycling cells recovers cDC1, cDC2, KC and SAMΦ; the **cycling SAMΦ subpopulation expands in cirrhosis**, i.e. local proliferation contributes to the expansion[r1]
- **Pro-fibrogenic activity (functional)**: sorted SAMΦ **conditioned media increases fibrillar collagen expression by primary human hepatic stellate cells**; protein-level secretion of mediators is elevated — the up-program is *Module 1*: `SPP1`, `LGALS3`, `CCL2`, `CXCL8`, `PDGFB`, `VEGFA` (fibrosis and angiogenesis ontologies), see [[samphi_profibrogenic_metagene_module1]][r1]
- **Ligand side of the niche axes**: SAMΦ supplies **TNFSF12** and **PDGFB** (plus EGFR ligands) to `PDGFRA+` SAMes — see [[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]][r1]
- **Protein validation**: flow cytometry confirms **TREM2+ CD9+** macrophage expansion in human fibrotic liver[r1]
- **Mouse comparator** (`CCl4`, 24 h after final injection): cross-species CCA clusters human SAMΦ with **mouse mMP(2)**, a `Cd9+ Trem2+ Spp1+ Lgals3+` injury-specific population that expands in murine fibrosis; mSAMΦ co-culture raises fibrillar collagen in quiescent murine HSC (see [[sc_aggregation_cross_species_human_mouse_liver]])[r1]

### Homo sapiens · Liver (NAFLD / NASH — bulk deconvolution)
- **Whole-liver microarray deconvolution** (`bulk`, two independent NAFLD cohorts): SAMΦ **expands in NASH**, and the expansion rises with **NAS and fibrosis score**; no association with other demographic variables — supporting SAMΦ as a general fibrosis-associated unit across chronic liver disease[r1]

## Distinguishing

- **vs [[kupffer_cell_cd163_vsig4]] / [[kupffer_cell_timd4_marco_fibrosis_loss]]**: both are `CD163+`, but Kupffer cells are `+MARCO`, `+VSIG4`, and split by **`TIMD4`** (KC(1) TIMD4+ is retained in cirrhosis), whereas SAMΦ are **`-TIMD4`, `-MARCO`, `+TREM2`, `+CD9`, `+SPP1`, `+IL1B`** and are **topographically distinct** — the KC signature (metagene C) maps to the parenchyma, the SAMΦ signature to collagen-positive septae[r1]
- **vs [[monocyte]] / tissue monocytes (TMo)**: TMo are the direct precursor (metagene signatures D/E) but lack the `TREM2/CD9/SPP1` scar core and the secreted Module 1 program; SAMΦ are described as **terminally differentiated**[r1]
- **vs [[macro_spp1_trem2_suppressive_tnbc]] / [[spp1_macrophage]] (tumour TAM states)**: these share the `SPP1`/`TREM2` module but are **tumour-microenvironment** entities (tumour-restricted, immunosuppressive/T-cell-suppressive readout). SAMΦ is defined in **cirrhosis** and within the collagenous fibrotic niche; do not merge the entries — the shared `SPP1/TREM2` program reflects a pan-tissue lipid-associated/scar program, not a shared cell type[r1]
- **vs [[saendo1_profibrogenic_plvap_vwa1_scar]] / [[sames_scar_associated_mesenchymal_pdgfra]]**: those are `-PTPRC` NPC lineages (`CD34+ PLVAP+` endothelium; `PDGFRA+ COL1A1` mesenchyme); SAMΦ is hematopoietic (`+CD45`, `+CD68`, `+CSF1R`)[r1]

## Annotation Pitfalls

- **`CD163` + `SPP1` does not equal Kupffer cell**: the hybrid `CD163+ TREM2+` phenotype is exactly the trap. Require `-TIMD4` and `-MARCO`, plus scar-region spatial confirmation[r1]
- **`MNDA` is discordant**: `MNDA` mRNA is **down** in SAMΦ while protein is detectable — an RNA-level negative read must not be used to exclude SAMΦ[r1]
- **Do not infer a KC→SAMΦ transition** from shared expression; the trajectory analysis explicitly reports no KC↔SAMΦ edge, and the KC source is `TIMD4+` cells whose numbers are **unchanged** in cirrhosis[r1]
- **Sorting bias**: `CD45+`/`CD45−` FACS enrichment fixes the immune-to-stromal ratio but mean that per-cluster proportions are **not** direct tissue abundances; cirrhosis aetiologies were heterogeneous (viral, alcohol) and n=5 per group (see [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]])[r1]
- **Dissociation artefact control**: the pipeline was designed for <3 h from patient to droplet encapsulation, with wedge biopsy taken before vascular inflow interruption, to suppress the [[dissociation_stress_signature]]; a `FOS/JUN`-high "activated macrophage" cluster would be expected to be artefactual in this assay[r1]
- **Spatial claim is smFISH/IF-based, not deconvolution-based**: the scar restriction rests on RNAscope (`Hs-TREM2`) plus collagen/multiplex IF, not on computational mapping[r1]
- **NAFLD evidence is bulk deconvolution only** — associative, not causal, and does not resolve `KC` versus `SAMΦ` contributions in the same way single-cell data does[r1]

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., ... & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. 10.1038/s41586-019-1631-3 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Assay**: 10x Genomics Chromium **3′ v2**, FACS-sorted `CD45+` and `CD45−` NPC fractions, 66,135 liver-resident cells from 10 livers (5 healthy, 5 cirrhotic), 21 clusters / 10 lineages; parallel PBMC reference used for a `CXCR4`-based tissue-residency filter (see [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]])[r1]
- **Context page**: [[human_cirrhotic_liver_cd45_npc_ramachandran2019]]; cross-disease complement to [[aizarani2019_human_liver_atlas]] (non-diseased liver) and [[liver_cancer_time_timelaser_xue2022]] (tumour)[r1]
- **Open access**: gene browser at livercellatlas.mvm.ed.ac.uk[r1]
- **Known confusions to record as `confused_with`**: TREM2+ lipid-associated macrophages described in other fibrotic/metabolic tissues; tumour `SPP1+`/`TREM2+` TAMs[r1]
- Related features: [[samphi_profibrogenic_metagene_module1]], [[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]], [[fibrotic_niche_three_cell_scar_core]], [[kupffer_timd4_marco_selective_fibrotic_loss]]
- **Conflict status**: single-paper ingest; `TREM2+ CD9+` SAMΦ is a **new** scoped entity relative to the existing Kupffer (`kupffer_cell_cd163_vsig4`) and tumour-TAM pages, so no marker-polarity contradiction is registered; the `CD163` overlap with Kupffer cells is a shared marker, logged as an annotation pitfall rather than a contradiction[r1]