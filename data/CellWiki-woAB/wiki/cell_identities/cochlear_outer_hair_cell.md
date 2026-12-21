---
id: cochlear_outer_hair_cell
type: cell_identity
granularity: cell_type
title: Cochlear Outer Hair Cell (OHC; SLC26A5+ DNM3+ CHRNA10+ OCM+ ATP2B2+)
aliases: [OHC, outer hair cell, cochlear OHC, organ of Corti outer hair cell, prestin+ hair cell]
cl_id: CL:0000605
parent: epithelial_cell
confused_with: [cochlear_inner_hair_cell, cochlear_pillar_deiters_cell, utricular_type_ii_hair_cell_cdk15]
core_signature:
  rna:
    pos: [SLC26A5, DNM3, CHRNA10, OCM, ATP2B2, PTPRQ, OTOF]
    neg: [ATP2A3, CHRM3, NRXN1, RIPOR3]
  protein:
    pos: [MYO7A, DNM3, SLC26A5]
---

# Cochlear Outer Hair Cell (OHC — SLC26A5+ DNM3+ CHRNA10+ OCM+ ATP2B2+)

> 耳蜗螺旋器的**外毛细胞**：三排排列，以 prestin（*Slc26a5*）驱动的体电运动（electromotility）承担耳蜗放大器功能，主要受传出胆碱能（*Chrna10*）支配。
> 核心门控：`SLC26A5+ DNM3+ CHRNA10+ OCM+ ATP2B2+`，蛋白层 `MYO7A+`；以 `-ATP2A3/-CHRM3/-NRXN1/-RIPOR3` 排除 IHC。
> 依据 3/12/24 月龄雄性 C57BL/6J 小鼠耳蜗 10x snRNA-seq + 免疫荧光[r1]。

## Contexts

### Mus musculus · Cochlea (normal, 3 mo)
- **RNA** (`10x snRNA-seq`): **共享 HC 标记** +Ptprq[r1], +Otof[r1], +Tmc1[r1], +Ap3b2[r1], +Ankfn1[r1]（与 IHC 共有）; **OHC 富集（40 基因，≥1.5× vs IHC）**: +Slc26a5[r1]（prestin）, +Dnm3[r1], +Magi3[r1], +Strip2[r1], +Sorbs2[r1], +Lpin2[r1], +Plce1[r1], +Sh3gl3[r1], +Chrna10[r1], +Fam57b[r1], +Ocm[r1], +Atp8b1[r1], +Atp2b2[r1], +Fam155a[r1]; -Atp2a3[r1], -Chrm3[r1], -Ripor3[r1], -Cdh18[r1], -Kcnab1[r1]
- **Protein** (`immunofluorescence`): MYO7A+（HC 身份）[r1]; **DNM3 定位于立体纤毛束（stereociliary bundle）基底部、F-actin 束的基底** → 与 IHC 的 DNM1 点状（突触小泡）分布形成鲜明对照[r1]
- **Spatial** (`RNAscope`): *Slc26a5*、*Ocm*、*Dnm3* 在三排 OHC 区域定位；与 IHC 层不重叠[r1]
- **组织学背景**: 三排 OHC 由 [[cochlear_pillar_deiters_cell]] 的 Deiters 细胞（指细胞）相托，外侧紧邻 Hensen 细胞（[[cochlear_hensen_phalangeal_sulcus_cell]]）[r1]

