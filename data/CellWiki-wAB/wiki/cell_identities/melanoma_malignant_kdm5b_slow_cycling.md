---
id: melanoma_malignant_kdm5b_slow_cycling
type: cell_identity
granularity: cell_state
title: Melanoma Malignant Cell — KDM5B (JARID1B)+ Slow-Cycling Drug-Resistant Non-Cycling State
aliases:
  - KDM5B+ slow-cycling melanoma cell
  - JARID1B+ slow-cycling melanoma cell
  - Non-cycling melanoma malignant state
  - slow-cycling stem-like melanoma cell
cl_id: CL:0002071
parent: null
confused_with:
  - melanoma_malignant_mitf_high_pigmentation_state
  - melanoma_malignant_axl_high_ngfr_low_mitf
core_signature:
  rna:
    pos: [KDM5B]
    lo: [MKI67, TOP2A, PCNA]
  protein:
    pos: [KDM5B/JARID1B]
    neg: [Ki67]
---

# Melanoma Malignant Cell — KDM5B (JARID1B)+ Slow-Cycling Drug-Resistant Non-Cycling State

> 恶性黑色素细胞中的**非增殖（non-cycling）状态**，以组蛋白 H3K4 去甲基化酶 `KDM5B`（JARID1B）为最强标记；与增殖（cycling）程序**互斥**，代表一类被作者读作 slow-cycling、stem-like、drug-resistant 的小簇亚群。

## Contexts

### Homo sapiens · Metastatic melanoma (treatment-naïve / pre-resistance)
- **RNA** (`10x scRNA`, CD45− malignant fraction, 4,645 cells / 19 tumors): +KDM5B[r1], lo:MKI67[r1], lo:TOP2A[r1], lo:PCNA[r1]
  - **KDM5B 是全部非增殖（non-cycling）标记中最强的一个**；在 G1/S 与 G2/M 细胞周期签名基线之下反向定义该状态[r1]。
  - 该状态仅占**小簇**（small clusters），并非每个肿瘤的主要群体[r1]。
- **Protein / IF** (`immunofluorescence`): +KDM5B/JARID1B[r1], -Ki67[r1]
  - **与 Ki67 互斥（mutually exclusive）**：二者在原位不共标[r1]。
- **Spatial** (`tumor section`): 呈**小簇状**分布，与作者引用的 mouse GBM 中 JARID1B+ slow-cycling 细胞的小簇先例相呼应[r1]（引证性类比，非本队列原位定量）。

### Homo sapiens · Metastatic melanoma — cycling 对照基线（cohort-level baseline）
- **RNA** (`10x scRNA`): 以 cell-line 来源的 **G1/S + G2/M 签名**逐细胞打分，**该队列的 mean cycling fraction = 13.5% ± 13 SD**（patient-to-patient 跨度极大）[r1]
  - **低 cycling 肿瘤：1–3%**（例：Mel79）[r1]
  - **高 cycling 肿瘤：20–30%**（例：Mel78）[r1]
  - 分档结果**与 Ki67 IHC 一致**（正交验证）[r1]
- **Interaction (`Cyclin D3` / `CCND3`)**: **Cyclin D3** 的诱导**仅发生在高 cycling 肿瘤的 cycling 细胞内**，在低 cycling 肿瘤的 cycling 细胞中不被诱导 —— 即 cycling 细胞并非同质群体，其周期程序本身随肿瘤的 cycling 负荷而改变[r1]
- **Annotation implication**: 因此把某恶性细胞标为「cycling / non-cycling」时，**必须先声明该肿瘤的 cycling 分数档位**；`CCND3` 不能作为跨肿瘤通用的 cycling 门控[r1]

## Distinguishing

