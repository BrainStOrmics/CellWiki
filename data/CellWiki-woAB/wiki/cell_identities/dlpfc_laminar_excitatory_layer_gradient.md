---
id: dlpfc_laminar_excitatory_layer_gradient
type: cell_identity
granularity: cell_state
title: DLPFC Laminar Excitatory Neuron Layer Placement (upper vs deep; Layer 4-annotated ASD excitatory likely Layer 5)
aliases:
  - DLPFC excitatory laminar gradient
  - Upper vs deep layer excitatory neuron (DLPFC)
  - Mathys Ex2/Ex4/Ex6 upper-layer placement
  - Velmeshev "L4" excitatory neuron (re-registered to L5)
  - Visium-registered excitatory laminar state
cl_id: CL:0002609
parent: cortical_excitatory_pseudolineage
confused_with:
  - cortical_excitatory_l23_velmeshev_asd
  - cortical_excitatory_l4_velmeshev_asd
  - cortical_excitatory_l56_cc_velmeshev_asd
  - cortical_excitatory_l56_cf_velmeshev_epilepsy
  - cortical_excitatory_l34_rorb_eya4
  - cortical_excitatory_l5_hs3st5_pcp4
  - cortical_excitatory_l6_htr2c_tle4
  - cortical_excitatory_neuron_ad_snrna_mathys
core_signature:
  rna:
    pos: [SLC17A7, CUX2, ENC1, RORB, TRABD2A, KRT17]
    neg: [GAD1, GAD2]
---

# DLPFC Laminar Excitatory Neuron Layer Placement

> **层向落位状态（layer-placement state）**，不是一支新谱系：把成体人背外侧前额叶皮层（DLPFC, BA46）的**兴奋性神经元按皮层深度分成「上颗粒层（L2/L3）↔ 深颗粒层（L5/L6）」两段梯度**，并以 Visium 层富集信息为参照系给**外部核图谱的兴奋性亚类重新定层**。核心结论有二：① 在 DLPFC 里**兴奋性神经元的层间多样性高于抑制性**；② 若干外部图谱的既有层标注在空间配准后需要更正（Mathys `Ex2/Ex4/Ex6` → 上颗粒层；Velmeshev 「L4」兴奋性 → 更可能 L5）[r1]。

## Contexts

### Homo sapiens · Dorsolateral Prefrontal Cortex (neurotypical / Visium spatial reference, BA46)
- **Spatial** (`10x Visium`, 12 切片 / 3 供体 / 47,681 spots，见 [[maynard2021_dlpfc_visium_spatial_libd]]): 兴奋性层向梯度以**层富集 DEG**读出，`+CUX2`[r1], `+ENC1`[r1], `+RORB`[r1], `+CCK`[r1], `+NTNG2`[r1], `+TRABD2A`[r1], `+KRT17`[r1]；-GAD1[r1], -GAD2[r1]
- **主要变异轴**：全片转录组方差的第一成分即**层向轴**（灰质 vs 白质）；层富集 DEG 达 **10,633 个（47.6%）**，含 WM 的 7 级分层 FDR<0.05 —— 层位是兴奋性神经元最强的组织维度[r1]（见 [[layer_enrichment_de_linear_mixed_model]]）
- **上颗粒层（upper-layer, L2/L3）判别**：`CUX2` / `ENC1` 为 Visium + Allen ISH 双通道确认的 L2/L3 层 marker；`HPCAL1` 为 L2 富集且向 L4→L6 递减的**梯度**marker（RNAscope 验证）[r1]（见 [[dlpfc_laminar_marker_panel_visium_smfish]]）
- **深颗粒层（deep-layer, L5/L6）判别**：`TRABD2A` → L5；`KRT17` → L6（高 L6、向 L5→L2 递减的梯度，RNAscope 验证）；`RORB` 本项目落在 **L3/L4** 区间[r1]
- **层间边界密度**：`RORB`（L3/L4）为 L4 与 L5 的分界参考；L4 vs L5 成对对照仅 **292 DEGs**（层间差最小的一对），而 WM vs L3 达 **8,500 DEGs**[r1] —— 上/下颗粒层之间的「细粒度层界」信号量级远小于灰/白质差
- **`CCK` 的跨层模式**：`CCK` 在 **L2/L3/L6** 富集（非单一层），故 `CCK+` 不可单独作上颗粒层门控[r1]
- **`FABP7` / `ADCYAP1` / `PVALB`**：层富集但未被 Allen 的 curated 层 marker 集收录 —— 可作层向证据，不作层 marker 金标准[r1]
- **空间配准来源**：兴奋性层位由 enrichment-model 统计把外部核簇映射到 Visium 层得到，见 [[snrna_spatial_registration_enrichment_model]][r1]

