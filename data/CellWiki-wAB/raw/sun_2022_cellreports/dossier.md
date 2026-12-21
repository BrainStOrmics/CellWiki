# Dossier: Single-Cell Transcriptomic Landscapes of the Mouse Otic Neuronal Lineage (Sun et al., 2022, *Cell Reports*)

## 1. Study Overview & Experimental Design

Sun et al. profile the **early embryonic development of the mouse otic (inner-ear) neuronal lineage** across three developmental windows — **E9.5, E11.5, and E13.5** — using 10x Genomics 3′ scRNA-seq on microdissected otic/periotic tissue from *Foxg1-IRES-Cre/+; Rosa26-Ai9/+* (Foxg1Cre-Ai9) fate-labeling embryos. Foxg1-derived cells are marked by TdTomato, allowing prospective enrichment and retrospective lineage assignment of otic epithelium- and ganglion-derived populations.

| Age | Cells | Genes detected | Genes/cell | Replicates |
|---|---|---|---|---|
| E9.5 | 9,485 | 19,675 | 4,618 | 1 |
| E11.5 | 24,747 | 22,123 | 3,526 | 3 |
| E13.5 | 31,484 | 22,220 | 3,419 | 4 |

Orthogonal validation spans **smFISH** at E9.5, **immunofluorescence** across E9.5–P30, and **genetic fate-mapping knock-ins** (*Myt1-EGFPiCre*, *Tlx3-Cre*, *Dll1-CreER*, *Shox2-3×V5-P2A-Cre*, *Casz1-3×HA-P2A-Tdtomato*). Trajectory and pseudotime analyses were applied separately to the VGN and SGN lineages, with dynamically expressed genes partitioned into six clusters per lineage.

**Anatomical scope.** Microdissection captures both otic and periotic components: otic vesicle (OV) epithelium, cochleovestibular ganglion (CVG) neuroblasts, geniculate ganglion (GG), epidermal (Trp63+), epibranchial placode/pharyngeal arch (Ripply3+ Six1+), hindbrain neural tube (Sox3+), premigratory neural crest (Foxd3+), hindbrain monoaminergic progenitors, pharyngeal mesoderm (Lhx2+), dorsal hindbrain rhombomere (Wnt1+), endothelial (Cd34+), blood/erythroid (Hbb-bh1+), megakaryocytes (Pf4+), notochord (Shh+), choroid plexus (Ttr+ Otx2+), melanocytes (Dct+ Ednrb+ Tyr+), marginal cells (Heyl+), and NCC-derived mesenchyme (Twist1+ Prrx1+ Prrx2+) and glia (Sox10+ → Mpz+ Plp1+).

## 2. E9.5 — Otic Vesicle Epithelium and Committed Neuroblasts

Twelve main clusters separate **OTX/OV epithelium** from **committed CVG**.

- **OV epithelium (E9.5-12; 106 cells)**: `Tbx1`-high with `Tbx2`, `Fbxo2`, `Foxg1`, `Pax2`, `Sox2`, `Six1`, `Eya1`, `Lmx1a`; dorsal OV-enriched `Sp5` and `Id3` (validated by smFISH). `Tbx1` marks a dorsal domain that **suppresses CVG fate**; CVG arises preferentially from the anterior–ventral OV.
- **Committed CVG (E9.5-12-1; 10 cells)**: `Insm1+`, `Neurog1+`, `Neurod1+`, residual `Epcam+`, with newly identified CVG-enriched genes **`Gadd45g`, `Tmsb4x`, `Hes6`, `Miat`, `Dll1`** — all co-expressed with `Neurod1` by smFISH.
- **Geniculate ganglion (E9.5-8; 269)**: `Tlx2+`, `Neurog2/Ngn2+`, `Phox2a+`, `Phox2b+`, `Neurod1+` — a separate placode-derived lineage that overlaps transcriptionally with CVG at early stages.

