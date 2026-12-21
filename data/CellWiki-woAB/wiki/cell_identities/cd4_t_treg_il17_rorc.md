---
id: cd4_t_treg_il17_rorc
type: cell_identity
granularity: cell_state
title: RORγ+ (RORC+) Induced Treg — TH17-Sharing Tumour Treg
aliases: [RORC+ iTreg, RORγ+ iTreg, TH17-sharing Treg, FOXP3+ RORC+ Treg, RORγ+ tumour Treg, CD4_C12-RORC, iTreg]
cl_id: CL:0000815
parent: cd4_treg
confused_with: [cd4_treg, cd4_treg_tnfrsf9, cd4_treg_il10_gut_niche, cd4_t_th17_il23r]
core_signature:
  rna:
    pos: [FOXP3, RORC, SATB1, TNFRSF9, TIGIT]
    neg: [CD8A, IL17A]
---

# RORγ+ (RORC+) Induced Treg — TH17-Sharing Tumour Treg

> 结直肠癌肿瘤浸润 Treg 中与 **TH17 共享 TCR 克隆型**、并选择性上调 `RORC`（RORγ）的诱导型 Treg（iTreg）状态；由 **STARTRAC-tran** 将克隆共享关系连向 [[cd4_t_th17_il23r]]，`FOXP3+ RORγ+` 共表达经 IHC 蛋白层验证 [r1]。

## Contexts

### Homo sapiens · Colorectum (CRC, treatment-naive)
- **RNA** (`plate-based full-length scRNA + paired TCRαβ`, 10,805 post-QC T cells / 12 patients; 8 MSS + 4 MSI-H): +FOXP3[r1], +RORC[r1], +SATB1[r1]
- **Protein** (`IHC`): **FOXP3⁺ RORγ⁺ 双阳性**共表达（本状态唯一的蛋白/原位验证）[r1]
- **Clustering**: 肿瘤 Treg 群（`CD4_C12-CTLA4` 伞下）中由 TCR 共享关系解析出的 iTreg 亚群 [r1]
- **STARTRAC-tran**: 与肿瘤 **TH17**（`CD4_C08-IL23R`）共享 TCR 克隆型，提示 TH17 → iTreg 的状态转换方向 [r1]
- **STARTRAC-expa / -dist**: 克隆量级低于肿瘤 Treg 中既往自发扩增的 `TNFRSF9+ TIGIT+` 亚群（tTreg 样）[r1]
- **转录组特征**: iTreg 签名（而非 tTreg 签名）——与 [[cd4_t_th17_il23r]] 共享 `RORC` 轴但保留 `FOXP3` 且 `-IL17A`[r1]

### Homo sapiens · Colorectum (adjacent normal mucosa / blood)
- **RNA** (`full-length scRNA`): 该状态主要见于肿瘤；正常黏膜 Treg（`CD4_C11-IL10` 型）与外周血 Treg（`CD4_C10-FOXP3` 型）与本状态的 TCR 共享仅为**次要**一档 [r1]

## Distinguishing

- **vs [[cd4_t_th17_il23r]]（CD4_C08-IL23R）**: 共享 `RORC`/`IL23R` 轴与 TCR 克隆型，是"同克隆的两个命运"；判据为 `+FOXP3` + `-IL17A`（Treg）vs `-FOXP3` + `+IL17A`（TH17）[r1]。
- **vs [[cd4_treg_tnfrsf9]]（CD4_C12-CTLA4 伞下的 tTreg 样亚群）**: 后者是肿瘤内**克隆扩增最高**的亚群（`+TNFRSF9/+TIGIT`、tTreg 样身份，88% 克隆型为 tumour-private）；本状态以 `+RORC/+SATB1` 与 TCR 共享于 TH17 为判据，属 iTreg 来源，不能把两者合并[r1]。
- **vs [[cd4_treg_il10_gut_niche]]（CD4_C11-IL10）**: 后者为滤泡/正常黏膜驻留 Treg、`+IL10/+IL23R/+IL1R1/+BATF`，与肿瘤 Treg 的 TCR 共享为**次要** → 提示肿瘤 Treg 以 iTreg 为主而非招募黏膜 Treg[r1]；本状态为肿瘤内 TH17 衍生，二者不是同一生态位程序。
- **vs [[cd4_treg]]（泛门控）**: 泛 Treg 以 `+FOXP3/+IL2RA/+CTLA4/+TIGIT/+IKZF2` 定义；本页是在其上叠加 `+RORC/+SATB1` 的**来源/状态**修饰，不是独立谱系[r1]。

## Annotation Pitfalls

- **`RORC` 不是 TH17 专属**：`RORC`（RORγ）在 Treg 中亦被诱导（本页即反例），因此 `+RORC` 单独出现不能判为 TH17；必须与 `FOXP3`/`IL17A` 组合[r1]。
- **iTreg 是"推断的来源"，不是直接谱系追踪**：结论基于 **TCR 克隆型共享 + STARTRAC-tran** 的**相关性**证据，作者明确指出 clonotype-sharing-based transition inference 为**correlative, not direct lineage tracing**；不能写成"直接观测到 TH17 转分化"[r1]。
- **`FOXP3` 单细胞 dropout**：本条唯一稳健的是 **IHC 蛋白层 `FOXP3⁺RORγ⁺` 共表达**；full-length scRNA 上 `FOXP3` 仍可能偏低，正式判读以蛋白证据为准[r1]。
- **"Treg 内 RORγ 高"≠"IL-17 分泌"**：本状态 `IL17A` 阴性，别把 RORγ⁺ 读作"产生 IL-17 的 Treg"[r1]。
- **`SATB1` 的选择性需限定在本文的 Treg 内部比较**：`SATB1` 亦广泛表达于其他 T 细胞状态，不宜作 Treg 亚型独立门控[r1]。
- **本文 TCR 重建率 91.4%**：近 9% 细胞缺 clone 信息，克隆共享分析天然受此上限约束[r1]。

## References

- [r1] Zhang, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- 子状态，父页 [[cd4_treg]]；同页对照 [[cd4_t_th17_il23r]]（同克隆的 TH17 命运）与 [[cd4_treg_tnfrsf9]]（肿瘤内 tTreg 样高扩增亚群）。
- 上游语境：[[crc_t_cell_lineage_tracking_zhang2018]]；克隆分析方法见 [[startrac_lineage_indices]]。