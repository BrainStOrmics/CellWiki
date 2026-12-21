---
id: colon_best4_enterocyte_otop2_otop3_ca7
type: cell_identity
granularity: cell_type
title: BEST4+ OTOP2+ OTOP3+ CA7+ Enterocyte (pH-sensing / bicarbonate-balance absorptive subset)
aliases: [BEST4+ enterocyte, BEST4/OTOP2 enterocyte, BEST4 enterocyte, OTOP2+ OTOP3+ enterocyte, BEST4+ colonocyte, BEST4+ enterocytes (Hickey 2023)]
cl_id: CL:0000584
parent: intestinal_enterocyte
confused_with: [intestinal_enterocyte, colonocyte, intestinal_tuft_cell, intestinal_goblet_cell]
core_signature:
  rna:
    pos: [BEST4, OTOP2, OTOP3, CA7, GUCA2A, GUCA2B]
    neg: [LGR5, MKI67, MUC2, CHGA]
---

# BEST4+ OTOP2+ OTOP3+ CA7+ Enterocyte

> Absorptive-lineage subset of the human colonic epithelium, transcriptionally distinct from all other enterocytes; enriched for **pH sensing and electrolyte / bicarbonate balance** — `OTOP2`/`OTOP3` (proton-selective channels), `CA7` (carbonic-anhydrase, bicarbonate formation), `BEST4` (putative bicarbonate exporter)[r1].

## Contexts

### Homo sapiens · Colon (homeostasis)
- **RNA** (`10x 3' droplet`, EPI fraction): a discrete absorptive cluster separated from the main enterocyte trajectory; +BEST4[r1], +OTOP2[r1], +OTOP3[r1], +CA7[r1]; co-annotated with `GUCA2A`/`GUCA2B`[r1]
- **RNA** (`10x 3' droplet`): sits at the **mature (differentiated) end** of ISC → mature enterocyte ordering, but forms a **side-branch** rather than continuing the enterocyte maturation gradient[r1]
- **Spatial** (`in situ hybridization`, RNAscope-type): cluster presence and colon-surface localization validated in situ[r1]
- **RNA** (`10x 3' droplet`, lineage-tree anchoring): `HNF4A`-enriched absorptive lineage, consistent with all colonic enterocytes[r1]
- **RNA** (`10x 3' droplet`, stem/proliferative exclusion): the cluster is post-mitotic and differentiated — `lo:LGR5`, `lo:MKI67`, i.e. it carries no ISC/progenitor signature[r1]

### Homo sapiens · Colon (Ulcerative colitis)
- **RNA** (`10x 3' droplet`, paired non-inflamed / inflamed): subset retained in both disease states; no lineage-specific expansion reported for this cluster in the paper's compositional tests[r1]
- **RNA** (`10x 3' droplet`): disease-state DE in the epithelium is dominated by a shared antimicrobial/antioxidant/mucin/MHC-II program (see [[uc_non_inflamed_inflamed_transcriptional_equivalence]]) rather than a BEST4-subset-specific program[r1]