**Key conceptual point.** Not all `Neurog1+` otic cells are undifferentiated CVG: `Insm1+` cells give rise exclusively to VGN or SGN (Lorenzen et al., 2015), and `Insm1` in this dataset is restricted to **delaminating CVG**. `Shox2` mirrors `Insm1` at E9.5, marking a subset of `Neurog1+` OV cells committing to CVG.

## 3. E11.5 — Divergence of VGN and SGN

At E11.5 the CVG/GG compartment (E11.5-5; 645 cells) resolves into five subclusters:

| Subcluster | Identity | Defining markers |
|---|---|---|
| E11.5-5-1 (248) | Undifferentiated CVG | `Sox2+`, `Myt1−`, `Insm1+`, `Neurod1+`, `Neurog1+`, `Fgf10+` |
| E11.5-5-2 (162) | **Vestibular ganglion neuron (VGN)** | `Tlx3+`, `Myt1+`, `Sox2−`, `Phox2b−` |
| E11.5-5-3 (125) | Geniculate ganglion | `Phox2b+`, `Tlx3+`, `Myt1+` |
| E11.5-5-4 (83) | **Spiral ganglion neuron (SGN)** | `Epha5+`, `Myt1+`, `Sox2−` |
| E11.5-5-5 (27) | Mesenchyme | `Prrx1+` |

**DEGs VGN vs SGN at E11.5** (135 VGN-enriched / 54 SGN-enriched): VGN = `Tlx3`, `Onecut1`, `Onecut2`; SGN = `Epha5`, `Meis2`. `Onecut2` protein is heterogeneous: high in emerging VGNs, low/absent in emerging SGNs and undifferentiated CVG.

**Diff-CVG vs OV epithelium**: differentiating CVG enriched for `Tubb3`, `Insm1`, `Myt1`, **`Shox2`**, and markedly reduced `Epcam` — matching the progressive silencing of epithelial identity during delamination.

Meanwhile the ventral/dorsal OV epithelium (E11.5-4; 772) resolves into `Rorb+` ventral and `Sema3e+` dorsal subdivisions, both `Fbxo2+`.

## 4. E13.5 — VGN Subtype Emergence and SGN Specialization Lag

The CVG cluster (E13.5-3; 1,310 cells; `Insm1+`, `Myt1+`, `Fgf10+`, `Epcam−`) splits into:

- **E13.5-3-1 (570) Differentiating SGNs**: `Shh+`, `Epha5+`, `Insm1`-high; **no detectable subtype**.
- **E13.5-3-2 (238) Undifferentiated CVG**: `Neurog1`-high, predominantly SGN progenitors.
- **E13.5-3-3 (195) VGN-1**: `Tlx3+`, **`Sall3+`**, `Gata3−`, `Pvalb+` — enriched for `Fam19a2`, `Snhg11`, `Prph`, `Kazald1`, `Rasgrp2`, `Ablim1`, `Adgrb1`, `Meg3`, `Vcan`, `Ubash3b`, `Ndst4`, `Rbms3`, `Synn`.
- **E13.5-3-4 (174) VGN-2**: `Tlx3+`, `Gata3+`, `Casz1`-high, `Lypd1+`, `Meis2+`, `Sall3`-low — enriched for `Gria2`, `Anxa6`, `Crim5`, `Id4`, `Lrrtm3`, `Fstl1`, `Calb1`, `Susd4`, `Gata3`, `Rbp1`, `Sv2b`, `Dlgap1`, `Runx1`, `Ostf1`, `Cnr1`.

**SGN vs undifferentiated CVG DEGs**: undifferentiated CVG enriched for proliferation genes (`Mki67`, `Top2a`, `Pclaf`, `Birc5`, `Ube2c`, `Cenpf`, `Cenpa`, `Hmgb2`, `Mdk`, `Ccnd1`); differentiating SGNs enriched for `Epha5`, `Igfbp1`, `Spp1`, `Rgs4`, `Alcam`, `Casp3`, `Chrdl1`, `Thsd7a`, `Ntng1`, `Adarb2`, `Nhlh1`, `Nell2`, `Myo6`, `Sncg`.

