---
id: iga_plasma_cell
type: cell_identity
granularity: cell_type
title: IgA Plasma Cell (IGHA1+ Plasmablast/ASC)
aliases:
- IgA plasma cell
- IGHA1+ plasma cell
- c46_PlasmaB_IGHA1
- IgA ASC
- Mucosal plasma cell
- b_plasma_cell_igha_mature
- Mature IgA Plasma Cell
- c17_PC_IGHA
- c17_PC_IGHA1
- PC_IGHA
- Mucosal IgA plasma cell
- CCR10+ IgA ASC
cl_id: CL:0000786
parent: plasma_cell
confused_with:
- plasma_cell
- germinal_center_b_cell
- igg_plasma_cell
- b_plasma_cell_ighg_mature
- b_plasmablast_early_mhc2_ms4a1_ltb
core_signature:
  rna:
    pos:
    - IGHA1
    - IGHA2
    - JCHAIN
    - MZB1
    - XBP1
    - PRDM1
    - TNFRSF17
    - CCR10
    neg:
    - MS4A1
    - PAX5
    - MKI67
    - IGHG1
    lo:
    - HLA-DRA
    - CD74
    - IGHG1
  protein:
    pos:
    - CD138
    - CD38
    - IgA
    neg:
    - CD20
  chromatin:
    motifs:
    - XBP1
    - IRF4
---

# IgA Plasma Cell (IGHA1+ Plasmablast/ASC)

> Mucosal-type IgA-secreting plasma cell that dominates the normal colonic lamina propria and re-emerges in complete responders — the humoral anchor of the tissue-reconstruction program `NMF5`.

## Contexts

### Homo sapiens · Colon (CRC / neoadjuvant anti-PD-1)
- **RNA** (`10x 3' scRNA`): +IGHA1[r1], +IGHA2[r1], +JCHAIN[r1], +MZB1[r1], +XBP1[r1], +TNFRSF17[r1], -MS4A1[r1], -MKI67[r1], -IGHG1[r1]
- **Tissue enrichment**: **normal-enriched** 簇（肿瘤内比例低）[r1]
- **Response metric** (`Ti`, therapeutic index): **positive Ti** —— 丰度随疗效方向变化（normal-restoration ↔ good response）[r1]
- **Program coupling** (`NMF5`, tissue-reconstruction): c46_PlasmaB_IGHA1 为 NMF5 负荷簇；NMF5 在 **CR 升高、PR 下降**（ANOVA P=0.0425；CR pairwise P=0.0375），与 NMF4 近似反向[r1]
- **Compartment dynamics**: B cell 总体比例在 **CR 升高、PR 下降**[r1]

### Homo sapiens · Colon (adjacent normal, normal)
- **RNA** (`10x 3' scRNA`): 正常黏膜 B 谱系由 c40_NaiveB_IGHD 与 IgA 浆细胞构成；IgA ASC 是正常结肠分泌屏障的主要浆细胞群[r1]

