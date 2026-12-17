---
id: ilcp_lti_like_progenitor_intestine
type: cell_identity
granularity: cell_type
title: Intestinal ILCP (Lin− IL7R+ KIT+ RORC+ CCR6+ NRP1+ NCR2− CXCR5+ CCR7+) — Proposed First LTi-Like Population and ILC3 Progenitor
aliases: [Intestinal ILCP, ilcp, ILC progenitor, LTi-like progenitor, Lin- ILCP, Fetal intestinal ILCP]
cl_id: CL:0001069
parent: immune_cell
confused_with: [ilc3_il7r_lti_like, fetal_nk_ilc_precursor, ncr_ilc3_l23_il22_intestine]
core_signature:
  rna:
    pos: [IL7R, KIT, RORC, CCR6, NRP1, CXCR5, CCR7, SCN1B, HPN]
    neg: [NCR2, CD3E, TRAC, CD34, SPINK2]
---

# Intestinal ILCP (ILC Progenitor, LTi-Like)

> 人胎肠道的**先天淋巴样细胞前体（ILCP）**：`Lin− IL7R+ KIT+ RORC+ CCR6+ NRP1+`，其中 **`NCR2` 阴性**为关键门控；作者据其共表达 `CXCR5/CCR7/SCN1B/HPN` 与**胎儿肝 ILCP 的匹配**，提出它是人类肠道中**第一个 LTi 样群体**，也是 **ILC3 的前体**[r1]。

## Contexts

### Homo sapiens · Intestine (fetal, embryonic gut + mLN)
- **RNA** (`10x Chromium scRNA-seq` + 配对 V(D)J): +IL7R[r1], +KIT[r1], +RORC[r1], +CCR6[r1], +NRP1[r1], +CXCR5[r1], +CCR7[r1], +SCN1B[r1], +HPN[r1]
- **`Lin−` 门控**: 泛谱系阴性（不含成熟 T/B/NK/髓系门控）；**无 productive αβ TCR**（V(D)J 配对支持）[r1]
- **`-NCR2`**: 与 **`NCR+` ILC3** 相对的判别极性——ILCP 阶段**尚未**获得 `NCR1/2`[r1]
- **解剖分布**: 检出**胎儿肠（embryonic gut）** 与 **胎儿肠系膜淋巴结（mLN）**；mLN 约 **12 PCW 出现、15 PCW 可解剖分离**，构成原位观察人淋巴器官发生的窗口[r1]
- **跨器官对照**: 本文的肠道 ILCP 被**匹配（matched）到胎儿肝 ILCP** 转录本——肝是髓外造血与 ILC 前体的已知驻地，该匹配是身份判定的重要旁证[r1]