**`Sall3` is VGN-1–specific** and absent from SGNs — validated by *Tlx3-Cre;Ai9* fate mapping with `Sall3/Tuj1/Tdtomato` triple labeling. `Pvalb` is broader than `Sall3` (both `Tdtomato+Pvalb+Sall3+` and `Tdtomato+Pvalb+Sall3−` VGNs exist). `Lypd1` — an adult SGN subtype marker — is turned on only in a small fraction of SGNs at E13.5, implying **SGN subtype diversification occurs shortly after E13.5** (consistent with the four adult SGN subtypes reported by Petitpré 2018 / Shrestha 2018 / Sun 2018 and the presence of subtypes at birth).

## 5. Marker Dynamics, Trajectory & Temporal Ordering

**Pan-CVG markers (both lineages):** `Insm1`, `Neurod1`, `Neurog1`, `Sox2`, **`Myt1`**, **`Shox2`**, **`Casz1`**, `Fgf10`.

**Sequential activation**: `Neurog1/Neurod1` (E9.5, OV) → `Insm1` + `Shox2` co-activation (committed CVG) → delamination → **`Myt1`** (absent E9.5, first detected E10.5) → **`Casz1`** (slightly later) → progressive loss of `Epcam`.

**Sequential shutdown**: `Neurog1` and `Sox2` decline fastest, then `Insm1`, then `Neurod1`; `Insm1` is fully switched off by E15.5. Downregulation of `Insm1`/`Neurod1` appears to be a **prerequisite for `Myt1` upregulation**.

**Permanent markers**: `Myt1`, `Casz1`, and `Shox2` persist into adult VGNs and SGNs (P30–P42) — `Myt1` and `Shox2` are maintained in `Map2+` neurons across adult ages. `Myt1` also labels adult hair cells (utricle, P1), but `Shox2`-lineage cells are `Myo7a+` utricle hair-cell negative, keeping the CVG lineage footprint clean. `Myt1`/Tuj1+ cells are `Sox2−`, excluding glia; `Myt1` is present in both Gata3− type I and Gata3+ type II SGNs.

**`Casz1`** is upregulated in differentiating VGNs and SGNs, with mRNA and protein higher in VGNs at E13.5. It is also expressed in vestibular (E13.5) and cochlear (E15.5) hair cells; at P10/P21 it is heterogeneous (~19.4% of SGNs, ~17.9% of VGNs high), homogeneous at P3. Subcellularly it shows PML-body-like nuclear puncta early, becoming diffuse in adult. High-`Casz1` SGNs likely correspond to type Ib (`Calb1+`) neurons.

**`Shox2`** is CVG-specific from delamination, higher in SGNs than VGNs, and decreases slightly in VGNs (but not SGNs) between E11.5 and E13.5.

**Pseudotime** confirms that E13.5 undifferentiated CVG cells are "younger" than E11.5 differentiating SGNs, and identifies a VGN bifurcation into VGN-1 and VGN-2, with no analogous SGN bifurcation at E13.5. A key biological distinction from cochlear hair cells: **otic neurogenesis proceeds with concurrent production of undifferentiated CVG and differentiation of VGN/SGN**, whereas hair-cell differentiation begins only after all sensory progenitors are produced.

**Shared progenitor pool**: `Ngn1-CreER+` fate mapping shows `Neurog1+` progenitors can yield either VGNs or SGNs. `Tlx3` (VGN) and `Sall3` are proposed as candidate VGN-specification genes for loss-of-function testing (predicted phenotype: fewer VGNs / excess SGNs, vestibular defects) — the field still lacks an established VGN/SGN specification determinant. `Tlx3` remains the sole VGN-specific gene with fate-mapping validation, an acknowledged limitation of assigning progenitors by `Tlx3` alone.

**Glial lineage separation**: inner-ear glia (E11.5-3, `Sox10+`; E13.5-4, `Mpz+`/`Plp1+`) are **NCC-derived, not CVG-derived** — `Sox10+/Pax3+` cells are `Tdtomato−`, `Myt1−`, `Shox2−`.

## 6. Caveats & Study Limitations

