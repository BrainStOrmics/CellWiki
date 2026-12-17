---
id: adipocyte_t2d_associated_agmo_had7
type: cell_identity
granularity: cell_state
title: Human White Adipocyte hAd7 — Rare T2D-Associated Adipocyte
aliases: [hAd7, human adipocyte 7, AGMO+ adipocyte, TMEM195+ adipocyte, T2D-associated adipocyte]
cl_id: CL:0000448
parent: null
confused_with: [adipocyte_white_subcutaneous_basal_had1, adipocyte_desaturating_elovl5_had4]
core_signature:
  rna:
    pos: [AGMO]
---

# Human White Adipocyte hAd7 — Rare T2D-Associated Adipocyte

> 人类白色脂肪细胞中最稀有的亚群（约 **1%**），以 `AGMO`（别名 `TMEM195`，烷基甘油单加氧酶）为定义基因，是本文**与 BMI 校正后 2 型糖尿病（T2D）关联最强**的人 WAT 细胞类型。仅能被单核 RNA-seq 回收 [r1]。

## Contexts

### Homo sapiens · Adipose tissue (normal, SAT-predominant)
- **RNA** (`sNuc-seq`, 10x 3′ v3.1): +AGMO[r1], +TMEM195（即 AGMO 别名，同一基因两个符号）[r1]
- **Depot**: **SAT 主导**（SAT-predominant）；占全部脂肪细胞核约 1%，是所有 hAd 亚群中丰度最低者[r1]
- **Protein** (`IF`): **免疫荧光验证**（人 WAT 切片 `AGMO+` 细胞），确认其存在与定位[r1]
- **Spatial**: 无空间转录组数据；IF 定位为成熟脂肪细胞形态（大单房脂滴）[r1]

### Homo sapiens · Adipose tissue (obesity / T2D)
- **Genetic** (`CELLECT`, scATLAS × GWAS): **人 WAT 所有细胞类型中 BMI 校正 T2D 关联最强**的细胞类型即 hAd7[r1]
- **RNA** (`sNuc-seq`, 供体分层): 丰度与 **HOMA-IR 呈负相关**（hAd7 越多，胰岛素抵抗越轻），且**随 BMI 呈负向趋势**[r1]
- **Clinical implication**: 作者提出 hAd7 可作为**糖尿病靶点发现的候选细胞群**（其定义基因 `AGMO` 亦为可成药性待评估的酶）[r1]

## Distinguishing

- **vs [[adipocyte_white_subcutaneous_basal_had1]]（SAT basal）**: 两者同为 SAT 主导，但 hAd1 是 ~40% 的 SAT 基底群体且无特异 marker；hAd7 以**单一基因 `AGMO`** 高特异定义、丰度仅 ~1%。hAd1 的关联表型是 LDL（near-significant），与 hAd7 的 T2D 轴不同[r1]。
- **vs [[adipocyte_desaturating_elovl5_had4]]**: hAd4 亦为 SAT、亦随 BMI 负向趋势，但 hAd4 的读法是**脂肪酸去饱和**（`ELOVL5/FADS3/GRIA4/PGAP1`）且与 LDL 相关；两者判别靠 marker 面板，不靠 BMI 趋势（两者趋势同向、无法区分）[r1]。
- **`AGMO` 的基因符号陷阱**: `AGMO` 与 `TMEM195` 指**同一个基因**（旧符号 TMEM195）；不同数据库/图表可能只用一个符号，检索时必须双符号并查[r1]。

## Annotation Pitfalls

- **极小群体 → 功效受限**：hAd7 仅 ~1%，单供体层面计数很少；其「与 HOMA-IR 负相关」属于**群体水平趋势**，不可外推为单细胞层面的功能判定[r1]。
- **CELLECT 信号 ≠ 因果**：CELLECT 读法是「T2D 遗传度富集到该簇的**特异表达基因集**」，不是「hAd7 导致 T2D」；`AGMO` 本身的机制（烷基甘油醚脂质代谢）在本文中未被功能验证[r1]。
- **sNuc-seq 独有**：成熟脂肪细胞在 SVF scRNA-seq 中完全丢失，hAd7 只能在 single-nucleus 数据中回收（见 [[snvana_human_mouse_wat_10x_3p_dropseq_dual_modality]]）[r1]。
- **`AGMO+` 不可无条件指认 T2D**：本文队列为**横断面**（10 位配对供体 + 3 位 SAT-only），无 T2D 临床分层的前瞻验证[r1]。

## References

- [r1] Emont, M. P., Jacobs, C., Essene, A. L., Pant, D., Tenen, D., Colleluori, G., ... & Rosen, E. D. (2022). A single-cell atlas of human and mouse white adipose tissue. Nature, 603(7903), 926-933. | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **与 WHR 共享轴的区分**：所有 adipocyte 亚群（含 hAd7）都通过共享 `PPARG` 与 BMI 校正 WHR 相关；hAd7 的**独有**信号是 **T2D**，不要把 T2D 关联等同于 WHR 关联（见 [[white_adipocyte_subpopulation_pparg_whr_axis]]）[r1]。
- **T1D 的对照**：本文中 T1D 遗传度富集于 B 细胞、T 细胞与 NK 细胞，**不在**任何脂肪细胞群——可用于排除「hAd7 是泛自身免疫信号」的误读[r1]。