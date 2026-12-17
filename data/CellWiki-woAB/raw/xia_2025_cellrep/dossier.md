# CellWiki v3 Dossier — `xia_2025_cellrep`

**Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. *Cell Reports*. 10.1016/j.celrep.2025.115781**

---

## 1. Scope & Design

- **System**: Mouse inner ear (auditory **cochlea** + vestibular **utricle**), male **C57BL/6J** (strain carries ARHL hypomorphic *Cdh23*^753A allele), **3 / 12 / 24 months**, n=20 mice per age.
- **Disssection caveat**: cochlear **basal turns excluded** (apical + middle turns only); utricular "REC4" re-assigned to a **saccular** epithelial domain (Frem2/Slc26a7 colocalization), not a true utricular roof subtype.
- **Modalities**: 10x Chromium **3′ v3.1 snRNA-seq** (sctransform, 3,000 HVGs, top 30 PCs, Leiden res 0.7 cochlea / 0.5 utricle); **bulk RNA-seq** (3/11/20 mo, n=4); **RNAscope**; **immunofluorescence** (MYO7A, SOX2, PVALB, F-actin, RBM25, LUC7L3, RPL13, IBA1, TNFα, γ-H2AX, EdU); **RIP-seq** (RBM25).
- **Scale**: 12,355 cochlear nuclei → **21 cochlear cell types**; 14,398 utricular nuclei.
- **Phenotype**: progressive ABR threshold shift (8/16/24/32 kHz: ~26/22/38/53 dB at 3 mo → ~85/86/88/90 dB at 24 mo); ↑p16^INK4a, SAβ-gal, condensed chromatin, lipofuscin, swollen mitochondria (TEM).

Nuclei (not whole cells) were required because adult inner-ear hair cells are mechanically fragile and enzymatic dissociation yields meager HC numbers — a standard snRNA-seq rationale for sensory epithelia.

---

## 2. Cochlear Sensory Epithelium

### 2.1 Hair cells
- **Shared HC RNA markers**: *Ptprq, Otof, Tmc1* (+ *Myo7a* for IF). Candidate novel pan-HC: *Ap3b2, Ankfn1*.
- **IHC-enriched (339 genes ≥1.5×)**: *Cdh18, Ano4, Map4k4, Ripor3, Rps6ka2, Alk, Kcnab1, Atp2a3, Chrm3, Dnm1, Lmo7, Bmper, Drapc5b, Cabp1, Slc7a14, Grm4, Citnb2, Syne1, Nxn1*.
  - **New validated IHC markers**: **ATP2A3** (punctate in MYO7A⁺ HCs), **CHRM3** (punctate), **NRXN1** (base/lateral membrane, co-stain with PVALB), **DNM1** (punctate → synaptic-vesicle function).
- **OHC-enriched (40 genes)**: *Slc26a5* (prestin), *Dnm3, Magi3, Strip2, Sorbs2, Lpin2, Plce1, Sh3gl3, Chrna10, Fam57b, Ocm, Atp8b1, Atp2b2, Fam155a*. **DNM3** localizes to OHC **stereociliary bundles** (base of F-actin bundle).
- IHC vs OHC top-20 DEGs remain subtype-specific at all three ages; the two subtypes share expression modules.
- **Cochlea vs utricle HC DEGs**: 1,066 cochlear-high / 1,266 utricular-high (≥1.5×). Cochlear-top: *Emcn*, **Ripor3** (IHC-specific, absent in utricle). Utricular-top: *Ptprq, Nrxn3, **Kcnh7***. These organ distinctions are **stable across aging**.

### 2.2 Non-sensory epithelial cells (Nonsen ECs)
| Subtype | Specific markers | Shared |
|---|---|---|
| Pillar cells (PC) | **Liph** | Fgfr3⁺, Bmp6⁻ |
| Deiters' cells (DC) | **Klhl14** | Fgfr3⁺, Gpc2⁺, Bmp6⁻ |
| Hensen's cells (HeC) | **Lockd**, Dpysl4, Cobl | Gpc2⁺, Bmp6⁺ |
| Inner phalangeal / inner border (IPhC/IBC) | **Gpc2/Cpa6** (Lockd⁻, Klhl14⁻) | Bmp6⁺ |
| Inner/outer sulcus (ISC/OSC) | **Itg9, Eypc, Cd44** | Bmp6⁺ |
| Boettcher's / Claudius (BC/CC) | **Rspo2, Otoa, Slc26a4** (age-stable, RNAscope-validated) | — |
| Reissner's membrane EC (RMEC1/RMEC2) | **Bmp6** | RMEC1 has the largest aging DEG scale |
| Tympanic border cells (TBC1/TBC2) | **Bmp6** | high aging DEG counts |
| Cochlear glial cells (GC1/GC2) | — | conspicuous aging DEG scale |

