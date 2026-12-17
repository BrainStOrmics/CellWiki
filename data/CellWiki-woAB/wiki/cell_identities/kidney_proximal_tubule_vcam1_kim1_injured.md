---
id: kidney_proximal_tubule_vcam1_kim1_injured
type: cell_identity
granularity: cell_state
title: PT_VCAM1 — VCAM1+ HAVCR1(KIM-1)+ Injured/Failed-Repair Proximal Tubule State (HNF4A-low, NF-κB/RELA-active)
aliases:
- PT_VCAM1
- VCAM1+ PT
- PT_VCAM1 injured PT
- VCAM1+ HAVCR1+ proximal tubule
- Injured proximal tubule cell
- Failed-repair proximal tubule cell (FR-PTC
- mouse counterpart)
- 失败修复近端小管细胞
cl_id: CL:0000236
parent: kidney_proximal_tubule_s1_s2_s3
confused_with:
- kidney_proximal_tubule_s1_s2_s3
- kidney_parietal_epithelial_cell_bowman_vcam1
- kidney_tal1_cortical_hnf1b
- kidney_loop_of_henle_slc12a1
core_signature:
  rna:
    pos:
    - VCAM1
    - HAVCR1
    - VIM
    - TPM1
    - PROM1
    - CD24
    lo:
    - HNF4A
    - SLC5A12
    - SLC4A4
    neg:
    - SLC12A1
    - UMOD
    - AQP2
  chromatin:
    motifs:
    - RELA
    - REL
    open:
    - VCAM1_upstream_RELA_enhancer
---

# PT_VCAM1 — VCAM1+ HAVCR1(KIM-1)+ Injured/Failed-Repair Proximal Tubule State

> 成人近端小管（PT）内部的**损伤/去分化状态**：`VCAM1+` `HAVCR1`(KIM-1)+，同时段丢失成熟 PT 转运程序（`SLC5A12`/`SLC4A4` low）与 `HNF4A` 活性，并在染色质层转为 `RELA`/`REL`（NF-κB）motif 高活性[r1]。**约 2% 全部核、约 6% 的 PT 上皮**（口腔黏膜-like LTL⁺ PT 中 IF 计数 4.19 ± 1.58%）[r1]。作者明确将其读作**与 PT 处于连续谱上的病变状态**，**而非**一个固定的肾小管内祖细胞池[r1]。

## Contexts

### Homo sapiens · Kidney (healthy adult cortex / injured-state baseline)
- **RNA** (`snRNA`, 10x 5′ v2 + 自定义 pre-mRNA GTF, GRCh38; 5 健康供体 50–62 岁, 19,985 核): +VCAM1[r1], +HAVCR1(KIM-1)[r1], +TPM1[r1], +VIM[r1], +PROM1(CD133)[r1], +CD24[r1]; lo:HNF4A[r1], lo:SLC5A12[r1], lo:SLC4A4[r1]
- **Abundance** (`snRNA` 比例): 约 **2% 全部核**、约 **6% 的 PT 上皮**；该比例在**健康**供体中亦已存在（即非疾病特异簇）[r1]
- **Protein / 原位** (`IF`, LTL⁺ 近端小管): VCAM1⁺ 占 LTL⁺ PT 细胞 **4.19 ± 1.58%**；`CD24` 与 `CD133(PROM1)` 蛋白共染支持「损伤/去分化」表面表型[r1]
- **Chromatin** (`snATAC`, 10x v1; 27,034 核, 214,890 peaks; chromVAR JASPAR2018): motif:RELA[r1], motif:REL[r1] —— NF-κB 家族 motif 活性↑；同时 `HNF4A` motif/gene activity↓
- **Regulatory link** (`Cicero CCAN` + `ChIP-qPCR`, 培养 RPTEC): 一处位于 **VCAM1 基因体上游 ~60 kb** 的开放区由 RELA 结合（ChIP-qPCR 验证），并与 `VCAM1` 启动子构成 CCAN 共可及联系[r1] → 见 [[rela_nfkb_vcam1_enhancer_ccan_pt_vcam1]]
- **Pathway** (`GSEA`, 本状态的 DEG): NF-κB、MAPK、Wnt、branching morphogenesis 程序富集[r1]
- **Trajectory** (`Monocle3` + `Cicero` 伪时序): 本状态嵌在 **PT 连续谱**上（非独立分支）——与作者「不主张存在固定肾小管内祖细胞」的表述一致[r1]

### Homo sapiens · Kidney (diabetic nephropathy / advanced)
- **Delta — 扩增** (`GSE142025` 去卷积): 在**晚期人糖尿病肾病**中较对照与早期 DN **显著升高**[r1] → 见 [[pt_vcam1_disease_correspondence_failed_repair]]

### Homo sapiens · Kidney (pan-cancer non-tumor)
- **Delta — 基线量** (`TCGA` 非肿瘤肾组织): 约 **2.6%**[r1]

