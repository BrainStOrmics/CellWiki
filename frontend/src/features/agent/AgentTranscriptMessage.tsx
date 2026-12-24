import {
  Check,
  ChevronRight,
  CircleAlert,
  CircleCheck,
  Copy,
  FileCode2,
  FileText,
  GitBranch,
  GitPullRequest,
  LoaderCircle,
  Search,
  Terminal,
} from "lucide-react";
import { useState, type ComponentType } from "react";
import { Highlight, Prism, type PrismTheme } from "prism-react-renderer";
import { MarkdownContent } from "../../components/MarkdownContent";
import { useI18n, type MessageKey } from "../../i18n";
import { getText } from "../../lib/product-api";
import { AgentRunDiagnostics } from "./AgentRunDiagnostics";
import { JobWaitCard } from "./JobWaitCard";
import { QuestionCard } from "./QuestionCard";
import { isWaitingJobStatus, isWaitingRunStatus } from "./run-status";
import { formatMessageTime, formatMessageTimeFull } from "./message-time";
import type {
  AgentProcessStep,
  AgentRunStatus,
  AgentTimelineNode,
  AgentToolArgsDisplay,
  AgentToolEditDiff,
  AgentToolResultPreview,
  AgentUsageSegment,
  BackgroundJob,
  ChatMessage,
} from "../../types";

/** 属于某条 run 的出口动作，由 AppShell 判定后投给对应的那条消息。 */
export type AgentRunAction = {
  kind: "retry" | "abandon";
  onAct: () => void;
};

type AgentTranscriptMessageProps = {
  message: ChatMessage;
  reasoningTitle: string;
  reasoningLiveLabel: string;
  runActions?: AgentRunAction[];
  onQuestionAnswered?: (runId: string) => void;
  onJobWaitDetached?: (runId: string) => void;
  onStopWaitingJob?: () => void;
  onOpenJobs?: () => void;
  onOpenDiffs?: () => void;
  liveJobsById?: ReadonlyMap<string, BackgroundJob>;
  /** 该消息在转录里的下标：左侧时间线靠它定位跳转锚点。 */
  anchorIndex?: number;
};

/**
 * One turn rendered as document flow: no bubble, no avatar, no author row.
 * Alignment alone separates the two speakers — the user's message is a small
 * right-aligned block, the agent's answer sits directly on the panel.
 */
export function AgentTranscriptMessage({
  message,
  reasoningTitle,
  reasoningLiveLabel,
  runActions,
  onQuestionAnswered,
  onJobWaitDetached,
  onStopWaitingJob,
  onOpenJobs,
  onOpenDiffs,
  liveJobsById,
  anchorIndex,
}: AgentTranscriptMessageProps) {
  const { t } = useI18n();
  const isAgent = message.role === "agent";
  const nodes = timelineNodes(message);
  const timeLabel = formatMessageTime(message.at);
  const timeFull = formatMessageTimeFull(message.at);

  return (
    <div
      className={`message ${message.role} ${message.streaming ? "is-streaming" : ""}`}
      data-chat-index={anchorIndex}
    >
      {!isAgent && message.attachments && message.attachments.length > 0 && (
        <div className="message-attachments">
          {message.attachments.map((attachment) => (
            <span
              className="message-attachment"
              key={attachment.attachment_id}
              title={attachment.attachment_id}
            >
              <FileText size={12} />
              <span>{attachment.original_name ?? attachment.attachment_id}</span>
            </span>
          ))}
        </div>
      )}
      <div className="message-body">
        {isAgent && nodes.length > 0 ? (
          <div className="agent-timeline">
            {nodes.map((node, index) => (
              <TimelineNode
                key={`${node.kind}-${index}`}
                node={node}
                // 只有时间线末尾的思考块还在接收 delta；已结束的思考段即使 run 没跑完
                // 也不该再挂"思考中…"和末行预览（实测：思考结束后标签一直亮到 run 终态）。
                streaming={Boolean(message.streaming) && index === nodes.length - 1}
                reasoningTitle={reasoningTitle}
                reasoningLiveLabel={reasoningLiveLabel}
              />
            ))}
          </div>
        ) : isAgent ? (
          <MarkdownContent content={message.text} />
        ) : (
          <p>{message.text}</p>
        )}
      </div>
      {isAgent && message.action === "open_diff" && onOpenDiffs && (
        <div className="message-action-row">
          <button type="button" className="inline-settings-jump" onClick={onOpenDiffs}>
            <GitPullRequest size={12} /> {t("diff.reviewAction")}
          </button>
        </div>
      )}
      {message.meta && <small className="message-meta">{message.meta}</small>}
      {/* 提问时刻：贴着用户那一小块（右对齐），回答时刻跟着 run 的脚注走 */}
      {!isAgent && timeLabel && (
        <small className="message-time" title={timeFull ?? undefined}>{timeLabel}</small>
      )}
      {isAgent && message.runId && (
        <>
          {!message.streaming && (
            <AgentRunFootnote
              runId={message.runId}
              status={message.runStatus}
              at={message.at}
              usageSegments={message.usageSegments}
              runActions={runActions}
            />
          )}
          {isAwaitingUserAnswer(message.runStatus) && (
            <QuestionCard runId={message.runId} onAnswered={onQuestionAnswered} />
          )}
          {isWaitingJobStatus(message.runStatus) && message.waitingJob && (
            <JobWaitCard
              runId={message.runId}
              waitingJob={message.waitingJob}
              liveJob={liveJobsById?.get(message.waitingJob.job_id)}
              onDetached={onJobWaitDetached}
              onStop={onStopWaitingJob}
              onOpenJobs={onOpenJobs}
            />
          )}
        </>
      )}
    </div>
  );
}

