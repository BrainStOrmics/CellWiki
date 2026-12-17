---
id: atrial_cardiomyocyte
type: cell_identity
granularity: cell_type
title: Atrial Cardiomyocyte (ALDH1A2+ ROR2+ SYNPR+ TTN+ MYBPC3+ TNNT2+; aCM1-aCM5)
aliases: [aCM, Atrial CM, Atrial myocyte, aCM1, aCM5]
cl_id: CL:0000746
parent: cardiomyocyte
confused_with: [ventricular_cardiomyocyte, ventricular_cardiomyocyte_vcm3_smc_like_stress, smooth_muscle_cell]
core_signature:
  rna:
    pos: [ALDH1A2, ROR2, SYNPR, TTN, MYBPC3, TNNT2]
    neg: [MYL2, HEY2, IRX3]
---

# Atrial Cardiomyocyte

> Chamber-resolved cardiomyocyte of the left/right atrium; **30.1% of atrial nuclei** in the adult human heart[r1]. Pan-atrial gate: retinoic-acid synthesis `ALDH1A2+`, Wnt receptor `ROR2+`, `SYNPR+`, on the shared CM sarcomere program `TTN+ MYBPC3+ TNNT2+`[r1]. Resolved into **aCM1–aCM5**, of which three states have dedicated pages below.

## Contexts

### Homo sapiens · Heart (normal, adult; atria — LA + RA)
- **RNA** (`10x 3' snRNA-seq`): +ALDH1A2[r1], +ROR2[r1], +SYNPR[r1], +TTN[r1], +MYBPC3[r1], +TNNT2[r1], -MYL2[r1], -HEY2[r1], -IRX3[r1]
- **Composition**: atria = **30.1% CM** · 24.3% FB · 17.1% mural (PC + SMC) · 12.2% EC · 10.4% immune (nuclei-based)[r1]
- **Chamber asymmetry is state-specific, not chamber-wide**: only [[atrial_cardiomyocyte_acm2_hamp_ra_asymmetric]] is strongly right-atrial biased (`HAMP` > 50% RA vs 3% LA CM); the remaining atrial states do not carry that asymmetry[r1]
- **Second-heart-field dominance**: the atria are assigned to the **second heart field**, and the aCM2 / aCM3 / vCM3 trio carries the shared origin signature[r1] — see [[atrial_cardiomyocyte_acm3_cnn1_second_heart_field]] and [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]
- **Chamber-mirroring states**: several atrial states are homologous to a ventricular state rather than unique — aCM3 mirrors vCM3 (`CNN1`-high, retinoic-acid + SMC-like program), aCM4 mirrors the vCM4 mitochondrial pole, aCM5 mirrors vCM5 (conduction-like)[r1]
- **State index**:
  - **aCM1** — basal atrial program (no dedicated page; this page carries its gate)
  - **aCM2** — `HAMP^hi` RA-asymmetric → [[atrial_cardiomyocyte_acm2_hamp_ra_asymmetric]]
  - **aCM3** — `CNN1^hi` (smFISH-validated), second-heart-field → [[atrial_cardiomyocyte_acm3_cnn1_second_heart_field]]
  - **aCM4** — `NPPA^hi` metabolic → [[atrial_cardiomyocyte_acm4_nppa_metabolic]]
  - **aCM5** — mirrors vCM5, conduction/electrophysiology-like → contributes to **PR-interval GWAS enrichment**[r1]
- **Disease reading (`MAGMA`, FDR < 10%)**: the **PR-interval** enrichment signal localises to vCM3 **plus aCM5** (`SCN5A`, `CAV1`, `ARHGAP24`, `MEIS1`, `TBX5`, `TTN`); **atrial-fibrillation** enrichment localises to vCM3 (`CAV1`, `CAV2`, `PRRX1`)[r1]
- **Viral-entry note** (`ACE2`): ventricular CM carry ≈ 2× the atrial CM `ACE2` signal, and `TMPRSS2` is absent in both (see [[cardiac_sars_cov2_ace2_pericyte_fibroblast_tmprss2_independent_route]])[r1]
- **Validation**: multiplex smFISH (RNAscope v1/v2) on 3 donors confirms atrial state markers in situ (e.g. `CNN1` for aCM3)[r1]