**Bmp6** is a pan-nonsensory epithelial marker (all Nonsen ECs **except pillar cells**; entirely absent in MYO7A⁺ HCs) — a useful exclusion gate for HC purity.

---

## 3. Utricular (Vestibular) Epithelium

### 3.1 Four molecularly defined hair-cell subtypes (redefining classical Type I/II)
| Subtype | Discriminators | Region | Notes |
|---|---|---|---|
| **Type I HC1** | **Agbl1 / Magt4c** | Extrastriolar | Most abundant; *Agbl1* also in ampulla (pan-vestibular) |
| **Type I HC2** | **Kcnj16 / Kcnj6** | Striolar | Ion-channel rich (*Kcnq1qt1, Kcnma1, Kcnj3, Kcnj16*); cholinergic subunits *Chrna10, Chrm3* |
| **Type II HC1** | **Bmp6 / Sox2** | Extrastriolar (some) | **SOX2⁺**, *Gpc5⁺* co-labels SOX2 and PTPRQ/MYO7A → proposed **supporting-cell-like intermediate state**; *Nalcn* (Na⁺ channel) enriched |
| **Type II HC2** | **Cdk15 / Thsd7b** | Extrastriolar (some) | K⁺ channels *Kcnh7, Kcnh8, Kcnhd3, Kcnb2*, which **fade with age** |

- **MAPT⁺** cells co-label extrastriolar MYO7A⁺ HCs with type-II morphology and are **absent from the striola**.
- Type I vs Type II DEG catalogue in Table S4; the previous P2–6 utricle taxonomy (5 HC subtypes) reflects an immature/developmental transitional stage.
- **No significant age-related loss of utricular HC number** (contrast: cochlear HC loss worsens base→apex with age).

### 3.2 Utricular non-sensory epithelia (spatially restricted)
- **ESC (extrastriolar SC)**: *Tectb, Cyp26b1*; **Bmp6** mRNA localizes extrastriolarly; *Olfr1511, Dync1i1, Luzp2*.
- **SSC (striolar SC)**: **Isl1** (protein-validated, concentrates in striola), *Dync1i1, Luzp2, Tectb*.
- **TEC (transitional epithelial cells)**: **Rspo2** (covers TEC + REC1), **Kcnj16**, *Lingo2, Slc25a21*.
- **REC1**: **Nell1**; *Rspo2, Itgb1, Slc26a4*; labels REC1 domain **plus** ventral saccular domain.
- **REC2**: **Esrrb**; *Rufy4, Kcne1, Lrfn5, Padi1, Gm20743* (mid-roof + utricle-ampulla transition).
- **REC3**: **Vcan, Ntn1** (*Ntn1* conjunct with REC2); *Zfpm2, Gm40578, Bmp6*; spans utricle + ampulla roof.
- **Frem2/Slc26a7** co-localize in the saccular domain ventral to the utricle → **saccule/utricular-stroma boundary** (re-assignment of the putative "REC4").
- The **utricular roof is three molecularly discrete subtypes** (REC1/2/3) with conserved spatiotemporal organization.

---

## 4. Aging Signatures

### 4.1 Heterogeneity increase (24 mo)
Increased transcriptional **variance/heterogeneity** in aged:
- **Utricle**: most populations, notably **Type I HC2** and **Type II HC1**.
- **Cochlea**: HeC, OHC, macrophage, astrocyte/AC, ISC/OSC, cochlear fibroblast 2 (CF2).

### 4.2 DEG burden and specificity
- **Largest aging DEG counts** — cochlea: **RMEC1, IHC, TBCs, glial cells**; utricle: **HC subtypes, ESC, UF1, REC1**.
- **IHC 378 aging DEGs** vs **OHC very few** (despite shared modules) — the classic IHC-vulnerability readout.
- **Type II HC1 = 1,116 aging DEGs**, the highest of any HC type.
- **DEG specificity**: 62.1% (cochlea) and 55.6% (utricle) of DEGs occur in a **single cell type**; the largest unique UpSet intersection is 456 genes (single cell type, likely Type II HC1).