/**
 * The quiet line a run ends on: what happened to it, what it cost, and the exits
 * it promised. Exported because a run with no transcript message of its own still
 * needs somewhere to put its exits.
 */
export function AgentRunFootnote({
  runId,
  status,
  at,
  usageSegments,
  runActions,
}: {
  runId: string;
  status?: AgentRunStatus;
  /** 这条 run 定局的时刻。 */
  at?: string;
  usageSegments?: AgentUsageSegment[];
  runActions?: AgentRunAction[];
}) {
  const timeLabel = formatMessageTime(at);
  const timeFull = formatMessageTimeFull(at);
  return (
    <div className="message-footnote" data-testid="agent-footnote">
      {timeLabel && <span className="footnote-time" title={timeFull ?? undefined}>{timeLabel}</span>}
      <RunStatusWord status={status} />
      <AgentRunDiagnostics runId={runId} usageSegments={usageSegments} />
      <RunActions actions={runActions} />
    </div>
  );
}

/** 终态才出状态词；进行中的态由活动条和 composer 的槽位表达，不在脚注里重复。 */
const RUN_STATUS_WORD: Partial<Record<AgentRunStatus, MessageKey>> = {
  succeeded: "chat.runStatus.succeeded",
  failed: "chat.runStatus.failed",
  unfinished: "chat.runStatus.unfinished",
  cancelled: "chat.runStatus.cancelled",
  rejected: "chat.runStatus.rejected",
  waiting_confirmation: "chat.runStatus.waiting",
  waiting_approval: "chat.runStatus.waiting",
  waiting_job: "chat.runStatus.waitingJob",
};

function RunStatusWord({ status }: { status: AgentRunStatus | undefined }) {
  const { t } = useI18n();
  const key = status ? RUN_STATUS_WORD[status] : undefined;
  if (!key) return null;
  return <span className={`footnote-status is-${status}`}>{t(key)}</span>;
}

function RunActions({ actions }: { actions?: AgentRunAction[] }) {
  const { t } = useI18n();
  if (!actions || actions.length === 0) return null;
  return (
    <>
      {actions.map((action) => (
        <button
          className="footnote-action"
          key={action.kind}
          type="button"
          title={action.kind === "retry" ? t("chat.retryHint") : t("chat.abandonHint")}
          onClick={action.onAct}
        >
          {action.kind === "retry" ? t("chat.retry") : t("chat.abandon")}
        </button>
      ))}
    </>
  );
}

