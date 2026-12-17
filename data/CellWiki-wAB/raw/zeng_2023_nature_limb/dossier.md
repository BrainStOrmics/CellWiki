# Human Embryonic Limb Cell Atlas (PCW5–PCW9) — Dossier

## 1. Scope and data foundation

Zhang, He et al. (2024, *Nature*) resolve the developing human limb across **PCW5–PCW9** using **125,955 scRNA-seq cells assigned to 67 clusters** (10x Genomics 3′ v2), paired with **10x Visium** spatial transcriptomics at PCW5–PCW8 deconvolved by **cell2location**, and a PCW8 whole-hindlimb sagittal reconstruction assembled via **VisiumStitcher** from three continuous sections. Cross-species context comes from 13 newly generated C57BL/6J mouse limb samples (E12.5/E13.5/E16.5) plus 18 published datasets integrated with **MultiMAP** using both orthologues and non-orthologues. Three-dimensional validation used tissue clearing with **light-sheet fluorescence microscopy** (PCW5/PCW6). Trajectories were inferred via **PAGA + diffusion maps + force-directed graphs**; regulatory programs via **SCENIC**; signalling via **CellPhoneDB v2.1.4**.

QC/processing: ≥200 genes per cell, genes detected in ≥5 cells, ≤10% mitochondrial reads, **Scrublet** doublet removal (1,450 human, 958 mouse), **bbknn** batch correction, Leiden clustering. Developmental age was estimated from crown–rump length: **PCW(days) = 0.9022 × CRL(mm) + 27.372**.

## 2. Compositional architecture of the 67 clusters

| Compartment | Clusters | Notes |
|---|---|---|
| LPM-derived mesenchyme/skeleton/stroma | 34 | mesenchymal hub, chondrocyte/osteoblast, fibroblast, smooth muscle |
| Skeletal muscle lineage (somite-derived) | 8 | two-wave myogenesis |
| Haematopoietic | 14 | macrophage/erythroid/myeloid compartment |
| Endothelial | 3 | limb vasculature |
| Neural crest-derived | 5 | Schwann/glial and neural fibroblasts |
| Epithelial | 3 | includes 1 AER-like (SP8+ WNT6+, 9 FGF8+ cells) |
| Neurons | few (n=28 cells) | peripheral innervation |

A **temporal shift** dominates the atlas: progenitor states (mesenchymal hub, early myoblasts, condensate progenitors) dominate PCW5–PCW6, and differentiated states (chondrocytes, tenocytes, osteoblasts, mature myocytes) emerge from PCW7 onward.

## 3. The mesenchymal hub — six progenitor states

Six transcriptionally overlapping mesenchymal states dominate early limb:

- **Proximal mesenchyme**: MEIS2+ WT1+ at the limb–torso junction (WT1, MEIS1, MEIS2, GATA3, GATA5 TF activity).
- **Mes1**: MEIS2+ WT1−, immediately distal to the junction.
- **ISL1+Mes**: ISL1+ MEIS2+ WT1−, restricted to the posterior hindlimb aspect.
- **Mes2**: CITED1+ MEIS2+, proximal–anterior.
- **Mes3**: CITED1+ with active HOXA11 (zeugopod identity).
- **Mes4**: distal/transitional-like but **LHX2− IRX1−**.

These six states represent **85% of cells at PCW5.1 and 65% at PCW5.4**, and nearly disappear by PCW8. **HIC1** is active across several mesenchymal states and is retained in chondrocytes and tendon; HIC1+ mesenchyme is proposed to migrate from hypaxial somite.

### Autopod mesenchyme (three spatial domains, subtly distinct)

- **Distal mesenchyme** — LHX2+ MSX1+ SP9+; harbours **TFAP2B** (Char syndrome / postaxial polydactyly), with LHX2, MSX1/2 and HOXA13 activity; distal peripheral limb.
- **RDH10+ distal mesenchyme** — RDH10+ LHX2+ MSX1+; retinaldehyde synthesis for interdigital cell death.
- **Transitional mesenchyme** — IRX1+ MSX1+ (also IRX1/IRX2), proximal to distal mesenchyme, adjoining autopod chondrocyte progenitors; defines the digit/chondrogenic boundary.

