---
id: kidney_parietal_epithelial_cell_bowman_vcam1
type: cell_identity
granularity: cell_type
title: Parietal Epithelial Cell (PEC) of Bowman's Capsule — VCAM1+ by IHC (residual parietal epithelium)
aliases: [PEC, Parietal epithelial cell, Bowman's capsule parietal cell, Bowman capsule epithelial cell, PEC (Muto 2021)]
cl_id: CL:0000653
parent: epithelial_cell
confused_with: [kidney_podocyte, kidney_proximal_tubule_s1_s2_s3, kidney_proximal_tubule_vcam1_kim1_injured, kidney_dct_slc12a3_wnk]
core_signature:
  rna:
    pos: [VCAM1, CLDN1, KRT19]
    neg: [NPHS1, NPHS2, LRP2, SLC34A1]
  protein:
    pos: [VCAM1]
---

# Parietal Epithelial Cell (PEC) of Bowman's Capsule

> 肾小球**鲍曼囊壁层上皮细胞**（parietal epithelial cell, PEC）：成人人肾皮质 snRNA-seq 图谱中检出的**囊壁上皮**群体，其 **VCAM1 阳性经免疫组化（IHC）蛋白层确认**[r1]。属**残余壁层上皮**（residual parietal epithelium）——即鲍曼囊内衬上皮的残存部分，与足细胞（[[kidney_podocyte]]）同处囊内但表型互斥。

## Contexts

### Homo sapiens · Kidney (adult, healthy — snRNA-seq + snATAC-seq, cortex)
- **RNA** (`snRNA`, 10x 5′ v2, custom pre-mRNA GTF, GRCh38; 19,985 nuclei / 5 donors, ages 50–62): `PEC` 作为**独立簇**被注释[r1]
- **Protein** (`IHC`): **VCAM1 在鲍曼囊壁层上皮蛋白层阳性**，为本文对该簇的**直接原位验证**[r1]
- **Chromatin** (`snATAC`, 10x v1; 27,034 nuclei, 214,890 peaks; same donors): 该簇在染色质层由 Seurat label transfer（97% 置信阈值）自 snRNA 承接；但作者自陈**稀有细胞类型的 peak-calling 能力受限**，PEC 作为低丰度簇的染色质结论应视为簇级证据[r1] → 见 [[paired_snrna_snatac_label_transfer_harmony_kidney]]
- **Sampling**: 5 供体 / 健康成人（50–62 岁）/ **皮质只取**；无疾病态采样[r1]
- **VCAM1 共享（本文内部）**: `VCAM1` 并非本簇独有 —— 它同时是 [[kidney_proximal_tubule_vcam1_kim1_injured]]（PT_VCAM1 损伤态，占全部核 ~2%、PT 上皮 ~6%）的门控，也在文中记为**残余 `AQP1+` 远端小管 VCAM1+ 细胞**（作者判为 minor）中出现[r1]。**`VCAM1+` 单独不能判定 PEC 身份。**
- **vs 肾小球旁器/足细胞轴**: 文中 `PODO`（podocyte）与该簇分列；作者明确把两者作为**不同簇**处理，PEC 不在足细胞簇内[r1]

## Distinguishing

- **vs [[kidney_podocyte]]**: 足细胞 `NPHS1`(nephrin)+/`NPHS2`(podocin)+，为肾小球滤过屏障的脏层上皮；PEC 为**壁层**上皮，`-NPHS1`/`-NPHS2`[r1]。二者共处鲍曼囊但一在内脏层、一在壁层；**不得**因同属「囊内上皮」而互相合并。
- **vs [[kidney_proximal_tubule_s1_s2_s3]]**: PT 以 `LRP2+ SLC34A1+ SLC5A12+` 门控，`-VCAM1`（稳态 PT）；PEC 为 `LRP2-lo/-SLC34A1-lo`[r1]。
- **vs [[kidney_proximal_tubule_vcam1_kim1_injured]]（PT_VCAM1）**: **本页最高风险的混淆** —— 两者都是 `VCAM1+`，且 PT_VCAM1 亦为皮质低丰度簇[r1]。判别轴有三：① **解剖定位**（PEC = 鲍曼囊壁层，VCAM1 IHC 定位于囊壁；PT_VCAM1 = 近端小管上皮内）；② `HAVCR1`(KIM-1) 在 PT_VCAM1 阳性，PEC 侧未报告；③ 状态性质 —— PT_VCAM1 是**与 PT 连续的损伤/失败修复状态**（HNF4A-low、NF-κB/RELA motif 高、向小鼠 FR-PTC 映射），PEC 是被注释为**残余囊壁上皮类型**的群体[r1] → 见 [[rela_nfkb_vcam1_enhancer_ccan_pt_vcam1]]、[[pt_vcam1_disease_correspondence_failed_repair]]
- **vs 远端小管 VCAM1+ 残余**: 文中以 `AQP1` 共染识别出的**远端小管 VCAM1+ 细胞**被判为**少量（minor）**，作者未将其建为独立簇[r1]。凡引用 `VCAM1+` 须声明是三者中的哪一个。
- **`CLDN1` / `KRT19` 门控的边界**: 本页 `core_signature` 中的 `CLDN1`、`KRT19` 为**领域通用 augment**（囊壁/顶泌类上皮 marker），本文未逐一给出 PEC 的 RNA marker 表[r1]；仅可作交叉核对，不得作为本文证据。
- **注释陷阱（PEC vs POD 的捕获偏置）**: 肾小球壁层上皮在皮质酶解中易与囊内足细胞及近端小管起始段混淆；本文靠**簇级聚类 + VCAM1 IHC 定位**分离，若无原位验证，仅凭 snRNA 的 `VCAM1+` 不能判为 PEC[r1]。

## References

- [r1] Muto, Y., Wilson, P. C., Ledru, N., Wu, H., Dimke, H., Waikar, S. S., & Humphreys, B. D. (2021). Single cell transcriptional and chromatin accessibility profiling redefine cellular heterogeneity in the adult human kidney. Nature Communications, 12(1), 2190. 10.1038/s41467-021-22368-w | year: 2021 | if: 14.7 | weight: 12.2

## Notes

- **命名去除论文前缀**：Muto 2021 的簇标签 `PEC` 已收入 `aliases`；跨论文通用名取「parietal epithelial cell of Bowman's capsule」，本体术语借用 `CL:0000653`。
- **粒度选择**：`granularity: cell_type` + `parent: epithelial_cell`。**未**挂 `kidney_tubule_epithelial_cell` —— PEC 为**鲍曼囊壁层**上皮，非肾小管节段上皮；同时本文 PEC 与足细胞、PT 均分列独立簇，故 `parent` 取泛上皮层。
- **`parent` 说明**: 借用 `epithelial_cell` 仅作**本体层级**用，不表示与肾小管上皮的谱系等价或发育同源性判定；PEC 在文献中亦有「足细胞/PEC 的囊壁-脏层可塑性」讨论，本文**未**提供该轴的证据，故未据此建 `cell_state` 子页。
- **忠实度声明**: 本页 `core_signature` 的**唯一直接来自本文的门控是 `VCAM1`**（经 IHC 蛋白层确认）[r1]；`CLDN1`/`KRT19`/`-NPHS1`/`-NPHS2`/`-LRP2` 均为领域通用 augment 与排除门控，未出现在本文正文，凡引用须另立文献。
- **丰度未量化**: 本文未给出 PEC 占总核数或占肾小球细胞的百分比，故本页不记录比例数字。
- **未覆盖内容**: 无 PEC 在肾小球疾病（FSGS / 新月体 / 糖尿病肾病）中的表达或扩增数据；无 PEC 的染色质开放区/基序富集结论；无基因活性矩阵层面的 PEC 特异峰；亦无 PEC 与 PT_VCAM1 的**跨簇共嵌入**或分级测序对照（作者相关矩阵仅用于 PT 侧）。
- **跨物种搬运警告**: 小鼠图谱（Park 2018，[[park2018_mouse_kidney_scrna_atlas]]）未回收独立 PEC 簇；小鼠「VCAM1+ PT」相关结论不得直接搬运为 PEC 证据。