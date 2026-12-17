# Dossier — Haber et al. 2017, *Nature*: A Single-Cell Survey of the Small Intestinal Epithelium

## 1. Study Scope & Dataset Architecture

| Item | Value |
|---|---|
| Total IEC profiles | **53,193** single epithelial cells (all arms combined) |
| Primary droplet survey (Fig. 1) | **7,216 cells, n = 6 C57BL/6J mice**, 7–10 wk, SPF |
| Regional dataset (Fig. 2) | **11,665 cells** from duodenum / jejunum / ileum (n = 2 mice); 8,988 cells used in diffusion-map trajectory analysis |
| Enteroendocrine sub-analysis (Fig. 3) | **533 EECs** (553 pre-doublet, n = 8 mice) |
| Tuft sub-analysis (Fig. 4) | **166 tuft cells** (n = 6 mice), re-clustered |
| M-cell arm (Fig. 5) | **5,434 organoid epithelial cells** (n = 4 pooled wells; 384 RANKL-induced M cells) + **4,700 FAE cells** (n = 5 mice) with an **18-cell** in vivo M cluster |
| Infection arm (Fig. 6) | Control n = 4; *Salmonella enterica* SL1344 (48 h) n = 2; *Heligmosomoides polygyrus* day 3 n = 2, day 10 n = 2 |
| Large-cell-enriched sort | **10,396 cells** (1,449 Paneth = 13.9%) vs 3.6% in standard sorts |
| Full-length validation | modified **SMART-Seq2**, **1,522 cells** (n = 8 mice); CD24a⁺-sorted tuft 102 cells |
| Assays | droplet 3′ scRNA-seq (10X/GemCode), plate-based full-length SMART-Seq2, bulk SMART-Seq2, smFISH/RNAscope, IFA, qPCR, organoid culture, FACS |
| Mice | WT C57BL/6J, Lgr5-EGFP-IRES-CreERT2, **Gfi1b-eGFP** knock-in |
| Statistics | Negative-binomial sampling model; cell types >0.75% prevalence detectable at 99% confidence; Wald tests on per-mouse frequencies; FDR thresholds reported per analysis |

**Sampling caveats (explicit):** crypt-enriched dissociation due to anoikis of post-mitotic mature enterocytes; Paneth cell loss unless large-cell sorting (SSC/FSC + CD24⁺/c-Kit⁺); lenient CD45⁺ gating for Tuft-2 yielded T-cell contamination removed post hoc; 16 EEC doublets (Chga/Chgb⁺ Lyz1/Defa5/Defa22⁺) removed; M-cell signature relies on Fisher-combined p across in vitro/in vivo; regional and infection analyses rest on n = 2 mice per arm; jejunal enterocytes span proximal/distal; regional stem markers are inferential (foreshadowing, not lineage-traced).

---

## 2. Cell-Identity Inventory (Homeostasis)

### 2.1 Absorptive lineage — Enterocytes
- **7 droplet clusters = maturation stages**: stem → progenitor → immature → mature enterocyte along diffusion map DC-1/DC-3.
- **Proximal (duodenum/jejunum) vs distal (ileum) mature enterocytes** are transcriptionally distinct (1,041 cells, FDR < 0.05). Validated by smFISH: **Lct** (proximal), **Fabp6** (distal); jejunum is the midpoint (mixing).
- **Region-associated TFs**: known Gata4, Nr1h4; **novel Creb3l3, Jund, Osr2, Nr1i3**. Absorptive-lineage regulators: known Sox4; **novel Batf2, Mxd3, Foxm1**.
- Regional identity is *set at the ISC*: proximal ISC marker **Gkn3**, distal ISC marker **Bex1** (diffusion-map separation, Extended Data 4f); ISCs in the regional dataset foreshadow their regional enterocyte fate.

### 2.2 Intestinal stem cells & transit-amplifying
- Lgr5-EGFP-high = stem; GFP-low = TA. Pan-ISC marker **Lgr5**.
- Stem → progenitor → immature → mature enterocyte pseudolineage (DC-1/DC-3).

### 2.3 Goblet cells
- Single cluster; **Klf4** (canonical goblet regulator); RELMβ (**Retnlb**) protein secretion shown by IFA.
- Induced anti-parasitic program under *H. polygyrus*: **Retnlb, Wars, Pnlipr2** (FDR < 1×10⁻⁵).

