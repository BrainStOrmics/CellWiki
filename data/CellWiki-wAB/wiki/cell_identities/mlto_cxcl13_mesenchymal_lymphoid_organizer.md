---
id: mlto_cxcl13_mesenchymal_lymphoid_organizer
type: cell_identity
granularity: cell_type
title: Mesenchymal Lymphoid Tissue Organizer (mLTo; CCL19+ CCL21+ CXCL13+ UBD+ CLSTN3+ SLC22A3+ APLNR+)
aliases: [mLTo, Mesenchymal LTo, mLTo stromal cell, CXCL13+ lymphoid tissue organizer, Lymphoid tissue organizer mesenchyme]
cl_id: CL:0000057
parent: fibroblast
confused_with: [lec2_madcam1_elto_lymphatic, fibroblast_adamdec1_lamina_propria, fdc_cxcl13_cr1_cr2]
core_signature:
  rna:
    pos: [CCL19, CCL21, CXCL13, UBD, CLSTN3, SLC22A3, TNFSF11, APLNR]
    neg: [PECAM1, PROX1, CD3E, MS4A1]
---

# Mesenchymal Lymphoid Tissue Organizer (mLTo)

> 人胎肠道/肠系膜淋巴结中的**间充质淋巴组织组织者（mLTo）**：以 `CCL19+ CCL21+ CXCL13+`（淋巴趋化因子三联）+ `UBD/CLSTN3/SLC22A3/APLNR` 为签名，**紧邻 `RORC+ CXCR5+` 的 LTi 细胞**，构成人类淋巴器官发生的间充质侧组织者[r1]。

## Contexts