<!-- merged from b_plasma_cell_igha_mature -->
### Homo sapiens · Pan-cancer (adjacent non-tumor / mucosa)
- **RNA** (`10x scRNA`): +IGHA1[r3], +IGHA2[r3], **hi:CCR10**[r3], +MZB1[r3], +XBP1[r3], +JCHAIN[r3]; lo:HLA-DRA[r3], lo:CD74[r3]; lo:IGHG1[r3]; -MS4A1[r3], -PAX5[r3], -MKI67[r3]
- **Compartment enrichment**: **ANT/黏膜富集**（外周血富集簇为 c01/c04/c09/c18；肿瘤富集簇为 c06/c07/c08/c16）[r3]
- **Δ in tumor**: **IGHA1/IGHA2 在肿瘤中下降**（与肿瘤内 IgG1 优势、IgG3→IgG1 转换、来自上游 IgM/IGD 及 IgG3 的克隆共享同时出现）[r3]
- **Spatial** (`mIHC` + CRC 空间观察): ASC = `CD79a+CD27+CD138+`，位于 **TLS perimeter** 并最富集于紧邻癌细胞处；在 **CRC 中 IgA⁺ 细胞聚集于邻近肿瘤的黏膜，而 IgG⁺ 细胞位于肿瘤内部** —— IgA 与 IgG 沿黏膜→肿瘤轴呈空间分层[r3]
- **Clonal expansion** (`TRUST4`): ASC 的克隆扩增程度高于 Bn/Bm；tumor IgG ASC 的扩增高于 ANT IgG ASC（IgA 侧未报告同等肿瘤富集扩增）[r3]
- **SHM**: 1–5% 与 >5% 档并存（Bm/Bgc/ASC 中-高档）[r3]
- **Effector axis (isotype contrast)**: IgA 侧对应的 **FcαR 分布受限**，而 IgG 侧 FcγR 广布于 NK 与多个巨噬细胞亚群 —— 该不对称性是「IgA→IgG 转换（IgA→IgG mechanics）」在效应层面的含义[r3]
- **Isotype calling**: 成熟 PC 的 isotype 由 **BCR 推断（CellTypist 辅助）**，不单凭 Ig 转录本[r3]

## Distinguishing

- **vs [[plasma_cell]] (IgG counterpart, c47_PlasmaB_IGHG1)**: IgA 浆细胞为 `+IGHA1/+IGHA2`、**normal-enriched、positive Ti、NMF5**；IgG 浆细胞为 `+IGHG1`、**tumor-enriched、NMF3/NMF4** —— 二者方向相反，是 `NMF5` vs `NMF4` 对立轴在体液侧的直观读数[r1]。
- **vs [[germinal_center_b_cell]]**: GCB 保留 `+MS4A1/+CD19/+BCL6/+MKI67`、`-SDC1/-MZB1`；IgA 浆细胞为 `-MS4A1/-PAX5`、`+MZB1/+SDC1/+JCHAIN`[r1]。
- **vs c48_PlasmaB_MKI67**: 增殖型浆细胞属 NMF1 负荷簇、`+MKI67`；本页 IgA 浆细胞为终末静息态 `-MKI67`[r1]。

<!-- merged from b_plasma_cell_igha_mature -->
- **vs [[b_plasma_cell_ighg_mature]] (c16)**：本页为 `+IGHA1/+IGHA2`、**CCR10-high**、ANT/黏膜富集；c16 为 `+IGHG1`、**CCR10-low**、肿瘤富集。二者方向相反，且 CRC 空间分离（IgA 在肿瘤邻近黏膜，IgG 在瘤内）[r3]
- **vs [[iga_plasma_cell]]（c46_PlasmaB_IGHA1，CRC 图谱，`IGHA1/IGHA2/JCHAIN`）**: **实为同一生物学实体的不同文献簇名**。c46 记录为 normal-enriched / positive Ti / NMF5 负荷；本页 c17 记录为 ANT/黏膜富集、CCR10-high。**合并时应复用既有 id 并把 `c17_PC_IGHA` 收入 aliases；当前两页并行（见 contradictions.md）**[r3]
- **vs [[plasma_cell]] (通用锚点)**: 共享 `+MZB1/+SDC1/+XBP1/+PRDM1/-MS4A1`；本页额外判据为 IgA isotype + CCR10-high + ANT/黏膜富集[r3]
- **vs [[b_plasmablast_early_mhc2_ms4a1_ltb]]**: early-PC 保留 MHC-II（`HLA-DRA+`）且 c19/c20 保留中等 `MS4A1`；本页为成熟 MHC-II-low、`MS4A1` 阴性态[r3]
- **vs [[b_plasmablast_mki67]]**: 增殖型 ASC 为 `+MKI67/+STMN1/+TOP2A`；本页 `-MKI67`[r3]

