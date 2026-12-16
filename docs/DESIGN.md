# CellWiki v3 设计文档（Design Document）

> 本文档描述 **CellWiki Schema v3** 的知识库架构、多组学表达契约、静态轻量底座、增量合页协议与只读注释投影设计。工程实现细节与运维命令见 [工程文档](ENGINEERING.md)，页面编写规范见 [schema.md](../schema.md)。

---

## 1. 设计目标与产品边界

CellWiki 是一个**面向多组学单细胞注释、本地优先、人机共治的轻量级 LLMWiki 知识库**。v3 架构围绕四个核心目标展开：

1. **轻工程量**：零自定义 HTML/XML 注释 DSL（彻底移除 v2 的 `<!-- cellwiki ... -->`），全部知识以人类与现代 Agent 可直接读写的纯 Markdown + 轻量 YAML Frontmatter 存盘。
2. **用户易用易改**：任何人在编辑器里直接修改 `.md` 即可生效；规则只门禁结构底线（L0），不绑死写作自由度（允许自定义二级小节）。
3. **Agent 友好**：单一事实来源（Single Source of Truth），目录结构与内联微语法高度一致，配合自动派生索引（`lineage_tree.md`、`feature_index.json`）显著降低 Agent 检索与增量更新的 token 成本。
4. **严格治理边界**：知识库目录本身即 Git 仓库；Agent 改写走 `draft -> pending diff -> 人工 accept/reject` 审批流；只读注释接口仅消费**已提交且已审批**的快照。

---

## 2. Schema v3 知识库信息架构

### 2.1 四类零重叠页面（Single Source of Truth）

所有知识页面落在工作区 `wiki/` 下的 4 个正交目录，各自承担唯一职责：

| 目录 | `type` | 职责边界 | 命名规则 |
| --- | --- | --- | --- |
| `wiki/cell_identities/` | `cell_identity` | 谱系（`lineage`）、细胞类型（`cell_type`）与细胞状态（`cell_state`）的多组学特征、上下文表现与鉴别诊断 | 跨文献稳定 `snake_case` 生物学 slug（禁止论文局部簇前缀如 `s02_`、`m10_`） |
| `wiki/contexts/` | `context` | 组织 / 器官 / 疾病 / 图谱级先验、细胞构成名录（`## Cell Roster` 必须含 `[[cell_identity_id]]` 软链接）与生态位概览 | 组织或图谱级稳定 slug |
| `wiki/features/` | `feature` | 跨细胞共享的功能程序、跨模态盲区或高频技术伪影（如解离应激、环境 RNA、CD45 异构体、双细胞伪影）；**不为普通单基因建页** | 程序/伪影/特征组 slug |
| `wiki/assays/` | `assay` | 测序与成像平台手册（检出偏置、QC 伪影信号、跨模态对齐规则），供细胞页按需引用，避免每篇文献重复解释平台特性 | 平台标准 slug（如 `scrna_10x_3p`、`snrna_seq`、`xenium_spatial`） |

### 2.2 多组学内联微语法与单跳继承

在 `cell_identity` 页的 `## Contexts` 中，按 `### Species · Tissue (Condition)` 分块记录多组学证据：

- **槽位严格分工**：第二槽位只填**解剖组织/器官**（如 `Pancreas`、`PBMC`、`Pan-cancer`），禁止填疾病名；疾病与亚状态统一写入括号，细分状态采用 `Primary / Substate`（如 `### Human · Pancreas (PDAC / high-NI)`）。
- **内联微语法**：每条模态行（`**RNA**`、`**Protein**`、`**Chromatin**`、`**Spatial**`、`**TCR**`/`**BCR**` 等）采用紧凑符号：
  - 极性：`+GENE[r1]`（阳性）、`-GENE[r1]`（阴性）、`hi:GENE[r1]`（高表达）、`lo:GENE[r1]`（低表达）。
  - 扩展前缀：`motif:`（TF motif）、`open:`（开放染色质区域）、`prog:`（功能程序）、`niche:`（空间微环境）、`near:`（空间邻近细胞）、`tcr:` / `bcr:`（克隆型特征）。
  - 单引用行尾简写：当单条模态行全部来自同一文献时，支持在行尾写 `[r1]`，解析器自动将行尾引用继承给该行前序带符号 marker；混合多文献时仍推荐逐 token 标注 `[r1]` / `[r2]`。
- **单跳上下文继承**：允许在派生上下文行中通过 `*inherits <Baseline Context>*` 复用同一页基准上下文的同模态 marker，避免重复抄写；禁止多跳链式继承。

### 2.3 三源加权引用体系（APA + 动态时间衰减）

所有正文声明以页内 append-only 编号 `[r1]`、`[r2]` 引用，并在 `## References` 统一定义：

```markdown
- [r1] Author, A., et al. (2025). Paper title. Journal. 10.1016/xxx | year: 2025 | if: 48.8 | weight: 48.3
- [r2] https://www.proteinatlas.org/... | year: na | if: na | weight: 20
- [r3] /abs/path/to/local_note.md | year: na | if: na | weight: 40
```

- **论文**：`weight = max(α · if - β · (current_year - year), 0)`，默认 `α = 1.0`、`β = 0.5`；预印本（bioRxiv / medRxiv）或无 IF 期刊保底 `weight = 1`。
- **权威网页 URL**：固定 `weight = 20`。
- **本地实验记录 / 内部文件**：固定 `weight = 40`。

---

## 3. 静态轻量底座与 39 页内置种子库

