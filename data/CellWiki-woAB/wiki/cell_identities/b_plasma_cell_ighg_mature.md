---
id: b_plasma_cell_ighg_mature
type: cell_identity
granularity: cell_type
title: Mature IgG Plasma Cell
aliases:
- c16_PC_IGHG
- c16_PC_IGHG1
- PC_IGHG
- Tumor IgG plasma cell
- IgG ASC
cl_id: CL:0000786
parent: plasma_cell
confused_with:
- plasma_cell
- iga_plasma_cell
- b_plasmablast_early_mhc2_ms4a1_ltb
- b_plasmablast_mki67
core_signature:
  rna:
    pos:
    - IGHG1
    - MZB1
    - XBP1
    - JCHAIN
    - PRDM1
    - SDC1
    lo:
    - HLA-DRA
    - CD74
    - CCR10
    neg:
    - MS4A1
    - PAX5
    - MKI67
  protein:
    pos:
    - CD138
    - CD38
    - IgG
    neg:
    - CD20
  chromatin:
    motifs:
    - XBP1
    - IRF4
---

# Mature IgG Plasma Cell

> Terminally differentiated, **MHC-II–low** IgG-secreting plasma cell of the pan-cancer TIB atlas; **tumor-enriched** and **more clonally expanded in tumor than in adjacent non-tumor (ANT)** tissue [r1].

## Contexts

### Homo sapiens · Pan-cancer (tumor)
- **RNA** (`10x scRNA`): +IGHG1[r1], +MZB1[r1], +XBP1[r1], +JCHAIN[r1], +PRDM1[r1], +SDC1[r1]; **MHC-II-low** — lo:HLA-DRA[r1], lo:CD74[r1]; **CCR10-low** profile (与 [[iga_plasma_cell]] 相反)[r1]; -MS4A1[r1], -PAX5[r1], -MKI67[r1]
- **Isotype calling**: 成熟 PC 的 isotype **由 BCR 推断（CellTypist 辅助）**，而非仅凭 `IGHG1` 转录本；作者 caveat 明确 PC isotype 部分为推断结果[r1]
- **Compartment enrichment**: **tumor-enriched**（血富集的是 [[b_plasmablast_early_mhc2_ms4a1_ltb]] 的 c18，ANT 富集的是 [[iga_plasma_cell]]）[r1]
- **Clonal expansion** (`TRUST4` + `DefineClones.py`, 克隆 = ≥2 cells): **tumor IgG ASC 比 ANT IgG ASC 更克隆扩增**；Bgc 与 ASC 的扩增程度高于 Bn/Bm[r1]
- **CSR** (isotype 按基因组 5′→3′ 坐标排序，下游共享频率 = 转换频率): 肿瘤内呈 **IgG1 优势**，可见来自上游 IgM/IGD 的克隆共享以及 **IgG3→IgG1 转换**；同时 **IGHA1/IGHA2 在肿瘤中下降**[r1]
- **SHM**: 落在 1–5% 与 >5% 档（Bm/Bgc/ASC 均为中-高档）[r1]
- **Spatial** (`mIHC`): ASC = `CD79a+CD27+CD138+`，位于 **TLS perimeter**，且**最富集于紧邻癌细胞处**；`CD138+` PC 亦见于肿瘤/纤维化间质[r1]
- **Copy-number / effector axis**: 肿瘤 IgG 侧配对的 Fc 受体为 **FcγR**，广泛表达于 **NK 细胞与多个巨噬细胞亚群**；与之对照 FcαR 分布受限（FcαR 限制性 vs FcγR 广谱，构成 IgA→IgG 转换的效应学含义）[r1]
- **Clone relation with TAAB**: 与 [[taab_b_abc_fcrl4]] 共享 BCR 克隆的 ASC **呈 IGHG1 偏倚**[r1]