- Only **10 CVG cells at E9.5** — the earliest committed state may miss unique CVG markers; `Myt1`/`Casz1`/`Shox2`/`Sall3` assignments rely partly on small samples.
- **`Trp63+` epidermal cells** are dissection contaminants (not inner ear) and must be excluded from inner-ear analyses.
- Dissociation loses spatial context; single-cell plus spatial transcriptomics is proposed for future work.
- `Casz1-3×HA/+;Tdtomato` reporter signal is too weak for high-SNR imaging; HA antibody detection is used instead.
- VGN-1/VGN-2 and terminal SGN subtype claims apply strictly to E13.5; adult VGN subtype identity is inferred from heterogeneous `Myt1`/`Casz1`/`Shox2` patterning, and additional adult VGN subtypes may exist.

## 7. KB Positioning

The three temporal frame states map directly onto the existing otic-lineage cell identities in the KB:
- [`otic_neuroblast_early`](otic_neuroblast_early) — Neurog1-high, delaminating CVG (E9.5-12-1, extended with Gadd45g/Tmsb4x/Hes6/Miat/Dll1)
- [`otic_neuroblast_late`](otic_neuroblast_late) — Undifferentiated CVG (E11.5-5-1, E13.5-3-2; Neurod1+/Isl1+)
- **New:** VGN and SGN terminal identities, plus VGN-1 (Sall3+) and VGN-2 (Gata3+) subtypes and an adult-state SGN subtype placeholder.
- `otic_prosensory_precursor`, `otic_ventromedial_prosensory_b2`, `otic_dorsal_b4`, `otic_endolymphatic_duct_wnt`, `otocyst_cell` — the OV-epithelial identities to update with the Tbx1/Tbx2/Fbxo2/Foxg1/Pax2/Six1/Eya1/Lmx1a signature and dorsal `Sp5/Id3`.
- Context: new `mouse_otic_neuronal_lineage_sun2022` (distinct from the existing E10.5 otocyst context, which covers Pax2-Cre reporter work at a single window).
- Features: new **otic neuroblast-to-ganglion maturation cascade** (Insm1/Neurog1→Myt1→Casz1, permanent Shox2), a **VGN vs SGN specification marker axis** (Tlx3/Sall3/Pvalb vs Epha5/Shh/Meis2), and an **otic glial lineage-separation feature** (NCC-derived Sox10+ vs CVG-derived Tdtomato+).

