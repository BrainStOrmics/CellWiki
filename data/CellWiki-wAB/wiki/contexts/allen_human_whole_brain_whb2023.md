---
id: allen_human_whole_brain_whb2023
type: context
title: Allen Human Whole-Brain Cell Atlas (WHB Siletti 2023 + SEA-AD + HMBA)
species: Homo sapiens
tissue: Whole Brain
uberon_id: UBERON:0000955
aliases:
- WHB-10Xv3
- CCN202210140
- SEA-AD
- HMBA Basal Ganglia
conditions:
- normal
- alzheimers_disease
---

# Allen Human Whole-Brain Cell Atlas (WHB Siletti 2023 + SEA-AD + HMBA)

> Adult Human Whole-Brain snRNA-seq Atlas (~3.37M nuclei across 106 anatomical dissections, 31 superclusters, 461 clusters, 3,313 subclusters), complemented by SEA-AD Multiregion Alzheimer's taxonomy and HMBA Basal Ganglia cross-species taxonomy[r1][r2].

## Spatial Compartments

- **Cerebral Cortex**: [[allen_whb_upper_layer_intratelencephalic]], [[allen_whb_deep_layer_intratelencephalic]], [[allen_whb_deep_layer_corticothalamic_and_6b]], [[allen_whb_deep_layer_near_projecting]], [[allen_whb_mge_interneuron]], [[allen_whb_cge_interneuron]], [[allen_whb_lamp5_lhx6_and_chandelier]][r1][r2].
- **Striatum / Basal Ganglia**: [[allen_whb_medium_spiny_neuron]], [[allen_whb_eccentric_medium_spiny_neuron]][r1].
- **Hippocampus / Amygdala / Thalamus / Cerebellum / Brainstem**: [[allen_whb_hippocampal_ca1_3]], [[allen_whb_hippocampal_ca4]], [[allen_whb_hippocampal_dentate_gyrus]], [[allen_whb_amygdala_excitatory]], [[allen_whb_thalamic_excitatory]], [[allen_whb_cerebellar_inhibitory]], [[allen_whb_splatter]][r1].
- **Glia & Vascular**: [[astrocyte]], [[oligodendrocyte]], [[allen_whb_oligodendrocyte_precursor]], [[microglia]], [[allen_whb_vascular]], [[allen_whb_fibroblast]], [[allen_whb_ependymal]], [[allen_whb_choroid_plexus]][r1].

## Cell Roster

### normal
- **WHB Superclusters (30)**: [[allen_whb_amygdala_excitatory]], [[astrocyte]], [[allen_whb_bergmann_glia]], [[allen_whb_cerebellar_inhibitory]], [[allen_whb_cge_interneuron]], [[allen_whb_choroid_plexus]], [[allen_whb_committed_oligodendrocyte_precursor]], [[allen_whb_deep_layer_corticothalamic_and_6b]], [[allen_whb_deep_layer_intratelencephalic]], [[allen_whb_deep_layer_near_projecting]], [[allen_whb_eccentric_medium_spiny_neuron]], [[allen_whb_ependymal]], [[allen_whb_fibroblast]], [[allen_whb_hippocampal_ca1_3]], [[allen_whb_hippocampal_ca4]], [[allen_whb_hippocampal_dentate_gyrus]], [[allen_whb_lamp5_lhx6_and_chandelier]], [[allen_whb_lower_rhombic_lip]], [[allen_whb_mammillary_body]], [[allen_whb_medium_spiny_neuron]], [[allen_whb_mge_interneuron]], [[microglia]], [[allen_whb_midbrain_derived_inhibitory]], [[oligodendrocyte]], [[allen_whb_oligodendrocyte_precursor]], [[allen_whb_splatter]], [[allen_whb_thalamic_excitatory]], [[allen_whb_upper_layer_intratelencephalic]], [[allen_whb_upper_rhombic_lip]], [[allen_whb_vascular]][r1].

### alzheimers_disease
- **SEA-AD Multiregion vulnerability**: Early vulnerability of somatostatin/VIP inhibitory interneurons ([[allen_whb_mge_interneuron]], [[allen_whb_cge_interneuron]]) and upper-layer IT excitatory neurons ([[allen_whb_upper_layer_intratelencephalic]]), alongside reactive [[microglia]] and [[astrocyte]] states[r2].

## Annotation Pitfalls

- **Splatter supercluster**: Heterogeneous subcortical/brainstem/hypothalamic neurons (92 clusters) grouped under [[allen_whb_splatter]] require anatomical dissection metadata alongside marker genes for precise identification[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2
- [r2] Gabitto, M. I., Travaglini, K. J., Rachleff, V. M., Kaplan, E. S., Long, B., Ariza, J., ... & Lein, E. S. (2024). Integrated multimodal cell atlas of Alzheimer's disease. Nature Neuroscience, 27(12), 2366-2383. https://doi.org/10.1038/s41593-024-01774-5 | year: 2024 | if: 21.2 | weight: 20.2

## Notes

- Raw official taxonomy and marker tables are archived in `data/raw/AllenBrain/WHB_2024_Human_Whole_Brain/`, `SEA_AD_Human_Brain/`, and `HMBA_Basal_Ganglia/`.
