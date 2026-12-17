---
id: pancreatic_acinar_idling_state
type: cell_identity
granularity: cell_state
title: acinar-i — Idling Acinar State (<4% digestive enzyme transcriptome; PAGA central node; pseudotime intermediate acinar→ductal)
aliases: [Acinar-i, acinar-i, Idling acinar cell, Idling acinar state, Enzyme-low acinar cell]
cl_id: CL:0002079
parent: pancreatic_acinar_cell_reg1a
confused_with: [pancreatic_acinar_secretory_state, pancreatic_ductal_cell_cftr, pancreatic_acinar_reg3a_acute_ductal_metaplasia_like]
core_signature:
  rna:
    pos: [CPA1, PRSS1]
    lo: [PNLIP, CELA3A, AMY2A, CPB1, CTRB1, CLPS]
    neg: [CFTR, KRT19, INS, GCG]
  chromatin:
    motifs: [CREB3L1]
---

# acinar-i — Idling Acinar State

> The **enzyme-poor acinar state**: <4% of the transcriptome is digestive enzymes (vs ~50% in [[pancreatic_acinar_secretory_state]]), while still retaining the broad acinar gate (`CPA1/2`, `PRSS1`). Tosti 2021 positions it as a **PAGA central hub** — pseudotime-intermediate between acinar and ductal — and it is spatially ubiquitous (~80% of tissue).

## Contexts

### Homo sapiens · Pancreas (normal)
- **RNA** (`snRNA-seq`, >120,000 adult nuclei): retains acinar core `+CPA1`, `+CPA2`, `+PRSS1` but **lo:** `PNLIP`, `CELA3A`, `AMY2A`, `CPB1`, `CTRB1`, `CLPS`; `-CFTR`, `-KRT19`, `-INS`[r1]
- **RNA** (`snRNA-seq`, quantitative composition): digestive-enzyme transcripts **<4% of the transcriptome** — the defining quantitative contrast to acinar-s (~50%)[r1]
- **Pathway** (`GO/KEGG enrichment`): **Insulin signaling**, **Endocytosis**, **Glucagon signaling**, **Protein processing in endoplasmic reticulum** — a signaling/uptake-skewed profile that replaces the ribosome/ER-export program of acinar-s[r1]
- **Regulon** (`pySCENIC`): **lacks** the acinar identity regulons `GATA4` / `NR5A2` / `MECOM` that mark acinar-s; retains `CREB3L1` (shared with acinar-s, therefore **non-discriminating**)[r1]
- **Trajectory** (`PAGA` graph on the snRNA-seq k-NN graph): acinar-i is a **central node** with connectivity to **both** the ductal cluster and the endocrine clusters — the topological basis for the authors' proposed **acinar→ductal plasticity** interpretation[r1]
- **Trajectory** (`pseudotime`): acinar-i occupies an **intermediate position between acinar-s and ductal cells**, i.e. the ordered axis acinar-s → acinar-i → ductal[r1]
- **Spatial** (`ISS / SSAM`, 83-gene CARTANA panel, segmentation-free, 800 µm neighbourhood rings): acinar-i is **spatially ubiquitous (~80% of tissue)** and shows **no distinct neighbourhood preference** in the vortex observed/expected analysis — unlike [[pancreatic_acinar_reg3a_acute_ductal_metaplasia_like]], which has a specific neighbourhood[r1]
- **In situ validation** (`RNAscope v2`, k-means k=3 abundance classes): `CPB1`-**low** / `AMY1A-B`-low nuclei correspond to the acinar-i state (high nuclei = acinar-s)[r1]

## Distinguishing

