# Human Fetal Lung Cell Atlas (He et al., 2022) — Dossier

## 1. Study Scope & Experimental Design

He et al. (2022, *Cell*) present a multiomic human fetal lung atlas spanning **5–22 post-conception weeks (pcw)**, integrating scRNA-seq (~71,752 cells), scATAC-seq (~100K cells / 67 clusters), 10x Visium spatial transcriptomics, and HCR in situ hybridization / immunofluorescence validation. The atlas resolves **144 cell types/states** across four compartments: epithelial, mesenchymal, endothelial, and erythrocyte/leukocyte.

Sampling is structured to capture both **gestational time** and **proximodistal axis**: deep dissection (proximal vs. distal) at 15, 18, 20, 22 pcw; intact whole lungs at 5, 6, 9, 11 pcw. Age is the dominant driver of clustering (early 5–6, mid 9–11, late 15–22 pcw), but within each window the **proximodistal differentiation gradient** organizes airway epithelium — conceptually, "**space reflects time**."

**Key caveats:**
- PNS cells and chondrocytes are recovered only from 5–6 pcw samples.
- **Ionocytes and tuft cells are absent from scRNA-seq** but detected by HCR in 21–22 pcw proximal cartilage-containing airways (FOXI1+ putative ionocytes in 4/4 lungs; POU2F3+ putative tuft in 2/4) — a critical modality-sensitivity caveat for rare airway lineages.

## 2. Airway Epithelial Progenitors & the Distal–Proximal Gradient

The epithelial compartment is organized as a **tip → stalk → airway progenitor → differentiated airway** axis:

- **Tip cells** (SOX9+, ID2+, ETV5+, TESC+, TPPP3+, STC1+): multipotent bud-tip progenitors, resolvable into early (5–6), mid (9–11), and late (15–22 pcw) states. **Late-tip cells** retain SOX9 but co-express SFTPC/SFTPA with reduced tip markers from 15 pcw — a state **not observed in mouse** — and late-tip organoids preferentially generate mature AT2.
- **Stalk cells**: SOX9^LO/−, PDPN^LO, HOPX^LO; lose FOXP2/SOX9, gain PDPN and AGER (later AQP5).
- **Airway progenitors**: CYTL1^LO/+, PCP4+, SCGB3A^+/LO, CLDN4+; distal SCGB3A2-GFP+ cells are SOX9^LO, CYTL1^HI, SCGB1A1^LO and differentiate into basal, ciliated, and secretory cells in FGF medium.

**Predicted trajectories:** mid-tip → mid-stalk → mid-airway progenitor → secretory or NE; late: late-tip → late-stalk → AT2/AT1, or late airway progenitor → club.

**Regulatory motif enrichment (scATAC):** TEAD (Yap) in mid-stalk; HNF1B in late-tip; ZBTB7A in early-tip/stalk/airway progenitors; NKX2.1 in AT1/AT2; KLF in secretory + AT1/AT2; TP63 in basal.

## 3. Neuroendocrine Cells — Two Subtypes & Transitional States

- **Pulmonary NE**: GRP+, ASCL1+, TCF4/ID motifs, CHGA+, SYP+; precursor states; **A-type SCLC-like** signature.
- **GHRL+ NE**: GHRL+, TTR+, NEUROD1+, RFX6+, NKX2.2+, PROX1+; **N-type SCLC-like** signature; distinct open chromatin at GRP/GHRL loci; NEUROD1/RFX6 motifs.
- **Intermediate NE**: small NEUROG3+ subset co-expressing ASCL1/NEUROD1, a putative transition toward GHRL+ NE.

Earliest differentiated epithelial cells appear by 5 pcw; GRP+ cells sit nearer tips at 11 pcw; both types span airway levels by the oldest samples.

**Organoid TF overexpression (3d, self-renewing medium):**
- ASCL1 → pulmonary NE precursors; NEUROD1 and NEUROG3 → GHRL+ NE precursors; ΔNTP63 → basal-like.
- Autoregulation detected for ASCL1, NEUROD1, NEUROG3, RFX6.
- RFX6, TFAP2A, PAX9, PROX1, NKX2-2 overexpression showed no predicted progression.