### Homo sapiens · Intestine (Crohn's disease, paediatric)
- **RNA** (`10x Chromium scRNA-seq`, 儿科 Crohn's ileum 整合): 本文的**胎儿 ILCP** 与成人/儿科 ILC 区室一同进入 GWAS 富集分析；**胎儿 ILCP 处于 Crohn's disease 遗传富集清单内（FDR < 10%）**[r1]

### Homo sapiens · Intestine (adult, 29–69 y)
- **Caveat（成人对应未定）**: 本文的 ILCP 定义来自**胎儿**样本；成人肠道中是否存在同一 `NCR2− CXCR5+ CCR7+` ILCP 未见直接对应陈述，**不得**把胎儿 ILCP 直接等同成人 ILC3[r1]

## Distinguishing

- **vs [[ilc3_il7r_lti_like]]（LTi-like）**: 二者共表达 `IL7R/KIT/RORC/CCR7/CCR6` 类 LTi 程序。本文的 LTi-like 群体另以 `TNF/LTA/LTB/ITGB7` 阳性和**无 productive αβ TCR**定义，并被分为 3 个簇；**ILCP 是提出位于其上游的候选前体**。判别须依 `NCR2`（ILCP 为阴）与 `CXCR5/SCN1B/HPN` 高表达，而 LTi-like 缺乏 `CXCR5` 组合[r1]。
- **vs [[ncr_ilc3_l23_il22_intestine]]（NCR+ ILC3）**: NCR+ ILC3 = `NCR1/2+`、`TNFRSF11A(RANK)+`、`TNFSF11(RANKL)+`；**ILCP 的 `NCR2` 是阴性**，且缺乏 RANK/RANKL 程序[r1]。本文的 **NCR+ ILC3 是成人 `IL22+` 与胎儿未成熟型**两条陈述并存[r1]。
- **vs NCR− ILC3（`IL17A+ ITGAE+ CCR9+ NKG7/PRF1/GZMA`）**: NCR− ILC3 已带 `IL17A` 与细胞毒程序；ILCP 未获该功能轴[r1]。
- **vs [[fetal_nk_ilc_precursor]]**: 该页为 NK/ILC 共享起源前体（`KIT+ KLRB1+ IL7R+ RORC+ NCAM1+ CD7+`）；本页的 ILCP 定义含 **`CXCR5/CCR7/NRP1`** 的 LTi 轴，二者前体层次与判别基因不同，**不得合并**[r1]。

## Annotation Pitfalls

- **`NCR2−` 不是「非 ILC3」**: ILCP 是 ILC3 的**候选前体**，其 `NCR2` 阴性反映**发育阶段**（NCR 尚未获得），不是谱系排除条件。把 `NCR2−` 读成「非 ILC3」会系统性误判[r1]。
- **`Lin−` 必须逐谱系核对**: `Lin−` 是本文的阴性门控前提；若用 `PTPRC(CD45)` 等泛免疫基因做门控，则与 `Lin−` 语义混淆。本页的 `Lin−` 定义须与 V(D)J 无 productive αβ TCR 一并读取[r1]。
- **前体身份是假说级（作者自陈）**: 作者明确说明 **LTi-like 亚群很可能是阶段特异（stage-specific）的，需要互补研究**确认；`ILCP → LTi-like → ILC3` 的线性关系在本文中是**转录相似性 + 时序分布**的推断，无克隆追踪或体外分化实验[r1]。
- **GWAS 富集≠因果**: ILCP 的 Crohn's 富集（FDR < 10%）是与 ILC3/基质一同做的**细胞类型富集**结果；FDR 阈较宽松（10%），且 ILCP 富集与**成人 ILC3、胎儿 NCR+ ILC3、CD 相关基质**同时入榜——不能单把 ILCP 读成唯一因果细胞[r1]。
- **胎儿 vs 成人不可直接搬运**: 本页 `core_signature` 全部基于胎儿数据；成人样本中 `CXCR5/CCR7` 高表达的 `IL7R+KIT+` 细胞是否为同一实体未见验证[r1]。

## References

- [r1] Elmentaite, R., Kumasaka, N., Roberts, N., Fleming, A., Zeitouni, R., Marini, L., ... & Teichmann, S. A. (2021). Cells of the human intestinal tract mapped across space and time. Nature, 597(7875), 250-256. 10.1038/s41586-021-03852-1 | year: 2021 | if: 50.5 | weight: 48

## Notes

- **主图谱页**: [[elmentaite2021_human_intestine_space_time_atlas]]。
- **`cl_id` 说明**: `CL:0001069` 为 **ILC/先天淋巴样前体借用**（与 [[fetal_nk_ilc_precursor]]、[[ilc3_il7r_lti_like]] 共用）；本文未给 ILCP 专用 CO 编号。
- **`parent` 说明**: 按 manifest 挂 `immune_cell`；若后续建立 `ilc_precursor` 谱系页，应改挂该页以表达 ILC3 前体的层次。
- **空间生态位**: 与 [[mlto_cxcl13_mesenchymal_lymphoid_organizer]]（`CXCL13+` mLTo）、[[lec2_madcam1_elto_lymphatic]]（`MADCAM1+` eLTo）共同构成胎儿淋巴器官发生生态位，详见 [[human_lymphoid_organogenesis_mlto_lec2_lti_niche]]。
- **待补**: 成人肠道 ILCP 的对应簇；体外分化（ILCP → NCR+ ILC3）功能验证；`NCR2` 阴性向阳性的获得时序。