/** 只有等待用户回应的 run 才需要问题卡；历史消息不挂载，避免每个气泡都轮询 /question。 */
function isAwaitingUserAnswer(status: AgentRunStatus | undefined): boolean {
  return isWaitingRunStatus(status);
}

function timelineNodes(message: ChatMessage): AgentTimelineNode[] {
  if (message.timeline && message.timeline.length > 0) return message.timeline;
  // Legacy fallback: rebuild nodes from persisted process steps, reusing the
  // bounded display projections when the durable events carry them.
  const nodes: AgentTimelineNode[] = [];
  // 思考在直播里排在这轮工具之前（开场思考），恢复时也放开头——否则一屏工具行
  // 会把思考块顶到看不见的地方。
  if (message.reasoning) nodes.push({ kind: "thinking", text: message.reasoning });
  const toolIndexByCall = new Map<string, number>();
  for (const step of message.process ?? []) {
    if (step.type === "tool_started" || step.type === "tool_completed" || step.type === "tool_failed") {
      const data = (step.data ?? {}) as Record<string, unknown>;
      const callId = String(data.tool_call_id ?? "");
      const existing = callId ? toolIndexByCall.get(callId) : undefined;
      if (existing !== undefined) {
        // 完成/失败折进同一张卡（直播路径的同一语义）：不折的话恢复出来的工具行
        // 是直播的两倍（实测一条 run 115 次调用渲染成 230 行）。
        const previous = nodes[existing];
        if (previous.kind === "tool") {
          nodes[existing] = {
            ...previous,
            phase: step.phase,
            summary: step.message || previous.summary,
            step,
            resultPreview: readResultPreview(step.data),
          };
        }
        continue;
      }
      if (callId) toolIndexByCall.set(callId, nodes.length);
      nodes.push({
        kind: "tool",
        phase: step.phase,
        toolName: String(data.tool_name ?? "tool"),
        summary: step.message,
        step,
        argsDisplay: readArgsDisplay(step.data),
        resultPreview: readResultPreview(step.data),
        editDiff: readEditDiff(step.data),
      });
    } else {
      nodes.push({
        kind: "status",
        tone: step.phase === "failed" || step.phase === "cancelled" ? "danger" : "info",
        label: step.message || step.type.replaceAll("_", " "),
        step,
      });
    }
  }
  if (message.text) nodes.push({ kind: "text", text: message.text });
  return nodes;
}

type TimelineNodeProps = {
  node: AgentTimelineNode;
  streaming: boolean;
  reasoningTitle: string;
  reasoningLiveLabel: string;
};

function TimelineNode({ node, streaming, reasoningTitle, reasoningLiveLabel }: TimelineNodeProps) {
  switch (node.kind) {
    case "context":
      return (
        <div className="agent-timeline-node context">
          <FileText size={12} />
          <span className="at-label">{node.label}{node.detail ? ` · ${node.detail}` : ""}</span>
        </div>
      );
    case "thinking":
      return (
        <ThinkingNode
          text={node.text}
          streaming={streaming}
          title={reasoningTitle}
          live={reasoningLiveLabel}
        />
      );
    case "tool":
      return <ToolCard node={node} />;
    case "status":
      return (
        <div className={`agent-timeline-node tone-${node.tone}${node.details?.length ? " has-details" : ""}`}>
          <div className="agent-timeline-status-head">
            {node.glyph === "document" ? <FileText size={12} /> : <span className="at-dot" />}
            <span className="at-label">{node.label}</span>
          </div>
          {node.details && node.details.length > 0 && (
            <ul className="agent-timeline-details">
              {node.details.map((detail, idx) => (
                <li key={`${idx}-${detail}`}>{detail}</li>
              ))}
            </ul>
          )}
        </div>
      );
    case "text":
      return (
        <div className="agent-timeline-text">
          <MarkdownContent content={node.text} />
        </div>
      );
  }
}

/**
 * Reasoning has two shapes. While it streams it is a dim run of the newest lines
 * laid straight on the panel — no card, no disclosure widget. Once it settles it
 * collapses to one preview line that opens on demand.
 */
