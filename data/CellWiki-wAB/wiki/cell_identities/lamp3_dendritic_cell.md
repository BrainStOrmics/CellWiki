---
id: lamp3_dendritic_cell
type: cell_identity
granularity: cell_type
title: LAMP3+ Mature Dendritic Cell (mregDC)
aliases:
- LAMP3+ DC
- mregDC
- Mature dendritic cell
- c60_cDC_LAMP3
- LAMP3 DC
- dc_lamp3_cd80_ccr7_mature_migratory
- LAMP3+ Mature Lymph-Node-Migratory Dendritic Cell (DC-c4-LAMP3)
- DC-c4-LAMP3
- Mature DC
- migDC
- CD80+ CD83+ LAMP3+ DC
- hDC3-like activated DC
cl_id: CL:0001002
parent: dendritic_cell
confused_with:
- dendritic_cell
- macrophage
- cdc1
- cdc2_cd1c_fcer1a_clec10a_hcc_tumor
- cdc1_clec9a_xcr1_cadm1_hcc_tumor_resident
core_signature:
  rna:
    pos:
    - LAMP3
    - CCR7
    - CD83
    - CD40
    - CD274
    - FSCN1
    - HLA-DRA
    - CD80
    - PDCD1LG2
    - CCL19
    - CCL22
    neg:
    - CD3E
    - MS4A1
    - CLEC9A
    - C1QA
    lo:
    - CLEC9A
    - CD1C
    - FCER1A
  protein:
    pos:
    - CD11C
    - HLA-DR
    - PD-L1
    - LAMP3
    - CD80
    neg:
    - CD3
    - CD68
  chromatin:
    motifs:
    - IRF4
    - CIITA
    - ZBTB46
---

# LAMP3+ Mature Dendritic Cell (mregDC)

> `CCR7/LAMP3`-program mature, migratory DC that carries high surface PD-L1 and acts as the recruitment hub of the immunosuppressive niche — the myeloid anchor of the tumor-enriched program `NMF4`.

## Contexts

### Homo sapiens · Colon (CRC / neoadjuvant anti-PD-1)
- **RNA** (`10x 3' scRNA`): +LAMP3[r1], +CCR7[r1], +CD83[r1], +CD40[r1], +CD274(PD-L1)[r1], +FSCN1[r1], +HLA-DRA[r1], -CLEC9A[r1], -C1QA[r1]
- **Tissue enrichment**: 肿瘤富集（TME 内）[r1]
- **Program coupling** (`NMF4`, tumor-enriched / immunosuppressive): c60_cDC_LAMP3 为 NMF4 高负荷簇；NMF4 在 **CR 下降、PR 上升**（CR vs PR P=0.036；PR vs SD P=0.025；ANOVA P=0.013）[r1]
- **Dynamics**: 治疗后 **PR 富集**（与 NMF4 残留一致），CR 中随 NMF4 同步回落[r1]
- **Spatial / niche**: 作为 **recruiter hub** —— 招募 [[cd8_t_exhausted_layn]] 与 [[cd4_treg_tnfrsf9]]，配体侧为 **PD-L1(C1074/CD274) highly expressed**，构成免疫抑制 niche[r1]

### Homo sapiens · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): 稳态下 `LAMP3+` migratory DC 数量稀少，主要见于淋巴结与外周组织迁移流；本页以此前参考条目处理其 `+CCR7/+CD83/+FSCN1` 语义[r2]

