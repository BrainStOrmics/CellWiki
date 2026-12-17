---
id: vcam1_erythroblastic_island_macrophage
type: cell_identity
granularity: cell_state
title: VCAM1+ Erythroblastic Island Macrophage (CD68+ sinusoidal; Kupffer-cell-related)
aliases: [VCAM1+ EI macrophage, erythroblastic island macrophage, VCAM1+ macrophage, CD68+ VCAM1+ sinusoidal macrophage, FL VCAM1+ macrophage]
cl_id: CL:0000863
parent: kupffer_cell_cd163_vsig4
confused_with: [kupffer_cell_cd163_vsig4, erythroblast_fetal_haemoglobin_switch, macrophage]
core_signature:
  rna:
    pos: [VCAM1, CD68, SIGLEC1, ICAM4, CSF1R, CD163]
    neg: [F13A1, RNASE1, GYPA]
  protein:
    pos: [VCAM1, CD68]
    neg: [CD3]
---

# VCAM1+ Erythroblastic Island Macrophage

> 胎儿肝血窦内的 `CD68+ VCAM1+`（CD106）巨噬细胞状态，与 [[kupffer_cell_cd163_vsig4]] 同系（Kupffer-cell-related）但以 **`VCAM1`** 与红系造血岛（erythroblastic island, EI）搭桥为核心功能读出；**`F13A1` 阴性**——`VCAM1` 标记肝巨噬细胞、`F13A1` 标记皮肤巨噬细胞，构成组织印记的对照臂[r1]。该状态由 **SMART-seq2 与 100-cell mini-bulk** 双重验证为**独立状态**，而非聚类噪声[r1]。

## Contexts

### Homo sapiens · Liver (fetal / 6–17 PCW)
- **RNA** (`10x 3' v2`): +VCAM1[r1], +CD68[r1], +SIGLEC1[r1], +ICAM4[r1], +CSF1R[r1], +CD163[r1], -F13A1[r1], -RNASE1[r1]
- **独立性验证**：**SMART-seq2** 全长短读长细胞与 **100-cell mini-bulk** RNA-seq 均支持该群为独立状态（非双体、非聚类伪影）[r1]
- **EI 受体–配体轴（CellPhoneDB v2；14 例独立样本一致）**：巨噬细胞侧 **`VCAM1`** ↔ [[erythroblast_fetal_haemoglobin_switch]]（early/mid）侧 **`ITGA4`（CD49d）**、`ITGB1`、`SIGLEC1`、`ICAM4`、`SPN`[r1]
- **原位验证**：**8 PCW 肝 IHC** 显示 `VCAM1+` 巨噬细胞紧邻 `CD49d+ GYPA+` 细胞；**ImageStream** 检出 `GYPA+ CD68+` 双体（红系–巨噬细胞结合对）[r1]
- **空间（Hyperion IMC，8 & 15 PCW，1 μm/pixel）**：`CD68+` 血窦巨噬细胞位于血窦内并被 `GYPA+` 红系细胞环绕；造血岛分布于血窦与肝细胞聚集体周围，胆管已标记（见 [[hyperion_imaging_mass_cytometry_fetal_liver]]）[r1]
- **组织印记对照**：肝 = `VCAM1`；皮肤巨噬细胞 = `F13A1`/`CD163`/`RNASE1`；肾巨噬细胞 = `CD14`。**巨噬细胞转录组高度组织特异，会掩盖其发育起源**（作者明示）[r1]
- **微环境旁证**：同一肝 Kupffer 区室的 `TNFSF13B`（BAFF）随孕周上升，与 HSC/MPP 的 `NFKBIA` 下降相关（p=0.0245）[r1]（见 [[fetal_b_lineage_continuum_preprob_to_b]]）

### Homo sapiens · Skin (fetal)
- **RNA** (`10x 3' v2`): 皮肤巨噬细胞为 **`F13A1+`** 而非 `VCAM1+` —— 同一时间的肝/皮肤对照用于确立 `VCAM1` 的肝脏特异性[r1]

### Mus musculus · Fetal liver (cross-species reanalysis)
- **RNA** (`reanalysis`, Li et al. n=3): 小鼠 EI 巨噬细胞经再分析作跨物种对照，支持该状态的保守性（本文明确以再分析而非新实验支撑）[r1]

## Distinguishing

- **vs [[kupffer_cell_cd163_vsig4]]**: 二者同系（Kupffer-cell-related、`CD68+` 血窦定位），但 `VCAM1` 是**状态判别**（EI 搭桥态）；成熟稳态 Kupffer 门控 `CD163+ VSIG4+` 来自非患病成人肝图谱，**未**包含 `VCAM1`。判读时：胎儿肝 `CD68+ VCAM1+` → 本页；成人非患病肝 `CD163+ VSIG4+` → Kupffer 页。禁止用 `CD163` 单独在本页与 Kupffer 页之间切分（二者皆阳）[r1]
- **vs [[macrophage]]**: 本页为组织+状态限定的 `cell_state`，非泛巨噬；`-F13A1` 排除皮肤型印记
- **vs [[erythroblast_fetal_haemoglobin_switch]]**: 红系为 `GYPA+ CD68-`；`GYPA+ CD68+` 双体是黏附对而非新类型（singlet/doublet 组成差异 p=0.0194）[r1]
- **vs 单核来源炎性巨噬**: 本文未报告该群表达 `S100A8/A9/FCN1/VCAN` 单核程序；`CSF1R`+ 与血窦定位支持组织驻留读出[r1]

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **parent 选择说明**：`parent: kupffer_cell_cd163_vsig4` 而非 `macrophage`，因为本文明确把该群述为 **Kupffer-cell-related**；若后续在成人肝中确认其为独立谱系，应改写 `parent`
- **Caveat — 单一 marker 过载风险**：`VCAM1` 亦在内皮/基质表达；本页判型必须 `CD68+`（蛋白）共标，不能仅凭 `VCAM1+` 定本群
- **Caveat — 双体**：ImageStream 明确见到 `GYPA+ CD68+` 双体，故 scRNA 层面 `GYPA` 信号进入巨噬簇应优先怀疑双体/ambient，不得据以建新类型[r1]
- **Caveat — 起源不可由转录组反推**：作者明示巨噬细胞转录组的强组织特异性会掩盖 ontogeny；本群是否肝内原位产生抑或卵黄囊/单核来源，本文未解[r1]
- **Conflict status**：本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目
- Related: [[kupffer_cell_cd163_vsig4]], [[erythroblast_fetal_haemoglobin_switch]], [[hyperion_imaging_mass_cytometry_fetal_liver]], [[extramedullary_erythropoiesis_fetal_skin]]; context [[popescu2019_human_fetal_liver_haematopoiesis]]