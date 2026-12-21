---
id: lec2_madcam1_elto_lymphatic
type: cell_identity
granularity: cell_type
title: LEC2 / eLTo Lymphatic Endothelial Cell (MADCAM1+ VCAM1+ SELE+ GP1BA+ UBD+ FIBIN+ PAPLN+; LN Subcapsular-Sinus-Floor-Like Organizer)
aliases: [LEC2, eLTo, Endothelial lymphoid tissue organizer, MADCAM1+ LEC, Lymphatic endothelial organizer]
cl_id: CL:0002138
parent: endothelial_lymphatic
confused_with: [endothelial_lyve1_lymphatic, mlto_cxcl13_mesenchymal_lymphoid_organizer, endothelial_ackr1_hev_like]
core_signature:
  rna:
    pos: [MADCAM1, VCAM1, SELE, GP1BA, UBD, FIBIN, PAPLN, PROX1]
    neg: [ACKR4, ADGRG3, SATB2, CLDN11]
---

# LEC2 / eLTo Lymphatic Endothelial Cell

> 人胎肠道的**淋巴内皮细胞亚型 2（LEC2）**，同时被作者定义为**内皮淋巴组织组织者（eLTo）**：以 **`MADCAM1+`** 为唯一硬判别（**全部 LEC 中只有 LEC2 表达 `MADCAM1`**），并携带 `VCAM1+ SELE+ GP1BA+ UBD+ FIBIN+ PAPLN+`，功能上**比拟淋巴结（LN）被膜下窦底**的内皮组织者程序[r1]。

## Contexts

### Homo sapiens · Intestine (fetal, 12–17 PCW; ileum + mLN)
- **RNA** (`10x Chromium scRNA-seq`): +MADCAM1[r1]（**唯一 LEC 中的 `MADCAM1+` 亚型**）, +VCAM1[r1], +SELE[r1], +GP1BA[r1], +UBD[r1], +FIBIN[r1], +PAPLN[r1]
- **淋巴内皮通用**: `PROX1+`（本文以 `PROX1+` 血管与 `CXCL13+` mLTo/`RORC+` LTi 共聚簇作为既存描述）[r1]
- **其它 eLTo 相关标志（作者列出的组合）**: `ANO9`, `TNFRSF9`, `THY1`, `CXCL5`, `CCL20`[r1]
- **黏附/募集程序**: 与 [[mlto_cxcl13_mesenchymal_lymphoid_organizer]]（`CXCL13+` mLTo）、`RORC+` LTi 共处一区；**HEV** 与 `PROX1+` 血管在 `CXCL13+` mLTo / `RORC+` LTi 区共聚簇[r1]

### Homo sapiens · Intestine (fetal, spatial — Visium + cell2location, 17 PCW ileum)
- **Spatial** (`10x Visium` + `cell2location`): LEC2 与 mLTo、LTi-like/[[ilcp_lti_like_progenitor_intestine]]、**naive 免疫亚群**（`SELL+` CD4 T、Treg、未成熟 B）在 **NMF 组织区 `fact_11`** 共定位；**M 细胞**位于**相邻 `fact_5`**[r1]

### Homo sapiens · Intestine (adult, 29–69 y)
- **Caveat**: 本文的 LEC2/eLTo 定义来自**胎儿**样本；成人的淋巴内皮亚型划分依据另一坐标系（`PROX1+` 血管、HEV 相关表述），**未见**成人 LEC2 的直接对应陈述[r1]

## Distinguishing

