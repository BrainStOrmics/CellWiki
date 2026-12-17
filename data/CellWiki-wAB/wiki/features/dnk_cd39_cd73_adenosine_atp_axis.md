---
id: dnk_cd39_cd73_adenosine_atp_axis
type: feature
feature_kind: spatial_niche
title: ATP→Adenosine Immunosuppressive Axis — dNK1 CD39 (ENTPD1) + Gland/EVT CD73 (NT5E) → Adenosine → Macrophage ADORA3
modalities: [rna, protein]
aliases: [CD39-CD73 adenosine axis, ENTPD1-NT5E axis, decidual adenosine axis, dNK1 CD39 ectoenzyme axis]
key_cells: [decidual_nk_cell_dnk1_kir_lilrb1, decidual_extravillous_trophoblast_hlag_pdl1, placental_maternal_macrophage_m3_monocyte_derived]
---

# ATP→Adenosine Immunosuppressive Axis (dNK1 CD39 + Gland/EVT CD73 → ADORA3)

> 蜕膜界面的**两级 ectoenzyme 代谢轴**：**dNK1 的 `ENTPD1 (CD39)`** 把 ATP 水解为 AMP，**腺体上皮与 EVT 的 `NT5E (CD73)`** 完成 AMP→**腺苷（adenosine）**，腺苷作用于**巨噬细胞上的 `ADORA3`**。本轴旁路于经典 checkpoints（`KIR–HLA-C`、`KLRB1–CLEC2D`、`TIGIT–PVR`、`LGALS9–TIM3`、`PD-L1–PD-1`），与**肿瘤微环境的 ectoenzyme 轴**为同一套逻辑[r1]。
> 本页为 `spatial_niche` 类条目：它**跨三种细胞**（dNK1 / 腺体上皮与 EVT / 巨噬细胞）成立，不属于任何单一 `cell_identity`。

## Composition / Mapping

- **第一步（ATP → AMP）**：`ENTPD1`（**CD39**）—— 定义为 **dNK1 的判别标记之一**（与 `CYP26A1`、`B4GALNT1`、`LILRB1` 同组），在 dNK1 簇特异[r1]（见 [[decidual_nk_cell_dnk1_kir_lilrb1]]）
- **第二步（AMP → adenosine）**：`NT5E`（**CD73**）—— **蜕膜腺体上皮**与 **dEVT** 高表达（`CD73`-high 属 [[decidual_extravillous_trophoblast_hlag_pdl1]] 的特征之一）[r1]
- **受体端**：`ADORA3`（P1 腺苷受体之一）表达于**蜕膜巨噬细胞**；巨噬细胞区室含 **`IL10+` 亚群**（其 `IL10R` 在 EVT、内皮、基质与髓系），两者构成平行的抗炎输出[r1]（巨噬细胞簇见 [[placental_maternal_macrophage_m3_monocyte_derived]]）
- **三方配方**：`ENTPD1`(dNK1) × `NT5E`(腺体上皮 / dEVT) → adenosine → `ADORA3`(macrophage)。**任一环节缺失则该轴的推断失效**
- **通路身份提醒**：`ADORA3` 在人与鼠的配体亲和谱与下游耦合（`Gi/Go`）不同于 `ADORA2A/ADORA2B`；**禁止**把三者互替记账[r1]

## Cross-modal Behavior

- **RNA（`10x 3′ scRNA` + `Smart-seq2`）**：`ENTPD1` 为 dNK1 簇级判别基因；`NT5E` 的**细胞归属**（腺体上皮 vs dEVT 两处）来自簇级表达；`ADORA3` 的受体指派来自巨噬细胞簇[r1]。
- **Protein（`flow cytometry`，6 例蜕膜）**：`CD49a` 与 **`CD39`**、`ITGB2`、`CD103`、`KIR2DL1` 的共染确认了 dNK1 的表面表型（即 CD39 的蛋白层存在）[r1]。
- **Spatial（多重 `smFISH`，parietis/basalis 连续切片；`IHC`）**：本图谱的**空间层证据**用于 `KIR2DL1+` dNK1 与 `HLA-G+` EVT **物理接触**的判定；**本轴的「dNK1 与腺体/EVT 相邻」并未被同等的原位定量报告** → 属**推断的生态位**而非已成像的接触[r1]。
- **配体–受体打分（[[cellphonedb_ligand_receptor_interaction]]）的固有限制**：本链路的中间体（ATP、AMP、adenosine）**不是转录本**，LR 框架无法编码这种**跨细胞的两步酶促代谢传递**。故本轴的证据只能是「**酶端 + 受体端**的表达证据组合」，须**显式注明**这一局限；把 CellPhoneDB 的显著条目当作本轴的证据是越权[r1]。