### 4.3 Organ-shared aging genes (3 mo vs 12/24 mo)
- **↑ at 12 mo (cochlea ∩ utricle, 15 genes)**: *Ptgds, Apoe, Atp1a2, Otos, Apod, Rplp1, Hsp90aa1, Hsp90ab1, Rpl13, Tcf25, Tpt1*.
- **↓ at 24 mo (26 genes)**: *Gpc6, Cdh18, Lsamp, Msi2, Rora, Grip1, Foxp1, Syn3, Ptprt, Txnip*.
- **↑ at 24 mo (12 genes)**: *Atp1a2, Slc1a3, Camk1d, Ddx60, Cdk8, Cntfr, Gabra2*.
- **Rise-then-fall**: *Apod, Apoe, Ptgds* (shared), *Hsp90aa1/Hsp90ab1* (cochlea only — in utricle they rise monotonically), *Srrm2*.
- **Continuously ↑**: *Gabra2, Rasgrf1*; synapse genes *Syn3, Grip1* scattered rise then fall.
- **Only *Otos*** is upregulated in **all six HC types** throughout aging; *Apod* is an **early-aging-only** up-gene.
- **Shared down (≥3 cell types)**: *Ucam, Slc26a5, Ocm, Cdh23, Atp2a3* (high at 3 mo → low at 11/20 mo). **Shared up**: *Tnfsf8, Ly86, Il33, Il2rb, Hspb1, Hsp1a1, H2aa, Cxcl13, Cxcr1, Cd74, Ccl5, C1qa* — an **inflammaging module**.
- Whole inner-ear bulk: **542 up / 141 down persistent DEGs**; HC markers *Cdh23, Ocm, Atp2a3* down; *Hspb1, Hsp1a1* + immune genes up (GO: immune system process, phagocytosis/engulfment, IL-6/TNF production, IFN-β/γ response).

### 4.4 Hair-cell gene modules (GO)
**Cochlear (IHC/OHC)** — 4 modules:
1. **Constantly up**: intracellular Na⁺ homeostasis (p=7.63e-6), Ca²⁺-mediated signaling, L-glutamate transmembrane transport, monoatomic cation transport, sarcoplasmic reticulum → **abnormal ion channel program**.
2. **Up at 12 mo, then down**: cytosolic ribosome (p=1.77e-43), RNA splicing, mRNA processing, rRNA processing, translational elongation, ubiquitin-ligase inhibitor activity.
3. **Progressively down (IHC; scattered in OHC)**: stereocilium, synaptic vesicle, glutamatergic synapse, focal-adhesion assembly, inner-ear HC differentiation, lipid transport.
4. **Dendrite extension / neurotrophin-TRK / Rac signaling / CaM-kinase**.

**Utricular Type II HC1** — 4 modules:
1. **Progressively up (401 genes)**: cytosolic ribosome (p=6.35e-70), RNA binding, protein folding, chromatin remodeling, mRNA processing, RNA splicing, unfolded-protein binding.
2. **Up at 12 mo then down (133 genes)**: RNA splicing, mRNA binding, collagen-containing ECM, mRNA splice-site recognition.
3. **Declining (functional loss)**: glutamatergic synapse (p=2.33e-15), postsynaptic density, stereocilium, cadherin binding, homophilic adhesion.
4. **Cilium assembly, non-motile cilium, retrograde transport**.

**Key organ difference**: RNA splicing / protein folding / ribosome biogenesis rise **continuously** in vestibular HCs but have **shorter activation kinetics** in cochlear HCs. Dominant aging events in both organs: **RNA splicing, ribosome, stereocilium, synapse transmission**.

### 4.5 Ribosome & spliceosome effectors
- **Ribosome**: *Rpl13, Rpsa, Rps24, Rps8*; **RPL13 protein validated in both organs**.
- **Spliceosome** (enriched in 12-mo cochlear IHCs): *Rbm25, Luc7l3, Prpf4b, Srrm1*; **RBM25 and LUC7L3 protein accumulation confirmed** in aged HCs (PVALB + F-actin used to define HC identity).
- **RBM25 IF intensity (quantified)**: cochlea 3 mo ≈25 → 12 mo ≈56 → 24 mo ≈47; utricle 3 mo ≈24 → 12 mo ≈38 → 24 mo ≈46.