All three are proliferative.

## 4. Chondrocyte–osteoblast lineage

Progression: mesenchymal condensate → **SOXlow COL2A1low PRRX1hi** osteochondral progenitor → **SOX9hi COL2A1low** chondrocyte progenitor → three **SOX9hi COL2A1hi** chondrocyte populations:

1. **UCMA+ resting chondrocytes**
2. **UCMA− IHH− proliferating chondrocytes** (G2/M/S enriched)
3. **IHH+ prehypertrophic chondrocytes (PHC)** — mid-diaphysis of tibia and metatarsals

Then **COL10A1+ MMP13+ hypertrophic chondrocytes (HCC)** (n=14), mid-diaphyseal tibia; and **RUNX2+ osteoblasts** with **SATB2** as the most osteoblast-specific marker, mapping to the mid-diaphyseal bone collar of tibia/femur. **Perichondrial cells** (RUNX2+ THBS2+ COL2A1+, IF-confirmed) extend the full length of tibia/femur. **Articular chondrocytes** are **PRG4+** (logFC 5.15, P=4.1×10⁻²⁶) and map to joint surfaces with ERG activity.

**Interzone cells** are **GDF5+**, ERG- and FOXP2-active (FOXP2 a negative regulator of endochondral ossification) with **SOX5/6/9 inactive**; they are enriched in the mid-limb knee/elbow segments.

TF program: SOX5/SOX6/SOX9 with MAFF and NKX3-2 for chondrogenic commitment; SP7, DLX2/3, RUNX3 for hypertrophy; RUNX2 in perichondrium, osteoblasts, PHCs and HCCs. Caveat: PAGA/RNA velocity leave open whether individual-sample chondrocyte progenitors go resting-first or directly to proliferation.

## 5. Tendon, fibroblast and smooth muscle

- **Tendon**: SCXhi TNMDlow progenitors (PCW5) → **TNMDhi tenocytes** (PCW7+), TF activity ETV4 and NFIX, HIC1 active; tenocytes map to hamstrings, quadriceps and patellar tendons.
- **Perimysium**: SCX+ TNMD+ BGN+ **KERA− GCG+**, resolving from tenocyte BGN+ KERA+; maps around muscle.
- **Enthesis**: SCX+ SOX9+ cells (spatial and RNA-ISH confirmed).
- **Dermal fibroblasts**: co-located with basal and periderm cells; **F10+** and **HOXC5+** DermFiBP precursors; RUNX1 and TFAP2C activity.
- **ADH+Fibro / InterMusFibro**: ADH-family high, colocalized with muscle.
- **Neural fibroblast**: FOXS1+ subtype peripheral to sciatic and tibial nerves, co-located with myelin-gene-expressing glial cells.
- **Smooth muscle and precursors**: GATA6 active (synthetic program), ARNTL active in SMCs.

## 6. Ectoderm and the AER-like cluster

A single **AER-like cluster** is **SP8+ WNT6+**, with only **9 FGF8+ cells** restricted to PCW5–PCW6, RNA-ISH confirmed. The modest FGF8 cellular pool is notable given the canonical FGF8–FGF10–FGFR2 loop (see below).

## 7. Myogenesis — three trajectories, two waves

**Origin**: **PAX3+ skeletal muscle progenitors (SkMP)** migrating from somite, with LBX1 and MEOX2 as co-regulators.

1. **First / embryonic wave**: PAX3+ SkMP → **MyoB1** embryonic myoblast → **MyoC1** early embryonic myocyte → mature embryonic myocyte (PAX3 persists late).
2. **Progenitor maintenance branch**: PAX3+ SkMP → PAX3+PAX7+ → heterogeneous **MyoDlow PAX7+ SkMP** pool (future muscle formation and regeneration).
3. **Second / fetal wave**: PAX7+ → **MyoB2** fetal myoblast → **MyoC2** early fetal myocyte → mature fetal myocyte (PAX3 almost absent).

