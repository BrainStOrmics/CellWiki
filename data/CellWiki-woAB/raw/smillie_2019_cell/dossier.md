# Smillie et al. 2019 — Intra- and Inter-cellular Rewiring of the Human Colon during Ulcerative Colitis

## Study & Atlas Overview

- **Design**: Droplet scRNA-seq of **366,650 cells** from **68 colonoscopic biopsies** (~2.4 mm² each) of **18 ulcerative colitis (UC)** patients and **12 healthy (HP)** individuals, collected in two phases (training: 115,517 cells / 34 biopsies / 7 UC + 10 HP; test: 251,133 cells / 34 biopsies / 11 UC + 2 HP).
- **Paired-state sampling**: UC patients contributed endoscopically **non-inflamed** (adjacent normal) and **inflamed/ulcerated** biopsies; HP subjects contributed two location-matched biopsies 1–2 cm apart; 3 UC patients had replicate biopsies of both states.
- **Fractions**: epithelial (EPI) and lamina propria (LP) sorted separately.
- **Taxonomy**: **51 subsets** — 15 epithelial, 8 fibroblast, 4 endothelial, 1 glial, 7 myeloid, 4 B, 10 T (CD4 Tconv, Treg, CD8+, γδ), 1 ILC, 1 NK.
  - Sub-clustering was generally uninformative *except*: **IgA+ vs IgG+ plasma cells**, and **Tregs co-expressing TNFRSF4/OX40 + TNFRSF18/GITR** (activated vs resting).
  - **Missing populations**: submucosal enteric neurons (require snRNA-seq), plasmacytoid DCs, neutrophils.
- **Validation**: in situ hybridization (RNAscope-type) for most key findings; **human colon spheroid** IL-22 stimulation.

## Epithelial Subsets

- 15 subsets ordered along the **ISC → mature differentiation trajectory** (Haber 2017 framework).
- **BEST4+ enterocytes**: transcriptionally distinct absorptive subset enriched for **pH sensing / electrolyte balance** — `OTOP2`, `OTOP3`, `CA7` (bicarbonate formation), `BEST4` (putative bicarbonate export); ~1% of ileal epithelium in 2 Crohn's disease patients (11,473 cells); validated in situ; **autocrine MST1** signalling.
- **Microfold (M)-like cells**: rare in health, **expand 17-fold** with inflammation (in situ validated); high `CCL20`, `CCL23`; **highest enrichment of IBD GWAS risk genes** (`NR5A2`, `CCL20`, `JAK2`); largest risk-gene module (enriched endocytosis + Th17 differentiation, q<10⁻³); central network hub; `CCL20` correlated with Treg frequency.
- **Immature goblet cells**: enriched for `ITLN1` (brush-border lipid-raft protein); goblet progenitors reduced in inflammation with unchanged mature goblet frequency.
- **Enterocytes**: `HNF4A`-enriched; `IL18` upregulated in inflammation and correlated with Treg proportion and `IL18R1+` Tregs (ρ=0.68); `IL22RA1+` enterocytes correlate with `IL22` from **CD4+ activated Foshi T cells** (ρ=0.55).
- **Disease-state DE** (antimicrobial/antioxidant defense, mucin biosynthesis, MHC-II machinery validated in situ): kynurenine pathway induction, `GPR35` risk gene, purine metabolism (`XDH`/`URAD`), **OXPHOS → glycolysis shift**, HIF1 pathways, arginine biosynthesis (`NOS2`/`ASS1`); **down** BCAA degradation incl. `AUH` (risk gene), butyrate/propionate β-oxidation; **up** dietary fatty-acid (α-linoleic) metabolism.

## Stromal & Endothelial Subsets

