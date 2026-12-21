---
id: ens_glia_colonic_gfra3_lymphoid_associated
type: cell_identity
granularity: cell_type
title: Colonic-Specific GFRA3+ Lymphoid-Associated Enteric Glial Cell (sole developmental source of GFRA3; expands at 15 PCW near lymphoid follicles)
aliases: [GFRA3+ enteric glia, GFRA3+ colonic glia, lymphoid-associated enteric glia, LaG, Colonic GFRA3 glia, neural-13 GFRA3 cluster]
cl_id: CL:0000255
parent: ens_glia
confused_with: [ens_glia_dhh_rxrg_type1, ens_glia_eln_tfap2a_type2, schwann_cell, enteric_neural_crest_progenitor]
core_signature:
  rna:
    pos: [GFRA3, SOX10, PLP1, S100B, ERBB3, CDH19]
    neg: [RET, SNAP25, ELAVL3, COL1A1]
---

# Colonic-Specific GFRA3+ Lymphoid-Associated Enteric Glial Cell

> 人胎肠神经（ENS）区室中**结肠特异的 `GFRA3+` 肠胶质**：本文数据中是 **`GFRA3` 的唯一发育来源**，在 **15 PCW 扩张**并位于**淋巴滤泡（lymphoid follicles）**邻近，被归为「淋巴相关胶质」[r1]。是肠胶质生成（gliogenesis）与**淋巴组织发生**在结肠的接口。

## Contexts

### Homo sapiens · Colon (fetal, 8–22 PCW)
- **RNA** (`10x 3' droplet scRNA-seq`, 76,592 cells / 77 samples / 17 embryos): +GFRA3[r1], +SOX10[r1], +PLP1[r1], +S100B[r1], +ERBB3[r1], +CDH19[r1], -RET[r1], -SNAP25[r1]
- **独占性**: **`GFRA3` 的唯一发育来源**——本图谱其余全部 ENS 亚簇（神经元与胶质）均不表达 `GFRA3`[r1]；因此 `GFRA3+` 在本数据中可作该型的单向门控
- **区域限制**: **结肠 (colonic) 特异**——小肠中未回收对应簇[r1]
- **时间动力学**: **15 PCW 扩张**（expands at 15 PCW），与淋巴滤泡的出现同相位；被称为**淋巴相关 (lymphoid-associated) 胶质**[r1]
- **区室规模**: 神经 (ENS) 区室共 **13 clusters**（5 glial + 7 neuronal + 其它）；本页为该区室中具区域+免疫定位的亚型[r1]
- **ENS 泛门控（胶质侧共享）**: +SOX10[r1], +PLP1[r1], +S100B[r1], +ERBB3[r1], +CDH19[r1]（属于肠胶质通用程序，**不具判别力**）
- **谱系位置**: 与神经元簇同处 ENS 区室；本文 glial 与 neuronal progenitor **最早时间点即已存在**[r1]

### Homo sapiens · Colon (fetal, disease-gene context)
- **Disease-gene mapping** (`HPO-curated 749 genes`): `SOX10` 与 `RET` 位点落在 ENS / **淋巴相关胶质**的富集谱系中，**Hirschsprung 病 AUC 0.814**[r1]（见 [[fetal_gut_hpo_disease_gene_mapping]]）
- **Caveat**: 该 AUC 是**疾病基因在谱系 marker 上的富集度**，不是诊断分类器的表现；且 `SOX10`/`RET` 是**泛 ENS 位点**，并非本 GFRA3+ 亚型专属[r1]
- **`-RET` 约束**: 与 Elmentaite 2021 一致，**人胎肠全部肠胶质为 `RET` 阴性**（`RET` 是神经元侧受体）——`RET` 位点富集不等于本群表达 `RET`[r1]

### Homo sapiens · Colon (fetal, spatial)
- **Spatial** (`10x Visium`, 8 sections / 5 samples; deconvolved vs adult references): 结肠侧的空间模块中，胶质与淋巴聚集物信号相邻；**颗粒状肌间神经丛 (granule-patterned myenteric plexuses) 以 `RET` 确认**（`RET+` 神经元侧信号，非胶质侧）[r1]
- **Caveat**: 胶质–淋巴滤泡的**邻近关系**来自组织学观察与空间去卷积，**未做**胶质–淋巴细胞的配体–受体扰动实验[r1]

## Distinguishing

