---
id: mouse_nervous_system_cell_atlas_zeisel2018
type: context
title: Mouse Nervous System (whole-nervous-system atlas, Zeisel 2018)
species: Mus musculus
tissue: Nervous system
uberon_id: UBERON:0001016
aliases: [Zeisel 2018 mouse nervous system atlas, Mouse Nervous System 265 clusters, cytograph atlas]
conditions: [adolescent, adult]
---

# Mouse Nervous System (whole-nervous-system atlas, Zeisel 2018)

> 首个跨中枢-外周的小鼠神经系统单细胞图谱：19 个解剖区域、133 个样本、**509,876 个 10x Chromium 液滴细胞（质控后 492,949）**，经保守的 **cytograph** 聚类收敛为 **265 簇 / 160,796 个策展细胞**，命名出 **>70 个分层 taxon**。作为本库小鼠神经系统的**母页（master context）**，本篇只记录空间分区、先验细胞池与群体结构逻辑；marker 表归各 `cell_identity` 页。

## Spatial Compartments

### 取材与样本架构
- **19 个解剖区域 / 133 个样本**：端脑（皮层、海马、纹状体、嗅球）、间脑、中脑（含上/下丘）、后脑（小脑、延髓、脑桥）、脊髓，以及 **DRG、交感神经节、肠神经系统**[r1]。
- **发育时点**：青春期至成年（**P12–30**，部分 6–8 周龄）；品系为 CD-1/Swiss 远交群，另加 **Wnt1-Cre;R26Tomato**（标记神经嵴来源的 PNS/肠神经）与 **vGat-Cre;TdTomato**（标记抑制性神经元）报告系[r1]。
- **空间验证**：**osmFISH**（见 [[osmfish_spatial]]）+ **Allen Mouse Brain Atlas ISH 体素级相关性**（复现 CA1 vs CA3 与皮层 L2/3–L6/6b 层序），另有 **RNAscope** 多重 ISH 用于星形胶质与神经发生验证[r1]。

### 分区轴（AP domain）
- **CNS 神经元先按前后轴 (AP) domain 切分，再切兴奋/抑制**；PNS 神经元（神经嵴来源）与 CNS（神经管来源）在最高层即分离[r1]。

## Cell Roster

### 非神经元 · 胶质与血管
- **Astroependymal**: [[astrocyte]]（全员 `Aqp4+`；区域受限型 ACTE1/2、ACNT1/2、ACMB、ACOB、ACBG）、[[ependymal_cell]]（EPEN / EPMB / EPSC / HYPEN / CHOR）[r1]
- **Oligodendrocyte lineage**: [[oligodendrocyte]]（OPC → COP → NFOL → MOL；OPC/COP/NFOL 为脑内**单一共同类型**，MOL 保留 Hox 记忆）[r1]
- **Vascular & meningeal**: 内皮 VECA（动脉，`Bmx+`）/ VECV（静脉，`Slc38a5+`）/ VECC（毛细血管，`Meox1+`）；3 类周细胞；VSMCA（`Acta2+`, `Tagln+`）；[[vlmc_meningeal_fibroblast]]（VLMC1 `Il33+`、VLMC2 `Ptgds+`、ABC 蛛网膜屏障 `Abcg2+`/`Slc47a1+`、ENMFB 肠系膜细胞性成纤维）[r1]
- **Neural-crest-like glia taxon**（共享 `Sox10`/`Sox9` 依赖、可迁移、不受发育边界约束）: [[ens_glia]]（ENTG1–7，占肠内细胞 **91%**）、[[satellite_glia]]（SATG1 增殖 / SATG2 非增殖）、[[olfactory_ensheathing_cell]]（OEC）、Schwann cell、CNS OPC[r1]