**Species divergence:** mouse lacks Ghrl+ NE; adult human GHRL+ cells are rare (possibly within the tuft cluster).

## 4. Secretory, Ciliated, Basal & Proximal Specialized Airway Types

- **Proximal secretory progenitor**: SCGB3A2+, SCGB1A1−, SCGB3A1−/LO, CYTL1+ (9 pcw, peak 11 pcw).
- **Club cells**: SCGB3A2+, SCGB1A1+, SCGB3A1−, SPDEF−, MUC16− (scRNA from 15 pcw; tissue 12 pcw; distal clusters, proximal dispersed).
- **SMG secretory**: LTF+, SCGB3A1+, SPDEF+ (from 15 pcw, submucosal gland ducts).
- **Proximal secretory 1 & 2**: SPDEF+, MUC5B+, SERPINA1+, MUC16+, SCGB3A1+; cartilaginous airways; goblet/mucous-like (from 11 pcw).
- **Proximal secretory 3**: SCGB1A1+, SCGB3A1+, SPDEF−, CYP2F1+, MUC4+, KRT4+, MUC16+ (from 15 pcw).
- **Ciliated**: FOXJ1+, ALOX15+ (from 11 pcw); **deuterosomal** FOXJ1+, CDC20B+; **MUC16+ ciliated** (DNAH+, MUC16^LO) confined to proximal patches.
- **Basal**: TP63+, F3+ (from 9 pcw, proximally enriched); hypothesized to derive from columnar/airway progenitors.
- **Putative transient progenitor**: MUC5AC+, ASCL1+ solitary basal-like non-columnar cells in 9–11 pcw proximal non-cartilaginous airways.

## 5. Alveolar Epithelium

- **AT2**: SFTPC+, SFTPA+, NASPA+, ETV5+, SOX9− (scRNA from 15 pcw, prominent 22 pcw).
- **AT1**: SPOCK2+, SFTPC− (differentiating 18–20 pcw, prominent 21–22 pcw), adjacent to developing air sacs; microvasculature/aerocytes appear ~20–22 pcw.

**Model:** late-tip exits the tip → late-stalk (turning off AT2 markers, gaining PDPN/AGER) → AT1 or AT2 by local signaling — differing from mouse models where AT2/AT1 differentiation is less tip-proximal.

## 6. Mesenchymal Compartment

- **Early fibroblasts** (5–6 pcw): SFRP2+, WNT2+; **mid fibroblasts** (9–11 pcw): WNT2+, FGFR4^LO (promote tip fate); plus an intermediate plasticity state.
- **Adventitial fibroblasts**: SFRP2+, PI16+, SERPINF1+; surround large vessels; ECM/BMP/TGFβ/WNT signaling.
- **Airway fibroblasts**: AGTR2+, S100A4+; adjacent to ASM; TGFβ3, BMP4, FGF7/18, WNT5A to epithelium; physically separate epithelium from WNT2.
- **Alveolar fibroblasts**: WNT2+, FGFR4+, VEGFD+; canonical WNT2 ligand; actin/focal adhesion/morphogenesis genes.
- **Lipofibroblasts not detected** — a notable negative finding.
- **Myofibroblast 1/2/3**: CXCL14+, KCNK17+, CT45A3+ (M1/M2); M2 additionally THBD^HI, PDGFRA+, NOTUM+ (Wnt-responsive LEF1/NOTUM/NKD1; secreted Wnt inhibitor); M3 is CT45A3−, THBD−, C7+, RSPO2+, BMPER+ around air sacs — alveolar myofibroblast precursor.
- **ASM** (from 9 pcw); **vSMC1** (NTRK3+, NTN4+, PLN−) vs **vSMC2** (PLN+, contractile); **pericytes** FAM162B+; distally enriched mesothelium; proximal chondrocytes.