<!-- merged from dc_lamp3_cd80_ccr7_mature_migratory -->
### Homo sapiens · Liver (HCC, treatment-naive)
- **RNA** (`10x + SMART-seq2`): +CD80[r4], +CD83[r4], +LAMP3[r4], +CCR7[r4], +CCL19[r4], +CCL21[r4], +CD274(PD-L1)[r4], +PDCD1LG2(PD-L2)[r4], +NECTIN2[r4], +CCL22[r4], lo:CD1C[r4], lo:CLEC9A[r4], -C1QA[r4]
- **TF**: +ZBTB46[r4]（**仅 SMART-seq2 检出**；10x droplet 灵敏度不足以稳定捕获，属平台层落差，见 [[harmony_sc_sn_integration_cd45_hcc_zhang2019]]）; motif:IRF4[r4]
- **Lineage exclusion** (`RNA`): -CD3E[r4], -MS4A1[r4], -C1QA[r4]
- **Protein** (`FACS/mIHC`): +CD11C[r4], +LAMP3[r4], +CD80[r4], +PD-L1[r4], -CD3[r4], -CD68[r4]
- **Tissue preference (Ro/e)**: 肿瘤富集；FACS 验证 `CD11c+ LAMP3+` 占比肿瘤 > 癌旁肝（p=0.0007）[r4]
- **Origin (RNA velocity)**: 由 cDC1（1.5%，22/1,465）与 cDC2（0.98%，4/410）成熟而来[r4]；整合后 **129 个 10x `CLEC9A+` 细胞被重新指派为 LAMP3+ DC**，是 droplet 数据中捕获到的 cDC1→LAMP3+ 过渡证据[r4]
- **Migration**: 全部 DC 亚群中**迁移评分最高**；tumor→LN 速度方向显著占优（p=4.08e-6, OR=3.03），肿瘤与肝门 LN 间共享线粒体突变谱系[r4]
- **Not to ascites**: 无 LAMP3+ DC 向腹水的迁移证据[r4]
- **Spatial / niche**: IHC 确认 PD-1+ T 细胞与 PD-L1+(CD80+) LAMP3+ DC **物理毗邻**[r4]；信号枢纽轴见 [[lamp3_dc_pd1_tim3_immune_hub_hcc]] 与 [[nectin2_cd226_tigit_nk_differential_axis]]

### Homo sapiens · Hepatic Lymph Node (HCC, LN)
- **RNA** (`10x + SMART-seq2`): *inherits Liver (HCC, treatment-naive)* + 共享肿瘤侧线粒体突变谱系，作为 tumor→LN 迁移的目的地读数[r4]

### Homo sapiens · Blood (HCC)
- **RNA** (`10x`): 循环 naive blood DC 中**基本缺如**（本状态不在血流 DC 池中）[r4]

### Homo sapiens · Multi-tissue Reference (cross-tumor conservation)
- **RNA** (`scRNA`): 与肺癌 "activated DCs"（**hDC3-like**）及乳腺癌 cDC1/cDC2/pDC-derived LAMP3+ 签名重叠，跨瘤种保守[r4]

## Distinguishing

- **vs [[dendritic_cell]] (cDC2, c59_cDC_IL1B)**: LAMP3+ mregDC 获得迁徙程序 `+CCR7/+LAMP3/+FSCN1/+CD83` 并获得 `+CD274(PD-L1)`，cDC2 停留于 `CD1C/FCER1A` 与 `IL1B/CXCL8` 炎性细胞因子态[r1]。
- **vs cDC1 (`c57_cDC_CLEC9A`, NMF1)**: cDC1 为 `+CLEC9A/+XCR1`、属 NMF1 负荷簇；mregDC 为 `-CLEC9A`、属 [[tme_program_tumor_enriched_nmf4]]，二者 NMF 归属相反[r1]。
- **vs [[macrophage]]**: mregDC 保留 `+FLT3/+HLA-DRA/+CD11C` 且 `-C1QA/-C1QB/-CD163`，可与 SPP1+ TAM 区分（见 [[spp1_macrophage]]）[r1,r2]。

<!-- merged from dc_lamp3_cd80_ccr7_mature_migratory -->
- **vs [[lamp3_dendritic_cell]]**: 同一 `LAMP3/CCR7` 程序的 mregDC 通用页；本页为 HCC 侧的具体状态读数（`ZBTB46+`、tumor→LN 速度方向、腹水阴性方向性），通用 mregDC 语义仍以 [[lamp3_dendritic_cell]] 为真相源[r4]。
- **vs [[cdc2_cd1c_fcer1a_clec10a_hcc_tumor]]**: cDC2 停留于 `+CD1C/+FCER1A/+CLEC10A`、无 `CCR7/LAMP3` 迁移程序与 `PDCD1LG2/NECTIN2`；本状态为 `lo:CD1C` 并获得迁徙/检查点程序[r4]。
- **vs [[cdc1_clec9a_xcr1_cadm1_hcc_tumor_resident]]**: cDC1 为 `+CLEC9A/+XCR1/+CADM1` 且肿瘤**驻留**、不向腹水迁移；本状态 `lo:CLEC9A` 且携带 LN 迁移程序[r4]。
- **vs [[macrophage]]**: 保留 `+FLT3/+HLA-DRA/+CD11C`、`-C1QA/-CD68`[r4]。