### Homo sapiens · Intestine (fetal, 12–17 PCW; ileum + mLN)
- **RNA** (`10x Chromium scRNA-seq`, 胎儿肠 12–17 PCW): +CCL19[r1], +CCL21[r1], +CXCL13[r1]（淋巴趋化因子三联，招募 `CCR7+`/`CXCR5+` 淋巴细胞）, +UBD[r1], +CLSTN3[r1], +SLC22A3[r1], +TNFSF11(RANKL)[r1], +APLNR[r1]
- **黏附与 NF-κB 程序**: 与黏附分子及 NF-κB 通路基因共同构成 mLTo 签名（作者的 signatur 级描述，非单一基因）[r1]
- **原位邻接验证** (`smFISH`, **15 PCW 回肠**）：mLTo 与 **`RORC+ CXCR5+` LTi** 细胞**位置相邻**——这是「组织者–LTi」配对在人类肠道的直接空间证据[r1]
- **时间窗**: **mLN 约 12 PCW 出现，15 PCW 可解剖分离**；此窗口使 mLTo 得以在淋巴组织尚未成熟时被原位捕获[r1]

### Homo sapiens · Intestine (fetal, spatial)
- **Spatial** (`10x Visium` + `cell2location`, 17 PCW ileum): mLTo 与 [[lec2_madcam1_elto_lymphatic]]、[[ilcp_lti_like_progenitor_intestine]]/LTi 样群体、**naive 免疫亚群**（`SELL+` CD4 T、Treg、未成熟 B）在 **NMF 组织区 `fact_11`** 中共定位；**M 细胞**位于**相邻的 `fact_5`**[r1]

### Homo sapiens · Intestine (Crohn's disease, paediatric)
- **RNA** (`10x Chromium scRNA-seq`, CD ileum 整合): **CD 中的 `T reticular cells`/`stromal-4` 与胎儿 mLTo 转录相似**，并在 **7 例 Crohn's 样本中的 4 例扩张**[r1]

### Homo sapiens · Intestine (adult, 29–69 y)
- **相关但不等同的成人对应**: 成人 **T reticular cell（`CCL19`、`GREM1hi`、`TNFSF13B`）** 与 **FDC（`CXCL13`、`CR1`、`CR2`）** 分别保有两个子程序；它们**不是**胎儿 mLTo 的同一实体（见 Distinguishing）[r1]

## Distinguishing

- **vs [[lec2_madcam1_elto_lymphatic]]（LEC2 / eLTo）**: LEC2 是**淋巴内皮**（`PECAM1+ PROX1+`、`MADCAM1+ VCAM1+ SELE+ GP1BA+ FIBIN+ PAPLN+`），是**唯一 `MADCAM1+` 的 LEC 亚型**，被比拟为 LN 的**被膜下窦底**；mLTo 是**间充质**（`-PECAM1 -PROX1`）。二者在生态位中**并列相邻**，不可互替[r1]。
- **vs [[fibroblast_adamdec1_lamina_propria]]（`ADAMDEC1+` 固有层成纤维）**: 后者位于**黏膜固有层**、`-CCL19/-CCL21/-CXCL13`；mLTo 属**淋巴组织发生**微环境并带趋化因子三联[r1]。
- **vs FDC（`CXCL13 CR1 CR2`）**: FDC 是成人淋巴滤泡的基质；mLTo 的 `CXCL13` 与 FDC 共享，但 mLTo **另具 `CCL19/CCL21/UBD/CLSTN3/SLC22A3/APLNR`**，且为**胎儿/组织发生期**实体。**`CXCL13` 单基因不足以在两者间判别**[r1]。
- **vs 成人 T reticular cell（`CCL19 GREM1hi TNFSF13B`）**: 共享 `CCL19`；mLTo 的 `CXCL13/UBD/CLSTN3/SLC22A3/APLNR` 组合未见于 T reticular cell 描述[r1]。
- **vs [[ilcp_lti_like_progenitor_intestine]]**: 后者是**造血来源的先天淋巴样前体**（`IL7R+ KIT+ RORC+`）；mLTo 是**间充质**（`-IL7R -RORC`）。二者是生态位的**配体–受体两侧**，不是同一谱系[r1]。

## Annotation Pitfalls

- **「LTo 身份」的组织发生限定**: mLTo 的签名是**胎儿淋巴器官发生期**的定义；成人肠道中同一转录态是否存在未被直接验证。**不得**把「mLTo」当作成人稳态基质类型[r1]。
- **`CXCL13` 单标记歧义**: `CXCL13` 同时是 FDC 与 mLTo 的标志，也是 T 细胞募集轴的门控；单凭 `CXCL13+` 定 mLTo 会与 FDC/其他基质混淆，须联合 `CCL19+CCL21+UBD+CLSTN3+`[r1]。
- **`TNFSF11(RANKL)` 的方向**: mLTo 表达 `TNFSF11`（RANKL）；本文中 **NCR+ ILC3** 亦被报道表达 `TNFRSF11A(RANK)`/`TNFSF11`。**同一配体–受体轴的表达可在生态位两侧分别出现**，不能单向据 `TNFSF11+` 判细胞类型[r1]。
- **Crohn's 的「扩张」是病态基质相似性**: CD 的 `T reticular cells`/`stromal-4` 与胎儿 mLTo 的相似性 + 4/7 样本扩张是**关联性证据**（跨发育阶段/跨疾病的转录匹配），不是「成人 CD 中重现胎儿淋巴器官发生」的因果结论[r1]。
- **Visium 共定位是计算去卷积**: `fact_11` 的共定位由 `cell2location`（NMF 组织区 + 去卷积）给出，**非**原位影像直接观察；M 细胞在相邻 `fact_5` 而非同一区，说明区划分辨率的限制[r1]。

## References

- [r1] Elmentaite, R., Kumasaka, N., Roberts, N., Fleming, A., Zeitouni, R., Marini, L., ... & Teichmann, S. A. (2021). Cells of the human intestinal tract mapped across space and time. Nature, 597(7875), 250-256. 10.1038/s41586-021-03852-1 | year: 2021 | if: 50.5 | weight: 48

## Notes

- **主图谱页**: [[elmentaite2021_human_intestine_space_time_atlas]]。
- **生态位页**: [[human_lymphoid_organogenesis_mlto_lec2_lti_niche]]（mLTo + LEC2/eLTo + LTi/ILCP + HEV 的整合生态位）。
- **`cl_id` 说明**: `CL:0000057`（成纤维细胞）为**间充质借用**；本文未给 mLTo 专用 CO 编号。
- **`parent` 说明**: 挂 `fibroblast`（`CL:0000057`）表达间充质身份；mLTo 是**组织发生期的特化基质状态**而非稳定成纤维亚型，此 parent 仅作谱系层级借用。
- **GWAS 关联**: CD 相关**基质**（含 mLTo 样群体）与成人 ILC3、胎儿 ILCP、胎儿 NCR+ ILC3 一同处于 Crohn's 遗传富集清单（FDR < 10%）[r1]。
- **待补**: 成人肠道是否存在 mLTo 对应簇；`CCL19/CCL21/CXCL13` 蛋白层原位验证；mLTo–LTi 配体–受体对的功能扰动。