- **vs LEC1（`ACKR4`/`OTC`）**: LEC1 的 `ACKR4/OTC` 程序被比拟为 **LN 被膜（ceiling）样**；LEC2 为**被膜下窦底（floor）样**。判别：LEC2 = `MADCAM1+ VCAM1+ SELE+ GP1BA+ UBD+ FIBIN+ PAPLN+`，`-ACKR4`[r1]。
- **vs LEC3（`ADGRG3hi`）**: 以 `ADGRG3` 高的亚型，与 LEC2 的 `MADCAM1` 组合互斥[r1]。
- **vs LEC4（`SATB2hi`/`PTX3hi`/`CXADRhi`）**: 判别为 `SATB2/PTX3/CXADR` 高，`-MADCAM1`[r1]。
- **vs LEC5（`CLDN11`/`DEGS2`/`ANGPT2hi`/`GJA4hi`）**: LEC5 被比拟为**瓣膜样（valve-like）**，以 `CLDN11/DEGS2/ANGPT2/GJA4` 定义，`-MADCAM1`[r1]。
- **vs [[mlto_cxcl13_mesenchymal_lymphoid_organizer]]（mLTo）**: mLTo 为**间充质**（`CCL19+ CCL21+ CXCL13+ UBD+ CLSTN3+ SLC22A3+ APLNR+`，`-PECAM1 -PROX1`）；LEC2 为**淋巴内皮**（`PROX1+ MADCAM1+`）。**注意二者共享 `UBD`**——`UBD+` 不能单独用于区分 mLTo 与 LEC2[r1]。
- **vs [[endothelial_lyve1_lymphatic]]（`LYVE1+` LEC）**: `LYVE1` 是经典淋巴内皮门控，但本文 LEC2 的判别轴是 `MADCAM1/VCAM1/SELE/GP1BA` 与 `UBD/FIBIN/PAPLN`；**不要把 `LYVE1+` 当作 LEC2 判据**（本页未将 `LYVE1` 列入 core_signature）。
- **vs [[endothelial_ackr1_hev_like]]（ACKR1+ HEV 样 EC）**: 该页是**人血内皮**（`ACKR1/SELP/SELE/IL33/MADCAM1+`、`-CHST4`，直肠癌治疗后语境）；与本页**共享 `MADCAM1`/`SELE`** 但**物种/语境/谱系都不同**（血内皮 HEV 样 vs 淋巴内皮 eLTo），禁止合并为同一 `cell_state`[r2]。

## Annotation Pitfalls

- **`MADCAM1` 是唯一硬判别，但非淋巴内皮专属**: `MADCAM1` 也出现在 **HEV 样血内皮**（如 [[endothelial_ackr1_hev_like]]）与黏膜地址素语境中。判定 LEC2 必须同时有 `PROX1+` 的淋巴内皮身份与 `-ACKR4/-ADGRG3/-SATB2/-CLDN11` 的排除组合[r1,r2]。
- **`UBD` 共享陷阱**: `UBD` 在 mLTo 与 LEC2 中**均阳性**；用 `UBD+` 在生态位内区分两者会失败，必须用 `PECAM1/PROX1`（内皮）与 `CCL19/CCL21/CLSTN3/SLC22A3`（间充质）分轴[r1]。
- **「比拟 LN 被膜下窦底」是形态-功能类比**: 该表述是作者基于转录签名的**类比推断**；本文未做 LN 与肠道的直接解剖学/蛋白层对照，**不得**读成「LEC2 就是 LN 被膜下窦底细胞」[r1]。
- **Visium 共定位是计算推断**: `fact_11` 的共定位来自 `cell2location` 去卷积 + NMF 组织区，非原位影像；M 细胞落在**相邻 `fact_5`** 而非同一区，是分辨率限制[r1]。
- **胎儿限定**: 本页所有签名基于**胎儿 12–17 PCW** 样本；成人肠道淋巴内皮中是否存在 `MADCAM1+` LEC2 未被验证[r1]。

## References

- [r1] Elmentaite, R., Kumasaka, N., Roberts, N., Fleming, A., Zeitouni, R., Marini, L., ... & Teichmann, S. A. (2021). Cells of the human intestinal tract mapped across space and time. Nature, 597(7875), 250-256. 10.1038/s41586-021-03852-1 | year: 2021 | if: 50.5 | weight: 48
- [r2] Gao, J., Zhang, Y., ... (2025). [ACKR1+ HEV-like endothelial cells in rectal cancer after total neoadjuvant therapy]. Cancer Cell, 33(11), ... 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 50.3 | weight: 48.3

## Notes

- **主图谱页**: [[elmentaite2021_human_intestine_space_time_atlas]]。
- **生态位页**: [[human_lymphoid_organogenesis_mlto_lec2_lti_niche]]。
- **`parent` 说明**: 挂 `endothelial_lymphatic`（`CL:0002138`）；注意工作区现有的 `endothelial_lymphatic` 页尚未建立（软链），如需可用 `endothelial_lyve1_lymphatic` 作近期锚点。
- **LEC 五型全表（本文）**: LEC1 `ACKR4/OTC`（被膜样）、**LEC2 `MADCAM1+`（被膜下窦底样，本页）**、LEC3 `ADGRG3hi`、LEC4 `SATB2hi/PTX3hi/CXADRhi`、LEC5 `CLDN11/DEGS2/ANGPT2hi/GJA4hi`（瓣膜样）[r1]。
- **待补**: `MADCAM1`/`VCAM1` 蛋白层（IHC/IF）验证；成人肠道 `MADCAM1+` 淋巴内皮的对应簇；LEC2 与 HEV 样血内皮在同一组织的直接对照。