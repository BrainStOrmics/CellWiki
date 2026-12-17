---
id: colon_cd8_il17_t_cell_cd4_coexpressing
type: cell_identity
granularity: cell_state
title: CD8+ IL-17+ T Cell (IL17A-highest induction in UC; 66% CD4-co-expressing; cytotoxic + RBPJ/IL23R Th17 pathogenicity program)
aliases: [CD8+ IL-17+ T cell, CD8 IL17 T, IL-17+ CD8 T cell, Tc17, CD4+CD8+ IL-17+ T cell]
cl_id: CL:0000625
parent: cd8_t_cell
confused_with: [cd8_t_cell, cd4_t_cell, ilc3_il7r_lti_like, colon_treg_tnf_producing_uc]
core_signature:
  rna:
    pos: [IL17A, IL23R, RBPJ, CD8A, GZMB, PRF1, RORC]
    neg: [CD4, FOXP3, MS4A1]
---

# CD8+ IL-17+ T Cell

> Colonic **Tc17-like** CD8+ T cell state that shows the **strongest `IL17A` induction of any cell subset across both UC disease states**, co-expresses **CD4 in 66% of cells**, and simultaneously runs **cytotoxic** and **Th17 pathogenicity** programs (`RBPJ`, `IL23R`)[r1].

## Contexts

### Homo sapiens · Colon (Ulcerative colitis / inflamed)
- **RNA** (`10x 3' droplet`, LP fraction): +IL17A[r1], +IL23R[r1], +RBPJ[r1], +CD8A[r1], +GZMB[r1], +PRF1[r1], +RORC[r1]
- **Composition** (`compositional proportion tests`): **expanded proportion** in UC tissue versus healthy colon[r1]
- **DE** (`disease-state model`): **largest `IL17A` upregulation of all subsets**, and it is the strongest in **both** non-inflamed and inflamed UC tissue[r1]
- **Phenotype** (`per-cell co-expression`): **66% of this cluster co-expresses CD4** (`CD4+CD8+ IL-17+` cells) — an uncharacterised double-positive population; the paper notes these cells remain largely uncharacterised[r1]
- **RNA** (`pathogenicity program`): co-induction of the Th17 pathogenicity genes `RBPJ` and `IL23R` alongside cytotoxic effectors[r1]
- **Network** (`Ramilowski receptor–ligand rewiring`): forms the **largest interaction module in inflamed tissue** together with macrophages (`macrophage ↔ CD8+IL-17+ T cell`, p < 1e-4); a **LASSO circuit model** reproduces CD8+IL-17+ T-cell proportions[r1]

### Homo sapiens · Colon (non-inflamed, UC adjacent-normal)
- **RNA** (`10x 3' droplet`): the `IL17A` induction is **already present in endoscopically non-inflamed tissue** of UC patients — i.e. the state is not restricted to ulcerated mucosa (see [[uc_non_inflamed_inflamed_transcriptional_equivalence]])[r1]

### Homo sapiens · Colon (homeostasis)
- **RNA** (`10x 3' droplet`): the `CD8+ IL-17+` cluster constitutes only a minor fraction of the healthy colonic T-cell compartment; `TNF` baseline is highest in CD8+ lamina-propria T cells and activated CD4+ `Foshi` T cells[r1]

## Distinguishing

- **vs [[cd8_t_cell]]** (canonical CD8+ lineage page): the lineage page is defined by `CD8A/CD8B` + cytotoxicity and `-CD4`. Here `IL17A`/`IL23R`/`RBPJ` define the **state**, while `CD8A` is retained; a third of cells are `CD4`-negative, so `CD4` co-expression is **not** a required gate.
- **vs [[cd4_t_cell]]**: bulk CD4 Tconv are `-CD8A`. The 66% `CD4+CD8+` double-positive cells of this cluster must **not** be re-annotated as CD4 T cells — this study leaves them explicitly uncharacterised[r1].
- **vs [[colon_treg_tnf_producing_uc]]**: colonic Tregs are `+FOXP3/+CTLA4/+IL10`; `IL17A`-high cells are `-FOXP3`.
- **vs [[ilc3_il7r_lti_like]]**: ILC3/ILC are `-CD3E/-CD8A/-CD4`; this cluster retains `CD8A` and T-cell receptor lineage markers.
- **vs B cells**: `-MS4A1` (`CD20`) excludes the B lineage; the cluster is T-cell receptor lineage (`CD3D`/`CD3E`/`TRAC` positive).
- **Double-positive caveat**: `CD8A+ CD4+ IL17A+` cells sit at a **co-expression axis** that this study does not resolve into a separate cell type; do not create a second identity page for them without protein-level confirmation.

## References

- [r1] Smillie, C. S., Biton, M., Ordovas-Montanes, J., Sullivan, K. M., Burgin, G., Graham, D. B., Yu, G. X. Y., Herbst, R. H., Rogel, N., Slyper, M., Waldman, J., Sud, M., Andrews, E., Velonias, G., Haber, A. L., Jagadeesh, K., Vickovic, S., Yao, J., Stevens, C., Dionne, D., Nguyen, L. T., Villani, A.-C., Hofree, M., Creasey, E. A., Huang, H., Rozenblatt-Rosen, O., Garber, J. J., Khalili, H., Schoeman, M. A., Ananthakrishnan, A. N., Yajnik, V., Regev, A., & Xavier, R. J. (2019). Intra- and inter-cellular rewiring of the human colon during ulcerative colitis. Cell, 178(3), 714-730. 10.1016/j.cell.2019.06.029 | year: 2019 | if: 45.5 | weight: 42

## Notes

- **`granularity: cell_state`**：本页是 CD8+ 谱系内的**细胞因子程序状态**（`IL17A` 高诱导、`RBPJ`/`IL23R` 共激活），而非独立 cell_type；`parent: cd8_t_cell`，`cl_id: CL:0000625` 为 CD8+ αβ T 本体借用。
- **`IL17A` 的 "highest induction" 口径**：为**疾病态 vs 健康态的 DE 幅度最大**（在 51 个 subset 的 disease-state 模型里），并非绝对表达量最高；并且该结论**在 non-inflamed 与 inflamed 两种组织状态中同时成立** —— 是本文"非炎症区已具 UC 转录签名"这一 caveat 的直接例证。
- **66% CD4 共表达的解读**：为**簇内的转录本共检出**（droplet scRNA，非蛋白双标）。`CD4` 在 10x 3' scRNA 中 dropout 较高，故 66% 为**下限式的共检出率**；作者未做流式确认，也未排除 doublet 贡献。引用时必须写明此限制。
- **"cytotoxic + Th17 pathogenicity" 的证据层级**：均为**转录程序共激活**（`GZMB`/`PRF1` 与 `RBPJ`/`IL23R`），本文**未**做杀伤实验或去促炎功能实验；`RBPJ` 的致病性角色为**已知文献框架**的引用而非本研究的因果检验。
- **LASSO circuit model**：为回归式模型，用来解释 `CD8+IL-17+` 的细胞占比；属**相关性模型**，不是实验因果。
- **anti-TNF**：本页与 [[colon_fibroblast_iaf_il11_il13ra2_osmr]] 的抗性签名分属不同结论源（前者为网络 hub / 模块，后者为 bulk 去卷积签名），不得互相引用为证据。