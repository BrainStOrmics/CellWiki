---
id: spp1_tam_antibody_immune_remodeling
type: feature
feature_kind: program
title: Spp1-KO TME Immune Remodeling
aliases:
- Spp1-KO immune remodeling
- Spp1-KO TME reprogramming
- macrophage Spp1 deletion immune shift
- Spp1-KO anti-PD-L1 combination
modalities:
- rna
- protein
key_cells:
- spp1_macrophage
- cd4_t_cell
- cd8_t_cell
- cd4_treg
- nk_cell
---

# Spp1-KO TME Immune Remodeling

> Macrophage-selective `Spp1` deletion does not act on tumour cells directly — it **re-wires the immune microenvironment**: Tregs fall, **IFNγ⁺ CD4⁺ (Th1-like)** cells and **GZMB⁺ CD8⁺** cells rise, and the CD4⁺/CD8⁺ T and NK proportions increase while the TAM/myeloid proportion drops[r1]. Combined with **anti-PD-L1** this gives **4/7 complete regressions** (subcutaneous); intraperitoneal `Spp1`-KO BMDMs + anti-PD-L1 + IFNγ reach **70% (7/10) complete regression**[r1].

## Composition / Mapping

**Directional shifts (`Spp1`-KO vs control)**[r1]:

| Compartment | Direction | Readout |
|---|---|---|
| **Tregs** (`CD25⁺FOXP3⁺`) | **↓** | flow cytometry |
| **IFNγ⁺ CD4⁺ Th1-like** | **↑** | flow cytometry / scRNA |
| **GZMB⁺ CD8⁺** | **↑** | flow cytometry / scRNA |
| **CD4⁺ / CD8⁺ T, NK** | **↑** proportion | CD45⁺ composition |
| **TAM / myeloid** | **↓** proportion | CD45⁺ composition |
| **`Cxcl9⁺` macrophage state** | **↑** (dominant) | scRNA — see [[spp1_ko_tam_isg_reprogramming]] |
| **CD45⁻ compartment** (malignant cells, ECs, CAFs) | type I/II IFN response, ISG, MHC-I **↑** | scRNA |

- **T-cell differentiation readouts**: proliferation (Ki67) and differentiation panels gating **IFNγ⁺ CD4⁺**, **CD25⁺FOXP3⁺ Treg**, **GZMB⁺ CD8⁺**[r1]
- **Recruitment mechanism**: `Cxcl9`/`Cxcl10` induction in `Spp1`-KO TAMs is chemotactic (Transwell migration of T cells) — but see the feedforward caveat below[r1]
- **Models**: MC38 (subcutaneous & intraperitoneal), LLC1, APC/DSS orthotopic, all on `Spp1-flox × Lyz2-Cre`[r1]

**Therapeutic arms**[r1]:

| Arm | Result |
|---|---|
| Macrophage `Spp1` deletion **+ anti-PD-L1** (subcutaneous) | **4/7 complete regressions** |
| Intraperitoneal `Spp1`-KO BMDMs **+ anti-PD-L1 + IFNγ** | **70% (7/10) complete regression** |
| `Spp1`-KO in **NOD-SCID Mix** (lymphocyte-deficient) | **effect lost** |
| `Spp1`-KO in **C57BL/6J Mix** (lymphocyte-sufficient) | effect present |
| Clodronate-liposome macrophage depletion | macrophage-dependence control |
| Intratumoral **siRNA-LNP** (2′-O-Me/2′-F, phosphorothioate) | intracellular-SPP1 targeting route |

## Cross-modal Behavior

- **RNA** (`10x 5′ scRNA-seq`, sorted CD45⁺ and CD45⁻; CellRanger v6.12 / mm10): CD45⁺ composition shift (T/NK ↑, TAM/myeloid ↓); `Ifng`⁺ CD4⁺ and `Gzmb`⁺ CD8⁺ expansion; CD45⁻ compartment gains type I/II IFN, ISG and MHC-I signatures[r1]
- **Protein** (`flow cytometry`): CD45, CD11b, Ly-6G, NK1.1, CD19, CD8α, CD4, SPP1 panel → Treg (CD25⁺FOXP3⁺) depletion, IFNγ⁺ CD4⁺ and GZMB⁺ CD8⁺ increase[r1]
- **Protein / in situ** (`multiplex immunofluorescence`): same panel in tissue, confirming spatial co-occurrence of the remodeled lymphoid and myeloid compartments[r1]
- **Functional** (`Transwell migration`): T-cell chemotaxis toward `Spp1`-KO TAM conditioned medium (the `Cxcl9`/`Cxcl10` axis)[r1]
- **In vivo perturbation**: **clodronate liposomes** (macrophage depletion), **NOD-SCID Mix** reconstitution (lymphocyte requirement), **anti-PD-L1** (combination), **siRNA-LNP** (intracellular knockdown)[r1]
- **Co-culture / clone formation**: TAM SPP1 has **no direct effect on cancer-cell proliferation** — the antitumor effect is immune-mediated[r1]