### 2.4 Paneth cells — two regionally distinct subsets
- **Paneth-1** markers enriched in ileum (11/11); **Paneth-2** markers enriched in duodenum/jejunum (7/10; FDR < 0.05).
- **Novel marker Mptx2** (mucosal pentraxin; smFISH-validated, no regional specificity; co-localizes with Lyz1 at crypt base) and **Mptx1** (full-length, FDR < 0.001); **TF Klf15**.
- Distinct α-defensin (**Defa**) panels per subset.

### 2.5 Enteroendocrine cells (EECs) — revised taxonomy
- 533 EECs → **12 clusters**: **4 EEC precursors** (Neurog3, Neurod1, Sox4; Prog-A = Ghrl⁺; early/mid/late ordered by decreasing stem genes Slc12a2, Ascl2, Axin2 and increasing Neurod1/Neurod2/Neurog3) + **8 mature subsets**.
- Hormone-based S/I/L/K taxonomy is **not supported**: canonical hormones span multiple clusters (**Sct** in all mature subsets; **Cck** in 5 subsets).
- Subset-specific hormones: **Gal → SILA**; **Nts → SIN**; **Nucb2** (Nesfatin-1) → SA; **Iapp/Sst → SAKD**; **Ghrl/Gcg → SILA** (proximal-enriched, FDR < 0.25); **Pyy → SIL-P, SIK-P** (ileal, FDR < 0.1). **SILA** is Cck⁺/Ghrl⁺/Gcg⁺ triple-positive (smFISH).
- **Two enterochromaffin subsets**: **EC-Reg4** (Reg4⁺, Afp⁺) vs **EC** (Reg4 barely detectable; Tph1, Tac1) — validated by smFISH of Reg4/Tph1 with ChgA.
- **GPCR chemosensing map**: Ffar1 highest in SIN and Cck⁺ subsets; Ffar4 highest in GIP subsets (SIK, SIK-P); Gpr119 highest in SILA; Ffar2 in progenitors and EC, absent in GIP cells; EECs enrich >10 GPCRs each including **Gpbar1** (bile-acid receptor).

### 2.6 Tuft cells — two mature subsets
- 166 cells → progenitors (early, late) + **Tuft-1** and **Tuft-2** (signatures FDR < 0.01 in *both* droplet and full-length data).
- **Tuft-1**: neuronal-development signature. **Tuft-2**: immune-related signature.
- **Tuft-2 uniquely expresses TSLP** (FDR < 0.1; smFISH + qPCR validated) and **Ptprc (CD45)** — the first reported **non-haematopoietic CD45⁺ cell** (smFISH Ptprc/DCLK1; IFA DCLK1/Gfi1b-GFP/CD45; FACS of Gfi1b-GFP⁺ cells, n = 3 mice, 332 cells). EpCAM⁺/CD45⁺ sorted data show skewed subset proportions (hypergeometric p < 0.05–0.0005).
- Both express **Il25**; neither expresses **Il33**. Both express Th2 cytokine receptors **Il4ra, Il13ra1, Il17rb** (FDR < 0.05).
- Tuft TFs **Klf3, Klf6**; >10 enriched GPCRs including **Drd3**.

### 2.7 Microfold (M) cells — rare, niche-restricted
- Absent from the primary survey (1/7,216 M-signature⁺), recovered from **RANKL-treated organoids** (384/5,434 cells; 0/3/6 d) and **FAE in vivo** (18-cell cluster, p < 10⁻⁴ enrichment; 0.38%).
- Markers: **Tnfaip2 (M-sec)**, **Gp2**; in vivo signature with TFs (FDR < 0.001, Fisher-combined). In vitro signature validated in vivo.

---

## 3. Pathogen Responses (IEC Compositional Rewiring)

### *Salmonella enterica* SL1344 (48 h; 1,770 cells)
- Broad **antimicrobial program across all cell types**: Reg3b, Reg3g; Paneth Mptx2 + AMPs up.
- Enterocyte-intrinsic induced genes (40; 65% *Salmonella*-specific) incl. **Nlrp6**; distal enterocyte **Saa1/Saa2** induction.
- **Composition**: mature enterocytes ↑ 13.1% → 21.7%; TA ↓ 52.9% → 18.3%; stem ↓ 20.7% → 6.4% (FDR < 10⁻¹⁰); Paneth ↑ 1.1% → 2.3% (FDR < 0.01; confirmed in 2,029-cell large-cell-sorted set, n = 4). Stress modules induced in stem cells.

