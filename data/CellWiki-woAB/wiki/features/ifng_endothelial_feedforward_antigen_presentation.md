---
id: ifng_endothelial_feedforward_antigen_presentation
type: feature
feature_kind: spatial_niche
title: IFNgamma-IFNGR1 Endothelial Feedforward Loop (MHC-I/II Antigen Presentation, IL33, ACKR1 Recruitment)
aliases:
  - IFNgamma-endothelial feedforward loop
  - EC IFNGR1 feedforward
  - endothelial antigen presentation loop
  - IFN-gamma endothelial APC axis
modalities: [rna, protein, spatial]
key_cells: [endothelial_ackr1_hev_like, cd8_t_tem_ifng]
---

# IFNgamma-IFNGR1 Endothelial Feedforward Loop (MHC-I/II Antigen Presentation, IL33, ACKR1 Recruitment)

> Proposed mechanism of the **TNT-specific benefit** in LARC: CD8⁺ T-derived IFNγ signals through endothelial **IFNGR1** to induce MHC-I/MHC-II antigen presentation and **IL33**, and to reinforce **ACKR1-dependent** CD8⁺ T recruitment — a self-amplifying loop between endothelium and [[cd8_t_tem_ifng]].

## Composition / Mapping

**Loop wiring**[r1]:

1. **CD8⁺ T-derived IFNγ** — from [[cd8_t_tem_ifng]] (the effector apex of the tumor CD8⁺ axis)[r1]
2. **EC receptor** — `IFNGR1` on tumor endothelium; EC IFN-signaling signature (`REACTOME_INTERFERON_GAMMA_SIGNALING`) and `IFNGR1` both **↑ post-TNT** and correlate with each other[r1]
3. **Antigen presentation output**:
   - **MHC-I** gene set: `HLA-A`, `HLA-B`, `HLA-C`, `HLA-E`, `HLA-F`, `HLA-G`[r1]
   - **MHC-II** gene set: `HLA-DPA1`, `HLA-DPB1`, `HLA-DQA1`, `HLA-DQB1`, `HLA-DRA`, `HLA-DRB1`, `HLA-DRB5`, `HLA-DQA2`, `HLA-DQB2`, `HLA-DMA`, `HLA-DMB`, `HLA-DOA`, `HLA-DOB`[r1]
   - **APC-activation signature** ↑ post-TNT, strongest in [[endothelial_ackr1_hev_like]][r1]
4. **Positive feedback** — **IL33** (a positive regulator of IFNγ) ↑ in ECs post-TNT and in CR, and correlates with CD8⁺ T `IFNG`; endothelial IL33 therefore feeds back onto T-cell IFNγ[r1]
5. **Recruitment arm** — **ACKR1**-dependent CD8⁺ T recruitment: [[endothelial_ackr1_hev_like]] frequency correlates positively with IFNG⁺CD8⁺Tem (the CXCL12 and LYVE1 EC subsets do **not**); ACKR1⁺ ECs show the strongest receptor–ligand interaction with IFNG⁺CD8⁺Tem[r1]
6. **Costimulation augmentation** — endothelial costimulation may augment T-cell **c-FOS**, reinforcing `IFNG` transcription[r1]

**Correlation anchors**: EC MHC-I/MHC-II signatures correlate positively with CD8⁺ T `IFNG` expression[r1].

## Cross-modal Behavior

- **RNA** (`10x 5' scRNA`): EC IFN-signaling signature ↑ post-TNT; MHC-I/MHC-II module scores ↑ (esp. in CR); `IFNGR1` ↑; `IL33` ↑ in CR[r1]
- **Spatial** (`Stereo-seq`, bin ~25 µm): `ACKR1` colocalizes with `CD8A`/`GZMH`/`CD69`[r1]
- **Spatial** (`mIF`, CD8/CD31/DARC(ACKR1)/IFNG/CD69): ACKR1⁺CD31⁺ EC–IFNγ⁺CD8⁺ **distance shortened** post-TNT; more IFNγ⁺CD8⁺ T inside the **20 µm** interaction window (vs 100–150 µm control)[r1]
- **Public data validation**: **GSE94104** (LARC pre/post TNT) reproduces the increased IFNγ⁺CD8⁺ density readout in responders[r1]

