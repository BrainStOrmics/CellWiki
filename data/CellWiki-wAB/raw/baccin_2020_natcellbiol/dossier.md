# Baccin 2020 — Bone Marrow Niche Organization: Combined scRNA-seq + LCM-seq Dossier

## 1. Study Overview & Design

Baccin et al. (2020, *Nature Cell Biology*) built a combined **single-cell RNA-seq + laser-capture microdissection RNA-seq (LCM-seq)** map of the mouse femur bone marrow (BM) to resolve mesenchyme-defined niche architecture. Model: 8–12-week C57BL/6J females; **7,497 cells**, median **1,999 genes/cell**, **32 clusters** (frequency non-quantitative due to differential dissociation/crush). Spatial assignment used **CIBERSORT deconvolution of LCM-seq** profiled niches + immunofluorescence validation.

**Principal caveats:** osteoclasts, neurons, and mature megakaryocytes were missed (size); myofibroblasts/Schwann cells appeared **only** in crushed-bone samples; ubiquitous **Alpl** at endosteum prevented CAR-score normalization there; fibroblast abundance is inflated in crushed bone.

## 2. Mesenchymal/Stromal Taxonomy (the core of the paper)

| Population | Key markers | Niche | Notes |
|---|---|---|---|
| **Adipo-CAR** | Cxcl12+ Alpl−, Lepr-hi; VCAM1+ CD200^mid CD61^lo | Sinusoidal (ensheaths Emcn+ sinusoids) | Main Cxcl12 protein producer; peri-sinusoidal; transcriptome similar to LepR-Cre cells |
| **Osteo-CAR** | Cxcl12+ **Alpl+**, Sp7-hi, Lepr-lo; CD200-hi CD61-hi | Arteriolar + Non-vascular | Reticular morphology; covers Sca1+ arterioles |
| **Ng2+ MSCs** | Cspg4 (Ng2), Nes; Alpl+ Cxcl12-neg/lo | No single niche | **Apex of mesenchymal pseudotime hierarchy** → osteoblasts, CAR cells, chondrocytes, fibroblasts; distinct from Nes+ endothelium and SMC |
| **Osteoblasts** | Bglap/Osteocalcin, Col1a1-hi, Pdpn− | Endosteal only | |
| **Chondrocytes** | Acan, Sox9 | Endosteal only | |
| **Endosteal fibroblast** | Pdpn+ Pdgfra+ Col1a1^low | Endosteal (deep to osteoblasts) | Excluded from arteriolar niche; main source of osteoblast-sensed signals (Bmp, PTHrP, FGF) |
| **Arteriolar fibroblast** | Pdpn+ Pdgfra+ | Arteriolar (envelops arterioles) | Tunica externa collagen source |
| Third fibroblast subset | — | Unassigned | |
| **Smooth muscle** | Tagln (SM22), Acta2; Pdpn− | Arteriolar tunica media (inside fibroblasts, outside EC) | |
| Myofibroblast / Schwann | (crushed only) | — | Artefact-restricted detection |

## 3. Endothelial & Hematopoietic Context

- **Arterial EC:** Sca-1 (Ly6a)+, Cdh5, Pecam1; Pdpn− CD31+ Sca1+; **Alpl+ Cxcl12-low** (Cxcl12/Kitl orders of magnitude below CAR).
- **Sinusoidal EC:** Emcn+, wide BM distribution incl. (sub)endosteal.
- **Hematopoietic/immune:** dendritic, neutrophil, monocyte, T, NK, B (small/large pre-B), erythroid (CD45-low CD71+), eosinophil/basophil progenitors, HSPC continuum (HSCs at LMPP/megakaryocyte-progenitor interface). **Broadly distributed — no niche enrichment.** Immune↔non-hematopoietic signaling largely disconnected; HSPCs sense mesenchymal signals that shift toward immune niche with commitment.

## 4. Spatial Niches (LCM-seq + IF)

- **Endosteal/sub-endosteal** — osteoblasts, chondrocytes, endosteal fibroblasts.
- **Arteriolar** — arterial EC, SMC, arteriolar fibroblasts, Osteo-CAR; high Cxcl12/Kitl output.
- **Sinusoidal** — sinusoidal EC, Adipo-CAR; principal Cxcl12/Kitl reservoir.
- **Non-vascular** — Osteo-CAR only; significantly lower net cytokine/GF output (p<0.001).

## 5. Niche Cytokine Economy