## Specificity & Pitfalls

- **不可用 `ENTPD1`/`NT5E` 单基因判身份**：`ENTPD1` 亦在多种免疫/上皮与肿瘤细胞表达；`NT5E` 亦广泛（含 stromal/endothelial 类）。本轴的门控是**「酶端 + 受体端 + 细胞类型限定」**复合：`ENTPD1`+ 只在 dNK1 语义下有意义、`NT5E`+ 必须注明是**腺体上皮**还是 **dEVT** [r1]。
- **`adenosine` 不是 RNA 读数**：任何「adenosine 升高」的陈述必须交代测量层级（代谢物定量 / `ADORA3` 下游读出 / 酶表达代理）。**禁止**以 `ENTPD1`/`NT5E` 表达水平当作腺苷浓度的代理而不加限定。
- **体外–体内冲突（本轴最相关的陷阱）**：本图谱 in vivo 显示 dNK **无实质 `VEGFA` 或 `IFNG`** 表达，与数十年 **IL-2/IL-15 体外培养** dNK 的细胞因子结论相左。adenosine/ectoenzyme 相关功能学结论若来自**培养 dNK**，不得直接搬运为蜕膜内活性证据[r1]。
- **`LILRB1+` dNK 比例与临床的关联是相关的**：**LILRB1+ dNK 比例降低**与低出生体重、子痫前期相关，支持「dNK1 priming」模型；但 `LILRB1` 是 **HLA-G–LILRB1 轴**的受体，**不是** adenosine 轴的组分 —— 不要把两者的临床关联混记[r1]。
- **与 checkpoints 的关系是「并行」不是「替代」**：`KIR2DL1/2DL3–HLA-C`、`KLRB1–CLEC2D`、`TIGIT–PVR`、`LGALS9–HAVCR2(TIM3)`、`PD-L1–PD-1` 与本轴**各自独立成立**。引用任一条时不得以「故其他轴可省」作结[r1]。
- **细胞来源的谱系限定**：巨噬细胞归属存在遗传来源记载不一致（母体单核来源 M3 vs Hofbauer 细胞归为胎儿来源），见 [[ventotormo2018_early_maternal_fetal_interface_atlas]] 的 Annotation Pitfalls 与 `contradictions.md`；本轴受体端 `ADORA3` 的细胞来源定位依该归属而变，**引用须写明所用遗传学归属**[r1]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **肿瘤对照**：TME 的 `CD39(ENTPD1)`（肿瘤浸润 Treg/NK 与内皮）+ `CD73(NT5E)`（肿瘤细胞/基质）→ adenosine → `ADORA2A/ADORA2B` 抑制效应 T；本图谱为**胎盘侧的同构**，但受体端在本图谱中记为 `ADORA3`（巨噬细胞），**不得**与 TME 侧的 `ADORA2A/B` 混为同一表述[r1]。
- **与 [[evt_hlag_hla_nonclassical_immune_evasion_profile]] 的关系**：EVT 同时是 `CD73 (NT5E)`-hi 与 `PD-L1 (CD274)`-hi，故 EVT 在本轴中既是**酶端**又是 checkpoint 配体端 —— 两条并行抑制输出在**同一细胞**汇合[r1]。
- **证据层级记账**：`ENTPD1`（dNK1 判别基因，RNA + 流式 CD39）｜`NT5E`（腺体上皮 + dEVT 高，RNA）｜`ADORA3`（巨噬细胞，RNA）｜三者均为**簇级表达层**，**未**做腺苷浓度定量与 `ADORA3` 阻断实验。
- **消解/验证路径**：① 在连续切片上做 `ENTPD1` + `NT5E` + `ADORA3` 多重 smFISH，定量**同一视野内三者的空间距离**；② 以 CD39/CD73 双染 + 流式（或 CITE-seq 类 ADT）确定同一细胞层面；③ 测蜕膜组织 ADP/adenosine 比值，或在离体蜕膜共培养中用 `ADORA3` 拮抗剂检验功能依赖；④ 用等位/遗传来源拆分（母 vs 胎 SNP）确认 `ADORA3+` 巨噬细胞属于母体还是胎儿区室。