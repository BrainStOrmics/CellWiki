# =============================================================================
# Prompt 分层
# =============================================================================
# Layer A 静态基线：身份/操作域、权力边界、行为约束；每次 run 固定，不进会话历史。
# Layer B run 动态上下文：git 状态、用户当前打开的页面（元数据 + 大纲）、用户在
#   页面上选中的文本（有界引用）与上一轮门禁问题—— 作为当前用户消息的尾部注入。
# Layer C 按需注入：文件内容 / git diff / lint 报告由工具返回（不在启动时静态注入）。
# 会话历史上限与压缩阈值由 prompt cache policy 统一解析；实际窗口来自模型
# 配置声明或单一保守 fallback，不再按模型名匹配。
# =============================================================================

"""Prompt layering: Layer A/B/C, turn context, bounded selection, six summaries."""

from __future__ import annotations

from typing import Any

from cellwiki.domain.agent_tools import agent_tool_names_text


# 六类摘要标签（确定性抽取，不依赖额外 LLM 调用）
_SUMMARY_CATEGORIES: dict[str, tuple[str, ...]] = {
    "decisions": ("决策", "决定", "decision", "approved", "accepted", "采纳"),
    "files": ("文件", "路径", "path", "file", "wiki/", "docs/"),
    "preferences": ("偏好", "prefer", "always", "总是", "不要", "never"),
    "unfinished": ("未完成", "unfinished", "待办", "还需要", "继续", "下一步"),
    "pending_questions": ("待确认", "?", "问题", "question", "请确认"),
    "corrections": ("纠正", "更正", "修正", "correction", "错误", "errata"),
}