- CAR cells express the **highest diversity of cytokines/GFs** and highest cytokine-mRNA fraction — *"professional cytokine-producing cells"* — sources of **Cxcl12, Kitl (Scf), Il7, Csf1 (m-CSF)**.
- Distinct per-niche cytokine/chemokine/GF patterns; cytokine pool enriched in arteriolar + sinusoidal vs non-vascular (limma/voom, Wilcoxon).
- Osteoblast-sensed signals (BMP, PTHrP, FGF) originate largely from **endosteal fibroblasts**, not CAR cells.

## 6. RNA-Magnet (novel method)

Curated **adhesion receptor–ligand + ligand–receptor** pairs; predicts cell-cell attraction and destination niche from scRNA-seq. Anchors: osteoblasts (endosteal), sinusoidal EC (sinusoidal), arterial EC + SMC (arteriolar). Recapitulates Adipo-CAR→sinusoidal, Osteo-CAR→arteriolar; SMC attraction to arterial EC; fibroblast attraction to SMC (reconstructs tunica layering); correlates with LCM-seq niche enrichment. Signaling enrichment identifies **CAR cells as major ligand source to myeloid/lymphoid progenitors**.

```json entity-manifest
[
  {"type":"context","id":"baccin2020_bone_marrow_niche_sc_lcm","action":"create","title":"Mouse Femur Bone Marrow Niche — Combined 10x scRNA-seq + LCM-seq + Spatial Deconvolution (Baccin 2020)","cl_id":null,"parent":null,"notes":"7,497 cells, 32 clusters, 8-12 wk C57BL/6J females; CIBERSORT deconvolution of LCM-seq niches; RNA-Magnet niche prediction; caveats: osteoclast/neuron/mature-megakaryocyte loss, crushed-only myofibroblast/Schwann, Alpl-universal endosteum."},
  {"type":"cell_identity","id":"ng2_msc_bone_marrow_pseudotime_apex","action":"create","title":"Ng2+ Bone Marrow Mesenchymal Stem Cell (Ng2/Cspg4+ Nes+ Alpl+ Cxcl12-low; CD200-hi CD61-hi; apex of mesenchymal pseudotime hierarchy)","cl_id":"CL:0002540","parent":"fibroblast","notes":"No single niche assignment; RNA-velocity apex feeding osteoblasts, CAR cells, chondrocytes, fibroblasts; distinct from Nes+ endothelium and smooth muscle."},
  {"type":"cell_identity","id":"adipo_car_cell_perisinusoidal_cxcl12","action":"create","title":"Adipo-CAR Cell — Peri-Sinusoidal Cxcl12+ Alpl− Leptin-Receptor-hi Bone Marrow Stromal Cell (VCAM1+ CD200-mid CD61-lo)","cl_id":"CL:0002506","parent":"ng2_msc_bone_marrow_pseudotime_apex","notes":"Main Cxcl12 protein producer; ensheaths Emcn+ sinusoids; transcriptome similar to LepR-Cre cells; professional cytokine-producing cell (Cxcl12, Kitl, Il7, Csf1)."},
  {"type":"cell_identity","id":"osteo_car_cell_arteriolar_cxcl12_alpl","action":"create","title":"Osteo-CAR Cell — Cxcl12+ Alpl+ Sp7-high LepR-low Bone Marrow Stromal Cell (CD200-hi CD61-hi; arteriolar and non-vascular)","cl_id":"CL:0002506","parent":"ng2_msc_bone_marrow_pseudotime_apex","notes":"Reticular morphology; adjacent to/covering Sca1+ arterioles; highest Sp7 (osterix); Alpl+ distinguishes from Adipo-CAR."},
  {"type":"cell_identity","id":"endosteal_fibroblast_pdpn_pdgfra_col1a1_low","action":"create","title":"Endosteal Fibroblast (Pdpn+ Pdgfra+ Col1a1-low; bone-facing side of endosteal lining, deep to osteoblasts)","cl_id":"CL:0000057","parent":"fibroblast","notes":"Excluded from arteriolar niche; main source of osteoblast-sensed signals (Bmp, PTHrP, FGF)."},
  {"type":"cell_identity","id":"arteriolar_fibroblast_pdpn_pdgfra_tunica_externa","action":"create","title":"Arteriolar Fibroblast (Pdpn+ Pdgfra+; envelops Sca1+/CD31+ arterioles; tunica externa collagen source)","cl_id":"CL:0000057","parent":"fibroblast","notes":"Likely overlaps peri-arteriolar Pdpn+ stromal cells; distinct from endosteal fibroblast by niche assignment."},
  {"type":"cell_identity","id":"bm_endothelial_arteriolar_sca1_ly6a","action":"create","title":"Bone Marrow Arterial Endothelial Cell (Sca-1/Ly6a+ Cdh5+ Pecam1+ Pdpn− CD31+; Alpl+ Cxcl12-low)","cl_id":"CL:0000115","parent":"endothelial_cell","notes":"Cxcl12/Kitl expressed but orders of magnitude lower than CAR; arteriolar niche component alongside smooth muscle, arteriolar fibroblasts, Osteo-CAR."},
  {"type":"cell_identity","id":"bm_endothelial_sinusoidal_emcn","action":"create","title":"Bone Marrow Sinusoidal Endothelial Cell (Emcn+; widespread incl. sub-endosteal; sinusoidal niche anchor)","cl_id":"CL:0000115","parent":"endothelial_cell","notes":"Sinusoidal niche anchor; paired with Adipo-CAR as the principal Cxcl12/Kitl reservoir; used as RNA-Magnet anchor for sinusoidal attraction."},
  {"type":"feature","id":"bone_marrow_niche_four_compartment_spatial_map","action":"create","title":"Bone Marrow Four-Niche Spatial Map — Endosteal, Arteriolar, Sinusoidal, Non-Vascular (LCM-seq + IF)","cl_id":null,"parent":null,"notes":"Endosteal: osteoblasts/chondrocytes/endosteal fibroblasts; Arteriolar: arterial EC/SMC/arteriolar fibroblasts/Osteo-CAR; Sinusoidal: sinusoidal EC/Adipo-CAR; Non-vascular: Osteo-CAR only with significantly lower net cytokine output (p<0.001)."},
  {"type":"feature","id":"car_cells_professional_cytokine_producers","action":"create","title":"CAR Cells as 'Professional Cytokine-Producing Cells' — Highest Cytokine Diversity and Highest Fraction of Cytokine mRNA","cl_id":null,"parent":null,"notes":"Sources of Cxcl12, Kitl (Scf), Il7, Csf1; each niche shows distinct cytokine/chemokine/GF production pattern."},
  {"type":"feature","id":"vascular_vs_nonvascular_niche_cytokine_output","action":"create","title":"Vascular vs Non-Vascular Niche Cytokine Output Asymmetry (arteriolar + sinusoidal > non-vascular, p<0.001; limma/voom + Wilcoxon)","cl_id":null,"parent":null,"notes":"Summed Cxcl12/Kitl pool enriched in arteriolar and sinusoidal niches relative to non-vascular Osteo-CAR-only niche."},
  {"type":"feature","id":"hspc_continuum_broadly_distributed_no_niche_enrichment","action":"create","title":"HSPC Continuum Broadly Distributed Across Niches (no niche enrichment; HSCs at LMPP/megakaryocyte-progenitor interface)","cl_id":null,"parent":null,"notes":"Lin− Kit+ continuum; immune vs non-hematopoietic signaling networks largely disconnected; HSPCs receive mesenchymal signals that shift toward immune niche with commitment."},
  {"type":"feature","id":"osteoblast_sensed_signals_from_endosteal_fibroblasts","action":"create","title":"Osteoblast-Sensed Signal Sources — Bmp/PTHrP/FGF Largely Derived from Endosteal Fibroblasts","cl_id":null,"parent":null,"notes":"Signaling enrichment analysis; reframes osteoblast-to-mesenchyme communication."},
  {"type":"assay","id":"lcm_seq_laser_capture_microdissection_rnaseq","action":"create","title":"Laser-Capture Microdissection RNA-seq (LCM-seq) of Physically-Dissected Bone Marrow Niches","cl_id":null,"parent":null,"notes":"Niche-specific transcriptomes (endosteal, arteriolar, sinusoidal, non-vascular); CIBERSORT-deconvolved against scRNA-seq for spatial cell-type estimates."},
  {"type":"assay","id":"rna_magnet_niche_attraction_prediction","action":"create","title":"RNA-Magnet — Curated Adhesion Receptor–Ligand + Ligand–Receptor Pair Scoring for Cell Attraction / Niche Destination Prediction","cl_id":null,"parent":null,"notes":"Predicts Adipo-CAR→sinusoidal, Osteo-CAR→arteriolar; SMC→arterial EC; fibroblast→SMC tunica layering; correlates with LCM-seq niche enrichment; signaling enrichment identifies CAR cells as major ligand source to myeloid/lymphoid progenitors."},
  {"type":"assay","id":"cibersort_deconvolution_of_lcmseq_niches","action":"create","title":"CIBERSORT Deconvolution of LCM-seq Niche Profiles Using the scRNA-seq Reference","cl_id":null,"parent":null,"notes":"Spatial mapping method for assigning scRNA-defined populations to anatomically dissected niches; complemented by immunofluorescence."}
]
```