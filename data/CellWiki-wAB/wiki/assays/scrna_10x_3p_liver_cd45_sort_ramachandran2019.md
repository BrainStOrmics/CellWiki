---
id: scrna_10x_3p_liver_cd45_sort_ramachandran2019
type: assay
title: Liver CD45+/CD45− FACS-Sorted 10x 3' scRNA-seq Workflow (Pronase/Collagenase B dissociation; <3 h pre-encapsulation)
modality: multiome
aliases: [Ramachandran 2019 liver dissociation protocol, CD45+/CD45− liver scRNA-seq workflow, cirrhotic liver dissociation and imaging workflow]
---

# Liver CD45+/CD45− FACS-Sorted 10x 3' scRNA-seq Workflow (Ramachandran 2019)

> 肝硬化肝组织**从楔形活检到液滴包裹 <3 h** 的完整实验流水线：`pronase` + `collagenase B` + `DNase` 消化 → **CD45⁺ / CD45⁻ 双 FACS 分选** → `10x Chromium 3′ v2`；平行的 **PBMC（CD45⁺CD66b⁻）参考臂**用于**驻留性判据（CXCR4）**；下游配套 **FFPE 多重 IF（酪胺放大）**、**smFISH（RNAscope `Hs-TREM2`）**、**`CLEC4M` IHC** 与**流式黏附实验**（ACKR1 依赖的白细胞跨内皮迁移）[r1]。

## Detection Biases

- **<3 h 时限的取向性偏置**：全流程被压缩在**患者取材 → 液滴包裹 <3 h** 内以抑制解离应激签名（如热休克/早期应答基因）。这**降低了**应激基因对分群的影响，但也意味着**不适用于处理时间长的脆弱样本**——若另一研究流程 >3 h，其「应激高」簇不可与本流程直接对照[r1]。
- **楔形活检 + 非缺血取材**：组织取自在**血管阻断前**的非缺血肝段，避免缺血相关转录程序（对应把手术时段差异当作组间差异读取的风险）[r1]。
- **消化酶组合决定回收谱**：`pronase 5 mg/ml` + `collagenase B` + `DNase`。**pronase 强烈**，会**低估脆弱与大体积细胞**（LSEC、hepatocyte）；因此「肝硬化中 LSEC 减少」不可从本文比例直接判为真实丢失[r1]。
- **CD45⁺ / CD45⁻ 双分选 = 非免疫区室的富集**：所有 NPC（内皮、间充质）只能经 **CD45⁻** 分选回收；「比例」是**分选后**组成，**非组织占比**[r1]。引用簇比例时必须带此限定。
- **平行 PBMC 参考臂（CD45⁺CD66b⁻）**：用于定义**肝驻留 vs 循环**的对照轴；同时 `CD66b`⁻ 排除粒细胞。缺此参考臂的图谱无法做驻留性过滤[r1]。
- **小鼠比较臂的酶组合不同**：小鼠工作用 `collagenase D` + `collagenase V` + `dispase` + `DNase`；**两物种的回收谱不同**，跨物种的「比例」不可对比（CCA 是对簇的聚合对齐，非比例比较）[r1]。
- **CCl4 模型的时间点**：细胞取于**末次注射后 24 h**，即**活动性纤维化**时相；与人类终末期硬化（长期沉积、已形成的间隔）的时相**不同**，故小鼠侧只支持「细胞状态守恒」而非「纤维化阶段等价」[r1]。
- **固定与切片**：组织固定走 **4% NBF 24 h → FFPE**；**酪胺放大**（Cy3 / Cy5 / Fluorescein）多重 IF。酪胺放大的信号强度与抗体/通道耦合相关，**跨通道不可比绝对强度**；共表达判定依赖**同一切片内的空间重叠**，非定量的双标阈值[r1]。
- **RNAscope smFISH**：`Hs-TREM2` 探针（ACD 420498）。靶向面板（少数基因），**不能用于发现新 marker**；每细胞转录本点数与 UMI 深度不可换算；「未检出」应先怀疑探针效率[r1]。
- **IHC（AMEC 显色）**：`CLEC4M` 免疫组化用作稳态 LSEC 样结构的**形态学参照**（显色法的定量能力弱于荧光，仅作有/无与区域分布判断）[r1]。
- **成像**：AxioScan.Z1 全片扫描，**20×**（smFISH 用 **40×**）[r1]。
- **流式黏附实验**：体外**流动腔黏附**读出**白细胞跨内皮迁移**；以 **`ACKR1` 敲低**验证其依赖——这是功能层的独立模态，非转录组层[r1]。

## QC & Artifact Signals