- **Fibroblast crypt–villus positional axis**: crypt-like = `WNT2B`, `WNT4`, `DKK3`; villus-like = `BMP4`, `BMP5`, `WNT5A/B`. Telocyte markers (`FOXL1`, `DKK3`, `WNT5B`) distributed broadly across subsets.
- **RSPO3+ fibroblasts** (subset of WNT2B+): ISC niche support via **RSPO3–LGR5**; harbour chemokines recruiting immune cells to the niche; enriched poor-CRC-prognosis genes; in situ validated.
- **Inflammatory-associated fibroblasts (IAFs)**: expand **189-fold** in inflamed tissue of some patients (>1% of LP cells); `IL11`, `IL24`, `IL13RA2`, `OSMR`, `FAP`, `TWIST1`, `WNT2` (CAF-like) with `WNT2B+`/`WNT5B+` sub-states; signature correlates with TCGA CRC bulk (ρ=0.67 vs 0.33 controls, p<10⁻¹⁰); **strongest anti-TNF resistance enrichment** — top genes `IL13RA2`, `TNFRSF11B`, `IL11` are IAF-restricted; enriched pre-treatment in anti-TNF non-responders (bulk deconvolution, 20R vs 27NR).
- **Endothelial**: vascularization-supporting changes; `NKX2-3` in microvascular cells; **TNFSF10 autocrine** signal in post-capillary venules. **Pericytes** receptive to `PDGFD`.

## Immune Subsets & Rewiring

- Increased in UC: **mast cells, CD8+IL-17+ T cells, Tregs**.
- **B lineage shift**: plasma → follicular B cells (in situ); decreased IgA+/IgG+ plasma ratio indicating **class switching**; IgG class-switching/affinity-maturation gene upregulation.
- **CD8+IL-17+ T cells**: strongest `IL17A` induction across both disease states; **66% co-express CD4** (CD4+CD8+IL-17+ cells largely uncharacterised); activate cytotoxic programs + Th17 pathogenicity genes (`RBPJ`, `IL23R`). `TNF` baseline highest in CD8+ LP and activated CD4+ Foshi T cells.
- **Tregs**: expand; TNF rises from 1% of total TNF (healthy) to **>14% in inflammation** (second only to activated CD4 T cells); TNF+ Tregs retain FOXP3, CTLA4, IL10.
- **Broad T-cell co-stimulatory/co-inhibitory checkpoint induction**. **Myeloid**: inflammatory monocytes and DC2s express `OSM` (receptor `OSMR` on IAFs) and are enriched for anti-TNF resistance signature. **Macrophages**: `PRKCB` meta-module (`GPR65`, `ADCY7`, `PTGER4`, `PTPRC`, `SH2B3`) → cAMP-signalling activation.
- **Cell–cell interaction rewiring** (Ramilowski receptor–ligand network): healthy = distinct compartmentalisation, enriched **DC1–T cell** interactions; non-inflamed = **epithelial–fibroblast / epithelial–T cell** (p<10⁻⁴); inflamed = **B–T cell and macrophage–CD8+IL-17+ T cell** (p<10⁻⁴). Hubs: **M-like cells, IAFs, inflammatory monocytes**. Ligand↔receptor+ subset correlations: IL18→Tregs; IL22→enterocytes; CXCL12→B cells; PDGFD→pericytes; OSM→IAFs; autocrine MST1 and TNFSF10. **LASSO circuit model** explains CD8+IL-17+ T-cell proportions. **Spheroid IL-22** induces enterocyte-enriched program vs ISCs (p<10⁻¹⁰).

## Genetics

- **151 IBD/UC risk loci → 346 candidate genes → 57 GWAS-implicated risk genes**; 29 enriched in specific lineages, 36 DE in disease.
- **10 single-cell gene meta-modules** covering >50% of GWAS-implicated risk genes (empirical q<0.05); `C1orf106` module in healthy epithelium enriched for tight junction (q<10⁻⁶) and adherens junction (q<10⁻²) genes.
- **Causal gene nomination across 20 multi-gene loci**: null = 33%; highest-expresser = 55% (p=0.03); **largest co-expression module = 63% (p=0.001)**; DE coefficient did not outperform null.
- Recovered `HNF4A`, `IFIH1`, `GPR35`; failed for `RNF186`; nominated 53 non-GWAS genes incl. `RORC`, `ITGAV`, `SMURF1`.

## Caveats