### *Heligmosomoides polygyrus* (d3 = 2,121 cells; d10 = 2,711 cells)
- Goblet expansion; enterocyte reduction; **tuft ↑ 1.9% → 6.3% (d3, FDR < 10⁻⁵) → 8.5% (d10, FDR < 10⁻¹⁰)**.
- **Tuft-2 fraction within tuft ↑ 17.2% → 43.0% (FDR < 0.05)** — TSLP⁺ subset exploits Th2 immunity.
- Goblet-intrinsic anti-parasitic program (Retnlb, Wars, Pnlipr2; IFA RELMβ secretion).
- **62% of induced genes pathogen-specific**; **19% (112/571) shared inflammatory response** across both pathogens; stem-cell stress at day 10.

---

## 4. Niche / Signalling Context
- Secretory cells (EEC, tuft) each carry >10 enriched GPCRs → chemosensory specialization along the luminal interface.
- **Tuft-2 → Th2 feed-forward**: TSLP + IL-25 output with autocrine **Il4ra / Il13ra1 / Il17rb** expression.
- **Regional identity is imprinted at the stem level** (Gkn3 proximal / Bex1 distal ISC) rather than acquired by post-mitotic enterocytes.
- Two opposing pathogen strategies: absorptive/Paneth expansion + stem attrition (*Salmonella*) vs. secretory (goblet/tuft) expansion with Tuft-2 skewing (*H. polygyrus*).

---

## 5. Methodological & Interpretive Caveats (Consolidated)
1. Crypt-enriched dissociation → mature enterocyte under-representation (anoikis).
2. Paneth cell under-recovery (3.6%) unless large-cell sorting (13.9%).
3. Lenient FACS gate for Tuft-2 produced T-cell contamination, removed post hoc.
4. EEC doublet removal (16 Chga/Chgb⁺ Lyz1⁺/Defa⁺ artefacts).
5. M-cell in vivo signature based on n = 18 cells with Fisher-combined inference.
6. Regional (Fig. 2) and infection (Fig. 6) arms rest on n = 2 mice.
7. Jejunum enterocytes occupy an intermediate proximal/distal state.
8. Regional stem markers are inferred, not fate-mapped.
9. Sampling model guarantees detection only for cell types >0.75% prevalence.
10. FAE visualisation used 50-cell down-sampling.

---

## 6. Canonical-Type Mapping to the Existing KB (reuse vs create)
- **Epithelial root** — reuse `epithelial_cell` (CL:0000066) as parent for all IEC types.
- **Enterocyte** — no existing `enterocyte` identity in catalog → **create** (CL:0000584), plus proximal/distal regional states as children.
- **Intestinal stem cell (Lgr5⁺)** — **create** (CL:0002250, intestinal crypt stem cell).
- **Goblet cell** — **create** (CL:0000160, enteric goblet; distinct from existing airway goblet pages).
- **Paneth cell** — **create** (CL:0000150) with Paneth-1/Paneth-2 regional subsets + Mptx2 marker.
- **Enteroendocrine cell** — **create** central page (CL:0000164), plus revised subtype/supertype pages (SILA, SIN/SA/SAKD, SIL-P/SIK-P, EC-Reg4 vs EC) and EEC progenitor page.
- **Tuft cell** — existing KB has **airway** tuft lineage (`airway_tuft_cell`, `airway_tuft1_pou2f3_gng13`, `airway_tuft2_alox5ap_gfi1b_spib`); those are *airway*, not intestinal → **create** gut-specific `intestinal_tuft_cell` lineage + `intestinal_tuft2_tslp_cd45` (immune-like, TSLP⁺ CD45⁺) + `intestinal_tuft1_neuro` children, parented to `epithelial_cell`.
- **Microfold (M) cell** — **create** (CL:0000682).
- **Large-cell Paneth-enriched sort** and **FAE isolation** are distinct *assays*/workflows → create assay pages.
- **Features**: intercellular enterocyte trajectories, EEC hormone-agnostic taxonomy, Tuft-2 CD45⁺ hybrid, pan-cell Reg-family antimicrobial induction, shared-vs-pathogen-specific inflammatory module, Mptx2 mucosal pentraxin marker, negative-binomial detection-power model.

---