## 7. Endothelial & Hematopoietic Compartments

- **Early (5–6 pcw):** capillary (THY1+, CD24+), GRIA2+ arterial (GJA5+), lymphatic (PROX1+, STAB1+, UCP2^LO) — arterial specified before venous; mid/late capillaries give rise to both arterial and venous.
- **Arterial ECs:** GRIA2+ and DKK2+, SSUH2+ (pseudotime axis); OMD+ arterial EC (GJA5+, PTGIS+, proximal).
- **Venous:** PLVAP+, ACKR3+, HDAC9+ (no clear subclusters).
- **Aerocytes:** CA4^LO, S100A3+ (20–22 pcw).
- **Lymphatic:** PROX1+, STAB1+, UCP2^LO; SCG3+ lymphatic EC (valve-like).
- Systemic/pulmonary circulation ECs are not detected in fetal lung.

**Hematopoietic:** embryonic erythrocytes, HMOX1+ erythroblasts, macrophages, and ILC progenitors early; after 11 pcw macrophages, ILCs, DC, NK, B, and (immature, largely absent) T cells.

## 8. Signaling Niches (CellPhoneDB, 15–22 pcw)

- **Airway niche** (airway fibroblasts, airway SMC, epithelium): TGFβ3/BMP4; FGF7/18–FGFR2/3; WNT5A–FZD/ROR.
- **Alveolar niche** (alveolar fibroblasts, aerocytes, late capillary, late-tip, AT1, AT2): ALPN–ALPNR (aerocyte–capillary); VEGFA–FLT1/FLT4/KDR; higher canonical WNT2, lower FGF.
- **Adventitial niche** (adventitial fibroblasts, arterial/OMD+ endothelium, vSMC): Notch ligands/receptors; CXCL12–CXCR4.
- **Functional test:** removing canonical WNT while retaining FGF in distal tip organoids yields robust basal, secretory, and ciliated differentiation — confirming WNT as the tip-fate maintenance signal.

## 9. Cross-Cutting Themes & Caveats

1. **Space reflects time** — the proximodistal epithelial gradient recapitulates gestational maturation; distal tip states precede stalk and airway states.
2. **Modality sensitivity for rare lineages** — ionocytes and tuft cells require HCR validation; scRNA-seq under-samples them.
3. **Human-specific states** — late-tip (SOX9+/SFTPC+) and GHRL+ NE lack mouse counterparts.
4. **Mesenchymal niche compartmentalization** — WNT2+ alveolar vs. WNT5A/FGF-secreting airway fibroblasts establish opposing signaling microdomains.
5. **Negative findings** — no fetal lipofibroblasts; no systemic/pulmonary circulation ECs; T cells largely absent.

