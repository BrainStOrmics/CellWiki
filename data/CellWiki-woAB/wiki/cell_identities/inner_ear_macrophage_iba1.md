---
id: inner_ear_macrophage_iba1
type: cell_identity
granularity: cell_type
title: Inner Ear Resident Macrophage (IBA1+; Stromal, Age-Expanded Proliferative TNFα+ Population)
aliases:
- inner ear macrophage
- cochlear macrophage
- utricular macrophage
- IBA1+ macrophage
- M (inner ear)
- resident macrophage (inner ear)
- TNFα+ macrophage
cl_id: CL:0000235
parent: macrophage
confused_with:
- microglia
- macrophage
- mono_cd14_vcan
- utricle_supporting_cell
core_signature:
  rna:
    pos:
    - Tnf
    - Ccl5
    - Fgf13
    - Il27
    - Tnfsf8
    - Ly86
    - Cd74
    - C1qa
    - Il6st
    - Tnfaip6
    neg:
    - Myo7a
  protein:
    pos:
    - IBA1
    - TNFa
---

# Inner Ear Resident Macrophage (IBA1⁺)

> The **stromal** myeloid population of the mouse cochlea and utricle, marked by **IBA1** protein and by an aging-emergent cytokine module (`Tnf`, `Ccl5`, `Il27`, `Fgf13`, `Tnfsf8`)[r1]. Cell numbers **rise with age** in both organs, the cells proliferate and migrate **in situ** (EdU⁺/IBA1⁺), and TNFα released by this population is the study's proposed driver of hair-cell degeneration[r1].

## Contexts

### Mus musculus · Cochlea (apical + middle turns; 3 / 12 / 24 mo; male C57BL/6J)
- **RNA** (`10x 3' v3.1 snRNA-seq`, 12,355 cochlear nuclei → 21 cell types; see [[mouse_inner_ear_aging_snrna_xia2025]]): macrophages present as a distinct stromal cluster; **heterogeneity increases at 24 mo** (macrophage is one of the six populations flagged for increased transcriptional variance, with HeC, OHC, astrocyte/AC, ISC/OSC and CF2)[r1]
- **Late-pseudotime (aged) up-genes**: +Il6st[r1], +Tnfaip6[r1], +Fgf13[r1], +Tnfsf8[r1], +Il27[r1], +Vegfc[r1], +Tnfsf13os[r1], +Ifnk[r1], +Fgf11[r1]
- **Protein / in-situ** (`immunofluorescence`, IBA1 / TNFα / EdU / DAPI): **IBA1⁺ cell density increases** — cochlea **mean 2.2 (24 mo) vs 1.0 (3 mo)**[r1]
- **Spatial**: IBA1⁺ cells sit **predominantly in the stroma**; aged tissue additionally shows **increased epithelial IBA1⁺ cells** with a **more mature, branching morphology**[r1]
- **Proliferation**: **EdU⁺/IBA1⁺** double-positive cells after EdU injection demonstrate **in-situ proliferation** (with local migration) rather than a purely haematogenous influx[r1]
- **Ligand**: **TNFα staining is more evident in the aged cochlea**, distributed in **intercellular spaces and blood vessels**; colocalization with IBA1 in the IBA1/TNFα/EdU/DAPI panel supports the macrophage as the source[r1]

### Mus musculus · Utricle (3 / 12 / 24 mo; male C57BL/6J)
- **RNA** (`10x 3' v3.1 snRNA-seq`, 14,398 utricular nuclei): macrophages present; **late-pseudotime up-genes**: +Fgf13[r1], +Traf3ip3[r1], +Tnfsf8[r1], +Tnf[r1], +Ccl5[r1], +Il27[r1] — the `Tnf`/`Ccl5` pair is the utricle's distinguishing feature relative to the cochlea list, and both were corroborated by **bulk RNA-seq**[r1]
- **Protein / in-situ**: **IBA1⁺ density rises** — utricle **mean 3.3 (24 mo) vs 1.1 (3 mo)**; the absolute age-expansion is larger than in the cochlea[r1]
- **Shared pathways (cochlea ∩ utricle)**: response to **DNA damage**, **ribosome biogenesis**, **NF-κB signaling**, **cytokine production**, **response to ROS**, **cell chemotaxis**, small-GTPase signal transduction (this last being **highest in the utricle**); the authors propose DNA damage / antigen stimulation as the upstream activator[r1]
- **Organ-level asymmetry**: `Atp1a2` is up at both 12 and 24 mo in both organs; `Hsp90aa1`/`Hsp90ab1` rise-then-fall in the cochlea but rise **monotonically** in the utricle — organ-specific kinetics that apply across cell types, not only macrophages[r1]

### Mus musculus · Whole inner ear (bulk RNA-seq, 3 / 11 / 20 mo)
- **542 up / 141 down persistent aging DEGs**; hair-cell markers `Cdh23`, `Ocm`, `Atp2a3` **down**; `Hspb1`, `Hsp1a1` and **immune genes up**[r1]
- **GO enrichment**: immune system process, **phagocytosis / engulfment**, **IL-6 and TNF production**, **IFN-β/γ response**[r1]
- **Shared up across ≥3 cell types**: `Tnfsf8, Ly86, Il33, Il2rb, Hspb1, Hsp1a1, H2aa, Cxcl13, Cxcr1, Cd74, Ccl5, C1qa` — the **inflammaging module** (see [[inner_ear_inflammaging_shared_signature]])[r1]
- **Macrophage trajectory shift**: up = **positive regulation of cytokine production** and **mitotic cell cycle phase transition**; down = response to peptide and negative regulation of endocytosis[r1]

