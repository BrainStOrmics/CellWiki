---
id: spp1_tam_socs1_ifng_stat1_brake_axis
type: feature
feature_kind: program
title: TAM SPP1–TRIM21–SOCS1 IFNγ/STAT1 Brake Axis
aliases:
  - SPP1-SOCS1 axis
  - iSpp1-TRIM21-SOCS1 axis
  - SPP1 IFN brake
  - intracellular SPP1 TRIM21 axis
  - SPP1-SOCS1 pathway
modalities: [rna, protein]
key_cells: [spp1_macrophage, macro_cxcl10_tumor_restricted, macro_isg15_interferon]
---

# TAM SPP1–TRIM21–SOCS1 IFNγ/STAT1 Brake Axis

> The core mechanism of Sun 2026: **intracellular, signal-sequence-excluded SPP1 (`iSpp1`)** in tumor-associated macrophages binds the E3 ubiquitin ligase **TRIM21** in competition with **SOCS1**, protecting SOCS1 from proteasomal degradation. Stabilized SOCS1 keeps STAT1 phosphorylation suppressed and IFN-stimulated gene transcription low. **Macrophage `Spp1` loss releases SOCS1** for TRIM21-mediated ubiquitination/degradation → de-repressed p-STAT1 → ISG induction (`Cxcl9`, `Cxcl10`, `Isg15`, `Nos2`, `Stat1`, `Irf1`) → a feedforward loop that recruits IFNγ⁺ CD4⁺ Th1-like cells[r1].

## Composition / Mapping

**Molecular chain** (in order):

| Step | Entity | Role |
|---|---|---|
| 1 | **iSpp1** | intracellular SPP1 isoform (signal-sequence-excluded); **not** secreted / recombinant Spp1 |
| 2 | **TRIM21** | E3 ubiquitin ligase; binds both SOCS1 and SOCS3 |
| 3 | **SOCS1** | STAT1 feedback inhibitor; stabilized when TRIM21 is sequestered by iSpp1 |
| 4 | **p-STAT1 (S727, Y701)** | readout of de-repression |
| 5 | **ISGs** | `Cxcl9`, `Cxcl10`, `Isg15`, `Nos2`, `Stat1`, `Irf1` |

- **Interaction evidence**: **co-IP + mass spectrometry** with **3XFlag-tagged iSpp1** vs **sSpp1** mRNA transfection — only **iSpp1**, not secreted or recombinant Spp1, binds **TRIM21**; TRIM21 was also recovered with **SOCS3**[r1]
- **Competition logic**: iSpp1 and SOCS1 compete for TRIM21 — high intracellular SPP1 sequesters TRIM21 away from SOCS1[r1]
- **Degradation route is proteasomal, not lysosomal**: **Bortezomib** abolished the Stat1 differences between `Spp1`-KO and control TAMs, while **Bafilomycin A1** had no effect → SOCS1 stabilization is **proteasome-dependent**[r1]
- **Isoform dependency is the definition**: the axis is a function of the **intracellular** SPP1 pool, so bulk `SPP1` transcript/protein quantification is not a proxy for axis activity[r1]

## Cross-modal Behavior

- **RNA** (`qPCR`, mouse BMDM-derived TAMs ± IFN-α/β/γ): `Spp1`-KO → **up** `Cxcl9`, `Cxcl10`, `Isg15`, `Nos2`, `Stat1`, `Irf1`[r1]
- **Protein** (`Western blot`): **Stat1**, **p-Stat1 (S727)**, **p-Stat1 (Y701)**, **Socs1**, **Trim21**, β-actin — `Spp1`-KO increases p-STAT1 while SOCS1 protein falls; **Bortezomib** restores the Stat1 difference (i.e. blocks the phenotype)[r1]
- **scRNA-seq** (`10x 5′`, mouse tumors): `Spp1`-KO TAMs shift toward the `Cxcl9⁺` state with ISG enrichment; pathway scoring shows **inflammatory response**, **IFN-γ response** and **IFN-α response** up (see [[spp1_ko_tam_isg_reprogramming]])[r1]
- **Interactome / co-IP**: iSpp1–TRIM21–SOCS1 ternary competition measured by co-IP + MS; the 3XFlag pull-down distinguishes iSpp1 from sSpp1[r1]
- **In situ / flow**: multiplex IF and flow cytometry panel (CD45, CD11b, Ly-6G, NK1.1, CD19, CD8α, CD4, SPP1) — used for TME remodeling, not for the phospho-STAT1 readout[r1]

