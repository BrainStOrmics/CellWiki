---
id: fetal_macrophage_mhcii_hi_late_gestation
type: cell_identity
granularity: cell_state
title: MHC-II-hi Late-Gestation Fetal Macrophage (immune-effector gene upregulation; MHC-II acquisition ~10–12 pcw)
aliases: [MHCIIhi macrophage (fetal), MHC-II-hi fetal macrophage, Prenatal MHC-II-high macrophage, Late-gestation fetal macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [fetal_macrophage_lyve1hi_proliferative_selfrenewal, macro_lyve1_resident, monocyte, dendritic_cell]
core_signature:
  rna:
    pos: [HLA-DRA, HLA-DPB1, CD74, CD68, C1QA]
    neg: [LYVE1, MKI67, CD3E]
---

# MHC-II-hi Late-Gestation Fetal Macrophage

> **晚孕富集**的巨噬细胞状态：**MHC-II 获取（~10–12 pcw）**并**上调免疫效应基因**；该时间窗与适应性淋巴细胞扩增重合，被提出为**巨噬细胞–淋巴细胞协同成熟轴**。

## Contexts

### Homo sapiens · Multi-organ (fetal, late gestation 4–17 pcw)
- **RNA** (`10x 3' scRNA-seq`): +HLA-DRA[r1], +HLA-DPB1[r1], +CD74[r1], +CD68[r1], +C1QA[r1], lo:LYVE1（相对早期态）[r1], lo:MKI67（相对早期增殖态）[r1], 免疫效应基因上调[r1], -CD3E[r1]
- **Timing**: **MHC-II 获取在 ~10–12 pcw 急剧上升**（早孕态 MHC-II 相对低）[r1]
- **Abundance axis**: 随孕周推移其占比上升，与 [[fetal_macrophage_lyve1hi_proliferative_selfrenewal]] 的占比下降呈时间互补[r1]
- **Co-maturation hypothesis**: MHC-II 获取时点与**适应性淋巴细胞扩增**重合 → 提出「巨噬细胞–淋巴细胞协同成熟轴」[r1]

### Homo sapiens · Multi-organ (adult)
- **No dedicated adult counterpart**: 胎儿巨噬细胞中**唯一**具备广泛成人对应物的是 iron-recycling/erythrophagocytic 态（肝、脾）；本态与其余产前态一样，成人巨噬细胞多数与之分开聚类[r1]
- **Interpretation**: 按**发育状态**匹配而非全局保守对应[r1]

## Distinguishing

- **vs [[fetal_macrophage_lyve1hi_proliferative_selfrenewal]]**: 本态为**晚孕**、`HLA-DRA/HLA-DPB1/CD74` 高、免疫效应基因上调；早期态为 `LYVE1hi` 且 cycling 比例最高[r1]。两态沿孕周时间互补，**不得**当作并行的器官特异亚型。
- **vs [[macro_lyve1_resident]]**: 成人驻留 `LYVE1+ FOLR2+` 巨噬细胞以 `+LYVE1 +FOLR2`、血管周/神经周定位为门控；本态以 MHC-II 与免疫效应基因为轴[r1,r2]。
- **vs [[dendritic_cell]]**: 高 MHC-II 是二者共有的，故不得用 MHC-II 单轴判 DC；本态缺 `FLT3`、`CLEC9A`/`XCR1`（cDC1）、`CD1C`/`FCER1A`（cDC2）、`LILRA4`（pDC）程序，且保留 `+C1QA/+CD68`[r1,r2]。
- **vs [[monocyte]]**: 本态缺 `FCN1`/`VCAN`/`S100A8/A9` 的主体程序，且以组织巨噬细胞门控 `+CD68 +C1QA` 为主[r1,r2]。
- **vs [[fetal_as_dc_axl_siglec6]]**: AS-DC 为 `AXL+ SIGLEC6+` 的罕见 DC 态，不属于巨噬细胞 MHC-IIhi 轴[r1]。

## Annotation Pitfalls

- **MHC-II 高表达不是身份判据**：MHC-II 是 DC、B、巨噬细胞共享的**功能轴**；把 MHC-IIhi 直接读作「DC」或「抗原呈递细胞新类型」会系统性误标[r1,r2]。
- **时间窗必须写成「~10–12 pcw」**：MHC-II 获取的时点是**孕周区间估计**（跨器官汇总），不是逐器官独立测定的阈值；引用时不得当作硬门限或单一 pcw 值[r1]。
- **「协同成熟轴」是相关性假设**：巨噬细胞 MHC-II 获取与淋巴细胞扩增的**时间重合**只是共变证据；本文无因果扰动，故「轴」为提出而非证明[r1]。
- **与 iron-recycling 态的区别不要混淆**：本文明确指出**只有** iron-recycling/erythrophagocytic 态（肝、脾，晚孕）有广泛的成人对应物，本态**没有**——故不得因同为「晚孕」而把两者合并[r1]。
- **scRNA 的 MHC-II 检出偏置**：`HLA-DRA/HLA-DPB1` 在 10x 3' 中检出稳定，但 `CD74` 高表达且广泛，单凭 `CD74` 会跨系误纳（B 细胞亦为 `CD74hi`）；须加 `+CD68/+C1QA` 与 `-MS4A1/-CD79A`[r1,r2]。

## References

- [r1] Suo, C., et al. (2022). Mapping the developing human immune system across organs. Science. 10.1126/science.abo0510 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`[r3]. Modelled as a **developmental `cell_state`** of [[macrophage]] (`parent: macrophage`).
- 早期对应态见 [[fetal_macrophage_lyve1hi_proliferative_selfrenewal]]；早孕共享的促炎/血管生成程序见 [[fetal_macrophage_proinflammatory_angiogenesis_morphogenesis_program]]。
- 全发育图谱（4–17 pcw，25 供体，908,178 细胞，127 群体）与 8 个巨噬细胞分组见 [[suo2022_developing_human_immune_system_cross_organ_atlas]]。