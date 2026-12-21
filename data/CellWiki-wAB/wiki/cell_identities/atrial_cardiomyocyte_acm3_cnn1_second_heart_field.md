---
id: atrial_cardiomyocyte_acm3_cnn1_second_heart_field
type: cell_identity
granularity: cell_state
title: Atrial Cardiomyocyte aCM3 — CNN1hi Second-Heart-Field State (retinoic-acid and SMC-like program; mirrors vCM3)
aliases: [aCM3, aCM3_cnn1, CNN1hi atrial cardiomyocyte, Atrial SMC-like CM state, aCM-3]
cl_id: CL:0000746
parent: atrial_cardiomyocyte
confused_with: [atrial_cardiomyocyte, ventricular_cardiomyocyte_vcm3_smc_like_stress, smooth_muscle_cell, atrial_cardiomyocyte_acm2_hamp_ra_asymmetric]
core_signature:
  rna:
    pos: [CNN1, ALDH1A2, ROR2, TTN, MYBPC3, TNNT2]
    neg: [MYH11, HAMP, MYL2]
---

# Atrial Cardiomyocyte aCM3 — CNN1^hi Second-Heart-Field State

> Atrial cardiomyocyte state defined by **`CNN1^hi`** on top of the pan-atrial program (`ALDH1A2+ ROR2+ SYNPR+`) and the pan-CM sarcomere module[r1]. Its distinctive content is a **smooth-muscle-contractile ("SMC-like") + retinoic-acid** program, and it is the **atrial mirror of the ventricular state [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]**[r1]. The aCM2 / aCM3 / vCM3 trio carries the **second-heart-field origin signature** the authors infer for RV + atria[r1].

## Contexts

### Homo sapiens · Heart (normal, adult; atria)
- **RNA** (`10x 3' snRNA-seq`): hi:CNN1[r1], +ALDH1A2[r1], +ROR2[r1], +SYNPR[r1], +TTN[r1], +MYBPC3[r1], +TNNT2[r1], -MYH11[r1], -MYL2[r1]
- **Protein / in situ** (`multiplex smFISH`, RNAscope v1/v2, 3 donors): `CNN1` validated **at the transcript level in situ** — the cluster is not an scRNA/snRNA deconvolution artefact[r1]
- **State relationship**: aCM3 is a state **of** [[atrial_cardiomyocyte]] — it retains the atrial chamber gate and adds the `CNN1^hi` SMC-like contractile + retinoic-acid program[r1]
- **Homology across chambers**: aCM3's ventricular counterpart is [[ventricular_cardiomyocyte_vcm3_smc_like_stress]] (shares the SMC-like / retinoic-acid-responsive profile); the shared signature across aCM2/aCM3/vCM3 is what the authors read as **second-heart-field origin**[r1]
- **Chamber distribution**: unlike [[atrial_cardiomyocyte_acm2_hamp_ra_asymmetric]] (which is >50% RA vs 3% LA CM), aCM3 is **not** reported as strongly RA/LV asymmetric — the retinoic-acid + SMC-like program is the defining axis, not the chamber ratio[r1]
- **GWAS reading caution**: the **atrial-fibrillation** MAGMA enrichment (`CAV1`, `CAV2`, `PRRX1`) localises to the **ventricular** vCM3, and the **PR-interval** enrichment to **vCM3 + aCM5** — neither is assigned to aCM3, so aCM3 must not be cited as the AF-enriched atrial cluster[r1]

## Distinguishing

- **vs [[atrial_cardiomyocyte]] (aCM1 / pan-atrial)**: the delta is `hi:CNN1` on the same atrial background. `ALDH1A2`/`ROR2`/`SYNPR` are shared and therefore cannot separate aCM3 from other atrial states[r1].
- **vs [[smooth_muscle_cell]] — the central hazard**: `CNN1` is a canonical SMC contractile gene, but aCM3 is a **cardiomyocyte** that co-expresses the sarcomere + Ca²⁺-handling module. Gate order matters: require `TTN+ MYBPC3+ TNNT2+` first, **then** read `CNN1` as the state marker; and require `-MYH11` (mural) before calling a `CNN1+` cluster aCM3[r1]. Never annotate a `CNN1+` cardiac cluster as SMC without checking the CM module.
- **vs [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]**: same SMC-like/retinoic-acid program, different chamber. Separate on the chamber gate — atrial `ALDH1A2+/ROR2+/SYNPR+` vs ventricular `MYL2+/HEY2+/IRX3/5/6+/MASP1+/PRDM16+`[r1]. The paper explicitly frames the pair as a shared (not identical) signature.
- **vs [[atrial_cardiomyocyte_acm2_hamp_ra_asymmetric]]**: aCM2 is `HAMP^hi` and strongly RA-biased; aCM3 is `CNN1^hi`. Both share the second-heart-field signature, so the SHF label cannot separate them[r1].
- **Retinoic-acid program is not aCM3-specific**: `ALDH1A2` is a **pan-atrial** gene in this atlas[r1]; do not use it as the aCM3 marker.

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **`granularity: cell_state`**, `parent: atrial_cardiomyocyte`. This is a **state**, not an independent lineage or CL term; `cl_id: CL:0000746` is borrowed from the parent as an ontology placeholder.
- **Naming provenance**: the paper's cluster label is `aCM3`; `aCM3_cnn1` / `aCM3_cnn1_second_heart_field` are the wiki's disambiguated ids and are recorded in `aliases`.
- **Validation status**[r1]: `CNN1` is smFISH-validated; the SMC-like framing rests on **transcriptional** similarity (a `CNN1`-high contractile module) and is **not** a protein-level smooth-muscle identity claim — this state is not a "CM-to-SMC transition" demonstrated by any trajectory analysis in this paper.
- **"Second heart field" is an inference**[r1]: it is derived from a shared adult transcriptional signature across aCM2/aCM3/vCM3, not from lineage tracing or a developmental dataset.
- **No chamber-ratio claim**: the strong right/left atrium asymmetry reported in this atlas belongs to aCM2, not aCM3[r1].
- **Modality**: nucleus-derived profile (CM are excluded from droplet scRNA-seq by size) — apply the [[snrna_seq]] bias profile; see [[cd45_enrichment_cardiac_scrnaseq_workflow]].