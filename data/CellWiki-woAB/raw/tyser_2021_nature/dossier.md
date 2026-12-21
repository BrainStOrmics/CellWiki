# Tyser et al. 2021 — CS7 Human Gastrula Single-Cell Atlas (Dossier)

## 1. Specimen, Staging, and Study Design
Tyser et al. profile **one intact, karyotypically normal male human embryo** at **Carnegie Stage 7** (16–19 days post-fertilization; GA 4 weeks + 5 days ≈ 2–3 post-conception weeks). Distribution: **1,195 QC-passed cells** — 665 caudal disk, 340 rostral disk, 190 yolk sac. **Smart-seq2** full-length plate-based scRNA-seq (median ~4,000 genes/cell) was chosen deliberately to allow **isoform-level quantification and indel detection**, which droplet platforms cannot resolve.

**Genomic integrity controls:** all cells Y-chromosome-gene-positive with XIST essentially undetectable, excluding maternal contamination; indel count/length spectra fall within the range of other human fetal datasets; all cell-cycle phases represented.

**Design feature of note:** the embryonic disk and amnion were micro-dissected into **three anatomical regions (yolk sac / rostral / caudal)** and the region was retained as *per-cell metadata* — making this a rare **spatially-indexed, in utero gastrula atlas**. This regional label is the embryo's surrogate for the anterior–posterior axis, and it underlies every spatial claim in the paper (DE1 vs DE2, ectoderm subclusters, PGC nesting in PS).

**n = 1 caveat:** the authors explicitly caution that generalizations about human gastrulation are constrained by a single embryo; the disc-shaped human geometry differs from the mouse egg cylinder, so divergence must be separated from morphology effects via stage-matched NHP/rabbit/chick comparison.

## 2. Cell Populations (11 Clusters)
Epiblast · Ectoderm (Amniotic + Embryonic/Non-neural) · Primitive Streak · Nascent Mesoderm · Emergent Mesoderm · Advanced Mesoderm · Extraembryonic Mesoderm · Axial Mesoderm · Endoderm (4 subclusters) · Hemato-Endothelial Progenitors (4 subclusters) · Erythroblasts.

Populations were annotated by **anatomical origin + marker genes**, cross-validated against **mouse E7.25** and **cynomolgus macaque ~16 dpf** reference datasets. Critically, the authors state that **Nascent / Emergent / Advanced Mesoderm do not represent specified subtypes** — paraxial and lateral-plate markers overlap across them; they are interpreted as **transitional states along a continuum**, not discrete fates. This is an important anti-overinterpretation stance for anyone reusing these labels.

## 3. Epiblast = In Vivo Primed Pluripotency
CS7 epiblast aligns with **primed hESC** (partial overlap) rather than naïve hESC; naïve hESC are closest to pre-implantation E6/E7 human embryo data. Primed-vs-naïve logFC correlation across the comparison is r ≈ 0.63 (p = 3e-107). Comparison to human **gastruloid** sections (two replicates) yields significant but partial correlations.

**Velocity/diffusion topology:** two streams leave the epiblast — **mesoderm vs endoderm separated on DC2**; **DC1 tracks differentiation "age"**, with extraembryonic mesoderm furthest and axial mesoderm closest to epiblast (i.e., axial mesoderm emerges later). This DC1/DC2 decomposition is a reusable trajectory archetype: *one axis = lineage choice, one axis = differentiation clock*.

## 4. Epiblast → Primitive Streak → Nascent Mesoderm (EMT)
RNA velocity + diffusion pseudotime show a **bifurcation**: Epiblast → Ectoderm vs Epiblast → PS → Nascent Mesoderm. Human-vs-mouse pseudotime comparison (Mouse Gastrula Single Cell Atlas E6.5–E8.5) yields **662 shared DE genes, 531 concordant (117 up, 414 down)**.

**Conserved:** CDH1 ↓, TBXT transient, SNAI1 continuous ↑.
**Species-divergent:** **SNAI2 up only in human**; **TDGF1 opposing direction**; **FGF8 transient only in mouse**; **FGF2 down in human but absent in mouse**; **MSGN1 divergent** (Extended Data 5c).

FGF/TGF-β/Wnt pathway components were compared across human, mouse, and macaque (postL-Epi, L-Gast1/2 states). Human-specific trends were **functionally validated in hESC mesendoderm differentiation ± MEK inhibition** (MEKi blocks EMT/MET) with qPCR of pluripotency, EMT, mesendoderm and non-neural ectoderm genes — a rare example of an atlas-derived species-divergence claim taken to experimental test.