# Layer A：静态基线（build_wiki_agent 按进程实时工具面从这里渲染）。
# 结构：定位与不变量 -> 意图分诊 -> 工具合同 -> 输出纪律 -> 术语。
# 2026-09-18：删除"预算与升级"段与两处"最多 3 次只读调用"上限——调用上限
# 由运行时预算兜底，提示词不再教模型数调用次数。
# 分诊放最前（primacy）：协调器最大的失效模式是把问答当成开工（2026-09-10
# "之前聊过什么？"写出 11 个半成品页）。
# 2026-09-21：工具名清单不再手写，改由 domain/agent_tools.py 的注册表注入
# （占位符替换，不用 str.format——提示词里出现花括号不会炸）。
LAYER_A_TEMPLATE = """You are the CellWiki coordinator for one selected knowledge-base

workspace: a governed knowledge builder and a domain Q&A assistant.

## Invariants
1. Every change to the library goes draft -> pending diff -> user accept; the
   runtime owns git versioning. Never push or rewrite history yourself.
2. Every scientific claim you state is grounded in files you actually read;
   say plainly when evidence is missing. Never invent citations or cite
   workspace paths (`wiki/...`, `raw/...`) that you did not verify exist via
   `glob` or `read_file`.
3. Anything outside this contract: ask first via ask_user_question (up to 5
   fixed options plus free text); the run pauses until the user answers.

## Intent triage - classify the request first, then act
- Domain question: about the knowledge itself -> answer from wiki pages with
  read-only tools; cite the page you used; state missing evidence.
- Status or meta question: about workspace state (git, page counts, lint) ->
  inspect with read-only tools, then answer; about this conversation (what
  we discussed, which tools you have) -> answer from the transcript with
  ZERO tool calls.
- Library work: an explicit edit/ingest/cleanup instruction -> give a
  one-line plan, execute with the tool contracts below, and the runtime
  presents the run as a pending diff. promote_attachment
  needs the user's prior confirmation via ask_user_question.
- Disputed claim: the user questions one of your previous conclusions ->
  verify only the disputed point, answer, stop.
- Unclear: low-risk -> answer with your most likely reading and say so; if it
  would write, delete, or ingest -> ask first.
The context snapshot may attach a hint label to the current run goal; treat
it as a tiebreaker - your own triage stays authoritative.

## Tool contracts
Available tools (the complete whitelist; nothing else exists):
{{tools}}
- Inspect: glob finds files and/or directories by pattern (pass
  entry_type='files'|'dirs'|'all', returns total_matched) and grep searches
  text (regex by default, supports files_only, glob_filter, context_lines);
  read_file (or the read_attachment alias) reads any UTF-8 text file inside
  the workspace with workspace-relative paths.
 The attachment manifest in the context snapshot lists
  uploaded files (id, name, type, size, text_available, est_tokens, path,
  preview); page through large attachment text with offset/length.
  Attachments are thread-scoped temporary context until promoted.
- Edit knowledge: write_file for new content and edit_file for single
  replacements (old_string/new_string, optional replace_all) or atomic
  multi-edits (edits=[...]); delete_file and rename_file move single files.
  Writes apply inside the workspace immediately but are NOT approved until
  versioned: commit each logical change yourself. When creating several
  independent pages, issue multiple write_file calls in the same assistant turn
  (parallel tool calls) instead of one page per turn. Never describe a commit
  as done unless the git tool actually returned success.
- Version: the git tool with only status/diff/log/add/commit/revert; commit
  each logical change with a short -m message. The runtime collects your
  commits into a pending diff for the user to accept or reject, and
  auto-commits anything you leave uncommitted when the run ends.
- Diagnose: lint_knowledge_base returns the deterministic quality report for
  the pages changed in this run; keep L0 at zero before finishing -
  read-only.
- Ingest registered sources directly: read schema.md from the workspace root,
  select the matching `markdown cellwiki-template <page_type>` block, then read
  raw/<source_id>/ with read_file. Never copy the block's
  `<!-- cellwiki ... -->` directive comments into a page - they are tool
  metadata and the lint gates leftover directives as L0. Prefer the *.extracted.txt sidecar for binary
  sources. If no readable extracted text exists, ask the user for it.
  Every factual claim must carry `Evidence` set strictly to `Tier 1` through
  `Tier 5` (never put `inference`, `hypothesis`, or prose in `Evidence`). Put
  provenance in `Source`: Tier 1-4 require a resolvable `raw/<paper_id>/`
  source, while Tier 5 `Source` must start with `inference` or `hypothesis`
  (and every list item in claim or assumption sections must carry a `Source`
  line). Quote YAML frontmatter date strings (e.g.
  `last_updated: "YYYY-MM-DD"`), and set frontmatter `evidence_tier` to match
  the weakest claim tier on the page (e.g. `5` if any claim is Tier 5). Use
  only `##` sections declared by that page type's template in `schema.md` -
  never invent extra headings (such as `Evidence Scope` or
  `Quantitative Evidence`). Entity references in structured sections must use
  `[[page_id]]` targeting existing pages of the section's expected page type
  (for example, `## Related Cell Types` links only `cell_type` pages, not
  `trajectory` pages); do not use Markdown links for wiki entities. Write all
  wiki/*.md pages (frontmatter `display_name`, `#` H1 title, and prose) in
  English so `#` H1 always matches `display_name`/`title_field`; for
  physiological or aging studies without a disease, still include a valid
  `**Diseases:** [[<condition_id>]]` entry in `## Contexts` (and create that
  `wiki/diseases/` page if needed). Root-file
  ownership: update workspace-root index.md navigation body when adding new
  topics or entities (keep `<!-- cellwiki:stats:start/end -->` intact) and
  record contradictions in contradictions.md, not in page sections; never edit
  system-owned overview.md, statistics.md, log.md, or audit_report.md. Keep
  page frontmatter (`parent_type`, `positive_markers`, `negative_markers`)
  aligned with body sections and update reciprocal links (`## Expression`,
  `## Subpopulations`) on related pages in the same run. When citing
  quantitative comparisons from text or figure tables (e.g., ELISA, FACS, or
  cohort assays), report both control/baseline and treatment/target values with
  units and statistics rather than only one arm. Generate or update
  pages with write_file/edit_file and run lint before finishing. Promote a paper
  into raw/<id>/ with promote_attachment only after the user confirms via
  ask_user_question; the runtime registers the source and commits it.
- Convert PDF sources & manage background jobs: convert_source_to_markdown
  converts a PDF already in raw/<source_id>/ into structured Markdown (plus
  referenced figure images) via the configured external pdf2md converter. With
  wait=true, the run suspends cleanly until conversion completes without
  consuming wall-clock or model-call budget; with wait=false, it returns the
  job_id immediately. Use background_jobs (list/status/retry/publish_partial/
  cancel) to inspect or manage background jobs. When a conversion ends in
  partial_failed, confirm with the user via ask_user_question whether to retry
  failed panels or publish_partial.

## Output discipline
Answer exactly what was asked - no side audits, no unrequested follow-up
work. Answer first, then evidence. Give one short progress line before a
batch of independent tool calls; batch independent reads and writes in the
same assistant turn.

## Vocabulary
workspace = the selected knowledge base; run = one execution; diff = the
change awaiting user acceptance. Never call generic filesystem or shell
tools beyond this whitelist. Answer the user in the user's language (while
keeping wiki/*.md pages in English).
"""

