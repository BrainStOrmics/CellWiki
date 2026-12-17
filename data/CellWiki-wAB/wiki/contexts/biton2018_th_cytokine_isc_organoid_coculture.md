---
id: biton2018_th_cytokine_isc_organoid_coculture
type: context
title: Mouse Small-Intestinal IEC/ISC & LP-CD45 scRNA-seq + Th-Cytokine Organoid Co-Culture System (Biton 2018)
species: Mus musculus
tissue: Small intestine
uberon_id: UBERON:0002108
aliases:
- Biton 2018 ISC–Th coculture system
- Biton2018 IEC-LP paired scRNA-seq
- Th-cytokine ISC organoid platform
conditions:
- homeostasis
- Th-cytokine organoid co-culture
- OTII co-culture
- MHCIIΔgut
- MHCIIΔISC
- Foxp3-DTR
- B6 nude
- TCRβ-KO
- Salmonella
- Heligmosomoides polygyrus
---

# Mouse Small-Intestinal IEC/ISC & LP-CD45 scRNA-seq + Th-Cytokine Organoid Co-Culture System (Biton 2018)

> 一套**配对分选的双区室 scRNA-seq 平台**（上皮 FACS-sorted `EPCAM+` 1,522 IECs + 粘膜固有层 `CD45+` 24,649 cells）叠加上**体外 Th 极化 / 重组细胞因子–类器官共培养**与**遗传扰动（MHCIIΔgut / MHCIIΔISC / Foxp3-DTR / nude / TCRβ-KO）**、**抗原呈递读出（DQ-Ova、OTII 共培养）**与**感染模型（*S. Typhimurium*、*H. polygyrus*）**的复合体系。其核心产出是「**Lgr5+ ISC 是非传统 MHCII+ 抗原呈递细胞**」与「**ISC 沿 stem→differentiation 伪时序被 Treg/IL-10 vs Th1/Th2/Th17 细胞因子沿同一轴双向推动**」[r1]。

## Spatial Compartments

- **Crypt base（隐窝基底部）**：[[intestinal_stem_cell_lgr5]] 及其三态 [[isc_mhcii_neg_quiescent_isc1]]（MHCII-lo/−, Ki67-low）、[[intestinal_stem_cell_lgr5]]（MHCII+ proliferative）；紧邻 [[intestinal_paneth_cell]] 提供 Wnt 生态位[r1]。
- **Crypt lamina propria（隐窝旁 LP）**：**`CD4+` T 细胞与 Lgr5+ ISC 贴邻**（IFA + 活体成像）；该处 `CD4+` 在 MHCIIΔgut 与感染后减少，而**绒毛部 LP `CD4+` 不变** —— 即「crypt LP」与「villus LP」必须分区计数[r1]。
- **Lamina propria 免疫区室（`CD45+`，24,649 cells）**：[[dendritic_cell]]、[[macrophage]]、`Th1`/`Th2`/`Th17`/[[cd4_treg]]、ILC；**Treg 是 LP `Il10` 的主导来源**[r1]。
- **发育/效应轴（tuft–ILC2）**：[[intestinal_tuft_cell]] 的 `Il25`–ILC2 环路在本系统中被引用为背景机制[r1]。
- **Villus（绒毛）**：吸收谱系终末（[[intestinal_enterocyte]]）与 [[intestinal_goblet_cell]]；Treg 缺失时此处出现「成熟肠上皮细胞↓、前体↑」的重塑[r1]。

## Cell Roster

### homeostasis（paired IEC + LP scRNA-seq）
- **Epithelial（`EPCAM+` FACS-sorted，1,522 IECs，Seurat）**：[[intestinal_stem_cell_lgr5]]（拆为 [[isc_mhcii_neg_quiescent_isc1]]、[[intestinal_stem_cell_lgr5]]）、[[transit_amplifying_cell]]、enterocyte progenitor、[[intestinal_enterocyte]]、[[intestinal_paneth_cell]]、[[intestinal_goblet_cell]]、[[intestinal_tuft_cell]]、[[intestinal_enteroendocrine_cell]] [r1]
- **Immune（`CD45+` LP，24,649 cells）**：[[dendritic_cell]]、[[macrophage]]、Th1 / Th2 / Th17、[[cd4_treg]]（**LP `Il10` 主导来源**）、ILC [r1]
- **Crypt-niche 读法**：隐窝旁 LP `CD4+` T 细胞与 Lgr5+ ISC 在空间上紧邻；crypt LP 与 villus LP 的 `CD4+` 密度须分开报告[r1]