## 5. Ectoderm — Two Subclusters, No Neural Specification
Common markers: **DLX5, TFAP2A, GATA3** (rostral boundary neural plate / amnion).
- **Amniotic ectoderm:** VTCN1^hi, GABRP^hi.
- **Non-neural ectoderm (NNE):** embryonic NNE at the rostral neural-plate boundary, or immature amnion.

**Key negative result:** SOX1, SOX3, PAX6, TUBB3, OLIG2, NEUROD1 are undetectable or very low, and **no combinatorial SOX3/PAX6/TUBB3+ cell exists** → **neural specification has not commenced at CS7**. This is a hard boundary condition for any model of human neurulation timing.

## 6. Primordial Germ Cells
A small PGC population is **nested within the Primitive Streak cluster** — consistent with mouse E7.25, NHP E11, and ex vivo cultured human embryos. Human PGC profile compared to mouse E7.5 and macaque; **species-distinct markers DND1 and PDPN**. The "PGCs hide inside the PS cluster" finding is a practical warning: PGCs will be missed by automated clustering unless subclustered.

## 7. Endoderm — Four Spatially Distinct Subclusters
**Hypoblast · Yolk Sac Endoderm (YSE) · Definitive Endoderm 1 (DE1) · Definitive Endoderm 2 (DE2)**, validated against mouse E7.25 (DE, VE, ExE endoderm, caudal epiblast).

- DE1 and DE2 derive **mostly from the caudal region**; **DE1 is more proliferative** by cell-cycle phase distribution.
- **DE2 = anterior definitive endoderm:** **HHEX, OTX2, SHISA2, CER1** elevated.
- **Isoform-level differences** among endoderm clusters (e.g., **APOA2, TTR**) — a distinct advantage of Smart-seq2.
- Gut endoderm markers show only **limited expression** at this stage.
- **Mouse E7.0 HCR validation:** Gjb1 (YSE) and Cer1/Hhex (anterior embryonic endoderm), n=4.

## 8. Hemato-Endothelial Progenitors (HEP) and Primitive Blood
**Erythroblasts** express embryonic **globin** genes, consistent with the **pigmented cells visible in the yolk sac**; Y-gene+/XIST− confirms fetal (not maternal) origin.

**HEP subclusters into 4 populations:** **Endothelium (Endo)**, **MEP** (megakaryocyte + erythroid markers), **Myeloid progenitors**, and **Erythro-Myeloid Progenitor (EMP)** — each with distinct **isoform signatures**. Diffusion analysis separates HEP subtypes; globin expression is tracked across Ery, MP, Endo, MEP and EMP.

**The stage-offset result is the paper's most striking cross-species claim:** human epiblast ≈ mouse E7.0 and human PS ≈ mouse E7.5, but **all human hematopoietic clusters map to mouse E8.5** — i.e., **human haematopoiesis is advanced relative to stage-matched mouse (E6.75–7.5)**. If true, it implies a heterochrony between human and mouse blood ontogeny that is invisible from morphology alone.

## 9. Methodological Notes Worth Carrying Forward
- **Anatomical-region metadata** as a first-class covariate — enables "spatial" claims from a dissociated atlas.
- **Smart-seq2 for isoform/indel resolution** — the only way to see APOA2/TTR isoform structure or confirm genomic integrity.
- **Cross-species pseudotime alignment** (human vs mouse gastrula) to convert "same cluster" into "same developmental clock".
- **Experimental validation loop** (MEKi hESC mesendoderm, mouse E7.0 HCR) for divergence claims.
- **Explicit refusal to over-decompose transitional mesoderm** into specified subtypes.
- **n = 1 honest framing**; community web resource at human-gastrula.net.

