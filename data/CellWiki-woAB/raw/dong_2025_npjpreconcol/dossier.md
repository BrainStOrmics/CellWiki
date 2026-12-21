# Vestibular Schwannoma Cellular Heterogeneity: Integrated scRNA-seq + Spatial Transcriptomics (Dong et al., 2025)

## Study Snapshot
- **Disease**: Vestibular schwannoma (VS) — benign Schwann-cell neoplasm of the vestibulocochlear nerve sheath; 7–12% of intracranial tumors, 80–95% of cerebellopontine-angle tumors.
- **Design**: 5 patients — scRNA-seq (VS1–VS3, BD Rhapsody microwell) + 10x Visium FFPE spatial transcriptomics (VS_S1, VS_S2). **scRNA and ST are not matched samples.**
- **Sample histology**: VS_S1 (2,294 spots; median 224,536 reads/spot) = **Antoni-A predominant**; VS_S2 (2,799 spots; 179,011 reads/spot) = **mixed Antoni-A + Antoni-B**.
- **No normal vestibular nerve control; no animal/in vitro functional validation.** Small cohort → rare-subtype generalizability limited.

## Lineage Architecture (8 scRNA clusters)
| Lineage | Defining markers | Notes |
|---|---|---|
| Schwann cell | SOX2, PMP2, S100B, NRXN1, RELN, CADM2, PRIMA1, FOXD3 | Neoplastic backbone; 5 transcriptionally distinct sub-states |
| Macrophage | PTPRC, CD68, CD74, C1QA, MS4A7, TFEC, EBI3 | Dominant myeloid population |
| T cell | CCL5, TRBC2, CD3E, CD8A, CD3G, IL7R, GZMH, CD96 | Mixed CD4/CD8 |
| Neutrophil | S100A9, S100A8, FCGR3B, AQP9, CXCR1, S100A12 | |
| Mast cell | TPSB2, TPSAB1, CPA3, MS4A2, SLC18A2, HDC | |
| Fibroblast | DCN, LUM, CYP1B1, OGN, VIT, OMD, SCARA5 | Central stromal organizer |
| Vascular SMC | RGS5, ACTA2, TAGLN, MYH11, HIGD1B, ANO1, PLN | Perivascular/mural |
| Endothelial | PLVAP, VWF, FLT1, CYYR1, MECOM, DLL4, GPIHBP1 | |

**Novel Schwann-cell sub-states** — NOVhi, JUNB+, PMP2+, **VEGFA+**, PRX+ — represent a spectrum from biosynthetic/neural-development (PMP2+, NOVhi) through repair/microenvironment-modulating (JUNB+) to **angiogenic tumor-core organizer (VEGFA+)** and mature/myelinating differentiation (PRX+ expressing NCMAP, MAG). Neoplastic-potential markers **SAMHD1, GFRA3, VGLL3** elevated outside the PRX+ state.

## Key Findings

### 1. VEGFA+ Schwann Cells as a Central Tumor-Core Angiogenic Organizer
- **GO enrichment**: ECM organization, wound healing, epithelial proliferation, peptidase regulation, angiogenesis.
- **Spatial localization**: tightly clustered in the **center of the tumor core** (strong lower-central focus in VS_S1; discrete foci in VS_S2).
- **No significant spatial correlation with any non-Schwann compartment** — yet by **CellChat V2** it holds the *thickest* outgoing edges, abluminally to endothelium, VSMC, and neutrophils, and broadly to macrophage/fibroblast/T/mast.
- Positively co-localized (5-spot radius) with **NOVhi SC**.
- Consistent with prior literature (Huo et al.): aggressively growing VS carry higher S100B+VEGFA+ SC fractions. VEGFA acts via VEGFR2/ERK → SC proliferation, migration, differentiation; heparin-bound, neurotrophic/nerve-regenerative.

### 2. Spatial Ecotypes (ISCHIA k=5, k-means on composition)
| Ecotype | Dominant composition | Pathology | Enriched processes |
|---|---|---|---|
| **CC1** | SC 52 / Fibro 25 / Macro 16 | Transition zone | PNS axon regeneration, neuroprotection, humoral response, histamine transport |
| **CC2** | SC 66 / Fibro 15 / Macro 14 | **Antoni-A** | Vascular development, angiogenesis, endothelium development |
| **CC3** | SC 77 / Fibro 8 / Macro 12 | **Antoni-A** | Axonogenesis, axon guidance, synapse assembly |
| **CC4** | SC 26 / VSMC 23 / Endo 21 / Fibro 15 | **Antoni-B** | ECM organization, cell-substrate adhesion, renal system development |
| **CC5** | SC 35 / Fibro 33 / Macro 20 | **Antoni-B** | Keratinocyte differentiation/keratinization, barrier formation, inflammatory regulation |

