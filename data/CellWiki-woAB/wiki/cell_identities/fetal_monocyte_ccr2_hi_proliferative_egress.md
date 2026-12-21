---
id: fetal_monocyte_ccr2_hi_proliferative_egress
type: cell_identity
granularity: cell_state
title: CCR2-hi Fetal Monocyte — Proliferation/Egress Intermediate (peripheral CCR2hi upregulate IL1B/TNF-α signaling)
aliases: [CCR2hi monocyte (fetal), CCR2-hi fetal monocyte, Prenatal CCR2hi monocyte, 3-subset monocyte trajectory midpoint]
cl_id: CL:0000576
parent: monocyte
confused_with: [fetal_monocyte_cxcr4_hi_bm_retention, macrophage, fetal_macrophage_lyve1hi_proliferative_selfrenewal, dendritic_cell]
core_signature:
  rna:
    pos: [CCR2, LYZ, S100A8, S100A9, FCN1, MKI67]
    neg: [CXCR4, C1QA, CD3E]
---

# CCR2-hi Fetal Monocyte — Proliferation/Egress Intermediate

> 人类胎儿单核细胞三态连续谱（**CXCR4hi → CCR2hi → IL1Bhi**）的**中段**：骨髓内以增殖程序为主、外周则以 `IL1B`/TNF-α 信号上调为特征；成人非淋巴组织中可回收其类似物。

## Contexts

### Homo sapiens · Bone marrow (fetal, 4–17 pcw)
- **RNA** (`10x 3' scRNA-seq`): +CCR2[r1], +LYZ[r1], +S100A8[r1], +S100A9[r1], +FCN1[r1], 增殖程序 +MKI67[r1], lo:CXCR4[r1], -C1QA[r1], -CD3E[r1]
- **Position in continuum** (`scArches`/轨迹推断): 三态单核细胞连续谱的**中段**，位于 [[fetal_monocyte_cxcr4_hi_bm_retention]] 之后、`IL1Bhi` 外周成熟态之前[r1]
- **Egress axis**: 富集**elevage/egress 相关转录程序**（`CCR2` 高），与 CXCR4hi 的骨髓滞留态形成方向相反的一对[r1]

### Homo sapiens · Peripheral non-lymphoid organs (fetal, 4–17 pcw)
- **RNA** (`10x 3' scRNA-seq`): *inherits Bone marrow (fetal)* + +IL1B[r1], TNF-α 信号上调[r1]
- **Abundance**: 在皮肤、肾、肠、脾、胸腺等外周器官中可回收[r1]
- **Adult counterpart**: 成人非淋巴组织中的单核细胞与**产前 `IL1Bhi` 与 `CCR2hi` 两态最为相似**；即该态**并非胎儿独占**，与 [[fetal_monocyte_cxcr4_hi_bm_retention]] 的胎儿限制性形成对照[r1]

## Distinguishing

- **vs [[fetal_monocyte_cxcr4_hi_bm_retention]]**: 滞留头端以 `+CXCR4`（响应骨髓成纤维细胞/成骨细胞的 `CXCL12`）、低增殖为门控，且**成人非淋巴组织无对应物**；本态为 `+CCR2`、+增殖/elevage 程序，且有成人类似物[r1]。两者是同一连续谱的两端，不可当作两个离散谱系。
- **vs `IL1Bhi`（外周成熟端）**: 本态在骨髓侧以增殖程序为主动轴；`IL1Bhi` 端则以 **IL1B / TNF-α 上调且成人样**为主导[r1]。骨髓来源的 CCR2hi 与外周 CCR2hi 的差异就在 TNF 方向的二次上调——两个部位引用时须写明「骨髓 CCR2hi」还是「外周 CCR2hi」。
- **vs [[macrophage]]**: 缺 `C1QA/B/C`、`MRC1(CD206)`、`CD163` 等成熟巨噬细胞门控，且保留 `LYZ`/`S100A8/A9`/`FCN1`[r1,r2]。
- **vs [[dendritic_cell]]**: 缺 `FLT3`、`CLEC9A`/`XCR1`（cDC1）、`CD1C`/`FCER1A`（cDC2）、`LILRA4`（pDC）程序[r1,r2]。
- **vs [[fetal_macrophage_lyve1hi_proliferative_selfrenewal]]**: 两者都带增殖信号，但本态属**单核细胞谱系**（`+CCR2 +LYZ +S100A8/A9`、无 `LYVE1`），而后者为 `LYVE1hi` 的组织巨噬细胞自更新态[r1]。

## Annotation Pitfalls

- **「CCR2hi」不是单一生物学实体**：同一名字在本文献里同时指**骨髓 CCR2hi（增殖主导）**与**外周 CCR2hi（IL1B/TNF-α 上调）**；跨组织引用时必须标注取材部位[r1]。
- **增殖信号 ≠ 独立增殖簇**：本文另有独立的 proliferating 巨噬细胞簇（卵黄囊最高）；本态的增殖基因是**状态轴的一部分**，不要与「proliferating cluster」混为一谈[r1]。
- **连续谱 ≠ 已证明的方向性**：`CXCR4hi → CCR2hi → IL1Bhi` 是由转录相似度与轨迹推断给出的**推断方向**，作者未做谱系追踪或克隆条形码[r1]；不得据此把该顺序当作已证实的发育时序。
- **与成人单核细胞注释体系的错位**：成人常规体系按 `CD14` classical / `FCGR3A`(CD16) non-classical 分类；本页为**发育态**划分（CXCR4/CCR2/IL1B 轴），两套体系不可直接互换[r1,r2]。
- **`CCR2` 的骨髓内表达低**：CCR2hi 的判别在骨髓侧较弱（该态以增殖基因为主），故纯骨髓数据中仅凭 `CCR2` 单基因易漏检[r1]。

## References

- [r1] Suo, C., et al. (2022). Mapping the developing human immune system across organs. Science. 10.1126/science.abo0510 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000576`[r3]. Modelled as a **developmental `cell_state`** of [[monocyte]] (`parent: monocyte`).
- 单核细胞三态连续谱的完整链条见 [[fetal_monocyte_cxcr4_hi_bm_retention]]（滞留头端）与本页（中段）；外周成熟端 `IL1Bhi` 的成人对应关系见 [[suo2022_developing_human_immune_system_cross_organ_atlas]]。
- 「成人非淋巴组织含 CCR2hi / IL1Bhi 类似物、但**不含** CXCR4hi」是本发育图谱对成人—胎儿单核细胞可比性的核心结论之一[r1]。