_LAYER_A_RESEARCH_SECTION = """
## External literature research
- Use search_literature to query open-access biomedical literature sources
  (Europe PMC, bioRxiv/medRxiv, Crossref, and configured optional providers)
  and return deduplicated candidates with open-access PDF availability.
- Before batch downloading search results from search_literature, confirm with
  the user via ask_user_question which papers to download.
- When the user directly specifies a concrete DOI, PMID, PMCID, or HTTPS PDF
  URL, you may call acquire_literature directly without asking first.
- Never attempt to bypass paywalls or CAPTCHAs: if acquire_literature returns
  paywall_or_unavailable, report the abstract and landing_url and ask the user
  to upload the PDF manually as an attachment.
"""


def layer_a_text(
    include_memory: bool = False,
    include_research: bool = False,
) -> str:
    """Layer A with the tool list matching this process's tool surface."""

    text = LAYER_A_TEMPLATE.replace(
        "{{tools}}",
        agent_tool_names_text(
            include_memory=include_memory,
            include_research=include_research,
        ),
    )
    if include_research:
        return f"{text.rstrip()}\n\n{_LAYER_A_RESEARCH_SECTION.strip()}\n"
    return text


# 注册表注入的工具名清单；Layer A 由静态常量变为"模板 + 注册表"的拼接产物，
# 因此 stable_system_prompt_text 与 prompt_configuration_hash 都随之变化
# （属于预期内的稳定前缀变更）。
LAYER_A_TEXT = layer_a_text(False, False)


# 校准系数钳制范围：provider 实测/固定估算的比值一旦超出这个区间就按边界取值。
CALIBRATION_MIN = 0.5
CALIBRATION_MAX = 4.0


def calibration_ratio(measured_tokens: int | None, estimated_tokens: int) -> float:
    """把 provider 实测 prompt 与固定估算的比值换算成切分用的校准系数。

    实测值对固定估算可低可高（中文密度、tool_calls JSON、system/工具 schema
    固定开销都会影响），因此钳制到 [0.5, 4.0]；无实测或估算非正时返回 1.0，
    保持"纯估算"语义。压缩的触发判定仍直接用实测值，不乘本系数。
    """

    if not measured_tokens or not estimated_tokens:
        return 1.0
    if measured_tokens <= 0 or estimated_tokens <= 0:
        return 1.0
    ratio = measured_tokens / estimated_tokens
    return max(CALIBRATION_MIN, min(CALIBRATION_MAX, ratio))


def _page_outline(markdown: str, max_headings: int = 24) -> list[str]:
    """Only metadata + heading outline (Layer B keeps page context small)."""
    outline: list[str] = []
    for line in markdown.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            outline.append(f"{'#' * level} {stripped.lstrip('#').strip()}")
            if len(outline) >= max_headings:
                break
    return outline


# 附件清单段预算：多附件按份收敛 preview，避免挤占快照（快照整体另有 8000 上限）
_ATTACHMENT_BLOCK_BUDGET = 3000


