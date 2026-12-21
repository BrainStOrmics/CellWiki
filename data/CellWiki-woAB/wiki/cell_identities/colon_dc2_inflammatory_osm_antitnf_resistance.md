---
id: colon_dc2_inflammatory_osm_antitnf_resistance
type: cell_identity
granularity: cell_state
title: Colonic Inflammatory Monocyte / DC2 — OSM+ Hyper-Responsive Myeloid (OSMR+ Fibroblast Axis; Anti-TNF Resistance Signature)
aliases: [Inflammatory monocyte, Inf mono, OSM+ myeloid, OSM+ DC2, DC2 (colonic inflammatory), colonic inflammatory monocyte/DC2]
cl_id: CL:0000990
parent: monocyte
confused_with: [cdc2_il1b_proinflammatory, cdc2_fcn1_blood, cdc2_c1qa_dc3, macrophage, colon_fibroblast_iaf_il11_il13ra2_osmr]
core_signature:
  rna:
    pos: [OSM, IL1B, CCL2, S100A8, S100A9, CD14, FCGR3A]
    neg: [C1QA, CD3E, CDH5]
  protein:
    pos: [CD14, CD16]
    neg: [CD3]
  chromatin:
    motifs: [SPI1, CEBPB]
---

# Colonic Inflammatory Monocyte / DC2 — OSM+ Hyper-Responsive Myeloid

> 结肠黏膜的**炎症单核细胞 / DC2** 状态：以 **`OSM`（oncostatin M）** 为核心输出，与表达 **`OSMR`** 的炎症相关成纤维细胞（IAF，[[colon_fibroblast_iaf_il11_il13ra2_osmr]]）构成同一配体–受体轴；同时**富含抗 TNF 治疗抵抗（anti-TNF resistance）签名**，并在炎症态细胞互作网络中位居**中心枢纽**之一[r1]。

## Contexts

### Homo sapiens · Colon (Ulcerative Colitis / inflamed)
- **RNA** (`10x 3' droplet scRNA-seq`, EPI/LP 分选、配对活检): 髓系 7 亚群中的**炎症单核细胞**与 **DC2** 两群表达 **`OSM`**[r1]
- **Ligand–receptor axis**: `OSM → OSMR` —— 受体端在 **IAF**（[[colon_fibroblast_iaf_il11_il13ra2_osmr]]，`+OSMR`）[r1]；配体–受体共现与表达相关性支持该轴（见 [[colonic_receptor_ligand_compartment_rewiring_uc]]）
- **Anti-TNF resistance enrichment**: 本群**富集抗 TNF 抵抗签名**；该签名源于 **bulk 荟萃分析（60 应答者 vs 57 无应答者，经去卷积分配到单细胞）**，而非单细胞层面的治疗队列 [r1]
- **Interactome hub**: **炎症单核细胞**是该图谱炎症态互作网络的**中心枢纽**之一（与 **M-like 细胞**、**IAF** 并列）[r1]
- **Network module**: 炎症态最显著的互作模块之一为 **巨噬细胞–CD8⁺IL-17⁺ T 细胞**（p<10⁻⁴），本群作为髓系侧参与该模块的趋化/炎症因子输出 [r1]
- **Treg/上皮相关侧面**: 上皮 `IL18` 上调与 Treg 比例相关（ρ=0.68）；`IL22` 来自 **CD4⁺ 活化 Foshi T 细胞**并与 `IL22RA1+` 肠上皮相关（ρ=0.55）——二者与本群**分属不同轴**，不要混记 [r1]

### Homo sapiens · Colon (Ulcerative Colitis / non-inflamed)
- **Δ vs inflamed**: 差异表达签名在**内镜下正常**的 UC 活检中与炎症活检高度相似 —— 见 [[uc_non_inflamed_inflamed_transcriptional_equivalence]]；因此 `OSM`/抗 TNF 抵抗签名**不应**以「内镜下正常」判为缺席 [r1]

### Homo sapiens · Colon (healthy / homeostasis)
- **Baseline**: 稳态结肠髓系以**巨噬细胞**为主；炎症单核细胞群在稳态占比低，`OSM` 输出与抗 TNF 抵抗签名以疾病态为主要语境 [r1]
- **Macrophage contrast**: 稳态/疾病巨噬细胞侧另见 `PRKCB` meta-模块（`GPR65`、`ADCY7`、`PTGER4`、`PTPRC`、`SH2B3`）→ cAMP 信号激活；该程序记录在巨噬细胞语境，**不属本页** [r1]

## Distinguishing