### Homo sapiens · Heart (normal, adult; atria — chamber-regulatory layer)
- **Chromatin** (`sci-ATAC-seq`, 79,515 nuclei / 4 hearts, LV·RV·LA·RA): the **atrial-cardiomyocyte-higher differential-accessibility (DA) cCRE set** sits inside the pooled **atria-vs-ventricles contrast of 16,451 DA cCREs** (majority in CM, ~88% distal; median Cicero-linked distance 88.7 kbp)[r2] — see [[chamber_da_ccre_asymmetry_atrial_ventricular]]
- **Atrial-CM-higher cCRE → gene links** (Cicero coaccessibility): **`PITX2`** (atrial development), **`SCN5A`**, **`HAMP`**[r2]; `HAMP` is a putative cardiac ion-homeostasis regulator whose atrial-higher *distal* cCRE is the chromatin-level counterpart of the RA-biased `HAMP^hi` state [[atrial_cardiomyocyte_acm2_hamp_ra_asymmetric]][r1,r2]
- **Motif program** (`chromVAR`, 231 cell-type-dependent TF motifs, 870 motifs, Bonferroni P<1e-11): atrial CM is **`TBX5`-dominant** (strong in both RA and LA), on top of **`GATA4`** and **`TGIF1`** — the atrial-vs-ventricular motif axis opposed to ventricular `NFAT`/`ERRG`/`HAND1-2`[r2]; see [[cardiac_cell_type_tf_motif_dictionary_231]] and [[gata_combinatorial_code_cardiac_chambers]]
- **Pan-CM motif backbone**: `MEF2A/B`, `NKX2.5`, `THR-β` (shared with [[ventricular_cardiomyocyte]])[r2]
- **AF heritability enrichment** (`cell-type-stratified LDSC` on cCREs): **atrial CM Z = 5.61, FDR 1.9×10⁻⁶** for **atrial fibrillation**[r2] — a *chromatin-accessibility* heritability signal that is **not** significant in pseudo-bulk heart, i.e. cell-type stratification is what uncovers it. Contrast with the *expression*-based MAGMA AF readout above, which localised to vCM3[r1,r2] — see [[cell_type_stratified_ldsc_gwas_enrichment]]
- **Fine-mapping layer**: 111 AF loci → 6,014 credible variants → **38 AF variants with PPA > 10% inside cardiomyocyte cCREs**, including the `SCN10A`/`SCN5A` locus (whose atrial-CM-higher DA cCRE is noted above) and `HCN4`[r2]
- **`KCNH2` (hERG) axis**: `KCNH2` is expressed primarily in atrial **and** ventricular CM, and its **second-intron AF enhancer** (rs7789146 / rs7789585, combined PPA 28%; coaccessible with the `KCNH2` promoter) is the resolved variant-to-function case: CRISPR deletion lowers `KCNH2` and **prolongs APD90**, i.e. an atrial repolarization-abnormality mechanism[r2] — see [[kcnh2_intronic_af_enhancer_rs7789146]]
- **Chamber-asymmetry size**: LA-vs-LV = 12,962 and RA-vs-RV = 11,159 DA cCREs, but **LA-vs-RA = only 2,687 and fibroblast-biased** — atrial *cardiomyocyte* chromatin is therefore far more homo-chamber than atrial fibroblast chromatin[r2]

## Distinguishing