function ThinkingNode({
  text,
  streaming,
  title,
  live,
}: {
  text: string;
  streaming: boolean;
  title: string;
  live: string;
}) {
  const [expanded, setExpanded] = useState(false);
  if (streaming) {
    return (
      <div className="agent-think is-live">
        <span className="agent-think-label">{live}</span>
        <div className="agent-think-stream">{tailLines(text, 6)}</div>
      </div>
    );
  }
  const preview = thinkingPreview(text);
  return (
    <details
      className="agent-think"
      open={expanded}
    >
      <summary
        onClick={(event) => {
          event.preventDefault();
          setExpanded((open) => !open);
        }}
      >
        <ChevronRight size={12} className="at-chevron" />
        <span>{title}</span>
        {preview && <span className="agent-think-preview">{preview}</span>}
      </summary>
      {expanded && <div className="agent-think-body">{text}</div>}
    </details>
  );
}

/** 直播只留最近几行：思考可以流，但不能把答案顶出屏幕。 */
function tailLines(text: string, max: number): string {
  const collected: string[] = [];
  let end = text.length;
  while (end > 0 && collected.length < max) {
    const nl = text.lastIndexOf("\n", end - 1);
    const segment = text.slice(nl + 1, end);
    if (segment.trim().length > 0) {
      collected.push(segment);
    }
    end = nl;
  }
  return collected.reverse().join("\n");
}

function thinkingPreview(text: string): string {
  let start = 0;
  while (start < text.length) {
    const nl = text.indexOf("\n", start);
    const end = nl === -1 ? text.length : nl;
    const trimmed = text.slice(start, end).trim();
    if (trimmed.length > 0) {
      return trimmed.length > 100 ? `${trimmed.slice(0, 100)}…` : trimmed;
    }
    if (nl === -1) break;
    start = nl + 1;
  }
  return "";
}

type ToolCardBodyProps = {
  node: Extract<AgentTimelineNode, { kind: "tool" }>;
  args?: AgentToolArgsDisplay;
  preview?: AgentToolResultPreview;
  legacy: string | null;
};

/** One card = one entry: label, icon and body come from the same place, so
 *  adding a card type cannot leave the three lookups disagreeing. */
type ToolCardSpec = {
  label: string;
  icon: ComponentType<{ size: number }>;
  Body: ComponentType<ToolCardBodyProps>;
};

const TOOL_CARDS: Record<string, ToolCardSpec> = {
  run_powershell: { label: "Pwsh", icon: Terminal, Body: PwshCard },
  read_file: { label: "Read", icon: FileCode2, Body: ReadCard },
  // Retired tool (2026-09-22): retained only so historical transcripts still
  // render readably. Not in the current agent whitelist.
  read_wiki_page: { label: "Read", icon: FileCode2, Body: ReadCard },
  grep: { label: "Grep", icon: Search, Body: SearchCard },
  glob: { label: "Glob", icon: Search, Body: SearchCard },
  // Retired tool (2026-09-21): retained only so historical transcripts still
  // render readably. Not in the current agent whitelist.
  ls: { label: "LS", icon: Search, Body: SearchCard },
  // Retired tool (2026-09-22): retained only so historical transcripts still render.
  search_wiki: { label: "Search", icon: Search, Body: SearchCard },

  write_file: { label: "Write", icon: FileText, Body: GenericCard },
  edit_file: { label: "Edit", icon: FileCode2, Body: EditCard },
  delete_file: { label: "Delete", icon: FileText, Body: GenericCard },
  rename_file: { label: "Rename", icon: FileText, Body: GenericCard },
  git: { label: "Git", icon: GitBranch, Body: GitCard },
  lint_knowledge_base: { label: "Lint", icon: CircleCheck, Body: LintCard },
  read_attachment: { label: "Attachment", icon: FileText, Body: AttachmentCard },
  promote_attachment: { label: "Promote", icon: FileText, Body: AttachmentCard },
  // Retired tool: retained only so historical transcripts still render readably.
  ingest_sources: { label: "Legacy ingest", icon: FileText, Body: GenericCard },
  ask_user_question: { label: "Ask", icon: FileText, Body: GenericCard },
  // Retired tool (2026-09-22): retained only so historical transcripts still render.
  get_project_status: { label: "Status", icon: FileText, Body: GenericCard },
};

