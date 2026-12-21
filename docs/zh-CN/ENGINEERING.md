# CellWiki v3 工程文档（Engineering Document）

> 本文档面向开发者与运维人员，说明 CellWiki v3 的代码模块边界、运行态与守护进程架构、质量门禁实现、三段式 eMD 入库管线以及全仓测试与发布检查清单。架构理念与知识契约见 [设计文档](DESIGN.md) 与 [CONTEXT.md](../CONTEXT.md)。

---

## 1. 仓库与模块布局

```text
CellWiki/
├── schema.md                       # Schema v3 唯一机器可读契约（含 YAML 规则与 4 类页面模板）
├── pyproject.toml                  # Python >=3.12,<3.13 打包、ruff 与 mypy 严格范围配置
├── src/cellwiki/
│   ├── product_cli.py              # 唯一产品 CLI（cellwiki / dev / serve / daemon / kb seed / kb ingest-emd）
│   ├── sidecar.py                  # 桌面端打包 sidecar 入口
│   ├── dev_runtime.py              # 本地开发态进程编排（API + 可选 Tauri）
│   ├── domain/                     # 纯领域模型（page_schema、annotation、pending_diff、runs、agent_tools）
│   ├── services/
│   │   ├── schema_contract.py      # schema.md 解析与模板哈希校验（拒绝 v1/v2）
│   │   ├── quality.py              # 确定性 L0（阻断）与 L1（建议）质量门禁
│   │   ├── reference_base.py       # CL v2026-11-13 / journal_if / feature_synonyms 缓存查表与 OBO 编译器
│   │   ├── workspace.py            # 工作区初始化、git 边界、SYSTEM_OWNED_FILES 与 seed_workspace_knowledge
│   │   ├── workspace_maintenance.py# 判定事件驱动的系统维护 commit（含 lineage_tree.md 与 feature_index.json）
│   │   ├── annotation_support.py   # 只读已提交快照投影与多组学检索排序
│   │   ├── emd_ingest.py           # 三段式 Manifest eMD 入库管线（Stage 0 / Stage 1 / Stage 2）
│   │   ├── prompt_layers.py        # Layer A/B/C 分层提示词与上下文校准
│   │   ├── agent_runtime.py        # Run 状态机、SQLite 持久化、PendingDiff 审批与维护触发
│   │   ├── local_daemon.py         # 每工作区单实例 Uvicorn 守护进程（127.0.0.1:0 + control.token）
│   │   └── git_executor.py         # 白名单受控 git 执行器
│   ├── agent/                      # deepagents 执行图、工具边界与只读文件拦截
│   ├── api/                        # FastAPI 路由（/api/v1/annotation-support、/api/agent/*、/api/pending-diffs/*）
│   ├── data/
│   │   ├── references/             # cell_ontology.tsv、journal_if.tsv、feature_synonyms.tsv
│   │   └── seed_wiki/              # 39 页内置种子库（11 assays / 5 features / 23 cell_identities）
│   ├── adapters/                   # 模型协议适配器（含标注为退役的离线遗留模块）
│   └── migrations/                 # Alembic SQLite 运行态表结构迁移
├── terminal/                       # Ink 8 + React 19 + Node 22+ 终端客户端（cellwiki-tui）
├── frontend/                       # React + Vite + Tauri 2 Windows 桌面端
├── tests/                          # 85 个 pytest 测试文件（含架构边界、门禁、注释接口与入库单测）
└── evals/                          # Agent v1/v2 评测套件与夹具
```

---

## 2. 运行态治理与守护进程架构

### 2.1 工作区所有权与系统文件保护

- **Agent 可写**：`wiki/`、`raw/`、`index.md`（正文部分）、`contradictions.md`。
- **系统所有（`SYSTEM_OWNED_FILES`，Agent 写操作一律拦截）**：
  - `overview.md`、`statistics.md`、`lineage_tree.md`、`feature_index.json`（每次 `accept` 由 `workspace_maintenance.py` 确定性重建）。
  - `log.md`、`audit_report.md`（按判定事件 append-only 追加）。
  - `schema.md`（用户/种子放入，Agent 只读）。