- **vs [[ventricular_cardiomyocyte]]**: atrial identity is carried by `+ALDH1A2/+ROR2/+SYNPR` and **absence** of the ventricular patterning module `MYL2`/`HEY2`/`IRX3`/`IRX5`/`IRX6`/`MASP1`/`PRDM16`[r1]. Do not use `MYH7` (shared) or `TTN` (pan-CM) to separate chambers.
- **vs [[atrial_cardiomyocyte_acm3_cnn1_second_heart_field]] / [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]**: this page is the **chamber** frame; those are `CNN1^hi` **states** that additionally express an SMC-like contractile program. A `CNN1+` atrial cluster should be assigned to aCM3, not read as [[smooth_muscle_cell]] — but note `CNN1` is *not* a clean CM-vs-SMC gate here, so require the pan-CM sarcomere module first[r1].
- **vs [[ventricular_cardiomyocyte_vcm2_rv_prelid2_myh6]]**: the highest `MYH6` ventricular state is an RV-enriched *ventricular* state — atrial CM as a class are not discriminated by `MYH6` in this atlas[r1].
- **Chamber ≠ region**: the six sampled regions include the interventricular septum and the LV apex; "atrial" here means **LA/RA** only. Septum-derived CM are ventricular and should not be added to the atrial compartment.
- **Second-heart-field is an inference, not a lineage label**[r1]: do not use "second heart field" as a synonym for "atrial" — the authors assign the **RV + atria** to the second heart field and the LV to the first, so the label is a *shared-signature inference* over aCM2/aCM3/vCM3.
- **vs [[ventricular_cardiomyocyte]] on the chromatin axis**[r2]: the same mutual exclusion is reproduced at the *regulatory* level — atrial-CM-higher DA cCREs around `PITX2`/`SCN5A`/`HAMP` with `TBX5`+`GATA4`+`TGIF1` motif enrichment, versus ventricular-CM-higher cCREs linked to the `MYL2` promoter with `NFAT`/`ERRG`/`HAND1-2`/`TBX20`. Chromatin and RNA therefore agree on the chamber axis, so an ambiguous cluster can be arbitrated with either modality.
- **`TBX5` motif ≠ `TBX5` expression gate**: the atrial motif claim is a **chromVAR accessibility signature** (whether the motif is *open*), not an RNA readout; do not annotate a nucleus as atrial on `TBX5` expression alone[r2]. Same logic for `GATA4`/`TGIF1`, which are motif-enrichment terms shared across cardiac cell types (see [[gata_combinatorial_code_cardiac_chambers]]).
- **`HAMP` has two independent axes**: the RA-vs-LA *expression* asymmetry of [[atrial_cardiomyocyte_acm2_hamp_ra_asymmetric]] (state-level)[r1] and the atrial-vs-ventricular *accessibility* difference at a `HAMP`-linked distal cCRE (chamber-level)[r2] are different contrasts; do not treat the latter as validating the former.

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5
- [r2] Hocker, J. D., Poirion, O. B., Zhu, F., Buchanan, J., Zhang, K., Chiou, J., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. 10.1126/sciadv.abf1444 | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- **`granularity: cell_type`**, `parent: cardiomyocyte`. `cl_id: CL:0000746` is borrowed from the parent lineage as an ontology placeholder and does **not** assert a distinct atrial-specific CL term.
- **Nucleus-derived profile**[r1]: the atrial CM compartment is resolved only in the 363,213-nucleus snRNA-seq fraction (CM are excluded from droplet scRNA-seq by size). Apply the [[snrna_seq]] detection bias profile; see [[cd45_enrichment_cardiac_scrnaseq_workflow]] for the complementary-library design.
- **No aCM1 or aCM5 page yet**: aCM1 is the basal atrial program and aCM5 mirrors vCM5 (conduction-like). Both are indexed here; create `cell_state` pages only if a later dataset provides a stable discriminator.
- **Composition denominators matter**[r1]: 30.1% is CM as a fraction of **atrial nuclei**, not of the whole heart — do not mix with the ventricular 49.2% figure when computing pan-cardiac fractions.
- **GWAS reading is cell-type-enrichment, not causal**[r1]: MAGMA enrichment for PR interval at aCM5 (+vCM3) is a gene-set signal over that cluster's expressed genes; it does not make aCM5 a "conduction-system" cell.
- **Sampling caveat**[r1]: valves and the full conduction system were incompletely sampled, and donor age/sex/ancestry ranges are narrow — aCM state proportions inherit both limits.
- **Two references, two modalities, same cell type**: `[r1]` supplies the **nuclear-RNA taxonomy + state roster** (snRNA-seq, 363,213 nuclei, 14 donors), `[r2]` supplies the **chromatin regulatory layer** (sci-ATAC-seq, 79,515 nuclei, 4 hearts, 287,415 consensus cCREs). Neither supersedes the other; annotation concordance between the paired modalities is **93%**[r2].
- **What `[r2]` does not change**: Hocker 2021 defines the atrial CM as `NPPA+ MYH6+ KCNJ3+ MYL7+` (with `MYH7` also expressed) and does **not** re-derive the aCM1–aCM5 states; `core_signature` on this page therefore stays on the `[r1]` gate set and no new `core_signature` terms were added from `[r2]`.
- **DA cCRE contrast is pooled, not clone-matched**: the 16,451 atrial-vs-ventricular DA cCREs come from an edgeR GLM with a **sex covariate** (|log2FC| > 1, FDR < 0.05) over nuclei grouped by chamber, so their "majority in CM" attribution is by **cluster accessibility**, not by per-nucleus genotype or donor-matched pairing[r2].
- **Motif P-value caveat**[r2]: the paper states that figure-level motif enrichment P-values (hypergeometric) are **uncorrected for multiple testing**; the chromVAR dictionary statistics (Bonferroni P < 1e-11 over 870 motifs) are the corrected readout — prefer the latter when a claim is contested.
- **LDSC enrichment is locus-based, not cell-causal**[r2]: atrial-CM AF enrichment (Z = 5.61) reflects heritability concentration in that cluster's cCREs; the paper also notes **no** heritability enrichment of heart-failure variants in any cardiac cell type (too few loci), and varicose-vein endothelial enrichment is the only signal replicated in noncardiac tissue.
- **Polyploidy requirement**: human atrial CM nuclei are frequently 2–8n, so the `[r2]` chromatin layer depends on retaining polyploid nuclei in the sci-ATAC workflow (see [[sci_atac_seq_polyploid_nucleus_workflow]]) — an atlas built with diploid-only gating would under-sample this compartment.
- **`KCNH2` validation is hPSC-CM, not atrial-specific** — the reporter/CRISPR/patch-clamp experiments used H9-hTnnTZ-pGZ-D2 ventricular-biased monolayers (see [[hpsc_cardiomyocyte_enhancer_reporter_crispr_validation]]), so the APD90 prolongation is a CM-generic repolarization readout transferred to the atrial AF context[r2].