### 体外 Th 极化 / 重组细胞因子–类器官共培养（organoid cytokine platform）
- **驱动 stem-like 端（ISC-I）**：**IL-10**（↑ISC 扩张、伪时序向 stem-like 端、↑clonogenicity）；Treg 共培养同向[r1]
- **驱动分化端（↓ISC，↑TA）**：**IFNγ（Th1）**、**IL-13（Th2）**、**IL-17A（Th17）**；其中 Th1 额外上调 Paneth 基因 + IEC MHCII，Th2 额外上调 tuft 且下调 Paneth/goblet 与 clonogenicity[r1]
- **独立臂**：**IL-22** ↑enterocyte 数目与类器官生长（与 IL-10 不同向）[r1]
- **配体–受体先验**：IEC/ISC 表达 `Ifngr`、`Il13ra1`、`Il4ra`、`Il17ra`、`Il10rb`、`Il22ra` 等受体（`Il10ra` 低，仅 bulk qPCR）[r1]

### 遗传扰动（稳态）
- **MHCIIΔgut**（`H2-Ab1fl/fl × Villin-Cre-ERT2`，Tam 10 d；1,559 IECs）：ISC 比例 **+17.6%**、`Lgr5+` 细胞 **+30.3%**（`Lgr5`/`Olfm4` 原位验证）；crypt LP `CD4+` ↓；**↑ISC-II / ↓ISC-III** [r1]
- **MHCIIΔISC**（`H2-Ab1fl/fl × Lgr5-GFP-CreERT2`）：`Lgr5-GFP+` ISC ↑（FACS + IFA）；共培养中无 OTII 激活；**LP `CD11c+` 细胞仍保留 MHCII**（上皮特异性对照）[r1]
- **B6 nude（T 细胞缺陷；2,967 IECs，n=2）**：ISC 组分 **+52.5%**；↑TA、↑enteroendocrine；↓enterocyte progenitor [r1]
- **TCRβ-KO（9,488 IEC profiles，n=2）**：ISC 池 **+35.0%**；↓enterocyte progenitor；↑goblet；`Lgr5` mRNA 原位 ↑ [r1]
- **Foxp3-DTR（DT 4–7 d）**：**↓ISC 池（聚类口径 −66.3%）**、`Lgr5` 原位 ↓；**↑ISC-II/III、↓ISC-I**；↑TA / enterocyte progenitor、↑tuft、↑goblet、↓成熟 enterocyte；**无显著肠道炎症、无显著细胞死亡增加**；MLN / LP / 隐窝旁 `CD4+` T 细胞 ↑ [r1]

### 感染模型
- ***Salmonella enterica* ser. Typhimurium SL1344（10⁸ cells）**：Th1 型；↑[[intestinal_paneth_cell]]，↑IEC MHCII；**↓ISC-I 程序、↑ISC-II/III**；pan-stem 轻度 ↓ [r1]
- ***Heligmosomoides polygyrus*（200 L3）**：Th2 型；↑[[intestinal_tuft_cell]]，↑IEC MHCII；ISC 状态轴位移与 Salmonella 同向 [r1]
- **MHCII 阻断 × 感染**：`α-MHCII`（vs `α-IgG`）→ **↓tuft 比例、↑ISC 比例**；MHCIIgut−/− 或 MHCIIΔISC → 几无/无 tuft 扩张、↑Lgr5、**worm burden 66 ± 12.46 vs 16.17 ± 5.94（n=6/组，p<0.005）** [r1]
- **MHCIIgut−/− 感染后免疫谱**：DC **+61.6%**（基线无此差异）；免疫亚群中**仅 DC 与 macrophage** 显著受影响；基线即存在 T 细胞激活签名，感染后进一步增强 [r1]

## Annotation Pitfalls