/** 未登记的工具 fail-open：报出自己的名字，走通用卡身，绝不因为不认识而消失。 */
function toolCardSpec(toolName: string): ToolCardSpec {
  return TOOL_CARDS[toolName] ?? { label: toolName, icon: FileText, Body: GenericCard };
}

/** Tool node as a collapsible card: header line + type-specific body. */
function ToolCard({ node }: { node: Extract<AgentTimelineNode, { kind: "tool" }> }) {
  const [open, setOpen] = useState(false);
  const args = node.argsDisplay;
  const preview = node.resultPreview;
  const { label, icon: Icon, Body } = toolCardSpec(node.toolName);
  const title = args?.title || toolLabel(node.summary, node.toolName);
  const legacyDetail = !args && !preview ? toolDetail(node.step) : null;

  return (
    <div className={`agent-timeline-card tool ${node.phase}`}>
      <button
        className="at-card-head"
        type="button"
        aria-expanded={open}
        onClick={() => setOpen((value) => !value)}
      >
        <Icon size={12} />
        <span className="at-kind">{label}</span>
        {title && <span className="at-label">{title}</span>}
        <span className="at-status">
          {node.phase === "failed"
            ? <CircleAlert size={12} />
            : node.phase === "completed"
              ? <CircleCheck size={12} />
              : <LoaderCircle size={12} className="spin" />}
        </span>
      </button>
      {open && (
        <div className="at-card-body">
          <Body node={node} args={args} preview={preview} legacy={legacyDetail} />
        </div>
      )}
    </div>
  );
}

function PwshCard({ args, preview, legacy }: ToolCardBodyProps) {
  return <PwshBody args={args} preview={preview} legacy={legacy} />;
}

function ReadCard({ args, preview, legacy }: ToolCardBodyProps) {
  return <ReadBody args={args} preview={preview} legacy={legacy} />;
}

function GenericCard({ node, preview, legacy }: ToolCardBodyProps) {
  return (
    <GenericBody
      preview={preview}
      legacy={legacy}
      summary={node.summary}
      toolName={node.toolName}
    />
  );
}

/** 搜索类工具在通用卡身之外多一行命中数。 */
function SearchCard({ node, preview, legacy }: ToolCardBodyProps) {
  const { t } = useI18n();
  const count = preview && typeof preview.count === "number" ? preview.count : null;
  return (
    <>
      <GenericBody
        preview={preview}
        legacy={legacy}
        summary={node.summary}
        toolName={node.toolName}
      />
      {count !== null && (
        <div className="at-preview-meta">
          {t("chat.toolResultCount").replace("{count}", String(count))}
        </div>
      )}
    </>
  );
}

/** edit_file：真行级 diff（有界投影），旧/新行号 + +/- 标记。 */
function EditCard({ node, preview, legacy }: ToolCardBodyProps) {
  const { t } = useI18n();
  const diff = node.editDiff;
  if (!diff) {
    return (
      <GenericBody
        preview={preview}
        legacy={legacy}
        summary={node.summary}
        toolName={node.toolName}
      />
    );
  }
  const path = typeof node.argsDisplay?.path === "string" ? node.argsDisplay.path : null;
  return (
    <>
      <div className="at-code-frame">
        {path && (
          <div className="at-file-head">
            <span className="at-file-path">{path}</span>
            <span className="at-file-lang">−{diff.removed} / +{diff.added}</span>
          </div>
        )}
        <div className="at-diff">
          {diff.lines.map((line, index) => (
            <div className={`at-diff-line ${line.kind}`} key={`${line.kind}-${index}`}>
              <span className="at-diff-no">{line.old_no ?? ""}</span>
              <span className="at-diff-no">{line.new_no ?? ""}</span>
              <span className="at-diff-mark">{DIFF_MARKS[line.kind]}</span>
              <span className="at-diff-text">
                {line.kind === "gap"
                  ? t("chat.toolRestLines").replace("{count}", String(line.count ?? 0))
                  : line.text}
              </span>
            </div>
          ))}
        </div>
        {diff.truncated && (
          <div className="at-preview-meta">{t("chat.toolDiffTruncated")}</div>
        )}
      </div>
      {preview && <PreviewBlock preview={preview} language="plaintext" />}
    </>
  );
}