- **血液污染簇（须显式剔除）**：肝驻留细胞的 `CXCR4` 高于 PBMC；据此剔除**簇 1 与 13**（血液来源簇）。**未设血液参考臂的图谱无法发现这两簇**；若把簇 1/13 留在肝簇集合内，会人为高估循环免疫细胞在肝内的占比[r1]。
- **解离应激签名**：把 `<3 h` 记作该签名的**正面控制**；若某簇的应激基因整体偏高，先查其荧光/回收与解离时长，而非直接赋予生物学含义[r1]。
- **分选后细胞数的组间差异**：每臂仅 **n=5 肝**；per-liver 细胞数是「扩张/耗竭」判定的分母，**未做协变量校正**（病因混杂：病毒性、酒精性等）。「相等」（如 `TIMD4`⁺ KC）可能是检出力不足而非等价检验成立[r1]。
- **脆弱细胞低于真实比例**：LSEC/hepatocyte 在小细胞层中被系统性低估；比较时优先用**每肝细胞数**，并把它标注为下限[r1]。
- **EC 亚群的判别轴被误用**：经典内皮标志（`PECAM1`, `CDH5`）在本文中**不具判别力**；拆分内皮只能用 `CD34`, `CLEC4M`, `PLVAP`, `VWA1`, `ACKR1`, `JAG1`。用 `CD34`⁺ 做「泛内皮」门控会**带走 SAEndo 而漏掉 CD34⁻ 的 LSEC**[r1]。
- **FFPE 切片与解离数据的模态拼接**：smFISH/IF 在**独立切片**上完成，**非同一张切片的多通道共捕获**；因此空间结论只到**区域归属**层，无细胞间距离统计[r1]。
- **无空间转录组臂**：无 Visium/Xenium/MERSCOPE 类空间定量数据；「共定位」的定量强度只能到 IF/smFISH 的目视+区域计数[r1]。

## Cross-modal Alignment

- **RNA（解离 scRNA → 簇身份）→ 蛋白/原位（区域归属）**：簇由 10x 3′ 判别基因定义；`Hs-TREM2` smFISH + `MNDA` IF + 胶原把 SAMΦ 定位到**胶原阳性间隔**、排除实质结节；`CLEC4M` IHC 对照稳态内皮残存[r1]。被验证的细胞身份以 `cell_identity` 页为唯一真相源：[[samphi_scar_associated_macrophage_trem2_cd9]]、[[saendo1_profibrogenic_plvap_vwa1_scar]]、[[saendo2_immunomodulatory_ackr1_scar]]、[[sames_scar_associated_mesenchymal_pdgfra]]。
- **RNA（簇内共表达）→ CellPhoneDB（配体–受体推断）**：生态位内配体–受体对由三群共表达统计推断；**其成立以「三群同处一间隔」为先验**，由上述原位层提供[r1]。见 [[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]]、[[fibrotic_neck_saendo_jag_notch3_axis_dbz]]。
- **RNA → ex vivo 功能（蛋白/细胞层面）**：分选 SAMΦ 的**条件培养基** → 原代 HSC 纤维状胶原 ↑；硬化 EC + 原代 HSC 共培养 → 纤维状胶原 ↑（**DBZ** 抑制、`NOTCH3` 敲低 ↓）；`TNFSF12` / `PDGF-BB` 诱导 HSC 增殖（受体阻断可抑制）[r1]。
- **RNA → 流式黏附功能**：硬化内皮 `ACKR1` ↑ 与**跨内皮迁移** ↑，`ACKR1` 敲低可减弱——连接 [[saendo2_immunomodulatory_ackr1_scar]] 与功能表型[r1]。
- **人与小鼠的模态拼接**：人类 MP 簇 vs 小鼠 CCl4 MP 簇的 **CCA 聚合**（见 [[sc_aggregation_cross_species_human_mouse_liver]]）；同模态（scRNA）跨物种对齐，可判簇对应，**不可**判比例[r1]。
- **与其他肝图谱的对齐限度**：与 [[aizarani2019_human_liver_atlas]]（mCEL-Seq2 plate-based、非患病、无纤维化臂）的平台与分选策略均不同，**只能做方向性对照**，簇比例不可互比[r1]。

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., Portman, J. R., Matchett, K. P., Brice, M., Marwick, J. A., Taylor, R. S., Efremova, M., Vento-Tormo, R., Carragher, N. O., Kendall, T. J., Fallowfield, J. A., Harrison, E. M., Mole, D. J., Wigmore, S. J., Newsome, P. N., Weston, C. J., Iredale, J. P., Tacke, F., Pollard, J. W., Ponting, C. P., Marioni, J. C., Teichmann, S. A., & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. | year: 2019 | if: 50.5 | weight: 47

## Notes

- **平台**：`10x Genomics Chromium 3′ v2`（肝）；平行 PBMC 参考（CD45⁺CD66b⁻）。
- **规模**：>100,000 细胞测序 → **66,135** 个肝驻留细胞；**21 簇 / 10 谱系**；10 例肝（5 健康 + 5 肝硬化）。
- **配套原位工具卡**：[[smfish]]（RNAscope 类单分子 ISH 的用途/对齐规则与此处 `Hs-TREM2` 探针一致）；显色 IHC 与酪胺放大 IF 未单建页。
- **上下文**：[[human_cirrhotic_liver_cd45_npc_ramachandran2019]]；跨物种对齐卡：[[sc_aggregation_cross_species_human_mouse_liver]]。
- **开放数据**：`livercellatlas.mvm.ed.ac.uk`。
- **冲突状态**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。