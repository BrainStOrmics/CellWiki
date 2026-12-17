---
id: secondary_organizer_shh_ventral
type: cell_identity
granularity: cell_type
title: Shh+ Ventralizing Secondary Organizer (hypothalamic floor plate, ZLI, mesencephalic floor plate; E9–E11)
aliases: [Shh+ secondary organizer, Ventralizing organizer, Hypothalamic floor plate, Zona limitans intrathalamica organizer, ZLI, Mesencephalic floor plate]
cl_id: "CL:0002320"
parent: neuroepithelial_early_embryo
confused_with: [secondary_organizer_wnt_bmp_dorsal, radial_glia_neurogenic, neuroepithelial_early_embryo]
core_signature:
  rna:
    pos: [Shh, Wnt5a, Wnt5b, Lrtm1, Pappa, Dlk1, Dkk2]
    neg: [Wnt9a, Wnt3a, Rspo1, Bmp6]
---

# Shh+ Ventralizing Secondary Organizer

> E9–E11 **radial-glia-like, morphogen-secreting** organizers that ventralize the developing neuraxis — the transcriptional validation of developmental organizer theory. Resolved here into 4 clusters with regionally distinct repertoires.

## Contexts

### Mus musculus · Embryonic brain (E9–E11, ventral organizer sites)
- **RNA** (`scRNA`, 10x Chromium v1): +Shh[r1] — the family-level ventralizing gate (4 clusters)[r1]
- **Hypothalamic floor plate**: +Shh[r1], +Dlk1[r1] (Notch ligand); **notably `Spon1−`, `Ntn1−`** — a unique negative combination that separates it from the other ventral organizers[r1]
- **Zona limitans intrathalamica (ZLI)**: +Wnt5a[r1], +Wnt5b[r1], +Lrtm1[r1], +Pappa[r1]
- **Mesencephalic floor plate**: `Wnt5a/Wnt5b/Lrtm1`-shared + **+Dkk2**[r1] (discriminative vs ZLI)[r1]
- **Spatial** (`HybISS`, E10.5, 119-gene panel): the organizer territories are recovered as part of the 40 embryonic territories, each with a unique signaling repertoire[r1] — the spatial ground truth for the organizer census (see [[hybiss_in_situ_sequencing]]).

## Distinguishing

- **vs [[secondary_organizer_wnt_bmp_dorsal]]**: dorsalizing organizers share the `Wnt9a/Wnt3a/Rspo1/Rspo3/Bmp6` module and are `Shh−`; ventralizing organizers are `Shh+` and `Wnt9a/Bmp6−`. See [[secondary_organizer_morphogen_repertoire]] for the full taxonomy (plus the 3 Fgf boundary-inducer and 2 later Neuregulin antihem clusters)[r1].
- **ZLI vs mesencephalic floor plate**: both are `Wnt5a+ Wnt5b+ Lrtm1+`; **`Dkk2`** separates the mesencephalic floor plate, and **`Pappa`** marks the ZLI[r1].
- **Hypothalamic floor plate vs other ventral organizers**: use the **negative** pair `Spon1−`, `Ntn1−` together with `Dlk1+`; `Shh` alone is shared[r1].
- **vs [[neuroepithelial_early_embryo]]** (parent): organizers are radial-glia-like daughters that share morphology with the neuroepithelium but are defined by a morphogen-secretion repertoire rather than the stem module[r1].
- **vs [[radial_glia_neurogenic]]**: neurogenic radial glia (`Neurog2+ Dlx2+`) are proliferative neurogenesis drivers; organizers are non-neurogenic signaling centers[r1].

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- **Annotation pitfall**: `Shh` is expressed both by organizers and by ventral progenitors patterning in response to them — restrict organizer calls to the regionally-anchored cluster boundary (floor plate / ZLI coordinates), not to any `Shh+` cell[r1].
- **Assay caveat**: morphogen transcripts are low-abundance in droplet scRNA-seq; use the co-expressed structural discriminators (`Dlk1`, `Dkk2`, `Pappa`, `Lrtm1`) rather than `Shh` magnitude[r1].
- **Scope caveat**: E9–E11 only. The later Neuregulin-expressing antihem organizers (2 clusters) are a separate, developmentally later class and are not part of this ventral roster[r1].