const DIFF_MARKS: Record<string, string> = {
  added: "+",
  removed: "−",
  context: " ",
  gap: "⋯",
};

/** git：把子命令与路径参数还原成一行可读命令，输出仍走有界预览。 */
function GitCard({ args, preview, legacy }: ToolCardBodyProps) {
  const tokens = Array.isArray(args?.args) ? args?.args ?? [] : [];
  const command = tokens.length > 0 ? `git ${tokens.join(" ")}` : null;
  return (
    <>
      {command && (
        <div className="at-code-frame">
          <CodeBlock code={command} language="plaintext" numbered={false} />
          <CopyButton text={command} />
        </div>
      )}
      {preview && <PreviewBlock preview={preview} language="plaintext" />}
      {!preview && legacy && <pre className="at-detail">{legacy}</pre>}
    </>
  );
}

/** lint_knowledge_base：报告本体总是被截断，所以结论走后端单独摘出的 summary。 */
function LintCard({ preview, legacy }: ToolCardBodyProps) {
  const summary = preview?.summary;
  return (
    <>
      {summary && (
        <div className="at-lint-summary">
          <span className={`at-lint-status is-${summary.status}`}>{summary.status}</span>
          <span className="at-preview-meta">
            {summary.page_count} pages · {summary.error_count} errors ·{" "}
            {summary.warning_count} warnings
          </span>
        </div>
      )}
      {preview && <PreviewBlock preview={preview} language={summary ? "json" : "plaintext"} />}
      {!preview && legacy && <pre className="at-detail">{legacy}</pre>}
    </>
  );
}

/** 附件读写：报出附件标识与晋升目标，正文走有界预览。 */
function AttachmentCard({ node, args, preview, legacy }: ToolCardBodyProps) {
  const attachmentId = typeof args?.attachment_id === "string" ? args.attachment_id : null;
  const sourceType = typeof args?.source_type === "string" ? args.source_type : null;
  return (
    <>
      {(attachmentId || sourceType) && (
        <div className="at-file-head">
          <span className="at-file-path">{attachmentId ?? node.toolName}</span>
          {sourceType && <span className="at-file-lang">{sourceType}</span>}
        </div>
      )}
      {preview && <PreviewBlock preview={preview} language="plaintext" />}
      {!preview && legacy && <pre className="at-detail">{legacy}</pre>}
    </>
  );
}

function PwshBody({
  args,
  preview,
  legacy,
}: {
  args?: AgentToolArgsDisplay;
  preview?: AgentToolResultPreview;
  legacy: string | null;
}) {
  const command = typeof args?.command === "string" ? args.command : null;
  return (
    <>
      {command && (
        <div className="at-code-frame">
          <CodeBlock code={command} language="plaintext" numbered={false} />
          <CopyButton text={command} />
        </div>
      )}
      {preview && <PreviewBlock preview={preview} language="plaintext" />}
      {!preview && legacy && <pre className="at-detail">{legacy}</pre>}
    </>
  );
}

const EXT_LANG: Record<string, string> = {
  md: "markdown",
  markdown: "markdown",
  json: "json",
  yml: "yaml",
  yaml: "yaml",
  py: "python",
  ts: "typescript",
  tsx: "tsx",
  js: "javascript",
  jsx: "jsx",
  css: "css",
  html: "markup",
  xml: "markup",
  sql: "sql",
  go: "go",
  rs: "rust",
};

function fileLanguage(path: string): string {
  const ext = path.split(".").pop()?.toLowerCase() ?? "";
  return EXT_LANG[ext] ?? "plaintext";
}