- **vs [[ens_glia_dhh_rxrg_type1]]（glia-1，DHH+ RXRG+ NTRK2+ MBP+）**: glia-1 以 `DHH/RXRG/NTRK2/MBP` 判别，其**结肠形式**携带后部 HOX + `TFAP2B`（骶/躯干来源推断）；本页以 **`GFRA3`** 判别并带**淋巴滤泡定位**。两者共享泛胶质 `SOX10/PLP1/S100B/ERBB3/CDH19`，必须用亚型组合判别[r1]。
- **vs [[ens_glia_eln_tfap2a_type2]]（glia-2 / glia-3）**: glia-2 = `ELN+ TFAP2A+ SOX8+ BMP8B+`；glia-3 = `BCAN+ APOE+ CALCA+ HES5+ FRZB+`；本页为 `GFRA3+`，且为**结肠限制 + 淋巴相关**——两者均未报告 `GFRA3` 或淋巴定位[r1]。
- **vs [[schwann_cell]]**: 同为 `SOX10+`；肠胶质为肠壁限制、`-RET`，本页额外携带 `GFRA3`。`SOX10` 亦在施万谱系使用，**`SOX10+` 单标记不可判本型**[r1]。
- **vs [[enteric_neural_crest_progenitor]]**: ENCC 为 `SOX10+` 但**尚未**开启 `MPZ/PLP1/MBP` 成熟胶质程序；本页为已分化胶质态[r1]。
- **vs [[fibroblast_s4_ccxcl13_lymphoid_organizer_fetal_gut]]（S4 淋巴组织成纤维）**: 两者同为「淋巴组织相关基质」且在淋巴滤泡邻域；但 S4 是**间充质**（`CCL19/CCL21/CXCL13+ TNFSF11+`, `-SOX10`）、**小肠限制**且 pre-12 PCW 缺失；本页是**神经外胚层/胶质**（`SOX10+ PLP1+ GFRA3+`）、**结肠限制**。二者**不可互替**，且区域偏好相反[r1]。

## Annotation Pitfalls

- **`GFRA3` 的物种/体系外推**: `GFRA3` 是 GDNF 家族受体（ARTN 优先的 co-receptor）；本文只给出**转录层**证据，**未做** ARTN–GFRA3 功能验证。不得把 `GFRA3+` 直接读作「GDNF 信号响应」或「神经保护」表型[r1]。
- **`GFRA3` 独占有数据集限定**: 「唯一发育来源」是**本图谱内**的陈述（8–22 PCW，全层小肠+结肠）；不代表成体肠道其它细胞（如神经元亚群）绝无 `GFRA3`[r1]。
- **结肠限制 ≠ 小肠胶质不存在**: 本群为**结肠特异**；小肠 ENS 有各自的胶质亚型（见 [[ens_glia_dhh_rxrg_type1]]）——「小肠未回收 GFRA3+ 胶质」是区域比较结论，不是「小肠无胶质」[r1]。
- **`-RET` 是硬约束**: 本文全部肠胶质 `RET−`；`RET` 仅在**神经元**侧（`RET+` myenteric plexus）成立。Hirschsprung 的 `SOX10/RET` 位点富集**不得**被写成「本群表达 `RET`」[r1]。
- **「扩张 at 15 PCW」是单一时间点观察**: 15 PCW 的扩张基于**分组时间点比较**（非连续采样）；时间点之间的动力学（如 12→15→19 PCW 的渐增）无法细化[r1]。
- **「淋巴相关」的因果方向未定**: 胶质是先到并组织淋巴滤泡，还是被淋巴滤泡招募？本文只报**位置相邻 + 同期扩张**（相关性），未做谱系或扰动实验[r1]。
- **`SOX10`/`RET` AUC 0.814 的口径**: 该数值是**疾病基因集对谱系 marker 的富集统计**，不是本群的分类性能；亦不意味着本群即 Hirschsprung 的病变细胞[r1]。
- **与小鼠 `ENTG` 编号不可对应**: 本文 glia 亚型为**人胎肠**划分，与 Zeisel 2018 小鼠 `ENTG1–7`（[[ens_glia]]）**无一一对应**，不得混填 aliases[r1]。

## References

- [r1] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., ... & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **主图谱页**: [[fawknercorbett2021_human_fetal_intestine_atlas]]；空间子图谱 [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]]。
- **关联 feature**: [[fetal_gut_hpo_disease_gene_mapping]]（SOX10/RET → Hirschsprung AUC 0.814）、[[fetal_gut_proximodistal_identity_precrypt_formation]]（SI vs colon 区域身份先于形态发生）。
- **`cl_id` 说明**: `CL:0000255`（enteric glial cell）为本体借用；`parent: ens_glia` 表达肠胶质谱系归属。
- **与 Elmentaite 2021 人胎肠图谱的关系**: 该文的 glia-1/2/3（[[ens_glia_dhh_rxrg_type1]]、[[ens_glia_eln_tfap2a_type2]]）是**三级划分**且均未报告 `GFRA3` 或淋巴定位；本页为**结肠特异 + 淋巴相关**的第四类读数，两套编号体系**不合并**（取样时期、消化方案与聚类粒度不同）[r1]。
- **发育连接**: 本文 ENS 的 neuronal/glial progenitors 自**最早时间点**（8 PCW）即存在；GFRA3+ 胶质是其中**晚期（15 PCW）扩张的结肠分支**，其出现时点晚于泛胶质程序建立[r1]。
- **待补**: `GFRA3` 蛋白层原位验证（IHC/RNAscope）；ARTN–GFRA3 轴的功能实验；GFRA3+ 胶质与淋巴滤泡/ILC3 的配体–受体作图；成体结肠是否存在对应群。