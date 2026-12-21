---
id: larc_total_neoadjuvant_therapy_gao2025
type: context
title: Locally Advanced Rectal Cancer Total Neoadjuvant Therapy Cohort (Gao 2025; nCT/nRT/TNT, paired pre/post)
species: Homo sapiens
tissue: Rectum
uberon_id: UBERON:0001052
aliases:
  - Gao 2025 LARC cohort
  - SYSUCC LARC TNT cohort
  - LARC nCT/nRT/TNT longitudinal atlas
  - Rectal cancer TNT single-cell atlas
conditions: [locally advanced rectal cancer, pMMR/MSS, neoadjuvant chemotherapy, neoadjuvant radiotherapy, total neoadjuvant therapy, complete response, partial response, stable disease]
---

# Locally Advanced Rectal Cancer Total Neoadjuvant Therapy Cohort (Gao 2025)

> Longitudinal multi-omics atlas of **pMMR/MSS locally advanced rectal cancer (LARC)** comparing three neoadjuvant backbones — chemotherapy alone (nCT), short-course radiotherapy alone (nRT), and total neoadjuvant therapy (TNT) — with paired pre/post tumor and blood sampling. Main thesis: TNT uniquely **restores an IFNγ⁺ CD8⁺ Tem effector pool** and **induces an ACKR1⁺ antigen-presenting endothelium**, forming a feedforward loop that underpins the response advantage of TNT.

## Cohort Frame

- **N=26 patients**, Sun Yat-sen University Cancer Center (SYSUCC); **pMMR/MSS** tumors, **<10 cm from the anal verge**, **treatment-naïve** at baseline[r1].
- **Treatment arms**:

| Arm | Regimen | Response profile |
|---|---|---|
| **nCT** | FOLFOXIRI ×4–5 cycles | 62% SD / 38% PR; 0% CR[r1] |
| **nRT** | Short-course RT (5 × 5 Gy) | —[r1] |
| **TNT** | 5 × 5 Gy RT → 11–18 d gap → 6–8 cycles FOLFOXIRI | 73% PR / 27% CR (64% CR by combined clinical + pathological evaluation; 3 cCR → "watch and wait")[r1] |

- **Response definition**: **pCR** = no viable tumor in primary + sampled nodes; **cCR** = no residual tumor on DRE / colonoscopy / pelvic MRI, normal CEA, negative chest–abdomen CT[r1].
- **Timepoints**: **Pre** (baseline) and **Post** (post-therapy, pre-surgery), paired within patient[r1].
- **Sample scale**: **92 samples** — 44 blood, 48 tumor; **619,635 cells** (372,929 PBMC; 246,706 tumor); 19 major cell types, 85 subpopulations; **68.27%** of T cells carry a paired TCR (125,175 clonotypes, size 1–1,278)[r1].
- **Sorting**: DAPI⁻ live, CD235a⁻ gate; CD45⁺ for PBMC, CD235a⁻ for tumor[r1].

## Spatial Compartments

- **Tumor core / effector niche (post-TNT)**: [[cd8_t_tem_ifng]] in direct contact with [[endothelial_ackr1_hev_like]] (ACKR1⁺ post-capillary venule endothelium) — the IFNγ–endothelial feedforward niche, see [[ifng_endothelial_feedforward_antigen_presentation]] [r1]
- **Perivascular / stromal compartment**: [[endothelial_cxcl12_perivascular]] and [[endothelial_lyve1_lymphatic]] — present but **not** correlated with IFNγ⁺ CD8⁺ Tem frequency[r1]
- **Exhaustion niche (baseline-enriched)**: [[cd8_t_exhausted_layn]] (`CD8-Tex-CXCL13`), [[cd4_treg_tnfrsf9]], proliferative `CD4-T-MKI67` / `CD8-T-MKI67`, `CD4-Th17-IL17A` — all Pre-enriched[r1]
- **Tertiary lymphoid structure (TLS)**: `GCB-LRMP` + `CD4-Tfh-CXCL13`; Visium `MS4A1`⁺ B / `CD3D`/`CD3G`/`CD8A`⁺ T colocalization; mIF panel CD20 / CD4 / CD8 / BCL6 / DC-LAMP — expanded post-**nCT**, mature TLS by mIF[r1]
- **Treg-dominated niche (post-nRT)**: [[cd4_treg_tnfrsf9]] and [[cd4_treg_klrb1]] expand late-persisting after short-course RT[r1]
- **Peripheral blood compartment**: TCR-sharing recruitment pool for the tumor effector pool — [[cd8_t_temra_cx3cr1]], [[cd8_t_tm_gpr183]], [[cd8_nk_like_tyrobp]]; source of the [[peripheral_blood_ifng_signature_baseline]][r1]