function ReadBody({
  args,
  preview,
  legacy,
}: {
  args?: AgentToolArgsDisplay;
  preview?: AgentToolResultPreview;
  legacy: string | null;
}) {
  const { t } = useI18n();
  const path = typeof args?.path === "string" ? args.path : null;
  const language = path ? fileLanguage(path) : "plaintext";
  const [full, setFull] = useState<{ status: "idle" | "loading" | "ready" | "error"; text: string }>({
    status: "idle",
    text: "",
  });

  async function loadFull() {
    if (!path) return;
    setFull({ status: "loading", text: "" });
    try {
      const text = await getText(`/api/workspace/file?path=${encodeURIComponent(path)}`);
      setFull({ status: "ready", text });
    } catch {
      setFull({ status: "error", text: "" });
    }
  }

  const hiddenLines = preview
    ? Math.max(0, (preview.total_lines ?? 0) - countPreviewLines(preview))
    : 0;

  return (
    <>
      {preview && full.status !== "ready" && (
        <div className="at-code-frame">
          {path && (
            <div className="at-file-head">
              <span className="at-file-path">{path}</span>
              <span className="at-file-lang">{path.split(".").pop() ?? "txt"}</span>
              <CopyButton text={preview.head + (preview.tail ? `\n…\n${preview.tail}` : "")} />
            </div>
          )}
          <PreviewBlock preview={preview} language={language} numbered />
          {preview.truncated && hiddenLines > 0 && (
            <button className="at-more" type="button" onClick={() => void loadFull()} disabled={full.status === "loading"}>
              {full.status === "loading" ? t("chat.toolLoading") : t("chat.toolRestLines").replace("{count}", String(hiddenLines))}
            </button>
          )}
          {full.status === "error" && <div className="at-preview-meta">{t("chat.toolLoadFailed")}</div>}
        </div>
      )}
      {preview && full.status === "ready" && (
        <div className="at-code-frame">
          {path && (
            <div className="at-file-head">
              <span className="at-file-path">{path}</span>
              <span className="at-file-lang">{path.split(".").pop() ?? "txt"}</span>
              <CopyButton text={full.text} />
            </div>
          )}
          <CodeBlock code={capFullText(full.text)} language={language} numbered />
        </div>
      )}
      {!preview && legacy && <pre className="at-detail">{legacy}</pre>}
    </>
  );
}

function capFullText(text: string): string {
  const lines = text.split("\n");
  if (lines.length <= 4_000) return text;
  return `${lines.slice(0, 4_000).join("\n")}\n…`;
}

function GenericBody({
  preview,
  legacy,
  summary,
  toolName,
}: {
  preview?: AgentToolResultPreview;
  legacy: string | null;
  summary: string;
  toolName: string;
}) {
  return (
    <>
      {legacy && <pre className="at-detail">{legacy}</pre>}
      {preview && <PreviewBlock preview={preview} language="plaintext" />}
      {!preview && !legacy && <pre className="at-detail">{toolLabel(summary, toolName)}</pre>}
    </>
  );
}

function countPreviewLines(preview: AgentToolResultPreview): number {
  const head = preview.head ? preview.head.split("\n").length : 0;
  const tail = preview.tail ? preview.tail.split("\n").length : 0;
  return head + tail;
}

function PreviewBlock({
  preview,
  language,
  numbered = false,
}: {
  preview: AgentToolResultPreview;
  language: string;
  numbered?: boolean;
}) {
  const { t } = useI18n();
  const tailStart = Math.max(1, (preview.total_lines ?? 0) - (preview.tail ? preview.tail.split("\n").length : 0) + 1);
  return (
    <div className={`at-preview ${preview.kind === "error" ? "is-error" : ""}`}>
      {preview.head && <CodeBlock code={preview.head} language={language} numbered={numbered} />}
      {preview.truncated && (
        <div className="at-preview-gap">{numbered ? t("chat.toolRestLines").replace("{count}", "…") : "…"}</div>
      )}
      {preview.tail && (
        <CodeBlock code={preview.tail} language={language} numbered={numbered} startLine={tailStart} />
      )}
    </div>
  );
}

