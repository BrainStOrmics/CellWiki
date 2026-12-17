---
id: colon_m_like_cell_ccl20_ccl23_ibd_risk_hub
type: cell_identity
granularity: cell_type
title: Colonic Microfold (M)-like Cell — Inflammation-Expanded (17-fold), CCL20+ CCL23+, Highest IBD GWAS Risk-Gene Enrichment
aliases: [M-like cell, Microfold-like cell, Colonic M-like cell, CCL20+ CCL23+ M-like cell, ML cell]
cl_id: CL:0000682
parent: intestinal_microfold_cell
confused_with: [intestinal_enterocyte, intestinal_goblet_cell, colon_dc2_inflammatory_osm_antitnf_resistance, intestinal_microfold_cell]
core_signature:
  rna:
    pos: [CCL20, CCL23, SPIB, CCL25]
    neg: [MUC2, CHGA, LGR5, MKI67]
---

# Colonic Microfold (M)-like Cell

> Rare colonic epithelial subset that is **the single most inflammation-expanded epithelial population in ulcerative colitis (17-fold)**, carries the **highest enrichment of IBD GWAS risk genes** among all 51 subsets, and sits as a **central hub of the cell–cell interaction network**[r1].

## Contexts

### Homo sapiens · Colon (homeostasis)
- **RNA** (`10x 3' droplet`, EPI fraction): **rare** in healthy/non-inflamed tissue; +CCL20[r1], +CCL23[r1], +SPIB[r1], +CCL25[r1]
- **RNA**: annotated as **M-like** rather than bona fide FAE M cell — the human colonic "M-like" cluster carries `SPIB` and the M-cell chemokine program but the paper labels it "M-like" because canonical murine M-cell markers (`GP2`/`TNFAIP2`) are not the defining feature here[r1]
- **Genetics** (`IBD GWAS risk-gene enrichment`): **highest enrichment** of the 57 GWAS-implicated risk genes across all cell subsets; among the top hits are `NR5A2`, `CCL20` and `JAK2`[r1]
- **Genetics** (`10 single-cell gene meta-modules`): hosts the **largest GWAS risk-gene meta-module**, enriched for **endocytosis** and **Th17 differentiation** (q < 1e-3)[r1]
- **Genetics** (`JAK2 meta-module`): module contains `CCL20`, `PTGER4`, `SH2B3`, `AHR`[r1]

### Homo sapiens · Colon (Ulcerative colitis)
- **Composition** (`compositional + univariate proportion tests`): **expands ~17-fold** in inflamed UC tissue versus healthy/non-inflamed; expansion validated **in situ**[r1]
- **Network** (`Ramilowski receptor–ligand rewiring`): one of the reported **central hubs** of the inflamed-tissue interactome, alongside [[colon_fibroblast_iaf_il11_il13ra2_osmr]] and inflammatory monocytes[r1]
- **Correlation** (`ligand↔receptor+ subset abundance`): `CCL20` ligand level **correlates with Treg frequency** across samples[r1]

## Distinguishing

- **vs [[intestinal_enterocyte]]**: main enterocyte clusters are `-CCL20`/`-CCL23` and dominate epithelial composition; M-like cells are rare in health and only detectable as a distinct cluster because of the extreme expansion in disease[r1].
- **vs [[intestinal_goblet_cell]]**: goblet lineage is `MUC2+`/`ITLN1+`; M-like cells are `-MUC2`. Note goblet **progenitors** contract with inflammation while M-like cells expand — opposite directions, do not pool[r1].
- **vs [[intestinal_microfold_cell]]** (mouse, FAE): the murine reference cell is `Tnfaip2(M-sec)+`/`Gp2+`, RANKL-induced, FAE-restricted and ~0.38% of FAE. The human colonic M-like cluster is defined by `SPIB`/`CCL20`/`CCL23` and the IBD risk-gene module, not by `GP2`/`TNFAIP2` gating — **the same `CL:0000682` anchor is borrowed, not a claim of marker equivalence**.
- **vs [[colon_dc2_inflammatory_osm_antitnf_resistance]]**: myeloid cells are `PTPRC+`/`CD45+`; M-like cells are epithelial (`EPCAM+`, `-PTPRC`). Both are interactome hubs but on opposite sides of the epithelial/lamina-propria split[r1].

## References

- [r1] Smillie, C. S., Biton, M., Ordovas-Montanes, J., Sullivan, K. M., Burgin, G., Graham, D. B., Yu, G. X. Y., Herbst, R. H., Rogel, N., Slyper, M., Waldman, J., Sud, M., Andrews, E., Velonias, G., Haber, A. L., Jagadeesh, K., Vickovic, S., Yao, J., Stevens, C., Dionne, D., Nguyen, L. T., Villani, A.-C., Hofree, M., Creasey, E. A., Huang, H., Rozenblatt-Rosen, O., Garber, J. J., Khalili, H., Schoeman, M. A., Ananthakrishnan, A. N., Yajnik, V., Regev, A., & Xavier, R. J. (2019). Intra- and inter-cellular rewiring of the human colon during ulcerative colitis. Cell, 178(3), 714-730. 10.1016/j.cell.2019.06.029 | year: 2019 | if: 45.5 | weight: 42

## Notes

- **命名警示**：本文用 **"M-like"**（作者自述理由：人结肠内的该簇与经典 FAE M 细胞不完全等同）。凡引用不得将其简写为 "M cell" 后与 [[intestinal_microfold_cell]] 的小鼠 `Tnfaip2+ Gp2+` 表型互换。
- **"17-fold" 的口径**：为**炎症 vs 健康**的组成比例比值（subset proportion），不是绝对细胞数；同一论文以 compositional 与 univariate proportion 两套检验报告，两者结论一致[r1]。因健康组基线极低，比值对基线估计敏感 —— 应始终与"健康组几乎检测不到"一并读。
- **GWAS 富集的证据层级**：风险基因富集为**计算富集**（151 loci → 346 候选 → 57 GWAS-implicated 基因，经验 q < 0.05 的 meta-module），**不是**该细胞群的功能因果实验；`CCL20`/`JAK2`/`NR5A2` 的因果归属参见 [[ibd_gwas_single_cell_coexpression_module_causal_gene_nomination]]。
- **`CCL20` ↔ Treg 相关性**：为**跨样本的配体–受体表达相关性**推断（Ramilowski ligand↔receptor+ 框架），作者未做 `CCL20` 阻断或类器官共培养验证 —— 不得写作"CCL20 招募 Treg"的机制结论。
- **样本依赖**：expansion 在部分患者显著，非全患者一致；EMBRACE 相关的 anti-TNF 响应分析中该群并非主角（主角为 IAF）。
- **与 anti-TNF 反应**：本文未将该群列入 anti-TNF 抗性最强富集的基因群（该项归 [[colon_fibroblast_iaf_il11_il13ra2_osmr]]），勿混写。