---
id: mouse_embryo_gut_endoderm_foxa1_cldn4_ap_axis
type: cell_identity
granularity: cell_type
title: Mouse Embryo Gut-Tube Endoderm (Foxa1+ Cldn4+) Along the Anterior–Posterior Axis with Confirmed Hox Code
aliases: [seqFISH gut tube endoderm, Gut tube endoderm (seqFISH 8-12 ss), Foxa1+ Cldn4+ gut endoderm, Lohoff 2022 gut endoderm, Gut tube (seqFISH)]
cl_id: CL:0000226
parent: definitive_endoderm_mixl1_primitive_streak
confused_with: [gut_cluster_foregut_hepatic_lung_split, gut_cluster_hindgut_cdx2_legacy, definitive_endoderm_mixl1_primitive_streak, visceral_endoderm_ttr_primitive]
core_signature:
  rna:
    pos: [Foxa1, Cldn4]
    neg: [Cdh5]
---

# Mouse Embryo Gut-Tube Endoderm (Foxa1+ Cldn4+) Along the Anterior–Posterior Axis

> 8–12 体节期（E8.5–E8.75）小鼠胚胎的**肠管（gut tube）内胚层**，在 seqFISH 空间图谱中以 `Foxa1` + `Cldn4` 沿**前后（A–P）轴**成一条连续上皮管被描出，并已在该时相获得**可验证的 Hox 编码**（Hox code）[r1]。本页是 `Mixl1+` 定型内胚层（[[definitive_endoderm_mixl1_primitive_streak]]）的**器官发生期空间态**：与仅给 A–P 转录排序的解离图谱不同，本实体携带**组织坐标**，因而在**排列置换（permutation）接触图**中与心肌细胞一样表现为**空间上可分的独立形态单元**[r1]。与 8–12 ss 同时相相邻的**内脏中胚层（splanchnic mesoderm, `Foxf1+`）**在空间上沿肠管内胚层对齐排布，是**内胚层–中胚层信号**的原位证据[r1]。

## Contexts

