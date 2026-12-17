## Dossier: Reconstruction of the Mouse Otocyst and Early Neuroblast Lineage at Single-Cell Resolution (Durruthy-Durruthy et al., 2014)

### 1. Study Design & Technical Foundation
This study applies high-throughput single-cell quantitative RT-PCR (qRT-PCR) on microfluidic arrays to the developing mouse otocyst (inner ear anlage) at embryonic day **E10.5**. A 96-gene panel (92 informative after removal of reference genes *Actb*, *Gapdh*, *Egfp* and the negative-control gene *Pax6*; 85 used for biclustering after excluding 3 reference genes and 8 genes detected in <5 cells) was measured across **382 individual cells** (384 sorted, 2 excluded by QC), yielding ~36,800 qRT-PCR measurements. Cells were FACS-isolated from *Pax2-Cre/+;Gt(ROSA)26Sor(mtdTomato,mEGFP)* reporter embryos, selecting mEGFP(+)/mTomato(−) otic cells from the otocyst and the adjacent delaminating neuroblast zone (mTomato-high/mEGFP-low non-otic cells excluded).

The gene panel was purpose-built along four axes: (i) literature-curated otic/neuroblast markers (E9.5–E11), (ii) microarray-derived otic-enriched candidates (*Ap1m2*, *Brip1*, *Fbxo2*, *Myo7a*, *Otol1*, *Trpm3*), (iii) full signaling-pathway representation (Fgf, Shh, Notch, canonical Wnt, Tgfβ — ligand/receptor/effector/antagonist), and (iv) QC/reference genes. A key stated limitation: **tissue dissociation destroys native spatial information**, which the authors address by computationally reconstructing a maturation vector and a 3D sphere model from expression covariance.

### 2. Computational Framework
- **Pearson correlation** on Log2Ex values (undetected transcripts floored to zero) → bipartite spectral graph partitioning into **biclusters A1/A2** (A1 = 110 neuroblasts, A2 = 272 otocyst cells).
- **PCA**: PC1+PC2 capture 35.12% of biological variability; PC1 alone (22.28%) orders neuroblasts along a temporal maturation axis.
- **Coexpression network topology** (Girvan–Newman communities) resolves sub-communities within biclusters (e.g., B2a pre-prosensory pool inside B2; C1/C2/C3 maturation sub-communities within B1/B3).
- **3D sphere projection** of 267 otocyst cells (B2, B4–B6), anchored by dorsal *Oc90* and medial *Gbx2*, recovers anatomical octants.

### 3. Cell Populations / Biclusters

**B1 — Early neuroblast (50 cells):** high *Neurog1* (93.3% positive), *Fgf3*, *Fgf8*, *Fgf10*, *Hes5*, *Notch1*, *Six1*, *Acvr2a*; low *Oc90*/*Lfng*. Represents delaminating, neurogenin-high otic neuroblasts at the ventro-anterior otocyst margin.

**B3 — Late/migrating neuroblast (65 cells):** high *Neurod1*, *Isl1*, *Eya2*, *Neurog2*, *Fzd10*, *Jag2*; *Neurod1* virtually mutually exclusive with *Oc90*. Contains a small *Isl1*+/*Neurod1*−, *Eya2*+/*Neurod1*− subpopulation; *Foxg1*/*Jag2* split hints at an early vestibular vs. spiral ganglion divergence (speculative).