- **Non-inflamed and inflamed UC tissue show similar DE signatures** despite endoscopic difference → transcriptional UC signature may precede or outlast overt inflammation.
- Ambient RNA contamination corrected in DE modelling; DE model = cell subset + disease state (healthy/non-inflamed/inflamed) + technical covariates; both compositional and univariate proportion tests used; 239 KEGG pathway mapping.
- Anti-TNF signatures derive from bulk meta-analysis of 60 responders vs 57 non-responders.
- **Limitations**: risk genes may be lowly expressed, active in unprofiled cells/tissues, not co-expressed, or multiple causal genes per locus.

```json entity-manifest
[
  {
    "type": "context",
    "id": "smillie2019_ulcerative_colitis_colon_atlas",
    "action": "create",
    "title": "Human Colon Ulcerative Colitis scRNA-seq Atlas (Smillie 2019; 366,650 cells, 68 biopsies, 30 donors, paired non-inflamed/inflamed)",
    "cl_id": null,
    "parent": null,
    "notes": "EPI + LP fractions; 51 subsets; UC non-inflamed vs inflamed paired; HP location-matched pairs; training/test split."
  },
  {
    "type": "cell_identity",
    "id": "colon_best4_enterocyte_otop2_otop3_ca7",
    "action": "create",
    "title": "BEST4+ OTOP2+ OTOP3+ CA7+ Enterocyte (pH-sensing / bicarbonate-balance absorptive subset; autosomal MST1 signaling)",
    "cl_id": "CL:0000584",
    "parent": "intestinal_enterocyte",
    "notes": "Distinct from other enterocytes; OTOP2/OTOP3/CA7/BEST4; ~1% of ileal epithelium in 2 Crohn's patients; in situ validated."
  },
  {
    "type": "cell_identity",
    "id": "colon_m_like_cell_ccL20_ccL23_ibd_risk_hub",
    "action": "create",
    "title": "Colonic Microfold (M)-like Cell — Inflammation-Expanded (17-fold), CCL20+ CCL23+, Highest IBD GWAS Risk-Gene Enrichment, Network Hub",
    "cl_id": "CL:0000682",
    "parent": "intestinal_microfold_cell",
    "notes": "Rare in health, expands 17x in UC; largest IBD risk-gene module (endocytosis + Th17 differentiation); JAK2 meta-module (CCL20, PTGER4, SH2B3, AHR); CCL20 correlates with Treg frequency."
  },
  {
    "type": "cell_identity",
    "id": "colon_fibroblast_rspo3_isc_niche_wnt2b",
    "action": "create",
    "title": "RSPO3+ WNT2B+ Crypt-Niche Fibroblast (ISC support via RSPO3-LGR5; immune-recruiting chemokines; poor-CRC-prognosis genes)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Subset of WNT2B+ fibroblasts; crypt-like WNT/BMP positional program (WNT2B/WNT4/DKK3 vs BMP4/BMP5/WNT5A/B); validated in situ."
  },
  {
    "type": "cell_identity",
    "id": "colon_fibroblast_iaf_il11_il13ra2_osmr",
    "action": "create",
    "title": "Inflammatory-Associated Fibroblast (IAF; IL11+ IL24+ IL13RA2+ OSMR+ FAP+ TWIST1+ WNT2+; 189-fold UC expansion; anti-TNF resistance source)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "CAF-like; WNT2B+ and WNT5B+ sub-states; TCGA CRC bulk correlation rho=0.67; strongest anti-TNF-resistance enrichment; top genes IL13RA2/TNFRSF11B/IL11 IAF-restricted; central interactome hub."
  },
  {
    "type": "cell_identity",
    "id": "colon_cd8_il17_t_cell_cd4_coexpressing",
    "action": "create",
    "title": "CD8+ IL-17+ T Cell (IL17A-highest induction in UC; 66% CD4-co-expressing; cytotoxic + RBPJ/IL23R Th17 pathogenicity program)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "Expanded proportion in UC; strongest IL17A upregulation across non-inflamed and inflamed; largest macrophage-CD8+IL-17+ interaction module in inflamed tissue."
  },
  {
    "type": "cell_identity",
    "id": "colon_follicular_b_cell_uc_expansion",
    "action": "create",
    "title": "Colonic Follicular (FO) B Cell — UC-Expanded While Plasma Cells Contract (IgG class-switching induction)",
    "cl_id": "CL:0000787",
    "parent": "b_cell",
    "notes": "B lineage shift plasma -> FO B validated in situ; decreased IgA+/IgG+ plasma-cell ratio; upregulated IgG class switching and affinity maturation genes."
  },
  {
    "type": "cell_identity",
    "id": "colon_treg_tnf_producing_uc",
    "action": "create",
    "title": "TNF+ Activated Colonic Treg (1% -> >14% of total colonic TNF in UC; retains FOXP3/CTLA4/IL10)",
    "cl_id": "CL:0000815",
    "parent": "cd4_treg",
    "notes": "Second-largest TNF source after activated CD4+ Foshi T cells; co-expresses TNFRSF4/TNFRSF18 activated state; in situ validated."
  },
  {
    "type": "cell_identity",
    "id": "colon_microvascular_ec_nkx2_3",
    "action": "create",
    "title": "Colonic Microvascular Endothelial Cell (NKX2-3-enriched risk locus; post-capillary venule TNFSF10 autocrine)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "One of 4 colonic EC subsets; vascularization-supporting changes in UC; NKX2-3 is a hematopoietic risk gene enriched here."
  },
  {
    "type": "cell_identity",
    "id": "colon_dc2_inflammatory_osm_antitnf_resistance",
    "action": "create",
    "title": "Colonic Inflammatory Monocyte / DC2 — OSM+ Hyper-Responsive Myeloid (OSMR+ fibroblast axis; anti-TNF resistance signature)",
    "cl_id": "CL:0000990",
    "parent": "monocyte",
    "notes": "Shares OSM->OSMR signalling with IAFs; enriched for anti-TNF resistance signature; inflammatory monocyte is a central interactome hub."
  },
  {
    "type": "feature",
    "id": "uc_non_inflamed_inflamed_transcriptional_equivalence",
    "action": "create",
    "title": "Non-inflamed vs Inflamed UC Transcriptional Equivalence (disease signature precedes or persists beyond endoscopic inflammation)",
    "cl_id": null,
    "parent": null,
    "notes": "Similar DE signatures despite endoscopic difference -> UC signature may precede inflammation or persist after resolution; DE model includes cell subset, disease state, technical covariates with ambient RNA correction."
  },
  {
    "type": "feature",
    "id": "ibd_gwas_single_cell_coexpression_module_causal_gene_nomination",
    "action": "create",
    "title": "Single-Cell Co-Expression Module Causal-Gene Nomination for Multi-Gene IBD Loci (63% accuracy, p=0.001; beats highest-expresser 55% and null 33%)",
    "cl_id": null,
    "parent": null,
    "notes": "151 IBD/UC loci, 346 candidates, 57 GWAS-implicated risk genes; 10 meta-modules covering >50%; C1orf106 module enriched tight/adherens junction genes; DE coefficient did not outperform null."
  },
  {
    "type": "feature",
    "id": "colonic_receptor_ligand_compartment_rewiring_uc",
    "action": "create",
    "title": "UC Receptor-Ligand Compartment Rewiring (healthy DC1-T; non-inflamed epithelial-fibroblast/T; inflamed B-T and macrophage-CD8+IL-17+)",
    "cl_id": null,
    "parent": null,
    "notes": "Ramilowski network; hubs = M-like cells, IAFs, inflammatory monocytes; validated ligand-receptor correlations: IL18->Tregs, IL22->enterocytes, CXCL12->B cells, PDGFD->pericytes, OSM->IAFs; LASSO circuit model; spheroid IL-22 induction (p<1e-10)."
  },
  {
    "type": "assay",
    "id": "colon_biopsy_epi_lp_fractionated_10x_scrna_smillie2019",
    "action": "create",
    "title": "Human Colonoscopic Biopsy EPI/LP-Fractionated 10x 3' scRNA-seq Workflow (paired non-inflamed/inflamed, ambient-RNA-corrected DE model, spheroid validation)",
    "cl_id": null,
    "parent": null,
    "notes": "68 biopsies ~2.4 mm2, 366,650 cells, 18 UC + 12 HP, training/test phase split; compositional + univariate proportion tests; 239 KEGG pathway mapping; RNAscope-type in situ validation."
  }
]
```