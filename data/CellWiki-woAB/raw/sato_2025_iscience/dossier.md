# CellWiki Dossier — Sato et al. 2025 (iScience): Transcriptomic Comparison of Avian Auditory and Vestibular Sensory Epithelia

## 1. Study & System

Sato et al. compare the two avian (chicken, *Gallus gallus*) inner-ear sensory epithelia that occupy opposite ends of regenerative competence: the **basilar papilla (BP)** — the auditory epithelium, homologous to the mammalian organ of Corti — and the **utricle (U)** — a vestibular end organ comprising a **striola** (containing both type I and type II hair cells) and an **extrastriola** (type II only). Both organs are reanalyzed from published **Smart-seq2 scRNA-seq** (96-well sorted single cells; STAR/RSEM quantification against *Gallus gallus* v6.0; Seurat SCTransform → PCA → t-SNE) and re-segmented into a common 512-cell working set for cross-organ comparison. Findings are validated by **hybridization chain reaction (HCR) in situ**, **immunostaining** (MYO7A, SOX2, VIM, F-actin, DAPI), and **aminoglycoside (sisomicin) hair-cell ablation** delivered via the lateral semicircular canal.

The central biological question is what makes an auditory hair cell an auditory hair cell, and what a regenerating hair cell looks like transcriptionally on the way back. The answer is a two-part taxonomy: a **pan-hair-cell core** (TMEM255B, B3GNTL), a **vestibular-restricted program** centered on kinocilium/microtubule biology (CALB2, SYN3, RASD2, CRABP1, NREP, VIM), and a striking result that **nascent hair cells from auditory regeneration and vestibular natural turnover converge on a single organ-independent, utricle type-II-like state**.

## 2. Hair Cell Subtype Taxonomy

### 2.1 Basilar papilla hair cells (auditory; clusters 5, BP.S1/BP.S2)

Mature BP hair cells (the avian equivalents of inner and outer hair cells, "tall" and "short") carry **348 genes enriched relative to utricle hair cells**. Top upregulated set: **TRIM2, CA2, ST3GAL1, MYO1H, NR2F2, NRGN, S100A1, GATA3, BMP4**. TRIM2, CA2, ST3GAL1 and MYO1H were HCR-validated as BP-selective; MYO1H is absent from the utricle except a low, specific signal in striolar type II cells.

The only enriched GO term in BP hair cells is **sialyltransferase activity**, pointing to glycan sialylation as a possible determinant of tectorial-membrane interaction — an auditory-specific mechanical coupling that the otolithic membrane does not require. Critically, mature BP hair cells show **no cilium/kinocilium GO enrichment** and are **HCR-negative for CALB2, SYN3, RASD2, CRABP1, NREP and VIM** — i.e., they have shed the vestibular hair-cell program entirely.

### 2.2 Utricle hair cells (vestibular; clusters 1 and 6)

CellTrails resolves three states: **U.S5 = extrastriolar type II**, **U.S7 = striolar type II**, **U.S8 = striolar type I**. Utricle hair cells carry **163 genes enriched relative to BP hair cells**, led by **CALB2, SYN3, RASD2, CRABP1, NREP, VIM** (all HCR-validated as utricle-exclusive), plus LSAMP, CIB3, KCNB2, TBX3. Their ten exclusive GO terms are uniformly about **microtubule/cilium/cell-projection assembly and organization** — the transcriptional signature of **kinocilium maintenance**, the defining structural difference between vestibular and auditory hair cells in birds.

- **Type I (striolar only in birds):** flask-shaped, calyx afferent synapse; **SOX2-negative** (the practical hallmark); markers **KCNQ5, SYT12**, with striolar markers **TMC2, OCM**.
- **Type II (extrastriolar and striolar):** cylindrical, bouton afferents; **SOX2-positive**. **CABP1** and **RASD2** mark extrastriolar type II; **MYO1H** marks striolar type II.
- Gradient notes: CALB2 and SYN3 are higher in extrastriolar than striolar; CRABP1 slightly higher extrastriolar; NREP is equal by scRNA-seq but HCR shows an extrastriolar bias (an explicitly flagged discordance); VIM is expressed in all utricle hair cells.

## 3. Supporting Cells

