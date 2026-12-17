---
id: ventricular_cardiomyocyte_vcm5_conduction_like
type: cell_identity
granularity: cell_state
title: Ventricular Cardiomyocyte vCM5 — Rare Conduction/Electrophysiology-Like State (~1%; DLC1+ EBF2+ SOX5+ EBF1+ KCNAB1+)
aliases: [vCM5, vCM5 (conduction-like), Ventricular CM cluster 5, conduction-like ventricular cardiomyocyte, EBF2+ vCM]
cl_id: CL:0000746
parent: ventricular_cardiomyocyte
confused_with: [neuronal_cell, ventricular_cardiomyocyte_vcm1_lv_enriched, atrial_cardiomyocyte]
core_signature:
  rna:
    pos: [DLC1, EBF2, SOX5, EBF1, KCNAB1, MYH7, MYL2, TTN, TNNT2]
---

# Ventricular Cardiomyocyte vCM5 — Rare Conduction/Electrophysiology-Like State

> 心室心肌细胞中最罕见的**类传导/电生理状态**（**约占 vCM 的 1%**）：携带神经元邻近的转录程序 `EBF2+ SOX5+ EBF1+`、`DLC1+` 以及钾通道 β 亚基 `KCNAB1+`[r1]。作者据其程序特征提出**传导系统的候选细胞来源**（putative conduction-system contribution），但**未做原位心脏传导系定位验证**[r1]。心房侧存在对应状态 [[atrial_cardiomyocyte]] 的 aCM5，且 PR 间期 GWAS 富集定位于 **vCM3 + aCM5**[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — ventricular wall, rare)
- **RNA** (`snRNA`, 10x 3'): +DLC1[r1], +EBF2[r1], +SOX5[r1], +EBF1[r1], +KCNAB1[r1]
- **RNA** (`snRNA`, retained CM identity): +MYH7[r1], +MYL2[r1], +TTN[r1], +TNNT2[r1] —— 确认其仍为心肌细胞而非传导系统/神经簇
- **Frequency** (`snRNA`): 约占 vCM 的 **1%**[r1] —— 极低丰度，故单核级 marker 的统计效力有限
- **Programme note** (`snRNA`): `SOX5`/`EBF1`/`EBF2` 为神经元邻近转录程序，`KCNAB1`（Kvβ1）编码电压门控钾通道调节亚基，作者据此提示其具**电生理特长**（putative conduction/electrophysiology role）[r1]
- **Genetic association** (`MAGMA`, FDR < 10%): **PR 间期** 富集定位于 **vCM3 + aCM5**（`SCN5A`, `CAV1`, `ARHGAP24`, `MEIS1`, `TBX5`, `TTN`）[r1] —— 注意该 GWAS 富集**只覆盖 aCM5 而非 vCM5**，心房与心室侧的类传导状态在此不对等
- **Recovery** (`snRNA` only): 液滴 scRNA-seq 不含 CM（见 [[cd45_enrichment_cardiac_scrnaseq_workflow]]）[r1]
- **Sampling caveat** (作者自陈): 完整传导系统（窦房结/房室结/希氏束–束支–浦肯野纤维网）**采样不充分**，故本状态与真实传导系统细胞的关系无法在本文数据中确证[r1]

## Distinguishing

- **vs [[neuronal_cell]] / 传导系统簇（NC1–NC6）**: NC 簇共 3,961 cells，泛标记 `NRXN1+ NRXN3+ KCNMB4+`；其中 NC1（75–80%）`+LGI4`、NC2/NC4 `+PRKG1`、NC5 `+LGR5 +PPP2R2B`、NC6 `+MBP +PRX +MPZ`（Schwann-like）[r1]。**vCM5 不属于 NC 簇**：它保留心肌身份（`+TTN +MYH7 +MYL2`），而 NC 簇不表达肌节程序。
- **vs [[ventricular_cardiomyocyte_vcm1_lv_enriched]]**: vCM1 携带完整 `IRX3/5/6 + HEY2 + MASP1 + PRDM16 + PCDH7 + SMYD2` 心室 patterning 程序与 LV 优势；vCM5 的鉴别靠 `EBF2/SOX5/EBF1/KCNAB1`[r1]。
- **vs [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]**: vCM3 为 `CNN1/MYH9/ANKRD1/FHL1` 的 SMC-like/应激态，且是 GWAS PR 间期富集的**心室侧**承担者[r1]。
- **vs [[ventricular_cardiomyocyte_vcm4_mitochondrial_high_workload]]**: vCM4 为 OXPHOS/`CRYAB^hi PLN^hi` 代谢极[r1]。
- **vs [[atrial_cardiomyocyte]]（aCM5）**: aCM5 为心房侧镜像状态，但目前**只有 aCM5 进入 PR 间期 GWAS 富集**；两侧不得互相替代引用。

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **「类传导」是程序层面的相似，不是解剖定位**：本图谱未对 vCM5 做传导系统解剖区（如浦肯野纤维/束支）的原位验证，且作者自陈传导系统采样不足[r1]；因此「传导系统贡献」应写作**假设**。
- **~1% 的极低丰度 → 统计脆弱**：簇内细胞数少时，差异表达与 GWAS 富集均易受个别供体驱动；跨供体可重复性未见单独报告。
- `SOX5`/`EBF1`/`EBF2` 属神经发育 TF，在此作为**共表达程序**出现，不能据其推断神经谱系来源。
- 状态级粒度（`granularity: cell_state`），`parent: ventricular_cardiomyocyte`；与 vCM1–vCM4 共享泛心室门控（见 [[ventricular_cardiomyocyte]]）。
- 相关 GWAS 结果另见 [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]（vCM3 侧）与 [[atrial_cardiomyocyte]]（aCM5 侧）。