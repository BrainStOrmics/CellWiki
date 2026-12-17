---
id: b_plasmablast_early_mhc2_ms4a1_ltb
type: cell_identity
granularity: cell_state
title: Early Plasma Cell (MHC-II-Retaining Plasmablast Compartment)
aliases:
- c18_early-PC_MS4A1-low
- c19_early-PC_LTB
- c20_early-PC_RGS13
- early-PC
- early plasma cell
- pre-ASC
cl_id: CL:0000980
parent: plasma_cell
confused_with:
- b_plasmablast_mki67
- b_plasma_cell_ighg_mature
- iga_plasma_cell
- plasma_cell
- germinal_center_b_lz_dz
core_signature:
  rna:
    pos:
    - XBP1
    - PRDM1
    - MZB1
    - HLA-DRA
    - CD74
    - LTB
    - RGS13
    lo:
    - MS4A1
    - SDC1
    neg:
    - MKI67
    - CD3E
  protein:
    pos:
    - CD38
    - CD27
    neg:
    - CD20
---

# Early Plasma Cell (MHC-II-Retaining Plasmablast Compartment)

> Three transcriptionally distinct **early plasma cell / plasmablast** states bridging activated B cells and terminally differentiated plasma cells in the pan-cancer TIB atlas: `c18_early-PC_MS4A1-low`, `c19_early-PC_LTB`, `c20_early-PC_RGS13`. All three **retain MHC-II**; c19 and c20 retain moderate `MS4A1`, and c20 shares BCR clones with the germinal center [r1].

## Contexts

### Homo sapiens · Pan-cancer (blood / tumor / ANT)
- **RNA** (`10x scRNA`): shared — +XBP1[r1], +PRDM1[r1], +MZB1[r1], **+HLA-DRA / +CD74 (MHC-II retained)**[r1]; **lo:MS4A1** (c18) vs **moderate MS4A1** (c19, c20)[r1]; -MKI67[r1], -CD3E[r1]
- **State split**:
  - `c18_early-PC_MS4A1-low`: `MS4A1`-low 版 early-PC；**blood-enriched**（血富集四簇之一：c01, c04, c09, c18）[r1]
  - `c19_early-PC_LTB`: 保留中等 `MS4A1`，`LTB`-high；淋巴毒素 B 提示淋巴组织/TLS 相关程序[r1]
  - `c20_early-PC_RGS13`: 保留中等 `MS4A1`，`RGS13`-high；**与 Bgc 共享 BCR 克隆**，支持其 **GC 起源**[r1]
- **Transition partner**: c20 与 [[germinal_center_b_lz_dz]]（c12/c13）共享克隆，是「GC → ASC」轴在本文的直接克隆证据；GC 侧 `AICDA/BCL6/MEF2B/RGS13` 亦为 c20 的标记基因之一[r1]
- **Clonal expansion** (`TRUST4` + `DefineClones.py`, 克隆 ≥2 cells, 阈值 0.144): ASC 整体克隆扩增程度高于 Bn/Bm；early-PC 属 ASC 组的扩增行为[r1]
- **SHM**: ASC 落在 1–5% 与 >5% 档（仅 10x 5′ 细胞可计算）[r1]
- **Depletion/remodeling**: 成熟 PC（[[b_plasma_cell_ighg_mature]]）为 **MHC-II-low** 终末态；early-PC 的 MHC-II 保留是区分两阶段的核心，MHC-II 丢失标志 early-PC → 成熟 PC 的过渡[r1]
- **Spatial** (`mIHC`): ASC = `CD79a+CD27+CD138+` 位于 **TLS perimeter**，最富集于邻近癌细胞处；分化中的 early-PC 与成熟 PC 在该空间内混居，本文未做 early-PC 专属 mIHC 门[r1]

## Distinguishing

- **vs [[b_plasmablast_mki67]] (c15_cycling_ASC, MKI67/STMN1/TOP2A, IgG-skewed)**: 该页为**增殖态** ASC；本页三态为 `-MKI67` 的 MHC-II-retaining early-PC。二者互补（一边是细胞周期，一边是分化阶段），不互斥但门控不同[r1]
- **vs [[b_plasma_cell_ighg_mature]] (c16) / [[iga_plasma_cell]] (c17)**: 成熟 PC 为 **MHC-II-low**、`MS4A1` 阴性、SDC1 高；本页 **MHC-II 保留** 且 c19/c20 保留中等 `MS4A1`[r1]
- **vs [[b_cell]] (Bn/Bm)**: 早期 PC 已上调 `XBP1/PRDM1/MZB1` 分泌程序；Bn/Bm 的 `CD79A/CD79B` 与 MHC-II 虽在，但无分泌程序[r1]
- **vs [[germinal_center_b_lz_dz]]**: c20 与 Bgc 共享克隆但**不是 Bgc**：Bgc 为 `+BCL6/+AICDA/+MEF2B`、MKI67 阳性（DZ-like）；c20 为 `+XBP1/+PRDM1` 分泌程序启动、`-MKI67`[r1]

## Annotation Pitfalls

- **granularity 陷阱**: 本页打包了 c18/c19/c20 三个亚态（`cell_state`）。若后续需单态分别引用（如仅 c20 做 GC 起源论证），应拆为独立 `cell_state` 子页并以本页为 parent。
- **MHC-II 保留 = `HLA-DRA/CD74` 阳性**: 10x 3′ 下该信号与 PC 分泌程序并存，须与「ambient 污染」区分（见 [[ambient_rna_contamination]]）。
- **`MS4A1` 的"low/moderate"是相对量**: `MS4A1` 在 early-PC 为下降而非缺失，连续谱上阈值主观；c18 与 c19/c20 的差别不应作为硬门控。
- **克隆共享的统计前提**: 克隆定义依赖 `findThreshold` 门限（0.144，gamma/gamma 混合）与 per-patient 的 `DefineClones.py`；跨患者克隆不可比，c20–Bgc 共享只能在**同一患者内**解读[r1]
- **isotype 不确定性**: PC isotype 部分由 CellTypist 推断（作者 caveat）；early-PC 的 isotype 归属可信度弱于成熟 PC 的 BCR 判定。
- **簇编号本地化**: `c18/c19/c20` 属 Yang 2024 编号体系，不与本工作区其它文献的 `c18/c19/c20` 混用。

## References

- [r1] Yang, Y., et al. (2024). Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes. Cell. 10.1016/j.cell.2024.06.038 | year: 2024 | if: 45.5 | weight: 44.5
- [r2] https://pan-b.cancer-pku.cn | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_b_cell_atlas_yang2024]]；上位页：[[plasma_cell]]（`CL:0000786`）；CL 锚点用 plasmablast（`CL:0000980`）[r3]。
- 相关特征/检测页：[[tib_bcr_isotype_switching_shm_program]]、[[trust4_bcr_reconstruction]]、[[scvelo_velocyto_cellrank_trajectory]]。
- c20 与 Bgc 的克隆共享是本文支持「ASC 的 GC 起源」的关键证据之一；与 TAAB 起源未定形成对照（见 [[taab_b_abc_fcrl4]]）[r1]。