Wave markers: embryonic — **ID2, ID3** (attenuate MRFs), FST, RGS4, NEFM, SAMD11; fetal — **TNFSF13B, KRT31, RGR** (keratins facilitating sarcomere organization). MYOD1/MYOG activity is similar across waves, while **PITX2** is higher in embryonic myogenesis; **PITX1** is comparable in both and is expressed in **both forelimb and hindlimb muscle**, including PAX3+ cells from PCW5 (IF + RT-qPCR confirmed) — revising the simple hindlimb-restricted PITX1 model. Embryonic-specific TFs: MSX1 (early progenitor pool), SIX2 (MyoD activator), BARX2 (satellite cell homeodomain factor).

**Repressors in PAX7+ skeletal progenitors**: ID1, ID2, ID3, HEY1, and **MSC (musculin/MyoR)** with HES1. Functional validation: siRNA knockdown of **MSC** in FACS-sorted human primary embryonic limb myoblasts (CD31− CD45− CD184+ from thigh) upregulates late myocyte genes (MYOG, MYH2/3/4, TNNT1) by RT–qPCR, establishing **MSC as a brake that maintains limb muscle progenitor identity**.

## 8. Spatial patterning and limb identity

- **Proximal**: MEIS1, MEIS2, PBX1, IRX3. **Distal/outgrowth**: WNT5A, GREM1, ETV4, SALL1.
- **Anterior**: HAND1, PAX9, ALX4, ZIC3. **Posterior**: HAND2, SHH, PTCH1, GLI1.
- **HOX at PCW5.6**: matches the mouse second Hox wave; HoxA shows asymmetric loss while HoxD retains posterior restriction; group 13 is limited to the autopod; a **HOXA11-AS antisense flip** occurs in the distal limb (putative HOXA13/HOXD13-dependent enhancer activation).
- **Digit vs interdigital space (IDS), PCW6.2 foot plate, coronal**:
  - IDS-enriched (cell death): **BMP7, BMP2, ADAMTS1, RDH10, CRABP1**, plus syndactyly genes **DLX5, MYCN, TWIST1**.
  - Digit-enriched (survival): **CYP26B1** (retinoic acid catabolism), **TGFB2** (interphalangeal joint specification), **WWP2**, **PIEZO2** (Ca²⁺-dependent NFATc1/YAP1/β-catenin bone formation), **C1QL1** (correlates with COL2A1).
  - Brachydactyly genes upregulated in digits: **NOG** (type B2), **PTH1R** (Eiken), **COL11A2** (OSMED), **SOX9** (Cooks), **FGFR3** (achondroplasia).
  - Great toe: ID2, ZNF503, PLK2, LEMD1 up; HOXD11 down. No DEGs in remaining digits (limited power).

## 9. Cell–cell communication and microenvironments

- **WNT5A** forms a proximal–distal gradient peaking in distal mesenchyme; **FZD10** is the distal ectoderm receptor at PCW6 (weak in mesenchyme), while **FZD4** is high in the mesenchymal condensate (proposed initiator of chondrogenesis).
- **JAG1–NOTCH1** at the distal-posterior PCW5.6 limb (SHH-induced JAG1), adjacent-cell signalling, colocalization probability **0.75** (2.63×10⁷ of 3.51×10⁷ dual-positive pixels). Relevant to **Adams–Oliver** (posterior digit absence) and **Alagille** (fifth-finger clinodactyly). Both genes are expressed by several early mesenchymal populations, so Notch here is mesenchymal as well as epithelial.
- **FGF8–FGF10–FGFR2 loop**: FGF8 is weak in AER at all timepoints; FGF10 sits in adjacent distal mesenchyme (foot plate near phalanges, excluded from IDS and RDH10+ distal mesenchyme) and in chondrocyte progenitors. Colocalization probability FGFR2–FGF8 = **0.62**, FGFR2–FGF10 = **0.89**, FGF8+FGF10 in the same pixel = **0.05**. Notably **FGF8 is expressed in proximal mesenchyme** in both human and mouse — previously reported only in urodeles.
- Microenvironments were defined as **NMF environments**, with cell types assigned where fraction >0.2.

## 10. Human vs mouse