- **vs [[pancreatic_acinar_secretory_state]]**: the discriminator is **quantitative, not a single marker** — enzyme transcript share (<4% vs ~50%), UMI/nucleus (acinar-i low), pySCENIC `GATA4`/`NR5A2`/`MECOM` (**absent** in acinar-i), and in-situ `CPB1`/`AMY2A/B` **low** (RNAscope k-means high/low/negative classes)[r1].
- **vs [[pancreatic_ductal_cell_cftr]]**: acinar-i is still `+CPA1/2`, `+PRSS1` and `-CFTR`, `-KRT19` — the PAGA link to ductal does **not** make it ductal. Ductal is `CFTR+ ANXA4+ SLC4A4+ SCTR+`[r1].
- **vs acinar+ductal doublets**: the study **pruned** `CFTR+ PRSS1+` doublet clusters explicitly. An acinar-i nucleus with weak `PRSS1` plus trace `CFTR` should be treated as a doublet or ambient-contaminated, not as evidence of a ductal-acinar intermediate[r1].
- **vs endocrine clusters** ([[pancreatic_islet_alpha_cell_gcg]], [[pancreatic_islet_beta_cell_ins_maturation]]): acinar-i is `-INS`, `-GCG`; the PAGA connection to endocrine is an edge, not shared expression[r1].

## Annotation Pitfalls

- **Not a cell type**: `granularity: cell_state`, `parent: pancreatic_acinar_cell_reg1a`. The "idling" label is the authors' interpretation of an enzyme-poor state; the state's **functional status was not tested** — no acinar in vitro model, no functional validation of acinar heterogeneity or interconversion[r1].
- **Pseudotime/PAGA ≠ directionality**: PAGA is computed on the transcriptomic k-NN graph and has **no arrow of causality**; the acinar→ductal reading is a hypothesis. Do not cite it as proven acinar-to-ductal metaplasia (real ADM is the much stronger, pathology-observed process linked to the REG3A-high state of this paper and to `REG3A/REG3G` induction in inflammation)[r1].
- **Composition claims need the same chemistry**: acinar states were resolved under the citric-acid/sucrose nuclei buffer ([[citric_acid_sucrose_nuclei_isolation_pancreas]]), with mean 1,287 UMIs / 692 genes per nucleus; the enzyme-share ratio (<4% vs ~50%) is a within-dataset comparison and must not be re-used against scRNA-seq acinar data.
- **Ambient zymogen inflation**: `PRSS1` is the SoupX ambient anchor in this dataset. Because acinar-i is **enzyme-low**, small amounts of ambient zymogen RNA disproportionately inflate its "enzyme share" — treat the <4% figure as SoupX-corrected, not as raw counts[r1].
- **Ubiquity is not absence of niche**: the ISS analysis found no specific neighbourhood for acinar-i, but the 83-gene panel cannot rule out niche structure that is not encoded by those genes; also 51–65% of mRNA spots were excluded in SSAM mapping (see [[iss_padlock_probe_ssam_segmentation_free]])[r1].

## References

- [r1] Tosti, L., Hang, Y., Debnath, O., Maroun, A., Dehghani, Z., Schlesinger, M., ... & Kaestner, K. H. (2021). Single-nucleus and in situ RNA-sequencing reveal cell topographies in the human pancreas. Gastroenterology, 160(4), 1330-1344.e11. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]]; assays: [[citric_acid_sucrose_nuclei_isolation_pancreas]], [[iss_padlock_probe_ssam_segmentation_free]].
- **Parent identity**: [[pancreatic_acinar_cell_reg1a]].
- **Sister states**: [[pancreatic_acinar_secretory_state]], [[pancreatic_acinar_reg3a_acute_ductal_metaplasia_like]].
- **Why this state matters downstream**: it is the single node that makes the human exocrine pancreas a *connected* rather than segmented compartment in this atlas — and it is the reason the authors can discuss acinar→ductal plasticity at all. Any use of that claim must carry the PAGA/pseudotime caveat above.
- **Cross-page caution**: the "~80% of tissue" figure is an **ISS spatial coverage** statement (fraction of tissue area mapped to the acinar-i signature), not a cell proportion — do not equate it with the snRNA-seq state frequencies.