BP supporting cells (BP.S3/BP.S4 → clusters 2, 4, 7) carry **186 genes enriched relative to utricle supporting cells**, versus only 55 in the reverse direction — BP supporting cells are transcriptionally more homogeneous and internally less variable. Utricle supporting cells resolve into **U.S1 (general)**, **U.S2 (striolar)** and **U.S3 (differentiating)**, all falling in cluster 3. Both organs' supporting cells share a **common HC/SC progenitor lineage**, and avian supporting cells are the regenerative reservoir, re-entering the cell cycle or transdifferentiating.

## 4. Nascent Hair Cells — The Convergent Intermediate

This is the paper's most generalizable claim.

- **Regenerated BP hair cells (BP.96hPST, cluster 7)** are first detectable ~96 h after sisomicin, when ABR is still absent (hearing recovers over ~5 weeks). Cluster 7 **co-clusters with striolar type II utricle hair cells** and sits closest to extrastriolar type II in the dendrogram — i.e., nascent auditory hair cells look like **utricle type II**, not like mature BP hair cells.
- Re-expressed utricle-type-II genes (HCR-validated at 7 d PST): **NREP, CALB2, SYN3, CRABP1**; 35 genes overlap the utricle HC-enriched set. Transiently expressed regeneration factors: **EYA1** (Six1/Sox2→Atoh1 co-activator), **CREB5, BCL11A, HMGB2**. Only 26 genes are shared with mature BP hair cells, and a subset of nascent cells still clusters with BP supporting cells — early progenitors retain SC transcriptional features.
- **Nascent utricle turnover hair cells (U.S6)** mostly land in the *same* cluster 5 as BP.96hPST, together with a minority of mature striolar type II cells. Between BP.96hPST and nascent utricle cells within cluster 5 there are few DE genes — **VIM** (utricle-type) versus **NR2F2, GATA3, S100A1** (BP-type).

**Conclusion:** auditory regeneration and vestibular homeostatic turnover pass through a shared, organ-independent, **type-II-utricle-like primitive/plastic state**. This reframes the avian "regeneration program" as a re-accessing of a conserved vestibular-ground-state hair-cell transcriptome rather than a BP-specific repair script.

## 5. Utricle Regeneration 3 Weeks After Sisomicin — a Systematic Block to Type I

At 2 d PST, CALB2+ hair cells are lost throughout the utricle; by 3 weeks, TMEM255B+ and CALB2+ hair cells reappear. Extrastriolar regenerates are CABP1+ (type II, matching normal distribution). Striolar regenerates, however:

- **Positive:** TMC2, OCM — location-specific striolar identity *is* correctly acquired.
- **Absent:** **KCNQ5** and **SYT12** — type I differentiation fails.
- **SOX2-positive in all striolar hair cells** (n = 4, p < 0.0001 for the absence of any SOX2-negative/type I cell).
- **MYO1H domain enlarged**, consistent with a striolar-type-II shift.

So position-dependent identity is restored but cell-type diversification is not — regenerated vestibular hair cells are type II, matching BrdU/³H-thymidine turnover data. Pigeon and long-term (20–60 d) work suggests type II→type I conversion is possible only later, and vestibular dysfunction persists 3–4 weeks, consistent with this transcriptional gap. The authors flag the type II→type I hypothesis as unverified over the long term.

## 6. Marker Reference Table

| Cell type | Positive / high | Negative / low |
|---|---|---|
| BP hair cells | TMEM255B, TRIM2, CA2, ST3GAL1, MYO1H, NR2F2, GATA3, S100A1, BMP4 | CALB2, SYN3, RASD2, CRABP1, VIM; kinocilium |
| Utricle type I (striolar) | KCNQ5, SYT12, TMC2, OCM | SOX2, MYO1H (lo) |
| Utricle type II (extrastriolar) | CABP1, RASD2, CALB2 (hi), SYN3 (hi), SOX2, TMEM255B | KCNQ5, SYT12 |
| Utricle type II (striolar) | TMEM255B, MYO1H, TMC2, OCM, CABP1 | KCNQ5, SYT12 |
| Nascent / regenerated HC | TMEM255B, NREP, CALB2, SYN3, CRABP1, EYA1, CREB5, BCL11A, HMGB2 | type I markers (KCNQ5, SYT12) |
| BP supporting cells | SOX2, VIM (186 enriched genes) | — |
| Utricle supporting cells | SOX2 (U.S3 = differentiating) | — |

