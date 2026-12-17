---
id: ventricular_cardiomyocyte_vcm4_mitochondrial_high_workload
type: cell_identity
granularity: cell_state
title: Ventricular Cardiomyocyte vCM4 — Mitochondrial / High-Workload State (NDUFB11+ NDUFA4+ COX7C+ COX5B+ CRYABhi PLNhi)
aliases: [vCM4, vCM4 (mitochondrial), Ventricular CM cluster 4, high-workload metabolic ventricular cardiomyocyte, CRYABhi vCM]
cl_id: CL:0000746
parent: ventricular_cardiomyocyte
confused_with: [ventricular_cardiomyocyte_vcm1_lv_enriched, atrial_cardiomyocyte_acm4_nppa_metabolic]
core_signature:
  rna:
    pos: [NDUFB11, NDUFA4, COX7C, COX5B, CRYAB, PLN, MYH7, MYL2, TTN, MYBPC3, TNNT2]
---

# Ventricular Cardiomyocyte vCM4 — Mitochondrial / High-Workload State

> 心室心肌细胞的**高氧化磷酸化负荷状态**：富集电子传递链复合体 I/IV 亚基 `NDUFB11+ NDUFA4+ COX7C+ COX5B+`，并伴**小热休克蛋白 `CRYAB^hi`** 与钙处理 `PLN^hi`[r1]。作者将其读作「高工作负荷」的代谢极，与心房 [[atrial_cardiomyocyte_acm4_nppa_metabolic]] 的代谢态相对应[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — ventricular wall)
- **RNA** (`snRNA`, 10x 3'), oxidative phosphorylation: +NDUFB11[r1], +NDUFA4[r1], +COX7C[r1], +COX5B[r1]
- **RNA** (`snRNA`), chaperone / calcium handling: hi:CRYAB[r1], hi:PLN[r1]
- **RNA** (`snRNA`, inherited pan-ventricular/pan-CM program): +MYH7[r1], +MYL2[r1], +TTN[r1], +MYBPC3[r1], +TNNT2[r1]
- **Metabolic pole** (`snRNA`): 线粒体氧化磷酸化基因整体偏高的代谢极，与 vCM1–vCM3 的偏发育/应激/收缩程序区分[r1]；并行于心房侧 aCM4（`NPPA^hi` 代谢态）[r1]
- **Recovery** (`snRNA` only): 液滴 scRNA-seq 不含 CM；**且在核文库中线粒体转录本本身的检出率低于全细胞测序**（核内 RNA 富集特性，见 [[snrna_seq]]）→ 本状态的「线粒体高」是**核编码 OXPHOS 基因**的富集，不是 mtDNA 转录本计数[r1]
- **Spatial** (`Visium`): 心肌层斑点定位，未做亚状态特异空间验证[r1]

## Distinguishing

- **vs [[ventricular_cardiomyocyte_vcm1_lv_enriched]]**: vCM1 为 LV 优势（63.9% LV）且以完整 `IRX3/5/6 + HEY2 + MASP1 + PRDM16 + PCDH7 + SMYD2` 心室 patterning 程序为主[r1]，无 OXPHOS/CRYAB 程序。
- **vs [[ventricular_cardiomyocyte_vcm2_rv_prelid2_myh6]]**: vCM2 为 RV 优势（39.9% RV vs 9.1% LV）+ `PRELID2^hi MYH6^hi CDH13+`[r1]。
- **vs [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]**: vCM3 为 `CNN1 MYH9 NEXN ANKRD1 FHL1 XIRP1/2` 的 SMC-like/应激态[r1]；**注意两类应激程序不同** —— vCM3 是机械/细胞骨架应激，vCM4 是蛋白稳态（`CRYAB`）与代谢负荷。
- **vs [[atrial_cardiomyocyte_acm4_nppa_metabolic]]**: 心房侧的代谢对应态以 `NPPA^hi` 为标志且携带心房程序 `ALDH1A2+ ROR2+ SYNPR+`[r1]；本页为心室程序。
- **vs 心肌线粒体 DNA 相关伪影**: 线粒体高读数在 snRNA 中通常被当作核质污染信号（见 [[snrna_seq]] QC 阈值）；**本状态的 OXPHOS 上升为核基因而非 MT- 转录本**，不应与线粒体污染混为一谈。

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **`CRYAB^hi` 的双重解读**：`CRYAB`（αB-crystallin）既是心脏高表达的结构/伴侣蛋白，也可作为缺血/应激诱导的 marker；本图谱未做区分，故 `CRYAB^hi` 只能作为**状态共变量**而非独立应激判据。
- **高负荷 → 状态，而非类型**：`granularity: cell_state`；与 vCM1/vCM2/vCM3/vCM5 共享泛心室门控（`MYH7 MYL2 IRX3/5/6 HEY2`），靠 OXPHOS 程序相对量区分（见 [[ventricular_cardiomyocyte]]）。
- **OXPHOS 程序与总 UMI/测序深度共变的风险**：线粒体/核糖体类高表达基因在深度更高的核中系统性偏高；若未按同深度重采样，可能把深度差异误读为代谢状态。本图谱未报告该对照。
- 作者未对本状态做 smFISH 验证（已验证靶点为 `PRELID2`、`CNN1`、`FHL1`、`LINC001133` 等）[r1]。