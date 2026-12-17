---
id: mouse_otic_neuronal_lineage_sun2022
type: context
title: Mouse Otic Neuronal Lineage Multi-Age Atlas (E9.5/E11.5/E13.5; Foxg1Cre-Ai9, 10x scRNA-seq, Sun 2022)
species: Mus musculus
tissue: Inner ear (otic vesicle / cochleovestibular ganglion)
uberon_id: UBERON:0001846
aliases: [Sun 2022 otic neuronal lineage, Foxg1Cre-Ai9 otic atlas, E9.5-E11.5-E13.5 CVG atlas, otic neuronal lineage multi-age atlas]
conditions: [embryonic_e9_5, embryonic_e11_5, embryonic_e13_5, fate_mapped_foxg1_lineage]
---

# Mouse Otic Neuronal Lineage Multi-Age Atlas (E9.5/E11.5/E13.5; Foxg1Cre-Ai9, 10x scRNA-seq, Sun 2022)

> 小鼠胚胎**耳囊（otic vesicle, OV）→ 蜗前庭神经节（cochleovestibular ganglion, CVG）→ 前庭/螺旋神经节神经元（VGN/SGN）**谱系的三个时间窗 10x Genomics 3′ scRNA-seq 先验池。样本来自 *Foxg1-IRES-Cre/+; Rosa26-Ai9/+*（Foxg1Cre-Ai9）胚胎的耳囊/耳周微解剖组织，`Foxg1` 谱系以 TdTomato 永久标记，用于前瞻性富集与回溯性谱系归属[r1]。

- **规模**：E9.5 = **9,485** 细胞（19,675 基因，4,618 基因/细胞，1 repeat）；E11.5 = **24,747** 细胞（22,123 基因，3,526/细胞，3 repeats）；E13.5 = **31,484** 细胞（22,220 基因，3,419/细胞，4 repeats）[r1]
- **主簇数**：12（E9.5）→ 12（E11.5）→ 10（E13.5）[r1]
- **正交验证**：E9.5 **smFISH**（见 [[smfish]]）、E9.5–P30 免疫荧光、以及 5 个命运图谱敲入品系 *Myt1-EGFPiCre*、*Tlx3-Cre*、*Dll1-CreER*、*Shox2-3×V5-P2A-Cre*、*Casz1-3×HA-P2A-Tdtomato*[r1]
- **轨迹分析**：VGN 与 SGN 谱系**分别**做拟时序（pseudotime），各谱系的动态基因划分为 6 个 cluster[r1]

## Spatial Compartments

> 本节只记录解剖/微解剖分区与组织学归属；分子门控以各 `cell_identity` 页为唯一真相源。

- **Anterior–ventral OV margin（神经发生出口）**: CVG 优先由 OV 的**前–腹侧**产生；**背侧 `Tbx1`-high 域抑制 CVG 命运**，构成神经发生的位置许可边界[r1] → [[otic_neuroblast_early]], [[otic_epithelium_tbx1_ov]]
- **Dorsal OV domain（`Sp5` / `Id3` 富集）**: 背侧 OV 特异信号由 smFISH 验证 → [[otic_epithelium_tbx1_ov]] [r1]
- **Periotic / delaminating zone（脱层 CVG）**: `Insm1+` 仅限于**正在脱层的 CVG**，`Shox2` 在 E9.5 镜像 `Insm1`，标记 OV 中承诺进入 CVG 的 `Neurog1+` 亚群 → [[otic_neuroblast_early]] [r1]
- **Geniculate ganglion（GG，基板来源、与 CVG 共用解剖位置）**: 占据 CVG/GG 共用簇（E11.5-5）的亚群之一 → [[otic_geniculate_ganglion_neuron]] [r1]
- **Cochleovestibular ganglion（CVG）本体**: 脱层后神经母细胞池 → [[otic_neuroblast_late]] → VGN（[[otic_vestibular_ganglion_neuron]]）/ SGN（[[otic_spiral_ganglion_neuron]]）分流 [r1]
- **Otic/CN VIII 神经胶质通道（NCC 来源，非 CVG 来源）**: `Sox10+/Pax3+` 细胞为 `Tdtomato−`、`Myt1−`、`Shox2−` → [[otic_inner_ear_glia]] [r1]
- **非内耳围组织（微解剖富集区）**: 表皮 `Trp63+`、上皮–鳃基板/咽弓 `Ripply3+ Six1+`、后脑神经管 `Sox3+`、premigratory NCC `Foxd3+`、后脑单胺能前体、咽中胚层 `Lhx2+`、背侧菱脑 `Wnt1+`、内皮 `Cd34+`、血/红系 `Hbb-bh1+`、巨核细胞 `Pf4+`、脊索 `Shh+`、脉络丛 `Ttr+ Otx2+`、黑色素细胞 `Dct+ Ednrb+ Tyr+`、边缘细胞 `Heyl+`、NCC 间充质 `Twist1+ Prrx1+ Prrx2+`[r1]