### Homo sapiens · Ileum (Crohn's disease)  <!-- cross-tissue transfer caveat, see Notes -->
- **RNA** (`10x 3' droplet`, 11,473 ileal epithelial cells, 2 Crohn's patients): BEST4+ enterocyte recovered at **~1% of ileal epithelium**[r1]
- **Interpretation caveat**: this is the only non-colonic site in the paper and rests on **2 patients**; do not read it as a population frequency[r1]

### Homo sapiens · Small intestine & Colon (fetal, 8–22 PCW)  <!-- fetal ontology, r2 -->
- **RNA** (`10x 3' droplet`, full-thickness fetal gut, 17,622 epithelial cells): BEST4/OTOP2 细胞在**最早的时间点（8 PCW）即已存在**，是全胎儿期稳定检出的吸收谱系亚群[r2]
- **RNA** (`10x 3' droplet`, 隐窝未成期): 在**隐窝–绒毛单元形成之前**即已与其它吸收/分泌簇**转录上可区分**；频率随孕周**基本恒定**，不依赖 crypt–villus 单元数目[r2]
- **RNA** (`10x 3' droplet`, 组成): 成熟吸收与分泌细胞的整体比例在 12 PCW 前低、之后转为成人样；BEST4/OTOP2 亚群本身不构成组成学上的扩张群[r2]
- **Interaction** (`ligand–receptor 推断`): 预测 **VIP → VIPR1** 互作轴，配体来自**抑制性运动神经元**（与结肠 enterochromaffin 的 `TPH1–HTR2B` 轴并列的两条上皮–神经对话）[r2] — 属计算推断，非功能验证
- **Program** (`TF module AUC`): 4 个 BEST4/OTOP2 相关 TF 模块 + NOTCH 模块；随孕周活跃度上升，提示 **NOTCH 驱动的分化偏置**（*推断*）[r2]

### Homo sapiens · Small intestine & Colon (normal, 8 regions)  <!-- r3: adult pan-intestinal confirmation -->
- **RNA** (`10x Multiome`, snRNA-seq; 9 adult donors, no GI disease): `BEST4`/`OTOP2` 定义的 BEST4+ enterocyte 是上皮 16 个 cluster 之一，且在**全部 8 个解剖区域**（十二指肠、近/中段空肠、回肠、升/横/降/乙状结肠）**均可检出** —— 即该群为**泛肠道（pan-intestinal）**吸收亚型，而非结肠专有[r3]
- **RNA** (`10x Multiome`, snRNA-seq): 与主吸收轨迹（stem > TA2 > TA1 > immature enterocyte > enterocyte）**并列独立**，再次作为吸收谱系的**侧枝**被回收，与 r1 的侧枝判读一致[r3]
- **Composition** (`snRNA + CODEX`, 区域间比较): 该群**不**属于 `SB → 结肠` 的方向性变化群（结肠方向变化的主角是 [[intestinal_goblet_cell]]、`CD66+` enterocyte 与 Paneth 的消失）[r3]
- **Spatial** (`CODEX 54-antibody`, 2.7M cells / 64 sections，由 [[hickey2023_stellar_codex_cell_transfer]] 跨供体迁移标签): 上皮区室在蛋白层面被解析为 16 类，BEST4+ 吸收群与 `CD66+`/`CD57+` enterocyte 一起被列为**区别于主 enterocyte 连续谱**的命名上皮类型[r3]
- **Caveat**：CODEX panel 仅 54 个抗体，罕见上皮群（如 BEST4+、`CD57+`）在 CODEX 侧的代表性受 panel 覆盖限制；区域频率的高低以 snRNA 侧为准[r3]

## Distinguishing

- **vs [[intestinal_enterocyte]]**: the main enterocyte cluster is `-BEST4/-OTOP2/-OTOP3`; BEST4+ cells are a separate side-branch rather than a point on the maturation gradient[r1].
- **vs [[intestinal_tuft_cell]]**: tuft cells are chemosensory but `CHGA`-lineage-independent secretory, defined by `POU2F3`/`TRPM5`/`DCLK1`/`IL25`; BEST4+ cells are absorptive (`-TRPM5`, `-DCLK1`) and defined by the `OTOP2/OTOP3/CA7/BEST4` module[r1]. The human atlas resolves tuft (POU2F3-driven) and BEST4+ enterocyte as **distinct epithelial clusters in every region** — the mouse-side `OTOP2/BEST4`-in-tuft overlap does not recur in human[r3].
- **vs [[intestinal_goblet_cell]]**: goblet cells are `MUC2+`/`ITLN1+` secretory; BEST4+ enterocytes are `-MUC2`[r1]. In the human 8-region atlas the two are separate epithelial clusters, and goblet (unlike BEST4+ enterocytes) rises from small bowel to colon[r3].
- **vs immature/progenitor goblet cells**: inflammation depletes goblet progenitors (`ITLN1+` immature goblet); this is a distinct absorptive axis and must not be pooled with the goblet progenitor change[r1].

## References

- [r1] Smillie, C. S., Biton, M., Ordovas-Montanes, J., Sullivan, K. M., Burgin, G., Graham, D. B., Yu, G. X. Y., Herbst, R. H., Rogel, N., Slyper, M., Waldman, J., Sud, M., Andrews, E., Velonias, G., Haber, A. L., Jagadeesh, K., Vickovic, S., Yao, J., Stevens, C., Dionne, D., Nguyen, L. T., Villani, A.-C., Hofree, M., Creasey, E. A., Huang, H., Rozenblatt-Rosen, O., Garber, J. J., Khalili, H., Schoeman, M. A., Ananthakrishnan, A. N., Yajnik, V., Regev, A., & Xavier, R. J. (2019). Intra- and inter-cellular rewiring of the human colon during ulcerative colitis. Cell, 178(3), 714-730. 10.1016/j.cell.2019.06.029 | year: 2019 | if: 45.5 | weight: 42
- [r2] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., Ashley, N., Khamis, D., Fowler, J., Morrissey, E., Cunningham, C., Johnson, P. R. V., Koohy, H., & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43
- [r3] Hickey, J. W., Becker, W. R., Nevins, S. A., Horning, A., Caraccio, C., Vendrame, F., ... & Nolan, G. P. (2023). Organization of the human intestine at single-cell resolution. Nature, 619(7969), 572-584. 10.1038/s41586-023-05915-x | year: 2023 | if: 50.5 | weight: 49

## Notes

- **`cl_id` 说明**：`CL:0000584`（enterocyte）为本体借用，本页为结肠/人特化的**吸收性亚型**；`parent: intestinal_enterocyte`。
- **Caveat（物种/组织）**：`OTOP2`/`OTOP3`/`CA7`/`BEST4` 模块在小鼠中被作者指出亦见于 tuft 细胞（`IL25+` chemosensory），人类本页**不**据此把两者部分合并——人 BEST4+ 细胞为 `-TRPM5/-DCLK1` 吸收性谱系，与 tuft 为**独立的**人类细胞群[r1]。不得跨物种搬运该 module 的细胞身份。
- **Caveat（频率）**：`~1% of ileal epithelium` 来自 **2 例 Crohn 病患者的 11,473 个回肠上皮细胞**，是**检出**而非**流行率**估计；结肠侧频率未被本文单独定量。
- **MST1 信号**：作者报告该群的 **autocrine MST1（巨噬细胞刺激蛋白 1，`MST1`/`MST1R`）**信号轴（配体–受体自分泌对）；属**受体–配体共表达相关性**推断（Ramilowski 网络的 ligand↔receptor+ 相关性），非功能实验。**注意 `MST1` 在此为 autosomal 大写基因（macrophage-stimulating protein），与 `STK4`/MST1 激酶同名不同基因**——勿混淆。
- **功能推断层级**：pH sensing / bicarbonate balance 的判断基于 module 组成（`CA7` 碳酸酐酶、`BEST4` 推测性碳酸氢盐外排、`OTOP` 质子通道），**无**本文内的电势/转运功能实验；属**转录层面的功能注释**。
- **与疾病的关系**：本群不是 UC 扩张群（对比 [[colon_m_like_cell_ccl20_ccl23_ibd_risk_hub]] 的 17 倍扩张）；在报道 GWAS 风险的富集谱系中亦非主角，勿与 M-like 细胞混用。
- **胎儿本体层级（r2 新增）**：本群在**隐窝形成之前**即已存在且转录上可区分（8–22 PCW，最早 8 PCW 检出），频率随孕周**基本恒定** → 其身份**不依赖 crypt–villus 结构**；与 [[fetal_intestinal_stem_progenitor_vtn_onecut2_gata4]] 并列为"隐窝前已定型"的证据之一。见 [[fawknercorbett2021_human_fetal_intestine_atlas]]。
- **Caveat（VIP→VIPR1 与 NOTCH 推断）**：`VIP → VIPR1`（配体来自抑制性运动神经元）为**配体–受体共表达推断**；"NOTCH 驱动分化偏置"来自 TF/通路模块 AUC 随时间的变化，二者均**无功能实验**（r2）。
- **Caveat（胎儿 vs 成人频率）**：r2 的"频率恒定"是全层胎儿肠组织内的**相对比例**，与 r1 的 `~1% of ileal epithelium`（2 例 Crohn 患者）**不可直接相减**；取材方式（全层 vs 活检）、解离偏置与孕周差异均未校正。
- **泛肠道 vs 结肠专有（r3 更新）**：本页原以「人**结肠**上皮的吸收谱系亚型」立论（r1，基于结肠 UC 队列），r3 的 8 区域成人图谱（9 供体、无 GI 病史）把该群在**全部 8 个区域**均回收，且明确以 `BEST4`/`OTOP2` 为其定义标志 → 该群应读作**泛肠道（pan-intestinal）**吸收亚型，`OTOP2`/`BEST4` 在人侧是跨区域稳定的门控，不限于结肠。`id` 中的 `colon_` 前缀为历史命名（见 `aliases`），**不**表示结肠限定。
- **Caveat（r1 的回肠 1% vs r3 的泛肠道检出）**：r1 的 `~1% of ileal epithelium` 出自 2 例 Crohn 病患者，是**检出**而非流行率；r3 只声明 8 区域**均存在**，未给出各区域频率数字。两者不冲突：r3 补的是**空间广度**，不补频率。欲比较频率须统一取材（全层 vs 活检）、解离方案与去污染流程（r3 用 3× 中位 transcript 阈值 + DecontX + DoubletFinder 抑 ambient）[r3]。
- **Caveat（CODEX 侧的可回收性）**：r3 的蛋白层面（CODEX，54 抗体，标签由 [[hickey2023_stellar_codex_cell_transfer]] 跨供体迁移）覆盖不到所有罕见上皮群；`BEST4`/`OTOP2` 未列入 panel 时该群在 CODEX 侧只能靠形态/邻域间接指认，**不得**把 CODEX 侧的低代表数读作该群缺失[r3]。
- **跨模态整合限制**：r3 的 CODEX + snRNA 整合（[[maxfuse_codex_snrna_integration]]，92.1% 匹配率）只作用于**共享特征细胞类型**，BEST4+ enterocyte 属罕见上皮群，不在跨模态整合的主要验证范围内[r3]。