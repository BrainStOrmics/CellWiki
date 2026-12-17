---
id: human_lymphoid_organogenesis_mlto_lec2_lti_niche
type: feature
feature_kind: spatial_niche
title: Human Fetal Lymphoid-Organogenesis Niche (CXCL13+ mLTo + MADCAM1+ LEC2/eLTo + RORC+ LTi-like/ILCP + HEV)
aliases: [Lymphoid organogenesis niche, mLTo-LEC2-LTi niche, eLTo niche, Fetal gut lymphoid niche, mLN anlage niche, fact_11 zone]
modalities: [rna, spatial]
key_cells: [mlto_cxcl13_mesenchymal_lymphoid_organizer, lec2_madcam1_elto_lymphatic, ilcp_lti_like_progenitor_intestine, intestinal_microfold_cell]
---

# Human Fetal Lymphoid-Organogenesis Niche

> 人类胎儿肠道 / 肠系膜淋巴结（mLN）原位的**淋巴组织发生生态位**：**`CXCL13+` 间充质淋巴组织组织者（mLTo）+ `MADCAM1+` LEC2/eLTo 淋巴内皮 + `RORC+` LTi-like/ILCP** 三者共定位，并由 HEV 与 `PROX1+` 血管佐证。mLN 于 **~12 PCW 出现**、**15 PCW 可解剖**，提供人类淋巴组织发生的**原位观察窗口**[r1]。

## Composition / Mapping

| 组分 | 细胞身份页 | 核心分子 | 定位证据 |
|---|---|---|---|
| **mLTo**（间充质组织者） | [[mlto_cxcl13_mesenchymal_lymphoid_organizer]] | `CCL19`, `CCL21`, `CXCL13`, `UBD`, `CLSTN3`, `SLC22A3`, `APLNR`, `TNFSF11` | 与 `RORC+ CXCR5+` LTi 相邻（15 PCW 回肠 smFISH, n = 2）[r1] |
| **LEC2 / eLTo**（淋巴内皮组织者） | [[lec2_madcam1_elto_lymphatic]] | `MADCAM1`, `VCAM1`, `SELE`, `GP1BA`, `UBD`, `FIBIN`, `PAPLN`, `ANO9` | 本图谱 5 个 LEC 亚型中唯一 `MADCAM1+`；程序模拟 LN 被膜下窦底 [r1] |
| **LTi-like / ILCP** | [[ilcp_lti_like_progenitor_intestine]] | `RORC`, `KIT`, `IL7R`, `TNF`, `LTA`, `LTB`, `ITGB7`, `CXCR5`, `CCR7`, `NRP1`, `NCR2−` | 胎儿 mLN 与胚胎肠；匹配胎儿肝 ILCP 群 [r1] |
| **HEV** | `ACKR1+` 静脉 / HEV 样内皮 | 与 `CXCL13+` mLTo、`RORC+` LTi 聚簇 [r1] | 与 `PROX1+` 血管共同聚类于同一 Visium 分区 [r1] |
| **M 细胞**（相邻区） | [[intestinal_microfold_cell]] | `SPIB`, `CCL20`, `GP2` | 位于相邻分区（Visium zone `fact_5`）[r1] |
| **LEC 其他亚型** | — | LEC1 `ACKR4`/`OTC`（顶棚样）、LEC3 `ADGRG3hi`、LEC4 `SATB2hi`/`PTX3hi`/`CXADRhi`、LEC5 `CLDN11`/`DEGS2`/`ANGPT2hi`/`GJA4hi`（瓣膜样） | 与 LEC2 空间分明 [r1] |

- **成人对应程序**：`T reticular cells`（`CCL19`, `GREM1hi`, `TNFSF13B`）与 FDC（`CXCL13`, `CR1`, `CR2`）被视为 mLTo 的成人淋巴组织对应物，但**未做直接等同验证**[r1]。

## Cross-modal Behavior

- **RNA (`10x scRNA + V(D)J`)**: `ILCP`（`Lin− IL7R+ KIT+ RORC+ CCR6+ NRP1+ NCR2−`，`CXCR5`/`CCR7`/`SCN1B`/`HPN`-high）见于胎儿 mLN 与胚胎肠，被提出为**首个 LTi-like 群体**与 ILC3 祖细胞；LTi-like 另有 3 个簇（`RORC`/`KIT`/`TNF`/`LTA`/`LTB`/`IL7R`/`ITGB7`，无生产性 αβ TCR）[r1]。
- **Spatial (`10x Visium` + `cell2location` 去卷积, 17 PCW ileum)**: **LEC2 / mLTo / LTi 与 naive 免疫亚群共定位** —— `SELL+` CD4 T、Treg、immature B（Visium 分区 `fact_11`）；M 细胞位于相邻分区（`fact_5`）[r1]。
- **In situ (`smFISH`, 15 PCW ileum, n = 2)**: `RORC+ CXCR5+` LTi 与 mLTo 信号**直接相邻**；同一 smFISH 实验同时验证 `BNC2` vs `SCGN`/`GRP` 神经元分支[r1]。
- **Cross-modal caution**: 空间去卷积为**概率性赋值**（cell2location），分区共定位是群体层级的空间相邻证据，**不等于细胞–细胞接触**；smFISH 的邻接证据仅覆盖 mLTo–LTi 一对[r1]。