```json entity-manifest
[
  {"type": "context", "id": "human_fetal_lung_multiomic_atlas_he2022", "action": "create", "title": "Human Fetal Lung Multiomic Atlas (He 2022; 5–22 pcw scRNA + scATAC + Visium + HCR; 144 cell types; proximodistal differentiation gradient)", "cl_id": null, "parent": null, "notes": "New context page for the He 2022 Cell fetal lung atlas; 71,752 scRNA cells, ~100K scATAC cells/67 clusters, Visium, HCR validation; age-stratified 5-6/9-11/15-22 pcw with proximal-distal dissection."},
  {"type": "cell_identity", "id": "fetal_lung_tip_cell_sox9_multipotent", "action": "create", "title": "Fetal Lung Tip Cell — Multipotent Bud-Tip Progenitor (SOX9+ ID2+ ETV5+ TESC+ TPPP3+ STC1+; early 5–6 / mid 9–11 / late 15–22 pcw states)", "cl_id": null, "parent": "epithelial_cell", "notes": "Distal bud-tip multipotent progenitor; late-tip retains SOX9 with SFTPC/SFTPA co-expression from 15 pcw (human-specific, not in mouse); late-tip organoids preferentially generate mature AT2."},
  {"type": "cell_identity", "id": "fetal_lung_stalk_cell_sox9_low_pdpn", "action": "create", "title": "Fetal Lung Stalk Cell (SOX9-LO/− PDPN-LO HOPX-LO; loses FOXP2/SOX9, gains PDPN and AGER, later AQP5)", "cl_id": null, "parent": "epithelial_cell", "notes": "Intermediate state between tip and airway/alveolar fates; TEAD (Yap) motif enriched in mid-stalk; mid-stalk expands into airway progenitor or late-stalk into AT1/AT2."},
  {"type": "cell_identity", "id": "fetal_lung_airway_progenitor_cytl1_pcp4", "action": "create", "title": "Fetal Lung Airway Progenitor (CYTL1-LO/+ PCP4+ SCGB3A+/LO CLDN4+; differentiates into basal, ciliated, secretory in FGF medium)", "cl_id": null, "parent": "epithelial_cell", "notes": "Proximal airway multipotent progenitor; distal SCGB3A2-GFP+ subset SOX9-LO CYTL1-HI SCGB1A1-LO; ZBTB7A motif enriched; source of club/secretory and basal lineages."},
  {"type": "cell_identity", "id": "fetal_pulmonary_neuroendocrine_grp_ascl1", "action": "create", "title": "Pulmonary Neuroendocrine Cell — GRP+ ASCL1+ Subtype (CHGA+ SYP+ TCF4/ID motifs; A-type SCLC-like signature; precursor states)", "cl_id": "CL:0000710", "parent": "epithelial_cell", "notes": "One of the two fetal lung NE subtypes; ASCL1 overexpression in organoids generates pulmonary NE precursors; autoregulation of ASCL1; earliest differentiated epithelial cells from 5 pcw."},
  {"type": "cell_identity", "id": "fetal_pulmonary_neuroendocrine_ghrl_neurod1", "action": "create", "title": "GHRL+ Neuroendocrine Cell — NEUROD1+ RFX6+ NKX2.2+ PROX1+ Subtype (N-type SCLC-like signature; distinct GRP/GHRL open chromatin)", "cl_id": "CL:0000710", "parent": "fetal_pulmonary_neuroendocrine_grp_ascl1", "notes": "Second NE subtype; NEUROD1/NEUROG3 overexpression generates GHRL+ NE precursors; small NEUROG3+ intermediate NE subset is candidate transition; absent in mouse, rare GHRL+ cells in adult human possibly within tuft cluster."},
  {"type": "cell_identity", "id": "fetal_lung_proximal_secretory_goblet_muc5b", "action": "create", "title": "Fetal Proximal Secretory Cells 1/2/3 (SPDEF+ MUC5B+ SERPINA1+ MUC16+ SCGB3A1+; proximal secretory 3 = SCGB1A1+ CYP2F1+ MUC4+ KRT4+ SPDEF−)", "cl_id": "CL:0000160", "parent": "epithelial_cell", "notes": "Cartilaginous-airway secretory/goblet-like cells from 11 pcw; proximal secretory 1/2 vs 3 differ in SPDEF and SCGB3A2; SMG secretory (LTF+ SCGB3A1+ SPDEF+) from 15 pcw in submucosal gland ducts."},
  {"type": "cell_identity", "id": "fetal_alveolar_type1_spock2_transitional", "action": "create", "title": "Fetal Alveolar Type 1 Cell (SPOCK2+ SFTPC−; differentiating 18–20 pcw, prominent 21–22 pcw, adjacent to developing air sacs)", "cl_id": "CL:0002062", "parent": "at2_quiescent_wif1_hhip", "notes": "AT1 emerges from late-stalk losing SFTPC and gaining PDPN/AGER; AT2 (SFTPC+ SFTPA+ NASPA+ ETV5+ SOX9−) from 15 pcw; microvasculature/aerocytes appear ~20–22 pcw."},
  {"type": "cell_identity", "id": "fetal_lung_alveolar_fibroblast_wnt2_fgfr4", "action": "create", "title": "Fetal Alveolar Fibroblast (WNT2+ FGFR4+ VEGFD+; canonical WNT2 ligand; surrounds tips/microvasculature and stalk)", "cl_id": "CL:0000057", "parent": "alveolar_fibroblast_spint2_gpc3", "notes": "Fetal lung alveolar fibroblast counterpart; WNT2 is the canonical distal tip-maintaining ligand; alveolar niche communicates with aerocytes/capillaries via VEGFA-FLT1/FLT4/KDR and ALPN-ALPNR."},
  {"type": "cell_identity", "id": "fetal_lung_myofibroblast_notum_wnt_inhibitor", "action": "create", "title": "Fetal Lung Myofibroblast 2 (CXCL14+ KCNK17+ CT45A3+ THBD-HI PDGFRA+ NOTUM+; Wnt-responsive LEF1/NOTUM/NKD1, secreted Wnt inhibitor)", "cl_id": "CL:0000186", "parent": "fibroblast", "notes": "Myofibroblast 1 (THBD-LO) / 2 (THBD-HI NOTUM+) / 3 (CT45A3− THBD− C7+ RSPO2+ BMPER+, air-sac alveolar myofibroblast precursor); myofibroblast 3 from 15 pcw around developing air sacs."},
  {"type": "cell_identity", "id": "fetal_lung_airway_fibroblast_agtr2_s100a4", "action": "create", "title": "Fetal Airway Fibroblast (AGTR2+ S100A4+; adjacent to ASM; sends TGFβ3/BMP4/FGF7/18/WNT5A to epithelium; physical barrier excluding WNT2)", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "Airway niche signal source establishing a WNT5A/FGF microdomain physically separated from distal WNT2 niche; adventitial fibroblasts (SFRP2+ PI16+ SERPINF1+) surround large vessels."},
  {"type": "cell_identity", "id": "fetal_lung_aerocyte_ca4_low_s100a3", "action": "create", "title": "Fetal Lung Aerocyte (CA4-LO S100A3+; alveolar capillary specialized EC; appears 20–22 pcw; ALPN ligand to ALPNR on capillary)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Late-appearing alveolar capillary EC specialized for gas exchange; paired with late capillary ECs via ALPN-ALPNR and VEGFA-FLT1/FLT4/KDR signaling."},
  {"type": "cell_identity", "id": "fetal_arterial_ec_gria2_omd_dkk2", "action": "create", "title": "Fetal Arterial Endothelial Subtypes (GRIA2+ GJA5+ / DKK2+ SSUH2+ pseudotime axis / OMD+ PTGIS+ proximal)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Arterial specification precedes venous; OMD+ arterial EC is proximal lung; arterial/OMD+ EC signals Notch and CXCL12-CXCR4 in the adventitial niche."},
  {"type": "cell_identity", "id": "fetal_lung_proximal_basal_tp63_f3", "action": "create", "title": "Fetal Airway Basal Cell (TP63+ F3+; from 9 pcw, proximally enriched; hypothesized to derive from columnar/airway progenitor)", "cl_id": "CL:0002327", "parent": "basal_cell_proximal_airway", "notes": "Fetal counterpart to adult proximal airway basal; TP63 motif in scATAC; ΔNTP63 organoid overexpression yields basal-like cells."},
  {"type": "feature", "id": "fetal_lung_proximodistal_space_reflects_time_axis", "action": "create", "title": "Proximodistal Differentiation Gradient — 'Space Reflects Time' (tip → stalk → airway progenitor → differentiated airway/alveolar; age-stratified 5–6/9–11/15–22 pcw)", "cl_id": null, "parent": null, "notes": "The organizing principle of the He 2022 fetal lung atlas: proximodistal spatial axis mirrors developmental timing; WNT2 (alveolar) vs WNT5A/FGF (airway) microdomains segregate fates; removing canonical WNT while retaining FGF in distal tip organoids yields basal/secretory/ciliated differentiation."}
]
```