## Distinguishing

- **vs [[macrophage]] (parent gate)**: the pan-macrophage program (`CD68`/`C1QA`/`MRC1`/`CSF1R`) is the inherited gate; the inner-ear instance is defined by its **anatomical site** (cochlear/utricular stroma + epithelial imbrication), its `IBA1` immunoreactivity, and its **age-expanded, TNFα-high** state[r1]
- **vs [[microglia]]**: the inner-ear macrophage is `IBA1⁺` too, and microglia are also `IBA1⁺` — the separator is **organ** (brain parenchyma vs inner-ear stroma) and burden of homeostatic microglial markers (`P2RY12`/`TMEM119`); the study itself does not resolve these markers, so do not re-annotate inner-ear macrophages as microglia[r1]
- **vs [[mono_cd14_vcan]] / peripheral monocytes**: monocytes are recruited cells without the mature branching morphology and without resident homeostatic markers; the EdU⁺/IBA1⁺ evidence here shows **local proliferation with migration**, which is the argument against reading the aged increase as pure monocyte recruitment[r1]
- **vs [[utricle_supporting_cell]] / [[cochlear_hensen_phalangeal_sulcus_cell]]**: aged tissue contains **epithelial IBA1⁺ cells** with branching shape; those are phagocytes embedded in the epithelium, **not** epithelial cells. `IBA1⁺` inside an epithelial cluster is expected in aged samples and should not trigger an epithelial re-assignment of the cluster[r1]
- **vs the uveal/choroidal macrophage**: not addressed here (inner ear only)[r1]

## Annotation Pitfalls

- **`IBA1` (AIF1) is shared with microglia and monocytes**: `IBA1⁺` alone establishes a phagocyte, not a resident-macrophage identity; add organ context and morphology (branching, stroma-dominant)[r1]
- **Age-expanded ≠ a new cluster**: the increase is in **cell density and transcriptional state**, quantified by immunostaining (2.2 vs 1.0 cochlea; 3.3 vs 1.1 utricle) and by pseudotime DE — not by a discrete aged-only cluster. Do not invent a separate "aged macrophage" identity[r1]
- **Epithelial IBA1⁺ cells are phagocytes**: the aged epithelium contains IBA1⁺ cells with mature branching morphology; these are **infiltrating or migrating macrophages**, not epithelial cells that have upregulated `IBA1`[r1]
- **TNFα is inferred, not causally tested**: TNFα in intercellular spaces/blood vessels plus IBA1 colocalization is a **correlative** attribution; the study performed **no in vivo macrophage depletion or perturbation**. The causal evidence comes from the organoid shRNA arm (TNFα challenge + shRbm25 rescue) — see [[inner_ear_organoid_shrna_perturbation]] and [[rbm25_splicing_hair_cell_aging_axis]][r1]
- **Cytokine source ambiguity**: `Tnfsf8`, `Ly86`, `Il33`, `Cd74`, `Ccl5`, `C1qa` are up in **≥3 cell types**, so a `Tnfsf8⁺` or `Ccl5⁺` cell outside the macrophage cluster is not therefore a macrophage; the macrophage-specific claim rests on the pseudotime DE lists[r1]
- **Bulk RNA-seq cannot localize**: the whole-inner-ear bulk 542/141 DEG sets contain immune genes but no cell-type attribution; assigning them to macrophages is an interpretation[r1]
- **The cell-density metric is a per-field count**: "mean 2.2 vs 1.0" is an immunostaining count without a fully specified counting frame in the summary; treat the direction and the organ ordering (utricle > cochlea) as the robust readout, and the absolute ratios with caution[r1]
- **snRNA-seq myeloid detection is dropout-prone**: `Tnf` is a low-abundance transcript; negative `Tnf` in a single nucleus is weak evidence (see [[snrna_seq]])[r1]
- **Sex/strain limit**: **male C57BL/6J only**, carrying the hypomorphic *Cdh23*^753A ARHL allele; inflammaging claims are flavoured by that genotype, and no female data exist[r1]

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7
- [r2] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000235` (macrophage), `parent: macrophage`; the inner-ear populations are treated as a **tissue-specific instance** of the macrophage lineage rather than a separate CL type[r2].
- **Context**: [[mouse_inner_ear_aging_snrna_xia2025]] · **Assay**: [[snrna_seq]] · **Feature**: [[inner_ear_inflammaging_shared_signature]] · **Assay (perturbation arm)**: [[inner_ear_organoid_shrna_perturbation]].
- **Mechanistic partner**: [[rbm25_splicing_hair_cell_aging_axis]] — TNFα challenge elevates RBM25 in hair cells, and shRbm25 rescues TNFα-induced SA-β-gal, γ-H2AX, MitoSOX and cleaved caspase-3, which is the molecular half of the macrophage→hair-cell cascade that this page supplies the source arm for[r1].
- **Fibroblasts not profiled**: the study did not profile inner-ear fibroblasts, so the stromal compartment is represented only by this macrophage population and by endothelial/glial clusters[r1].
- **Comparison node**: [[inner_ear_macrophage_iba1]] is a useful contrast to CNS [[macro_lyve1_resident]] (perineural resident macrophage) — both are `IBA1⁺` resident phagocytes with a nerve-adjacent niche, but only the inner-ear one has an **age-expansion** readout with quantified density[r1].