## Specificity & Pitfalls

- **The effect requires lymphocytes**: lost in **NOD-SCID Mix** but intact in C57BL/6J Mix → this is not a tumour-cell-intrinsic `Spp1` effect. Any statement that macrophage SPP1 "suppresses tumour growth directly" is wrong[r1]
- **Extracellular antibody targeting FAILS**: anti-SPP1 antibody approaches did not reproduce the deletion, because the relevant pool is **intracellular iSpp1**. This is a mechanism-level negative result — do not read it as a delivery failure that a better antibody could fix[r1]
- **The feedforward loop is proposed, not proven sequentially**: "IFNγ⁺ CD4⁺ T cells activate `Spp1`-KO TAMs → CXCL9/CXCL10/NOS2/ISG15 → recruit more IFNγ⁺ CD4⁺ T cells" is inferred from the coupled shifts; no ordered in vivo perturbation (e.g. T-cell depletion then TAM transfer) established directionality. T-cell depletion is confounded with the NOD-SCID arm's global lymphocyte loss[r1]
- **The IFNγ co-administration arm is not the genetic arm**: the 70% figure comes from intraperitoneal `Spp1`-KO BMDMs **plus** anti-PD-L1 **plus** IFNγ — an exogenous cytokine add-back. Do not quote 70% as the effect of `Spp1` deletion alone, and do not compare it directly with the 4/7 subcutaneous genetic result (different site, different delivery, different payload)[r1]
- **Denominator effects in composition readouts**: "TAM/myeloid proportion ↓" and "T/NK proportion ↑" are shares **within CD45⁺ cells**; absolute counts and per-sample normalization matter, and a contracting myeloid denominator alone can inflate T-cell shares[r1]
- **Regressions are small-n**: 4/7 and 7/10 — no confidence interval reported; treat as effect-size indication, not a rate estimate[r1]
- **scRNA-seq underrepresents granulocytes**: MDSCs/neutrophils are poorly captured, so "myeloid proportion ↓" is a statement about mononuclear phagocytes predominantly[r1]
- **CD45⁻ arm shifts are consequences, not drivers**: the ISG/MHC-I increase in malignant cells, ECs and CAFs is downstream of the IFN-γ/ISG re-wiring; do not read it as a tumour-cell-intrinsic response to Spp1 loss[r1]
- **Mouse-to-human extrapolation**: the human arm is observational — TAM SPP1 was higher in ICB non-responders (CRC, BRCA, RCC), which is consistent with but does not demonstrate the same mechanism[r1]

## References

- [r1] Sun, L., et al. (2026). An SPP1-SOCS1 pathway constrains interferon responses in tumor-associated macrophages and shapes an immunosuppressive tumor microenvironment. Immunity. 10.1016/j.immuni.2026.04.001 | year: 2026 | if: 25.5 | weight: 25.5

## Notes

- **Cohort context**: [[pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026]]
- **Mechanism upstream**: [[spp1_tam_socs1_ifng_stat1_brake_axis]] (iSpp1–TRIM21–SOCS1–STAT1) and [[spp1_ko_tam_isg_reprogramming]] (cell-intrinsic ISG de-repression, `Cxcl9⁺` state dominance)
- **Myeloid anchor**: [[spp1_macrophage]]
- **Lymphoid partners in this KB**: [[cd4_t_cell]], [[cd8_t_cell]], [[cd4_treg]], [[nk_cell]]; the Th1-like pole relates to [[cd4_t_cxcl13_th1_tfh_mixed]] and the GZMB⁺ effector pole to [[cd8_t_exhausted_layn]]
- **Assay page**: [[scrna_10x_5p]] (sorted CD45⁺ / CD45⁻ mouse compartments)
- **Therapeutic synthesis**: the actionable axes are **intracellular SPP1 knockdown (siRNA-LNP)** or enforced TRIM21/SOCS1 turnover, combined with **PD-L1 blockade**; extracellular anti-SPP1 antibodies are predicted to underperform[r1]