## Specificity & Pitfalls

- **「胎儿样程序复发」≠ 细胞身份相同**：**Crohn's disease** 中 `CD ILC3` 与胎儿 `NCR+ ILC3` 的配对概率 >60%；`CD T reticular cells` / `stromal-4` 类似胎儿 mLTo 且在 **7 例 CD 中 4 例扩张**。这是**状态/程序相似性**的转录组匹配，**不是**谱系追踪或蛋白层等价证据[r1]。
- **GWAS 方向须与表达数据分开记账**：Crohn's 富集（FDR < 10%）包含成人 `ILC3`、胎儿 [[ilcp_lti_like_progenitor_intestine]]、胎儿 `NCR+ ILC3` 与 CD 相关基质；**疾病遗传力富集属统计关联**，不得写成「该细胞导致 CD」[r1]。
- **LTi-like 3 个簇可能为发育阶段特异**（作者自陈需互补研究确认）——不得把 3 个簇读作 3 个独立细胞类型；任何按簇编号的丰度比较须标注发育窗口[r1]。
- **`MADCAM1` 唯一性依赖 LEC 划分口径**：LEC2 是唯一 `MADCAM1+` LEC 的结论限于本图谱的 5 个 LEC 亚型体系；跨图谱复用前须先确认对方的 LEC 簇体系[r1]。
- **mLN 解剖窗口的假缺如风险**：mLN ~12 PCW 出现、15 PCW 方可解剖；早于此的 mLN「缺如」是解剖可行性限制而非生物学缺如。同期 12–17 PCW 的 ENS 取样中 glia 数量远超 neuron，会压低罕见神经亚型可检出性[r1]。
- **`UBD` 在 mLTo 与 LEC2 间共享** → 单用 `UBD` 无法区分这两个相邻但谱系无关的群体（间充质 vs 淋巴内皮）[r1]。
- **无体内功能扰动**：全篇无 mLTo/LEC2/LTi 的敲除或阻断实验；`TNFSF11`(RANKL)、`CCL19`/`CCL21`/`CXCL13` 的趋化作用属**表达–位置相关性 + 文献机制联想**，非本数据集因果证据[r1]。

## References

- [r1] Elmentaite, R., Kumasaka, N., Roberts, N., Fleming, A., Dann, E., King, H. W., Kleshchevnikov, V., Dabrowska, M., Pritchard, S., Bolt, L., Vieira Braga, F., Lostes-Boladeras, M., Oliver, A., Hook, C., Andrew, K., Skelly, D., Tadross, J., Nicholson, J., Prete, M., ... & Teichmann, S. A. (2021). Cells of the human intestinal tract mapped across space and time. Nature, 597(7875), 250-255. 10.1038/s41586-021-03852-1 | year: 2021 | if: 50.5 | weight: 48

## Notes

- 父级上下文：[[elmentaite2021_human_intestine_space_time_atlas]]。
- **为何建 `spatial_niche` feature 页**：mLTo + LEC2 + LTi-like/ILCP + HEV 是**跨细胞类型的组合体**，任一单细胞身份页只能承载一份要素；共定位（Visium `fact_11`）与直接邻接（smFISH）是**关系性**结论，故以 `feature_kind: spatial_niche` 统一承载。
- **与淋巴结组织发生模块的对照**：LEC2 的 `MADCAM1`/`VCAM1`/`SELE` 组合模拟**淋巴结被膜下窦底（subcapsular sinus floor）**内皮程序，提示肠相关淋巴组织与前哨 LN 共用同一组织发生模块[r1]。
- **Visium 分区编号为原文 NMF 分区**：`fact_11`（淋巴发生分区）与 `fact_5`（M 细胞分区）为本图谱内部编号，跨文献复用须以分子组合而非分区号锚定。
- **相关页面**：[[ilcp_lti_like_progenitor_intestine]], [[mlto_cxcl13_mesenchymal_lymphoid_organizer]], [[lec2_madcam1_elto_lymphatic]], [[intestinal_microfold_cell]], [[fibroblast_adamdec1_lamina_propria]], [[fibroblast_cd74_antigen_presenting]]。
- 待补：mLN 与胎儿胸腺/扁桃体同类生态位的对照；`MADCAM1` 蛋白层（IHC）在 12–17 PCW 肠道的原位确认；CD 中 mLTo-like stroma 扩张的独立队列复核。