**B2 — Ventro-medial otocyst / prosensory (93 cells):** high *Lfng* (~59% positive), *Sox2*, *Pax2*, *Gli1*, *Hes1*, *Hey2*, *Otx1*, *Otx2*, *Ptc2*, *Trpm3*, *Otol1*, *Fbxo2*, *Fzd8*, *Ntf3*; low *Oc90*, *Dlx5*. Contains the **B2a pre-prosensory subpopulation (22 cells)** — a distinct coexpression community enriched for prosensory Notch components (*Hey1*, *Hey2*, *Hes1*, *Hes5*, *Dll1*, *Jag1*, *Notch2*), Shh transduction (*Gli2*, *Gli3*, *Smo*), Fgf3/Fgf10 with cell-autonomous antagonists *Spry1*/*Spry2*, and *Neurog1* downregulated. Spatially maps ventro-anterior (59.1% ventro-latero-anterior). Interpreted as a pre-prosensory, not yet proneural-committed pool.

**B4 — Dorsal otocyst (70 cells):** high *Bmp4*, *Dlx5*, *Gata2*, *Oc90*, *Fgfr3*; absent ventral/neuroblast markers; *Gata2* mutually exclusive with *Neurod1*.

**B5 — Broad/miscellaneous otocyst (66 cells):** 40+ genes broadly expressed across a gradient (*Lmx1a*, *Sox10*, *Fgfr1/2/4*, *Eya1*, *Pax8*, *Prox1*, *Six4*, *Gata3*, *Gli2/3*, *Notch2*, *Jag1*, *Ptc1*, *Smo*, *Tbx2*, *Myo7a*, *Fzd2/3/5/6/9*, *Axin2*, *Dkk1*, *Chrd*, *Nog*, *Spry1/2*, *Bdnf*, *Foxg1*). Authors caution these are too broadly distributed for domain assignment.

**B6 — Wnt-active / endolymphatic duct-like (38 cells):** *Wnt2b*, *Wnt7a*, *Wnt7b*, *Emx2*, *Gbx2*, *Fst*, *Inhba*, plus dorsal *Oc90*/*Dlx5*; *Wnt2b* coexpressed with *Wnt7a* but not *Wnt7b*. Maps to the non-sensory endolymphatic duct out-pocketing (dorso-medio-posterior); *Emx2* was not previously detected in otocyst by in situ.

