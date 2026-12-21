---
id: cdc1_clec9a_xcr1_cadm1_hcc_tumor_resident
type: cell_identity
granularity: cell_type
title: HCC Tumor-Resident cDC1 (DC-c3-CLEC9A)
aliases:
- DC-c3-CLEC9A
- cDC1
- CLEC9A+ XCR1+ CADM1+ DC
- cross-presenting DC
cl_id: CL:0000990
parent: dendritic_cell
confused_with:
- lamp3_dendritic_cell
- cdc2_cd1c_fcer1a_clec10a_hcc_tumor
- macrophage
core_signature:
  rna:
    pos:
    - CLEC9A
    - XCR1
    - CADM1
    - BATF3
    - HLA-DRA
    lo:
    - CCR7
    - LAMP3
    neg:
    - CD1C
    - FCER1A
    - C1QA
  protein:
    pos:
    - CD11C
    - HLA-DR
    neg:
    - CD3
    - CD68
  chromatin:
    motifs:
    - IRF8
    - BATF3
---

# HCC Tumor-Resident cDC1 (DC-c3-CLEC9A)

> 经典 1 型树突细胞（cDC1）：`CLEC9A+ XCR1+ CADM1+`，HCC 中**驻留于肿瘤**、**不向腹水迁移**；是 LAMP3+ DC 的另一条上游来源但向该状态的通量很低（1.5%）。

## Contexts

### Homo sapiens · Liver (HCC, treatment-naive)
- **RNA** (`10x + SMART-seq2`): +CLEC9A[r1], +XCR1[r1], +CADM1[r1], +HLA-DRA[r1], -CD1C[r1], -FCER1A[r1], -C1QA[r1]
- **Tissue preference**: 肿瘤**驻留**（Resident）；无腹水方向性（Non-Migratory to ascites）[r1]
- **TF / lineage exclusion** (`RNA`): motif:IRF8[r1], +BATF3[r1], -C1QA[r1]
- **Protein** (`FACS/mIHC`): +CD11C[r1], +HLA-DR[r1], -CD3[r1], -CD68[r1]
- **Cell–cell interaction**: 82 个配体基因；与 Tex、增殖型 T、Treg 的共刺激/共抑制接触由 CD86/ICOSLG 轴承载（与 cDC2 同轴）[r1]
- **Upstream of LAMP3+ DC**: RNA velocity 给出 1.5%（22/1,465）cDC1 → LAMP3+ DC 通量[r1]

### Homo sapiens · Liver (HCC) — Harmony re-assignment (technical read-out)
- **RNA** (`10x` 整合后): **129 个 10x `CLEC9A+` 细胞在 Harmony 整合后被重新指派为 LAMP3+ DC**，即 droplet 数据中捕获到的 cDC1→LAMP3+ DC 过渡细档；提醒 `CLEC9A` 单基因不能划清 cDC1 边界（见 [[harmony_sc_sn_integration_cd45_hcc_zhang2019]]）[r1]

## Distinguishing

- **vs [[lamp3_dendritic_cell]]**: 本群 `+CLEC9A/+XCR1/+CADM1`、`lo:CCR7/lo:LAMP3`；LAMP3+ DC 相反且获 `CD274/PDCD1LG2`[r1]。
- **vs [[cdc2_cd1c_fcer1a_clec10a_hcc_tumor]]**: `-CD1C/-FCER1A/-CLEC10A`[r1]。
- **vs [[macrophage]]**: 保留 `+FLT3/+HLA-DRA/+CD11C`，`-C1QA/-C1QB/-CD68`[r1]。

## Annotation Pitfalls

- **`CLEC9A` 边界是连续的**：129 个 `CLEC9A+` 细胞整合后归为 LAMP3+ DC；不得把 `CLEC9A+` 当作 cDC1 的充分门控[r1]。
- **两个平台互补而非互替**：cDC1 数量少，SMART-seq2 检出深度高、10x 细胞数多；两平台均需整合后方能对齐（见 [[harmony_sc_sn_integration_cd45_hcc_zhang2019]]）[r1]。
- **不迁移至腹水 ≠ 不存在于腹水**：本页「non-migratory」为速度/富集层面的方向性结论，非绝对排除[r1]。
- **`XCR1` dropout**：10x 3' 中 `XCR1` 检出弱，优先以 `+CLEC9A/+CADM1/+BATF3` 组合判定[r1]。

## References

- [r1] Zhang, Q., He, Y., Luo, N., Patel, S. J., Han, Y., Gao, R., ... & Zhang, Z. (2019). Landscape and dynamics of single immune cells in hepatocellular carcinoma. Cell, 179(4), 829-845.e20. 10.1016/j.cell.2019.10.003 | year: 2019 | if: 45.5 | weight: 42

## Notes

- Canonical Cell Ontology anchor: `CL:0000990`（conventional dendritic cell — cDC1 未单列，沿用常规 DC 锚点）。
- `parent` 指向 [[dendritic_cell]]。
- 交叉瘤种保守性见 [[lamp3_dendritic_cell]]（乳腺/肺癌 cDC1 签名重叠）[r1]。