- VS_S1 (Antoni-A) = CC2 + CC3; VS_S2 (mixed) = CC1/CC2/CC5 with CC5 concentrated lower-right.
- Note: internal inconsistency in reported ecotype cluster counts (k=5 selected; "ten clusters" stated) — a caveat for ecotype-level reproducibility.

### 3. MISTy Multi-View Spatial Dependency (intra-spot ~55 µm / juxta 5-spot ~200 µm / para 15-spot ~3000 µm)
- **Endothelial → VSMC** abundance prediction is the strongest, sample-invariant axis (vascular interdependency).
- **Schwann cells best predict** fibroblast, macrophage, mast cell, neutrophil, T-cell abundance (VS_S1).
- **Fibroblast–SC co-localization** robust; **macrophage–fibroblast** correlation significant (fibroblast-mediated chemotaxis).
- VS_S2-specific: fibroblasts gain predictive power for SC; macrophage co-localization attenuates → sample-specific architecture effects.
- **SC-subtype spatial logic**: PRX+ predicted by fibroblast density; PMP2+/JUNB+ by macrophage presence; NOVhi by fibroblast distribution (high-NOVhi zones sit **far from fibroblast-dominant zones**); VEGFA+ unpredictable from non-SC composition.
- 4-module SC subtype niche network: (i) Macrophage–PMP2+–JUNB+; (ii) Mast–NOVhi–VEGFA+; (iii) PRX+–Fibroblast–Neutrophil–T cell; (iv) Endothelial–VSMC.

### 4. Fibroblast–Schwann Cell Communication (CellChat V2, VS_S2)
- Enriched ligand–receptor pairs: **PSAP/GPR37L1** and **SPP1/CD44**, validated by multiplex IF co-localization (20 & 50 µm scale bars).
- SCs are predominantly **receivers** of GRN, IGF, SEMA3, PSAP, NRG.
- Fibroblasts are **senders/central hubs** for FGF, PSAP, MDK, IGF, ANGPTL, CXCL.
- SC-side receptors: MDK–(ITGA6+ITGB1) [highest], MDK–LRP1/SDC4/NCL, PSAP–GPR37L1, IGF2–(ITGA6+ITGB4), FGF2–FGFR1, PROS1/GAS6–AXL, PDGFA–PDGFRA, HBEGF–EGFR.
- Fibroblast-centric strong edges: FGF and IGF → NOVhi SC, VEGFA+ SC (IGF also → JUNB+, PMP2+); macrophage → VEGFA+ SC strongest non-fibroblast edge.
- **Biology**: PSAP (prosaposin) = neurotrophic; promotes myelinating glial survival and sulfatide synthesis, not proliferation. SPP1 (osteopontin) = injury-associated; promotes outgrowth of injured **motor** (not sensory) axons via CD44.

### 5. Methods & Analytical Pipeline
- **Dissociation**: ice-cold PBS mince (2–4 mm³) → 300×g 5 min 4 °C → 37 °C 30–120 min enzymatic digestion (JZ-SC-58207) at 90–105 rpm → 1:5 medium stop → 100→70→40 µm strainers → 500×g 8 min → viability by Calcein AM / Draq7.
- **Capture**: BD Rhapsody microwell cartridge + oligo-dT mRNA & AbSeq; Illumina NovaSeq PE150.
- **Processing** (Seurat v5.0, R 4.3.2): mitochondrial >15% filtered; LogNormalize; 2,000 HVGs; PCA (25 PCs); UMAP; Wilcoxon DEGs |log₂FC|>0.5, min.pct>25%.
- **Visium**: FFPE slide (PN 1000185); Space Ranger v1.3 → GRCh38; SCTransform + FindIntegrationAnchors.
- **MISTy** (mistyR v1.9.1): views = intrinsic / juxta (r=5) / para (r=15, Gaussian weights; para radius = mean NN distance + SD).
- **ISCHIA** v1.0.0.0: PCA → Composition.cluster() → elbow k=5.

## Caveats
- **No normal vestibular nerve** comparator; **unmatched** scRNA/ST donor sets; n=3 scRNA / n=2 ST.
- **No functional validation** — VEGFA+ SC tumorigenicity/angiogenic causality remains inferential.
- VS_S1 vs VS_S2 differences confound histology (Antoni-A vs mixed) with patient biology.
- Ecotype count reporting inconsistency (k=5 vs "ten clusters").
- SPP1/CD44 and PSAP/GPR37L1 signaling inferred from co-localization + CellChat, not perturbation.

