---
id: mhc_class_ii_expression_activated_mouse_t_cell
type: feature
feature_kind: gene
title: MHC Class II Expression by Adult Mouse T Cells (H2-Aa/H2-Ab1)
aliases: [T-cell MHC-II, H2-Aa T cell, H2-Ab1 T cell, MHC-II+ T cell mouse, activated T cell MHC class II]
modalities: [rna]
key_cells: [activated_t_cell_mhc_class_ii_expression, mature_splenic_t_cell_resting, t_cell]
---

# MHC Class II Expression by Adult Mouse T Cells (H2-Aa / H2-Ab1)

> One of the four explicit notable discoveries of Tabula Muris 2018: **adult mouse T cells express MHC class II** (`H2-Aa`, `H2-Ab1`), which had been held to be **restricted to professional antigen-presenting cells in mouse** — though already documented in human T cells[r1].

## Composition / Mapping

- **RNA (`FACS plate-based full-length`)**: the MHC-II signal sits in the collective T-cell **cluster 2**, described as mostly **non-thymic, activated** T cells, co-expressing the high-affinity IL-2 receptor chains `Il2ra` and `Il2rb` together with `H2-Aa` and `H2-Ab1` ([[activated_t_cell_mhc_class_ii_expression]])[r1].
- The remaining T-cell clusters supply the negative contrast on the same axis: cluster 1 mature/splenic T cells, cluster 3 `Cd5`-high (positive-selection-like), cluster 4 proliferating pre-T, cluster 0 `Rag1/Rag2/Dntt`+ double-positive — MHC-II expression is a **state** feature of activated peripheral T cells, not a thymic maturation readout[r1].
- `H2-Aa`/`H2-Ab1` are the mouse MHC class II Aα/Aβ chain genes; the finding is thus an **expression-state** claim about T cells, not a new lineage[r1].

## Cross-modal Behavior

- **RNA (`FACS plate-based`) is the modality of record here**: the discovery is reported from full-length plate-based data on **perfused** organs, so the signal is not explained as blood-borne APC carryover[r1].
- **Droplet 3′ data** were analyzed in the same atlas but the MHC-II-on-T claim is anchored on the plate-based T-cell cluster — 3′ counting plus ambient soup makes `H2-Aa/H2-Ab1` a high-risk ambient target, so the finding is best cited from the plate-based arm (see [[tabula_muris_dual_facs_droplet_paired_platform]])[r1].
- **Protein validation was not reported** in this atlas for the T-cell MHC-II claim; treat as RNA-level unless confirmed by FACS/IHC[r1].

## Specificity & Pitfalls

- **Ambient/APC-droplet caveat (plausible, unresolved)**: `H2-Aa`/`H2-Ab1` are among the highest-abundance transcripts of B cells, dendritic cells and macrophages; in droplet 3′ data, ambient RNA from APCs can readily appear in T-cell droplets ([[ambient_rna_contamination]]). The authors report the finding in perfused, plate-based data, which argues against a simple ambient explanation but does **not** formally exclude residual APC admixture — quantify before treating as a robust T-cell-intrinsic program[r1].
- **Conflation risk with APCs**: `H2-Aa+`/`H2-Ab1+` is a **canonical APC gate** in mouse; a `H2-Aa+` cell is not thereby a T cell (and vice versa). Use T-lineage gates (`Cd3e`/`Cd3d`, `Cd4`/`Cd8a`) with the cluster context before assigning MHC-II to T cells[r1].
- **Activation state, not subtype**: cluster 2's identity reads as *activated* ([[activated_t_cell_mhc_class_ii_expression]]); resting splenic T cells ([[mature_splenic_t_cell_resting]]) are the contrasting non-activated anchor. Do not use `H2-Aa/H2-Ab1` as a lineage marker for a T-cell subset[r1].
- **Human/mouse asymmetry**: MHC-II on human T cells is established (and human CD8+ MHC-II-high cells feed predictive signatures built on `HLA-DRA`/`HLA-DQA1`/`HLA-DQB1`/`CD74`); the mouse finding extends this by showing the analogous program is **detectable in the mouse**, where it was previously considered APC-restricted. Do not assume orthologous gene-set equality — mouse uses `H2-Aa/H2-Ab1`, human `HLA-DRA`/`DQA1`/`DQB1`[r1].
- **Tissue context**: because organs were perfused, these are **tissue-adjacent** activated T cells, not circulating blood T cells; a blood-derived MHC-II+ T population would not be sampled here[r1].

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., et al. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **Why this is a feature page rather than a marker**: the claim is cross-modal/ambient-confounded and historically contested in mouse, so it needs a dedicated pitfalls page (per the "按需建页" rule) rather than being listed as a plain marker beside `Cd3e`.
- **Paired cell page**: [[activated_t_cell_mhc_class_ii_expression]] (Tabula Muris T-cell cluster 2).
- **Open resolution path**: single-cell suspensions from perfused organs with plate-based (no ambient) + surface FACS or IHC for MHC-II on CD3+ T cells, ideally with MHC-II-GFP reporter mice; also confirm against droplet data with ambient correction.
- **Context page**: [[tabula_muris_2018_20_organ_mouse_atlas]].