### 4. Neuroblast Maturation Timeline (B1+B3, 115 cells)
Network communities **C1 (pure early B1) → C2 (transitional) → C3 (pure late B3)** align with the 1D PC1 vector. *Neurog1* declines ~3-fold C1→C3 (93.3% → 65.9% → 50.0% positive); *Isl1* rises 20-fold C3 vs C1; *Neurod1* is high throughout. Early neuroblasts express *Ntf3*, *Bdnf* (lost late) and progressively downregulate prosensory *Lfng* (fastest), *Jag1*, *Sox2*. Two progressive "competence-shutoff" events emerge: (i) **Shh pathway** — *Shh* absent, but *Smo*, *Ptc2*, *Gli3* decline in late neuroblasts; (ii) **Wnt responsiveness** — no Wnt ligands expressed, *Frizzled* genes and *Axin2* decline, a permissive loss consistent with the *Shh*−/− phenotype. Notch components (*Dll1*, *Jag1*, *Notch2*, *Hes1*, *Hes5*, *Hey2*) fall; *Jag2*/*Hey1* rise slightly late. Fgf signaling shunts from ligand-high/antagonist-low to full shutoff (*Spry2* up, *Fgfr1* down). Tgfβ: *Noggin* collapses early→late, *Acvr2b* falls, *Bmpr2* rises. This defines a **neuroblast maturation trajectory** from delaminating *Neurog1*+ progenitors to migrating, *Neurod1*+/*Isl1*+ cochleo-vestibular ganglion neuroblasts.

### 5. 3D Otocyst Reconstruction & Spatial Signaling Maps
Octant analysis (267 cells) recovers three cardinal axes:
- **Dorsal identity:** *Oc90* (9.8-fold), *Dlx5* (3.9-fold), *Wnt2b* (36.8-fold) vs. ventral half.
- **Ventral identity:** *Lfng* nearly exclusive; *Sox2* ubiquitous but 3.3-fold ventral-higher; ventral cells co-express *Ntf3*/*Neurog1*/*Neurod1* (putative not-yet-transitioned cells).
- **Medial identity:** *Pax2* 4.1-fold medial-higher (p<0.0001); *Gbx2* medial-restricted, dorsal-leaning; *Lmx1a* broadest medial (3.9-fold).
- **Novel markers:** *Ap1m2* ubiquitous, medio-anterior-biased, downregulated during maturation; *Fbxo2* highest medio-anterior; *Otol1* ventro-medio-anterior.

Pathway spatial maps:
- **Notch:** *Notch2* receiver dorso-anterior; *Hes1/Hey1/Hey2* ventro-anterior; *Dll1/Jag1* ligands ventro-medio-anterior (neurogenic/prosensory progenitors).
- **Shh:** no otic ligand; *Ptc2/Gli3* ventral; *Gli1* dorso-medial; *Gli2* anterior.
- **Fgf:** *Fgf3/Fgf10* producers ventro-latero-anterior; *Spry1* medial; *Fgfr1* medio-anterior, *Fgfr2* dorso-medial, *Fgfr3* latero-anterior.
- **Tgfβ:** *Bmp4* dorso-latero-anterior; *Bmpr2/Acvr2b* medio-anterior; *Follistatin* dorso-medio-posterior; *Chordin* latero-posterior.
- **Wnt:** *Fzd1/6/7/10*+*Axin2* dorso-medio-anterior (Wnt-receiving, likely from hindbrain *Wnt1/Wnt3a*); *Fzd2/8/9* ventro-anterior; *Wnt2b*+*Wnt7a* dorso-medio-posterior (endolymphatic duct); *Wnt7b* dorso-medio-anterior.

### 6. Lineage / Niche Relationships
The reconstructed **Pax2+ otic lineage map**: otocyst epithelium → ventro-anterior delamination of *Neurog1*+ early neuroblasts (B1) → migrating *Neurod1*+/*Isl1*+ neuroblasts (B3) → cochleo-vestibular ganglion neurons (delamination E9.5–E11). The B2a pre-prosensory pool at the ventro-lateral otocyst is proposed as the progenitor state feeding prosensory domains → hair cells and supporting cells, integrating Notch lateral induction, Shh transduction, and intrinsic Fgf antagonism. B6 *Wnt2b*+/*Wnt7a*+ cells map to the non-sensory endolymphatic duct. These relationships establish the early inner-ear neurogenic and sensory lineages as a single-cell coexpression-based hierarchy.

### 7. Caveats & Methodological Notes for Reuse
- PC1 in neuroblasts mixes temporal progression with possible lineage divergence (vestibular vs. spiral ganglion).
- B5 bicluster genes are gradient-expressed, not spatially resolvable.
- Pearson clustering floors undetected transcripts to zero, inflating co-absence correlation.
- qRT-PCR dissociation precludes direct spatial confirmation — the 3D reconstruction is a computational projection, validated against prior in situ/anatomical landmarks.

```json entity-manifest
[
  {
    "type": "cell_identity",
    "id": "otocyst_cell",
    "action": "create",
    "title": "Mouse Otocyst Epithelial Cell (Pax2+ Inner Ear Anlage)",
    "cl_id": "CL:0000066",
    "parent": "epithelial_cell",
    "notes": "mEGFP(+) Pax2-lineage otic epithelium of E10.5 mouse otocyst (biclusters A2/B2-B6); core: Pax2, Sox2, Lfng, Otol1, Ap1m2, Fbxo2; 3D sphere-reconstruction maps dorsal/ventral/medial identity axes; downstream precursor of prosensory, dorsal-otic and endolymphatic lineages."
  },
  {
    "type": "cell_identity",
    "id": "otic_neuroblast_early",
    "action": "create",
    "title": "Early Delaminating Otic Neuroblast (Neurog1-High, B1)",
    "cl_id": "CL:0000151",
    "parent": "neuron",
    "notes": "B1 bicluster, 50 cells, 93.3% Neurog1+, high Fgf3/Fgf8/Fgf10/Hes5/Notch1/Six1/Acvr2a; delaminates from ventro-anterior otocyst; network community C1 (pure early); gives rise to maturing neuroblasts."
  },
  {
    "type": "cell_identity",
    "id": "otic_neuroblast_late",
    "action": "create",
    "title": "Late Migrating Otic Neuroblast (Neurod1+ Isl1+, B3)",
    "cl_id": "CL:0000151",
    "parent": "neuron",
    "notes": "B3 bicluster, 65 cells, high Neurod1/Isl1 (Isl1 20-fold vs C1)/Eya2/Neurog2/Fzd10/Jag2; Neurod1 mutually exclusive with Oc90; network community C3; loss of Shh (Smo/Ptc2/Gli3) and Wnt (Fzd/Axin2) competence; precursor of cochleo-vestibular ganglion neurons."
  },
  {
    "type": "cell_identity",
    "id": "otic_prosensory_precursor",
    "action": "create",
    "title": "Pre-Prosensory Otocyst Cell (Ventro-Anterior, Lfng+ Sox2+, B2a)",
    "cl_id": "CL:0000066",
    "parent": "otocyst_cell",
    "notes": "B2a subpopulation (22 cells) inside B2 ventro-medial otocyst; enriched for Notch (Hey1/Hey2/Hes1/Hes5/Dll1/Jag1/Notch2), Shh transducers (Gli2/Gli3/Smo), Fgf3/Fgf10 with Spry1/Spry2; Neurog1 downregulated; spatially ventro-anterior (59.1% ventro-latero-anterior); proposed precursor of hair cells and supporting cells."
  },
  {
    "type": "cell_identity",
    "id": "otic_ventromedial_prosensory_b2",
    "action": "create",
    "title": "Ventro-Medial Otocyst Prosensory Domain (Lfng+ Sox2+ Pax2+, B2)",
    "cl_id": "CL:0000066",
    "parent": "otocyst_cell",
    "notes": "B2 bicluster, 93 cells, ~59% Lfng+, high Sox2, Pax2, Gli1, Hes1, Hey2, Otx1/2, Ptc2, Trpm3, Otol1, Fbxo2, Fzd8, Ntf3; low Oc90/Dlx5; contains pre-prosensory B2a subpopulation; ventral-most in 3D sphere projection."
  },
  {
    "type": "cell_identity",
    "id": "otic_dorsal_b4",
    "action": "create",
    "title": "Dorsal Otocyst Cell (Bmp4+ Dlx5+ Gata2+ Oc90+, B4)",
    "cl_id": "CL:0000066",
    "parent": "otocyst_cell",
    "notes": "B4 bicluster, 70 cells, high Bmp4/Dlx5/Gata2/Oc90/Fgfr3; Gata2 mutually exclusive with Neurod1; Oc90+ cells largely Lfng-; dorsal identity axis (Oc90 9.8-fold, Dlx5 3.9-fold vs ventral)."
  },
  {
    "type": "cell_identity",
    "id": "otic_endolymphatic_duct_wnt",
    "action": "create",
    "title": "Wnt-Active Endolymphatic Duct-Like Otocyst Cell (Wnt2b+ Wnt7a+ Emx2+, B6)",
    "cl_id": "CL:0000066",
    "parent": "otocyst_cell",
    "notes": "B6 bicluster, 38 cells; Wnt2b/Wnt7a/Wnt7b/Emx2/Gbx2/Fst/Inhba plus dorsal Oc90/Dlx5; Wnt2b coexpressed with Wnt7a not Wnt7b; maps dorso-medio-posterior endolymphatic duct out-pocketing; Emx2 previously undetected in otocyst by in situ."
  },
  {
    "type": "feature",
    "id": "otic_microarray_candidate_panel",
    "action": "create",
    "title": "Microarray-Derived Otic-Enriched Candidate Panel (Ap1m2, Brip1, Fbxo2, Myo7a, Otol1, Trpm3)",
    "cl_id": null,
    "parent": null,
    "notes": "Six novel otic-enriched transcripts from whole-transcriptome E9.5 otocyst profiling, validated at single-cell resolution; Ap1m2 ubiquitous in otocyst (medio-anterior bias, declines with neuroblast maturation), Fbxo2 highest medio-anterior (prosensory B2), Otol1 ventro-medio-anterior."
  },
  {
    "type": "feature",
    "id": "otic_octant_spatial_signaling_map",
    "action": "create",
    "title": "Otocyst Octant Spatial Signaling Map (Notch/Shh/Fgf/Tgfβ/Wnt Domains)",
    "cl_id": null,
    "parent": null,
    "notes": "3D sphere-projected domain assignments (267 cells, axes anchored by dorsal Oc90 and medial Gbx2): Notch2 receiving dorso-anterior; Notch ligands ventro-medio-anterior; Ptc2/Gli3 ventral, Gli1 dorso-medial, Gli2 anterior; Fgf3/10 ventro-latero-anterior with Spry1 medial; Bmp4 dorso-latero-anterior, Follistatin dorso-medio-posterior, Chordin latero-posterior; Fzd1/6/7/10+Axin2 dorso-medio-anterior (hindbrain Wnt-receiving), Wnt2b/Wnt7a dorso-medio-posterior."
  },
  {
    "type": "feature",
    "id": "neuroblast_maturation_competence_shutoff",
    "action": "create",
    "title": "Neuroblast Maturation Program: Progression & Loss of Shh/Wnt/Fgf/Notch Competence",
    "cl_id": null,
    "parent": null,
    "notes": "Single-cell 1D maturation vector (PC1, 22.28% variance; communities C1→C2→C3) spanning early (Neurog1-high, Fgf8/10, Hes5, Bdnf/Ntf3) to late (Neurod1, Isl1 20-fold, Fzd10, Jag2) neuroblasts; progressive shutoff of Shh transduction (Smo/Ptc2/Gli3), Wnt responsiveness (Fzd/Axin2), Notch receptors/effectors, and Fgf signaling (Spry2 rise, Fgfr1 decline); Noggin collapse and Bmpr2 rise in Tgfβ; possible Foxg1/Jag2 vestibular vs spiral ganglion divergence (speculative)."
  },
  {
    "type": "context",
    "id": "mouse_e10_5_otocyst_development",
    "action": "create",
    "title": "E10.5 Mouse Otocyst & Delaminating Neuroblast Developmental Window (Pax2-Cre mEGFP Reporter)",
    "cl_id": null,
    "parent": null,
    "notes": "Embryonic E10.5 mouse inner ear; Pax2Cre/+;Gt(ROSA)26Sor(mtdTomato,mEGFP) FACS-isolated mEGFP(+)/mTomato(-) otic cells from otocyst plus adjacent neuroblast region; 382 cells x 96-gene panel; delamination E9.5-E11; comparison landmark for E12 vestibular vs spiral ganglion split."
  },
  {
    "type": "assay",
    "id": "scrna_high_throughput_qrtpcr",
    "action": "create",
    "title": "Single-Cell High-Throughput qRT-PCR (Microfluidic Array, 96-Gene Panel)",
    "cl_id": null,
    "parent": null,
    "notes": "Microfluidic single-cell multiplex qRT-PCR (96 genes x 382 individual cells, ~36,800 measurements); Log2Ex values; QC via Actb/Gapdh/Egfp reference genes and Pax6 non-otic negative control; undetected transcripts floored to zero for correlation analysis; advantage: high-plex quantitation per cell; caveat: dissociation destroys spatial information."
  },
  {
    "type": "assay",
    "id": "biclustering_bipartite_spectral",
    "action": "create",
    "title": "Biclustering via Bipartite Spectral Graph Partitioning (Cheng-Church / Dhillon) on Single-Cell Correlations",
    "cl_id": null,
    "parent": null,
    "notes": "Pairwise Pearson correlations of 92-gene Log2Ex values clustered by bipartite spectral graph partitioning with single-linkage hierarchy; derives biclusters A1/A2 and B1-B6; combined with Girvan-Newman coexpression network communities and PCA (PC1 maturation vector, 3D sphere projection) without spatial input."
  }
]
```