### 4.6 RBM25 mechanism (organoid perturbation + RIP-seq)
- **Inner-ear organoid model** (transcriptomically concordant with in vivo) + shRNA **knockdown of Rbm25, Luc7l3, Prpf4b, Srrm1**.
- **shRbm25 most effectively reduces TNFα-induced SAβ-gal** (median ~22 vs shNC+TNFα ~75; shLuc7l3 ~35, shPrpf4b ~60, shSrrm1 ~65) — ranked rescue: **Rbm25 > Luc7l3 > Prpf4b > Srrm1**.
- shRbm25 also lowers TNFα-induced **γ-H2AX (DNA damage), MitoSOX (oxidative stress), cleaved caspase-3 (apoptosis)**; MYO7A used as HC integrity readout. **LPS also elevates RBM25** in cochlear HCs.
- **RIP-seq binding distribution**: mRNA **CDS 59.6%**, 3′UTR 13.7%, 5′UTR 13.2%, stop codon 9.3%, start codon 4.1%; **U-rich consensus motifs** (p=7.5e-6, 8.2e-6).
- RBM25-bound genes enriched for ECM organization, mRNA processing, RNA splicing, apoptosis regulation, protein phosphorylation, spliceosome subcomplex components. **Direct exon-level binding validated at *Ptgds* (exons 2–4) and *Rgs11* (exons 5–7)**.
- **Venn overlap**: 304 RBM25-bound ∩ 198 cochlear IHC DEGs ∩ 908 utricular Type II HC1 DEGs → **15 shared genes** (*Ptgds, Mybpc1, Cntfr, Srsf5, Calm1, Igf2bp2, Brd9, Rgs11, Apoe, Eef2, Rpl37a, Ncl, Clu, Rpl18a, Fau*) — i.e., **RBM25-bound = 15-gene HC-aging–splicing axis** across both organs.

---

## 5. Inflammaging Niche & Macrophages

- **Bulk whole inner ear**: 542 up / 141 down persistent aging DEGs, enriched for immune/phagocytic/IL-6/TNF/IFN-β/γ pathways.
- **Macrophage (M) aging shift**: age-dependent UMAP/trajectory clustering; **up** → "positive regulation of cytokine production," "mitotic cell cycle phase transition"; **down** → "response to peptide," "negative regulation of endocytosis."
- **Elevated resident-macrophage cytokines in both organs**: *Tnf, Ccl5, Fgf13, Il27*, TNF-family genes (*Tnf* and *Ccl5* confirmed by bulk RNA-seq).
- **Late-pseudotime macrophage genes** — cochlea: *Il6st, Tnfaip6, Fgf13, Tnfsf8, Il27, Vegfc, Tnfsf13os, Ifnk, Fgf11*; utricle: *Fgf13, Traf3ip3, Tnfsf8, Tnf, Ccl5, Il27*.
- **Shared macrophage pathways (cochlea ∩ utricle)**: response to DNA damage, ribosome biogenesis, NF-κB signaling, cytokine production, response to ROS, cell chemotaxis, small-GTPase signal transduction (highest in utricle). Activation possibly driven by DNA damage/antigen stimulation.
- **Macrophage proliferation/migration**: **IBA1⁺ cell numbers rise** — cochlea mean 2.2 (24 mo) vs 1.0 (3 mo); utricle 3.3 vs 1.1 — mainly in **stroma**, plus increased epithelial IBA1⁺ cells with **more mature branching morphology**. **EdU⁺/IBA1⁺** cells after EdU injection demonstrate in-situ proliferation.
- **TNFα** staining is more evident in aged inner ear, distributed in **intercellular spaces and blood vessels** → proposed **macrophage-driven HC degeneration** mechanism (IBA1/TNFα/EdU/DAPI co-staining).

---

## 6. Mechanistic Synthesis & Therapeutic Angle

1. **Two-tier aging program**: an early, reversible **ribosome/splicing activation** (12 mo) that resolves in cochlea but **persists and escalates in utricle**, layered over a late **inflammaging → HC-degeneration** cascade driven by TNFα⁺ stromal macrophages.
2. **RBM25 is the molecular node**: it binds U-rich CDS exons of HC-aging genes (*Ptgds, Rgs11*, + 13 more), and its knockdown **rescues TNFα-induced senescence, DNA damage, oxidative stress and apoptosis** in inner-ear organoids — a **candidate therapeutic target for ARHL**.
3. **Subtype-resolved vulnerability**: **IHC** (cochlea) and **Type II HC1** (utricle) dominate the aging DEG landscape; **Type II HC1's SOX2⁺/GPC5⁺ intermediate state** suggests partial retention of supporting-cell programs and raises the possibility of a **vestibular HC-regeneration-competent subpopulation**.