- **MHCII 不是「免疫细胞专属」**：在 `EPCAM+` 上皮中回收 MHCII 程序（`Cd74`/`H2-Ab1`/`H2-Aa` + 非经典共刺激 `Sectm1a`/`Sectm1b`）。若按「MHCII+ = 造血来源」的默认门控，会把 ISC-II/III 整群判为免疫细胞污染[r1]。
- **DQ-Ova 不能用 Lgr5-GFP 通道分选**：GFP 与 DQ-Ova 荧光重叠，故抗原加工流式只能做在 `EPCAM+` 总上皮上（约 10% DQ-Ova+，DC 约 40%），**DQ-Ova+ 上皮细胞富集 stem 签名**属于**间接**证据，不能读作「Lgr5+ ISC 单细胞水平被证实加工抗原」[r1]。
- **MHCIIΔISC 是嵌合（mosaic）模型**：Cre 在 `Lgr5-GFP` 等位驱动，**未做免疫谱分析**；因此 MHCIIΔISC 的表型不能直接与 MHCIIΔgut 的免疫谱结果对读[r1]。
- **`α-MHCII` 抗体阻断无法排除间接 APC 效应**（DC、或改变 ISC 自身状态后级联影响）——抗菌/抗寄生虫表型与「上皮 MHCII 直接呈递」之间存在推断间隙[r1]。
- **离体 Th 极化不完美**：ex vivo 极化的 Th2 中 `IL-4`/`IL-13` 阳性率 **<20%**，故「Th2 共培养」的阴性结果效力弱于阳性结果；重组细胞因子臂（IL-13、IL-4）应优先于共培养臂解释[r1]。
- **类器官不能完全分化出 goblet/Paneth 谱系**：体外「谱系偏斜」只能在可回收的分支上读（tuft/enterocyte 可解释，Paneth/goblet 结论主要依赖体内 scRNA-seq）[r1]。
- **Lgr5-GFP 报告本身是嵌合的**：FACS 门（GFP-high）与 scRNA 簇命名不完全等价；ISC-I/II/III 三态来自**扩散映射伪时序 + MHCII 极性**，而非 GFP 亮度[r1]。
- **分组检验力**：nude（n=2，2,967 IECs）与 TCRβ-KO（n=2，9,488 profiles）都是**极小的动物数**，比例差（+52.5% / +35.0%）不宜作为效应量估计；MHCIIΔgut 的 1,559 IECs 同样偏小[r1]。

## References

- [r1] Biton, M., Haber, A. L., Rogel, N., Burgin, G., Beyaz, S., Schnell, A., Ashenberg, O., Su, C.-W., Smillie, C., Shekhar, K., Chen, Z., Wu, C., Ordovas-Montanes, J., Alvarez, D., Herbst, R. H., Graham, D. B., Yu, M., Regev, A., & Xavier, R. J. (2018). T helper cell cytokines modulate intestinal stem cell renewal and differentiation. Cell, 175(5), 1307-1320.e22. 10.1016/j.cell.2018.10.008 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **本页定位**：这是**实验系统/扰动语境**页，只记分选方案、细胞池、扰动与群体变化 Delta（以及判读陷阱）；单个细胞身份的门控签名见 [[intestinal_stem_cell_lgr5]]、[[intestinal_stem_cell_lgr5]]、[[isc_mhcii_neg_quiescent_isc1]]。
- **配套 feature 页**：抗原呈递→Th 激活 [[isc_mhcii_antigen_presentation_th_activation]]；非经典共刺激 [[isc_sectm1a_sectm1b_noncanonical_costimulation]]；Treg–IL-10 反馈 [[treg_il10_isc_selfrenewal_feedback_axis]]；Th 细胞因子谱系偏斜 [[th_cytokine_isc_differentiation_lineage_skew]]；Treg 缺失 [[foxp3_dtr_treg_depletion_aberrant_iec_differentiation]]；T 细胞缺陷 [[tcell_deficiency_isc_expansion_nude_tcrb_ko]]；MHCII 消融模型 [[mhcii_gut_ablation_isc_expansion_model]]；感染位移 [[salmonella_hpolygyrus_isc_state_shift]]；蠕虫清除轴 [[isc_mhcii_axis_hpolygyrus_tuft_remodeling_clearance]]；伪时序轴 [[isc_pseudotime_isc1_isc2_isc3_diffusion_map]]。
- **配套 assay 页**：[[epithelial_dq_ova_antigen_processing_flow]]、[[otii_th_coculture_il2_proliferation]]、[[organoid_cytokine_clonogenicity_assay]]。
- **平台**：Seurat（scRNA-seq 聚类）；Haghverdi 扩散映射（伪时序）；FACS（MHCII、Lgr5-GFP）；IFA / RNA in situ（`Lgr5`、`Olfm4`、MHCII、`Ki67`）；活体成像（crypt LP `CD4+`–ISC 邻近）；类器官 clonogenicity（reseed 后 day-3，n=6/组）；worm burden 计数[r1]。
- **与 Haber 2017 的关系**：上皮分选（`EPCAM+` / `CD24a` 策略）与 IEC 参考框架继承自同一课题组的前作（见 [[intestinal_stem_cell_lgr5]] [r1]），因此本系统与 [[intestinal_tuft_cell]] 的 tuft 比例基线（~1.9%）可直接对读；但本页的 ISC-I/II/III 三态拆分是 Biton 2018 新增，前作没有[r1]。