---
id: colon_fibroblast_iaf_il11_il13ra2_osmr
type: cell_identity
granularity: cell_state
title: Inflammatory-Associated Fibroblast (IAF; IL11+ IL24+ IL13RA2+ OSMR+ FAP+ TWIST1+ WNT2+; 189-fold UC expansion; anti-TNF resistance source)
aliases: [IAF, Inflammatory-associated fibroblast, IL13RA2+ fibroblast, OSMR+ fibroblast, IL11+ fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [colon_fibroblast_rspo3_isc_niche_wnt2b, mycaf_lrrc15_terminal, icaf_mmp1_inflammatory_myof, fibroblast_adamdec1_lamina_propria]
core_signature:
  rna:
    pos: [IL11, IL24, IL13RA2, OSMR, FAP, TWIST1, WNT2]
    neg: [RSPO3, WNT2B, DKK3]
---

# Inflammatory-Associated Fibroblast (IAF)

> Inflammasome-independent, **CAF-like** colonic fibroblast state that appears in inflamed ulcerative colitis tissue, **expands 189-fold**, and is the **strongest single-cell source of the anti-TNF non-response signature**[r1].

## Contexts

### Homo sapiens · Colon (Ulcerative colitis / inflamed)
- **RNA** (`10x 3' droplet`, LP fraction): +IL11[r1], +IL24[r1], +IL13RA2[r1], +OSMR[r1], +FAP[r1], +TWIST1[r1], +WNT2[r1] (CAF-like program)
- **Composition** (`compositional proportion tests`): **189-fold expansion** in inflamed tissue of **some** patients, reaching **>1% of all lamina propria cells**[r1]
- **RNA** (`10x 3' droplet`, sub-states): two IAF sub-states discernible — a `WNT2B+` and a `WNT5B+` sub-state[r1]
- **Cross-tissue** (`TCGA CRC bulk deconvolution`): the IAF signature correlates with bulk colorectal cancer expression at **rho = 0.67** vs **0.33** for control signatures (p < 1e-10)[r1]
- **Therapy resistance** (`bulk deconvolution`, 20 responders vs 27 non-responders, plus meta-analysis of 60 R vs 57 NR): **strongest enrichment for the anti-TNF resistance signature** among all subsets; the top three IAF genes — `IL13RA2`, `TNFRSF11B`, `IL11` — are **IAF-restricted**, and the signature is enriched **pre-treatment** in anti-TNF non-responders[r1]
- **Network** (`Ramilowski receptor–ligand rewiring`): a **central hub** of the colonic interactome, receiving **OSM** from inflammatory monocytes / DC2s (see [[colon_dc2_inflammatory_osm_antitnf_resistance]])[r1]

### Homo sapiens · Colon (non-inflamed, UC adjacent-normal)
- **RNA** (`10x 3' droplet`): IAF signature detectable at low level but the state is **predominantly inflammation-associated**; its appearance is not restricted to endoscopically ulcerated tissue (see [[uc_non_inflamed_inflamed_transcriptional_equivalence]] for the shared-UC-signature caveat)[r1]

## Distinguishing

- **vs [[colon_fibroblast_rspo3_isc_niche_wnt2b]]**: the homeostatic crypt-niche fibroblast is `+RSPO3/+WNT2B/+WNT4/+DKK3/+FOXL1` and `-IL11/-IL24/-IL13RA2/-OSMR`; IAF is the inverse, and additionally `+FAP/+TWIST1/+WNT2`[r1].
- **vs [[mycaf_lrrc15_terminal]]** / **[[mycaf_hopx_pericyte_derived]]**: LRRC15+ and HOPX+ myCAF states are pan-cancer myofibroblast endpoints defined in other tissues; IAF is a **colonic, inflammation-associated** fibroblast state. The shared "CAF-like" wording is descriptive, not an identity merge — no cross-tissue CCA was performed by this study.
- **vs [[icaf_mmp1_inflammatory_myof]]**: an `MMP1+` inflammatory-myofibroblast hybrid in a different tissue context; `MMP1` is not the IAF discriminant.
- **vs [[fibroblast_adamdec1_lamina_propria]]**: `ADAMDEC1+` lamina-propria fibroblasts are a homeostatic cluster; IAFs are not `ADAMDEC1`-defined.
- **Sub-state caution**: the `WNT2B+` and `WNT5B+` IAF sub-states must not be conflated with the homeostatic crypt-like (`WNT2B`) / villus-like (`WNT5B`) positional axis — the positional program is shared vocabulary, not shared cell identity.

## References

- [r1] Smillie, C. S., Biton, M., Ordovas-Montanes, J., Sullivan, K. M., Burgin, G., Graham, D. B., Yu, G. X. Y., Herbst, R. H., Rogel, N., Slyper, M., Waldman, J., Sud, M., Andrews, E., Velonias, G., Haber, A. L., Jagadeesh, K., Vickovic, S., Yao, J., Stevens, C., Dionne, D., Nguyen, L. T., Villani, A.-C., Hofree, M., Creasey, E. A., Huang, H., Rozenblatt-Rosen, O., Garber, J. J., Khalili, H., Schoeman, M. A., Ananthakrishnan, A. N., Yajnik, V., Regev, A., & Xavier, R. J. (2019). Intra- and inter-cellular rewiring of the human colon during ulcerative colitis. Cell, 178(3), 714-730. 10.1016/j.cell.2019.06.029 | year: 2019 | if: 45.5 | weight: 42

## Notes

- **`granularity: cell_state`**：IAF 是一个**炎症获得态**（189 倍扩张、见于部分患者），而非稳态结肠中的固有 cell_type；`parent: fibroblast`，`cl_id: CL:0000057` 为 fibroblast 本体借用。
- **"189-fold" 的口径与患者异质性**：比值为**炎症 vs 配对非炎症**的组成比例；作者明确限定为 **"some patients"**，并非全队列一致扩张 —— 不得写作"所有 UC 患者"。
- **anti-TNF 抗性证据层级**：来自 **bulk 去卷积**（20 R vs 27 NR，另加 60R/57NR 的 meta 分析），属**关联性**而非机制实验；`IL13RA2`/`TNFRSF11B`/`IL11` 的 "IAF-restricted" 为**单细胞层面的表达富集**结论。未做体外 anti-TNF 响应实验。
- **OSM–OSMR 轴**：IAF 为 **受体侧（`OSMR+`）**，配体 `OSM` 由 [[colon_dc2_inflammatory_osm_antitnf_resistance]] 提供；该对为**受体–配体共表达相关性**推断，作者报告 OSM→IAF 的 ligand↔receptor+ 相关性，未做阻断实验。
- **`rho=0.67` vs `0.33`**：为该 signature 与 TCGA CRC bulk 表达的相关性，对照为随机/控制 signature；作者判定 IAF 具有 CAF-like 特征。此处的 `rho` 不是与 UC 内其他亚群的相关性。
- **WNT2 vs WNT2B**：IAF 表达 `WNT2`（`+WNT2`），homeostatic crypt-niche fibroblast 表达 `WNT2B`；同名字族不同基因，不可互换门控。