## Positioning vs Prior VS Literature
- **Chu et al.**: SC functional heterogeneity, neuronal survival/axon regeneration, stromal contribution — extended here to spatially-resolved ecotypes.
- **Barrett et al.**: injury-like VS-SCs recruiting myeloid via CSF1; larger tumors; scATAC-seq — consistent with JUNB+/repair-like SC and macrophage-organizing niche found here.
- **Huo et al.**: aggressively growing VS enriched for S100B+VEGFA+ SC by multiplex IF — corroborated here at single-cell + spatial resolution.

---

```json entity-manifest
[
  {"type": "context", "id": "vestibular_schwannoma_scrnaseq_spatial_dong2025", "action": "create", "title": "Vestibular Schwannoma Integrated scRNA-seq + Visium Spatial Cohort (Dong 2025, n=5)", "cl_id": null, "parent": null, "notes": "5 patients: scRNA-seq VS1-VS3 (BD Rhapsody) + Visium VS_S1 (Antoni-A) and VS_S2 (mixed Antoni-A/B); unmatched samples, no normal nerve control."},
  {"type": "cell_identity", "id": "schwann_vegfa_angiogenic", "action": "create", "title": "VEGFA+ Angiogenic Schwann Cell (Tumor-Core Organizer)", "cl_id": "CL:0002573", "parent": "schwann_cell", "notes": "Tumor-core-localized SC subtype; ECM organization, wound healing, angiogenesis GO; highest abluminal CellChat outgoing to endothelium/VSMC/neutrophil; co-localizes with NOVhi SC; no correlation with non-SC spatial composition."},
  {"type": "cell_identity", "id": "schwann_novhi_axonogenic", "action": "create", "title": "NOVhi Schwann Cell (Axonogenesis/Synapse Organization)", "cl_id": "CL:0002573", "parent": "schwann_cell", "notes": "GO: axon development, axonogenesis, synapse organization, cell-substrate adhesion, wound healing; positively co-localized with VEGFA+ SC; high-expression zones far from fibroblast-dominant zones; predicted by fibroblast distribution."},
  {"type": "cell_identity", "id": "schwann_junb_gliogenic", "action": "create", "title": "JUNB+ Gliogenic Schwann Cell (Microenvironment-Modulating)", "cl_id": "CL:0002573", "parent": "schwann_cell", "notes": "GO: gliogenesis, myeloid cell differentiation, regulation of hemopoiesis, nervous system development; spatially correlated with macrophage presence; part of Macrophage-PMP2+-JUNB+ niche axis."},
  {"type": "cell_identity", "id": "schwann_pmp2_biosynthetic", "action": "create", "title": "PMP2+ Biosynthetic Schwann Cell (Translation-High)", "cl_id": "CL:0002573", "parent": "schwann_cell", "notes": "GO: cytoplasmic translation (logP 52), ribonucleoprotein complex biogenesis, RNA splicing; widespread; spatially correlated with macrophage presence."},
  {"type": "cell_identity", "id": "schwann_prx_myelinating_mature", "action": "create", "title": "PRX+ Mature/Metabolically Active Schwann Cell (NCMAP+ MAG+)", "cl_id": "CL:0002573", "parent": "schwann_cell", "notes": "GO: ribose phosphate metabolism, aerobic respiration, ATP metabolism, actin organization; expresses mature myelinating NCMAP/MAG; distribution best predicted by fibroblast density; surrounds fibroblast expression regions; lower tumorigenic potential."},
  {"type": "cell_identity", "id": "vs_fibroblast_sc_niche_stromal", "action": "create", "title": "Vestibular Schwannoma Stromal Fibroblast (DCN+ LUM+ CYP1B1+ OGN+)", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "Central communication hub sending FGF, PSAP, MDK, IGF, ANGPTL, CXCL; strong SC co-localization; fibroblast-mediated macrophage chemotaxis; predictive power for SC abundance enhanced in VS_S2."},
  {"type": "cell_identity", "id": "vs_vascular_smooth_muscle", "action": "create", "title": "Vestibular Schwannoma Vascular Smooth Muscle Cell (RGS5+ ACTA2+ MYH11+ HIGD1B+)", "cl_id": "CL:0000192", "parent": "smooth_muscle_cell", "notes": "Antoni-B CC4 ecotype dominant (VSMC 23, Endo 21); abundance strongly predicted by endothelial cells across all spots in both samples (vascular interdependency)."},
  {"type": "feature", "id": "spatial_ecotype_antoni_a_angiogenic_cc2", "action": "create", "title": "Spatial Ecotype CC2: Antoni-A Angiogenic/Vascular Niche (SC66/Fibro15/Macro14)", "cl_id": null, "parent": null, "notes": "ISCHIA k-means k=5 composition ecotype; enriched for vascular system development, angiogenesis, endothelium development; predominant in VS_S1 Antoni-A and present in VS_S2."},
  {"type": "feature", "id": "spatial_ecotype_antoni_a_axonogenic_cc3", "action": "create", "title": "Spatial Ecotype CC3: Antoni-A Axonogenesis/Neural Development Niche (SC77/Fibro8/Macro12)", "cl_id": null, "parent": null, "notes": "GO: axonogenesis, axon guidance, synapse assembly, nervous system development; predominant in Antoni-A VS_S1."},
  {"type": "feature", "id": "spatial_ecotype_antoni_b_ecm_cc4", "action": "create", "title": "Spatial Ecotype CC4: Antoni-B ECM/Vascular Niche (SC26/VSMC23/Endo21/Fibro15)", "cl_id": null, "parent": null, "notes": "GO: ECM organization, cell-substrate adhesion, renal system development; defining ecotype of Antoni-B pathology."},
  {"type": "feature", "id": "spatial_ecotype_antoni_b_barrier_cc5", "action": "create", "title": "Spatial Ecotype CC5: Antoni-B Barrier/Inflammatory Niche (SC35/Fibro33/Macro20)", "cl_id": null, "parent": null, "notes": "GO: keratinocyte differentiation/keratinization, barrier formation, inflammatory regulation; concentrated lower-right in VS_S2."},
  {"type": "feature", "id": "spatial_ecotype_transition_cc1", "action": "create", "title": "Spatial Ecotype CC1: Transition Zone (PNS Axon Regeneration/Neuroprotection)", "cl_id": null, "parent": null, "notes": "SC52/Fibro25/Macro16; enriched for PNS axon regeneration, neuroprotection, humoral response, histamine transport; uniformly distributed in VS_S2."},
  {"type": "feature", "id": "fibroblast_schwann_cellchat_psap_spp1_axis", "action": "create", "title": "Fibroblast–Schwann Cell Signaling Axis: PSAP/GPR37L1 and SPP1/CD44", "cl_id": null, "parent": null, "notes": "CellChat V2 enriched SC-fibroblast pairs validated by multiplex IF co-localization (20/50 um bars). SCs receive GRN/IGF/SEMA3/PSAP/NRG; fibroblasts send MDK/IGF/FGF/ANGPTL/CXCL; SC receptors MDK-(ITGA6+ITGB1) highest, MDK-LRP1/SDC4/NCL, IGF2-(ITGA6+ITGB4), FGF2-FGFR1, PROS1/GAS6-AXL, PDGFA-PDGFRA, HBEGF-EGFR."},
  {"type": "feature", "id": "misty_multiview_spatial_dependency_sc_niche", "action": "create", "title": "MISTy Multi-View Spatial Dependency Network (Intra-spot/Juxta/Para) of VS Cell Types", "cl_id": null, "parent": null, "notes": "Three spatial scales (~55/200/3000 um, Gaussian weights). Endothelial->VSMC invariant; Schwann cells best predict fibroblast/macrophage/mast/neutrophil/T in VS_S1; fibroblast-macrophage chemotaxis correlation; four SC-subtype niche modules (Mac-PMP2+-JUNB+, Mast-NOVhi-VEGFA+, PRX+-Fibro-Neutrophil-T, Endo-VSMC)."},
  {"type": "feature", "id": "neoplastic_schwann_cell_marker_signature", "action": "create", "title": "Neoplastic-Potential Schwann Cell Marker Signature (SAMHD1/GFRA3/VGLL3)", "cl_id": null, "parent": null, "notes": "Elevated in non-PRX+ SC clusters relative to mature myelinating PRX+ state (NCMAP/MAG); from prior VS cohort; complements S100B+/VEGFA+ aggressive-growth association (Huo et al.)."},
  {"type": "assay", "id": "bd_rhapsody_scrnaseq", "action": "create", "title": "BD Rhapsody Single-Cell RNA-seq (Microwell Cartridge + AbSeq)", "cl_id": null, "parent": null, "notes": "Used for VS1-VS3; Calcein AM/Draq7 viability; oligo-dT mRNA capture with Targeted mRNA & AbSeq Amplification; Illumina NovaSeq PE150; Seurat v5.0 processing, mt>15% filter, 2000 HVGs, 25 PCs."}
]
```