为避免 LLM 编造本体编号、期刊影响因子或跨模态基因/蛋白对应关系，v3 在包内内置了约 **334 KB** 的纯 TSV 静态参考底座（`src/cellwiki/data/references/`）与 **39 页零错误种子库**（`src/cellwiki/data/seed_wiki/`）：

| 资产 | 规模 | 作用 |
| --- | --- | --- |
| `cell_ontology.tsv` | 3,689 条现行 `CL:` 词条（编译自官方 `cl-basic.obo` `v2026-11-13`） | 校验 `cl_id`（L1 `unknown_cl_id` 提示）、入库 Manifest 自动推荐 `CL:` 编号 |
| `journal_if.tsv` | 184 个生物/医学/单细胞主流期刊与预印本 | 确定性查表计算引用权重，杜绝模型幻觉 IF |
| `feature_synonyms.tsv` | 99 组 RNA↔Protein / CD 编号 / TF 别名 | 在注释检索中实现 `CD25↔IL2RA`、`PD-1↔PDCD1`、`CD206↔MRC1` 等双向匹配 |
| `seed_wiki/assays/` | 11 篇主流平台手册 | 覆盖 10x 3'/5'、snRNA、CITE-seq、scATAC、Multiome、Visium、Xenium、CosMx、mIHC/CODEX、TCR/BCR |
| `seed_wiki/features/` | 5 篇高频伪影/程序卡 | 覆盖解离应激、环境 RNA、细胞周期、CD45RA/RO 异构体、异型双细胞 |
| `seed_wiki/cell_identities/` | 23 篇 CL-锚定顶层谱系骨架 | 覆盖 `immune_cell` 及其免疫谱系树 + 上皮/内皮/成纤维/周细胞/平滑肌/施万/神经元/星形胶质，消除子页 `parent` 悬空 |

---

## 4. 自动派生导航层（零人工维护）

每次 diff 被接受（`maintain_after_accept`）或执行 `seed_workspace_knowledge` / `ingest_emd_paper` 时，系统确定性重建两份只读派生索引（纳入 `SYSTEM_OWNED_FILES`，Agent 不可手写）：

- **`lineage_tree.md`**：根据全部 `wiki/cell_identities/*.md` 的 `parent`、`granularity`、`cl_id` 自动生成缩进谱系树，并列出 `## Unresolved Parents` 便于发现断链。
- **`feature_index.json`**：倒排索引 `feature -> [{cell_id, modality, polarity, max_weight}]`，供 Agent 或外部脚本以 $O(1)$ 查表反查某基因/蛋白涉及的全部细胞身份与最高证据权重。

---

## 5. 多篇增量合页与冲突治理协议

基于 3 篇高重叠文献（`Zheng_2021_Science` → `Cheng_2021_Cell` → `Chen_2025_CancerCell`，共 47 页、8 次跨篇 `UPDATE` 实测），v3 将多篇增量入库收敛为 6 条硬约束：

1. **先查后建（Pre-write Catalog Deduplication）**：入库 Stage 1 前向模型注入当前工作区 Existing KB Catalog；生物学等价实体必须标记 `action: "update"` 并复用已有 `id`，把新论文的簇名收入 `aliases`。
2. **`[rN]` 只增不改（Append-only References）**：更新已有页面时禁止删除、修改或重排既有 `[r1]..[rK]`，新论文追加为下一顺位 `[r(K+1)]`，并在落盘后执行自动化保留审计（`audit_reference_preservation`）。
3. **上下文增量累加**：保留全部既有 `### Species · Tissue (Condition)` 块，为新文献追加新块或在同标题下追加带 `[r(K+1)]` 的模态行。
4. **`parent` 谱系闭合**：`parent` 只能指向另一个 `cell_identity` 或 `null`，禁止指向 `context` 页面（由 L1 `parent_not_cell_identity` 监督）。
5. **冲突双保留 + 台账登记**：当新文献与既有 `[r1]` 在 marker 极性、富集方向或功能程序上存在矛盾时，页面内同时保留双方陈述与 `[rN]`，并在工作区根 `contradictions.md` 登记矛盾点、对照轴差异与消解路径。
6. **上帝页篇幅控制**：单页优先控制在 ~220 行以内；当同一页累计超过 4 个显著分化亚状态时拆分为独立 `cell_state` 子页并用 `parent` 挂接。

---

## 6. 只读多组学注释投影（`AnnotationSupportService`）

外部单细胞注释 Agent（如 `BIA-CellHashtag`）通过 `POST /api/v1/annotation-support` 查询知识库。核心设计不变量：

- **只读已提交快照**：通过 SQLite 运行态锁 + `git ls-tree` / `git cat-file --batch` 仅读取已审批提交的 `HEAD`，未审批改动或维护中状态返回 `KNOWLEDGE_BUSY`。
- **多组学与跨模态匹配**：支持可选 `modality` 过滤；通过 `feature_synonyms.tsv` 自动桥接 RNA 基因名与蛋白/CD/TF 别名。
- **层级上下文匹配**：物种支持学名/俗名归一化（`Human ↔ Homo sapiens`）；疾病/状态支持 `Primary / Substate` 分段匹配（`PDAC` 命中 `PDAC / high-NI`）与 `normal ↔ healthy` 同义归一化。
- **证据驱动排序与特异性破平**：按 `(支持 marker 数, -矛盾数, 上下文匹配维度数, parent 匹配, 最高文献权重, 跨页 IDF 特异性得分, 精准度)` 确定性排序，避免泛谱系 marker 压过亚型特异 marker。