/** CSS-variable prism theme so token colors follow the app theme in styles.css. */
const CARD_THEME: PrismTheme = {
  plain: { color: "var(--code-plain)", backgroundColor: "transparent" },
  styles: [
    { types: ["comment", "prolog", "doctype", "cdata"], style: { color: "var(--code-comment)" } },
    { types: ["punctuation"], style: { color: "var(--code-punctuation)" } },
    { types: ["property", "tag", "boolean", "number", "constant", "symbol"], style: { color: "var(--code-number)" } },
    { types: ["selector"], style: { color: "var(--code-keyword)" } },
    { types: ["attr-name"], style: { color: "var(--code-function)" } },
    { types: ["string", "char", "builtin", "inserted"], style: { color: "var(--code-string)" } },
    { types: ["operator", "entity", "url"], style: { color: "var(--code-punctuation)" } },
    { types: ["keyword"], style: { color: "var(--code-keyword)" } },
    { types: ["atrule", "function", "class-name"], style: { color: "var(--code-function)" } },
    { types: ["regex", "important"], style: { color: "var(--code-string)" } },
    { types: ["deleted"], style: { color: "var(--code-keyword)" } },
  ],
};

function CodeBlock({
  code,
  language,
  numbered,
  startLine = 1,
}: {
  code: string;
  language: string;
  numbered: boolean;
  startLine?: number;
}) {
  const safeLanguage = Prism.languages[language] ? language : "plaintext";
  return (
    <Highlight code={code} language={safeLanguage} theme={CARD_THEME}>
      {({ className, style, tokens, getLineProps, getTokenProps }) => (
        <pre className={`at-code ${className}`} style={style}>
          {tokens.map((line, index) => {
            const lineProps = getLineProps({ line });
            return (
              <div key={index} {...lineProps} className={`at-code-line ${lineProps.className ?? ""}`}>
                {numbered && <span className="at-code-no">{startLine + index}</span>}
                <span className="at-code-text">
                  {line.map((token, key) => <span key={key} {...getTokenProps({ token })} />)}
                </span>
              </div>
            );
          })}
        </pre>
      )}
    </Highlight>
  );
}

function CopyButton({ text }: { text: string }) {
  const { t } = useI18n();
  const [copied, setCopied] = useState(false);

  async function copy() {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 1_500);
    } catch {
      // Clipboard may be unavailable (insecure context / jsdom); stay silent.
    }
  }

  return (
    <button className="at-copy" type="button" onClick={() => void copy()}>
      {copied ? <Check size={11} /> : <Copy size={11} />}
      <span>{copied ? t("chat.copied") : t("chat.copy")}</span>
    </button>
  );
}

function toolLabel(summary: string, toolName: string): string {
  const escaped = escapeRegExp(toolName);
  return summary.replace(new RegExp(`^${escaped}\\s*(?:·|→|-)?\\s*`), "") || summary;
}

function escapeRegExp(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function readArgsDisplay(data: Record<string, unknown>): AgentToolArgsDisplay | undefined {
  const value = (data as { args_display?: unknown }).args_display;
  return value && typeof value === "object" ? value as AgentToolArgsDisplay : undefined;
}

function readResultPreview(data: Record<string, unknown>): AgentToolResultPreview | undefined {
  const value = (data as { result_preview?: unknown }).result_preview;
  return value && typeof value === "object" ? value as AgentToolResultPreview : undefined;
}

function readEditDiff(data: Record<string, unknown>): AgentToolEditDiff | undefined {
  const value = (data as { edit_diff_display?: unknown }).edit_diff_display;
  return value && typeof value === "object" ? value as AgentToolEditDiff : undefined;
}

function toolDetail(step: AgentProcessStep): string | null {
  const lines: string[] = [];
  const labelArgs = (step.data as Record<string, unknown>).label_args;
  if (labelArgs && typeof labelArgs === "object") {
    for (const [key, value] of Object.entries(labelArgs as Record<string, unknown>)) {
      lines.push(`${key}: ${String(value)}`);
    }
  }
  if (step.message) lines.push(step.message);
  return lines.length > 0 ? lines.join("\n") : null;
}
