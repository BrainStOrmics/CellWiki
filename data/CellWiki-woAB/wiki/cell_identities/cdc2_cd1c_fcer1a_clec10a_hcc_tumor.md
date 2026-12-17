---
id: cdc2_cd1c_fcer1a_clec10a_hcc_tumor
type: cell_identity
granularity: cell_type
title: HCC Tumor-Enriched CD1C+ cDC2 (DC-c1-CD1C)
aliases:
- DC-c1-CD1C
- cDC2
- CD1C+ cDC2
- CD1C+ FCER1A+ CLEC10A+ DC
cl_id: CL:0000990
parent: dendritic_cell
confused_with:
- lamp3_dendritic_cell
- cdc1_clec9a_xcr1_cadm1_hcc_tumor_resident
- monocyte
core_signature:
  rna:
    pos:
    - CD1C
    - FCER1A
    - CLEC10A
    - HLA-DRA
    - CD1E
    lo:
    - CCR7
    - LAMP3
    neg:
    - CLEC9A
    - XCR1
    - C1QA
  protein:
    pos:
    - CD11C
    - HLA-DR
    - CD1C
    neg:
    - CD3
    - CD68
  chromatin:
    motifs:
    - IRF4
    - ZBTB46
---

# HCC Tumor-Enriched CD1C+ cDC2 (DC-c1-CD1C)

> 经典 2 型树突细胞（cDC2）：`CD1C+ FCER1A+ CLEC10A+`，HCC 中为**肿瘤富集**的常规 DC 亚群，是三个 DC 亚群中向 T 细胞发送共刺激/共抑制配体的主力之一。

## Contexts

### Homo sapiens · Liver (HCC, treatment-naive)
- **RNA** (`10x + SMART-seq2`): +CD1C[r1], +FCER1A[r1], +CLEC10A[r1], +HLA-DRA[r1], -CLEC9A[r1], -XCR1[r1], -C1QA[r1]
- **Tissue preference (Ro/e)**: 肿瘤富集（与 [[cdc1_clec9a_xcr1_cadm1_hcc_tumor_resident]]、[[lamp3_dendritic_cell]] 同为肿瘤偏好 DC 亚群）[r1]
- **Lineage exclusion / TF** (`RNA`): -CLEC9A[r1], -XCR1[r1], -C1QA[r1], motif:IRF4[r1], +ZBTB46[r1], +CD1E[r1]
- **Protein** (`FACS/mIHC`): +CD11C[r1], +HLA-DR[r1], +CD1C[r1], -CD3[r1], -CD68[r1]
- **Cell–cell interaction**: 82 个配体基因（在三个 DC 亚群中与 LAMP3+ DC 114、cDC1 82 并列）；与 [[cd8_t_exhausted_layn]] 态的 Tex、增殖型 T 细胞及 [[cd4_treg]] 通过 **CD86–CD28/CTLA4** 与 **ICOSLG–CD28/ICOSLG–CTLA4** 互作[r1]
- **Upstream of LAMP3+ DC**: RNA velocity 显示 0.98%（4/410）cDC2 向 LAMP3+ DC 成熟；poly I:C 刺激下 cDC2 经过渡簇 C07 走向 LAMP3+ DC[r1]

### Homo sapiens · Liver (adjacent, non-tumor)
- **RNA** (`10x`): 相邻癌旁肝中比例低于肿瘤（肿瘤富集的对照侧读数）[r1]

## Distinguishing

- **vs [[lamp3_dendritic_cell]]**: 本群为 `+CD1C/+FCER1A/+CLEC10A`、无 `CCR7/LAMP3` 迁徙程序；LAMP3+ DC 为 `lo:CD1C` 且 `+CCR7/+LAMP3/+CD274/+PDCD1LG2`[r1]。
- **vs [[cdc1_clec9a_xcr1_cadm1_hcc_tumor_resident]]**: cDC1 为 `+CLEC9A/+XCR1/+CADM1`、`-CD1C/-FCER1A`[r1]。
- **vs [[monocyte]]**: cDC2 保留 `+HLA-DRA/+FCER1A/+CLEC10A`，低 `FCN1/VCAN/S100A8/A9`[r1]。
- **vs [[macrophage]]**: `-C1QA/-C1QB/-CD68`[r1]。

## Annotation Pitfalls

- **`CD1C`/`FCER1A` 在 10x 3' droplet 中 dropout 偏高**：本库以 `+CLEC10A +HLA-DRA` 作辅助门控；SMART-seq2 侧检出更稳，但细胞数少（见 [[harmony_sc_sn_integration_cd45_hcc_zhang2019]]）[r1]。
- **腹水侧存在第二个 cDC2 簇（DCc2-FCER1A）**：腹水富集的 FCER1A+ DC 与本肿瘤富集 cDC2 **不应混为同一簇**；缺 `CD1C` 高频检出时须按来源组织而非 marker 相似度归属[r1]。
- **共刺激配体的方向性为 L-R 推断**：`CD86/ICOSLG → CD28/CTLA4/ICOS` 为配体–受体共表达推断，非功能实验[r1]。
- **体外 clusters C02/C03 为 cDC2**，与 C07（cDC2→LAMP3 过渡）区分，见 [[dc_maturation_migration_invitro_axis]] [r1]。

## References

- [r1] Zhang, Q., He, Y., Luo, N., Patel, S. J., Han, Y., Gao, R., ... & Zhang, Z. (2019). Landscape and dynamics of single immune cells in hepatocellular carcinoma. Cell, 179(4), 829-845.e20. 10.1016/j.cell.2019.10.003 | year: 2019 | if: 45.5 | weight: 42

## Notes

- Canonical Cell Ontology anchor: `CL:0000990`（conventional dendritic cell，Cell Ontology 未对 cDC2 单列 — 沿用常规 DC 锚点）。
- `parent` 指向 [[dendritic_cell]]。
- 上游/下游关系：cDC2 → LAMP3+ DC（0.98% velocity 通量）[r1]。