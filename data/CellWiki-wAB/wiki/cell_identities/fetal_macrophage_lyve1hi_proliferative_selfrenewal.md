---
id: fetal_macrophage_lyve1hi_proliferative_selfrenewal
type: cell_identity
granularity: cell_state
title: LYVE1-hi Proliferative Fetal Macrophage — Early-Gestation Self-Renewing State (high cycling fraction across all organs)
aliases: [LYVE1hi macrophage (fetal), LYVE1-hi fetal macrophage, Prenatal LYVE1hi macrophage, Early-gestation self-renewing macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_lyve1_resident, fetal_macrophage_mhcii_hi_late_gestation, monocyte, endothelial_lyve1_lymphatic]
core_signature:
  rna:
    pos: [LYVE1, CD68, C1QA, MRC1, MKI67]
    neg: [HLA-DRA, CD3E, PROX1]
---

# LYVE1-hi Proliferative Fetal Macrophage — Early-Gestation Self-Renewing State

> **最早孕周**的巨噬细胞状态：`LYVE1-hi` 且**所有器官中增殖比例最高**，被读作胎儿巨噬细胞的**自我更新**潜能；**无广泛对应的成人状态**。

## Contexts

### Homo sapiens · Multi-organ (fetal, early gestation 4–17 pcw)
- **RNA** (`10x 3' scRNA-seq`): +LYVE1[r1], +CD68[r1], +C1QA[r1], +MRC1[r1], 高 cycling fraction +MKI67[r1], -HLA-DRA（相对低，见 MHCIIhi 态）[r1], -PROX1[r1], -CD3E[r1]
- **Abundance axis**: 在**所有被采样器官**中均以最早孕周为主；随孕周推进其占比下降，让位给晚期态[r1]
- **Proliferation**: **跨器官最高的 cycling 比例**（本文巨噬细胞 8 个分组中的增殖信号主要落于此态；另有独立的 proliferating 簇以卵黄囊最高）[r1]
- **Self-renewal read**: 高增殖比例被解释为**组织内自我更新**（而非单核细胞持续补充）的证据[r1]
- **Tissue distribution**: 卵黄囊、肝、骨髓、胸腺、脾、MLN、皮肤、肾、肠等多器官可回收[r1]

### Homo sapiens · Multi-organ (adult)
- **No broad counterpart**: 成人巨噬细胞**多数与产前巨噬细胞分开聚类**——按「发育状态」而非全局保守对应[r1]
- **Adult LYVE1+ macrophages are a different state**: 成人 `LYVE1+ FOLR2+` 组织驻留巨噬细胞（如 [[macro_lyve1_resident]]）是**成熟的、独立的状态**，缺乏本态的**高增殖/自更新**读出，不可与本态互相套用[r1,r2]

## Distinguishing

- **vs [[macro_lyve1_resident]]（成人 LYVE1+ FOLR2+ 组织驻留巨噬细胞）**: 共享 `LYVE1` 这一 marker，但本态的门控轴是**发育期 + 高 cycling fraction**，而后者是成熟驻留态（`+LYVE1 +FOLR2 +CD68 +C1QA +MRC1`，以血管周/神经周定位与 `-SPP1` 为判别，不含自更新读出）[r1,r2]。**禁止**用 `LYVE1+` 单基因把两者合并为同一 `cell_state`。
- **vs [[fetal_macrophage_mhcii_hi_late_gestation]]**: 本态为**最早孕周**、`LYVE1hi`、增殖高、MHC-II 相对低；晚期态以 **MHC-II 获取（~10–12 pcw）与免疫效应基因上调**为轴[r1]。两者沿孕周呈**时间互补**，不是并列的器官特异亚型。
- **vs [[monocyte]] / [[fetal_monocyte_ccr2_hi_proliferative_egress]]**: 单核细胞为 `+FCN1 +VCAN +S100A8/A9`、缺 `C1QA/MRC1`；本态为 `+C1QA +MRC1 +CD68`，属组织巨噬细胞[r1,r2]。
- **vs [[endothelial_lyve1_lymphatic]]**: `LYVE1` 非髓系专属——淋巴管内皮亦表达；须以 `+CD68/+C1QA` 与 `-PROX1/-PECAM1` 门控[r1,r2]。

## Annotation Pitfalls

- **`LYVE1` 的一基因多读**：淋巴管内皮（`PROX1+`）、部分血管内皮与本态共享 `LYVE1`；单基因阳性不得判为巨噬细胞，必须叠 `+CD68/+C1QA` 且 `-PROX1`[r1,r2]。
- **高增殖 ≠ 独立 proliferating 簇**：本文既有本态携带的高 cycling fraction，也有一个**独立的 proliferating 巨噬细胞簇**（卵黄囊最高）；引用「proliferating macrophage」时必须说明所指是哪一个[r1]。
- **「无成人对应物」的表述边界**：作者的原话是成人巨噬细胞**多数聚类分开**、按发育状态匹配；这**不等于**成年组织中不存在 `LYVE1+` 巨噬细胞（成人 `LYVE1+ FOLR2+` 明确存在，只是状态不同）[r1,r2]。不得把本态读作「LYVE1+ 巨噬细胞在成人消失」。
- **自更新是推断，不是谱系证据**：高 cycling fraction 只给出**增殖能力**的相关性证据；本文未做克隆条形码或命运图谱，故「自我更新」为解释性读法[r1]。
- **组织解离偏置**：胚胎组织体积小、酶解方案统一，脆弱巨噬细胞的捕获效率可能随器官不同；跨器官 cycling 比例的绝对值不宜直接相互比较[r1]。

## References

- [r1] Suo, C., et al. (2022). Mapping the developing human immune system across organs. Science. 10.1126/science.abo0510 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`[r3]. Modelled as a **developmental `cell_state`** of [[macrophage]] (`parent: macrophage`).
- 与 [[fetal_macrophage_mhcii_hi_late_gestation]] 构成胎儿巨噬细胞的**时间两态**（早孕自更新 ⇄ 晚孕免疫效应）；共享的早孕促炎/血管生成程序见 [[fetal_macrophage_proinflammatory_angiogenesis_morphogenesis_program]]。
- 胎儿巨噬细胞 8 个分组中，本态与其他 7 个（iron-recycling/erythrophagocytic、MHCIIhi、Kupffer-like、microglia-like TREM2hi、osteoclasts、proliferating 等）的关系见 [[suo2022_developing_human_immune_system_cross_organ_atlas]]。