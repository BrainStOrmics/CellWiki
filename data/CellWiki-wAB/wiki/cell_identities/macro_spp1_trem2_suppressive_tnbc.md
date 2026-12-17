---
id: macro_spp1_trem2_suppressive_tnbc
type: cell_identity
granularity: cell_state
title: SPP1+ TREM2+ FN1+ C3+ Suppressive TAM (TNBC, combination non-responder enriched)
aliases: [Mphi-SPP1, TAM-SPP1, Mphi-TREM2, Suppressive TAM (TNBC), Mphi-MKI67, Mphi-SLC40A1, Mphi-MGP, Mphi-CX3CR1, Mphi-TUBA1B, Mphi-FOLR2]
cl_id: CL:0000235
parent: macrophage
confused_with: [spp1_macrophage, macro_c1qc_phagocytic, macro_vcan_angiogenic, macro_cxcl9_mmp9_proinflammatory, cdc2_c1qa_dc3]
core_signature:
  rna:
    pos: [SPP1, TREM2, FN1, C3]
    lo: [CXCL9, CXCL10, MMP9, PLA2G2D]
    neg: [CD3E, MS4A1]
  protein:
    pos: [CD68, CD163]
    neg: [CD3]
  chromatin:
    motifs: [SPI1, MAFB, MEF2C]
---

# SPP1+ TREM2+ FN1+ C3+ Suppressive TAM (TNBC, combination non-responder enriched)

> Anti-inflammatory / immunosuppressive tumor-associated macrophage state of advanced TNBC: `SPP1+ TREM2+ FN1+ C3+` with **low** `CXCL9/CXCL10/MMP9/PLA2G2D`. Elevated at **baseline in anti-PD-L1 + paclitaxel non-responders** and carrying an **unfavorable predictive index (Pi)** for the combination regimen.

## Contexts