- **运行时隔离**：`data/runtime/`（SQLite `cellwiki.db`、检查点、错误转储）与 `.env*` 在初始化时写入 `.gitignore`，严禁进入版本库历史。

### 2.2 守护进程（`local_daemon.py`）与 API 安全模型

- 每个工作区由独立守护进程服务：`cellwiki serve --workspace <dir> --detach`。
- 进程固定绑定 `127.0.0.1:0`（自动选空闲端口），启动时生成 32 字节随机 `control.token`（0600 权限）并写入用户状态目录的 `daemon.json`；TUI 与同机客户端通过工作区哈希发现端口与控制令牌。
- 只读注释接口 `POST /api/v1/annotation-support` 使用独立环境变量 `CELLWIKI_ANNOTATION_API_TOKEN` 鉴权（未配置时返回 `503 SERVICE_DISABLED`），详情见 [ANNOTATION_API.md](../ANNOTATION_API.md)。

---

## 3. 质量门禁实现（`quality.py` & `schema_contract.py`）

`inspect_projection(project_root, changed_paths=...)` 在每次 Agent 结束或入库编译后执行确定性校验：

| 级别 | 语义 | 检查项 |
| --- | --- | --- |
| **L0（阻断）** | 任一失败即阻止发布 | `schema.md` 合法且 `schema_version: 3`；无重复页面 `id`；路径目录与 `type` / `id` 一致；YAML Frontmatter 无重复键且必填字段完备；存在 H1 与非空正文；正文 `[rN]` 在 `## References` 全部有定义且含合法 `\| year \| if \| weight` 尾注 |
| **L1（建议）** | 仅警告，不阻断 | 缺少推荐二级小节；未落地的 `[[wikilink]]`（附模糊别名纠错建议）；未被引用的 `[rN]`；`core_signature` 未在正文落地；`context` 的 `## Cell Roster` 缺少 `[[cell_identity_id]]` 链接；`unknown_cl_id`（不在 `cell_ontology.tsv` 中）；`parent_not_cell_identity`（`parent` 指向非 `cell_identity` 页）；短 stub 页 |

---

## 4. 三段式 Manifest eMD 入库管线（`emd_ingest.py`）

针对长篇增强 Markdown（eMD，80–230 KB）单轮上下文易膨胀、重复建页和覆盖旧引用的问题，`src/cellwiki/services/emd_ingest.py` 实现了可产品化调用的三段式管线：

```text
原始 eMD
  │
  ▼ Stage 0: clean_emd_file() — 确定性清洗
  │  · 剔除 VLM 错误图块（**Type:** error）
  │  · 剔除 References / Key Resources / Author Contributions 等非正文段
  │  · 按关键词保留 STAR Methods 中的样本/测序/聚类/注释子节
  │  · 注入 <!-- orig:L... --> 原始行号锚点（典型降噪 18%–52%）
  │
  ▼ Stage 1: 分块抽取 + Dossier & Entity-Manifest 综合
  │  · 按 75K 字符分块抽取纯事实要点（不做页面格式化）
  │  · 注入 build_existing_kb_catalog(ws) 现有目录
  │  · 生成 raw/<source_id>/dossier.md + manifest.json
  │  · parse_and_validate_manifest(): 剥离论文局部簇前缀、自动判 CREATE/UPDATE、
  │    查 cell_ontology.tsv 校验/提示 cl_id、拦截指向 context 的非法 parent
  │
  ▼ Stage 2: 3 路互斥并行批量编译（meta / cells_a / cells_b）
  │  · UPDATE 目标页预载现有全文与下一顺位 [r(K+1)] 提示
  │  · 工具沙箱严格限制每批只能写自己分配的 Manifest 路径（+ contradictions.md）
  │  · 强制跑 lint_knowledge_base 修复 L0 错误
  │  · audit_reference_preservation() 逐页校验旧 [rN] 零丢失零篡改
  │
  ▼ 收尾: 全库 inspect_projection + rebuild_derived_indices (lineage_tree.md & feature_index.json)
```