### Mus musculus · Kidney (ischemia-reperfusion injury / aging)
- **Delta — 扩张** (`BisqueRNA` 去卷积, GSE98622): 小鼠 **IRI 后 24 h – 7 d** 本状态扩增[r1]
- **Delta — 年龄** (no-surgery 对照): 随年龄上升（同时伴白细胞增多）[r1]
- **Cross-species label transfer** (`Seurat` 标签转移 → 小鼠 IRI snRNA, GSE139107): 本状态映射到小鼠 **failed-repair PT cell (FR-PTC)**[r1] → 见 [[pt_vcam1_disease_correspondence_failed_repair]]

## Distinguishing

- **vs [[kidney_proximal_tubule_s1_s2_s3]]**: PCT/PST 是**节段（S1/S2 vs S3）**分辨，本状态是**损伤/去分化**轴；两者正交——本状态 `HNF4A/SLC5A12/SLC4A4` low，节段态保留成熟转运程序。`LRP2` 为 PT 泛标记，**不能**用于把本状态与 PCT/PST 分开[r1]。
- **vs [[kidney_parietal_epithelial_cell_bowman_vcam1]]**: **VCAM1⁺ 不是本状态专属**——包曼囊壁层上皮（PEC）亦为 VCAM1⁺（IHC）[r1]。判 PEC 需空间定位（囊壁）与 `HAVCR1`/`LRP2` 阴性，不得仅凭 `VCAM1+` 定本状态。
- **vs [[kidney_dct_slc12a3_wnk]] / [[kidney_loop_of_henle_slc12a1]]**: 作者报告皮质内 `VCAM1⁺` 细胞**不出现于 UMOD⁺ TAL**；仅少量 `VCAM1⁺ AQP1⁺` 远端小管细胞，被判为**次要**群体[r1]。故 `-UMOD`、`-SLC12A1`、`-AQP2` 可作排除项，但「远端小管/皮质 TAL 无 VCAM1」是**皮质取材**结论。
- **「祖细胞」措辞陷阱**: 本状态具有 `CD24+ CD133(PROM1)+` 表面表型与低 `HNF4A`，易被读作「肾小管内祖细胞」；作者**明确不支持**固定的肾小管内祖细胞群体[r1]。引用时须写「损伤/失败修复状态（损伤连续谱上）」。

## References

- [r1] Muto, Y., Wilson, P. C., Wu, H., Waikar, S. S., & Humphreys, B. D. (2021). Single cell transcriptional and chromatin accessibility profiling redefine cellular heterogeneity in the adult human kidney. Nature Communications, 12(1), 2190. 10.1038/s41467-021-22368-w | year: 2021 | if: 14.7 | weight: 12.2

## Notes

- **粒度选择**：`granularity: cell_state` + `parent: kidney_proximal_tubule_s1_s2_s3` —— 本状态是同一 PT 上皮内的损伤态，不是独立细胞类型；原论文簇标签 `PT_VCAM1` 已收入 `aliases`。
- **`cl_id` 借用说明**：`CL:0000236`（proximal tubule epithelial cell）仅作**本体层级借用**以挂接 PT 谱系，**不表示**存在「VCAM1⁺ injured PT」的独立 CL 术语。
- **`core_signature` 忠实度**：全部条目均在正文有 [r1] 引用支撑；`neg` 项来自作者对皮质内 `UMOD⁺`/`AQP1⁺`/TAL 侧 VCAM1 的描述（皮质取材）与节段 marker 互斥。
- **定量口径三轴**（易混）：① 2% 全部核 / ~6% PT 上皮 = snRNA 分群比例；② 4.19 ± 1.58% LTL⁺ PT = 免疫荧光；③ 2.6% = TCGA 非肿瘤 bulk 去卷积。三者分母不同，**不得互相换算或混引**。
- **技术 caveat**：① 供体 n=5、**皮质仅取**（无髓质）；② `RELA` ChIP-qPCR 在**培养 RPTEC** 中完成，而培养本身会诱导 `VCAM1`/去分化——验证层为体外而非在位；③ IRI/年龄/DN 的群体变化均为**去卷积**（BisqueRNA）或标签转移，非单细胞层面的原位验证[r1]。
- **跨物种映射**：人 PT_VCAM1 → 小鼠 FR-PTC 的对应来自 Seurat **标签转移（97% 置信阈值）**，属计算映射，未见谱系追踪或功能验证；因此「同一状态」的措辞须标注为计算对应[r1]。
- **相关页**：[[muto2021_adult_human_kidney_snrna_snatac]]（图谱 context）· [[paired_snrna_snatac_label_transfer_harmony_kidney]]（工作流）· [[rela_nfkb_vcam1_enhancer_ccan_pt_vcam1]]（增强子）· [[hnf4a_pt_lineage_master_regulator_chip_validated]]（HNF4A 缺失）· [[pt_vcam1_disease_correspondence_failed_repair]]（疾病轴）