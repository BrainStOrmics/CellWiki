---
id: gut_macrophage_cd209_igf1
type: cell_identity
granularity: cell_state
title: Gut Macrophage — CD209 (DC-SIGN)+ IGF1+ Mature Intestinal Macrophage State
aliases: [Gut macrophage, Intestinal macrophage, CD209+ macrophage, DC-SIGN+ macrophage, IGF1+ macrophage, 肠道巨噬细胞]
cl_id: CL:0000235
parent: macrophage
confused_with: [macrophage, erythrophagocytic_macrophage_cd5l_slc40a1_spic, dendritic_cell, intermediate_macrophage_tnip3_ccn2]
core_signature:
  rna:
    pos: [CD209, IGF1, C1QA, MRC1]
    lo: [S100A8, CCL2]
    neg: [EPCAM, CD3E]
---

# Gut Macrophage — CD209 (DC-SIGN)+ IGF1+ Mature Intestinal Macrophage State

> 肠道（jejunum lamina propria）**M2-like / 成熟肠道巨噬细胞**态：`CD209 (DC-SIGN)+ IGF1+`。在跨 16 组织 / 12 供体的共嵌入中被解析为一个**独立的跨组织巨噬细胞类型**（而非肺/红髓巨噬的变体）[r1]。`granularity: cell_state` —— 以 `CD209+ IGF1+` 加密肠道成熟态，本体挂 `CL:0000235`。

## Contexts

### Homo sapiens · Jejunum (normal / lamina propria)
- **RNA** (`10x 5' v1/v2 scRNA-seq`, LP 组分): +CD209[r1], +IGF1[r1]；肠道 LP 为 **IgA2 浆细胞 + 驻留记忆 T（Trm, Th1/Th17）** 负荷器官[r1]
- **Program** (`M2-like / mature intestinal`): +MRC1[r1], +C1QA[r1]；`lo:S100A8`、`lo:CCL2`（非炎性/非招募态）[r1]
- **注解分层**: jejunum 被拆为**上皮（JEJEPI）**与**固有层（JEJLP）**两个组分分别分析；本型属 LP 侧的巨噬细胞负荷[r1]
- **阴性环境**: 该器官**无 CX3CR1+ 非经典单核细胞**（与 lung/liver 的器官不对称）[r1]

### Homo sapiens · Gut (cross-tissue macrophage type)
- **跨组织定位**: 在 41 个 curated 跨组织免疫类型中被列为一个巨噬细胞类型；被 [[celltypist_logistic_regression_annotation]] 参考集（101 labels）收录[r1]

## Distinguishing

- **vs [[macrophage]] 泛类**: 泛类以 `CD68/C1QA/B/C/APOE/MRC1` 门控；本型在其上加 **`CD209(DC-SIGN) + IGF1`** 作为肠道成熟态加密[r1]。
- **vs [[erythrophagocytic_macrophage_cd5l_slc40a1_spic]]**: 后者为 `CD5L+ SLC40A1+ SPIC+` 铁回收（脾/肝）；本型无 `SPIC`，携肠型 `IGF1`[r1]。
- **vs [[alveolar_macrophage_gpnmb_trem2]]**: 后者 `GPNMB+ TREM2+` 肺特异脂质机器；本型 `CD209+ IGF1+` 肠型[r1]。
- **vs [[dendritic_cell]]**: `CD209 (DC-SIGN)` 亦为**某些 DC（如 DC-SIGN+ DC）** 共标基因，须以 `+CD68/+C1QA` 与 `-FLT3/-HLA-DRA` 类 DC 门控拆开；`CD209+` 单基因**不足以**判巨噬[r1]。
- **vs [[intermediate_macrophage_tnip3_ccn2]]**: 后者为单核招募端（`+CCL2`）/ `+TNIP3` 单供体态；本型为成熟驻留端[r1]。

## Annotation Pitfalls

- **`CD209` 是 DC-SIGN，跨谱系共享**：DC 亦强表达 `CD209`；肠道巨噬判型须用 **`CD209 + IGF1 + C1QA/C1QC`** 组合，且 `-FLT3`、`-HLA-DRA`（DC 侧）[r1]。
- **`IGF1` 亦为成纤维/心外膜脂肪等多类型标记**：不得单凭 `IGF1+` 判肠道巨噬（见 [[cardiac_fibroblast_fb3_nox4_igf1]] 的 `IGF1+` 读取）[r1]。
- **组织组分效应（JEJEPI vs JEJLP）**：jejunum 拆分上皮/固有层分别分析；本型为 LP 侧群体，若只取上皮组分**可能漏检出**——不得据上皮组分阴性否认其存在[r1]。
- **供体 confound**：12 名已故器官捐献者、部分急性危重病；6 名统一协议 vs 6 名组织适配协议[r1]。
- **无批次校正**：跨供体簇比例不可合并比较；仅限同一供体内比较[r1]。

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000235` (macrophage)[r2]；本页以 `granularity: cell_state` + `parent: [[macrophage]]` 表示组织特异态。
- 主 context 页：[[dominguezconde2022_cross_tissue_immune_cell_atlas]]。
- 器官不对称参照：jejunum **无 CX3CR1+ 非经典单核**，而 lung/liver 有——提示 CX3CL1+ 血管床需求[r1]。
- 待补：`CD209` 蛋白（FACS/IF）与 `IGF1` 原位验证；jejunum vs ileum 分布一致性；IBD 等炎症语境下的极性变化。