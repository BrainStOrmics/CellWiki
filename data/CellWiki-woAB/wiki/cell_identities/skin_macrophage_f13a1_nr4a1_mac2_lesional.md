---
id: skin_macrophage_f13a1_nr4a1_mac2_lesional
type: cell_identity
granularity: cell_state
title: Skin Macrophage Mac2 (F13A1+ NR4A1+ NR4A2+ KLF4+) — Lesional-Expanded, Fetal-Aligned State
aliases: [Mac2, F13A1+ macrophage, Skin Mac2, F13A1+NR4A1+ dermal macrophage, Skin macrophage Mac2]
cl_id: CL:0000235
parent: macrophage
confused_with: [skin_fetal_macrophage_dominant_first_trimester, macrophage, skin_langerhans_cell_lc1_proliferative]
core_signature:
  rna:
    pos: [F13A1, NR4A1, NR4A2, KLF4]
    neg: [C1QB, C1QC, CD163, MARCO]
  protein:
    pos: [F13A]
  chromatin:
    motifs: [NR4A1, KLF4]
---

# Skin Macrophage Mac2 (F13A1+ NR4A1+ NR4A2+ KLF4+)

> The **disease-expanded** dermal/epidermal macrophage state of human skin — named by `F13A1`, co-expressing `NR4A1`, `NR4A2` and `KLF4` — which transcriptionally **re-uses a first-trimester fetal macrophage program** and is the macrophage half of the atlas's central co-opted-developmental-program thesis[r1].

## Contexts

### Homo sapiens · Skin (normal, adult)
- **RNA** (`10x 3′ scRNA-seq`, one of 14 mononuclear-phagocyte states): +F13A1[r1], +NR4A1[r1], +NR4A2[r1], +KLF4[r1]; **contrast with Mac1**: Mac1 is `C1QB+ C1QC+ CD163+ MARCO+ CD68+`[r1]
- **Protein** (`IHC`): +F13A protein confirmed **in situ** in human skin sections — the state's naming marker was orthogonally validated, not left as an RNA-only cluster[r1]
- **Spatial** (`IHC co-stain`): F13A+ macrophages lie in close apposition to ACKR1+ CD31+ venules, the anatomical substrate of the predicted VE3–Mac2–lymphocyte recruitment axis[r1]

### Homo sapiens · Skin (atopic dermatitis, non-lesional and lesional)
- **RNA** (`10x 3′ scRNA-seq`): Mac2 **significantly increased** — non-lesional **p = 6.3 × 10⁻³**, lesional **p = 6.0 × 10⁻⁵**[r1]
- **RNA** (`10x 3′ scRNA-seq`): reciprocal **depletion of Mac1** in AD lesional skin (**p = 5.4 × 10⁻³**) → the compartment shifts from a `C1Q/CD163`-high resident pool toward the `F13A1+` state[r1]

### Homo sapiens · Skin (psoriasis, non-lesional and lesional)
- **RNA** (`10x 3′ scRNA-seq`): Mac2 **significantly increased** in psoriasis lesional skin (**p = 1.4 × 10⁻⁶**); Mac1 **depleted** (p = 3.3 × 10⁻⁵)[r1]

### Homo sapiens · Skin (atopic dermatitis / psoriasis, 12 weeks post-methotrexate)
- **RNA** (`10x 3′ scRNA-seq`, paired longitudinal sampling): Mac2 **declines 12 weeks after methotrexate initiation, in parallel with EASI improvement** — i.e. the state tracks clinical disease activity rather than being a fixed tissue component[r1]

### Homo sapiens · Skin (first trimester, 7–10 PCW) — developmental counterpart
- **RNA** (`10x 3′ scRNA-seq`, fetal skin): Mac2 is the adult state that **aligns most closely with [[skin_fetal_macrophage_dominant_first_trimester]]**; the two share a **91-gene conserved module** (stress `HSPA1A/HSPA1B/DNAJB1/JUN/FOSB`, chemotaxis `CCL3/CCL4`, angiogenic/angiopoietin `EGR1/PTGS2/SOCS3/IL6`)[r1]

## Distinguishing

- **vs Mac1 (`C1QB+ C1QC+ CD163+ MARCO+`)**: the two poles of the same 14-state MP taxonomy move in **opposite directions** in disease — Mac2 ↑, Mac1 ↓ in AD and psoriasis lesional skin[r1]. Note `CD68` is shared and is **not** a discriminator between them.
- **vs [[skin_fetal_macrophage_dominant_first_trimester]]**: same conserved program, different stage/annotation context. The fetal counterpart is defined in the 7–10 PCW skin (dominant MP of that window, `C1QC+ FCGR2A+ CTSB+`); Mac2 is its adult, pathology-associated re-expression[r1]. Treat as a **conserved state module**, not identical clusters.
- **vs [[macrophage]] (lineage anchor)**: `C1QA/C1QB/APOE/MRC1` (lineage markers) are low in Mac2; `F13A1/NR4A1/KLF4` are the state-defining markers[r1].
- **vs [[skin_langerhans_cell_lc1_proliferative]] / DC states**: Mac2 lacks `CD1A`, `CD207` (Langerin) and `CD1C`; the mononuclear-phagocyte taxonomy explicitly separates macrophages from DC1/DC2/LC[r1].

## Annotation Pitfalls

- **FACS cannot resolve this state**: the authors state explicitly that surface markers / FACS gates **inadequately resolve mononuclear-phagocyte heterogeneity**; Mac2 was resolved by transcriptional clustering and confirmed with F13A **IHC**, not by a sortable surface phenotype[r1]. Do not expect a `F13A1+` FACS gate.
- **Dissociation stress overlaps the conserved module**: `HSPA1A/HSPA1B/DNAJB1/JUN/FOSB` are both in Mac2's fetal-conserved module and classic dissociation-stress genes. The authors re-ran the analysis **after removing a dissociation-stress module** and report the conclusions are retained; when scoring this module in new skin scRNA data, apply the same control[r1].
- **`F13A1` is not macrophage-exclusive**: F13A1 is also expressed by dermal fibroblasts and by monocytes; require `PTPRC/CD68` positivity before assigning Mac2[r1].
- **Footnote on the expanded state**: the `F13A1+` elevation is reported **per-disease with separate p-values**; AD and psoriasis both expand it, so "Mac2 expansion" is not a disease-specific readout (nor is it a substitute for the psoriasis-specific [[skin_cd8_tc17_th17_psoriasis_epidermal]] T-cell axis)[r1].

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- **Companion context**: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]]; full 14-state MP taxonomy described there.
- **Linked features**: [[skin_coopted_developmental_program_mac2_ve3_leukocyte_migration]] (91-gene Mac2↔fetal module), [[skin_ackr1_cxcl8_ve3_mac2_lymphocyte_recruitment_axis]] (ACKR1 on VE3 ↔ CXCL8/IL-8 on Mac2; F13A+/ACKR1+/CD31+ apposition), [[skin_disease_resolution_mac2_ve3_methotrexate_tracking]] (12-week decline with EASI).
- **Method note**: myeloid heterogeneity required a **Smart-seq2 CD45+HLA-DR+ gate** in addition to droplet 3′ scRNA-seq; see [[skin_facs_epidermis_dermis_contiguous_gate_sort]].
- **Sampling caveat**: mammoplasty interfollicular skin sampled only to top reticular dermis — perifollicular macrophage niches are not covered (see [[skin_mammoplasty_top_reticular_dermis_sampling_caveat]]).