### Mus musculus · Whole embryo (early organogenesis, 8–12 somite stage, E8.5–E8.75; sagittal seqFISH)
- **RNA** (`seqFISH`, 387-gene targeted panel, 57,536 cells / N=3 embryos): +Foxa1[r1], +Cldn4[r1], -Cdh5（区别于内皮；[[mouse_embryo_endothelial_cdh5_interspersed]]）[r1]
- **A–P 描迹**：`Foxa1` 与 `Cldn4` 在空间上连环成**一条 A–P 走行的肠管内胚层**，是 8–12 ss 时相肠管的**原位识别标记**[r1]
- **Hox 编码确认**：面板中的 Hox 基因**沿 A–P 轴呈共线性（collinear）空间分布**，即该时相肠管已带上 A–P 位置身份；这是**空间原位层**的确认，而非解离表达谱的排序推断[r1]
- **空间可分性（permutation contact map）**：肠管内胚层与**心肌细胞**在排列置换检验下均表现为**形态/空间上 distinct** 的群体；与**内皮**（[[mouse_embryo_endothelial_cdh5_interspersed]]）的「胚胎全域散在」形成对照[r1]
- **内脏中胚层配对**：`Foxf1+` 的 splanchnic mesoderm 群体**在空间上与肠管内胚层对齐**（其他 `Foxf1+` 域：侧板中胚层、尿囊的胚外中胚层）→ 为 endoderm–mesoderm signalling 提供原位语境[r1]
- **亚型联合映射（与 Nowotschin E8.75 gut scRNA-seq 联合分析）**：可映射**甲状腺、胸腺、肺、肝、胰、小肠**等肠管亚型程序；**大肠（large intestine）区域未被本批矢状切片捕获**[r1]
- **背—腹命运裂分（本时相即已发生）**：两个此前同被标注为「lung progenitor」的簇实为**背—腹分裂** —— 腹侧 lung/trachea（`Osr1` `Shh` `Tbx3`）vs 背侧食管（`Chrd` `Tbx1` `Smoc2` `Sox2` `Nog`）；差异表达 `|LFC| > 0.5, FDR < 0.05`（详见 [[gut_tube_lung_vs_esophageal_dorsoventral_fate_split_early]]）[r1]
- **Spatial** (`seqFISH` coordinate-resolved clustering): 空间坐标的加入是**唯一**能把上述背—腹状态从解离图谱内单一「lung progenitor」标签中拆出的因素（[[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]）[r1]

### Mus musculus · Whole embryo (E8.25–E8.5, dissociated atlas reference; 引用对照)
- **RNA** (`scRNA`, 10x droplet; Pijuan-Sala 2019): *inherits* 本页空间态的**转录学参照** —— 解离图谱把 8–12 ss 的肠内胚层拆成 7 个 A–P 簇（pharyngeal `Nkx2-5` / foregut `Pyy` / Foregut 1 `Hhex Sfrp5 Ttr` / Foregut 2 `Ripply3 Irx1` / midgut `Nepn` / Hindgut 1+2 `Cdx2`），但**无空间坐标**、且**背—腹（dorsal–ventral）轴未解析**（见 [[gut_cluster_foregut_hepatic_lung_split]]、[[gut_cluster_hindgut_cdx2_legacy]]）[r2]
- **注意**：`Foxa1` / `Cldn4` 是本页（seqFISH 面板）的原位门控，**不是** [r2] 解离图谱的簇判别基因；两侧**不得**互作 marker 搬运[r1,r2]

## Distinguishing

- **vs [[definitive_endoderm_mixl1_primitive_streak]]（`parent`）**：DE 是**上游 founder**（`Mixl1+`，APS 来源，E6.75 起可检出）；本页是**器官发生期的空间终点态**（`Foxa1+ Cldn4+`，带 A–P 与背—腹坐标）。`Mixl1` 本身**不在**本页的空间门控内（面板选定以「可判身份 + 不拥挤」为准）[r1,r2]
- **vs [[gut_cluster_foregut_hepatic_lung_split]] / [[gut_cluster_hindgut_cdx2_legacy]]**：两侧是**同一批肠内胚层的不同证据层** —— [r2] 为**解离簇**（无坐标、A–P 靠 diffusion pseudotime 排序）；本页为**原位空间态**（坐标直接给出 A–P，且解析背—腹）。**禁止**把 `Foxa1`/`Cldn4` 当作 [r2] 簇的定义基因，也**禁止**把 [r2] 的 `Pyy`/`Nepn`/`Cdx2` 簇名直接等同于本页的空间亚域[r1,r2]
- **vs [[visceral_endoderm_ttr_primitive]]**：VE 为 `Ttr+` 的**胚外**内胚层；本页是胚胎内肠管上皮。`Ttr` 亦见于 Foregut 1，**不得**用 `Ttr+` 判 VE 来源（跨页一致性见 [[dual_gut_endoderm_origin_ve_de_convergence]]）[r2]
- **vs [[mouse_embryo_endothelial_cdh5_interspersed]]**：内皮为 `Cdh5+` 且**胚胎全域散在**（非空间 coherent）；肠管为 `Foxa1+ Cldn4+` 的**连续上皮管**。两者在置换接触图上的 readout 相反，`-Cdh5` 是本页的排除项[r1]
- **vs 心肌细胞（[[mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2]]）**：两者都在接触图上「distinct」，但肠管是**上皮**且沿 A–P 延伸，心肌为 `Ttn+ Popdc2-highest` 的胚心管；`Foxf1+` 内脏中胚层贴在肠管侧、`BMP`/`FGF` 语境属心与横隔间充质侧[r1]
- **vs splanchnic mesoderm（`Foxf1+`）**：`Foxf1` 标的是**中胚层邻居**，不是内胚层本身；`Foxf1+` 还覆盖侧板中胚层与尿囊胚外中胚层，三者须以**空间位置**而非单基因区分[r1]

## References

- [r1] Lohoff, T., Ghazanfar, S., Missarova, A., Kverneland, M., Piacentini, L., Yau, C., ... & Marioni, J. C. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nature Biotechnology, 40(1), 74-85. 10.1038/s41587-021-01006-2 | year: 2022 | if: 33.1 | weight: 31.1
- [r2] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(7745), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Annotation pitfall — `Foxa1`/`Cldn4` 不是内胚层专属**：`Foxa1` 在底板（floor plate, 与 `Shh` 共表达）亦阳性；`Cldn4` 为**紧密连接**基因、在上皮广泛使用。判肠管内胚层须**复合 `+Foxa1 +Cldn4` + A–P 管状几何 + Hox 共线性**，并排除神经管底板语境（`Shh+ Foxa2+` 的底板见 [[neuroepithelial_early_embryo]] 相关语境）[r1]
- **Annotation pitfall — 「lung progenitor」标签是同一转录簇的双读**：本页背—腹裂分说明，「lung progenitor」这一解离层标签实际混装**腹侧肺/气管**与**背侧食管**两个状态；**禁止**用该标签直接判腹侧肺命运，须以 `Osr1/Shh/Tbx3`（腹）vs `Chrd/Tbx1/Sox2/Smoc2/Nog`（背）复判[r1]
- **采样 caveat — 大肠缺失**：矢状切片**未捕获大肠区域**，因此与 Nowotschin E8.75 全肠道 scRNA-seq 参考对照时，**大肠亚型在空间侧无对应域**；不得读作「8–12 ss 无大肠原基」（见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]）[r1]
- **采样 caveat — 切片平面与尾部**：矢状面虽近似中线但**左右（left–right）切片平面逐胚胎可变**，限制双侧对称比较；embryo 2 存在**尾部倾斜（tail tilt）**，该标本尾侧中胚层群体被稀释[r1]
- **Assay caveat — 面板容量**：本页门控来自 **387 基因**的靶向 panel（每细胞 ~196 转录本 / ~93 基因，约面板 26.6%），**未覆盖**的解离图谱 marker 在此为**不可判（not assessable）而非阴性**；全转录组层面须依赖**近邻插补**（中位归一化性能分 0.73, IQR 0.32–1.09；**9 个基因插补差**；`Xist` 已剔除）→ [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]][r1]
- **无胚层检出偏置**：本页所属图谱在胚层层面的基因检出为 mesoderm 21.0% / endoderm 25.9% / ectoderm 31.6% / extraembryonic 28.6%，支持跨谱系可比（[[organogenesis_spatial_germ_layer_unbiased_gene_detection]]）[r1]
- **Assay**: 杂交/水凝胶/oligo-抗体分割平台见 [[seqfish_sequential_fish_hydrogel_organogenesis]]；空间态→解离图谱的映射流程见 [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]]；本页所属优先池见 [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]
- **Conflict status**：本批为新增文献（本页首个 `[r1]`），与既有 `[r2]` 侧页面在 marker 极性/富集方向上**无冲突**（两侧为不同证据层，已在 Distinguishing 双记账）；未在 `contradictions.md` 登记新条目。**跨页张力提示**：解离图谱（[r2]）只能以 DPT 排序给出 A–P，本页以**空间坐标直接**给出 A–P 并额外解析背—腹 —— **不得**据此宣称 [r2] 的簇划分错误，也不得用 [r2] 的簇名覆盖本页的空间域命名[r1,r2]
- Related: [[gut_tube_lung_vs_esophageal_dorsoventral_fate_split_early]], [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]], [[mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2]], [[mouse_embryo_endothelial_cdh5_interspersed]], [[gut_cluster_foregut_hepatic_lung_split]], [[gut_cluster_hindgut_cdx2_legacy]]