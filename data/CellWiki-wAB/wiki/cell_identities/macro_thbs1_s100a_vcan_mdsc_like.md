---
id: macro_thbs1_s100a_vcan_mdsc_like
type: cell_identity
granularity: cell_state
title: M4-c1-THBS1 Macrophage — MDSC-Like Tumor/Blood-Enriched State
aliases: [M4-c1-THBS1, THBS1+ macrophage, S100A8+ S100A9+ macrophage, MDSC-like macrophage, HLA-low macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [monocyte, macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like, macro_vcan_marco_ascites_pole]
core_signature:
  rna:
    pos: [THBS1, S100A8, S100A9, S100A12, FCN1, VCAN]
    lo: [HLA-DRA, HLA-DPB1, C1QA]
    neg: [CD3E, MS4A1]
  protein:
    pos: [CD68, S100A8]
    neg: [SLC40A1, CD3]
  chromatin:
    motifs: [BCL3, NR4A1, RXRA, TCF25]
---

# M4-c1-THBS1 Macrophage — MDSC-Like Tumor/Blood-Enriched State

> HCC 中的**髓源性抑制细胞样（MDSC-like）**巨噬状态：`S100A8/A9/A12+ FCN1+ VCAN+ THBS1+`，**HLA-II-low**，TF 组合 `BCL3, NR4A1, RXRA, TCF25`。肿瘤与血富集，腹水累积最高，与 TAM 样 [[macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like]] 居于**同一扩散图连续谱**两端。

## Contexts

### Homo sapiens · Liver (HCC, treatment-naive)
- **RNA** (`10x + SMART-seq2`): +THBS1[r1], +S100A8[r1], +S100A9[r1], +S100A12[r1], +FCN1[r1], +VCAN[r1], lo:HLA-DRA[r1], lo:HLA-DPB1[r1], -C1QA[r1]
- **TF regulon**: motif:BCL3[r1], motif:NR4A1[r1], motif:RXRA[r1], motif:TCF25[r1]
- **Lineage exclusion** (`RNA`): -CD3E[r1], -MS4A1[r1], -C1QA[r1]
- **Protein** (`mIHC`): +CD68[r1], +S100A8[r1], -SLC40A1[r1], -CD3[r1]
- **Tissue preference (Ro/e)**: 肿瘤富集；血中亦富集（肿瘤 + 血双富集）[r1]
- **Continuum**: 与 [[macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like]] 由 **diffusion map** 排布为连续谱两端（S100A+ 端 ↔ C1QA/TREM2 端）[r1]
- **IHC（原位互斥）**: 肿瘤切片上 `CD68+ S100A8+` 细胞与 `CD68+ SLC40A1+` 细胞**互斥分布**（与 TAM 样侧对照）[r1]

### Homo sapiens · Ascites (HCC, malignant ascites)
- **RNA** (`10x`): 腹水中**累积最高**（p<0.001, OR=0.63）；PAGA 方向提示 M4-c1-THBS1 → [[macro_vcan_marco_ascites_pole]]（M4-c5-VCAN）的过渡[r1]
- **Origin**: 腹水髓系细胞 **79.5%（2,613/3,286）为肿瘤样**，而非血样（见 [[ascites_lymphocyte_blood_myeloid_tumor_origin_asymmetry]]）[r1]

### Homo sapiens · Blood (HCC)
- **RNA** (`10x`): 血中富集（与肿瘤并列为该状态的富集部位）[r1]

## Distinguishing

- **vs [[macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like]]**: TAM 样态为 `+APOE/+C1QA/+C1QB/+TREM2/+SLC40A1/+GPNMB`、HLA-II 较高；本状态相反（`+S100A8/A9/A12/+FCN1/+VCAN`，HLA-low）[r1]。
- **vs [[monocyte]]**: 经典单核亦为 `FCN1+ S100A8/9+ VCAN+`，但本状态为 **THBS1+** 的组织巨噬簇（`+CD68`、含 M4-c1 巨噬编号）且带 MDSC-like HLA-low 表型；被判为 macrophage lineage（`parent: macrophage`）[r1]。
- **vs [[macro_vcan_marco_ascites_pole]]**: 后者为腹水极（M4-c5-VCAN / M4-c6-MARCO），PAGA 推测由本状态过渡而来，但为**不同簇**，不应互替[r1]。

## Annotation Pitfalls

- **`S100A8/A9` 不是巨噬身份门控**：该组基因在单核细胞（[[monocyte]]）同样高表达；判别需联合 `+CD68 +THBS1` 与簇级上下文（M4 巨噬簇编号）[r1]。
- **HLA-low 是相对而非绝对**：以 HLA-II 基因**相对低表达**定义，不能在 droplet dropout 下用单基因作排除[r1]。
- **「MDSC-like」为转录组类比**：未做 T 细胞抑制功能实验，属签名层命名而非功能验证[r1]。
- **腹水富集 ≠ 腹水诱导**：体外腹水上清孵育**未**把巨噬细胞推向该状态（见 [[ascites_supernatant_macrophage_state_negative_result]]）[r1]。
- **`THBS1` 单基因不足以定位本状态**：血小板/基质亦可表达 `THBS1`，须用 `+S100A8/+FCN1/+VCAN` 与之联合[r1]。

## References

- [r1] Zhang, Q., He, Y., Luo, N., Patel, S. J., Han, Y., Gao, R., ... & Zhang, Z. (2019). Landscape and dynamics of single immune cells in hepatocellular carcinoma. Cell, 179(4), 829-845.e20. 10.1016/j.cell.2019.10.003 | year: 2019 | if: 45.5 | weight: 42

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`（macrophage）。
- `parent` 指向 [[macrophage]]；本页按 `cell_state`（状态）建页，因其与 TAM 样态构成连续谱。
- 腹水来源不对称见 [[ascites_lymphocyte_blood_myeloid_tumor_origin_asymmetry]]；阴性结果见 [[ascites_supernatant_macrophage_state_negative_result]]。