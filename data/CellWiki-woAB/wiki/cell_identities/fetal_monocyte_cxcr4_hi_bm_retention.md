---
id: fetal_monocyte_cxcr4_hi_bm_retention
type: cell_identity
granularity: cell_state
title: CXCR4-hi Fetal Monocyte — Bone-Marrow Retention State (CXCL12-responsive; no adult non-lymphoid counterpart)
aliases: [CXCR4hi monocyte, CXCR4-hi fetal monocyte, BM retention monocyte, Bone marrow retention monocyte, Prenatal CXCR4hi monocyte]
cl_id: CL:0000576
parent: monocyte
confused_with: [fetal_monocyte_ccr2_hi_proliferative_egress, monocyte, macrophage, neutrophil]
core_signature:
  rna:
    pos: [CXCR4, FCN1, S100A8, S100A9]
    lo: [CCR2, IL1B]
    neg: [C1QA, CD3E]
  protein:
    pos: [CD14]
    neg: [CD3]
  chromatin:
    motifs: [SPI1, CEBPB]
---

# CXCR4-hi Fetal Monocyte — Bone-Marrow Retention State

> 胎儿单核细胞轨迹的**起点（trajectory head）**：产前单核细胞呈 **`CXCR4^hi` → `CCR2^hi` → `IL1B^hi`** 的连续体，本型为其中的**滞留端**[r1]。**富集于骨髓、肝中低**；机制读作 **CXCL12（由骨髓 fibroblast / osteoblast 表达）依赖的骨髓滞留**[r1]。**关键阴性结论：成体非淋巴组织中存在 `IL1B^hi` 与 `CCR2^hi` 的类似物，但不存在 `CXCR4^hi` 单核细胞** —— 即这是一个**胎儿限制的滞留状态**[r1]。

## Contexts

### Homo sapiens · Bone Marrow (fetal, 4–17 pcw, normal)
- **RNA** (`10x scRNA-seq`): +CXCR4[r1]；泛单核门控 `+FCN1 +S100A8 +S100A9 +VCAN +CD14`、`-C1QA`、`-CD3E`[r1]
- **Organ distribution**: **骨髓富集、肝中低**[r1]
- **Niche 配体**: **CXCL12** 由骨髓 **fibroblast 与 osteoblast** 表达 → 本型的 `CXCR4^hi` 构成候选的**骨髓滞留轴**[r1]
- **Trajectory** (`Palantir / CellRank` fate prediction): 位于 **CXCR4^hi → CCR2^hi → IL1B^hi** 的**起点**；下游为 [[fetal_monocyte_ccr2_hi_proliferative_egress]]（增殖/egress 中间态）[r1]

### Homo sapiens · Multi-organ Fetal (4–17 pcw) vs adult non-lymphoid tissue
- **跨孕期 Delta**: 髓系祖细胞在**肝中减少、在骨髓中增加**（肝→骨髓造血转移），与本型的骨髓富集一致[r1]
- **Cross-species/age comparison（关键）**: **成体非淋巴组织含 `IL1B^hi` 与 `CCR2^hi` 的类似物，但不含 `CXCR4^hi` 类似物** —— CXCR4^hi 状态**无成体对应物**[r1]
- **Non-hematopoietic organ seeding**: 髓系祖细胞亦出现在胸腺、脾、皮肤、肾（smFISH 验证 gut 与 thymus）[r1]

## Distinguishing

- **vs [[fetal_monocyte_ccr2_hi_proliferative_egress]]**: 后者为轨迹**中点**，表达增殖基因与 egress 相关基因（`CCR2^hi`，`lo:CXCR4`）；本型为**起点**、`CXCR4^hi` 且 **`lo:CCR2`**[r1]。
- **vs [[monocyte]]（成体 IL1B-hi 样单核）**: 成体单核最接近产前的 `IL1B^hi` 与 `CCR2^hi` 群体；**本型（CXCR4^hi）在成体中无匹配** —— 这是判定"胎儿限制"的核心依据[r1]。
- **vs [[macrophage]]**: 本型保留 `+FCN1 +S100A8/A9 +VCAN +CD14`，**lack `C1QA/B/C`、`MRC1`、`MARCO`** 等成熟组织巨噬程序[r1]。
- **vs [[neutrophil]]**: 无 `CSF3R`/`CXCR2`/`FCGR3B` 等中性粒程序[r1]。
- **vs 成体 non-classical / `CX3CR1` homing 单核（[[nonclassical_monocyte_cx3cr1_homing]]）**: 后者为**成体**外周巡逻型、`CX3CR1`-hi；本型为**产前骨髓滞留**、`CXCR4`-hi，表面标记轴不同 —— **不得互标**[r1]。

## Annotation Pitfalls

- **`CXCR4` 是广谱归巢受体**：`CXCR4` 亦在淋巴细胞、HSC 与多种免疫细胞表达；**单凭 `CXCR4^hi` 不能判本型**，须带单核门控（`+FCN1 +S100A8/A9 +VCAN +CD14 -C1QA`）[r1]。
- **高表达水平的 `hi` 是相对阈**：本文的 `CXCR4hi` / `CCR2hi` / `IL1Bhi` 是**相对强度**的三分，不是互斥的绝对表达；不要在页面中写成"CCR2 阴性单核"[r1]。
- **"无成体对应物" 是成人 vs 产前转录组相似度的论断**，不是谱系追踪；引用须同时写明成体中确实存在 IL1Bhi 与 CCR2hi 类似物[r1]。
- **`CXCL12` 的配体-受体推断是相关性与空间共现**（BM fibroblast/osteoblast 的 `CXCL12` + 单核的 `CXCR4`），**未做功能阻断实验**[r1]。
- **器官丰度覆盖不足**：Milo 差异丰度对 yolk sac、MLN、kidney、gut 因"连续 2-pcw 箱不足 3 个"被排除 → 这些器官中"骨髓滞留态缺失"的结论**未被覆盖**[r1]。
- **FACS 分选混杂**：文库含未分选 / CD45+ / CD45− 三组分，比例比较须带 FACS 校正[r1]。
- **`hi` 状态的细胞计数偏小**：单核轨迹三态在 908,178 细胞中是跨器官整合后得到的（局部小样本亚聚类易漏）[r1]。

## References

- [r1] Suo, C., Dann, E., Goh, I., Jardine, L., Kleshchevnikov, V., Park, J.-E., ... & Teichmann, S. A. (2022). Mapping the developing human immune system across organs. Science, 376(6599), eabo0510. 10.1126/science.abo0510 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点 `CL:0000576`（monocyte）[r2]；lineage 父级为 [[monocyte]]；`granularity: cell_state` —— 本文将其作为**胎儿髓系发育状态**而非独立类型。
- 主 context 页：[[suo2022_developing_human_immune_system_cross_organ_atlas]] [r1]。
- 轨迹下游：[[fetal_monocyte_ccr2_hi_proliferative_egress]] → `IL1B^hi`（成体对应物一侧）[r1]。
- 相关 feature：[[extra_medullary_fetal_progenitor_dissemination_continuum]]（髓系祖细胞在胸腺/脾/皮肤/肾的播散）[r1]。
- 待补：`CXCR4–CXCL12` 的功能性阻断验证（如 CXCR4 拮抗剂处理的人胎儿 BM 类器官）；蛋白层（CXCR4/CD14）共染；成体非淋巴组织中 CXCR4+ 单核的定量复查。