## Annotation Pitfalls

- **与 cDC2/单核的过渡态争议**：`LAMP3+` DC 被广泛视为 cDC2 活化终末态而非独立谱系；本文未做谱系追踪，注释时保留为 state 而非 lineage，避免与 [[dendritic_cell]] 兄弟页重复[r1]。
- **`CCR7` 与 T 区 DC / 成纤维 `CCL19+` 共标**：TLS 相关 fibroblast（c75_Fibro_CCL19）同样表达 `CCR7` 配体轴，须用 `+CD11C/+HLA-DRA/-PDGFRA` 拆开[r1]。
- **PD-L1 转录–蛋白解耦**：`CD274` mRNA 在 3' scRNA 中 dropout 高（见 [[scrna_10x_3p]]）；本文的 "PD-L1-hi ligand" 论断来自配受体（CellChat）推断而非蛋白验证，属 correlational[r1]。
- **recruiter 论断为 CellChat 相关性**：作者明确 caveat NMF 模块与 CellChat 仅反映共变，未证明定向趋化[r1]。

<!-- merged from dc_lamp3_cd80_ccr7_mature_migratory -->
- **`ZBTB46` 只能由全长平台读取**：10x 3' droplet 中 `ZBTB46` dropout 高，勿据此否定 LAMP3+ DC 身份（见 [[harmony_sc_sn_integration_cd45_hcc_zhang2019]]）[r4]。
- **与 cDC1 的簇边界是连续的**：129 个 `CLEC9A+` 细胞在 Harmony 整合后被重新指派，说明 `CLEC9A` 单基因不足以划定 cDC1/LAMP3+ DC 边界[r4]。
- **状态而非谱系**：本页按 `cell_state` 建页（`parent: lamp3_dendritic_cell`），因 RNA velocity 显示其由 cDC1 与 cDC2 **两条**上游汇入[r4]。
- **维生素 D 可阻断**：成熟抑制剂维生素 D 抑制 `CD83/LAMP3` 并阻断迁移（见 [[dc_maturation_migration_invitro_axis]]）[r4]。
- **体外可诱导**：经 LPS+IFNγ、poly I:C 或 CD40L 由 cDC2/pDC 诱导而来（**AS-DC 不可**），见 [[dc_maturation_migration_invitro_axis]]）[r4]。

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Zhang, Q., He, Y., Luo, N., Patel, S. J., Han, Y., Gao, R., ... & Zhang, Z. (2019). Landscape and dynamics of single immune cells in hepatocellular carcinoma. Cell, 179(4), 829-845.e20. 10.1016/j.cell.2019.10.003 | year: 2019 | if: 45.5 | weight: 42

## Notes

- Canonical Cell Ontology anchor: `CL:0001002`[r3]。
- 关联程序页：[[tme_program_tumor_enriched_nmf4]]；对立程序：[[tme_program_tissue_reconstruction_nmf5]]。

<!-- merged from dc_lamp3_cd80_ccr7_mature_migratory -->
- Canonical Cell Ontology anchor: `CL:0001002`（成熟 DC — Cell Ontology 中未对 LAMP3+/mregDC 状态单列 ID，故沿用成熟 DC 锚点）[r4]。
- 本页的 `parent` 指向 [[lamp3_dendritic_cell]]（通用 mregDC 页），不指向 context。
- 与腹水的关系为**阴性方向性**（不迁移至腹水），见 [[ascites_lymphocyte_blood_myeloid_tumor_origin_asymmetry]] 的髓系肿瘤来源读数。
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `dc_lamp3_cd80_ccr7_mature_migratory` (`LAMP3+ Mature Lymph-Node-Migratory Dendritic Cell (DC-c4-LAMP3)`) into `lamp3_dendritic_cell` with lossless `[rN]` preservation.