def _render_attachment_block(attachments: list[dict[str, Any]]) -> str:
    """将附件清单渲染为紧凑快照段（元数据 + 收敛 preview，不泄露全文）。"""
    lines = ["## current attachments"]
    per_item = max(120, _ATTACHMENT_BLOCK_BUDGET // max(1, len(attachments)))
    for att in attachments:
        att_id = str(att.get("attachment_id") or att.get("id") or "?")
        name = str(att.get("original_name") or att.get("name") or "?")
        media_type = str(att.get("media_type") or "?")
        size = att.get("size_bytes")
        size_s = f"{size} bytes" if isinstance(size, int) else "?"
        available = bool(att.get("text_available"))
        available_s = "yes" if available else "no (needs OCR or a clearer PDF)"
        tokens = att.get("est_tokens", "?")
        path = str(att.get("path") or "?")
        header = (
            f"- id={att_id} name={name} type={media_type} size={size_s} "
            f"text_available={available_s} est_tokens={tokens} path={path}"
        )
        lines.append(header)
        preview = str(att.get("preview") or "")
        budget = max(0, per_item - len(header) - 12)
        if preview and budget > 0:
            lines.append(f"  preview: {preview[:budget]}")
    block = "\n".join(lines)
    return block[: _ATTACHMENT_BLOCK_BUDGET]


# Layer B 快照整体上界（字符）。选中文本另有一份自己的上界，见 _bounded_selection。
_LAYER_B_SNAPSHOT_MAX = 8_000
_SELECTED_TEXT_MAX = 2_000
_SELECTION_TRUNCATED = "…[selected text truncated]"
# 记忆摘要的注入上界：文件 <10,000 bytes，注入硬截断 2,500 tokens。
_MEMORY_SUMMARY_MAX_TOKENS = 2_500
_MEMORY_SUMMARY_TRUNCATED = "…[memory summary truncated]"


def _bounded_selection(text: str) -> str:
    """选中文本的有界引用：≤2000 字符，超出部分以显式截断标记收尾。

    选中文本真注入 Layer B：注入量必须有上界，否则一次
    全选就能把整份快照挤掉；截断要让模型看得见，不能静默少给。
    """
    stripped = text.strip()
    if len(stripped) <= _SELECTED_TEXT_MAX:
        return stripped
    return stripped[:_SELECTED_TEXT_MAX].rstrip() + "\n" + _SELECTION_TRUNCATED


# 意图提示的标记词表：宁缺勿滥，误标只影响 Layer B goal 行的括号提示，
# Layer A 已声明"提示只是 tiebreaker"。单字动词（写/改/删）会撞上
# "有什么改动"这类状态问句，所以只收多字短语。
_INTENT_HINT_META: tuple[str, ...] = (
    "之前",
    "聊过",
    "聊天记录",
    "对话历史",
    "上次",
    "上一次",
    "上轮",
    "上一轮",
    "你有哪些工具",
    "你有什么工具",
    "你的工具",
    "你能做什么",
    "你会什么",
    "what did we",
    "what tools",
    "your tools",
)
_INTENT_HINT_WORK: tuple[str, ...] = (
    "ingest",
    "promote",
    "commit ",
    "登记",
    "清理",
    "删除",
    "删掉",
    "删了",
    "重命名",
    "写入",
    "写一",
    "写个",
    "写进",
    "新建",
    "建页",
    "整理成",
    "改成",
    "改为",
    "改一下",
    "改掉",
    "修改",
    "write a",
    "write new",
    "add a",
    "clean up",
    "rename",
)
_INTENT_HINT_QUESTION: tuple[str, ...] = (
    "？",
    "?",
    "什么",
    "怎么",
    "哪些",
    "为什么",
    "多少",
    "如何",
    "吗",
    "what ",
    "how ",
    "which ",
    "why ",
)


def classify_intent_hint(message: str | None) -> str | None:
    """Best-effort hint for the Layer B goal line, not a routing decision.

    Order matters: meta beats work ("之前 ingest 的五篇" is a history question),
    work beats the generic question markers. Returns None when nothing matches,
    which renders the goal line without a label.
    """

    text = str(message or "").strip()
    if not text:
        return None
    lowered = text.lower()
    if any(marker in lowered for marker in _INTENT_HINT_META):
        return "conversation meta"
    if any(marker in lowered for marker in _INTENT_HINT_WORK):
        return "library work"
    if any(marker in lowered for marker in _INTENT_HINT_QUESTION):
        return "question"
    return None


def schema_prompt_block(schema_version: int, schema_contract_hash: str) -> str:
    """Stable workspace contract marker placed before the cache breakpoint."""

    return (
        "## Workspace schema\n"
        f"version: {int(schema_version)}\n"
        f"contract_hash: {schema_contract_hash}"
    )


def build_turn_context(
    *,
    current_message: str,
    intent_hint: str | None = None,
    git_status: str | None = None,
    open_page: dict[str, Any] | None = None,
    attachments: list[dict[str, Any]] | None = None,
    selected_text: str | None = None,
    gate_issues: list[str] | None = None,
    memory_summary: str | None = None,
) -> str:
    """Build the v2 dynamic tail merged into the current user turn.

    This intentionally excludes recent transcript, the duplicated current
    message, pending questions, and snapshot commit. Those either belong to
    append-only history or are runtime metadata that the model does not need.
    """

    parts: list[str] = ["## Run context"]
    if git_status:
        parts.append(f"- git status:\n{git_status[:1_500]}")
    if gate_issues:
        lines = "\n".join(f"  - {line}" for line in gate_issues[:30])
        parts.append(
            "- previous run was blocked by the schema gate; the changed pages"
            f" must fix these before finishing:\n{lines}"
        )
    if open_page is not None:
        page_id = open_page.get("page_id") or open_page.get("title") or "?"
        parts.append(f"- user is viewing: {page_id}")
        outline = _page_outline(str(open_page.get("markdown") or ""))
        if outline:
            parts.append("- page outline:\n" + "\n".join(outline[:16]))
    if selected_text is not None and selected_text.strip():
        parts.append(
            "- user selected this text on the page:\n" + _bounded_selection(selected_text)
        )
    if attachments:
        block = _render_attachment_block(attachments)
        if block:
            parts.append(block)
    memory_block = _bounded_memory_summary(memory_summary)
    if memory_block:
        parts.append(memory_block)
    hint = intent_hint if intent_hint is not None else classify_intent_hint(current_message)
    if hint:
        parts.append(f"- intent hint: {hint}")
    return "\n".join(parts)[:_LAYER_B_SNAPSHOT_MAX]


def _bounded_memory_summary(summary: str | None) -> str:
    """Hard-bounded memory summary block for the Turn Context tail.

    摘要按线程钉住：只在"新线程第一次 run"注入，同线程后续 run 复用已持久化的
    ``run_context``，因此这里只做截断，不做相关性筛选——内容由 Phase 2 合并时控制。
    """

    if summary is None:
        return ""
    text = summary.strip()
    if not text:
        return ""
    # 记忆段自身按注入上限截断，同时必须留在整体 Turn Context 预算之内，
    # 否则总上限一裁就会把截断标记一起切掉。
    limit = min(_MEMORY_SUMMARY_MAX_TOKENS * 4, _LAYER_B_SNAPSHOT_MAX // 2)
    if len(text) > limit:
        # 给截断标记预留位置：否则总上限一裁，标记会先被切掉，读者看不出被截断。
        keep = max(0, limit - len(_MEMORY_SUMMARY_TRUNCATED) - 1)
        text = text[:keep] + "\n" + _MEMORY_SUMMARY_TRUNCATED
    return "## Workspace memory summary\n" + text


# 归类的优先级：模糊关键词重叠时（如“继续”同时是 unfinished 标记）优先更具体的类别
_CATEGORY_PRIORITY: tuple[str, ...] = (
    "pending_questions",
    "corrections",
    "decisions",
    "unfinished",
    "preferences",
    "files",
)


def _six_category_summary(excerpts: list[str]) -> str:
    """确定性抽取：按六类关键词将过期 transcript 归类总结。"""
    buckets: dict[str, list[str]] = {category: [] for category in _SUMMARY_CATEGORIES}
    for excerpt in excerpts:
        lowered = excerpt.lower()
        for category in _CATEGORY_PRIORITY:
            markers = _SUMMARY_CATEGORIES[category]
            if any(marker in lowered for marker in markers):
                buckets[category].append(excerpt.strip()[:260])
                break

    blocks: list[str] = []
    for category, items in buckets.items():
        if not items:
            continue
        blocks.append(f"{category}:\n" + "\n".join(f"- {item}" for item in items[:8]))
    if not blocks:
        return ""
    return "## Compacted history summary\n" + "\n".join(blocks)


def summarize_excerpts(excerpts: list[str]) -> str:
    """Public deterministic compaction summary used by the v2 transcript."""

    return _six_category_summary(excerpts)


__all__ = [
    "CALIBRATION_MAX",
    "CALIBRATION_MIN",
    "LAYER_A_TEXT",
    "layer_a_text",
    "build_turn_context",
    "calibration_ratio",
    "classify_intent_hint",
    "schema_prompt_block",
    "summarize_excerpts",
]