### CLI 用法

```bash
# 1. 初始化并注入 39 页种子库
cellwiki kb seed --workspace /path/to/kb --commit

# 2. 仅跑 Stage 0 清洗查看降噪统计
cellwiki kb ingest-emd paper.md --workspace /path/to/kb \
  --source-id chen_2025_cc --authors "Chen, X., et al." --year 2025 \
  --title "PDAC neural invasion" --journal "Cancer Cell" --stage0-only

# 3. 完整三段式入库（默认直写工作区供人工复核，加 --commit 可自动提交）
cellwiki kb ingest-emd paper.md --workspace /path/to/kb \
  --source-id chen_2025_cc --authors "Chen, X., et al." --year 2025 \
  --title "PDAC neural invasion" --journal "Cancer Cell" \
  --doi "10.1016/xxx" --model deepseek-v4.1-flash-1214
```

> **模型端点注意事项**：`HttpAnthropicTransport` 默认携带 `"thinking": {"type": "disabled"}`，用于规避部分兼容端点（如阿里云百炼 DeepSeek Anthropic 协议）在无工具调用或批量输出时忽略 `budget_tokens` 导致输出耗尽的问题。

---

## 5. 开发、测试与维护工作流

### 5.1 Python 后端（`uv` + Python 3.12）

```bash
uv sync --extra dev
.venv/bin/ruff check --select F,E4,E7,E9 src/cellwiki
.venv/bin/mypy src/cellwiki
.venv/bin/pytest -q
```

- `pyproject.toml` 中的 `[tool.mypy.overrides]` 仅忽略已退役的 6 个历史离线适配器及 `cellwiki.models`，所有活跃产品代码与新模块均纳入严格类型检查。
- 单元测试完全离线可跑（`tests/test_emd_ingest.py` 通过注入 `MessagesTransport` mock 验证完整 Stage 0/1/2、`UPDATE` `[rN]` 保留审计与 `AnnotationSupportService` 查询）。

### 5.2 终端客户端（`terminal/`，Node.js 22+）

```bash
cd terminal
npm ci
npm run typecheck
npm run build
npm test
# 端到端联调（拉起本地 Python daemon 验证连接与 SSE）
CELLWIKI_CLI="$PWD/../.venv/bin/cellwiki" npm run smoke
```

### 5.3 更新 Cell Ontology 静态表

当上游 [Cell Ontology](https://cell-ontology.github.io/) 发布新版本时，下载 `cl-basic.obo` 并重新编译：

```bash
curl -fsSL -o /tmp/cl-basic.obo https://purl.obolibrary.org/obo/cl/cl-basic.obo
.venv/bin/python -c "from pathlib import Path; from cellwiki.services.reference_base import compile_cell_ontology_obo; print(compile_cell_ontology_obo(Path('/tmp/cl-basic.obo'), Path('src/cellwiki/data/references/cell_ontology.tsv')))"
.venv/bin/pytest -q tests/test_reference_base.py tests/test_seed_wiki.py
```

---

## 6. 已知限制与演进方向

- `cellwiki serve` 当前固定绑定 `127.0.0.1:0`（随机回环端口）；若后续需要跨机直连或固定端口，可按需在 `product_cli.py` 为 `serve` 增加可选 `--host`/`--port` 参数。
- `cellwiki kb ingest-emd` 当前为独立批处理管线，默认落盘到工作区等待人工 `git diff` 复核或 `--commit` 提交；后续可按需接入 `AgentRuntimeManager` 的 `PendingDiff` 审批单元。
- 桌面端 `frontend/` 的 Tauri 打包仅面向 Windows 平台。