- **vs 增殖（cycling）恶性细胞**：以 `-MKI67 -TOP2A -PCNA` + `+KDM5B` 定义；蛋白层由 **Ki67 互斥**确认[r1]。二者是同一恶性谱系内的**两个状态**，不是两个克隆。
- **vs [[melanoma_malignant_mitf_high_pigmentation_state]]**：MITF-high 状态以 pigment-lineage 靶基因（`TYR` / `PMEL` / `MLANA`）定义，判读轴为**分化/色素程序**；本页判读轴为**细胞周期（proliferative）状态**。文献在本队列中把两者作为**不同的生物学轴**分别报告，**不构成互斥门控** —— 不得用 MITF 程序阳性/阴性替代 cycling 状态判读[r1]。
- **vs [[melanoma_malignant_axl_high_ngfr_low_mitf]]**：AXL-high/NGFR+ 状态是**去分化 + 耐药**轴（与 MITF 程序强反相关，P<10⁻²⁴）[r1]；本页是**慢周期/静息**轴。两者语义上都被关联到「耐药」，但 `AXL`/`NGFR` 不作为本状态的判别基因，反之亦然。
- **状态而非 lineage**：本页的 `granularity` 为 `cell_state`，属带 `CL:0002071` 锚点的恶性黑色素细胞谱系内的**可逆增殖状态**，**不应**作为独立 `cell_type` 或独立谱系使用。

## Annotation Pitfalls

- **Ki67 的转录本不可靠性**：`MKI67` mRNA 在 10x 3' droplet 数据中受转录本丰度与 dropout 影响，故状态门控应以**多基因细胞周期签名（G1/S + G2/M）**而非 `MKI67` 单基因，并用 **IF 蛋白层**做正交确认[r1]。
- **低 cycling 肿瘤中的「假非增殖」**：某细胞的 `-MKI67` 可能只反映该肿瘤整体 cycling 分数极低（低至 1–3%），而非真实处于 slow-cycling 状态。判 [[melanoma_malignant_kdm5b_slow_cycling]] 必须在**同肿瘤内**以 cycling/non-cycling 相对排序，并叠加 `+KDM5B`，不得跨肿瘤使用固定阈值[r1]。
- **小簇偏倚**：本状态在数据中仅成**小簇**，常规聚类分辨率下易与邻近 non-cycling 恶性细胞合并或被双细胞/低质量细胞掩盖；报告比例时应注明簇分辨率与最小细胞数[r1]。
- **技术混杂**：该队列的 **PC1 为技术性轴（gene-detection rate）**[r1]；检出率低会同时压低细胞周期签名与计数，**禁止**把「测序深度低」误读为 slow-cycling。
- **drug-resistant 的语义限度**：本队列为**处理前/进展期活检的观察性数据**（含 treatment-naïve 肿瘤），`KDM5B+` 与耐药性的关联来自与既有 slow-cycling/JARID1B 文献的**推断性对应**，不是本队列的扰动实验证据[r1]；引用时须写 `慢周期 stem-like 状态（推断性耐药关联）`，不得写成「已证明 KDM5B 驱动耐药」。
- **跨物种外推**：小簇先例来自 mouse GBM，属**跨肿瘤类型、跨物种的类比**，不得当作黑色素瘤原位的定量分布证据[r1]。

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., Wadsworth, M. H., Treacy, D., Trombetta, J. J., ... & Garraway, L. A. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- **上下文归属**: 本状态的队列级上下文（4,645 细胞 / 19 肿瘤，CD45⁺ 与 CD45⁻ FACS 分流）见 [[tirosh2016_metastatic_melanoma_scrna]]。
- **基线与谱系锚点**：`cl_id: CL:0002071`（恶性黑色素细胞/黑色素瘤细胞）为本状态与同队列其它恶性状态共用的 identity 锚点；`parent` 暂为 `null`，待本库建立恶性黑色素细胞谱系页后再挂接（**禁止**把 `parent` 指向 context 页）。
- **基线坐标**：本页的 cycling 对照基线（mean 13.5% ± 13 SD；1–3% vs 20–30%）来自本队列 19 例肿瘤的总体分布，**不是**某个单细胞的属性；引用时须写明其为**肿瘤层级（tumor-level）**读数[r1]。
- **与其它 KDM5B 语境的边界**：`KDM5B` 作为 H3K4 去甲基化酶在多种肿瘤干细胞/慢周期语境中被使用；本页只覆盖本队列实际给出的证据（非增殖标记极性、IF 互斥、小簇分布），不承载其它肿瘤的证据。
- **待补**：本队列未在该状态报告染色质（scATAC）或表面蛋白 panel 数据；若后续论文补充 `KDM5B` 的开放染色质位点或蛋白共染定量，应在本页以新增 `[rN]` 追加而非改写 [r1]。