```json entity-manifest
[
  {
    "type": "context",
    "id": "tyser2021_cs7_human_gastrula_smartseq2",
    "action": "create",
    "title": "Carnegie Stage 7 Human Gastrula — Whole-Embryo Smart-seq2 Atlas with Rostral/Caudal/Yolk-Sac Regional Metadata (Tyser 2021; 1,195 cells, n=1 embryo)",
    "cl_id": null,
    "parent": null,
    "notes": "n=1 karyotypically normal male CS7 embryo (16-19 dpf); micro-dissected into yolk sac (190), rostral disk (340), caudal disk (665); Smart-seq2, median ~4,000 genes/cell; Y-gene+/XIST- genomic integrity; indel spectrum in-range. Community resource human-gastrula.net. Explicit n=1 and disc-vs-cylinder geometry caveats."
  },
  {
    "type": "cell_identity",
    "id": "cs7_epiblast_primed_pluripotent",
    "action": "create",
    "title": "CS7 Human Epiblast — In Vivo Primed Pluripotent State (aligns with primed hESC, partial; naïve hESC closest to E6/E7 pre-implantation)",
    "cl_id": "CL:0000352",
    "parent": null,
    "notes": "Primed-vs-naïve logFC correlation r=0.63 (p=3e-107). Root of two velocity streams: mesoderm vs endoderm separated on DC2; DC1 tracks differentiation age (extraembryonic mesoderm furthest). Aligns to mouse E7.0 epiblast."
  },
  {
    "type": "cell_identity",
    "id": "cs7_ectoderm_amniotic_vtcn1_gabrp",
    "action": "create",
    "title": "CS7 Amniotic Ectoderm — VTCN1-hi GABRP-hi (DLX5+ TFAP2A+ GATA3+ rostral boundary/amnion program)",
    "cl_id": "CL:0000066",
    "parent": "epithelial_cell",
    "notes": "Amniotic ectoderm subcluster. Shares DLX5/TFAP2A/GATA3 with non-neural ectoderm. Neural markers (SOX1, SOX3, PAX6, TUBB3, OLIG2, NEUROD1) undetectable — neural specification has not commenced at CS7."
  },
  {
    "type": "cell_identity",
    "id": "cs7_non_neural_ectoderm_embryonic",
    "action": "create",
    "title": "CS7 Non-Neural Ectoderm (NNE) — Embryonic NNE at Rostral Neural-Plate Boundary or Immature Amnion (DLX5+ TFAP2A+ GATA3+)",
    "cl_id": "CL:0000066",
    "parent": "epithelial_cell",
    "notes": "Second ectoderm subcluster; distinguished from amniotic ectoderm (VTCN1/GABRP-hi). No combinatorial SOX3/PAX6/TUBB3+ cells at CS7."
  },
  {
    "type": "cell_identity",
    "id": "cs7_primitive_streak_tbxt_snai1",
    "action": "create",
    "title": "CS7 Primitive Streak — TBXT-transient SNAI1-continuous-rising Gastrulating Epiblast (human, with nested PGCs)",
    "cl_id": "CL:0002321",
    "parent": "neuromesodermal_progenitor",
    "notes": "Conserved EMT trends vs mouse: CDH1 down, TBXT transient, SNAI1 continuous increase. Human-divergent: SNAI2 up only in human; TDGF1 opposing; FGF8 transient only in mouse; FGF2 down in human (absent in mouse); MSGN1 divergent. Maps to mouse E7.5 in pseudotime alignment. Hosts the PGC population."
  },
  {
    "type": "cell_identity",
    "id": "cs7_primordial_germ_cell_dnd1_pdpn",
    "action": "create",
    "title": "CS7 Human Primordial Germ Cell — Nested within Primitive Streak Cluster; DND1+ PDPN+ Species-Distinct Markers",
    "cl_id": "CL:0000670",
    "parent": "t_cell",
    "notes": "Small population hidden inside the PS cluster (consistent with mouse E7.25, NHP E11, ex vivo cultured human embryos). Species-distinct markers DND1, PDPN; compared to mouse E7.5 and macaque. Practical warning: PGCs are missed by automated clustering without subclustering."
  },
  {
    "type": "cell_identity",
    "id": "cs7_endoderm_de1_proliferative_caudal",
    "action": "create",
    "title": "Definitive Endoderm 1 (DE1) — More Proliferative, Caudal-Enriched CS7 Definitive Endoderm",
    "cl_id": "CL:0002323",
    "parent": "definitive_endoderm_mixl1_primitive_streak",
    "notes": "Distinguished from DE2 by cell-cycle phase distribution (higher proliferation) and caudal origin. Compared against mouse E7.25 DE. Isoform-level differences present among endoderm clusters (APOA2, TTR)."
  },
  {
    "type": "cell_identity",
    "id": "cs7_endoderm_de2_anterior_hhex_otx2_cer1",
    "action": "create",
    "title": "Definitive Endoderm 2 (DE2) — Anterior Definitive Endoderm (HHEX+ OTX2+ SHISA2+ CER1+)",
    "cl_id": "CL:0002323",
    "parent": "definitive_endoderm_mixl1_primitive_streak",
    "notes": "Anterior DE identity; validated at mouse E7.0 by HCR (Cer1/Hhex anterior embryonic endoderm, n=4). Mostly caudal-disk derived despite anterior character — a spatial-metadata-dependent call. Gut endoderm markers only weakly expressed at CS7."
  },
  {
    "type": "cell_identity",
    "id": "cs7_yolk_sac_endoderm_gjb1",
    "action": "create",
    "title": "CS7 Yolk Sac Endoderm (YSE) — Extra-Embryonic Endoderm Marked by Gjb1 (HCR-validated in mouse E7.0)",
    "cl_id": "CL:0002495",
    "parent": "endoderm",
    "notes": "Distinct from hypoblast and DE1/DE2; isoform-level differences (APOA2, TTR). Mouse E7.0 HCR validated Gjb1 as YSE marker (n=4). Yolk sac region = 190 of 1,195 cells."
  },
  {
    "type": "cell_identity",
    "id": "cs7_hypoblast_endoderm",
    "action": "create",
    "title": "CS7 Hypoblast — Primitive Extra-Embryonic Endoderm Subcluster of the Four-Part CS7 Endoderm Partition",
    "cl_id": "CL:0000221",
    "parent": "endoderm",
    "notes": "One of four spatially distinct endoderm subclusters (Hypoblast, YSE, DE1, DE2); cross-validated against mouse E7.25 VE/ExE endoderm reference."
  },
  {
    "type": "cell_identity",
    "id": "cs7_hematoendothelial_progenitor_hep",
    "action": "create",
    "title": "CS7 Hemato-Endothelial Progenitor (HEP) — Four Subpopulations: Endothelium, MEP, Myeloid Progenitors, EMP",
    "cl_id": "CL:0000826",
    "parent": "haemogenic_endothelium_kdr_spi1_itga2b",
    "notes": "Subclustered by diffusion analysis with distinct isoform signatures: Endo, MEP (megakaryocyte+erythroid markers), Myeloid progenitors, Erythro-Myeloid Progenitor (EMP). Globin expression tracked across Ery/MP/Endo/MEP/EMP. All human hematopoietic clusters map to mouse E8.5 — haematopoiesis advanced vs stage-matched mouse (E6.75-7.5)."
  },
  {
    "type": "cell_identity",
    "id": "cs7_erythroblast_embryonic_globin",
    "action": "create",
    "title": "CS7 Primitive Erythroblast — Embryonic Globin+ Cells of the Pigmented Yolk Sac (Y-gene+ / XIST− fetal origin)",
    "cl_id": "CL:0002341",
    "parent": "yolk_sac_primitive_erythroid_wave",
    "notes": "Embryonic (not fetal) globin expression; consistent with the pigmented cells visible in the yolk sac. Y-chromosome-gene-positive / XIST-undetectable confirms embryonic rather than maternal origin. Morphologically equivalent to the mouse E7.5 yolk-sac primitive erythroid wave."
  },
  {
    "type": "cell_identity",
    "id": "cs7_nascent_emergent_advanced_mesoderm_continuum",
    "action": "create",
    "title": "CS7 Mesoderm Continuum — Nascent / Emergent / Advanced / Extraembryonic / Axial Mesoderm as Transitional States (NOT Specified Subtypes)",
    "cl_id": null,
    "parent": "neuromesodermal_progenitor",
    "notes": "Authors explicitly state these are NOT specified subtypes: paraxial and lateral-plate markers overlap across them. Axial mesoderm sits closest to epiblast on DC1 (later emergence); extraembryonic mesoderm furthest (earliest/most diverged). Do not treat as discrete paraxial/LP/lateral-plate fates."
  },
  {
    "type": "feature",
    "id": "human_mouse_gastrulation_emt_divergence_snai2_tdgf1_fgf8_fgf2_msgn1",
    "action": "create",
    "title": "Human-vs-Mouse Gastrulation EMT Divergence — SNAI2 (human-only up), TDGF1 (opposing), FGF8 (mouse-only transient), FGF2 (human down), MSGN1 (divergent)",
    "cl_id": null,
    "parent": null,
    "notes": "Based on 662 shared DE genes, 531 concordant (117 up, 414 down), from human vs Mouse Gastrula Single Cell Atlas E6.5-E8.5 pseudotime alignment. Conserved: CDH1 down, TBXT transient, SNAI1 continuous up. Human-specific trends validated experimentally in hESC mesendoderm differentiation +/- MEK inhibition (MEKi blocks EMT/MET) with qPCR."
  },
  {
    "type": "feature",
    "id": "human_hematopoiesis_heterochrony_stage_offset_vs_mouse",
    "action": "create",
    "title": "Human Haematopoiesis Advanced Relative to Stage-Matched Mouse (human epiblast ≈ E7.0, PS ≈ E7.5, but all human hematopoietic clusters map to mouse E8.5)",
    "cl_id": null,
    "parent": null,
    "notes": "Cross-species pseudotime stage offset: E6.75-7.5 mouse equivalent lacks the hematopoiesis seen at CS7 human. Implies heterochrony in blood ontogeny invisible from morphology. Caveat: n=1 human embryo; disc vs cylinder geometry confound."
  }
]
```