```json entity-manifest
[
  {"type": "context", "id": "mouse_otic_neuronal_lineage_sun2022", "action": "create", "title": "Mouse Otic Neuronal Lineage Multi-Age Atlas (E9.5/E11.5/E13.5; Foxg1Cre-Ai9, 10x scRNA-seq, Sun 2022)", "cl_id": null, "parent": null, "notes": "9,485/24,747/31,484 cells at E9.5/E11.5/E13.5 from Foxg1-IRES-Cre;Rosa26-Ai9 otic/periotic tissue; smFISH + immunostaining + Myt1-EGFPiCre, Tlx3-Cre, Dll1-CreER, Shox2-3xV5-P2A-Cre, Casz1-3xHA-P2A-Tdtomato fate mapping; 12→12→10 main clusters."},
  {"type": "cell_identity", "id": "otic_neuroblast_early", "action": "update", "title": "Early Delaminating Otic Neuroblast (Neurog1-High, Insm1+ Shox2+; E9.5 committed CVG)", "cl_id": "CL:0000151", "parent": "neuron", "notes": "Add Sun 2022 CVG-enriched markers Gadd45g, Tmsb4x, Hes6, Miat, Dll1 (all Neurod1 co-expressing); Insm1/Shox2 co-activation defines commitment; Myt1 still absent; Epcam residual; 10 cells only."},
  {"type": "cell_identity", "id": "otic_neuroblast_late", "action": "update", "title": "Undifferentiated Cochleovestibular Ganglion Neuroblast (E11.5-5-1 / E13.5-3-2; Neurod1+ Insm1+ Sox2+ Myt1−)", "cl_id": "CL:0000151", "parent": "neuron", "notes": "Extend with Neurog1-high proliferative state (Mki67, Top2a, Pclaf, Birc5, Cenpf, Hmgb2, Ccnd1); Myt1+ marks exit from this state; pseudotime shows E13.5 undiff-CVG is younger than E11.5 differentiating SGN."},
  {"type": "cell_identity", "id": "otic_vestibular_ganglion_neuron", "action": "create", "title": "Vestibular Ganglion Neuron (VGN; Tlx3+ Myt1+ Shox2+ Casz1+ Epha5−)", "cl_id": "CL:0000100", "parent": "otic_neuroblast_late", "notes": "VGN lineage; Tlx3 VGN-specific, validated by Tlx3-Cre;Ai9 fate mapping; Onecut1/Onecut2 enriched at E11.5; permanent Myt1/Casz1/Shox2 through adult Map2+ neurons; larger cell bodies than SGNs; bifurcates into VGN-1 (Sall3+) and VGN-2 (Gata3+) by E13.5."},
  {"type": "cell_identity", "id": "otic_vestibular_ganglion_neuron_1_sall3", "action": "create", "title": "VGN-1 Superior Vestibular Neuron (Tlx3+ Sall3+ Pvalb+ Gata3−)", "cl_id": "CL:0000100", "parent": "otic_vestibular_ganglion_neuron", "notes": "E13.5-3-3 (195 cells); Sall3-specific within VGNs and absent in SGNs (Tlx3-Cre;Ai9 + Sall3/Tuj1/Tdtomato triple label); Fam19a2, Snhg11, Prph, Kazald1, Rasgrp2, Ablim1, Adgrb1, Meg3, Vcan, Ubash3b, Ndst4, Rbms3, Synn; primarily superior VGNs."},
  {"type": "cell_identity", "id": "otic_vestibular_ganglion_neuron_2_gata3", "action": "create", "title": "VGN-2 Vestibular Neuron (Tlx3+ Gata3+ Casz1-high Lypd1+ Meis2+ Sall3-low)", "cl_id": "CL:0000100", "parent": "otic_vestibular_ganglion_neuron", "notes": "E13.5-3-4 (174 cells); Casz1-high; Gria2, Anxa6, Crim5, Id4, Lrrtm3, Fstl1, Calb1, Susd4, Rbp1, Sv2b, Dlgap1, Runx1, Ostf1, Cnr1."},
  {"type": "cell_identity", "id": "otic_spiral_ganglion_neuron", "action": "create", "title": "Spiral Ganglion Neuron (SGN; Epha5+ Myt1+ Shox2-high Casz1+ Tlx3− Sall3−)", "cl_id": "CL:0000101", "parent": "otic_neuroblast_late", "notes": "SGN lineage; Epha5 and transient Shh (E13.5) distinguish from VGN; Meis2 enriched at E11.5; Igfbp1, Spp1, Rgs4, Alcam, Chrdl1, Thsd7a, Ntng1, Adarb2, Nhlh1, Nell2, Myo6, Sncg; Lypd1 turned on only in a small fraction at E13.5; no SGN subtype detectable at E13.5 (four adult subtypes emerge shortly after)."},
  {"type": "cell_identity", "id": "otic_inner_ear_glia", "action": "create", "title": "Inner-Ear Glia (NCC-Derived; Sox10+ Mpz+ Plp1+)", "cl_id": "CL:0002573", "parent": "schwann_cell", "notes": "E11.5-3 (946) Sox10+ and E13.5-4 (640) Mpz+/Plp1+; NCC-derived (Pax3+) and Tdtomato−/Myt1−/Shox2−, keeping them distinct from the Foxg1-lineage CVG; lineage separation from CVG established by fate mapping."},
  {"type": "cell_identity", "id": "otic_epithelium_tbx1_ov", "action": "create", "title": "Otic Vesicle Epithelium (Tbx1-hi Tbx2+ Fbxo2+ Foxg1+ Pax2+ Sox2+ Six1+ Eya1+ Lmx1a+)", "cl_id": "CL:0000066", "parent": "otocyst_cell", "notes": "E9.5-12 and E11.5-4; splits into Rorb+ ventral and Sema3e+ dorsal domains at E11.5; dorsal Tbx1 domain suppresses CVG fate; Sp5 and Id3 mark dorsal OV (smFISH); anterior-ventral OV gives rise to CVG."},
  {"type": "feature", "id": "otic_neuroblast_maturation_cascade", "action": "create", "title": "Otic Neuroblast Maturation Cascade (Neurog1/Insm1/Shox2 → Myt1 → Casz1; Epcam Loss; Permanent Shox2)", "cl_id": null, "parent": null, "notes": "Sequential activation: Insm1+Shox2 at CVG commitment (E9.5) → Myt1 (first E10.5, requires Insm1/Neurod1 downregulation) → Casz1; progressive Epcam loss; shutdown order Neurog1/Sox2 > Insm1 > Neurod1 (Insm1 off by E15.5); Myt1/Casz1/Shox2 permanently maintained in adult VGNs and SGNs."},
  {"type": "feature", "id": "otic_vgn_sgn_specification_marker_axis", "action": "create", "title": "VGN vs SGN Identity Axis (Tlx3/Sall3/Pvalb/Onecut vs Epha5/Shh/Meis2/Lypd1)", "cl_id": null, "parent": null, "notes": "E11.5 DEGs: 135 VGN-enriched (Tlx3, Onecut1, Onecut2) vs 54 SGN-enriched (Epha5, Meis2); E13.5 SGN adds Shh, Igfbp1, Spp1; Tlx3 and Sall3 proposed VGN-specification candidates for loss-of-function; Tlx3 used alone is an acknowledged limitation."},
  {"type": "feature", "id": "otic_concurrent_neurogenesis_differentiation_mode", "action": "create", "title": "Concurrent CVG Production and VGN/SGN Differentiation (Unlike Delayed Cochlear Hair-Cell Differentiation)", "cl_id": null, "parent": null, "notes": "Otic neurogenesis produces undifferentiated CVG and differentiating VGN/SGN simultaneously across E9.5–E13.5, unlike cochlear hair cells where differentiation starts after all sensory progenitors are produced; pseudotime places E13.5 undiff-CVG younger than E11.5 differentiating SGN."},
  {"type": "feature", "id": "otic_vgn_subtype_emergence_asynchrony", "action": "create", "title": "VGN Subtype Emergence Precedes SGN Subtype Diversification (VGN-1/VGN-2 at E13.5; SGNs unspecialized)", "cl_id": null, "parent": null, "notes": "Two VGN subtypes appear at E13.5 (Sall3+ Gata3− VGN-1; Gata3+ Casz1-high VGN-2) while SGNs show no subtypes and only sparse Lypd1; implies SGN subtype diversification occurs shortly after E13.5, consistent with four adult SGN subtypes present at birth."},
  {"type": "cell_identity", "id": "otic_geniculate_ganglion_neuron", "action": "create", "title": "Geniculate Ganglion Neuron (Tlx2+ Neurog2+ Phox2a+ Phox2b+ Neurod1+ Myt1+)", "cl_id": "CL:0000100", "parent": "neuron", "notes": "E9.5-8 (269) and E11.5-5-3 (125); placode-derived and occupies the shared CVG/GG cluster at E11.5 (Phox2b+ Tlx3+ Myt1+); distinguished from VGN/SGN by Phox2b/Phox2a/Tlx2/Ngn2."},
  {"type": "assay", "id": "smfish", "action": "create", "title": "Single-Molecule RNA FISH (smFISH) Validation of Otic Lineage Markers", "cl_id": null, "parent": null, "notes": "Used to validate CVG-enriched candidates (Gadd45g, Tmsb4x, Hes6, Miat, Dll1) co-expressed with Neurod1 at E9.5 and dorsal-OV Sp5/Id3 enrichment; complemented by cRNA in situ hybridization and Myt1-EGFPiCre / Tlx3-Cre / Dll1-CreER / Shox2-3xV5-P2A-Cre / Casz1-3xHA-P2A-Tdtomato fate-mapping knock-ins."}
]
```