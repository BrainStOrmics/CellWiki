---
id: secondary_organizer_wnt_bmp_dorsal
type: cell_identity
granularity: cell_type
title: Wnt/Bmp+ Dorsalizing Secondary Organizer (cortical hem, roof plate, mesencephalic & rhombencephalic roof plate)
aliases: [Wnt/Bmp+ secondary organizer, Dorsalizing organizer, Cortical hem, Roof plate, Mesencephalic roof plate, Rhombencephalic roof plate]
cl_id: "CL:0002320"
parent: neuroepithelial_early_embryo
confused_with: [secondary_organizer_shh_ventral, radial_glia_neurogenic, neuroepithelial_early_embryo]
core_signature:
  rna:
    pos: [Wnt9a, Wnt3a, Rspo1, Rspo3, Bmp6, Wnt7b, Rspo2, Wnt3, Fzd10]
    neg: [Shh]
---

# Wnt/Bmp+ Dorsalizing Secondary Organizer

> E9–E11 dorsal signaling centers sharing one `Wnt9a/Wnt3a/Rspo1/Rspo3/Bmp6` module, resolved into 4 clusters (cortical hem, roof plate, mesencephalic roof plate, rhombencephalic roof plate) plus accompanying Fgf and Neuregulin organizer classes.

## Contexts

### Mus musculus · Embryonic brain (E9–E11, dorsal organizer sites)
- **RNA** (`scRNA`, 10x Chromium v1): shared dorsalizing module across all 4 clusters — +Wnt9a[r1], +Wnt3a[r1], +Rspo1[r1], +Rspo3[r1], +Bmp6[r1]; -Shh[r1]
- **Cortical hem**: +Wnt7b[r1], +Rspo2[r1]
- **Roof plate**: +Wnt3[r1], +Fzd10[r1]
- **Mesencephalic roof plate**: +Ntf3[r1]
- **Rhombencephalic roof plate**: +Sost[r1]
- **Accompanying organizer classes** (regional boundary, not part of the 4 dorsal clusters):
  - **Fgf-expressing boundary inducers** — 3 clusters at regional boundaries[r1]
  - **Neuregulin-expressing antihem organizers** — 2 clusters appearing **later** in development[r1]
- **Spatial** (`HybISS`, E10.5, 119-gene panel): organizer territories recovered among the 40 embryonic territories, each with a unique signaling repertoire[r1] (see [[hybiss_in_situ_sequencing]]).

## Distinguishing

- **vs [[secondary_organizer_shh_ventral]]**: the ventral class is `Shh+` (with `Wnt5a/Wnt5b/Lrtm1`, `Dlk1`, `Dkk2`); the dorsal class is `Shh−` and carries `Wnt9a/Wnt3a/Rspo1/Rspo3/Bmp6`. Full taxonomy in [[secondary_organizer_morphogen_repertoire]][r1].
- **Among the 4 dorsal clusters**: the shared module cannot separate them — use the region-specific discriminators `Wnt7b/Rspo2` (cortical hem), `Wnt3/Fzd10` (roof plate), `Ntf3` (mesencephalic roof plate), `Sost` (rhombencephalic roof plate)[r1].
- **vs [[radial_glia_neurogenic]]**: organizers are non-neurogenic, radial-glia-like signaling cells; neurogenic radial glia are `Neurog2+ Dlx2+` and cell-cycle-enriched[r1].
- **vs [[neuroepithelial_early_embryo]]** (parent): dorsal organizers are daughters specialized for morphogen secretion and lack the neuroepithelial stem module as their defining gate[r1].

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- **Annotation pitfall**: `Wnt3a`/`Wnt9a` are also expressed by other dorsal neural progenitors responding to the organizers; require the **combination** of the shared module plus a region-specific discriminator (hem/roof-plate/stage coordinate) before calling an organizer[r1].
- **Do not merge organizer classes**: the Fgf boundary inducers and the late Neuregulin antihem clusters are distinct classes by morphogen repertoire and by developmental timing; they are recorded here only as accompanying organizer classes[r1].
- **Assay caveat**: secreted morphogen transcripts are lowly captured in droplet scRNA-seq — preferential reliance on the co-expressed Wnt/Rspo/Bmp structural genes and spatial validation[r1].