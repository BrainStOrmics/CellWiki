---
id: cochlear_inner_hair_cell
type: cell_identity
granularity: cell_type
title: Cochlear Inner Hair Cell (IHC; ATP2A3+ CHRM3+ NRXN1+ DNM1+ RIPOR3+, MYO7A+)
aliases: [IHC, inner hair cell, cochlear IHC, organ of Corti inner hair cell, inner sensory hair cell]
cl_id: CL:0000602
parent: epithelial_cell
confused_with: [cochlear_outer_hair_cell, utricular_type_ii_hair_cell_sox2, cochlear_hensen_phalangeal_sulcus_cell]
core_signature:
  rna:
    pos: [ATP2A3, CHRM3, NRXN1, DNM1, RIPOR3, PTPRQ, OTOF]
    neg: [SLC26A5, OCM]
    lo: [DNM3]
  protein:
    pos: [MYO7A, PVALB, ATP2A3, CHRM3, NRXN1, DNM1]
---

# Cochlear Inner Hair Cell (IHC — ATP2A3+ CHRM3+ NRXN1+ DNM1+ RIPOR3+, MYO7A+)

> 耳蜗螺旋器（organ of Corti）的**内毛细胞**，唯一直接与 I 型螺旋神经节传入纤维形成突触的声感受/传入传递细胞。
> 核心门控：`ATP2A3+ CHRM3+ NRXN1+ DNM1+ RIPOR3+`，蛋白层 `MYO7A+ PVALB+`，并以 `-SLC26A5`（prestin 阴性）排除 OHC。
> 本页依据 3/12/24 月龄雄性 C57BL/6J 小鼠耳蜗 **snRNA-seq**（10x 3′ v3.1，12,355 细胞核 / 21 个耳蜗细胞类型）与配对免疫荧光重建[r1]。

## Contexts

### Mus musculus · Cochlea (normal, 3 mo)
- **RNA** (`10x snRNA-seq`): +Ptprq[r1], +Otof[r1], +Tmc1[r1], +Ap3b2[r1], +Ankfn1[r1]（**共享 HC 标记**，与 OHC 共有）; IHC 富集（339 基因，≥1.5× vs OHC）: +Cdh18[r1], +Ano4[r1], +Map4k4[r1], +Ripor3[r1], +Rps6ka2[r1], +Alk[r1], +Kcnab1[r1], +Atp2a3[r1], +Chrm3[r1], +Dnm1[r1], +Lmo7[r1], +Bmper[r1], +Drapc5b[r1], +Cabp1[r1], +Slc7a14[r1], +Grm4[r1], +Syne1[r1], +Nxn1[r1]; -Slc26a5[r1], -Ocm[r1]
- **Protein** (`immunofluorescence`): MYO7A+（HC 身份定义）、PVALB+（IHC 特异，用作 IHC/OHC 与 HC/支持细胞分辨的辅助门控）[r1]
- **Protein — 新验证 IHC 标记** (`IF`): ATP2A3（MYO7A⁺ HC 内点状信号）[r1]; CHRM3（点状）[r1]; NRXN1（**基底/侧膜**分布，与 PVALB 共染）[r1]; DNM1（点状，提示突触小泡功能）[r1]
- **Spatial** (`RNAscope`): *Ripor3*、*Atp2a3*、*Chrm3*、*Nxn1* 在 organ of Corti 的 IHC 层定位，与 OHC 区域分离[r1]
- **组织学背景**: 单层 IHC 位于内外柱细胞（[[cochlear_pillar_deiters_cell]]）内侧，被内指细胞/内边界细胞（[[cochlear_hensen_phalangeal_sulcus_cell]]）包绕支撑[r1]

### Mus musculus · Cochlea (aging, 12 / 24 mo)
- **RNA** (`snRNA-seq`): **378 个衰老 DEG（vs 3 mo）——耳蜗毛细胞中最多**（对照 OHC 极少）[r1]
- **Delta — 下调模块（进行性下降）**: 静纤毛（stereocilium）、突触小泡（synaptic vesicle）、谷氨酸能突触（glutamatergic synapse）、局灶黏附装配、内耳毛细胞分化、脂质转运[r1]
- **Delta — 上调模块**: 12 月龄时胞质核糖体/RNA 剪接/翻译相关模块升高，随后回落（**短时程激活**）[r1]；连续上调为胞内 Na⁺ 稳态、Ca²⁺ 介导信号、L-谷氨酸跨膜转运（**"异常离子通道程序"**）[r1]
- **Delta — 剪接体效应子**: 12 月龄 IHC 富集 *Rbm25, Luc7l3, Prpf4b, Srrm1*；RBM25、LUC7L3 蛋白在老龄 HC 中累积（以 PVALB + F-actin 定义 HC 身份做 IF 定量；RBM25 强度 3 mo ≈25 → 12 mo ≈56 → 24 mo ≈47）[r1]
- **Delta — 转录异质性**: 24 月龄 IHC 的细胞间转录方差升高[r1]
- **区域偏倚（方法学限制）**: 本研究**排除耳蜗基底回**，仅取顶回+中回，故本页年龄结论在顶–中回成立；IHC/OHC 的年龄相关丢失呈**基底→顶回加重**，,因此基底回 IHC 的真实 DEG 负担可能被低估[r1]