### Mus musculus · Cochlea (aging, 12 / 24 mo)
- **RNA** (`snRNA-seq`): **衰老 DEG 极少**（与 IHC 的 378 个相比）—— 尽管两者共享表达模块[r1]
- **Delta**: 共享的静纤毛/突触/谷氨酸能突触模块下调在 OHC 中仅呈**散在（scattered）**而非 IHC 式的进行性下降[r1]
- **Delta — 转录异质性**: 24 月龄 OHC 细胞间转录异质性（variance）升高（与 HeC、巨噬细胞、星形胶质/AC、ISC/OSC、CF2 一同列入）[r1]
- **共享衰老下调基因（≥3 类细胞，含 OHC）**: *Ucam, Slc26a5, Ocm, Cdh23, Atp2a3*（3 mo 高 → 11/20 mo 低）——故 *Slc26a5*/*Ocm* 下降虽是 OHC 的 marker 丢失，却并非 OHC 专属[r1]
- **亚型特异性保持**: IHC 与 OHC 的 top-20 DEG 在 3/12/24 月龄**始终亚型特异**，即老化不抹平两者身份差异[r1]
- **区域模式**: 年龄相关毛细胞丢失呈**基底→顶回加重**，但本研究**排除基底回**（仅顶+中回），故 OHC 的基底回脆弱性在本数据集中不可直接读出[r1]

### Mus musculus · Utricle (cross-organ contrast)
- **RNA** (`snRNA-seq` 跨器官): 前庭毛细胞富集 *Ptprq*（共享）、*Nrxn3*、*Kcnh7*；耳蜗侧富集 *Emcn*、*Ripor3*（IHC 专属，utricle 缺席）[r1]
- **稳定性质**: 器官层级的这些差异**在整个老化过程中保持稳定**[r1]

## Distinguishing

- **vs [[cochlear_inner_hair_cell]]**: IHC = `+Atp2a3 +Chrm3 +Nxn1 +Dnm1 +Ripor3 +Cdh18 +Kcnab1`；OHC = `+Slc26a5 +Chrna10 +Ocm +Atp2b2 +Atp8b1 +Fam155a`。**共享** *Ptprq/Otof/Tmc1/Ap3b2/Ankfn1*，故此共享集不能判型[r1]。
- **vs [[cochlear_pillar_deiters_cell]]（Deiters 细胞）**: Deiters 为 `Klhl14+ Fgfr3+ Gpc2+`、**Bmp6 阴性**、MYO7A 阴性；OHC 为 `MYO7A+ Bmp6-` —— 注意 `Bmp6` 不能用于 OHC vs 柱细胞/Deiters 的区分（三者皆阴性），须靠 `-Slc26a5` 与形态学[r1]。
- **vs [[cochlear_hensen_phalangeal_sulcus_cell]]（Hensen 细胞）**: `Lockd+ Gpc2+ Bmp6+`（Hensen 为 Bmp6 阳性）→ **`+Bmp6` 可排除毛细胞来源**[r1]。
- **vs 前庭 II 型毛细胞（[[utricular_type_ii_hair_cell_cdk15]] 等）**: 前庭 HC 表达 *Kcnh7* 等钾通道程序且 `-Slc26a5`；OHC 以 prestin（*Slc26a5*）为唯一定位性门控，且 *Chrna10* 在 OHC 内属传出胆碱能受体而非前庭 chrna10/chrm3 组合[r1]。

## Annotation Pitfalls

- **`Slc26a5`/`Ocm` 随龄下降 → 别把老龄 OHC 判成"低质量"**：二者出现在 ≥3 类细胞的共享衰老下调集中[r1]；老龄样本判型应加用 *Atp2b2*/*Chrna10*/*Dnm3* 冗余门控。
- **DNM3 vs DNM1 的定位不同源**：DNM3（OHC，立体纤毛束基底）+ DNM1（IHC，突触小泡点状）是同一内吞机制基因的**亚型分工**，不可把任一等同于"通用毛细胞标记"[r1]。
- **`Bmp6` 不能区分 OHC 与柱细胞/Deiters 细胞**：三者均 Bmp6 阴性；Bmp6 只能把毛细胞从其余非感觉上皮（Hensen/sulcus/Boettcher/RMEC/TBC）中排除[r1]。
- **OHC 衰老结论的强度边界**：本文 OHC 的衰老 DEG 极少，一个合理解释是**基底回未测**（OHC 丢失基底→顶加重）而非 OHC 本身不衰老；作者在 caveats 中明示基底回排除[r1]。
- **OHC 检出对弱酶解更敏感**：全细胞解离下成年毛细胞机械脆弱（故本文改用单核），全细胞方案中 OHC 的比例失真风险高于 IHC。
- **免疫荧光定量的取样偏倚**：RBM25 强度定量用 PVALB + F-actin 定位 HC，PVALB 偏向 IHC，故"耳蜗 HC 整体"定量可能以 IHC 为主，OHC 单独定量须以 MYO7A + prestin 复核[r1]。

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7

## Notes

- **谱系位置**: 挂于 [[epithelial_cell]]；与 [[cochlear_inner_hair_cell]] 并列，**不以禽类 [[avian_sensory_hair_cell]] 为父级**（禽类 BP 高/短毛细胞与哺乳类 IHC/OHC 无分子一一对应声明）。
- **本体锚点**: `CL:0000605`（outer hair cell of organ of Corti）。
- **相关特征页**: [[inner_ear_hair_cell_aging_gene_modules]]（耳蜗四模块）· [[rbm25_splicing_hair_cell_aging_axis]] · [[inner_ear_inflammaging_shared_signature]]。
- **相关上下文页**: [[mouse_inner_ear_aging_snrna_xia2025]]。
- **待补**: 基底回 OHC 的衰老 DEG；OHC 特异性衰老定量（本文以 IHC 为主）；prestin 蛋白随龄定量与听力阈值 8/16/24/32 kHz 的对齐分析（ABR 3 mo ≈26/22/38/53 dB → 24 mo ≈85/86/88/90 dB）[r1]。