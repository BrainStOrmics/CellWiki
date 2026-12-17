---
id: memp_megakaryocyte_erythroid_mast_progenitor
type: cell_identity
granularity: cell_type
title: MEMP — Megakaryocyte-Erythroid-Mast Progenitor
aliases: [MEMP, Megakaryocyte-erythroid-mast progenitor, megakaryocyte-erythroid-mast progenitor, FL MEMP, MK-erythroid-mast progenitor]
cl_id: CL:0001060
parent: fetal_liver_hsc_mpp_central_node
confused_with: [fetal_liver_hsc_mpp_central_node, erythroblast_fetal_haemoglobin_switch, mast_cell]
core_signature:
  rna:
    pos: [TAL1, KLF1, F11R, PBX1, MEIS1, HES1]
    neg: [MLLT3, CLEC9A, MS4A1, MPO]
  protein:
    pos: [CD34]
    neg: [CD38]
---

# MEMP — Megakaryocyte-Erythroid-Mast Progenitor

> 位于 [[fetal_liver_hsc_mpp_central_node]] **下游的第一个共有祖细胞**：在 PAGA 连通图上被解析为连接 HSC/MPP 与红系-巨核-肥大三条分支的共同中间体，并可由 FDG 反向回连[r1]。其定义特征是**同时携带三套谱系规格化（specification）模块**，而非单一谱系 marker：红系 `TAL1`/`KLF1`、巨核 `F11R`/`PBX1`/`MEIS1`、肥大 `HES1`[r1]。

## Contexts

### Homo sapiens · Liver (fetal / 6–17 PCW)
- **RNA** (`10x 3' v2`): +TAL1[r1], +KLF1[r1], +F11R[r1], +PBX1[r1], +MEIS1[r1], +HES1[r1], -MLLT3[r1], -CLEC9A[r1]
- **三套规格化模块（本文核心读出）**： erythroid = `TAL1`/`KLF1`；megakaryocyte = `F11R`/`PBX1`/`MEIS1`；mast cell = `HES1`[r1]
- **拓扑位置**：PAGA 上 HSC/MPP → MEMP → {早期红系母细胞, 巨核, 肥大}；FDG 上 MEMP 为 HSC/MPP central node 的直接下游，红系方向由 MEMP 继续延伸至 [[erythroblast_fetal_haemoglobin_switch]][r1]
- **红系出口**：MEMP 下游为 early → mid → late erythroblast；血红蛋白链的时序切换（Gower 1/2 → 胎儿型）在红系出口读出（见 [[fetal_haemoglobin_gower_to_fetal_switch]]）[r1]
- **微环境**：肝内造血岛位于血窦（sinusoid）内及肝细胞聚集体周围；MEMP 与 [[vcam1_erythroblastic_island_macrophage]] 的空间关系由 VCAM1–ITGA4 轴推断（CellPhoneDB）[r1]
- **Cross-platform**：SMART-seq2 分选细胞经 FDG 投影可回收与 10x MEMP 对应位置，支持该中间体的存在不依赖单一化学平台[r1]

### Homo sapiens · Other fetal tissues (Skin / Kidney / Yolk sac)
- **RNA** (`10x 3' v2`): MEMP **是 NLT 中仍可回收的少数造血祖细胞之一**——胎儿皮肤、胎儿肾与卵黄囊均检出 MEMP[r1]
- **NLT MEMP 表型**：表达 **`MYL4`**、**`MKI67`** 及早期红系基因；`MKI67`/细胞周期状态在 NLT 经流式确认[r1]
- **Kidney caveat**：胎儿肾**完全没有红系细胞**，即 MEMP（或其等价祖细胞）≠ 红系产出——肾内 MEMP 不等于在肾内进行红细胞生成[r1]
- **Skin erythropoiesis**：皮肤 MEMP `MYL4+ MKI67+` 与皮肤内 GYPA+ 有核红系细胞共存，被作者作为**皮肤原位髓外红细胞生成**的证据（见 [[extramedullary_erythropoiesis_fetal_skin]]）[r1]
- **Yolk sac** (2–3 PCW): 存在带胚胎型球蛋白的原始红系，其上游同源祖细胞与 MEMP 相对位置一致[r1]

## Distinguishing

- **vs [[fetal_liver_hsc_mpp_central_node]]**: HSC/MPP 为 `+MLLT3 +CLEC9A -MPO`、缺少成型谱系模块，仅有 *biased priming*；MEMP 的关键判别是**规格化模块已上线**（`KLF1/TAL1` 或 `F11R/PBX1/MEIS1` 或 `HES1`）且 `MLLT3`/`CLEC9A` 下降[r1]
- **vs [[erythroblast_fetal_haemoglobin_switch]]**: MEMP 不表达成熟球蛋白与 `GYPA` 蛋白级红系表型；出现 `HBZ/HBE1` → `HBA1/HBG2` 球蛋白谱即已进入早期母细胞段[r1]
- **vs [[fetal_neutrophil_myeloid_progenitor]]**: 后者以颗粒酶模块 `AZU1/PRTN3/ELANE/MPO` + `LYZ` 定义；MEMP 为 `-MPO`[r1]
- **vs 肥大细胞（mast cell）终末态**: MEMP 仅带 `HES1` 肥大规格化信号，**不含**成熟肥大细胞颗粒与表型；本文所见的肥大细胞在 Giemsa 细胞离心片上呈 **hypogranular**，且同样存在于卵黄囊[r1]
- **`F11R`/`PBX1`/`MEIS1` 三连是巨核规格化模块而非巨核细胞判据**：真正巨核以倍性与巨核细胞形态/`PPBP`-类腔室确认[r1]

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **命名来源**：本文提出 MEMP 作为「megakaryocyte-erythroid-mast progenitor」的统一祖细胞；`CL:0001060` 仅作本体层级借用（血细胞祖细胞），**不表示 CL 中有与 MEMP 等价的既有类型**
- **为何不拆三页**：MEMP 本身是一个**单节点多出口**的祖细胞，三条谱系尚未分离；本文未给出稳定的三基因亚群，故不建 `cell_state` 子页
- **Caveat — NLT 中无完整红系输出**：肾有 MEMP 而无红系细胞、皮肤有 MEMP + GYPA+ 细胞，说明「MEMP 存在」不等于「该组织进行红细胞生成」，必须结合 GYPA/球蛋白与原位证据[r1]
- **Caveat — 肥大细胞的 hypogranular 形态**：Giemsa 细胞离心片显示肥大细胞颗粒不足，提示 fetal 期肥大细胞的经典形态判据可能不适用[r1]
- **Caveat — 祖先推断为计算性**：PAGA/FDG 连通性 + 扩散图伪时序，未做克隆条形码或体外分化验证；「MEMP 为共同祖细胞」应读作拓扑与转录支持的三能祖细胞**候选**[r1]
- **Conflict status**：本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目
- Related: [[fetal_liver_hsc_mpp_central_node]], [[erythroblast_fetal_haemoglobin_switch]], [[extramedullary_erythropoiesis_fetal_skin]], [[fetal_haemoglobin_gower_to_fetal_switch]]; context [[popescu2019_human_fetal_liver_haematopoiesis]]