## Cell Roster

### embryonic_e9_5

- **Otic vesicle epithelium**: [[otic_epithelium_tbx1_ov]]（E9.5-12；106 细胞；`Tbx1`-high）[r1]
- **Committed CVG neuroblast**: [[otic_neuroblast_early]]（E9.5-12-1；**仅 10 细胞**；`Insm1+ Neurog1+ Neurod1+`，残存 `Epcam+`）[r1]
- **Geniculate ganglion neuron**: [[otic_geniculate_ganglion_neuron]]（E9.5-8；269 细胞；`Tlx2+ Neurog2+ Phox2a+ Phox2b+ Neurod1+`）[r1]

### embryonic_e11_5

- **CVG/GG 共用簇 E11.5-5（645 细胞）拆为 5 个亚簇**：E11.5-5-1（248，[[otic_neuroblast_late]]，`Sox2+ Myt1− Insm1+ Neurod1+ Neurog1+ Fgf10+`）、E11.5-5-2（162，[[otic_vestibular_ganglion_neuron]]，`Tlx3+ Myt1+ Sox2− Phox2b−`）、E11.5-5-3（125，[[otic_geniculate_ganglion_neuron]]，`Phox2b+ Tlx3+ Myt1+`）、E11.5-5-4（83，[[otic_spiral_ganglion_neuron]]，`Epha5+ Myt1+ Sox2−`）、E11.5-5-5（27，`Prrx1+` 间充质）[r1]
- **OV epithelium E11.5-4（772 细胞）**: 分为 `Rorb+` 腹侧与 `Sema3e+` 背侧两个亚域，均为 `Fbxo2+` → [[otic_epithelium_tbx1_ov]] [r1]
- **Glia**: [[otic_inner_ear_glia]]（E11.5-3；946 细胞；`Sox10+`）[r1]

### embryonic_e13_5

- **CVG 簇 E13.5-3（1,310 细胞；`Insm1+ Myt1+ Fgf10+ Epcam−`）拆为 4 个亚簇**：E13.5-3-1（570，[[otic_spiral_ganglion_neuron]] 分化中，`Shh+ Epha5+ Insm1`-high，**无 subtype**）、E13.5-3-2（238，[[otic_neuroblast_late]]，`Neurog1`-high，以 SGN 祖细胞为主）、E13.5-3-3（195，[[otic_vestibular_ganglion_neuron_1_sall3]]）、E13.5-3-4（174，[[otic_vestibular_ganglion_neuron_2_gata3]]）[r1]
- **Glia**: [[otic_inner_ear_glia]]（E13.5-4；640 细胞；`Mpz+`/`Plp1+`）[r1]

### 群体比例 Delta（跨龄比较）

- **CVG 簇持续扩张**：E9.5 仅 10 个已承诺 CVG → E11.5 E11.5-5 645 细胞 → E13.5 E13.5-3 1,310 细胞，反映 E9.5–E13.5 的**持续神经发生**而非一次性爆发[r1]
- **E13.5 未分化 CVG（238）仍显著存在**：在拟时序上**比 E11.5 已分化的 SGN 更"年轻"**，说明神经节**产出**（CVG 生产）与**分化**（VGN/SGN 特化）在同一时间窗内**并行**——与耳蜗毛细胞"先产完感觉前体、再启动分化"的模式不同，见 [[otic_concurrent_neurogenesis_differentiation_mode]] [r1]
- **VGN 先于 SGN 亚型化**：E13.5 时 VGN 已分为 VGN-1（195）/VGN-2（174）两亚型，而 E13.5-3-1 的 SGN **无任何可检出亚型**，仅少数散在 `Lypd1+` → 见 [[otic_vgn_subtype_emergence_asynchrony]] [r1]
- **`Shox2` 表达 Delta**：E11.5 → E13.5 期间在 VGN 中**轻度下降**，在 SGN 中**不降**，且始终 SGN > VGN[r1]
- **`Casz1` 表达 Delta**：E13.5 时 VGN 的 mRNA 与蛋白水平均高于 SGN[r1]