### Homo sapiens · Prefrontal cortex (Mathys BA10 AD snRNA-seq; spatial re-registration)
- **RNA** (`10x 3' v2 snRNA-seq`, 70,634 核 / 44 簇 / 48 ROSMAP 供体；见 [[mathys2019_ad_pfc_snrna_rosmap]]): 兴奋性神经元层间多样性**高于抑制性**；`+SLC17A7` 为泛兴奋性门控，不具层判别力[r1]
- **AD 相关兴奋性亚类的重定层**：**`Ex2` / `Ex4` / `Ex6` 优先落于上颗粒层（L2/L3）**[r1] —— 与既往序列切片分配（`Ex4`/`Ex6` 记为深层、`Ex2` 记为无层富集）**直接冲突**，见下 [[#Annotation Pitfalls]] 与 `contradictions.md`
- **AD-rich 亚类的层位**：AD 病理关联最强的兴奋性亚群（[[cortical_excitatory_neuron_ad_rich_ex4_lingo1]]）在空间配准中属**上颗粒层**一侧[r1]
- **抑制性对照**：抑制性亚类的层间富集程度弱于兴奋性，跨层分布更弥散（与 [[cortical_interneuron_ad_snrna_mathys]] 的「非层向组织」注释一致）[r1]
- **原始注释未做层位**：Mathys 2019 本体未给出 Ex0–Ex12 的层分配；本页的层位全部来自**跨数据集空间配准**，不是原作者注释[r1]

### Homo sapiens · Prefrontal cortex (Velmeshev ASD snRNA-seq; spatial re-registration)
- **RNA** (`10x snRNA-seq`, 104,559 核 / 17 簇 / 31 供体; 见 [[asd_cortex_postmortem_snrna_velmeshev2019]]): 兴奋性神经元**比抑制性更层富集**；抑制性亚型在空间上更多样[r1]
- **「L4」兴奋性神经元的再定位**：ASD 队列中标注为 **L4** 的兴奋性神经元（[[cortical_excitatory_l4_velmeshev_asd]]）在空间配准后**更可能对应 L5**[r1]
- **配对影响**：`L4` ↔ `L5` 是本次配准中**层间差最小的成对对照（292 DEGs）**，也是与 L3/L4 `RORB` 区间最近的层界 —— 两者的空间分离本就最弱，故该「L4 → L5」的再归位须视为**重构建议而非终身层标签**[r1]
- **胶质配侧的对照**：少突胶质细胞 → WM；星形胶质细胞 → L1（两套外部图谱一致）[r1] —— 说明本次配准不止作用于神经元

### Homo sapiens · Dorsolateral Prefrontal Cortex (own DLPFC snRNA-seq; spatial registration)
- **RNA** (`snRNA-seq`, 5,231 核 / 2 供体 / 30 簇 / 7 大类): 兴奋性与抑制性各亚类均能分出**上 vs 深**两种层落地；胶质落于 WM[r1]
- **层粒度**：该自产数据集的层分辨到「上/深」两段，而非 L1–L6 单层逐一[x] —— 它是层**梯度**证据，不是层**边界**证据[r1]

### Homo sapiens · Cortex (Hodge MTG layer-dissected NeuN+ snRNA-seq; spatial re-registration)
- **RNA** (`snRNA-seq`, NeuN+ 分选、激光层切; 见 [[snrna_spatial_registration_enrichment_model]]): Visium 层富集 DEG 与其**层切来源一致**（本队列被用作外部一致性对照）[r1]
- **跨脑区适用性**：`LAMP5` / `AQP4` / `FREM3` 等 Hodge **MTG 细胞类型层 marker** 在 DLPFC 空间数据中复现 —— 层向程序跨脑区部分可迁移，但**层 marker 集合本身不可逐一对齐**（仅 59.5% 的既有层 marker 在本队列 FDR<0.05）[r1]

## Distinguishing

- **vs [[cortical_excitatory_l23_velmeshev_asd]] / [[cortical_excitatory_l4_velmeshev_asd]]**：两页锚定的是**ASD 队列的层组级 cell_type**（DEG 负担、SFARI 富集、ADI-R 相关）；本页只承载**层位落点**。本页的空间配准结果（该队列「L4」更可能为 L5）**不修改**这两页的身份/DEG 陈述，仅补充其空间坐标[r1]。
- **vs [[cortical_excitatory_l56_cc_velmeshev_asd]] / [[cortical_excitatory_l56_cf_velmeshev_epilepsy]]**：L5/6 侧被**按投射目标**二分为 CC / CF[r1]；本页的轴是**深度**（上 vs 深），不是投射靶。两轴正交互不替代：CC/CF 是层内亚型轴，上/深是层位置轴。
- **vs [[cortical_excitatory_l34_rorb_eya4]] / [[cortical_excitatory_l5_hs3st5_pcp4]] / [[cortical_excitatory_l6_htr2c_tle4]]**：后三者为 snDrop-seq 图谱的**层内 marker 轴**（`RORB`↔`PCP4`/`EYA4`、`HS3ST5`↔`PCP4`、`HTR2C`/`TLE4`）；本页给出的是**Visium 层富集的成人 DLPFC 读数**（`RORB` 落在 L3/L4、`TRABD2A` L5、`KRT17` L6）。两套体系**不得互相回填**：`EYA4` 只在视皮层读作 L4、`BCL11B` 在本队列层向信号弱/缺失[r1]。
- **vs [[cortical_excitatory_neuron_ad_snrna_mathys]]**：该页是 Mathys 兴奋性主类型（13 亚群、~75% DEG 下调）；本页只回答「`Ex2/Ex4/Ex6` 落在哪一层」，不携带 AD 疾病极性。
- **vs [[forebrain_gabaergic_lineage]]**：本页 `-GAD1/-GAD2`；抑制性侧在空间上**层间多样性更低**、分布更弥散 —— 这是本页「兴奋性更层向」结论的对照极[r1]。
- **vs 层向 marker panel（[[dlpfc_laminar_marker_panel_visium_smfish]]）**：panel 页记录**基因→层**的映射（含 5 个 smFISH 新验证 marker）；本页记录**细胞→层**的落位与外部图谱重定层。gene 层与 cell 层分工，不合并书写。

## Annotation Pitfalls

- **层位不是身份（本页首要陷阱）**：上层 vs 深层是**同一 `cortical_excitatory_pseudolineage` 上的位置状态**（本页因此定为 `granularity: cell_state`，`parent = cortical_excitatory_pseudolineage`）[r1] —— 不得据此新建「上层兴奋性细胞类型」平行页，也不得把层位写进 `neg:` 式的排除门控。
- **`Ex4/Ex6` 的层位冲突（双保留）**：本配准把 Mathys 的 AD 相关兴奋性亚类 **`Ex2`/`Ex4`/`Ex6` 置于上颗粒层 L2/L3**，与既往序列切片分配（`Ex4`/`Ex6` 深层、`Ex2` 无层富集）**相反**[r1]。两说并存：引用本页时须写明「空间配准口径（enrichment model on Visium layers）」；引用旧分配时须写明「序列切片口径」。已登记 `contradictions.md`。
- **ASD「L4」→ L5 是建议而非改名**：Velmeshev 队列的 L4 兴奋性神经元在配准中更可能属 L5[r1]，但 **L4 vs L5 恰是层间差最小的成对对照（292 DEGs）**，且 L4 的**比例在 PFC vs ACC 之间不同**（见 [[cortical_excitatory_l4_velmeshev_asd]]）—— 不得直接把该簇的 `id`、`aliases` 或比例结论改写为 L5。
- **spot 混合 → 层信号是群体平均**：Visium 55 µm spot 均值 **3.3 细胞**（15.0% 单细胞体、9.7% 纯 neuropil），层富集的是**群体平均**表达，不是单细胞归属[r1]（见 [[spatial_spot_mixture_caveat]]）。把 spot 层标签直接当作单细胞层标签会引入混合误差。
- **核内层 marker 判读受限**：外部核图谱为**核读段**口径（含 intron，胞浆转录本缺失）；本配准所依赖的层富集基因多为成熟胞浆 mRNA 富集（Visium **83.3% exon 比对**）[r1]，跨模态比较层向信号时须先统一口径（见 [[nuclear_vs_cellular_read_composition]]）。
- **不可用 `BCL11B` 判 L5**：经典 L5 marker `BCL11B` 在本队列层向信号**弱/缺失**；`PVALB` 层富集但未被 Allen curated；`CCK` 跨 **L2/L3/L6** 三层 —— 单基因判层均会误分[r1]。
- **层间统计功效不均**：L3 层特异 DEG 仅 **183**（最少）、WM **9,124**（最多）。「某亚类在 L3 不富集」可能只是功效不足，而不能读作层间均一[r1]。
- **梯度 ≠ 开关**：`HPCAL1`（L2→L6 递减）与 `KRT17`（L6→L2 递减）是**连续梯度**；把梯度当二元层界会产生模糊归属，也不能据此给出硬性层边界[citation]。
- **外部图谱的配准结果是统计关联，非原位验证**：enrichment-model 的层富集为**统计富集**（OR/p 类统计），属跨数据集**计算**配准；与 RNAscope/ISH 的原位验证（[[smfish]]）不同级别，不得写成同一证据等级[r1]。
- **脑回（gyri）限制 3D 配准**：切片垂直于软膜面才可得层向梯度；皮层脑回走向使**跨供体 3D 配准**与跨切片对齐受限 —— 层位在供体间并非逐点可比[r1]。
- **配准参照系是「手工金标准层标签」**：Visium 层标签由**层富集 DEG 签名引导**的人工注释得到（见 [[guiding_spots_layer_annotation]]）[r1]；据此评估的层位/聚类一致性带**部分循环性**，不宜当作独立金标准。
- **「兴奋性层间多样性 > 抑制性」是相对陈述**：该比较基于两套外部图谱**各自的**注释分辨率（Mathys 44 簇 / Velmeshev 17 簇）；不同簇粒度下的多样性比较不可当绝对值互换[r1]。

## References

- [r1] Maynard, K. R., Collado-Torres, L., Weber, L. M., Uytingco, C., Barry, B. K., Williams, S. R., ... & Jaffe, A. E. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. Nature Neuroscience, 24(3), 425-436. 10.1038/s41593-020-00787-0 | year: 2021 | if: 21.2 | weight: 18.7

## Notes

- **main context 页**：[[maynard2021_dlpfc_visium_spatial_libd]]（12 切片 / 3 供体 / 47,681 spots / spatialLIBD）。
- **上游**：[[layer_enrichment_de_linear_mixed_model]]（76 个层聚合谱 + 线性混合效应，给出 10,633 DEGs）、[[snrna_spatial_registration_enrichment_model]]（把核簇写回层的 enrichment-model 统计）。
- **同批 feature**：[[dlpfc_laminar_marker_panel_visium_smfish]]（基因→层）、[[asd_sczd_gene_set_laminar_enrichment]]（临床基因集的层富集）。
- **`cl_id` 借用**：`CL:0002609`（cortical projection neuron）仅作本体层级锚定，不表示与其它来源的皮层投射神经元亚型分子等价。
- **粒度说明**：本页 `granularity: cell_state`（层位状态，非独立 cell_type）；如未来每个层位分别获得独立分子文献支撑，应以 `parent = dlpfc_laminar_excitatory_layer_gradient` 拆 `cell_state` 子页，而不是新建平行页。
- **命名约定**：`id` 用跨论文通用描述（layer placement / laminar gradient），单篇簇标签（`Ex2`/`Ex4`/`Ex6`、Velmeshev `L4`）收入 `aliases`。
- 待补：① 每套外部图谱逐一亚类的**层富集 OR/p 数值**未在本页展开；② 跨供体 **3D 层配准**与脑回曲率校正流程；③ `HPCAL1`/`KRT17` 梯度的**蛋白层**（IHC）验证。