Cell composition and skeletal muscle / LPM trajectories are highly conserved, as are the proximal (MEIS2) vs distal (LHX2) and limb-identity biases (TBX5 forelimb; TBX4, PITX1, ISL1 hindlimb). Differences are largely quantitative/technical: more PAX3+ myogenic progenitors in mouse; mouse-enriched "early DistMes" and "early ProxMes"; absence of Wt1 in mouse proximal mesenchyme (trunk excluded at dissection); higher epithelial and immune percentages in mouse (possibly faster maturation); humans have more **PAX3+PAX7+** myogenic progenitors; mouse PAX3+ pools show low Fst/Uchl1 (stage difference).

## 11. Assays, caveats and limitations

Stated limitations: **no earliest-stage limb samples**, **3′ end bias**, cell-type coverage mismatch between scRNA-seq and Visium, and **low spatial resolution of Visium**. Method notes: Visium 10 μm cryosections, permeabilization 18 min (PCW6) / 24 min (older), Space Ranger v1.1.0. Minor record discrepancy: the paper's author/correspondence lines read Zhang B. et al. / Hongbo Zhang & Teichmann, while this entry is filed as `zeng_2023_nature_limb`.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "human_embryonic_limb_atlas_pcw5_pcw9",
    "action": "create",
    "title": "Human Embryonic Limb Cell Atlas PCW5–PCW9 (Zhang 2024; 125,955 scRNA-seq cells, 67 clusters + Visium + mouse limb integration)",
    "cl_id": null,
    "parent": null,
    "notes": "10x 3' v2 scRNA-seq PCW5–PCW9; Visium PCW5–PCW8 deconvolved with cell2location; PCW8 hindlimb stitched via VisiumStitcher (3 sections); 13 new mouse limb samples + 18 published datasets integrated with MultiMAP; light-sheet 3D validation. 34 LPM clusters, 8 muscle, 14 haematopoietic, 3 endothelial, 5 neural-crest, 3 epithelial (incl. 1 AER-like). PCW = 0.9022*CRL(mm)+27.372."
  },
  {
    "type": "cell_identity",
    "id": "limb_mesenchyme_proximal_meis2_wt1",
    "action": "create",
    "title": "Limb Proximal Mesenchyme (MEIS2+ WT1+; limb–torso junction; WT1/MEIS1/MEIS2/GATA3/GATA5 TF activity) — mesenchymal hub state 1 of 6",
    "cl_id": null,
    "parent": null,
    "notes": "One of the six early mesenchymal hub states spanning 85% of cells at PCW5.1 and 65% at PCW5.4; WT1 is human-specific (absent in mouse distal/proximal mesenchyme due to trunk exclusion at dissection)."
  },
  {
    "type": "cell_identity",
    "id": "limb_mesenchyme_mes1_meis2_wt1_neg",
    "action": "create",
    "title": "Mes1 — MEIS2+ WT1− Mesenchyme Immediately Distal to the Limb–Torso Junction",
    "cl_id": null,
    "parent": null,
    "notes": "Mesenchymal hub state; MEIS2+ but WT1-negative, sitting just distal to proximal mesenchyme."
  },
  {
    "type": "cell_identity",
    "id": "limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod",
    "action": "create",
    "title": "Mes2 (CITED1+ MEIS2+, proximal–anterior) / Mes3 (CITED1+ with active HOXA11, zeugopod identity) Mesenchyme",
    "cl_id": null,
    "parent": null,
    "notes": "CITED1-marked mesenchymal hub states; Mes3 carries zeugopod (radius/ulna, tibia/fibula) positional identity via HOXA11 activity."
  },
  {
    "type": "cell_identity",
    "id": "limb_mesenchyme_mes4_transitional_lhx2_irx1_neg",
    "action": "create",
    "title": "Mes4 — Distal/Transitional-Like Mesenchyme (LHX2− IRX1−), Early Mesenchymal Hub State",
    "cl_id": null,
    "parent": null,
    "notes": "Resembles distal mesenchyme transcriptionally but lacks LHX2 and IRX1, separating it from bona fide autopod mesenchyme."
  },
  {
    "type": "cell_identity",
    "id": "limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b",
    "action": "create",
    "title": "Distal Autopod Mesenchyme — LHX2+ MSX1+ SP9+ TFAP2B+ (distal peripheral limb; LHX2/MSX1/MSX2/HOXA13 active)",
    "cl_id": null,
    "parent": null,
    "notes": "Proliferative autopod domain; TFAP2B links to Char syndrome / postaxial polydactyly. Transcriptionally subtle vs other autopod domains but spatially distinct."
  },
  {
    "type": "cell_identity",
    "id": "limb_mesenchyme_distal_rdh10_interdigital_death",
    "action": "create",
    "title": "RDH10+ Distal Mesenchyme — LHX2+ MSX1+ Retinaldehyde-Synthesizing Interdigital Cell-Death Domain",
    "cl_id": null,
    "parent": null,
    "notes": "RDH10 supplies retinaldehyde for retinoic-acid-driven interdigital cell death; excluded from FGF10 domain; adjacent to IDS."
  },
  {
    "type": "cell_identity",
    "id": "limb_mesenchyme_transitional_irx1_msx1_digit_boundary",
    "action": "create",
    "title": "Transitional Autopod Mesenchyme — IRX1+ MSX1+ (IRX1/IRX2), Digit/Chondrogenic Boundary-Defining, Proximal to Distal Mesenchyme",
    "cl_id": null,
    "parent": null,
    "notes": "Sits adjacent to autopod chondrocyte progenitors; defines digit-forming vs interdigital territory boundary."
  },
  {
    "type": "cell_identity",
    "id": "limb_chondrocyte_progenitor_sox9_col2a1_hi",
    "action": "create",
    "title": "Limb Chondrocyte Lineage Progression — SOXlow COL2A1low PRRX1hi Osteochondral Progenitor → SOX9hi COL2A1low Progenitor → SOX9hi COL2A1hi Chondrocytes (UCMA+ resting / UCMA− IHH− proliferating / IHH+ prehypertrophic)",
    "cl_id": null,
    "parent": null,
    "notes": "SOX5/SOX6/SOX9 + MAFF, NKX3-2 drive commitment; hypertrophy adds SP7, DLX2/3, RUNX3. PHC localized to mid-diaphysis of tibia and metatarsals. PAGA/RNA-velocity ambiguity: resting-first vs direct-to-proliferation per sample."
  },
  {
    "type": "cell_identity",
    "id": "limb_chondrocyte_hypertrophic_col10a1_mmp13",
    "action": "create",
    "title": "Limb Hypertrophic Chondrocyte (HCC; COL10A1+ MMP13+; n=14, mid-diaphyseal tibia)",
    "cl_id": null,
    "parent": null,
    "notes": "Terminal chondrocyte state at the mid-diaphyseal tibial shaft; RUNX2-active; adjacent to bone-collar osteoblasts."
  },
  {
    "type": "cell_identity",
    "id": "limb_osteoblast_runx2_satb2_bone_collar",
    "action": "create",
    "title": "Limb Osteoblast — RUNX2+ SATB2-high (most osteoblast-specific marker); mid-diaphyseal bone collar of tibia/femur",
    "cl_id": null,
    "parent": null,
    "notes": "Plus perichondrial cells (RUNX2+ THBS2+ COL2A1+) extending the full tibia/femur length, IF-confirmed."
  },
  {
    "type": "cell_identity",
    "id": "limb_interzone_gdf5_foxp2_erg",
    "action": "create",
    "title": "Limb Interzone Cell — GDF5+ FOXP2+ ERG+ with SOX5/6/9 Inactive (joint-forming; enriched at knee/elbow)",
    "cl_id": null,
    "parent": null,
    "notes": "FOXP2 is a negative regulator of endochondral ossification; interzone cells mark presumptive joint sites in mid-limb segments."
  },
  {
    "type": "cell_identity",
    "id": "limb_articular_chondrocyte_prg4_lubricin",
    "action": "create",
    "title": "Limb Articular Chondrocyte — PRG4 (lubricin)+ ERG-active (logFC 5.15, P=4.1e-26); maps to articular joint surfaces",
    "cl_id": null,
    "parent": null,
    "notes": "Surface-restricted chondrocyte state spatially validated on joint surfaces."
  },
  {
    "type": "cell_identity",
    "id": "limb_tendon_tenocyte_scx_tnmd",
    "action": "create",
    "title": "Limb Tendon Lineage — SCXhi TNMDlow Progenitor (PCW5) → TNMDhi Tenocyte (PCW7+); perimysium (SCX+ TNMD+ BGN+ KERA− GCG+) and SCX+ SOX9+ Enthesis",
    "cl_id": null,
    "parent": null,
    "notes": "ETV4, NFIX TF activity; HIC1 active. Tenocytes map to hamstrings, quadriceps and patellar tendons; perimysium surrounds muscle and is KERA-negative vs tenocyte KERA+."
  },
  {
    "type": "cell_identity",
    "id": "limb_fibroblast_dermal_f10_hoxc5_neural_foxs1",
    "action": "create",
    "title": "Limb Fibroblast Subtypes — F10+ & HOXC5+ Dermal Fibroblast Precursors, ADH+Fibro/InterMusFibro, Neural Fibroblast (FOXS1+), Smooth Muscle (GATA6/ARNTL)",
    "cl_id": null,
    "parent": "fibroblast",
    "notes": "Dermal fibroblasts co-located with basal + periderm cells (RUNX1, TFAP2C activity); ADH-family fibroblasts colocalize with muscle; FOXS1+ neural fibroblasts hug sciatic/tibial nerves with myelin-gene glia; SMCs show GATA6 (synthetic) and ARNTL activity."
  },
  {
    "type": "cell_identity",
    "id": "limb_aer_like_sp8_wnt6_fgf8",
    "action": "create",
    "title": "Embryonic Limb AER-Like Epithelial Cluster — SP8+ WNT6+, 9 FGF8+ Cells (PCW5–PCW6, RNA-ISH confirmed)",
    "cl_id": null,
    "parent": "epithelial_cell",
    "notes": "Scarce FGF8+ pool underlies the FGF8–FGF10–FGFR2 loop; AER-like cluster grouped among the 3 limb epithelial clusters."
  },
  {
    "type": "cell_identity",
    "id": "limb_myogenesis_two_wave_skeletal_muscle",
    "action": "create",
    "title": "Embryonic Limb Myogenesis — PAX3+ SkMP → MyoB1/MyoC1 (Embryonic Wave) vs PAX3+PAX7+ → MyoB2/MyoC2 (Fetal Wave) plus MyoDlow PAX7+ Progenitor Pool",
    "cl_id": null,
    "parent": "skeletal_muscle_cell",
    "notes": "8 muscle clusters; LBX1/MEOX2 co-regulate PAX3+ SkMP migration from somite. Embryonic markers ID2/ID3, FST, RGS4, NEFM, SAMD11; fetal markers TNFSF13B, KRT31, RGR. PITX1 expressed in BOTH forelimb and hindlimb muscle (incl. PCW5 PAX3+ cells; IF + RT-qPCR) — revises hindlimb-restricted model. PITX2 higher in embryonic wave."
  },
  {
    "type": "cell_identity",
    "id": "limb_pax7_progenitor_msc_repressor_maintenance",
    "action": "create",
    "title": "PAX7+ Skeletal Muscle Progenitor Pool — ID1/ID2/ID3, HEY1, HES1 and MSC (Musculin/MyoR) Repressor-High Maintenance State",
    "cl_id": null,
    "parent": "limb_myogenesis_two_wave_skeletal_muscle",
    "notes": "Heterogeneous MyoDlow PAX7+ SkMP pool for later muscle formation/regeneration. siRNA knockdown of MSC in CD31−CD45−CD184+ human primary embryonic limb myoblasts upregulates MYOG, MYH2/3/4, TNNT1 (RT–qPCR): MSC maintains progenitor identity. Embryonic-specific TFs MSX1, SIX2 (MyoD activator), BARX2 (satellite cell)."
  },
  {
    "type": "feature",
    "id": "limb_hoxa11_as_antisense_flip_distal_autopod",
    "action": "create",
    "title": "HOXA11-AS Antisense Flip in the Distal Limb — Putative HOXA13/HOXD13-Dependent Enhancer Activation at PCW5.6",
    "cl_id": null,
    "parent": null,
    "notes": "Human PCW5.6 HOXA/HOXD match mouse second Hox wave: HoxA asymmetric loss, HoxD posterior-restricted, group 13 autopod-limited; antisense HOXA11-AS flips in distal limb."
  },
  {
    "type": "feature",
    "id": "limb_ids_vs_digit_cell_death_survival_module",
    "action": "create",
    "title": "Interdigital Space vs Digit Program (PCW6.2 foot plate, coronal) — IDS BMP2/BMP7/ADAMTS1/RDH10/CRABP1/DLX5/MYCN/TWIST1 vs Digit CYP26B1/TGFB2/WWP2/PIEZO2/C1QL1",
    "cl_id": null,
    "parent": null,
    "notes": "Digit-enriched brachydactyly genes: NOG (B2), PTH1R (Eiken), COL11A2 (OSMED), SOX9 (Cooks), FGFR3 (achondroplasia); C1QL1 correlates with COL2A1. Great toe: ID2/ZNF503/PLK2/LEMD1 up, HOXD11 down; other digits no DEGs (power-limited)."
  },
  {
    "type": "feature",
    "id": "limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop",
    "action": "create",
    "title": "FGF8–FGF10–FGFR2 Loop — AER FGF8 vs Distal Mesenchyme FGF10 (colocalization 0.62 / 0.89; same-pixel FGF8+FGF10 = 0.05) and FGF8 Expression in Proximal Mesenchyme (human + mouse)",
    "cl_id": null,
    "parent": null,
    "notes": "FGF10 excluded from IDS and RDH10+ distal mesenchyme, present in condensing chondrocyte progenitors. Proximal-mesenchyme FGF8 was previously reported only in urodeles."
  },
  {
    "type": "feature",
    "id": "limb_wnt5a_fzd10_fzd4_proximodistal_polarity",
    "action": "create",
    "title": "WNT5A Proximal–Distal Gradient — FZD10 in Distal Ectoderm (PCW6) and FZD4 High in Mesenchymal Condensate (chondrogenesis initiation)",
    "cl_id": null,
    "parent": null,
    "notes": "WNT5A peaks in distal mesenchyme; receptor usage is spatially split between ectoderm (FZD10) and condensate (FZD4)."
  },
  {
    "type": "feature",
    "id": "limb_jag1_notch1_distal_posterior_mesenchyme_shh",
    "action": "create",
    "title": "SHH-Induced JAG1 → NOTCH1 Adjacent-Cell Signalling at the Distal Posterior Limb PCW5.6 (pixel colocalization probability 0.75; 2.63e7/3.51e7 dual-positive)",
    "cl_id": null,
    "parent": null,
    "notes": "Both JAG1 and NOTCH1 expressed by several early mesenchymal populations (mesenchymal, not only epithelial, Notch). Linked to Adams–Oliver (posterior digit absence) and Alagille (fifth-finger clinodactyly)."
  },
  {
    "type": "feature",
    "id": "limb_mesenchymal_six_state_pcw5_6_temporal_hub",
    "action": "create",
    "title": "Limb Mesenchymal Six-State Hub — MEIS2+/WT1+/ISL1+/CITED1+/HOXA11-activity States Comprise 85% of Cells at PCW5.1 and 65% at PCW5.4, Near-Absent by PCW8",
    "cl_id": null,
    "parent": null,
    "notes": "Defines the early progenitor-dominated phase of the limb atlas; includes HIC1+ hypaxial-somite-derived mesenchyme retained into chondrocyte and tendon lineages."
  },
  {
    "type": "assay",
    "id": "visium_stitcher_multisection_spatial_assembly",
    "action": "create",
    "title": "VisiumStitcher — Multi-Section Spatial Assembly of Continuous Visium Sections (PCW8 whole-hindlimb sagittal reconstruction from 3 sections)",
    "cl_id": null,
    "parent": null,
    "notes": "10 μm cryosections; permeabilization 18 min (PCW6) / 24 min (older); Space Ranger v1.1.0. Deconvolved with cell2location; spatial colocalization quantified as pixel-level dual-positive probability."
  }
]
```