### In vitro / in vivo validation

- **HUVEC** (`± IFNγ`, 100 ng/mL, 48 h): `B2M` **constitutively high**; MHC-I maintained across doses; **`HLA-DR` undetectable untreated, induced dose-dependently, saturating ~500 ng/mL**; **`CD74` peaks at 72 h**, declines by 96 h[r1]
- **HUVEC + CytoStim ± naive CD8⁺ T**: IFNγ-primed HUVECs activate naive CD8⁺ T — ↑ `IFNG`, `CD69`, `GZMB`, `HLA-DR` — but **weaker than macrophages**; no activation without IFNγ or antigen; dissociated CRC organoids minimally alter `CD69`/`GZMB`/`HLA-DR`/`PDCD1`[r1]
- **SVEC4-10** (`± IFNγ`, 500 ng/mL): rapid `B2M` ↑, MHC-II induction at **≥100 ng/mL**, modest `CD80` ↑[r1]
- **SVEC4-10 + OVA peptide → OT-1 CD8⁺ T**: ↑ `IFNG`, `CD69`, `GZMB`, perforin, `CTLA4`, `PDCD1` — antigen-specific APC function (slightly less than BMDMs)[r1]
- **Chemoradiotherapy alone is insufficient**: RT / CT / TNT without IFNγ confer only modest `CD69`/perforin ↑, limited `IFNG`/`GZMB`, modest `PDCD1` ↑ and unchanged `CTLA4` → **IFNγ is required** for full endothelial APC capacity[r1]

## Specificity & Pitfalls

- **Associative core, experimental periphery**: the TME→EC evidence is correlation + colocalization + receptor–ligand scoring; mechanistic causality comes only from HUVEC/SVEC4-10 systems, not from tumor-resident human endothelium[r1].
- **Endothelium is a weaker APC than macrophages/BMDMs**: the loop is a *modulator*, not a substitute for canonical professional APCs[r1].
- **`B2M` is constitutive** in ECs — epithelial/EC MHC-I signal cannot be inferred from `B2M` alone; use the MHC-I gene *set* and MHC-II (`HLA-DR`/`CD74`) for the IFNγ-responsive arm[r1].
- **Timing matters**: `CD74` peaks at 72 h then declines by 96 h, so single-timepoint sampling can mis-rank "MHC-II-high" endothelium[r1].
- **Dose threshold**: MHC-II induction requires ≥100 ng/mL in SVEC4-10 and saturates ~500 ng/mL in HUVEC — below-threshold IFNγ may show no MHC-II response even in a genuinely IFNγ-exposed tissue[r1].
- **Distance claims are binned**: Stereo-seq at ~25 µm binning cannot resolve membrane contact; "20 µm interaction window" is an mIF measurement, not a scRNA-seq inference[r1].
- **Post-TNT attribution is confounded** by the 11–18 d RT gap and delayed radiation inflammation — the loop is "TNT-associated", not proven consolidation-chemotherapy-specific[r1].
- **Not the same as TLS biology**: tertiary lymphoid structure (TLS) expansion in this cohort is an **nCT** effect (CM3, `GCB-LRMP` + `CD4-Tfh-CXCL13`) and is not driven by this endothelial loop[r1].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- **Cell partners**: [[endothelial_ackr1_hev_like]] (the APC-signature-strongest, ACKR1⁺ post-capillary venule endothelium that increases **only** after TNT) and [[cd8_t_tem_ifng]]; the non-participating EC subsets are [[endothelial_cxcl12_perivascular]] and [[endothelial_lyve1_lymphatic]][r1].
- **Cohort**: [[larc_total_neoadjuvant_therapy_gao2025]]; systemic counterpart is [[peripheral_blood_ifng_signature_baseline]]; the favorable CD8/Treg balance is [[cd8_treg_ratio_tnt_response_axis]]; the effector module it belongs to is [[tme_program_effector_module_cm2]][r1].
- **Why it matters clinically**: given that proliferation was globally suppressed post-treatment, EC and CD8⁺ T gains post-TNT are best read as a **recruitment–retention loop**, not local expansion[r1].