### Homo sapiens · Pan-cancer (adjacent non-tumor, ANT)
- **Δ clonal expansion**: ANT 侧 IgG ASC 亦存在，但克隆扩增程度低于肿瘤侧[r1]
- **Δ isotype composition**: 肿瘤相对于 ANT 呈 IgA 下降 / IgG（尤其 IgG1）上升方向[r1]

## Distinguishing

- **vs [[iga_plasma_cell]]（c17）**: IgA PC 为 `+IGHA1/+IGHA2`、**CCR10-high**（mucosal homing）、**ANT/黏膜富集**；本页 IgG PC 为 `+IGHG1`、**CCR10-low**、**肿瘤富集**。在 CRC 中空间上亦分离：IgA⁺ 聚集于邻近肿瘤的黏膜，IgG⁺ 位于肿瘤内部[r1]
- **vs [[plasma_cell]] (通用锚点)**: 通用 PC 门控共享 `+MZB1/+SDC1/+XBP1/+PRDM1/-MS4A1`；本页新增判据是 **MHC-II-low** + BCR-defined `IGHG1` + 肿瘤富集 + 克隆扩增[r1]
- **vs [[b_plasmablast_early_mhc2_ms4a1_ltb]] (c18/c19/c20)**: early-PC **保留 MHC-II**，c19/c20 还保留中等 `MS4A1`；本页为已成熟、MHC-II-low、`MS4A1` 阴性的终末态[r1]
- **vs [[b_plasmablast_mki67]] (cycling ASC)**: 增殖型 ASC 为 `+MKI67/+STMN1/+TOP2A` 且 IgG 偏倚；本页为终末静息态 `-MKI67`（本文把 cycling B 依父谱系重分配，未作为独立类型）[r1]
- **vs [[iga_plasma_cell]] (c46_PlasmaB_IGHA1, CRC 图谱)**: 后者为 normal-enriched 的 IgA ASC（NMF5 负荷）；本页为 tumor-enriched IgG ASC，二者在 enrich 方向上对立[r1]

## Annotation Pitfalls

- **`IGHG1` 转录本 ≠ isotype 事实**: Ig 转录本丰度极高且存在 **ambient RNA** 污染（见 [[ambient_rna_contamination]]），单凭 `IGHG1` 判 IgG PC 易误判；本文以 BCR 重建定 isotype，纯 3′ scRNA 缺 BCR 时须保守标注[r1]
- **MHC-II-low 是相对量**: 10x 3′ 下 `HLA-DRA/CD74` 在 PC 中本就易 dropout，须以「相对 other ASC 更低」表述，不作绝对阴性。
- **isotype 与 CSR 的机械推断**: CSR 频率由「下游 isotype 的克隆共享频率」间接推算（isotype 坐标排序 5′→3′），并非直接观测转换事件；`IgG3→IgG1` 的方向性属统计推断[r1]
- **FcγR 广谱性为表达注释层面**: NK/巨噬 FcγR 存在性来自图谱表达注释，非功能实验；不可据此断言 IgG 的效应功能必然更强[r1]
- **antibody-based IgG 检测与 CellTypist 推断并存**: 文中 PC isotype 部分由 CellTypist 推断，与 BCR 推断两套口径未完全互相校验（见 contradictions.md）。
- **簇编号本地化**: `c16` 属 Yang 2024 编号体系，不与本工作区其他文献簇号对应。

## References

- [r1] Yang, Y., et al. (2024). Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes. Cell. 10.1016/j.cell.2024.06.038 | year: 2024 | if: 45.5 | weight: 44.5
- [r2] https://pan-b.cancer-pku.cn | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_b_cell_atlas_yang2024]]。
- 上位页：[[plasma_cell]]（`CL:0000786`）。
- 相关特征/检测页：[[tib_bcr_isotype_switching_shm_program]]、[[trust4_bcr_reconstruction]]、[[il21_cxcl13_cd4_t_taab_axis]]（IL-21 轴与 IgG1 偏倚克隆共享）。
- 无 paired TLS 单细胞空间注释（作者 caveat）；TLS perimeter 定位来自 mIHC 而非 scRNA 坐标[r1]。