## 7. Caveats
- **Male mice only** (C57BL/6J) with strain-specific *Cdh23* hypomorphic ARHL allele; **basal cochlear turn excluded**.
- Bulk RNA-seq lacks cell-type resolution; snRNA-seq captures nuclei (splicing/ribosome modules may reflect nuclear RNA dynamics).
- Utricular "REC4" re-assigned to **saccular** domain; some HC-subtype marker claims are **correlative** (e.g., *Gpc5*⁺ intermediate-state hypothesis).
- **No in vivo Rbm25 validation**, **no causal macrophage perturbation**, and **fibroblasts were not profiled**.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "mouse_inner_ear_aging_snrna_xia2025",
    "action": "create",
    "title": "Mouse Inner Ear Aging snRNA-seq Atlas (Cochlea & Utricle; 3/12/24 mo, C57BL/6J, Xia 2025)",
    "cl_id": null,
    "parent": null,
    "notes": "10x 3' v3.1 snRNA-seq of male C57BL/6J cochlea (12,355 nuclei, 21 cell types, apical+middle turns only) and utricle (14,398 nuclei) at 3/12/24 months, n=20 mice/age; paired bulk RNA-seq (3/11/20 mo), RNAscope, IF (MYO7A/PVALB/SOX2/F-actin/IBA1/TNFα/RBM25/LUC7L3/RPL13), RBM25 RIP-seq, and inner-ear organoid shRNA knockdown. Carries Cdh23 753A ARHL allele."
  },
  {
    "type": "cell_identity",
    "id": "cochlear_inner_hair_cell",
    "action": "create",
    "title": "Cochlear Inner Hair Cell (IHC; ATP2A3+ CHRM3+ NRXN1+ DNM1+ RIPOR3+, MYO7A+)",
    "cl_id": "CL:0000602",
    "parent": "epithelial_cell",
    "notes": "Cochlea IHC: 339 IHC-enriched genes ≥1.5x vs OHC; newly validated ATP2A3, CHRM3, NRXN1 (base/lateral membrane, PVALB co-stain), DNM1 (punctate, synaptic vesicle). Shared HC markers Ptprq, Otof, Tmc1, Ap3b2, Ankfn1. 378 aging DEGs (most of any cochlear HC); progressive down of stereocilium/synaptic vesicle/glutamatergic synapse modules; cochlear-specific RIPOR3 absent in utricle; RBM25-bound aging axis."
  },
  {
    "type": "cell_identity",
    "id": "cochlear_outer_hair_cell",
    "action": "create",
    "title": "Cochlear Outer Hair Cell (OHC; SLC26A5+ DNM3+ CHRNA10+ OCM+ ATP2B2+)",
    "cl_id": "CL:0000605",
    "parent": "epithelial_cell",
    "notes": "Cochlea OHC: 40 OHC-enriched genes (Slc26a5/prestin, Dnm3, Magi3, Strip2, Sorbs2, Lpin2, Plce1, Sh3gl3, Chrna10, Fam57b, Ocm, Atp8b1, Atp2b2, Fam155a). DNM3 localizes to stereociliary bundles at base of F-actin bundle. Very few age DEGs vs IHC; IHC/OHC top-20 DEGs remain subtype-specific at all ages; loss aggravated base-to-apex."
  },
  {
    "type": "cell_identity",
    "id": "utricular_type_i_hair_cell_agbl1",
    "action": "create",
    "title": "Utricular Type I Hair Cell HC1 (Agbl1+ Magt4c+; Extrastriolar, MYO7A+)",
    "cl_id": "CL:0000424",
    "parent": "avian_sensory_hair_cell",
    "notes": "Extrastriolar type I utricular HC, most abundant of four molecular HC subtypes; AGBL1 also positive in ampulla (pan-vestibular marker). Distinct from utricle striolar Type I HC2 (Kcnj16+). Part of Xia 2025 redefinition of classical Type I/II into four molecular subtypes."
  },
  {
    "type": "cell_identity",
    "id": "utricular_type_i_hair_cell_kcnj16",
    "action": "create",
    "title": "Utricular Type I Hair Cell HC2 (Kcnj16+ Kcnj6+; Striolar, Ion-Channel-Rich)",
    "cl_id": "CL:0000424",
    "parent": "avian_sensory_hair_cell",
    "notes": "Striolar type I utricular HC; ion-channel rich (Kcnq1qt1, Kcnma1, Kcnj3, Kcnj16) with cholinergic subunits Chrna10/Chrm3 enriched; Kcnj16 also abundant in ampulla. Shows increased transcriptional heterogeneity at 24 mo in Xia 2025."
  },
  {
    "type": "cell_identity",
    "id": "utricular_type_ii_hair_cell_sox2",
    "action": "create",
    "title": "Utricular Type II Hair Cell HC1 (Bmp6+ Sox2+ Gpc5+; Extrastriolar, Supporting-Cell-Like Intermediate)",
    "cl_id": "CL:0000424",
    "parent": "avian_sensory_hair_cell",
    "notes": "Extrastriolar type II HC; SOX2+ with Gpc5 co-labeling SOX2 and PTPRQ/MYO7A, proposed transitional/supporting-cell-like state; Nalcn (Na+ channel) enriched. Highest aging DEG burden of all inner-ear HC types (1,116 DEGs at 24 vs 3 mo) with abruptly rising continuous ribosome/RNA-splicing/protein-folding module (401 genes, p=6.35e-70) and declining glutamatergic-synapse/stereocilium module."
  },
  {
    "type": "cell_identity",
    "id": "utricular_type_ii_hair_cell_cdk15",
    "action": "create",
    "title": "Utricular Type II Hair Cell HC2 (Cdk15+ Thsd7b+ Kcnh7+; Extrastriolar)",
    "cl_id": "CL:0000424",
    "parent": "avian_sensory_hair_cell",
    "notes": "Extrastriolar type II utricular HC subset; Kcnh7, Kcnh8, Kcnhd3, Kcnb2 highly expressed and fade with aging. MAPT+ cells co-label extrastriolar MYO7A+ type II HCs and are absent from the striola."
  },
  {
    "type": "cell_identity",
    "id": "utricular_roof_epithelial_cell",
    "action": "create",
    "title": "Utricular Roof / Transitional Epithelial Cell (REC1 Nell1+; REC2 Esrrb+; REC3 Vcan+ Ntn1+; TEC Rspo2+)",
    "cl_id": "CL:0000066",
    "parent": "epithelial_cell",
    "notes": "Three molecularly discrete utricular roof subtypes (REC1 Nell1+/Rspo2+/Itgb1+/Slc26a4+; REC2 Esrrb+/Rufy4+/Kcne1+/Lrfn5+/Padi1+ at mid-roof and utricle-ampulla transition; REC3 Vcan+/Ntn1+/Zfpm2+/Bmp6+ spanning utricle and ampulla roof) plus Rspo2+ Kcnj16+ transitional epithelial cells. Putative REC4 re-assigned to saccular domain via Frem2/Slc26a7 colocalization; REC1 has high aging DEG burden."
  },
  {
    "type": "cell_identity",
    "id": "utricular_supporting_cell_esc_ssc",
    "action": "create",
    "title": "Utricular Supporting Cell (ESC Tectb+ Cyp26b1+ / SSC Isl1+; Bmp6-Extrastriolar)",
    "cl_id": "CL:0002169",
    "parent": "epithelial_cell",
    "notes": "Extrastriolar SCs (Tectb, Cyp26b1, Olfr1511, Dync1i1, Luzp2; Bmp6 mRNA restricted to extrastriolar region) vs striolar SCs (ISL1 protein-validated, concentrates in striola). ESC prominent in utricular aging DEGs."
  },
  {
    "type": "cell_identity",
    "id": "cochlear_pillar_deiters_cell",
    "action": "create",
    "title": "Cochlear Pillar Cell (Liph+ Fgfr3+) & Deiters' Cell (Klhl14+ Gpc2+)",
    "cl_id": "CL:0002169",
    "parent": "epithelial_cell",
    "notes": "Pillar cells: Liph-specific, Fgfr3+, Bmp6-negative (the only nonsensory epithelial type lacking Bmp6). Deiters' cells: Klhl14-specific, Fgfr3+, Gpc2+, Bmp6-negative. Fgfr3 shared PC/DC marker."
  },
  {
    "type": "cell_identity",
    "id": "cochlear_hensen_phalangeal_sulcus_cell",
    "action": "create",
    "title": "Cochlear Nonsensory Epithelium: Hensen's (Lockd+), Inner Phalangeal/Border (Gpc2+ Cpa6+), Sulcus (Itg9+ Cd44+), Boettcher/Claudius (Rspo2+ Slc26a4+), Reissner's Membrane & Tympanic Border",
    "cl_id": "CL:0002169",
    "parent": "epithelial_cell",
    "notes": "Hensen's: Lockd (primary), Dpysl4, Cobl, Gpc2, Bmp6+. Inner phalangeal/inner border: Gpc2/Cpa6 (Lockd-, Klhl14-), Bmp6+. Inner/outer sulcus: Itg9, Eypc, Cd44, Bmp6+. Boettcher's/Claudius: Rspo2, Otoa, Slc26a4 (age-stable, RNAscope-validated). RMEC1/RMEC2 and TBC1/TBC2 all Bmp6+; RMEC1 has the largest aging DEG scale in cochlea and TBCs also prominent. Bmp6 is a pan-nonsensory epithelial marker absent in MYO7A+ hair cells."
  },
  {
    "type": "cell_identity",
    "id": "inner_ear_macrophage_iba1",
    "action": "create",
    "title": "Inner Ear Resident Macrophage (IBA1+; Stromal, Age-Expanded Proliferative TNFα+ Population)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Xia 2025 snRNA-seq + IF: IBA1+ macrophages increase with age (cochlea mean 2.2 vs 1.0 at 3 mo; utricle 3.3 vs 1.1), predominantly stromal and increasingly epithelial with mature branching morphology; EdU+/IBA1+ cells indicate in-situ proliferation/migration. Age pseudotime up-genes: Il6st, Tnfaip6, Fgf13, Tnfsf8, Il27, Vegfc, Tnfsf13os, Ifnk, Fgf11 (cochlea), Fgf13/Traf3ip3/Tnfsf8/Tnf/Ccl5/Il27 (utricle). TNFα is the principal macrophage cytokine proposed to drive hair cell degeneration; shared pathways = DNA damage response, ribosome biogenesis, NF-kB, cytokine production, ROS response, chemotaxis."
  },
  {
    "type": "feature",
    "id": "rbm25_splicing_hair_cell_aging_axis",
    "action": "create",
    "title": "RBM25 RNA-Splicing Axis of Hair Cell Aging (U-rich CDS Binding; 15-Gene Shared Cochlear IHC / Utricular Type II HC1 Signature)",
    "cl_id": null,
    "parent": null,
    "notes": "RBM25 (spliceosome factor, with Luc7l3/Prpf4b/Srrm1 enriched in 12-mo cochlear IHCs) accumulates with age in HCs (IF intensity cochlea 25->56->47; utricle 24->38->46). RIP-seq: binding predominantly mRNA CDS 59.6%, 3'UTR 13.7%, 5'UTR 13.2%, stop 9.3%, start 4.1%; U-rich consensus motifs; exon-level binding validated at Ptgds and Rgs11. Venn: 304 RBM25-bound genes ∩ 198 cochlear IHC DEGs ∩ 908 utricular Type II HC1 DEGs = 15 shared genes (Ptgds, Mybpc1, Cntfr, Srsf5, Calm1, Igf2bp2, Brd9, Rgs11, Apoe, Eef2, Rpl37a, Ncl, Clu, Rpl18a, Fau). Organoid shRNA KD ranked rescue of TNFα-induced SA-beta-gal: Rbm25 (~22) > Luc7l3 (~35) > Prpf4b (~60) > Srrm1 (~65) vs shNC+TNFα (~75); shRbm25 also lowers γ-H2AX, MitoSOX, cleaved caspase-3. LPS elevates RBM25. Candidate therapeutic target for ARHL; no in vivo validation yet."
  },
  {
    "type": "feature",
    "id": "inner_ear_hair_cell_aging_gene_modules",
    "action": "create",
    "title": "Hair Cell Aging Gene Modules (Ribosome/Splicing Rise-vs-Continuous; Stereocilium/Synapse Decline; Ion-Homeostasis Up)",
    "cl_id": null,
    "parent": null,
    "notes": "Cochlear 4 modules: (1) constantly up = intracellular Na+ homeostasis, Ca2+ signaling, L-glutamate transport, sarcoplasmic reticulum (abnormal ion channels); (2) up at 12 mo then down = cytosolic ribosome (p=1.77e-43), RNA splicing, mRNA/rRNA processing, translational elongation; (3) progressively down in IHC = stereocilium, synaptic vesicle, glutamatergic synapse, focal adhesion, inner-ear HC differentiation; (4) dendrite extension/neurotrophin-TRK/Rac/CaM-kinase. Utricular Type II HC1 modules: continuous ribosome/RNA splicing/protein folding (401 genes, p=6.35e-70) vs transient (133 genes) vs declining glutamatergic synapse/postsynaptic density/stereocilium (p=2.33e-15) vs cilium assembly. Key organ difference: splicing/ribosome module rises continuously in vestibular HC but is short-lived in cochlear HC. Only Otos is up in all six HC types; Apod only in early aging; shared down >=3 types: Ucam, Slc26a5, Ocm, Cdh23, Atp2a3."
  },
  {
    "type": "feature",
    "id": "inner_ear_inflammaging_shared_signature",
    "action": "create",
    "title": "Inner Ear Inflammaging Signature (Shared Cochlea/Utricle; TNFα-Cytokine Macrophage Module, Shared Aging Up/Down Gene Sets)",
    "cl_id": null,
    "parent": null,
    "notes": "Whole inner-ear bulk RNA-seq: 542 up / 141 down persistent aging DEGs (HC markers Cdh23/Ocm/Atp2a3 down; Hspb1/Hsp1a1 + immune genes up; GO immune system process, phagocytosis/engulfment, IL-6/TNF production, IFN-beta/gamma response). Shared cochlea-utricle up at 12 mo (15 genes: Ptgds, Apoe, Atp1a2, Otos, Apod, Rplp1, Hsp90aa1/ab1, Rpl13, Tcf25, Tpt1); down at 24 mo (26 genes incl. Gpc6, Cdh18, Lsamp, Msi2, Rora, Grip1, Foxp1, Syn3, Ptprt, Txnip); up at 24 mo (12 genes incl. Atp1a2, Slc1a3, Camk1d, Ddx60, Cdk8, Cntfr, Gabra2). Shared up across >=3 cell types: Tnfsf8, Ly86, Il33, Il2rb, Hspb1, Hsp1a1, H2aa, Cxcl13, Cxcr1, Cd74, Ccl5, C1qa. Macrophage aging shift: up = positive regulation of cytokine production and mitotic cell-cycle phase transition; down = response to peptide, negative regulation of endocytosis. Apod/Apoe/Ptgds rise then fall; Hsp90aa1 rises-then-falls in cochlea but rises monotonically in utricle."
  },
  {
    "type": "assay",
    "id": "rbm25_rip_seq",
    "action": "create",
    "title": "RBM25 RNA Immunoprecipitation Sequencing (RIP-seq) with Exon-Level Binding Validation",
    "cl_id": null,
    "parent": null,
    "notes": "RBM25 RIP-seq in inner-ear context (Xia 2025): binding predominantly mRNA CDS (59.6%), 3'UTR (13.7%), 5'UTR (13.2%), stop codon (9.3%), start codon (4.1%); U-rich consensus motif enrichment (p=7.5e-6, 8.2e-6); 304 bound genes enriched for ECM organization, mRNA processing, RNA splicing, apoptosis regulation, protein phosphorylation, spliceosome subcomplexes. Direct binding peaks validated at Ptgds exons 2-4 and Rgs11 exons 5-7."
  },
  {
    "type": "assay",
    "id": "inner_ear_organoid_shrna_perturbation",
    "action": "create",
    "title": "Inner Ear Organoid Lentiviral shRNA Knockdown Assay (Rbm25/Luc7l3/Prpf4b/Srrm1; TNFα/LPS Challenge with SA-beta-gal, γH2AX, MitoSOX, Cleaved Caspase-3 Readouts)",
    "cl_id": null,
    "parent": null,
    "notes": "Xia 2025 vestibular-like inner-ear organoid model transcriptomically concordant with in vivo inner ear; lentiviral shRNA KD of Rbm25, Luc7l3, Prpf4b, Srrm1 under TNFα challenge. Readouts: SA-beta-gal (senescence), γ-H2AX (DNA damage), MitoSOX (oxidative stress), cleaved caspase-3 (apoptosis), MYO7A (HC identity). shRbm25 gave strongest rescue (median ~22 vs shNC+TNFα ~75). LPS also elevates RBM25 in cochlear HCs. In vitro only — no in vivo Rbm25 or causal macrophage perturbation performed."
  }
]
```