```json entity-manifest
[
  {"type": "context", "id": "haber2017_mouse_small_intestinal_epithelium_atlas", "action": "create", "title": "Mouse Small Intestinal Epithelium Single-Cell Atlas (Haber 2017; 53,193 IECs, 6-mouse primary survey 7,216 cells, droplet + SMART-Seq2 + smFISH + organoids + infection arms)", "cl_id": null, "parent": null, "notes": "Primary survey 7,216 cells n=6; regional 11,665 cells (duo/jej/ileum, n=2); EEC 533; tuft 166; organoid 5,434; FAE 4,700; infection Salmonella n=2, H. polygyrus d3/d10 n=2; SMART-Seq2 validation 1,522 cells."},
  {"type": "cell_identity", "id": "intestinal_enterocyte", "action": "create", "title": "Small Intestinal Enterocyte (absorptive; 7 maturation clusters stem→progenitor→immature→mature; regional proximal duodenum/jejunum vs distal ileum signatures; Lct proximal, Fabp6 distal)", "cl_id": "CL:0000584", "parent": "epithelial_cell", "notes": "1,041 cells used for proximal/distal comparison (FDR<0.05); regional TFs Creb3l3, Jund, Osr2, Nr1i3; absorptive regulators Sox4, Batf2, Mxd3, Foxm1; jejunum is proximal/distal midpoint; crypt-enriched isolation biases against mature enterocytes."},
  {"type": "cell_identity", "id": "intestinal_stem_cell_lgr5", "action": "create", "title": "Intestinal Stem Cell (Lgr5-EGFP-high; regional identity imprinted at stem level: Gkn3 proximal vs Bex1 distal)", "cl_id": "CL:0002250", "parent": "epithelial_cell", "notes": "GFP-high=stem, GFP-low=TA; regional ISC markers foreshadow regional enterocyte fate (inferential, diffusion-map separation Extended Data 4f); Lgr5-EGFP-IRES-CreERT2 reporter; stem attrition under Salmonella (20.7%→6.4%, FDR<1e-10) with stress modules."},
  {"type": "cell_identity", "id": "intestinal_goblet_cell", "action": "create", "title": "Intestinal Goblet Cell (Klf4+; RELMβ/Retnlb-secreting; anti-parasitic program Retnlb/Wars/Pnlipr2 under H. polygyrus)", "cl_id": "CL:0000160", "parent": "epithelial_cell", "notes": "Single cluster in homeostasis; expands under helminth infection; RELMβ protein secretion confirmed by IFA; FDR<1e-5 for anti-parasitic program; Clade distinct from airway goblet pages (airway_goblet1_tff2_muc5b / airway_goblet2_lipf_dccp)."},
  {"type": "cell_identity", "id": "intestinal_paneth_cell", "action": "create", "title": "Intestinal Paneth Cell (crypt-base, Lyz1+ Defa α-defensins; novel Mptx2/Mptx1 mucosal pentraxins, Klf15; two regionally distinct subsets Paneth-1 ileum-enriched and Paneth-2 duodenum/jejunum-enriched)", "cl_id": "CL:0000150", "parent": "epithelial_cell", "notes": "13.9% of large-cell-enriched sort (1,449/10,396) vs 3.6% standard sort; Paneth-1 markers ileum-enriched 11/11, Paneth-2 7/10 (FDR<0.05); Mptx2 smFISH-validated co-localising with Lyz1 at crypt base, Mptx1 FDR<0.001; AMPs and Mptx2 induced under Salmonella; Paneth expands 1.1%→2.3% (FDR<0.01)."},
  {"type": "cell_identity", "id": "intestinal_enteroendocrine_cell", "action": "create", "title": "Intestinal Enteroendocrine Cell (EEC; 12 clusters = 4 Neurog3/Neurod1/Sox4 precursors + 8 mature subsets; hormone-based S/I/L/K taxonomy revised — Sct in all mature subsets, Cck in 5)", "cl_id": "CL:0000164", "parent": "epithelial_cell", "notes": "533 EECs (553 pre-doublet, n=8 mice); >10 enriched GPCRs each incl. Gpbar1, Gpr119; regional distribution of subsets differs across duodenum/jejunum/ileum (chi-square; FDR 0.25/0.1/0.01); subtype-enriched genes at FDR<0.01; 16 Chga/Chgb+ Lyz1/Defa+ doublets removed."},
  {"type": "cell_identity", "id": "intestinal_eec_progenitor_neurog3", "action": "create", "title": "EEC Progenitor Pool (Prog-A Ghrl+; Prog-early/mid/late ordered by decreasing stem genes Slc12a2/Ascl2/Axin2 and increasing Neurog3/Neurod1/Neurod2)", "cl_id": "CL:0002495", "parent": "intestinal_enteroendocrine_cell", "notes": "4 precursor clusters out of 12 EEC clusters; Neurog3, Neurod1, Sox4 gene expression defines precursors; Prog-A carries Ghrl; Ffar2 expressed in progenitors (and EC), absent in GIP cells."},
  {"type": "cell_identity", "id": "intestinal_eec_sila_ghrl_gcg_cck", "action": "create", "title": "SILA Enteroendocrine Subset (triple-positive Cck+ Ghrl+ Gcg+; GPR119-high oleoylethanolamide sensor; proximal/duodenum-enriched)", "cl_id": "CL:0000164", "parent": "intestinal_enteroendocrine_cell", "notes": "Novel subset cut across traditional hormone taxonomy; smFISH triple-coexpression validated (inset x5); Ghrl/Gcg proximal enriched FDR<0.25; Gpr119 highest in SILA; Gal marks SILA in the SILA supertype."},
  {"type": "cell_identity", "id": "intestinal_eec_gip_ffar4_sik", "action": "create", "title": "GIP-Expressing EEC Subsets (SIK, SIK-P; Ffar4-high; Pyy in SIK-P ileum-enriched)", "cl_id": "CL:0000164", "parent": "intestinal_enteroendocrine_cell", "notes": "Ffar4 highest in GIP subsets; Ffar2 absent; Pyy marks SIL-P/sIK-P ileum-enriched FDR<0.1; Pyy-expressing ileal subsets separated from duodenal SILA."},
  {"type": "cell_identity", "id": "intestinal_enterochromaffin_cell", "action": "create", "title": "Enterochromaffin Cell (EC; Tph1+ Tac1+, Reg4 barely detectable)", "cl_id": "CL:0000164", "parent": "intestinal_enteroendocrine_cell", "notes": "One of two EC subsets resolved by smFISH Reg4 (green) vs Tph1 (red) with ChgA IFA; Tph1+/Reg4- population; Ffar2 expressed; serotonin lineage."},
  {"type": "cell_identity", "id": "intestinal_enterochromaffin_reg4", "action": "create", "title": "Reg4+ Enterochromaffin Cell (EC-Reg4; Reg4+ Afp+ Tph1+)", "cl_id": "CL:0000164", "parent": "intestinal_enterochromaffin_cell", "notes": "Distinguished from canonical EC by Reg4/Afp expression; validated in situ (smFISH Reg4/Tph1 + ChgA IFA, scale bar 20 um)."},
  {"type": "cell_identity", "id": "intestinal_tuft_cell", "action": "create", "title": "Intestinal Tuft Cell (chemosensory; >10 enriched GPCRs incl. Drd3; Il25+ Il33-; Il4ra/Il13ra1/Il17rb Th2 receptors; TFs Klf3 Klf6; expands under H. polygyrus 1.9%→8.5%)", "cl_id": "CL:0002204", "parent": "epithelial_cell", "notes": "166 droplet tuft cells re-clustered into early/late progenitors + Tuft-1 + Tuft-2; validated in CD24a+-sorted full-length data (102 cells); Il25 expressed in both subsets, Il33 in neither; subset signatures FDR<0.01 in both datasets; gut-specific lineage distinct from airway_tuft_cell."},
  {"type": "cell_identity", "id": "intestinal_tuft2_tslp_cd45_hybrid", "action": "create", "title": "Tuft-2 Cell — Immune-Like TSLP+ CD45(Ptprc)+ Tuft Subtype (first non-haematopoietic CD45+ cell; Th2 cytokine output; enriched in EpCAM+/CD45+ FACS and day-10 helminth infection)", "cl_id": "CL:0002204", "parent": "intestinal_tuft_cell", "notes": "TSLP FDR<0.1 (smFISH + qPCR validated), lower Il25 than Tuft-1; Ptprc/CD45 validated by smFISH (Ptprc/DCLK1), IFA (DCLK1/Gfi1b-GFP/CD45) and FACS of Gfi1b-GFP+ cells (n=3 mice, 332 cells); subset fraction within tuft rises 17.2%→43.0% at day 10 H. polygyrus (FDR<0.05); lenient CD45 gate caused T-cell contamination removed post hoc."},
  {"type": "cell_identity", "id": "intestinal_microfold_cell", "action": "create", "title": "Microfold (M) Cell (RANKL-induced; Tnfaip2/M-sec+ Gp2+; FAE-restricted, 0.38% of FAE; absent from primary survey)", "cl_id": "CL:0000682", "parent": "epithelial_cell", "notes": "384/5,434 organoid cells after 3-6 d RANKL; in vivo FAE cluster of 18 cells p<1e-4 enrichment; in vitro signature validated in vivo (FDR<0.001, Fisher-combined p); rare (<0.75% prevalence so below bulk detection power); GWAS immune-response linkage reported."},
  {"type": "feature", "id": "intestinal_eec_hormone_agnostic_taxonomy", "action": "create", "title": "EEC Hormone-Agnostic Taxonomy Revision (canonical S/I/L/K hormones span multiple clusters — Sct in all mature subsets, Cck in 5 — so TF/signature-based clusters supersede classical hormone-named types)", "cl_id": null, "parent": null, "notes": "Complemented by novel subtype hormones (Gal→SILA, Nts→SIN, Nucb2→SA, Iapp/Sst→SAKD) and by GPCR chemosensing mapping (Ffar1, Ffar4, Gpr119, Ffar2, Gpbar1)."},
  {"type": "feature", "id": "tuft2_cd45_positive_nonhematopoietic_state", "action": "create", "title": "Non-Haematopoietic CD45 (Ptprc)+ Tuft-2 Cell State — Triple-Modality Validation (smFISH, IFA, FACS)", "cl_id": null, "parent": null, "notes": "First reported CD45+ non-immune cell; Gfi1b-GFP reporter co-stains with DCLK1 and CD45; EpCAM+/CD45+ sorted droplet data show subset proportion skew (hypergeometric p<0.05-0.0005); enables TSLP-driven Th2 signalling from an epithelial hybrid."},
  {"type": "feature", "id": "salmonella_pan_epithelial_reg_antimicrobial_induction", "action": "create", "title": "Pan-Epithelial Reg-Family Lectin/AMP Induction under Salmonella (Reg3b/Reg3g induced in ALL IEC types; enterocyte-intrinsic 40 genes, 65% Salmonella-specific incl. Nlrp6; distal Saa1/Saa2; Paneth Mptx2)", "cl_id": null, "parent": null, "notes": "Accompanied by compositional shift: mature enterocytes 13.1%→21.7%, TA 52.9%→18.3%, stem 20.7%→6.4% (FDR<1e-10), Paneth 1.1%→2.3% (FDR<0.01, confirmed in 2,029-cell large-cell sort n=4); stem-cell stress modules."},
  {"type": "feature", "id": "pathogen_specific_vs_shared_iec_inflammatory_module", "action": "create", "title": "Pathogen-Specific vs Shared IEC Inflammatory Response Module (62% of induced genes pathogen-specific; 19%, 112/571, shared inflammatory program across Salmonella and H. polygyrus)", "cl_id": null, "parent": null, "notes": "Shared module contains tuft markers and inflammatory genes; opposing composition strategies: absorptive/Paneth expansion + stem attrition (Salmonella) vs goblet/tuft secretory expansion with Tuft-2 skewing (H. polygyrus)."},
  {"type": "assay", "id": "intestinal_large_cell_enriched_epithelial_sort", "action": "create", "title": "Large-Cell-Enriched Intestinal Epithelial Sort (SSC/FSC + CD24+/c-Kit+; recovers Paneth cells 13.9% vs 3.6% in standard dissociation)", "cl_id": null, "parent": null, "notes": "10,396 cells, 1,449 Paneth; used to confirm Salmonella Paneth expansion (2,029 cells, n=4 mice) and to resolve Paneth-1/Paneth-2 subsets; counters crypt-enriched dissociation with mature-enterocyte anoikis bias."},
  {"type": "assay", "id": "fae_follicle_associated_epithelium_isolation", "action": "create", "title": "Follicle-Associated Epithelium (FAE) Isolation + RANKL Organoid M-Cell Induction Workflow (4,700 in vivo FAE cells n=5 mice; 5,434 organoid cells, 384 M cells)", "cl_id": null, "parent": null, "notes": "FAE isolation required to recover the 0.38% in vivo M-cell population (18-cell cluster, p<1e-4); RANKL treatment at 0/3/6 d induces M-cell programs; used for cross-validation of in vitro vs in vivo M signatures (Fisher-combined p, FDR<0.05 for markers/TFs)."},
  {"type": "feature", "id": "negative_binomial_sampling_power_model_iec", "action": "create", "title": "Negative-Binomial Sampling Model for IEC Atlas Detection Power (all cell types >0.75% prevalence detectable at 99% confidence)", "cl_id": null, "parent": null, "notes": "Explains why microfold cells (0.38% of FAE) and rare EEC subtypes are missed or require targeted enrichment; frames inference limits for FAE M-cell and regional n=2 analyses."}
]
```