## Specificity & Pitfalls

- **`sSpp1` and recombinant SPP1 do NOT reproduce the axis**: this is the single most important misreading. Any experiment using secreted or recombinant osteopontin tests the *extracellular* (integrin/CD44) biology, not this brake[r1]
- **Anti-SPP1 antibodies fail**: extracellular antibody targeting did not phenocopy the macrophage deletion — the function is intracellular, so antibody-based neutralization is the wrong modality[r1]
- **AXIS IS NOT CANCER-CELL-AUTONOMOUS-TUMORICIDAL**: SPP1 in TAMs does **not** directly affect cancer-cell proliferation (clone formation, co-culture). The antitumor effect of `Spp1` loss **requires lymphocytes** — it is lost in **NOD-SCID Mix** reconstituted mice but intact in C57BL/6J Mix[r1]
- **SOCS3 is also a TRIM21 partner**: TRIM21 binds SOCS3 as well as SOCS1; the paper's genetic readouts are SOCS1-centred, so a SOCS3 contribution cannot be excluded from the same data[r1]
- **SOCS1 protein, not SOCS1 transcript, is the relevant variable**: the mechanism is stabilization/degradation of the protein; `Socs1` mRNA level is not the readout[r1]
- **Inhibitor specificity is coarse**: Bortezomib is a broad proteasome inhibitor and Bafilomycin A1 a V-ATPase/autophagy-lysosome blocker — the dichotomy (proteasome yes, lysosome no) is a class-level argument, not a residue-level demonstration of SOCS1 ubiquitination in these cells[r1]
- **The feedforward loop is a model, not a proven circuit**: "IFNγ⁺ CD4⁺ T cells activate `Spp1`-KO TAMs (CXCL9/CXCL10/NOS2/ISG15) → recruit more IFNγ⁺ CD4⁺ T cells" is proposed from the coupled shifts in TAM state and T-cell composition; no in vivo sequential perturbation was performed[r1]
- **Human relevance is by orthology**: the human arm is observational (Ro/e, GSVA, association with ICB non-response); the cassette-level mechanism was shown in mouse TAMs and mouse models[r1]
- **Read the ISG endpoint as a program, not a polarization**: the induced genes (`Cxcl9/Cxcl10/Isg15/Nos2/Stat1/Irf1`) define an IFN/ISG program — calling it "M1" invites the classic M1/M2 mislabel (see [[m1_m2_coexpression_caveat]])[r1]
- **STAT1 phosphorylation site matters**: both **S727** (transactivation) and **Y701** (canonical IFN-driven) were increased; reports quoting a single residue are incomplete[r1]

## References

- [r1] Sun, L., et al. (2026). An SPP1-SOCS1 pathway constrains interferon responses in tumor-associated macrophages and shapes an immunosuppressive tumor microenvironment. Immunity. 10.1016/j.immuni.2026.04.001 | year: 2026 | if: 25.5 | weight: 25.5

## Notes

- **Cohort context**: [[pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026]]
- **Gene/state anchors**: [[spp1_macrophage]] (the iSpp1-bearing cell state), [[macro_cxcl10_tumor_restricted]] (`Cxcl9⁺`-like M1 pole that expands on Spp1 loss), [[macro_isg15_interferon]] (ISG-defined TAM state whose program is de-repressed)
- **Downstream phenotype pages**: [[spp1_ko_tam_isg_reprogramming]] (cell-intrinsic ISG program), [[spp1_tam_antibody_immune_remodeling]] (TME-level Treg ↓ / Th1 ↑ / GZMB⁺ CD8⁺ ↑ and the 4/7 + 70% regression readouts)
- **Upstream inducers of the iSpp1 pool**: [[spp1_tam_a2a_adenosine_signaling]] (hypoxia, IL-10–STAT3, TGFβ–SMAD3, adenosine A2A; ciforadenant-sensitive)
- **Pro-tumor program this brake enables**: [[spp1_tam_metastasis_specific_signature]] (angiogenesis-high, hypoxia, cell–matrix adhesion, TGFβ production, negative regulation of adaptive immune response)
- **Therapeutic implication**: targeting the **intracellular** pool (intratumoral siRNA-LNP, 2′-O-Me/2′-F phosphorothioate) or enforcing TRIM21/SOCS1 turnover, combined with PD-L1 blockade; extracellular anti-SPP1 antibodies are predicted to underperform for this specific function[r1]