- **vs [[cdc2_il1b_proinflammatory]] / [[cdc2_fcn1_blood]]**: 那些是**其他图谱**（肿瘤/血）的 cDC2 状态，由 `IL1B`/`FCN1`/`CD14` 与各自队列的簇号体系定义；本页的判别增量是 **`+OSM` 输出 + OSMR⁺ 成纤维轴 + 抗 TNF 抵抗签名富集**，跨队列**不可直接合并**（无任一侧做过 CCA 整合或交叉门控）。
- **vs [[macrophage]]**: 本群保留单核细胞程序（`+S100A8/+S100A9/+VCAN/+CD14`）而**低/缺**成熟巨噬细胞的 `C1QA/B/C`、`MRC1`、`MARCO`；巨噬细胞侧的 cAMP/`PRKCB` 程序亦不在本页。
- **vs [[colon_fibroblast_iaf_il11_il13ra2_osmr]]**: IAF 是**受体端（`+OSMR`）**并输出 `IL11/IL24/IL13RA2`；本页是**配体端（`+OSM`）**。二者共属一条轴，但是**两个不同细胞身份**，不得合并为同一页。
- **vs [[cd4_treg]] / [[colon_treg_tnf_producing_uc]]**: Treg 侧为 `+FOXP3/+CTLA4`；本页为 `-FOXP3`、髓系 `+CD14` 程序。
- **vs [[colon_cd8_il17_t_cell_cd4_coexpressing]]**: CD8⁺IL-17⁺ T 细胞为 `+CD8A/+IL17A/+CD3E`；本页 `-CD3E`、`-CD8A`。

## Annotation Pitfalls

- **抗 TNF 抵抗签名的证据层级**: 该签名来自 **bulk 荟萃（60R vs 57NR）+ 去卷积**，非单细胞治疗队列；「本群富集该签名」是**去卷积富集**结论，不能读作「本群导致抗 TNF 失败」[r1]。
- **签名富集 ≠ 疗效预测力**: 论文另在**治疗前**（pre-treatment）活检的 bulk 去卷积中报告无应答者富集；这是**横断面关联**，未做前瞻性验证 [r1]。
- **`OSM → OSMR` 是计算推断**: 来自受体–配体共现与表达相关性（Ramilowski 网络），**无**阻断实验或蛋白层共定位；不得写成已证明的旁分泌环路 [r1]。
- **「炎症单核细胞」与「DC2」在本图谱中常被并述**: 二者均表达 `OSM` 并均富集抗 TNF 抵抗签名，论文多以「inflammatory monocytes and DC2s」并列；本页把两者记为**同一页的两个并述群体**，但**不**主张二者是同一细胞类型 —— 髓系 7 亚群中二者是不同簇 [r1]。
- **簇身份依赖本图谱髓系分类**: 髓系共 7 个亚群；本页的 `OSM+` 判据不得与 cDC2 的通用门控（`CD1C/HLA-DQ/CLEC10A`）互换，单凭 `CD14` 亦不能判本群 [r1]。
- **「中心枢纽」是网络度中心性**: 枢纽判定来自互作网络的连接度/模块参与，非功能实验；且本图谱**未回收中性粒细胞与 pDC**，「枢纽」排名**限于已回收的 51 个亚群** [r1]。
- **ambient RNA 校正**: `S100A8/A9`、`IL1B`、`CCL2` 等髓系高丰度转录本受 ambient RNA 影响显著；作者 DE 模型做了 ambient RNA 校正，但**签名打分**本身仍为转录本级推断 [r1]。
- **配对取样限制**: 3 例 UC 患者有非炎症/炎症两种状态的重复活检，其余为单次；个体间异质性与样本配对不完全，比例结论以组成性检验+单变量检验双口径报告 [r1]。

## References

- [r1] Smillie, C. S., Biton, M., Ordovas-Montanes, J., Sullivan, K. M., Burgin, G., Graham, D. B., Yu, V., Herbst, R., Herman, J. S., Loader, J., ... & Regev, A. (2019). Intra- and Inter-cellular Rewiring of the Human Colon during Ulcerative Colitis. Cell, 178(3), 714-730. 10.1016/j.cell.2019.06.029 | year: 2019 | if: 45.5 | weight: 42

## Notes

- 谱系挂接：[[monocyte]]（`CL:0000576`）；本体借用 `CL:0000990`（conventional dendritic cell 锚点）以标注其 DC2 一侧，本页实际覆盖**炎症单核细胞 + DC2 两个并述群体**。
- 语境页：[[smillie2019_ulcerative_colitis_colon_atlas]]；检测方案：[[colon_biopsy_epi_lp_fractionated_10x_scrna_smillie2019]]。
- 相关特征页：[[colonic_receptor_ligand_compartment_rewiring_uc]]（OSM→IAF 轴）、[[ibd_gwas_single_cell_coexpression_module_causal_gene_nomination]]、[[uc_non_inflamed_inflamed_transcriptional_equivalence]]。
- **`granularity: cell_state` 的理由**：本页描述的是在 UC 炎症语境下被激活/富集的髓系**状态**（`OSM` 高输出 + 抗 TNF 抵抗签名），而非一个独立谱系；稳态结肠该群体占比低 [r1]。