### Mus musculus · Utricle (cross-organ contrast)
- **RNA** (`snRNA-seq` 跨器官比较): 耳蜗高表达 1,066 基因 / 前庭高表达 1,266 基因（≥1.5×）[r1]
- **IHC 身份在耳蜗外的边界**: **Ripor3 为耳蜗特异（utricle 中缺席）**，不可作为前庭毛细胞门控[r1]；前庭毛细胞共享 *Ptprq*，但以 *Nrxn3*、*Kcnh7* 等前庭高表达基因为区分[r1]
- **跨器官稳定性**: 上述耳蜗 vs 前庭器官差异**在老化过程中保持稳定**，即老化不消除器官身份程序[r1]

## Distinguishing

- **vs [[cochlear_outer_hair_cell]]**: OHC = `+Slc26a5`(prestin)、`+Dnm3`、`+Chrna10`、`+Ocm`、`+Atp2b2`、`+Fam155a`；IHC = `+Atp2a3`、`+Chrm3`、`+Nxn1`、`+Dnm1`、`+Ripor3`、`+Cdh18`、`+Kcnab1`。两者**共享** *Ptprq / Otof / Tmc1 / Ap3b2 / Ankfn1*，故必须以富集集而非共享集判型；IHC/OHC 的 top-20 DEG 在 3/12/24 月龄**始终保持亚型特异**[r1]。
- **vs [[cochlear_hensen_phalangeal_sulcus_cell]]（及全部耳蜗非感觉上皮）**: 非感觉上皮泛标记 **`Bmp6+`**（柱细胞除外），而 **MYO7A⁺ 毛细胞中 Bmp6 完全缺如** → `-Bmp6` 是 HC 纯度/排除非感觉上皮的实用门控；支持细胞另呈 `Fgfr3+/Gpc2+`[r1]。
- **vs I 型螺旋神经节神经元（[[otic_spiral_ganglion_neuron]]）**: 神经元不表达 *Myo7a*，且带 `+Shox2/+Casz1` 等 SGN 程序；IHC 的 NRXN1 位于**基底/侧膜**（突触前侧），与 SGN 突触后标记空间分离[r1]。
- **vs [[utricular_type_ii_hair_cell_sox2]]**: 前庭支持细胞样中间态以 `Sox2+/Gpc5+` 为特征，IHC 无此组合，且 `-Ripor3` 可直接排除耳蜗 IHC 来源[r1]。

## Annotation Pitfalls

- **核内 RNA ≠ 全细胞 mRNA**：snRNA-seq 捕获核内 pre-mRNA，突触/胞浆 mRNA 的检出被压低；IHC 的 *Otof*（otoferlin）、*Dnm1* 等胞浆/突触相关转录本假阴性风险高，**不可仅凭核内零值作阴性排除**（本研究亦未做胞浆校验）[r1]。
- **`Myo7a` 只作蛋白层门控**：本文 *Myo7a* 依赖免疫荧光（MYO7A），并非 snRNA-seq 判别基因，硬套为转录门控会引入漏检。
- **RIPOR3 的器官专属性**：因 *Ripor3* 在 utricle 完全缺席，"IHC" 不能跨器官借用该门控；跨器官毛细胞身份应用 *Ptprq*（器官共享）+ *Nrxn3*/*Kcnh7*（前庭）反向排除[r1]。
- **11/20 月龄 bulk 与 12/24 月龄 snRNA 年龄轴不对齐**：整体内耳 bulk RNA-seq 取 3/11/20 mo，单核取 3/12/24 mo，故"同月龄"跨模态对号入座前须先做轴对齐[r1]。
- **DEG 计数不可跨类型直接比较**：IHC 378 个衰老 DEG（远多于 OHC）部分反映细胞数与检出深度差异，作者以"共享模块 + 亚型特异 DEG"双口径呈现[r1]。
- **基因计数归属需核对基因符号**：本文原文列表中出现若干无法映射到标准 MGI 符号的条目（如转录组列表内的未注释名字），过滤注释行应以 MGI/Ensembl 官方符号为准，勿据原文拼写建门控。

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7

## Notes

- **谱系位置**: 挂于 [[epithelial_cell]]（`parent`），与 [[cochlear_outer_hair_cell]] 为耳蜗感觉上皮的两大毛细胞终点；未采用禽类 [[avian_sensory_hair_cell]] 为父级（跨物种、跨测序平台，避免谱系混用）。
- **本体锚点**: `CL:0000602`（inner hair cell of organ of Corti）；`CL:0000424`（hair cell）为其上位概念。
- **相关特征页**: [[inner_ear_hair_cell_aging_gene_modules]]（IHC 四模块 GO）· [[rbm25_splicing_hair_cell_aging_axis]]（RBM25 结合 15 基因轴，含 *Ptgds*、*Rgs11* 直接结合证据）· [[inner_ear_inflammaging_shared_signature]]（共享衰老基因集）。
- **相关 assay 页**: [[rbm25_rip_seq]] · [[inner_ear_organoid_shrna_perturbation]]。
- **上下文页**: [[mouse_inner_ear_aging_snrna_xia2025]]。
- **待补**: 基底回 IHC 的单核图谱；人类 IHC 对应物（本文物种限于小鼠）；膜电位/传出胆碱能（CHRM3 相关）功能验证。