## 7. Caveats and Gaps

Limited avian genetic tools preclude functional perturbation of the candidate markers; no scRNA-seq exists for the cristae, saccule or lagena, so the "vestibular ground state" claim currently rests on the utricle alone; the supporting-cell comparison is shallow (small cell numbers, few discriminating genes); and the type II→type I conversion trajectory remains a long-term hypothesis rather than a demonstrated lineage.

## 8. KB Mapping Notes

Existing catalog entries provide a useful anchor but none covers avian sensory epithelia. `otic_prosensory_precursor`, `otic_ventromedial_prosensory_b2`, `otic_dorsal_b4`, `otic_endolymphatic_duct_wnt`, `otic_neuroblast_early/late` and `otocyst_cell` are all **E10.5 mouse otocyst developmental** states under `context: mouse_e10_5_otocyst_development` — a different species, organ-level stage and lineage junction (prosensory → hair cell) from the mature/regenerating chicken organ types here, so new sibling identities are warranted while reusing the `otocyst_cell`/`epithelial_cell` lineage through a new avian sensory-epithelium parent. `neuron`, `epithelial_cell` and `schwann_cell` are unaffected. No existing assay matches Smart-seq2 plate-based full-length scRNA-seq (catalog holds 10x 3′/5′, snRNA, spatial, CITE-seq, Multiome), and HCR is absent — both need creation. `cell_cycle_program` and `dissociation_stress_signature` are relevant general features but this study adds no new evidence to them directly; a dedicated regeneration-intermediate feature is the substantive addition. The convergent nascent-hair-cell state is the single highest-value concept from this paper and should be created as a feature with the nascent hair-cell identity as its substrate.