### Homo sapiens · Breast (TNBC / anti-PD-L1 + paclitaxel, combination non-responders)
- **RNA** (`10x 5' scRNA + scTCR-seq`, 78 tumor biopsies + matched blood, 489,490 immune cells): +SPP1[r1], +TREM2[r1], +FN1[r1], +C3[r1]; `CXCL9`/`CXCL10`/`MMP9`/`PLA2G2D` **low** (the reciprocal module of the responders' TAM)[r1]
- **Cluster labels**: `t_Mph-SPP1` / `t_Mph-TREM2` (tumor compartment, `t_` prefix encodes compartment of origin; cluster naming in the source legend is inconsistent between figure panels — see Annotation Pitfalls)[r1]
- **Baseline abundance**: **elevated at baseline in combination non-responders** (atezolizumab + paclitaxel arm)[r1]
- **Response metric** (`Pi`, predictive index = correlation of *baseline* cell proportion with tumor-size change): **unfavorable** — i.e. high baseline fraction correlates with less shrinkage. Reported for the combination arm; the paclitaxel-monotherapy arm behavior is not separately reported as favorable[r1]
- **Correlation structure**: co-varies with **Tregs** ([[cd4_treg]]), in contrast to the mutually-exclusive behaviour of the proinflammatory TAM module with the CXCL13⁺ T cell module[r1]
- **M1/M2 co-expression**: the same cells co-express canonical M1 and M2 gene sets in vivo — do **not** classify this state by a single M1/M2 axis (see [[m1_m2_coexpression_caveat]])[r1]
- **Cohort**: [[tnbc_pd_l1_paclitaxel_zhang2021]]

### Homo sapiens · Breast (TNBC / anti-PD-L1 + paclitaxel, responders, on-treatment)
- **RNA** (`10x 5' scRNA`): *inherits TNBC (combination non-responders)* + this suppressive module **increases on paclitaxel** in responder tumors (β-catenin-independent interpretation: paclitaxel-driven shift, see [[paclitaxel_immunosuppressive_tam_shift]])[r1]
- **Atezolizumab contribution**: anti-PD-L1 had **little measurable macrophage effect** — the shift is attributable to paclitaxel[r1]
- **One contributor among several**: proliferative (`MKI67+`), `SLC40A1+`, `MGP+` and `CX3CR1+/TUBA1B+/FOLR2+` suppressive TAM clusters are all parallel contributors with the same unfavorable-Pi direction[r1]

### Homo sapiens · Breast (TNBC / paclitaxel monotherapy, responders)
- **RNA** (`10x 5' scRNA`): same direction — suppressive TAMs **increase** after paclitaxel alone; proinflammatory TAMs decrease[r1]

### Homo sapiens · Breast (TNBC / peripheral blood)
- **RNA** (`10x 5' scRNA`): blood myeloid cells (mostly **monocytes**, not macrophages) in non-responders are enriched for `CD163`, `VCAN`, `THBS1` — a circulating counterpart signal, **not** the same population[r1]

## Distinguishing

- **vs [[macro_cxcl9_mmp9_proinflammatory]]**: reciprocal polarity. The proinflammatory TAM (`CXCL9+ CXCL10+ PLA2G2D+ MMP9+`) correlates with [[cd8_t_cxcl13_exhausted_effector]] (R≈0.9) and carries a **favorable** Pi for the combination; this page's state is `SPP1/TREM2/FN1/C3+` with `lo:CXCL9/CXCL10/MMP9`, correlates with Tregs, and carries an **unfavorable** Pi[r1].
- **vs [[spp1_macrophage]] (pan-cancer/CRC/CRLM `SPP1+ TAM`)**: **same core** `SPP1+` myeloid state anchored on different cohorts. In the CRC atlas the cognate clusters are `c64_Mph_SPP1` / `c45_Mph_SPP1`; in CRLM `c54_Mph-SPP1`. TNBC adds the explicit `TREM2/FN1/C3` triple and the **anti-PD-L1 + paclitaxel longitudinal response reading**, which the CRC/CRLM cohorts do not provide — so the response association here is a TNBC-axis addition, not a contradiction[r1,r3].
- **vs [[macro_c1qc_phagocytic]]**: `C1QC^hi` TAM is phagocytosis-high / `SPP1`-low in CRC. In TNBC, `C3` is shared by both this state and complement-family TAM; use `+SPP1/+TREM2/+FN1` versus `+C1QA/B/C` to split[r1].
- **vs [[macro_vcan_angiogenic]]**: `VCAN` here marks **blood** myeloid enrichment in non-responders, not the tumor TAM — the tumor-side marker of this page is `SPP1/TREM2`[r1].
- **vs [[cdc2_c1qa_dc3]] (DC3)**: shares `TREM2/C1Q/APOE`; DC3 is `+CD1C/+CD14` and `CD68`-weak, this state is macrophage-side (`+CD68/+CD163`)[r1,r2].
- **vs [[cd4_treg]] / VISTA-axis M2 TAM**: Mφ-SPP1/VISTA⁺ high-M2, CD163-positive and VSIG4-positive TAMs mark an M2-like immunosuppressed TME shared across breast, AML and RCC; they share the immunosuppressive polarity but are defined on different platforms and cohorts (see [[vista_m2_tam_bone_marrow]]), so they are kept as separate pages[r4].

## Annotation Pitfalls

- **Block numbering is not stable across figure panels.** In the source legend the number-to-name mapping for block 7 and block 11 changes between panels (e.g. one panel's "7" is `t_Mph-SPP1`/`t_Mphi-SPP1`, 29 clusters of monokines-based classification; another assigns `Mphi-CX3CR1`/`Mphi-TUBA1B`/`Mphi-FOLR2` to block 7 and `Mphi-SLC40A1`/`Mphi-MGP` to block 11 **plus** `t_Mph-SPP1`). **Never use the block number as the identity anchor**; always anchor on the marker set (`SPP1/TREM2/FN1/C3`)[r1].
- **Six suppressive clusters are not one cluster.** `Mφ-MKI67` (proliferative, MKI67⁺), `Mφ-SLC40A1` (iron-handling, SLC40A1⁺), `Mφ-MGP`, `Mφ-CX3CR1`, `Mφ-TUBA1B`, `Mφ-FOLR2` all carry the same unfavorable-Pi direction for the combination arm but are **distinct transcriptional clusters**. Collapsing them into "SPP1+ TAM" loses the `MKI67` proliferation reading (which is a separate antigen-presenting class in the same cohort) — keep the aggregate name only as an umbrella[r1].
- **Correlation ≠ causation for the Treg link.** The Treg correlation (and the negative correlation of `Mφ-CX3CR1/TUBA1B/FOLR2` with CXCL13⁺ T cells) is a **compositional/PCC association**; no co-culture, depletion, or ligand–receptor test was performed to show the TAMs recruit or induce Tregs[r1].
- **Pi direction is arm-specific.** The `unfavorable Pi` statement is the combination-arm reading. Pi is defined as the correlation of *baseline* proportion with tumor-size change; a suppressive population can therefore have an unfavorable *Pi* while the same population **rises** on-treatment in responders (that is a **Ti**-axis, not Pi-axis, observation) — do not merge the two indices[r1].
- **M1/M2 labels are unreliable here.** These TAMs co-express canonical M1 and M2 signatures in vivo; `SPP1`/`TREM2` should not be written as "M2 marker" (see [[m1_m2_coexpression_caveat]])[r1].
- **Blood vs tumor are different cells.** The non-responder blood myeloid signal (`CD163/VCAN/THBS1`) is predominantly **monocytes**; it is a peripheral association, not the intratumoral macrophage population[r1].
- **GRANULOCYTES NOT CAPTURED.** Neutrophils are absent from the dataset (technical bias of the 10x immune panel); any "myeloid" denominator excludes them, which can inflate the apparent TAM fraction[r1].
- **Sampling asymmetry.** Only **one** on-treatment timepoint (4 weeks); response was classified at 8 weeks; repeated biopsies at progression were not usable for dynamics in all patients. Dynamics claims are n-limited[r1].
- **Steroid premedication** is a confound on the myeloid compartment in both arms[r1].
- **Program/composition claims are correlational.** The "proinflammatory vs suppressive" axis and the paclitaxel shift are inferred from matched proportions; the proposed link to the IMpassion130/IMpassion131 discrepancy is a **hypothesis**, not tested here[r1].
- **`SPP1` ambient contamination**: `SPP1` is also high in fibroblasts and epithelium; require `+CD68/+CD163/+TREM2` co-gating (see [[ambient_rna_contamination]])[r1,r3].
- **Population size**: only 22 patients (11 per arm) and 489,490 immune cells overall; subgroup statistics on individual suppressive clusters are small-n, so per-cluster Pi values should be read as direction-of-effect evidence[r1].

## References

- [r1] Zhang, Y., et al. (2021). Single-cell analyses reveal key immune cell subsets associated with response to PD-L1 blockade in triple-negative breast cancer. Cancer Cell. 10.1016/j.ccell.2021.09.010 | year: 2021 | if: 48.8 | weight: 46.3
- [r2] Cheng, S., Li, Z., Gao, R., Xing, B., Gao, Y., Yang, Y., ... & Zhang, Z. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell, 184(3), 792-809. | year: 2021 | if: 45.5 | weight: 43
- [r3] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8
- [r4] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **Canonical Cell Ontology anchor**: `CL:0000235`[r4]. Parented to [[macrophage]]; sibling polarity page [[macro_cxcl9_mmp9_proinflammatory]].
- **Pan-cancer counterpart**: [[spp1_macrophage]] (`c64_Mph_SPP1` / `c45_Mph_SPP1` / `c54_Mph-SPP1`) — same `SPP1+` core state, different cohorts; keep both pages, do not merge the TNBC response reading into the CRC page.
- **Response-indices frame**: [[pi_ti_response_index_axis]] (Pi = baseline, Ti = dynamics).
- **Mechanism page**: [[paclitaxel_immunosuppressive_tam_shift]] (proinflammatory depletion + suppressive enrichment under paclitaxel; atezolizumab had little macrophage effect).
- **TLS circuit counterpart**: [[cxcl13_t_bcell_tam_tls_circuit]] — the proinflammatory side of the same TAM axis co-expands with the CXCL13⁺ T / Bfoc / LTi lymphoid aggregates; this page's state sits **outside** that circuit.
- **Assay frame**: [[paired_scrna_scatac_sc_tcr_tnbc]]; cohort page [[tnbc_pd_l1_paclitaxel_zhang2021]].
- **Open conflict**: the paclitaxel-driven suppressive shift is in tension with the favorable response association of paclitaxel in the same cohort — logged in `contradictions.md`.