## Annotation Pitfalls

- **`Trp63+` 表皮细胞是解剖污染物**，不属于内耳；所有内耳相关分析必须剔除[r1]
- **E9.5 已承诺 CVG 仅 10 细胞**：E9.5 最早承诺态的独特 marker 可能被漏检，`Myt1`/`Casz1`/`Shox2`/`Sall3` 的归属部分依赖小样本，判读时须保留该不确定性[r1]
- **不是所有 `Neurog1+` 耳囊细胞都是未分化 CVG**：`Insm1+` 细胞才专一产生 VGN 或 SGN，且本数据集中 `Insm1` 仅限于**正在脱层的 CVG**；用 `Neurog1` 单独圈定 CVG 会混入尚未承诺的 OV 上皮[r1]
- **`Tlx3` 单独定 VGN 有局限**（作者自陈）：`Tlx3` 仍是唯一经命运图谱验证确认的 VGN 特异性基因；`Phox2b+ Tlx3+ Myt1+` 的 E11.5-5-3 实为 **GG**，因此单用 `Tlx3` 会把 GG 误判为 VGN，须联合 `Phox2b−`/`Tlx2−`/`Neurog2−` 排除[r1]
- **`Pvalb` 比 `Sall3` 更宽**：VGN 中同时存在 `Tdtomato+ Pvalb+ Sall3+` 与 `Tdtomato+ Pvalb+ Sall3−` 细胞，`Sall3` 才是 VGN-1 特异标记[r1]
- **`Myt1` 也在成人毛细胞中表达**（utricle, P1）：但 `Shox2` 谱系细胞为 `Myo7a+` 毛细胞**阴性**，故 `Shox2` 谱系才是干净的 CVG 足迹；`Myt1+ Tuj1+` 细胞同时 `Sox2−`，可排除胶质[r1]
- **成体 VGN 亚型身份为推断**：VGN-1/VGN-2 及终末 SGN 亚型结论**严格限于 E13.5**；成体 VGN 亚型由 `Myt1`/`Casz1`/`Shox2` 的异质性模式**推断**而来，可能还存在更多成体 VGN 亚型[r1]
- **`Casz1-3×HA/+;Tdtomato` 报告信号太弱**，高信噪比成像须改用 HA 抗体检测，不能据 Tdtomato 直接定量[r1]
- **解离丢失空间信息**：本上下文所有分区均为微解剖先验 + 标志基因归属的推断，作者明确建议后续以单细胞 + 空间转录组补足[r1]
- **拟时序不是真实时间**：E13.5 未分化 CVG "younger" 的判断来自拟时序排序，不是分期胚胎实测[r1]
- **旁证与边界**：本上下文只覆盖耳囊/耳周早期神经元谱系；成体小鼠与人类内耳、毛细胞/支持细胞成熟谱系不在本页范围内[r1]

## References

- [r1] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 39(12), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5

## Notes

- **与 [[mouse_e10_5_otocyst_development]] 的分工**：该上下文为 E10.5 单一窗口、*Pax2-Cre* 分选、96 基因 qRT-PCR 面板，仅覆盖耳囊上皮与早期/晚期神经母细胞（无神经元终末态、无胶质）；本上下文为 **E9.5/E11.5/E13.5 三窗口、*Foxg1Cre-Ai9* 谱系、全转录组 10x scRNA-seq**，向下延伸至 VGN/SGN 及其亚型、GG 与 NCC 来源胶质。两者互补，不相互替代。
- **本页只记录空间分区、先验池与群体 Delta**；各细胞类型的 marker 门控以其 `cell_identity` 页为唯一真相源。
- **程序级特征索引**：[[otic_neuroblast_maturation_cascade]]（`Neurog1/Insm1/Shox2 → Myt1 → Casz1`，永久 `Shox2`）、[[otic_vgn_sgn_specification_marker_axis]]（VGN vs SGN 轴）、[[otic_concurrent_neurogenesis_differentiation_mode]]（并行产出与分化）、[[otic_vgn_subtype_emergence_asynchrony]]（VGN 亚型先于 SGN）。
- **方法学页**：[[smfish]]（smFISH 对 CVG 富集基因与背侧 OV 信号的验证）。
- **发育时间轴**：E9.5 → E11.5 → E13.5；成体 VGN/SGN（P30–P42）及成体毛细胞仅作为 `Myt1`/`Casz1`/`Shox2` 长期维持的对照证据引用[r1]。