## Annotation Pitfalls

- **Ig 转录本污染（高优先级）**：`IGHA1/IGHA2/JCHAIN` 是全库最强 ambient 来源之一（见 [[ambient_rna_contamination]]、[[scrna_10x_3p]]）；判定 IgA 浆细胞须同时满足 `+MZB1/+SDC1/+XBP1/-MS4A1`，不能仅凭 `IGHA1` 阳性[r1]。
- **`IGHA1` 与 `IGHA2` 双基因叠加**：两者 3' 端序列高度同源，短读长下常共现，不代表双特异性；本页以 `+IGHA1` 为代表门控[r1]。
- **浆母细胞 vs 浆细胞的颗粒度**：本文 c46_PlasmaB_IGHA1 混合了 plasmablast 与成熟 ASC，未进一步拆分；如需分离增殖池，请用 c48_PlasmaB_MKI67 的 `+MKI67` 模块[r1]。
- **正常 vs 肿瘤的空间界定**：本文缺少淋巴管/淋巴结局域信息，`positive Ti` 是相关性指标（作者自陈 Pi/Ti 为 correlational），不可当作因果保护效应[r1]。

<!-- merged from b_plasma_cell_igha_mature -->
- **`IGHA1/IGHA2` 高同源 + 强 ambient 污染**: 须同时满足 `+MZB1/+SDC1/+XBP1/-MS4A1` 才判为 IgA PC；仅 `IGHA1+` 不作判据（见 [[ambient_rna_contamination]]）[r3]
- **`CCR10` 是 homing 程序读数而非身份门控**: CCR10 在 10x 3′ 中检出不稳定，且仅指示黏膜趋向性；缺 CCR10 表达的 IgA PC 仍成立。
- **isotype 由 BCR 而非转录本判定的必要性**: 作者 caveat 指出 PC isotype 部分依赖 CellTypist 推断；若数据集无 raw BCR 数据（本图仅 59,592 cells 有 raw data 可重建），isotype 标注可信度下降[r3]
- **ANT 的定义异质性**: "adjacent non-tumor" 含不同距离与炎症状态，黏膜 vs 黏膜下混杂；ANT 富集不可精确等价于"正常黏膜"。
- **簇编号本地化**: `c17` 属 Yang 2024 编号体系；与本工作区既有 `c46_PlasmaB_IGHA1` 的编号不可混用。
- **低丰度/稀疏**: ASC 在部分癌种极少（TIB 占 CD45⁺ 由 ~0% 到 29.5%），per-cancer IgA 结论须结合样本门槛（>50 B cells）。

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r3] Yang, Y., et al. (2024). Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes. Cell. 10.1016/j.cell.2024.06.038 | year: 2024 | if: 45.5 | weight: 44.5
- [r4] https://pan-b.cancer-pku.cn | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000786`[r2]（paper 未给出独立 IgA ASC 子类 CL；暂沿用 plasma cell 锚点）。
- 关联程序页：[[tme_program_tissue_reconstruction_nmf5]]（与 [[tme_program_tumor_enriched_nmf4]] 近似对立）。

<!-- merged from b_plasma_cell_igha_mature -->
- 上下文页：[[pan_cancer_b_cell_atlas_yang2024]]；上位页：[[plasma_cell]]（`CL:0000786`）。
- **待 curation 合并**: 与 [[iga_plasma_cell]] 为生物学等价实体，需在 curation 时按「先查后建」规则合并（保留双方 `[rN]`，只增不改）。
- 相关特征/检测页：[[tib_bcr_isotype_switching_shm_program]]、[[trust4_bcr_reconstruction]]。
- `CCR10-high` 与黏膜归巢的对应来自本文表达注释，未做趋化功能实验[r3]。
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `b_plasma_cell_igha_mature` (`Mature IgA Plasma Cell`) into `iga_plasma_cell` with lossless `[rN]` preservation.