### 神经元
- **PNS 神经元**: [[sensory_neuron_drg]]（肽能 8 / 非肽能 6 / 神经丝 3）、[[sympathetic_neuron]]（2 胆碱能 + 5 去甲肾上腺素能）、[[enteric_neuron]]（9 型，肠肌间神经丛）[r1]
- **CNS · 端脑**: 投射神经元 32 簇（20 皮层谷氨酸能、3 海马锥体、齿状回颗粒、BLA）；纹状体 MSN（D1/D2、背/腹侧；patch `Tshz1+` vs matrix `Gng2+`）；端脑抑制性中间神经元；丘脑 `Meis2+` 群[r1]
- **CNS · 间脑/中脑**: 38 型；**上/下丘多样性最高**（17 个兴奋型 + GABA 能）[r1]
- **CNS · 后脑**: 15 型（甘氨酸能抑制；`VGLUT1+VGLUT2` 兴奋）；小脑 6 型，含 [[purkinje_cell]] 与 CBINH1；见 [[vglut1_vglut2_regional_transition]][r1]
- **CNS · 脊髓**: 22 型，含中央管 **CSF-接触神经元** [[csf_contacting_neuron]]（SCINH11，`Gata2+ Gata3+ Pkd1l2+ Pkd2l1+ Espn+`）[r1]
- **胆碱能/单胺能/肽能 taxon**: 颅神经核（HBCHO3/4）、NTS 肾上腺素能、延髓去甲肾上腺素能、5 个血清素能（`Fev+`）、2 个腹侧中脑多巴胺能（MBDOP2）、15 个肽能类型[r1]
- **出生后神经发生**: 侧脑室下区 RGSZ（`Riiad1+`, `Urah+`）→ SZNBL → OBNBL3；齿状回 RGDG（`Tfap2c+`）→ NBDG → DGNBL1/2 → DGGC；神经母细胞汇总见 [[neuroblast_postnatal]][r1]

### 群体结构 Delta（taxon 层面）
- **分型效率极高**：**248/265 簇（93%）仅需 2 个基因即可唯一识别，17 个需 3 个，无一超过 3 个**[r1]。
- **同源异构边界**：中脑 `MEINH1` 与小脑 `CBINH1` 在分子上不可区分——全图**唯一横跨两个远隔区域**的同一神经元类型[r1]。

## Annotation Pitfalls

- **明确未覆盖的器官/谱系**：**视网膜、嗅上皮、犁鼻器、内耳、副交感神经节**均未取样；肠神经系统**仅取小肠肌间神经丛**（不覆盖黏膜下丛）[r1]。任何「全神经系统」结论须加此限定。
- **刻意过采样鞘系**：后脑/脊髓的少突胶质系被过度采样（>200,000 细胞被移除用于平衡）；作者报告**用完整细胞集不增加额外结构**，但涉及比例的分析须注意此人为平衡[r1]。
- **已知欠采样**：中间神经元、星形胶质（受 osmFISH 分割限制，见 [[osmfish_spatial]]）、以及**小脑 Purkinje 细胞**（胞体过大）被判断为欠采样[r1]。
- **批次效应**：**延髓 / 脑桥**区域存在可检出的批次效应，跨区比较需谨慎[r1]。
- **性别依赖基因**：数据集中存在性别相关基因信号，聚类时未以其为主轴[r1]。
- **注释粒度与验证**：簇标签用 **random forest（精度/召回 82%）**、大类用 **SVM** 指派；与作者既往 **139 个簇**比较达 **98% 一致（84% 完全一致、14% 近似、2% 不符）**。**未做再聚类（no subclustering）**，亦无直接电生理/形态学验证[r1]。
- **谱系标记的通用陷阱**：`Sst` 在端脑为抑制性、在尾侧为兴奋性；`Pvalb` 在端脑为抑制性、在中/后脑为兴奋性——同一 marker 极性依赖解剖语境[r1]，详见 [[vglut1_vglut2_regional_transition]]。
- **跨模态对齐**：本篇为 10x Chromium 3' 液滴 scRNA-seq 单模态，无配对蛋白/染色质；引用其 marker 时不得写作蛋白阳性证据[r1]。

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular Architecture of the Mouse Nervous System. Cell, 174(4), 999-1014. | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 本页为 **Zeisel 2018 母页**：其他 tissue 级 context（如小鼠脊髓、DRG、小脑）如后续入库，应挂到此页的分区，而非重复建立全神经系统页。
- 肠神经系统在本页中的取材局限（仅小肠肌间丛）应在任何引用 [[enteric_neuron]] 的页面中保留。