```json entity-manifest
[
  {
    "type": "context",
    "id": "avian_auditory_vestibular_sensory_epithelia_sato2025",
    "action": "create",
    "title": "Avian (Chicken) Basilar Papilla & Utricle Sensory Epithelia Atlas (Sato 2025; Smart-seq2, sisomicin ablation, HCR validation)",
    "cl_id": null,
    "parent": null,
    "notes": "Chicken inner ear: basilar papilla (auditory) vs utricle (vestibular, striola + extrastriola). 512-cell merged Smart-seq2 working set (Seurat SCTransform/PCA/t-SNE, Gallus gallus v6.0); HCR in situ, immunostaining (MYO7A/SOX2/VIM/F-actin), sisomicin aminoglycoside ablation via lateral semicircular canal; 96 h and 3 wk post-ablation arms. No cristae/saccule/lagena scRNA-seq."
  },
  {
    "type": "assay",
    "id": "smart_seq2_full_length_scrnaseq",
    "action": "create",
    "title": "Smart-seq2 Full-Length Plate-Based scRNA-seq (96-Well Sorted Single Cells)",
    "cl_id": null,
    "parent": null,
    "notes": "Fluorescence-activated 96-well sorted single cells, full-length cDNA, STAR/RSEM quantification. Distinct from catalog 10x 3'/5' droplet assays; higher depth per cell, limited cell throughput — the reason cross-organ comparison required a 512-cell subset."
  },
  {
    "type": "assay",
    "id": "hcr_in_situ_hybridization",
    "action": "create",
    "title": "Hybridization Chain Reaction (HCR) In Situ RNA Detection",
    "cl_id": null,
    "parent": null,
    "notes": "Multiplexed enzyme-free in situ RNA imaging used here to spatially validate scRNA-seq markers (TRIM2/CA2/ST3GAL1/MYO1H in basilar papilla; CALB2/SYN3/RASD2/CRABP1/NREP/VIM in utricle) and to count SOX2-positive striolar hair cells (n=4, p<0.0001). Notably resolved a scRNA-seq vs HCR discordance for NREP (equal by scRNA, extrastriolar-biased by HCR)."
  },
  {
    "type": "cell_identity",
    "id": "avian_sensory_hair_cell",
    "action": "create",
    "title": "Avian Inner-Ear Sensory Hair Cell (Pan-HC: TMEM255B+ B3GNTL+ MYO7A+)",
    "cl_id": "CL:0000424",
    "parent": "epithelial_cell",
    "notes": "Parent for chicken basilar-papilla and utricle hair-cell states. Pan-HC markers TMEM255B (strong across all avian subtypes) and B3GNTL; MYO7A by immunostaining. Lineage: arises from supporting cells (common HC/SC progenitor) in BP and utricle; supporting cells are the avian regenerative reservoir."
  },
  {
    "type": "cell_identity",
    "id": "bp_hair_cell_mature",
    "action": "create",
    "title": "Mature Basilar Papilla Hair Cell (Auditory; TRIM2+ CA2+ ST3GAL1+ MYO1H+ NR2F2+)",
    "cl_id": "CL:0000424",
    "parent": "avian_sensory_hair_cell",
    "notes": "BP.S1/BP.S2, cluster 5. 348 genes enriched vs utricle HC. Top: TRIM2, CA2, ST3GAL1, MYO1H, NR2F2, NRGN, S100A1, GATA3, BMP4. Sole enriched GO = sialyltransferase activity (glycan sialylation, putative tectorial-membrane interaction). No cilium/kinocilium GO enrichment; HCR-negative for CALB2, SYN3, RASD2, CRABP1, NREP, VIM. Tall/short equivalents of mammalian IHC/OHC."
  },
  {
    "type": "cell_identity",
    "id": "utricle_hair_cell_type1_striolar",
    "action": "create",
    "title": "Utricle Type I Hair Cell (Striolar, SOX2-Negative; KCNQ5+ SYT12+ TMC2+ OCM+)",
    "cl_id": "CL:0000424",
    "parent": "avian_sensory_hair_cell",
    "notes": "U.S8, clusters 1/6. Flask-shaped, calyx-type afferent synapse. Hallmark SOX2-negative. Markers KCNQ5, SYT12 (type I), TMC2, OCM (striolar). In birds type I is restricted to the striola. Absent from regenerating utricle at 3 wk PST (all striolar HC SOX2-positive, p<0.0001), the central regeneration deficit of this study."
  },
  {
    "type": "cell_identity",
    "id": "utricle_hair_cell_type2_extrastriolar",
    "action": "create",
    "title": "Utricle Type II Hair Cell, Extrastriolar (CABP1+ RASD2+ CALB2hi SYN3hi SOX2+)",
    "cl_id": "CL:0000424",
    "parent": "avian_sensory_hair_cell",
    "notes": "U.S5. Cylindrical, bouton afferents. Markers CABP1, RASD2 (extrastriolar-specific), CALB2/SYN3 high, SOX2, TMEM255B; VIM across all utricle HC. Negative for KCNQ5/SYT12. Correctly regenerated in the extrastriola at 3 wk PST (CABP1+ type II profile)."
  },
  {
    "type": "cell_identity",
    "id": "utricle_hair_cell_type2_striolar",
    "action": "create",
    "title": "Utricle Type II Hair Cell, Striolar (MYO1H+ TMC2+ OCM+ CABP1+ SOX2+)",
    "cl_id": "CL:0000424",
    "parent": "avian_sensory_hair_cell",
    "notes": "U.S7. MYO1H marks striolar type II (low-level specific in utricle, absent elsewhere). Location-specific markers TMC2, OCM retained; negative for KCNQ5/SYT12. MYO1H expression domain is enlarged after damage — the regenerated striola shifts toward this state."
  },
  {
    "type": "cell_identity",
    "id": "nascent_regenerated_hair_cell_type2_like",
    "action": "create",
    "title": "Nascent / Regenerated Hair Cell (Type-II-Utricle-Like Plastic State; NREP+ CALB2+ SYN3+ CRABP1+ EYA1+)",
    "cl_id": "CL:0000424",
    "parent": "avian_sensory_hair_cell",
    "notes": "BP.96hPST (cluster 7) and utricle U.S6 differentiating HC collapse into a single shared cluster (cluster 5). Re-express utricle-type-II genes NREP, CALB2, SYN3, CRABP1 (HCR-validated, 7 d PST); transiently EYA1, CREB5, BCL11A, HMGB2. Only 26 genes shared with mature BP HC; subset still clusters with BP supporting cells (retained SC features). Closest to extrastriolar type II in hierarchical clustering; near-identical between organs (DE only VIM vs NR2F2/GATA3/S100A1)."
  },
  {
    "type": "cell_identity",
    "id": "basilar_papilla_supporting_cell",
    "action": "create",
    "title": "Basilar Papilla Supporting Cell (SOX2+ VIM+; 186 Genes Enriched vs Utricle SC)",
    "cl_id": "CL:0002169",
    "parent": "epithelial_cell",
    "notes": "BP.S3/BP.S4, clusters 2, 4, 7. 186 genes enriched vs utricle SC (vs only 55 in reverse) — transcriptionally more homogeneous, less internal variation than utricle SC. Regenerative source for BP hair cells (cell-cycle re-entry or transdifferentiation). Comparison depth is a stated limitation of the study."
  },
  {
    "type": "cell_identity",
    "id": "utricle_supporting_cell",
    "action": "create",
    "title": "Utricle Supporting Cell (U.S1 General, U.S2 Striolar, U.S3 Differentiating; SOX2+)",
    "cl_id": "CL:0002169",
    "parent": "epithelial_cell",
    "notes": "All in cluster 3; three CellTrails states, including a differentiating SC state (U.S3) that transiently shares features with nascent hair cells. Only 55 genes enriched vs BP SC. Striolar vs general SC heterogeneity exceeds that seen in the basilar papilla."
  },
  {
    "type": "feature",
    "id": "pan_hair_cell_core_tmem255b",
    "action": "create",
    "title": "Pan-Hair-Cell Core Module (TMEM255B, B3GNTL) Across Avian Auditory & Vestibular Epithelia",
    "cl_id": null,
    "parent": null,
    "notes": "TMEM255B is the strongest pan-HC marker, expressed in every avian hair-cell subtype (BP, utricle type I/II, nascent/regenerated); B3GNTL likewise pan-HC. TMEM255B+ immunostaining used to score hair-cell disappearance at 2 d and reappearance at 3 wk post-sisomicin. Candidate universal hair-cell identity module for cross-species anchoring."
  },
  {
    "type": "feature",
    "id": "vestibular_kinocilium_hair_cell_program",
    "action": "create",
    "title": "Vestibular Hair-Cell Program: Kinocilium Maintenance Module (CALB2, SYN3, RASD2, CRABP1, NREP, VIM)",
    "cl_id": null,
    "parent": null,
    "notes": "163 utricle-HC-enriched genes; 10 exclusive GO terms all microtubule/cilium/cell-projection assembly and organization = kinocilium maintenance. HCR-validated utricle-exclusive (absent in mature BP HC); also re-expressed by regenerating BP hair cells. Gradients: CALB2/SYN3 higher extrastriolar; CRABP1 slightly extrastriolar; NREP equal by scRNA but extrastriolar-biased by HCR (flagged discordance)."
  },
  {
    "type": "feature",
    "id": "auditory_sialyltransferase_hair_cell_signature",
    "action": "create",
    "title": "Auditory Hair-Cell Sialylation Signature (Sole BP-Enriched GO: Sialyltransferase Activity; TRIM2/CA2/ST3GAL1/MYO1H)",
    "cl_id": null,
    "parent": null,
    "notes": "The only enriched GO term in mature basilar papilla hair cells is sialyltransferase activity (ST3GAL1), interpreted as sialylation of glycans mediating tectorial-membrane interaction — an auditory-specific mechanical requirement absent from the otolithic utricle. Accompanied by TRIM2, CA2, MYO1H, NR2F2, GATA3, S100A1, BMP4 and absence of any cilium/kinocilium program."
  },
  {
    "type": "feature",
    "id": "regenerative_nascent_hair_cell_convergence",
    "action": "create",
    "title": "Nascent Hair-Cell Convergence: Auditory Regeneration & Vestibular Turnover Share a Type-II-Ultricle-Like State",
    "cl_id": null,
    "parent": null,
    "notes": "96 h post-sisomicin regenerating BP hair cells (cluster 7) co-cluster with utricle U.S6 differentiating HC and with a minority of mature striolar type II cells; hierarchical placement closest to extrastriolar type II. Few DE genes within the shared cluster (VIM vs NR2F2/GATA3/S100A1). Implies regeneration re-accesses a conserved primitive/plastic vestibular ground state rather than a BP-specific repair program; also explains why regenerated hair cells are type II and fail to become type I (no KCNQ5/SYT12; all striolar HC SOX2+, n=4 p<0.0001; MYO1H domain enlarged)."
  }
]
```