## Cell Roster

### Pre / baseline (all arms)
- **CD8 compartment**: [[cd8_t_tem_ifng]], [[cd4_t_tem_cxcr4]] (as `CD8-Tem-CXCR4`), [[cd8_t_exhausted_layn]] (`CD8-Tex-CXCL13`), [[cd8_t_temra_cx3cr1]], [[cd8_t_tm_gpr183]], [[cd8_nk_like_tyrobp]]; proliferative `CD8-T-MKI67`[r1]
- **CD4 compartment**: [[cd4_t_cell]], [[cd4_treg]], [[cd4_treg_tnfrsf9]], [[cd4_treg_klrb1]], `CD4-Th17-IL17A`, proliferative `CD4-T-MKI67`[r1]
- **B / plasma**: `MS4A1`⁺ B-cell lineage (`GCB-LRMP` as the germinal-center member) and `MZB1`⁺ plasma cells[r1]
- **Myeloid**: `cDC1-CLEC9A` ([[tme_program_effector_module_cm2]] partner cell), monocytes/macrophages (`CD14`⁺ `LYZ`⁺), mast cells (`CPA3`⁺), neutrophils[r1]
- **Stromal / endothelial**: [[endothelial_ackr1_hev_like]], [[endothelial_cxcl12_perivascular]], [[endothelial_lyve1_lymphatic]] (all `PECAM1`/`CD31`⁺); `DCN`⁺ fibroblasts, glial cells, smooth muscle cells[r1]
- **Epithelial**: `EPCAM`⁺ epithelium with malignant cells called by **Numbat** CNV[r1]

### post-nCT (FOLFOXIRI)
- **Programs**: [[tme_program_effector_module_cm2]] ↓; **CM3 TLS ↑** (Visium B/T colocalization, expanded H&E TLS area, mature TLS on mIF)[r1]
- **Shifts**: B cells ↓; [[cd4_treg_tnfrsf9]] and [[cd4_treg_klrb1]] clonal expansion ↓; memory module CM6 stable[r1]
- **EC**: total ECs not increased; **ACKR1⁺ ECs do not increase**[r1]
- **No CR** in this arm (62% SD / 38% PR)[r1]

### post-nRT (5 × 5 Gy)
- **Shifts**: **CD8⁺ T ↓**; Treg frequency ↑ (dominant clonotypes expanded — [[cd4_treg_tnfrsf9]], [[cd4_treg_klrb1]]); fibroblasts ↑; monocytes/macrophages ↑[r1]
- **Ratio**: [[cd8_treg_ratio_tnt_response_axis]] ↓ (CD8 / `CD4-Treg-TNFRSF9`)[r1]
- **Tumor↔blood clone sharing ↓** (radiation lymphodepletion)[r1]
- **Programs**: [[tme_program_effector_module_cm2]] not rescued; CM3 TLS ↓; CM6 memory ↓[r1]

### post-TNT (RT + FOLFOXIRI consolidation)
- **Shifts**: CD8⁺ T proportion **stable** (not decreased like nRT); [[cd8_t_tem_ifng]] ↑ (and ↑ in CR vs non-CR, correlated with tumor shrinkage); exhaustion marker expression ↓ in tumor CD8⁺ T[r1]
- **Ratio**: [[cd8_treg_ratio_tnt_response_axis]] ↑ (paired n=4), driven by the [[cd4_treg_tnfrsf9]] denominator falling[r1]
- **EC**: total ECs ↑ further (especially in CR); **[[endothelial_ackr1_hev_like]] increases only after TNT** — not after nCT or nRT; EC MHC-I/II + IFNγ-signaling signature + `IFNGR1` ↑[r1]
- **Programs**: [[tme_program_effector_module_cm2]] ↑; CM1 exhaustion ↓; CM6 memory ↓[r1]
- **Blood**: IFNG signaling ↑ in PBL immune cells, especially CR vs pre ([[peripheral_blood_ifng_signature_baseline]]); tumor↔PBMC shared clone number/size ↑; the highest fraction of **new** IFNG⁺CD8⁺Tem-related clones occurs post-TNT[r1]

## Assays & Platform Notes

- **`10x 5' scRNA-seq` + `scTCR-seq`** (not 3′): 5′ chemistry plus V(D)J capture — the reason TCR pairing reaches 68.27% of T cells[r1]
- **Spatial**: **Stereo-seq** (bin 50×50 DNB, ~25 µm) + **10x Visium**; binning at ~25 µm limits single-cell-level colocalization claims[r1]
- **mIF panels**: CD8 / CD31 / **DARC(ACKR1)** / IFNG / CD69; TLS panel CD20 / CD4 / CD8 / BCL6 / DC-LAMP[r1]
- **Informatics**: **BBKNN** batch correction (pre/post and inter-arm), **Numbat** CNV for malignant calling within `EPCAM`⁺ epithelium, **scVelo 'dynamical'** velocity[r1]
- **Validation layers**: HUVEC ± IFNγ (100–500 ng/mL), SVEC4-10 ± IFNγ / RT / CT / TNT + OVA–OT-1, dissociated CRC organoid coculture, M1 macrophage / BMDM comparators; TCGA CRC survival deconvolution, **GSE94104** (LARC pre/post TNT), in-house PBMC bulk RNA-seq[r1]

## Annotation Pitfalls

- **Proliferation is globally suppressed post-treatment** across cell types — so post-TNT increases in T-cell and EC subsets must be read as **recruitment/retention**, not local expansion[r1].
- **`CD4`/`CD8A` dropout** in 10x 5′ scRNA-seq; use `CD3D`/`CD3G` + `CD8B` or the TCR/`NKG7` context to confirm lineage, and confirm with mIF/CD31 co-staining[r1].
- **Malignant cells must be called by CNV** (Numbat), not by epithelial markers alone — `EPCAM`⁺ includes normal epithelium and the cohort includes treatment-induced epithelial remodeling[r1].
- **Cluster names carry markers** (`CD8-Tem-IFNG`, `Endo-ACKR1`, `CD4-Treg-KLRB1`) — the names are 15-character-truncated figure labels, not a formal taxonomy; keep them in `aliases`[r1].
- **Post-nRT vs post-TNT are not biologically interchangeable**: nRT is a short-course `5 × 5 Gy` with immediate surgery in radiotherapy-only arms, whereas TNT adds an 11–18 d gap plus 6–8 cycles of FOLFOXIRI — attribution of any difference to "longer RT" is incorrect[r1].
- **Small paired subsets**: the pre/post TNT ratio analysis has **n=4** patients; CR vs non-CR comparisons post-TNT are small and post hoc[r1].
- **Snapshot sampling & timing**: single post-therapy timepoint; post-TNT inflammatory changes may reflect combined therapy or **delayed radiation effects** rather than consolidation chemotherapy per se[r1].
- **EC–CD8 interaction evidence is largely associative** (Stereo-seq colocalization + receptor–ligand scoring), with in vitro/in vivo depth limited to HUVEC/SVEC4-10 systems[r1].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- **Main thesis**: TNT benefit over nCT/nRT rests on a **CD8⁺ Tem-IFNG ↔ ACKR1⁺ EC feedforward loop** ([[ifng_endothelial_feedforward_antigen_presentation]]) plus a favorable [[cd8_treg_ratio_tnt_response_axis]] shift[r1].
- **Program-level summary**: CM1 (exhaustion) ↓ post-TNT; [[tme_program_effector_module_cm2]] ↑ post-TNT but ↓ post-nCT; CM3 (TLS) ↑ post-nCT and positively prognostic; CM6 (memory) survival-associated but ↓ post-nRT/TNT; CM7 elevated but not survival-associated[r1].
- **Candidate biomarker**: blood [[peripheral_blood_ifng_signature_baseline]] — ROC-discriminative for CR vs non-CR; PBMC bulk RNA-seq confirmed[r1].
- **Distinct from the ICB-setting CRC cohort** [[crc_neoadjuvant_pd1_blockade]] (Chen 2024): that cohort is anti-PD-1 in CRC/duodenal cancer with MSI/MSS mix; here all tumors are **pMMR/MSS LARC** under chemo/radiation, and the axis is IFNγ⁺ CD8⁺ Tem ↔ endothelium rather than Texp ↔ Tex targeting[r1].
- **Limitations**: small sample size (especially CR/non-CR post-TNT); scRNA-seq lacks spatial resolution (partly mitigated by mIF); longitudinal timing hard to control[r1].