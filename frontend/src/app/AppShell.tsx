import { lazy, Suspense, useEffect, useMemo, useRef, useState, type MouseEvent } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import {
  ChevronDown,
  ChevronRight,
  Database,
  FileText,
  GitPullRequest,
  Layers,
  Library,
  List,
  MessageSquareText,
  PanelLeft,
  PanelRight,
  Pencil,
  Play,
  RefreshCw,
  CirclePlus,
  Search,
  Send,
  Settings,
  Square,
  Trash2,
  Upload,
  X,
} from "lucide-react";
import { ThemeToggle } from "../components/ThemeToggle";
import { ZoomController } from "../components/ZoomController";
import { BackgroundJobsPanel } from "../components/BackgroundJobsPanel";
import type { SettingsSection } from "../components/SettingsView";
import { useI18n } from "../i18n";
import { apiUrl, isDesktopRuntime, productFetch } from "../runtime";
import { deleteJson, getJson, postJson, ProductApiError } from "../lib/product-api";
import { useBackgroundJobs } from "../lib/use-background-jobs";
import { MarkdownReader, leadingHeading, sameHeadingText } from "../features/wiki/MarkdownReader";
import { useUiStore } from "../stores/ui-store";
import { appendAsyncTask, attachmentReferencesForIds } from "./attachment-upload-queue";
import { CommandPalette } from "../features/search/CommandPalette";
import { ThreadList } from "../features/agent/ThreadList";
import { AgentRunFootnote, AgentTranscriptMessage, type AgentRunAction } from "../features/agent/AgentTranscriptMessage";
import { reduceAgentRunMessages, type AgentRunReducerLabels } from "../features/agent/agent-run-reducer";
import { createAgentEventScheduler, flushesChatImmediately } from "../features/agent/agent-event-scheduler";
import { ChatTimeline } from "../features/agent/ChatTimeline";
import { QuestionCard } from "../features/agent/QuestionCard";
// 终态判定只有一份：unfinished 也是流终态（后端已关 SSE 停在预算上）。漏掉它会让
// 订阅侧无限重连、agentBusy 永不清零，"继续"按钮因此从不出现——看起来就是卡死。
import { isSettledRunStatus, isWaitingJobStatus, isWaitingRunStatus, terminalAgentStatuses } from "../features/agent/run-status";
import { composerActionFor } from "../features/agent/composer-action";
import { ModelSwitcher } from "../features/agent/ModelSwitcher";
import { ContextUsage } from "../features/agent/ContextUsage";
import { SearchWorkspace } from "../features/discovery/FeatureWorkspaces";
import { WorkspaceFileBrowser, type WorkspaceTreeEntry } from "../features/workspace/WorkspaceFileBrowser";
import { WorkspaceFileViewer } from "../features/workspace/WorkspaceFileViewer";
import { DiffBrowser } from "../features/diff/DiffBrowser";

const SettingsView = lazy(() => import("../components/SettingsView").then((module) => ({
  default: module.SettingsView,
})));
import type {
  AgentEvent,
  AgentEventType,
  AgentAnswer,
  AgentAttachmentReference,
  AgentMessage,
  AgentProcessStep,
  AgentRun,
  AgentRunStatus,
  AgentThreadEntry,
  AgentTimelineNode,
  AttachmentRecord,
  BackgroundJob,
  ChatMessage,
  Page,
  PageDetail,
  SearchResult,
} from "../types";

type ResizeSide = "left" | "right";

// SSE 订阅表：EventSource 只把注册过名字的事件派发给监听器，漏一个类型就等于
// 直播路径静默丢事件（回放路径读 /events 全量，不受这张表影响）。
// 与 types.ts 的 AgentEventType 联合由 AppShell.event-contract.test.ts 锁定一致。
export const agentEventTypes: AgentEventType[] = [
  "run_status",
  "message_delta",
  "reasoning_delta",
  "final_response",
  "tool_started",
  "tool_completed",
  "tool_failed",
  "subagent_started",
  "subagent_completed",
  "progress",
  "context_compaction_started",
  "context_compaction_completed",
  "task_confirmation_required",
  "job_wait_started",
  "background_job_updated",
  "review_required",
  "changeset_ready",
  "verification",
  "usage_updated",
  "error",
];

/** 暂停态 run：恢复会话时必须把事件流渲染回聊天，否则刷新后回答与问题卡会一起消失。
 *  注意 unfinished 同时属于"暂停"和"终态"：终态指 SSE 已结束（不再自动重连、
 *  busy 清零），暂停指用户可点"继续"恢复——两者不矛盾。 */
const pausedAgentStatuses = new Set<AgentRunStatus>([
  "waiting_confirmation",
  "waiting_approval",
  "unfinished",
]);

/** 判定"仍停在底部"的容差（px）：留一点余量，流式把内容顶上去几像素不该算离开。 */
const CHAT_BOTTOM_THRESHOLD_PX = 48;

/** 镜像后端 `CHECKPOINT_MISSING_CODE`：续跑被**永久**拒绝，载体里没有该 run 的图状态。
 *  同一个端点的门禁冲突 409 是可重试拒绝，两者必须分流——按文案分流会在文案本地化时
 *  静默失效，所以后端把码放进了 `detail`。 */
const checkpointMissingCode = "checkpoint_missing";
function agentRunStorageKey(contextKey: string) {
  return `cellwiki.agent.active_run_id.${contextKey}`;
}

function historyMessageToChatMessage(message: AgentMessage): ChatMessage {
  const data = message.data as Partial<AgentAnswer> & {
    process?: AgentProcessStep[];
    attachments?: unknown;
    reasoning?: unknown;
  };
  const attachments = Array.isArray(data.attachments)
    ? data.attachments.flatMap((item): AgentAttachmentReference[] => {
      if (!item || typeof item !== "object") return [];
      const candidate = item as Record<string, unknown>;
      if (typeof candidate.attachment_id !== "string") return [];
      return [{
        attachment_id: candidate.attachment_id,
        original_name: typeof candidate.original_name === "string" ? candidate.original_name : undefined,
        media_type: typeof candidate.media_type === "string" ? candidate.media_type : undefined,
        content_hash: typeof candidate.content_hash === "string" ? candidate.content_hash : undefined,
        size_bytes: typeof candidate.size_bytes === "number" ? candidate.size_bytes : undefined,
      }];
    })
    : [];
  const verificationLevel = data.verification_level ?? "unvalidated";
  const knowledgeScope = data.knowledge_scope ?? "unvalidated";
  const confidence = knowledgeScope === "general"
    ? undefined
    : verificationLevel === "unvalidated"
      ? (data.confidence ? "low" : undefined)
      : data.confidence;
  return {
    role: message.role === "assistant" ? "agent" : "user",
    text: message.content,
    attachments: attachments.length > 0 ? attachments : undefined,
    citations: data.citations ?? [],
    confidence,
    declaredConfidence: data.declared_confidence,
    verificationLevel,
    knowledgeScope,
    validationIssues: data.validation_issues ?? [],
    missingEvidence: data.missing_evidence ?? [],
    process: Array.isArray(data.process) ? data.process : undefined,
    // 历史 run 的思考随消息落库；恢复时照读，思考块才不会只剩最新一条 run 有。
    reasoning: typeof data.reasoning === "string" && data.reasoning ? data.reasoning : undefined,
    runId: message.run_id,
    // 落库时间就是"提问时刻"：用户行在 run 建立时写，assistant 行在 run 定局时写。
    at: message.created_at,
  };
}

/**
 * Whether the cached view still covers every run the server has persisted.
 *
 * 恢复时缓存是"最新视图"，但一次失败的历史加载会让它只剩欢迎语和此后几轮；这种
 * 残缺缓存一旦被当成权威，早先的轮次在本次会话里就再也显示不出来。缺 run 即不覆盖。
 */
/**
 * 视图是否已经"全量重建过且服务端没新东西"：缓存里的这条会话已经按事件重建到
 * ``replayedRunId``，且服务端最新 run 就是它、并且已经定局——此时切回该会话可以
 * 直接用缓存（不拉几十 MB 的事件流）。定局是硬条件：未定局的 run 还会长出新事件。
 */
export function threadViewIsCurrent(
  replayedRunId: string | undefined,
  latestRun: Pick<AgentRun, "run_id" | "status"> | undefined,
): boolean {
  if (!replayedRunId || !latestRun) return false;
  return replayedRunId === latestRun.run_id && isSettledRunStatus(latestRun.status);
}

export function cacheCoversDurableHistory(
  messages: ChatMessage[],
  history: AgentMessage[],
): boolean {
  const coveredRuns = new Set(
    messages.flatMap((message) => (message.runId ? [message.runId] : [])),
  );
  return history.every((message) => !message.run_id || coveredRuns.has(message.run_id));
}

const emptyPageDetail: PageDetail = { page_id: "", frontmatter: {}, markdown: "" };

type WorkspaceData = {
  pages: Page[];
};

async function loadWorkspaceData(): Promise<WorkspaceData> {
  const pages = await getJson<Page[]>("/api/projects/cellwiki/tree");
  return { pages };
}

export type CachedThreadState = {
  messages: ChatMessage[];
  draft: string;
  attachments: AttachmentRecord[];
  runId: string | null;
};

/**
 * 新建会话的乐观占位条目：服务端登记成功后会被同 `thread_id` 的真实条目替换，
 * 因此这里只保证"同一 tick 内可见且只有一条"。
 */
export function seedAgentThreadList(
  current: AgentThreadEntry[] | undefined,
  threadId: string,
  now: string,
): AgentThreadEntry[] {
  return [
    {
      thread_id: threadId,
      title: null,
      created_at: now,
      updated_at: now,
      run_count: 0,
      latest_run_id: null,
      latest_status: null,
    },
    ...(current ?? []).filter((thread) => thread.thread_id !== threadId),
  ];
}

/**
 * 空槽位回收判据。宁可少删不可多删：未知状态（没有本地缓存或注册表条目）一律保留，
 * 有草稿、附件或除欢迎语以外的消息也保留，尤其是首条消息因串行门禁 409 失败的会话。
 */
export function isDisposableEmptyThread(
  cached: CachedThreadState | undefined,
  entry: AgentThreadEntry | undefined,
): boolean {
  if (!cached || !entry) return false;
  if (entry.run_count > 0 || entry.latest_run_id) return false;
  return cached.draft.trim().length === 0
    && cached.attachments.length === 0
    && cached.messages.length <= 1;
}

function clamp(value: number, minimum: number, maximum: number) {
  return Math.min(Math.max(value, minimum), maximum);
}

function fileNameForPage(page: Page) {
  return page.path?.split("/").at(-1) ?? `${page.page_id}.md`;
}

/**
 * "What was injected" detail for the timeline context node: the referenced
 * page (or the bare workspace), attachment names, and the selected-text size.
 * Pure so both the live composer state and a historical run record can feed it.
 */
export function buildRunContextDetail(input: {
  page: { title: string; path?: string | null } | null;
  workspaceLabel: string;
  attachments: string[];
  attachmentsLabel: (count: number) => string;
  selectedText: string | null;
  selectedTextLabel: (chars: number) => string;
}): string {
  const parts: string[] = [];
  if (input.page) {
    parts.push(input.page.path ? `${input.page.title} (${input.page.path})` : input.page.title);
  } else {
    parts.push(input.workspaceLabel);
  }
  if (input.attachments.length > 0) {
    parts.push(`${input.attachmentsLabel(input.attachments.length)}: ${input.attachments.join("、")}`);
  }
  if (input.selectedText) {
    parts.push(input.selectedTextLabel(input.selectedText.length));
  }
  return parts.join(" · ");
}

export function resolveInitialPageId(
  pages: Page[],
  pageRef: { page_id: string } | null,
) {
  if (pageRef?.page_id && pages.some((page) => page.page_id === pageRef.page_id)) {
    return pageRef.page_id;
  }
  return pages[0]?.page_id ?? "";
}

type UrlLocationState = {
  view: "wiki" | "search" | "settings" | null;
  page: string | null;
  file: string | null;
  diff: boolean;
  query: string;
};

function parseUrlLocation(search: string): UrlLocationState {
  const params = new URLSearchParams(search);
  const rawView = params.get("view");
  const view = rawView === "wiki" || rawView === "search" || rawView === "settings" ? rawView : null;
  const page = params.get("page")?.trim() || null;
  const file = params.get("file")?.trim() || null;
  const diff = params.get("diff") === "1";
  const query = params.get("q") ?? "";
  return { view, page, file, diff, query };
}

export function resolveInitialViewFromUrl(loc: UrlLocationState): "wiki" | "search" | "settings" | null {
  if (loc.view) return loc.view;
  if (loc.page || loc.file || loc.diff) return "wiki";
  return null;
}

export function AppShell() {
  const { language, t } = useI18n();
  const initialUrlRef = useRef<UrlLocationState>(
    parseUrlLocation(typeof window !== "undefined" ? window.location.search : ""),
  );
  const initialAgentMessage = useMemo<ChatMessage>(() => ({
    role: "agent",
    text: t("app.initialMessage"),
    meta: t("chat.queryMeta"),
  }), [t]);
  const [pages, setPages] = useState<Page[]>([]);
  const [selectedId, setSelectedId] = useState(
    () => initialUrlRef.current.page ?? useUiStore.getState().composerPageRef?.page_id ?? "",
  );
  const [detail, setDetail] = useState<PageDetail>(emptyPageDetail);
  const [filter, setFilter] = useState("");
  const [workspaceFile, setWorkspaceFile] = useState<WorkspaceTreeEntry | null>(null);
  const [workspaceFileInitialEdit, setWorkspaceFileInitialEdit] = useState(false);
  const [wikiLinkNotice, setWikiLinkNotice] = useState<{ text: string; showDiffAction?: boolean } | null>(null);
  const [searchQuery, setSearchQuery] = useState(() => initialUrlRef.current.query);
  const [isNarrowViewport, setIsNarrowViewport] = useState(() => (
    typeof window !== "undefined" && typeof window.matchMedia === "function"
      ? window.matchMedia("(max-width: 860px)").matches
      : false
  ));
  const [diffPanelOpen, setDiffPanelOpen] = useState(() => initialUrlRef.current.diff);
  const [jobsDrawerOpen, setJobsDrawerOpen] = useState(false);
  const [settingsSection, setSettingsSection] = useState<SettingsSection>("model");
  const [kbMenuOpen, setKbMenuOpen] = useState(false);
  const [kbSwitchError, setKbSwitchError] = useState<string | null>(null);
  const [kbSwitchingName, setKbSwitchingName] = useState<string | null>(null);
  const kbMenuRef = useRef<HTMLDivElement>(null);
  const pendingUrlFileRef = useRef<string | null>(initialUrlRef.current.file);
  const urlSyncInitializedRef = useRef(false);
  const suppressUrlPushRef = useRef(false);
  const [workspaceSwitchGeneration, setWorkspaceSwitchGeneration] = useState(0);
  const backgroundJobs = useBackgroundJobs({ reconnectKey: workspaceSwitchGeneration });
  const liveJobsById = useMemo(
    () => new Map<string, BackgroundJob>(backgroundJobs.jobs.map((job) => [job.job_id, job])),
    [backgroundJobs.jobs],
  );
  const pendingChatEventsRef = useRef<Array<{ threadId: string; event: AgentEvent }>>([]);
  const pendingChatScheduledRef = useRef(false);
  const cancelActiveAgentRunRef = useRef<() => Promise<boolean>>(async () => false);
  // 记录打开 diff 审查前正在查看的页面/文件，关闭时恢复
  const diffReturnRef = useRef<{ workspaceFile: WorkspaceTreeEntry | null; selectedId: string }>({
    workspaceFile: null,
    selectedId: "",
  });
  const [pendingDiffCount, setPendingDiffCount] = useState(0);
  const [treeRefreshSignal, setTreeRefreshSignal] = useState(0);
  const [refreshing, setRefreshing] = useState(false);
  const [messages, setMessages] = useState<ChatMessage[]>([initialAgentMessage]);
  const [draft, setDraft] = useState("");
  const [agentBusy, setAgentBusy] = useState(false);
  const [activeAgentRunId, setActiveAgentRunId] = useState<string | null>(null);
  const [retryableAgentRunId, setRetryableAgentRunId] = useState<string | null>(null);
  const [resumableAgentRunId, setResumableAgentRunId] = useState<string | null>(null);
  const [agentActivity, setAgentActivity] = useState("");
  const [attachments, setAttachments] = useState<AttachmentRecord[]>([]);
  const [workflow, setWorkflow] = useState<{ phase: string; message: string; error?: string }>({ phase: "idle", message: t("workflow.ready") });
  const [attachmentUploadBusy, setAttachmentUploadBusy] = useState(false);
  const [apiOnline, setApiOnline] = useState(false);
  const leftWidth = useUiStore((state) => state.leftWidth);
  const rightWidth = useUiStore((state) => state.rightWidth);
  const explorerOpen = useUiStore((state) => state.explorerOpen);
  const agentOpen = useUiStore((state) => state.agentOpen);
  const setExplorerOpen = useUiStore((state) => state.setExplorerOpen);
  const setAgentOpen = useUiStore((state) => state.setAgentOpen);
  const selectedText = useUiStore((state) => state.selectedText);
  const setSelectedText = useUiStore((state) => state.setSelectedText);
  const setPanelWidth = useUiStore((state) => state.setPanelWidth);
  const activeThreadId = useUiStore((state) => state.activeThreadId);
  const setActiveThreadId = useUiStore((state) => state.setActiveThreadId);
  const composerPageRef = useUiStore((state) => state.composerPageRef);
  const setComposerPageRef = useUiStore((state) => state.setComposerPageRef);
  const activeAttachmentIds = useUiStore((state) => state.activeAttachmentIds);
  const addActiveAttachmentIds = useUiStore((state) => state.addActiveAttachmentIds);
  const removeActiveAttachmentId = useUiStore((state) => state.removeActiveAttachmentId);
  const clearActiveAttachments = useUiStore((state) => state.clearActiveAttachments);
  const removeLastComposerReference = useUiStore((state) => state.removeLastComposerReference);
  const activeView = useUiStore((state) => state.activeView);
  const setActiveView = useUiStore((state) => state.setActiveView);
  const setCommandPaletteOpen = useUiStore((state) => state.setCommandPaletteOpen);
  // Esc 停止要让位给命令面板的 Esc，所以这里需要读到开关状态本身，不只是 setter。
  const commandPaletteOpen = useUiStore((state) => state.commandPaletteOpen);
  const workbenchRef = useRef<HTMLDivElement>(null);
  const filePanelRef = useRef<HTMLElement>(null);
  const agentPanelRef = useRef<HTMLElement>(null);
  const attachmentRef = useRef<HTMLInputElement>(null);
  const filterRef = useRef<HTMLInputElement>(null);
  const chatScrollRef = useRef<HTMLDivElement>(null);
  // 转录视口是否停在底部。流式期间每批 delta 都会触发贴底 effect；用户往上翻看
  // 历史时不能再把人拽回底部，只有停在底部才继续跟随（实测 2026-09-13）。
  const chatPinnedToBottomRef = useRef(true);
  const chatScrollNodeRef = useRef<HTMLDivElement | null>(null);
  const agentThreadIdRef = useRef<string | null>(null);
  const agentEventSourceRef = useRef<EventSource | null>(null);
  const agentEventSequenceRef = useRef(0);
  const processedAgentEventsRef = useRef(new Set<string>());
  const streamGenerationRef = useRef(0);
  // 流式平滑层：delta 的聊天渲染按帧投放，进入稳定态前先 flush（agent-event-scheduler）。
  const agentChatScheduler = useMemo(() => createAgentEventScheduler(), []);
  const messagesRef = useRef<ChatMessage[]>(messages);
  const draftRef = useRef(draft);
  draftRef.current = draft;
  const lastAutoSyncedPageIdRef = useRef("");
  const attachmentRecordsRef = useRef<AttachmentRecord[]>([]);
  const attachmentUploadRef = useRef<Promise<void> | null>(null);
  const attachmentUploadErrorRef = useRef<Error | null>(null);
  const threadCreationRef = useRef<Promise<string> | null>(null);
  const queryClient = useQueryClient();
  // 每个会话保留一份本地聊天视图，离开会话时不丢正在流式输出的部分回答与草稿
  const threadStateCacheRef = useRef(new Map<string, CachedThreadState>());
  // 每个会话"已经全量重建到哪个 run"：命中它就能跳过事件流回放（切会话秒开）。
  const threadReplayRef = useRef(new Map<string, string>());
  const threadRestorePrefRef = useRef<string | null>(null);
  const threadRestoreTokenRef = useRef(0);
  const renderedThreadIdRef = useRef<string | null>(null);

  function replaceAttachmentRecords(records: AttachmentRecord[]) {
    attachmentRecordsRef.current = records;
    setAttachments(records);
  }

  function mergeAttachmentRecords(uploaded: AttachmentRecord[]) {
    const next = [
      ...uploaded,
      ...attachmentRecordsRef.current.filter(
        (current) => !uploaded.some((record) => record.attachment_id === current.attachment_id),
      ),
    ];
    replaceAttachmentRecords(next);
  }

  const workspaceQuery = useQuery({
    queryKey: ["workspace", workspaceSwitchGeneration],
    queryFn: loadWorkspaceData,
    refetchInterval: (query) => query.state.status === "error" ? 2_000 : 15_000,
  });
  const pageQuery = useQuery({
    queryKey: ["wiki-page", workspaceSwitchGeneration, selectedId],
    queryFn: () => getJson<PageDetail>(`/api/pages/${selectedId}`),
    enabled: Boolean(selectedId) && pages.some((page) => page.page_id === selectedId),
  });
  const kbsQuery = useQuery({
    queryKey: ["kbs", workspaceSwitchGeneration],
    queryFn: () => getJson<{
      databases?: Array<{ name: string; path: string; description?: string; is_current: boolean; total_pages: number }>;
    }>("/api/kbs"),
    placeholderData: (previous) => previous,
    staleTime: 10_000,
  });
  const modelCatalogQuery = useQuery({
    queryKey: ["model-providers"],
    queryFn: () => getJson<{
      providers?: Array<{ enabled: boolean; models: Array<{ enabled: boolean }> }>;
    }>("/api/model-providers"),
    staleTime: 15_000,
  });
  const workspaceTreeQuery = useQuery({
    queryKey: ["workspace-tree", workspaceSwitchGeneration, treeRefreshSignal],
    queryFn: () => getJson<WorkspaceTreeEntry[]>("/api/workspace/tree"),
    enabled: jobsDrawerOpen || Boolean(pendingUrlFileRef.current),
    staleTime: 5_000,
  });
  const kbList = kbsQuery.data?.databases ?? [];
  const currentKb = kbList.find((kb) => kb.is_current) ?? null;
  const hasEnabledModel = (modelCatalogQuery.data?.providers ?? []).some(
    (provider) => provider.enabled && provider.models.some((model) => model.enabled),
  );
  const rawPdfSources = useMemo(() => {
    const ids = new Set<string>();
    for (const entry of workspaceTreeQuery.data ?? []) {
      if (entry.kind !== "file" || !entry.path.startsWith("raw/")) continue;
      if (entry.type !== "pdf" && !entry.path.toLowerCase().endsWith(".pdf")) continue;
      const parts = entry.path.split("/");
      if (parts.length >= 3 && parts[1]) {
        ids.add(parts[1]);
      } else if (parts[1]) {
        ids.add(parts[1].replace(/\.pdf$/i, ""));
      }
    }
    return Array.from(ids).sort();
  }, [workspaceTreeQuery.data]);

  function openSettings(section: SettingsSection) {
    setSettingsSection(section);
    setActiveView("settings");
  }

  async function quickSwitchKb(name: string) {
    if (kbSwitchingName || currentKb?.name === name) {
      setKbMenuOpen(false);
      return;
    }
    setKbSwitchingName(name);
    setKbSwitchError(null);
    try {
      await postJson("/api/kbs/switch", { name });
      const uiState = useUiStore.getState();
      uiState.setComposerPageRef(null);
      uiState.setActiveThreadId(null);
      uiState.clearActiveAttachments();
      uiState.setSelectedText("");
      uiState.setSelectedModel(null);
      handleWorkspaceSwitched();
      setActiveView("wiki");
      setKbMenuOpen(false);
      void Promise.all([
        queryClient.invalidateQueries({ queryKey: ["kbs"] }),
        queryClient.invalidateQueries({ queryKey: ["workspace"] }),
        queryClient.invalidateQueries({ queryKey: ["workspace-tree"] }),
        queryClient.invalidateQueries({ queryKey: ["agent-threads"] }),
        queryClient.invalidateQueries({ queryKey: ["settings"] }),
        queryClient.invalidateQueries({ queryKey: ["model-providers"] }),
        queryClient.invalidateQueries({ queryKey: ["agent-context-usage"] }),
      ]);
    } catch (error) {
      if (error instanceof ProductApiError && error.status === 409) {
        setKbSwitchError(t("kb.switchBlocked"));
        void loadPendingDiffCount();
      } else {
        setKbSwitchError(error instanceof Error ? error.message : t("kb.switchFailed"));
      }
    } finally {
      setKbSwitchingName(null);
    }
  }

  // 启动时将 URL 中的初始视图（含 ?page=/?file=/?diff=1 隐含的 wiki 视图）同步到 UI 状态。
  useEffect(() => {
    const initialUrlView = resolveInitialViewFromUrl(initialUrlRef.current);
    if (initialUrlView && initialUrlView !== activeView) {
      setActiveView(initialUrlView);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // 启动时若 URL 指向工作区文件（?file=...），待目录树加载后自动打开。
  useEffect(() => {
    const targetPath = pendingUrlFileRef.current;
    if (!targetPath || !workspaceTreeQuery.data) return;
    const match = workspaceTreeQuery.data.find(
      (entry) => entry.kind === "file" && entry.path === targetPath,
    );
    pendingUrlFileRef.current = null;
    if (match) {
      setWorkspaceFile(match);
      setActiveView("wiki");
    }
  }, [workspaceTreeQuery.data, setActiveView]);

  // 顶栏知识库快捷切换下拉：点外部或按 Esc 关闭。
  useEffect(() => {
    if (!kbMenuOpen) return;
    const onPointerDown = (event: globalThis.MouseEvent) => {
      if (kbMenuRef.current?.contains(event.target as Node)) return;
      setKbMenuOpen(false);
      setKbSwitchError(null);
    };
    const onKey = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        setKbMenuOpen(false);
        setKbSwitchError(null);
      }
    };
    document.addEventListener("mousedown", onPointerDown);
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("mousedown", onPointerDown);
      document.removeEventListener("keydown", onKey);
    };
  }, [kbMenuOpen]);

  // 监听 <= 860px 窄屏断点：窄屏下左右浮层互斥，初始若同时打开则先收起让出阅读区。
  useEffect(() => {
    if (typeof window === "undefined" || typeof window.matchMedia !== "function") return;
    const mql = window.matchMedia("(max-width: 860px)");
    const sync = (matches: boolean) => {
      setIsNarrowViewport(matches);
      if (matches) {
        const ui = useUiStore.getState();
        if (ui.explorerOpen && ui.agentOpen) {
          ui.setExplorerOpen(false);
          ui.setAgentOpen(false);
        }
      }
    };
    sync(mql.matches);
    const onChange = (event: MediaQueryListEvent) => sync(event.matches);
    if (typeof mql.addEventListener === "function") {
      mql.addEventListener("change", onChange);
      return () => mql.removeEventListener("change", onChange);
    }
    return undefined;
  }, []);

  // 窄屏浮层开着时按 Esc 优先关闭浮层，不误触取消运行。
  useEffect(() => {
    if (!isNarrowViewport || (!explorerOpen && !agentOpen)) return;
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key !== "Escape") return;
      if (commandPaletteOpen || jobsDrawerOpen) return;
      event.preventDefault();
      event.stopPropagation();
      setExplorerOpen(false);
      setAgentOpen(false);
    };
    window.addEventListener("keydown", onKeyDown, { capture: true });
    return () => window.removeEventListener("keydown", onKeyDown, { capture: true });
  }, [isNarrowViewport, explorerOpen, agentOpen, commandPaletteOpen, jobsDrawerOpen, setExplorerOpen, setAgentOpen]);

  function handleToggleExplorer() {
    if (explorerOpen) {
      setExplorerOpen(false);
      return;
    }
    if (isNarrowViewport) setAgentOpen(false);
    setExplorerOpen(true);
  }

  function handleToggleAgent() {
    if (agentOpen) {
      setAgentOpen(false);
      return;
    }
    if (isNarrowViewport) setExplorerOpen(false);
    setAgentOpen(true);
    window.requestAnimationFrame(() => {
      document.querySelector<HTMLTextAreaElement>(".chat-compose textarea")?.focus();
    });
  }

  function openAgentPane() {
    if (isNarrowViewport) setExplorerOpen(false);
    setAgentOpen(true);
    window.requestAnimationFrame(() => {
      document.querySelector<HTMLTextAreaElement>(".chat-compose textarea")?.focus();
    });
  }

  function openAgentForSelection(text: string, presetPrompt?: string) {
    openAgentPane();
    setSelectedText(text);
    if (presetPrompt && !draftRef.current.trim()) {
      setDraft(presetPrompt);
    }
  }

  // 原生 URL query 同步（不引入 Router 库）：刷新保留当前页，浏览器前进/后退在应用内跳转。
  useEffect(() => {
    if (typeof window === "undefined") return;
    const expectedInitialView = resolveInitialViewFromUrl(initialUrlRef.current);
    if (!urlSyncInitializedRef.current && expectedInitialView && activeView !== expectedInitialView) {
      return;
    }
    const params = new URLSearchParams();
    if (activeView !== "wiki") {
      params.set("view", activeView);
      if (activeView === "search" && searchQuery.trim()) {
        params.set("q", searchQuery.trim());
      }
    } else if (diffPanelOpen) {
      params.set("diff", "1");
    } else if (workspaceFile) {
      params.set("file", workspaceFile.path);
    } else if (selectedId) {
      params.set("page", selectedId);
    }
    const nextSearch = params.toString() ? `?${params.toString()}` : "";
    const nextUrl = `${window.location.pathname}${nextSearch}${window.location.hash}`;
    if (!urlSyncInitializedRef.current) {
      urlSyncInitializedRef.current = true;
      try {
        window.history.replaceState(null, "", nextUrl);
      } catch {
        // Ignore restricted history API in sandboxed environments.
      }
      return;
    }
    if (suppressUrlPushRef.current) {
      suppressUrlPushRef.current = false;
      return;
    }
    if (window.location.search !== nextSearch) {
      try {
        const currentParams = new URLSearchParams(window.location.search);
        const onlySearchQueryChanged =
          activeView === "search" && currentParams.get("view") === "search";
        if (onlySearchQueryChanged) {
          window.history.replaceState(null, "", nextUrl);
        } else {
          window.history.pushState(null, "", nextUrl);
        }
      } catch {
        // Ignore restricted history API in sandboxed environments.
      }
    }
  }, [activeView, diffPanelOpen, workspaceFile, selectedId, searchQuery]);

  useEffect(() => {
    if (typeof window === "undefined") return;
    const onPopState = () => {
      const next = parseUrlLocation(window.location.search);
      suppressUrlPushRef.current = true;
      setWorkspaceFileInitialEdit(false);
      setDiffPanelOpen(next.diff);
      setActiveView(next.view ?? "wiki");
      if (next.view === "search") {
        setSearchQuery(next.query);
      }
      if (next.file) {
        pendingUrlFileRef.current = next.file;
      } else {
        setWorkspaceFile(null);
      }
      if (next.page) {
        setSelectedId(next.page);
      }
    };
    window.addEventListener("popstate", onPopState);
    return () => window.removeEventListener("popstate", onPopState);
  }, [setActiveView]);

  messagesRef.current = messages;

  useEffect(() => {
    // Keep the untouched welcome state aligned with a language switch without rewriting an active chat.
    setMessages((current) => current.length === 1 && current[0]?.role === "agent" ? [initialAgentMessage] : current);
  }, [initialAgentMessage]);

  useEffect(() => {
    // Workflow phases are UI state, so their explanatory copy should follow the selected app language.
    setWorkflow((current) => {
      const message = {
        idle: t("workflow.ready"),
        preparing: t("workflow.preparing"),
        cancelling: t("workflow.cancelling"),
        cancelled: t("workflow.cancelled"),
        unfinished: t("workflow.unfinished"),
        awaiting_review: t("workflow.review"),
        committing: t("workflow.committing"),
        committed: t("workflow.committed"),
        rejected: t("workflow.rejected"),
        rolled_back: t("workflow.rolledBack"),
        failed: t("source.failedTitle"),
      }[current.phase];
      return message ? { ...current, message } : current;
    });
  }, [t]);

  useEffect(() => {
    let cancelled = false;
    void getJson<{ path?: string }>("/api/workspace")
      .then((info) => {
        if (cancelled || !info?.path) return;
        const storageKey = "cellwiki.last_workspace_path";
        const previous = window.localStorage.getItem(storageKey);
        if (previous && previous !== info.path) {
          setComposerPageRef(null);
        }
        window.localStorage.setItem(storageKey, info.path);
      })
      .catch(() => undefined);
    return () => {
      cancelled = true;
    };
  }, [setComposerPageRef]);

  useEffect(() => {
    if (!workspaceQuery.data) return;
    setPages(workspaceQuery.data.pages);
    setApiOnline(true);
    if (
      composerPageRef
      && !workspaceQuery.data.pages.some((page) => page.page_id === composerPageRef.page_id)
    ) {
      setComposerPageRef(null);
    }
    if (workspaceQuery.data.pages.length === 0) {
      setSelectedId("");
      setDetail(emptyPageDetail);
    } else if (!workspaceQuery.data.pages.some((page) => page.page_id === selectedId)) {
      setSelectedId(resolveInitialPageId(workspaceQuery.data.pages, composerPageRef));
    }
  }, [workspaceQuery.data, selectedId, composerPageRef, setComposerPageRef]);

  // 首次落地或切换阅读页时（草稿为空且不在查看非 Wiki 文件），自动同步 composer 页面引用；
  // 同一页内用户手动点 × 清除引用后不会再自动吸回。
  useEffect(() => {
    if (workspaceFile || !selectedId || pages.length === 0) return;
    if (selectedId === lastAutoSyncedPageIdRef.current) return;
    const page = pages.find((candidate) => candidate.page_id === selectedId);
    if (!page) return;
    lastAutoSyncedPageIdRef.current = selectedId;
    if (draftRef.current.trim()) return;
    setComposerPageRef({
      page_id: page.page_id,
      title: page.title ?? fileNameForPage(page),
      path: page.path,
    });
  }, [pages, selectedId, workspaceFile, setComposerPageRef]);

  useEffect(() => {
    if (workspaceQuery.isError) setApiOnline(false);
  }, [workspaceQuery.isError]);

  async function refreshWorkspace() {
    const result = await workspaceQuery.refetch();
    if (!result.data) throw result.error ?? new Error("workspace unavailable");
    return result.data;
  }

  async function loadPendingDiffCount() {
    try {
      const data = await getJson<{ pending_diffs: { status: string }[] }>("/api/pending-diffs");
      setPendingDiffCount(data.pending_diffs.filter((item) => item.status === "pending").length);
    } catch {
      // 徽标保持当前值；DiffBrowser 打开时会自行刷新
    }
  }

  function handleWorkspaceSwitched() {
    streamGenerationRef.current += 1;
    agentEventSourceRef.current?.close();
    agentEventSourceRef.current = null;
    agentChatScheduler.flush();
    pendingChatEventsRef.current = [];
    processedAgentEventsRef.current.clear();
    agentEventSequenceRef.current = 0;
    threadStateCacheRef.current.clear();
    threadReplayRef.current.clear();
    renderedThreadIdRef.current = null;
    agentThreadIdRef.current = null;
    lastAutoSyncedPageIdRef.current = "";
    useUiStore.getState().setSelectedModel(null);
    setPages([]);
    setSelectedId("");
    setDetail(emptyPageDetail);
    setWorkspaceFile(null);
    setWorkspaceFileInitialEdit(false);
    setWikiLinkNotice(null);
    setDiffPanelOpen(false);
    setMessages([initialAgentMessage]);
    setDraft("");
    setAgentBusy(false);
    setActiveAgentRunId(null);
    setRetryableAgentRunId(null);
    setResumableAgentRunId(null);
    setAgentActivity("");
    replaceAttachmentRecords([]);
    setPendingDiffCount(0);
    setTreeRefreshSignal((current) => current + 1);
    setWorkspaceSwitchGeneration((current) => current + 1);
    void loadPendingDiffCount();
  }

  async function refreshWorkspaceState() {
    setRefreshing(true);
    try {
      await Promise.allSettled([
        workspaceQuery.refetch(),
        queryClient.invalidateQueries({ queryKey: ["wiki-page"] }),
        loadPendingDiffCount(),
        queryClient.invalidateQueries({ queryKey: ["agent-threads"] }),
      ]);
    } finally {
      setRefreshing(false);
    }
    setTreeRefreshSignal((current) => current + 1);
  }

  useEffect(() => {
    // 初始加载一次待审 Diff 徽标，避免 DiffBrowser 打开前恒为 0
    void loadPendingDiffCount();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    // 页面卸载 / 进 bfcache：帧回调不再跑，积压得自己落地，否则回到页面时缺最后一段字。
    const flushChat = () => agentChatScheduler.flush();
    window.addEventListener("pagehide", flushChat);
    return () => {
      window.removeEventListener("pagehide", flushChat);
      agentChatScheduler.dispose();
    };
  }, [agentChatScheduler]);

  useEffect(() => {
    if (!activeThreadId) {
      agentThreadIdRef.current = null;
      return () => {
        streamGenerationRef.current += 1;
        agentEventSourceRef.current?.close();
        agentEventSourceRef.current = null;
      };
    }
    // 会话切换统一走 restoreAgentThread：先缓存离开会话的本地视图，
    // 再结合历史与事件日志恢复目标会话（含仍在后台运行的 Agent）。
    const preferredRunId = threadRestorePrefRef.current
      ?? window.localStorage.getItem(agentRunStorageKey(activeThreadId))
      ?? undefined;
    threadRestorePrefRef.current = null;
    if (preferredRunId) {
      void restoreAgentThread(activeThreadId, preferredRunId);
    } else if (renderedThreadIdRef.current !== activeThreadId) {
      // 刷新/重启后持久化的会话身份回来了，但本地视图还是空的欢迎语。已完成的
      // run 不留 active_run_id 线索，所以这条分支必须自己拉历史，否则旧会话看起来
      // 被清空了。应用内切换与 `+` 新建都已经渲染过目标会话，不重复恢复。
      void restoreAgentThread(activeThreadId);
    } else {
      agentThreadIdRef.current = activeThreadId;
    }
    return () => {
      streamGenerationRef.current += 1;
      agentEventSourceRef.current?.close();
      agentEventSourceRef.current = null;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [activeThreadId]);

  useEffect(() => {
    if (pageQuery.data) setDetail(pageQuery.data);
    else if (pageQuery.isError || !selectedId) setDetail(emptyPageDetail);
  }, [pageQuery.data, pageQuery.isError, selectedId]);

  useEffect(() => {
    const openGlobalSearch = (event: KeyboardEvent) => {
      if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
        event.preventDefault();
        setCommandPaletteOpen(true);
      }
    };
    window.addEventListener("keydown", openGlobalSearch);
    return () => window.removeEventListener("keydown", openGlobalSearch);
  }, []);

  useEffect(() => {
    // Only the message viewport moves; the Agent header and composer remain fixed.
    // activeView 必须在依赖里：设置/搜索页会整块卸载工作台，回来时滚动位置随 DOM
    // 一起丢，转录落回第一条消息（实测 2026-09-13）。视图回来了就重新贴底。
    const frame = window.requestAnimationFrame(() => {
      const node = chatScrollRef.current;
      if (!node) return;
      // 视口换了 DOM 节点（切视图回来）等于重新打开会话：贴底并恢复跟随。
      if (node !== chatScrollNodeRef.current) {
        chatScrollNodeRef.current = node;
        chatPinnedToBottomRef.current = true;
      }
      if (!chatPinnedToBottomRef.current) return;
      node.scrollTop = node.scrollHeight;
    });
    return () => window.cancelAnimationFrame(frame);
  }, [messages, agentBusy, activeView]);

  useEffect(() => {
    const node = chatScrollRef.current;
    if (!node || typeof ResizeObserver === "undefined") return;
    const observer = new ResizeObserver(() => {
      if (!chatPinnedToBottomRef.current) return;
      // 挂起问题卡打开时让位给卡片顶部对齐，避免选项较长把题干顶出视口上方。
      if (node.querySelector("[data-testid='question-card']")) return;
      node.scrollTop = node.scrollHeight;
    });
    for (const child of node.children) {
      observer.observe(child);
    }
    return () => observer.disconnect();
  }, [activeView, messages.length]);

  function handleChatScroll() {
    const node = chatScrollRef.current;
    if (!node) return;
    chatPinnedToBottomRef.current =
      node.scrollHeight - node.scrollTop - node.clientHeight <= CHAT_BOTTOM_THRESHOLD_PX;
  }

  /** 时间线跳转：把那一轮滚到视口顶部。跳走时解除贴底跟随，否则下一个 delta 又把人拽回底部。 */
  function jumpToMessage(index: number) {
    const target = chatScrollRef.current?.querySelector<HTMLElement>(
      `[data-chat-index="${index}"]`,
    );
    if (!target) return;
    chatPinnedToBottomRef.current = false;
    if (typeof target.scrollIntoView === "function") {
      target.scrollIntoView({ block: "start", behavior: "smooth" });
    }
  }

  const selectedPage = pages.find((page) => page.page_id === selectedId);
  const pageSwitching = Boolean(selectedId) && (pageQuery.isLoading || detail.page_id !== selectedId);
  const selectedTitle = String(detail.frontmatter.display_name ?? selectedPage?.title ?? selectedId.replaceAll("_", " "));
  const selectedPath = selectedPage?.path ?? (selectedId ? `wiki/cell_identities/${selectedId}.md` : "cellwiki");
  // 阅读页只保留一个大标题：正文自带不同的 H1 时，页头不再重复渲染文件名标题。
  const bodyHeading = leadingHeading(detail.markdown);
  const bodyOwnsTitle = Boolean(bodyHeading) && !sameHeadingText(bodyHeading ?? "", selectedTitle);
  const contextTitle = selectedTitle || t("reader.workspace");
  const contextPath = diffPanelOpen
    ? t("explorer.pendingDiffs")
    : activeView === "search"
      ? t("search.title")
      : workspaceFile
        ? workspaceFile.path
        : selectedPath;
  const workspaceSelectedPath = workspaceFile?.path ?? (selectedPath.startsWith("wiki/") ? selectedPath : null);
  const activeAttachments = activeAttachmentIds
    .map((attachmentId) => attachments.find((attachment) => attachment.attachment_id === attachmentId))
    .filter((attachment): attachment is AttachmentRecord => Boolean(attachment));
  // 等待用户回答确认问题期间禁止发送新消息，并渲染问题卡/提示
  const waitingOnQuestion = activeAgentRunId != null
    && messages.some((message) => (
      message.role === "agent"
      && message.runId === activeAgentRunId
      && isWaitingRunStatus(message.runStatus)
    ));
  // 发送/停止/继续共用 composer 里同一个槽位，判定收在纯函数里（composer-action.ts）。
  const composerAction = composerActionFor({
    agentBusy,
    waitingOnQuestion,
    resumableRunId: resumableAgentRunId,
    hasDraft: Boolean(draft.trim()),
  });

  // 重试/放弃跟着它所属的那条 run 走，渲染在该 run 的脚注里，面板底部不再另设一份。
  // 停止/继续仍留在 composer 的槽位：运行态的动作只有一个家，两处并存迟早互相打脸。
  function runActionsFor(runId: string | null): AgentRunAction[] {
    if (!runId || agentBusy) return [];
    const actions: AgentRunAction[] = [];
    if (retryableAgentRunId === runId) actions.push({ kind: "retry", onAct: () => void retryAgentRun() });
    // 标题栏那颗停止键删掉之后，"只放弃、不发新消息"就只剩这一个出口。不能省：中断态
    // 的 run 占着串行门禁，而 delete_thread 有活动 run 守卫，没有它连会话都删不掉。
    if (resumableAgentRunId === runId) actions.push({ kind: "abandon", onAct: () => void cancelActiveAgentRun() });
    return actions;
  }

  // 被取消的 run 不落 assistant 行，transcript 里没有它的消息，脚注就无处可挂。这种
  // 情况下在面板底部补一条同样的脚注，否则上面那个死结又回来了。
  const orphanActionRunId = [retryableAgentRunId, resumableAgentRunId]
    .find((runId): runId is string => Boolean(runId) && !messages.some((message) => message.runId === runId))
    ?? null;
  const orphanRunActions = runActionsFor(orphanActionRunId);

  // 这个 effect 必须排在 waitingOnQuestion 之后：依赖数组在渲染期求值，放前面会撞 TDZ。
  cancelActiveAgentRunRef.current = cancelActiveAgentRun;
  useEffect(() => {
    const stopRunOnEscape = (event: KeyboardEvent) => {
      if (event.key !== "Escape") return;
      // 命令面板开着时让位：它的 Esc 关面板且不 stopPropagation，事件照样冒到 window。
      if (commandPaletteOpen) return;
      // 只在有请求在飞时响应。提问态下 Esc 不该顺手毁掉一个待答问题；中断态下也不绑
      // "放弃"——误触一下就把一个可续跑的 run 打成终态，代价太大。放弃走消息区那颗
      // 显式的键（见 chat.abandon）。
      if (!agentBusy || waitingOnQuestion) return;
      event.preventDefault();
      void cancelActiveAgentRunRef.current();
    };
    window.addEventListener("keydown", stopRunOnEscape);
    return () => window.removeEventListener("keydown", stopRunOnEscape);
  }, [agentBusy, waitingOnQuestion, commandPaletteOpen, activeAgentRunId]);

  function beginResize(side: ResizeSide, event: MouseEvent<HTMLDivElement>) {
    event.preventDefault();
    const workbench = workbenchRef.current;
    const panel = (side === "left" ? filePanelRef : agentPanelRef).current;
    const handle = event.currentTarget;
    if (!workbench || !panel) return;

    // Width is derived from the pointer's distance to the relevant workbench edge.
    // 拖动期间只改 DOM：若每个 mousemove 都写 store，整棵 workbench 会重渲染，
    // 且 zustand persist 会在指针速率下反复写 localStorage。松手时一次性提交。
    let nextWidth = side === "left" ? leftWidth : rightWidth;
    let frame = 0;
    const measure = (clientX: number) => {
      const bounds = workbench.getBoundingClientRect();
      if (side === "left") {
        nextWidth = clamp(clientX - bounds.left, 190, 380);
      } else {
        const maximum = Math.min(720, bounds.width * 0.58);
        nextWidth = clamp(bounds.right - clientX, 280, maximum);
      }
    };
    const paint = () => {
      frame = 0;
      panel.style.width = `${nextWidth}px`;
    };
    const onPointerMove = (moveEvent: globalThis.MouseEvent) => {
      measure(moveEvent.clientX);
      if (!frame) frame = window.requestAnimationFrame(paint);
    };
    const stopResize = () => {
      window.removeEventListener("mousemove", onPointerMove);
      window.removeEventListener("mouseup", stopResize);
      if (frame) window.cancelAnimationFrame(frame);
      panel.style.width = `${nextWidth}px`;
      handle.classList.remove("is-active");
      document.body.classList.remove("is-resizing");
      setPanelWidth(side, nextWidth);
    };

    handle.classList.add("is-active");
    document.body.classList.add("is-resizing");
    window.addEventListener("mousemove", onPointerMove);
    window.addEventListener("mouseup", stopResize);
  }

  async function ensureAgentThread() {
    if (agentThreadIdRef.current) return agentThreadIdRef.current;
    if (threadCreationRef.current) return threadCreationRef.current;
    const pending = postJson<{ thread_id: string }>("/api/agent/threads", {})
      .then((thread) => {
        agentThreadIdRef.current = thread.thread_id;
        setActiveThreadId(thread.thread_id);
        return thread.thread_id;
      });
    threadCreationRef.current = pending;
    try {
      return await pending;
    } finally {
      if (threadCreationRef.current === pending) threadCreationRef.current = null;
    }
  }

  async function waitForAgentAttachmentUploads() {
    // A file picker upload is asynchronous; bind the run only after every
    // upload started by the composer has committed its attachment record.
    while (attachmentUploadRef.current) {
      const pendingUpload = attachmentUploadRef.current;
      await pendingUpload;
    }
    if (attachmentUploadErrorRef.current) {
      const error = attachmentUploadErrorRef.current;
      attachmentUploadErrorRef.current = null;
      throw error;
    }
  }

  async function runAgent(
    text: string,
    options: {
      attachmentIds?: string[];
      clearPendingAttachments?: boolean;
      uploadsReady?: boolean;
      onAccepted?: () => void;
    } = {},
  ) {
    if (!options.uploadsReady) await waitForAgentAttachmentUploads();
    const threadId = await ensureAgentThread();
    const currentAttachmentIds = options.attachmentIds
      ?? useUiStore.getState().activeAttachmentIds;
    const selectedModel = useUiStore.getState().selectedModel;
    const run = await postJson<AgentRun>("/api/agent/runs", {
      thread_id: threadId,
      message: text,
      project_id: "cellwiki",
      page_id: composerPageRef?.page_id ?? null,
      source_id: null,
      attachment_ids: currentAttachmentIds,
      selected_text: selectedText || null,
      // 用户在 composer 显式选择过模型才携带；null = 后端默认链（目录默认 → legacy）。
      model: selectedModel,
    });
    queryClient.invalidateQueries({ queryKey: ["agent-threads"] });
    // The backend persists the user message while accepting the run. Only then
    // may the composer move its draft into the visible conversation history.
    options.onAccepted?.();
    if (options.clearPendingAttachments) clearActiveAttachments();
    processedAgentEventsRef.current.clear();
    agentEventSequenceRef.current = 0;
    setActiveAgentRunId(run.run_id);
    setRetryableAgentRunId(null);
    setResumableAgentRunId(null);
    window.localStorage.setItem(agentRunStorageKey(threadId), run.run_id);
    const status = await subscribeToAgentRun(run.run_id);
    return { threadId, runId: run.run_id, status };
  }

  /** 答题后的续跑：后端只登记答案与状态迁移就返回，进度必须切回直播订阅。 */
  async function resumeAfterAnswer(runId: string) {
    // 答题意味着用户回到现场：续跑段的流式输出要跟随在眼前。
    chatPinnedToBottomRef.current = true;
    setActiveAgentRunId(runId);
    setResumableAgentRunId(null);
    setAgentBusy(true);
    setAgentActivity(t("chat.resuming"));
    if (agentThreadIdRef.current) {
      window.localStorage.setItem(agentRunStorageKey(agentThreadIdRef.current), runId);
    }
    try {
      await subscribeToAgentRun(runId);
    } catch {
      // 订阅起不来时不能把界面留在"忙"上：回滚，用户才还能重试或重发消息。
      setAgentBusy(false);
      setAgentActivity("");
    }
  }

  function applyAgentEvent(event: AgentEvent, options: { replayChat?: boolean } = {}) {
    if (event.thread_id !== agentThreadIdRef.current) return;
    const renderChat = options.replayChat ?? true;
    if (processedAgentEventsRef.current.has(event.event_id)) return;
    processedAgentEventsRef.current.add(event.event_id);
    agentEventSequenceRef.current = Math.max(agentEventSequenceRef.current, event.sequence);
    if (renderChat) {
      const eventThread = agentThreadIdRef.current;
      const drainBatchedChatEvents = () => {
        pendingChatScheduledRef.current = false;
        const queued = pendingChatEventsRef.current;
        if (queued.length === 0) return;
        const batch = queued.splice(0, queued.length);
        const activeThread = agentThreadIdRef.current;
        const matching = batch.filter((item) => item.threadId === activeThread);
        if (matching.length === 0) return;
        const labels = agentRunLabels();
        setMessages((current) => matching.reduce(
          (acc, item) => reduceAgentRunMessages(acc, item.event, labels),
          current,
        ));
      };
      pendingChatEventsRef.current.push({ threadId: eventThread, event });
      // 稳定态事件先投完积压再落地自己，否则终态画面会缺最后一段 delta。
      if (flushesChatImmediately(event)) {
        agentChatScheduler.flush();
        drainBatchedChatEvents();
      } else if (!pendingChatScheduledRef.current) {
        pendingChatScheduledRef.current = true;
        agentChatScheduler.enqueue(drainBatchedChatEvents);
      }
    }
    if (event.type === "error" && event.data.retryable === true) {
      setRetryableAgentRunId(event.run_id);
    }
    if (event.type === "tool_started") setAgentActivity(t("chat.toolRunning"));
    if (event.type === "tool_completed") setAgentActivity(t("chat.toolCompleted"));
    if (event.type === "subagent_completed") setAgentActivity(t("chat.subagentCompleted"));
    if (event.type === "verification") setAgentActivity(t("chat.verifying"));
    if (event.type === "job_wait_started") setAgentActivity(t("chat.waitingJobActivity"));
    if (event.type === "background_job_updated") {
      setAgentActivity(event.message || t("chat.waitingJobActivity"));
    }
    if (event.type === "progress" && event.message) {
      setAgentActivity(event.message);
      if (event.data?.maintenance || event.data?.auto_accepted || event.message.includes("自动接受") || event.message.includes("maintenance")) {
        void loadPendingDiffCount();
      }
    }
    if (event.type === "run_status") {
      const status = event.data.status as AgentRunStatus | undefined;
      // 运行开始必须把活动条重置成中性态：它此前只被 tool/subagent/verification/
      // progress 与部分终态事件驱动，于是上一段甚至上一个 run 的终态文案会被带进
      // 新 run——实测三个 model_calls=0、tool_calls=0 的失败 run 全程显示"工具执行完成"。
      // 空串会落到渲染处的默认文案，所以这里不需要再造一个键。
      if (status === "running" || status === "queued") setAgentActivity("");
      if (status === "waiting_job") setAgentActivity(t("chat.waitingJobActivity"));
      if (status === "cancelling") setAgentActivity(t("chat.cancelling"));
      if (status === "retrying") setAgentActivity(t("chat.retrying"));
      if (status === "applying" || status === "verifying") setAgentActivity(t("chat.verifying"));
      if (status === "cancelled") {
        setAgentActivity(t("chat.runCancelled"));
        setWorkflow((current) => (
          current.phase === "preparing" || current.phase === "cancelling"
            ? { phase: "cancelled", message: t("workflow.cancelled") }
            : current
        ));
      }
      if (status === "unfinished") {
        // 主动停止与被动中断读起来不该是同一句话：前者是用户自己按的，说"已中断"
        // 像出了故障。判别来自后端 RUN_STATUS 事件 data 里的 reason。
        setAgentActivity(
          event.data.reason === "user_stopped"
            ? t("chat.runStopped")
            : t("chat.runUnfinished"),
        );
        setResumableAgentRunId(event.run_id);
        // 主动停止不再落 cancelled，所以横幅不会再由 cancel 那条路收尾，会一直卡在
        // "正在停止模型请求…"。暂停态有自己的文案，收敛到它。
        setWorkflow((current) => current.phase === "cancelling" || current.phase === "preparing"
          ? { phase: "unfinished", message: t("workflow.unfinished") }
          : current);
        // 后端 is_retryable_run 对 unfinished 同样返回真，而 retry 不依赖 checkpoint
        // （清状态 + 从有界 transcript 重放），所以图状态丢了它也走得通。两条出路一起
        // 给出来，用户不必先撞一次 409 才发现「继续」不可用。主动停止的 error_type 为
        // 空，retryable 因此是 false —— 那是有意的：按下停止的人要的是继续，不是重放。
        if (event.data.retryable === true) setRetryableAgentRunId(event.run_id);
      }
      if (status && terminalAgentStatuses.has(status)) {
        setAgentBusy(false);
        // Agent 运行结束（含 ingest 完成）后刷新文件树/页面/待审徽标；
        // 后端自动接受与异步会话命名在终态事件之后完成，补两次轻量延迟刷新避免陈旧徽标/标题。
        void refreshWorkspaceState();
        queryClient.invalidateQueries({ queryKey: ["agent-threads"] });
        window.setTimeout(() => {
          void loadPendingDiffCount();
          void queryClient.invalidateQueries({ queryKey: ["agent-threads"] });
        }, 1200);
        window.setTimeout(() => {
          void loadPendingDiffCount();
          void queryClient.invalidateQueries({ queryKey: ["agent-threads"] });
        }, 4000);
        // 上下文容量跟着这次 run 的最后一次模型调用一起变；不主动失效的话它会停在
        // 打开会话那一刻的读数（实测 2026-09-24：run 完了一直显示上一轮留下的 105K）。
        queryClient.invalidateQueries({ queryKey: ["agent-context-usage"] });
        if (isSettledRunStatus(status)) {
          setActiveAgentRunId(null);
          window.localStorage.removeItem(agentRunStorageKey(event.thread_id));
          // 定局的 run 必须清掉它留下的续跑/重试标记：不清的话「放弃」会一直挂在
          // 脚注上，而 sendMessage 见 resumableRunId 非空会先走"放弃旧的"分支，
          // 那里 activeAgentRunId 已被清空、直接 return false——新消息被静默丢掉，
          // 界面上什么都没发生（2026-09-20 实测：succeeded 的 run 让输入框发不出消息）。
          setResumableAgentRunId((current) => (current === event.run_id ? null : current));
          if (status === "failed" && event.data.retryable === true) {
            setRetryableAgentRunId(event.run_id);
          } else if (status !== "failed" || event.data.retryable === false) {
            setRetryableAgentRunId((current) => (current === event.run_id ? null : current));
          }
        }
      }
    }
  }

  function subscribeToAgentRun(runId: string): Promise<AgentRunStatus> {
    agentEventSourceRef.current?.close();
    const generation = ++streamGenerationRef.current;
    return new Promise((resolve) => {
      const connect = () => {
        if (generation !== streamGenerationRef.current) return;
        const source = new EventSource(apiUrl(
          `/api/agent/runs/${encodeURIComponent(runId)}/stream?after=${agentEventSequenceRef.current}`,
        ));
        agentEventSourceRef.current = source;

        const handleEvent = (message: MessageEvent<string>) => {
          let event: AgentEvent;
          try {
            event = JSON.parse(message.data) as AgentEvent;
          } catch {
            // 畸形/空 payload 只丢弃当前事件，不再中断后续事件处理
            console.warn("[cellwiki] ignoring malformed agent event", message.data);
            return;
          }
          applyAgentEvent(event);
          if (event.type === "run_status") {
            const status = event.data.status as AgentRunStatus | undefined;
            if (status && terminalAgentStatuses.has(status)) {
              source.close();
              if (agentEventSourceRef.current === source) agentEventSourceRef.current = null;
              resolve(status);
            }
          }
        };
        agentEventTypes.forEach((eventType) => source.addEventListener(eventType, handleEvent as EventListener));
        source.onerror = () => {
          source.close();
          if (generation !== streamGenerationRef.current) return;
          // Read durable state before reconnecting so a dropped terminal event cannot
          // leave the desktop busy, and no already-executed side effect is replayed.
          void Promise.all([
            getJson<AgentRun>(`/api/agent/runs/${encodeURIComponent(runId)}`),
            getJson<AgentEvent[]>(
              `/api/agent/runs/${encodeURIComponent(runId)}/events?after=${agentEventSequenceRef.current}`,
            ),
          ])
            .then(([run, missedEvents]) => {
              missedEvents.forEach((event) => applyAgentEvent(event));
              if (terminalAgentStatuses.has(run.status)) {
                if (!missedEvents.some(
                  (event) => event.type === "run_status" && event.data.terminal === true,
                )) {
                  applyAgentEvent(legacyTerminalEvent(run, agentEventSequenceRef.current + 1));
                }
                resolve(run.status);
              } else {
                window.setTimeout(connect, 400);
              }
            })
            .catch(() => window.setTimeout(connect, 800));
        };
      };
      connect();
    });
  }

  function contextDetailParts() {
    return {
      workspaceLabel: t("reader.workspace"),
      attachmentsLabel: (count: number) => t("chat.attachmentsAttached").replace("{count}", String(count)),
      selectedTextLabel: (chars: number) => t("chat.selectedTextInjected").replace("{n}", String(chars)),
    };
  }

  function buildTimelineContext(): { label: string; detail?: string } {
    const detail = buildRunContextDetail({
      page: composerPageRef ?? null,
      ...contextDetailParts(),
      attachments: activeAttachments.map((attachment) => attachment.original_name ?? attachment.attachment_id),
      selectedText: selectedText || null,
    });
    return { label: t("chat.contextInjection"), detail };
  }

  /**
   * Context node for a replayed run: describe what THAT run injected (its own
   * page_id / attachment_ids / selected_text), not today's composer state.
   */
  function runRecordContext(run: AgentRun): { label: string; detail?: string } {
    const page: Page | null = run.page_id
      ? pages.find((candidate) => candidate.page_id === run.page_id) ?? { page_id: run.page_id }
      : null;
    const attachmentNames = (run.attachment_ids ?? []).map(
      (attachmentId) =>
        attachments.find((attachment) => attachment.attachment_id === attachmentId)?.original_name
        ?? attachmentId,
    );
    return {
      label: t("chat.contextInjection"),
      detail: buildRunContextDetail({
        page: page
          ? { title: page.title ?? fileNameForPage(page), path: page.path ?? null }
          : null,
        ...contextDetailParts(),
        attachments: attachmentNames,
        selectedText: run.selected_text ?? null,
      }),
    };
  }

  function agentRunLabels(
    context?: { label: string; detail?: string },
  ): AgentRunReducerLabels {
    return {
      failed: t("chat.runFailed"),
      cancelled: t("chat.runCancelled"),
      unfinished: t("chat.runUnfinished"),
      // 十个码与后端 domain/runs.py 的 AgentErrorType 一一对应；漏译在 i18n 里是编译
      // 错误（en 表按 MessageKey 索引），漏一个码则回落到原始报错文本。
      errorTypes: {
        input: t("chat.error.input"),
        authentication: t("chat.error.authentication"),
        permission: t("chat.error.permission"),
        rate_limit: t("chat.error.rate_limit"),
        timeout: t("chat.error.timeout"),
        budget: t("chat.error.budget"),
        structured_output: t("chat.error.structured_output"),
        approval: t("chat.error.approval"),
        conflict: t("chat.error.conflict"),
        system: t("chat.error.system"),
      },
      maintenance: {
        lint: t("chat.maintenance.lint"),
        accept: t("chat.maintenance.accept"),
        auto_accept: t("chat.maintenance.autoAccept"),
        reject: t("chat.maintenance.reject"),
        unfinished: t("chat.maintenance.unfinished"),
        failed: t("chat.maintenance.failed"),
      },
      compaction: {
        started: t("chat.compactionStarted"),
        completed: t("chat.compactionCompleted"),
        overflowStarted: t("chat.compactionOverflowStarted"),
        overflowCompleted: t("chat.compactionOverflowCompleted"),
        fallback: t("chat.compactionFallback"),
        skipped: t("chat.compactionSkipped"),
      },
      timelineContext: context ?? buildTimelineContext(),
    };
  }

  function cacheCurrentThreadState(threadId: string | null) {
    // 切换线程前先投完积压：队列里是**离开的那个会话**的 delta，不能等到目标会话的
    // 视图装好之后才落地。回来时的文字由 /events 持久日志重建，不依赖这份缓存。
    agentChatScheduler.flush();
    if (!threadId || renderedThreadIdRef.current !== threadId) return;
    threadStateCacheRef.current.set(threadId, {
      messages: messagesRef.current,
      draft,
      attachments: attachmentRecordsRef.current,
      runId: activeAgentRunId,
    });
  }

  function seedThreadPlaceholder(threadId: string) {
    // 点 `+` 的那一刻就把占位条目写进会话列表缓存，用户不需要等 refetch
    // 就能在下拉里看到这个新会话，也不会被后续刷新挤出可回访位置。
    queryClient.setQueryData<AgentThreadEntry[]>(["agent-threads"], (current) => (
      seedAgentThreadList(current, threadId, new Date().toISOString())
    ));
  }

  async function disposeEmptyThread(threadId: string | null) {
    // 空槽位回收：从未产生 run、也没有草稿/附件/可见消息的新会话在离开后删除，
    // 避免会话登记表堆积无法解释的占位条目。任何本地内容都会保留会话，
    // 例如首条消息因串行门禁 409 失败的会话仍然可回访。
    if (!threadId || threadId === agentThreadIdRef.current) return;
    const listed = queryClient.getQueryData<AgentThreadEntry[]>(["agent-threads"]);
    const entry = listed?.find((thread) => thread.thread_id === threadId);
    if (!isDisposableEmptyThread(threadStateCacheRef.current.get(threadId), entry)) return;
    try {
      await deleteJson<{ thread_id: string; deleted_runs: number }>(
        `/api/agent/threads/${encodeURIComponent(threadId)}`,
      );
      threadStateCacheRef.current.delete(threadId);
      window.localStorage.removeItem(agentRunStorageKey(threadId));
      queryClient.invalidateQueries({ queryKey: ["agent-threads"] });
    } catch {
      // 回收失败不打断切换：占位条目留在列表里由用户手删。
    }
  }

  async function restoreAgentThread(threadId: string, preferredRunId?: string) {
    const token = ++threadRestoreTokenRef.current;
    // 打开一个会话等于回到它的现场：从最新一条看起，恢复跟随。
    chatPinnedToBottomRef.current = true;
    // 离开当前会话前缓存其本地视图（含正在流式输出的部分回答与草稿）
    const leavingThreadId = agentThreadIdRef.current;
    cacheCurrentThreadState(leavingThreadId);
    agentThreadIdRef.current = threadId;
    void disposeEmptyThread(leavingThreadId);
    setActiveThreadId(threadId);
    // A thread switch must not carry review cards, streams, or attachment chips across conversations.
    agentEventSourceRef.current?.close();
    agentEventSourceRef.current = null;
    streamGenerationRef.current += 1;
    setActiveAgentRunId(null);
    setRetryableAgentRunId(null);
    setResumableAgentRunId(null);
    setAgentActivity("");
    setAgentBusy(false);
    setWorkflow({ phase: "idle", message: t("workflow.ready") });
    const cached = threadStateCacheRef.current.get(threadId);
    // 仅当缓存是“真实会话内容”（非欢迎语/空聊天）时使用，避免占位内容覆盖历史
    const cacheUsable = cached != null && (
      cached.messages.length > 1
      || (cached.messages.length === 1 && cached.messages[0]?.role === "user")
      || cached.messages.some((message) => message.runId)
    );
    const baseMessages = cacheUsable && cached ? cached.messages : [initialAgentMessage];
    messagesRef.current = baseMessages;
    renderedThreadIdRef.current = threadId;
    if (cacheUsable && cached) {
      setMessages(cached.messages);
    } else {
      setMessages([initialAgentMessage]);
    }
    setDraft(cached?.draft ?? "");
    replaceAttachmentRecords(cacheUsable && cached ? cached.attachments : []);
    clearActiveAttachments();
    try {
      // 快路：这条会话本次会话里已经全量重建过，且服务端最新 run 没变、已定局——
      // 直接用缓存，省掉历史 + 事件流两趟（长会话的事件流是几十 MB 级别）。
      const latestRuns = await getJson<AgentRun[]>(
        `/api/agent/runs?thread_id=${encodeURIComponent(threadId)}&limit=1`,
      );
      if (token !== threadRestoreTokenRef.current) return;
      const latestRun = latestRuns[0];
      if (
        cacheUsable
        && cached
        && threadViewIsCurrent(threadReplayRef.current.get(threadId), latestRun)
      ) {
        messagesRef.current = cached.messages;
        setMessages(cached.messages);
        renderedThreadIdRef.current = threadId;
        return;
      }

      const [history, runs] = await Promise.all([
        getJson<AgentMessage[]>(`/api/agent/threads/${encodeURIComponent(threadId)}/messages`),
        getJson<AgentRun[]>(`/api/agent/runs?thread_id=${encodeURIComponent(threadId)}&limit=200`),
      ]);
      if (token !== threadRestoreTokenRef.current) return;
      // 本地缓存仍是该会话的最新视图，但只有覆盖了服务端已落库的每个 run 才可信：
      // 一次失败的历史加载会留下"只有欢迎语 + 之后几轮"的残局，若让它永久压住
      // 服务端历史，早先的轮次就再也回不来（实测 2026-09-12）。缺 run 时改用历史
      // 铺底，最新 run 仍由随后的 restoreAgentRun 从事件流回放。
      if (history.length > 0 && !cacheCoversDurableHistory(cached?.messages ?? [], history)) {
        const historyMessages = history.map(historyMessageToChatMessage);
        messagesRef.current = historyMessages;
        setMessages(historyMessages);
      }
      // 首次打开：历史每条 run 也按事件重建——这样思考块（多块）、工具之间的旁白、
      // 工具行次序都和直播一致；最新一条留给 restoreAgentRun（它还要处理活跃/暂停态
      // 与订阅）。只回放 process 步骤的"拼接版"会丢掉旁白与思考块的位置。
      const olderRuns = runs
        .filter((run) => run.run_id !== latestRun?.run_id)
        .reverse();
      if (olderRuns.length > 0) {
        const eventsByRun = await Promise.all(
          olderRuns.map((run) =>
            getJson<AgentEvent[]>(`/api/agent/runs/${encodeURIComponent(run.run_id)}/events`),
          ),
        );
        if (token !== threadRestoreTokenRef.current) return;
        let replayed = messagesRef.current;
        olderRuns.forEach((run, index) => {
          const labels = agentRunLabels(runRecordContext(run));
          const events = eventsByRun[index];
          // 老库里已定局的 run 可能没有终态 run_status 事件，补一条。必须**并进同一次
          // 回放**：单独 reduce 时，一个没有可见事件的失败 run 会被追加到转录末尾，
          // 而不是留在它那一轮的位置上。
          const needsTerminal = terminalAgentStatuses.has(run.status)
            && !events.some(
              (event) => event.type === "run_status" && event.data.terminal === true,
            );
          replayed = rebuildAgentTranscript(
            replayed,
            run.run_id,
            needsTerminal
              ? [...events, legacyTerminalEvent(run, (events.at(-1)?.sequence ?? 0) + 1)]
              : events,
            labels,
          );
        });
        messagesRef.current = replayed;
        setMessages(replayed);
      }
      const threadAttachments = await getJson<AttachmentRecord[]>(
        `/api/agent/threads/${encodeURIComponent(threadId)}/attachments`,
      );
      if (token !== threadRestoreTokenRef.current) return;
      if (!cacheUsable) replaceAttachmentRecords(threadAttachments);
      const runId = preferredRunId ?? latestRun?.run_id;
      if (runId) await restoreAgentRun(runId, { base: messagesRef.current, token });
    } catch {
      // A missing or deleted session must not prevent the user from starting a new one.
      if (token !== threadRestoreTokenRef.current) return;
      setMessages((current) => current.length > 0 ? current : [initialAgentMessage]);
    }
  }

  async function restoreAgentRun(
    runId: string,
    options: { base?: ChatMessage[]; token?: number } = {},
  ) {
    try {
      const [run, events] = await Promise.all([
        getJson<AgentRun>(`/api/agent/runs/${encodeURIComponent(runId)}`),
        getJson<AgentEvent[]>(`/api/agent/runs/${encodeURIComponent(runId)}/events`),
      ]);
      if (options.token !== undefined && options.token !== threadRestoreTokenRef.current) return;
      agentThreadIdRef.current = run.thread_id;
      setActiveThreadId(run.thread_id);
      // 活跃/暂停态的回答只存在于事件日志；已终态的 run 也从事件重建，
      // 避免“先取到的历史缺少回答、事件里才有完整回答”的竞态导致丢消息。
      // 重建前剔除本地/历史里同 run 的旧 agent 消息，防止文本被重复追加。
      // 上下文节点按该 run 自身的注入记录重建，而不是当前 composer 状态。
      const runLabels = agentRunLabels(runRecordContext(run));
      let transcript = rebuildAgentTranscript(
        options.base ?? messagesRef.current,
        runId,
        events,
        runLabels,
      );
      if (
        terminalAgentStatuses.has(run.status)
        && !events.some(
          (event) => event.type === "run_status" && event.data.terminal === true,
        )
      ) {
        transcript = reduceAgentRunMessages(
          transcript,
          legacyTerminalEvent(run, (events.at(-1)?.sequence ?? 0) + 1),
          runLabels,
        );
      }
      if (run.status === "waiting_job" && run.waiting_job_id) {
        const hasWaitingJob = transcript.some(
          (message) => message.role === "agent" && message.runId === runId && isWaitingJobStatus(message.runStatus),
        );
        if (!hasWaitingJob) {
          const liveJob = liveJobsById.get(run.waiting_job_id);
          transcript = reduceAgentRunMessages(
            transcript,
            {
              event_id: `restored-waiting-job-${runId}-${run.waiting_job_id}`,
              run_id: runId,
              thread_id: run.thread_id,
              sequence: (events.at(-1)?.sequence ?? 0) + 1,
              type: "run_status",
              message: t("chat.waitingJobActivity"),
              data: {
                status: "waiting_job",
                waiting_job_id: run.waiting_job_id,
                job_id: run.waiting_job_id,
                source_id: liveJob?.source_id ?? run.source_id ?? null,
                stage: liveJob?.stage ?? "queued",
                progress: liveJob?.progress,
              },
              created_at: new Date().toISOString(),
            },
            runLabels,
          );
        }
      }
      messagesRef.current = transcript;
      setMessages(transcript);
      threadReplayRef.current.set(run.thread_id, runId);
      agentEventSequenceRef.current = events.at(-1)?.sequence ?? 0;
      renderedThreadIdRef.current = run.thread_id;
      const paused = pausedAgentStatuses.has(run.status);
      if (paused && run.status !== "unfinished") {
        // 等待用户确认/审批：停在问题卡，由用户操作后再续跑
        setActiveAgentRunId(runId);
        setAgentBusy(false);
      } else if (run.status === "unfinished") {
        setAgentActivity(t("chat.runUnfinished"));
        setResumableAgentRunId(runId);
        // 重启后端再回到会话正是"图状态在、字段为 NULL"的复现路径；retry 不依赖
        // checkpoint，所以它必须在这里就可见，而不是等「继续」撞一次 409。
        if (run.retryable) setRetryableAgentRunId(runId);
        setActiveAgentRunId(runId);
        setAgentBusy(false);
      } else if (!terminalAgentStatuses.has(run.status)) {
        // 仍在后台运行：恢复流式订阅，切回后进度继续
        setActiveAgentRunId(runId);
        setAgentBusy(true);
        setAgentActivity(t("chat.reconnected"));
        await subscribeToAgentRun(runId);
      } else {
        // 已定局的 run 不得留下续跑/重试标记（这两个标记跨线程存活）：残留会让脚注
        // 一直挂着「放弃」，发送前先走"放弃旧的"分支、那里拿不到活动 run 就静默丢消息。
        setResumableAgentRunId((current) => (current === runId ? null : current));
        if (run.status === "failed" && run.retryable) setRetryableAgentRunId(runId);
        else setRetryableAgentRunId((current) => (current === runId ? null : current));
        window.localStorage.removeItem(agentRunStorageKey(run.thread_id));
        // 运行在离开期间结束：恢复时同步一次工作区/待审徽标
        void refreshWorkspaceState();
      }
    } catch {
      if (agentThreadIdRef.current) window.localStorage.removeItem(agentRunStorageKey(agentThreadIdRef.current));
    }
  }

  async function deleteAgentThread(threadId: string) {
    try {
      await deleteJson<{ thread_id: string; deleted_runs: number }>(
        `/api/agent/threads/${encodeURIComponent(threadId)}`,
      );
      window.localStorage.removeItem(agentRunStorageKey(threadId));
      threadStateCacheRef.current.delete(threadId);
      if (agentThreadIdRef.current === threadId) {
        agentEventSourceRef.current?.close();
        agentEventSourceRef.current = null;
        streamGenerationRef.current += 1;
        agentThreadIdRef.current = null;
        setActiveThreadId(null);
        replaceAttachmentRecords([]);
        clearActiveAttachments();
        setActiveAgentRunId(null);
        setRetryableAgentRunId(null);
        setResumableAgentRunId(null);
        setMessages([initialAgentMessage]);
      }
    } catch (error) {
      setMessages((current) => [...current, {
        role: "agent",
        text: error instanceof Error ? error.message : t("threads.deleteFailed"),
        meta: t("threads.deleteFailed"),
      }]);
    }
  }

  async function sendMessage() {
    const text = draft.trim();
    if (!text || agentBusy || waitingOnQuestion) return;
    // 用户发言即使此前在翻历史，也要回到最新一条：新消息与随后的流式输出就是他要看的。
    chatPinnedToBottomRef.current = true;
    setAgentBusy(true);
    // 与忙碌指示器同时清活动条：否则新 run 的头几帧会显示上一个 run 留下的终态文案
    // （典型是"Agent 运行已取消"），读起来像这一次发送已经被取消了。
    setAgentActivity("");
    try {
      if (resumableAgentRunId) {
        // 中断的 run 仍占着串行门禁，直接发新消息必然 409。先放弃它——这是"打了字
        // 按钮就变回发送"那条判定的另一半。放弃不是无声的：那个 run 会在 transcript
        // 里落成一条已定的气泡。
        const released = await cancelActiveAgentRun();
        // 没放开就别发：请求出去只会再吃一个 409，错误还盖掉了真正的原因。
        if (!released) return;
        // cancelActiveAgentRun 收尾时把 busy 清零了（它以为这一轮到此结束），而新 run
        // 马上要起来：不重新置上，思考指示器与停止键整轮都不会出现。
        setAgentBusy(true);
        setAgentActivity("");
      }
      await waitForAgentAttachmentUploads();
      const currentAttachmentIds = useUiStore.getState().activeAttachmentIds;
      const messageAttachments = attachmentReferencesForIds(
        attachmentRecordsRef.current,
        currentAttachmentIds,
      );
      await runAgent(text, {
        attachmentIds: currentAttachmentIds,
        clearPendingAttachments: true,
        uploadsReady: true,
        onAccepted: () => {
          setDraft("");
          setSelectedText("");
          setMessages((current) => [...current, {
            role: "user",
            text,
            attachments: messageAttachments.length > 0 ? messageAttachments : undefined,
            at: new Date().toISOString(),
          }]);
        },
      });
    } catch (error) {
      const isPendingDiffConflict = error instanceof ProductApiError
        && error.status === 409
        && /pending diff/i.test(error.message);
      if (isPendingDiffConflict) {
        void loadPendingDiffCount();
        setMessages((current) => [...current, {
          role: "agent",
          text: t("diff.blockedChat"),
          meta: "AGENT REQUEST FAILED · HTTP 409",
          action: "open_diff",
        }]);
      } else {
        const failure = agentRequestFailure(
          error,
          isDesktopRuntime ? t("workflow.runtimeDesktop") : t("workflow.runtimeWeb"),
        );
        setMessages((current) => [...current, {
          role: "agent",
          text: failure.text,
          meta: failure.meta,
        }]);
      }
    } finally {
      setAgentBusy(false);
    }
  }

  /**
   * 停止 / 放弃当前 run。同一个入口担两个角色，靠后端返回的状态区分：
   *
   * - **停止**一个正在跑的 run：后端返回 `cancelling`（协作式，等安全边界），真正的
   *   落点由 SSE 的 `unfinished` 事件带来 —— 主动停止是可续跑的暂停，不是终态。
   * - **放弃**一个已中断的 run：后端立刻返回 `cancelled`，串行门禁随之放开。
   *
   * 返回门禁是否**已经**放开：`cancelling` 意味着还在协作式停止途中，此时发新消息
   * 必然撞 409，调用方必须等 SSE 的落点而不是直接往下走。
   */
  async function cancelActiveAgentRun(): Promise<boolean> {
    if (!activeAgentRunId) return false;
    setWorkflow((current) => current.phase === "preparing"
      ? { phase: "cancelling", message: t("workflow.cancelling") }
      : current);
    try {
      const run = await postJson<AgentRun>(
        `/api/agent/runs/${encodeURIComponent(activeAgentRunId)}/cancel`,
        {},
      );
      if (run.status === "cancelled") {
        setWorkflow((current) => current.phase === "preparing" || current.phase === "cancelling"
          ? { phase: "cancelled", message: t("workflow.cancelled") }
          : current);
        setActiveAgentRunId(null);
        setAgentBusy(false);
        // 必须清：不清的话「继续」「重试」会残留在一个已经 cancelled 的 run 上，
        // 点下去必然 409（status 已不是 unfinished）——又一个死结。
        setResumableAgentRunId(null);
        setRetryableAgentRunId(null);
        setAgentActivity(t("chat.runCancelled"));
        if (agentThreadIdRef.current) window.localStorage.removeItem(agentRunStorageKey(agentThreadIdRef.current));
        // 让等待确认/未完成的气泡落定到 cancelled，并让问题卡停止轮询
        applyAgentEvent(legacyTerminalEvent(run, agentEventSequenceRef.current + 1));
        return true;
      }
      setAgentActivity(t("chat.cancelling"));
      return false;
    } catch (error) {
      setWorkflow((current) => current.phase === "cancelling"
        ? { phase: "failed", message: t("workflow.proposalFailed"), error: error instanceof Error ? error.message : t("source.failedTitle") }
        : current);
      setMessages((current) => [...current, {
        role: "agent",
        text: error instanceof Error ? error.message : t("chat.runFailed"),
        meta: "RUNTIME · CANCEL ERROR",
      }]);
      return false;
    }
  }

  async function resumeUnfinishedAgentRun() {
    if (!resumableAgentRunId || agentBusy) return;
    const resumedRunId = resumableAgentRunId;
    setResumableAgentRunId(null);
    setAgentBusy(true);
    setAgentActivity(t("chat.resuming"));
    try {
      await postJson<AgentRun>(`/api/agent/runs/${encodeURIComponent(resumedRunId)}/resume`, {});
      setActiveAgentRunId(resumedRunId);
      if (agentThreadIdRef.current) {
        window.localStorage.setItem(agentRunStorageKey(agentThreadIdRef.current), resumedRunId);
      }
      await subscribeToAgentRun(resumedRunId);
    } catch (error) {
      const failure = agentRequestFailure(
        error,
        isDesktopRuntime ? t("workflow.runtimeDesktop") : t("workflow.runtimeWeb"),
      );
      if (failure.code === checkpointMissingCode) {
        // 永久拒绝：载体里没有这个 run 的图状态，「继续」再点多少次都是 409。摘掉它，
        // 换成真正走得通的出路——retry 先清状态键、再从有界 transcript 重放后端持久化
        // 的原话（`input_message`），不依赖 checkpoint。修订前这里把「继续」还回去，
        // 于是成了死结：按钮点不动，而 UNFINISHED 仍占着串行门禁，重发同样是 409。
        setRetryableAgentRunId(resumedRunId);
      } else {
        // 续跑被拒不等于可重试：run 可能早已定局——终态事件在前端断流/重启窗口里丢了，
        // 实测报 `invalid resume: succeeded -> running`。把真实状态查回来，定局就按终态
        // 收敛（清标记、落定气泡）；还回一个必吃 409 的「继续」才是死结：点一次吃一次，
        // 用户在这个会话里无路可走。
        let current: AgentRun | null = null;
        try {
          current = await getJson<AgentRun>(`/api/agent/runs/${encodeURIComponent(resumedRunId)}`);
        } catch {
          current = null;
        }
        if (current && isSettledRunStatus(current.status)) {
          applyAgentEvent(legacyTerminalEvent(current, agentEventSequenceRef.current + 1));
        } else {
          // 可重试拒绝（典型是门禁冲突 409）必须把"继续"还回来：否则按钮已清空、
          // 思考指示器永远转下去，用户在这个会话里无路可走。
          setResumableAgentRunId(resumedRunId);
        }
      }
      setMessages((current) => [...current, {
        role: "agent",
        text: failure.text,
        meta: failure.meta,
      }]);
    } finally {
      setAgentBusy(false);
    }
  }

  async function retryAgentRun() {
    if (!retryableAgentRunId || agentBusy) return;
    const runId = retryableAgentRunId;
    setAgentBusy(true);
    setAgentActivity(t("chat.retrying"));
    setRetryableAgentRunId(null);
    setActiveAgentRunId(runId);
    if (agentThreadIdRef.current) window.localStorage.setItem(agentRunStorageKey(agentThreadIdRef.current), runId);
    try {
      await postJson<AgentRun>(`/api/agent/runs/${encodeURIComponent(runId)}/retry`, {});
      await subscribeToAgentRun(runId);
    } catch (error) {
      setAgentBusy(false);
      setMessages((current) => [...current, {
        role: "agent",
        text: error instanceof Error ? error.message : t("chat.runFailed"),
        meta: "RUNTIME · RETRY ERROR",
      }]);
    }
  }

  async function uploadAgentAttachments(files: File[]) {
    if (files.length === 0) return;
    attachmentUploadErrorRef.current = null;
    try {
      const threadId = await ensureAgentThread();
      const body = new FormData();
      files.forEach((file) => body.append("files", file));
      const response = await productFetch(
        `/api/agent/threads/${encodeURIComponent(threadId)}/attachments`,
        { method: "POST", body },
      );
      if (!response.ok) {
        // 服务端已应答并给出原因（如类型不支持）时不能报成"运行时没起来"。
        const reason = await response.json()
          .then((payload: unknown) => {
            const detail = (payload as { detail?: unknown } | null)?.detail;
            return typeof detail === "string" ? detail : "";
          })
          .catch(() => "");
        throw new ProductApiError(reason || "attachment upload failed", response.status);
      }
      const uploaded = await response.json() as AttachmentRecord[];
      mergeAttachmentRecords(uploaded);
      addActiveAttachmentIds(uploaded.map((item) => item.attachment_id));
    } catch (error) {
      attachmentUploadErrorRef.current = new Error("attachment upload failed; retry the upload before sending");
      const reason = error instanceof ProductApiError ? error.message : "";
      setMessages((current) => [...current, {
        role: "agent",
        text: reason
          ? t("chat.attachmentRejected").replace("{reason}", reason)
          : t("chat.attachmentUploadFailed"),
        meta: t("chat.sourceErrorMeta"),
      }]);
    }
  }

  async function removeComposerAttachment(attachmentId: string) {
    const record = attachmentRecordsRef.current.find((item) => item.attachment_id === attachmentId);
    removeActiveAttachmentId(attachmentId);
    replaceAttachmentRecords(
      attachmentRecordsRef.current.filter((item) => item.attachment_id !== attachmentId),
    );
    if (!record || !agentThreadIdRef.current) return;

    try {
      await deleteJson<{ deleted: boolean }>(
        `/api/agent/threads/${encodeURIComponent(agentThreadIdRef.current)}/attachments/${encodeURIComponent(attachmentId)}`,
      );
    } catch (error) {
      mergeAttachmentRecords([record]);
      addActiveAttachmentIds([attachmentId]);
      setMessages((current) => [...current, {
        role: "agent",
        text: error instanceof ProductApiError && error.status === 409
          ? t("chat.attachmentAlreadySent")
          : t("chat.attachmentDeleteFailed"),
        meta: "ATTACHMENT · DELETE FAILED",
      }]);
    }
  }

  function queueAgentAttachmentUpload(fileList: FileList | null) {
    const files = Array.from(fileList ?? []);
    if (files.length === 0) return;
    setAttachmentUploadBusy(true);
    const pending = appendAsyncTask(
      attachmentUploadRef.current,
      () => uploadAgentAttachments(files),
    );
    attachmentUploadRef.current = pending;
    const settle = () => {
      if (attachmentUploadRef.current === pending) {
        attachmentUploadRef.current = null;
        setAttachmentUploadBusy(false);
      }
    };
    void pending.then(settle, settle);
  }

  async function startNewChat() {
    if (attachmentUploadBusy || attachmentUploadRef.current) return;
    // `+` 不得继承上一次会话选择留下的恢复线索，否则新会话会被旧 run 拉回去。
    threadRestorePrefRef.current = null;
    const leavingThreadId = agentThreadIdRef.current;
    cacheCurrentThreadState(leavingThreadId);
    renderedThreadIdRef.current = null;
    agentEventSourceRef.current?.close();
    streamGenerationRef.current += 1;
    agentThreadIdRef.current = null;
    setActiveThreadId(null);
    setActiveAgentRunId(null);
    setRetryableAgentRunId(null);
    setResumableAgentRunId(null);
    setAgentActivity("");
    agentEventSequenceRef.current = 0;
    processedAgentEventsRef.current.clear();
    replaceAttachmentRecords([]);
    clearActiveAttachments();
    setSelectedText("");
    setDraft("");
    useUiStore.getState().setSelectedModel(null);
    try {
      const thread = await postJson<{ thread_id: string }>("/api/agent/threads", {});
      agentThreadIdRef.current = thread.thread_id;
      setActiveThreadId(thread.thread_id);
      seedThreadPlaceholder(thread.thread_id);
      queryClient.invalidateQueries({ queryKey: ["agent-threads"] });
      void disposeEmptyThread(leavingThreadId);
      setMessages([{
        ...initialAgentMessage,
        text: t("workflow.newConversation").replace(
          "{context}",
          composerPageRef?.title ?? t("reader.workspace"),
        ),
      }]);
      renderedThreadIdRef.current = thread.thread_id;
    } catch {
      setMessages([{ ...initialAgentMessage, text: t("workflow.newConversation").replace("{context}", contextTitle) }]);
    }
  }

  function openSearchResult(result: SearchResult) {
    if (result.page_id) {
      if (diffPanelOpen) leaveDiffPanelForNavigation();
      setSelectedId(result.page_id);
      lastAutoSyncedPageIdRef.current = result.page_id;
      if (!draftRef.current.trim()) {
        setComposerPageRef({ page_id: result.page_id, title: result.title });
      }
      setActiveView("wiki");
    }
  }

  // 工作区文件树打开：wiki 页面走现有阅读器，其余文件走工作区查看器
  function openWorkspaceFile(entry: WorkspaceTreeEntry) {
    if (diffPanelOpen) leaveDiffPanelForNavigation();
    if (isNarrowViewport) setExplorerOpen(false);
    setWorkspaceFileInitialEdit(false);
    setActiveView("wiki");
    if (entry.kind === "file" && entry.type === "md" && entry.path.startsWith("wiki/")) {
      const page = pages.find((candidate) => candidate.path === entry.path);
      if (page) {
        setWorkspaceFile(null);
        setSelectedId(page.page_id);
        lastAutoSyncedPageIdRef.current = page.page_id;
        if (!draftRef.current.trim()) {
          setComposerPageRef({
            page_id: page.page_id,
            title: page.title ?? fileNameForPage(page),
            path: entry.path,
          });
        }
        return;
      }
    }
    lastAutoSyncedPageIdRef.current = "";
    if (!draftRef.current.trim()) {
      setComposerPageRef(null);
    }
    setWorkspaceFile(entry);
  }

  async function openWikiTarget(pageId: string) {
    if (diffPanelOpen) leaveDiffPanelForNavigation();
    setWikiLinkNotice(null);
    const trimmed = pageId.trim();
    const lowered = trimmed.toLowerCase();
    // 优先按页面注册表精确/大小写无关/唯一前缀匹配跳转；找不到时再查工作区树。
    let page =
      pages.find((candidate) => candidate.page_id === trimmed) ??
      pages.find((candidate) => candidate.page_id.toLowerCase() === lowered);
    if (!page && lowered) {
      const prefixMatches = pages.filter((candidate) =>
        candidate.page_id.toLowerCase().startsWith(`${lowered}_`),
      );
      if (prefixMatches.length === 1) {
        page = prefixMatches[0];
      }
    }
    if (page) {
      setWorkspaceFile(null);
      setWorkspaceFileInitialEdit(false);
      setSelectedId(page.page_id);
      lastAutoSyncedPageIdRef.current = page.page_id;
      // Navigating the reader keeps the composer reference in sync when not mid-draft.
      if (!draftRef.current.trim()) {
        setComposerPageRef({
          page_id: page.page_id,
          title: page.title ?? fileNameForPage({ page_id: page.page_id }),
          path: page.path,
        });
      }
      return;
    }
    try {
      const tree = await getJson<WorkspaceTreeEntry[]>("/api/workspace/tree");
      const fileName = `${trimmed}.md`;
      const match = tree.find(
        (entry) => entry.kind === "file"
          && (entry.path === fileName || entry.path.endsWith(`/${fileName}`)),
      );
      if (match) {
        openWorkspaceFile(match);
        return;
      }
      setWikiLinkNotice({ text: `${t("reader.missingLink")}: ${trimmed}` });
    } catch {
      setWikiLinkNotice({ text: `${t("reader.missingLink")}: ${trimmed}` });
    }
  }

  function openDiffPanel() {
    // 打开前把流式积压投完：DiffBrowser 接管视图后聊天不再重绘，积压留在队列里
    // 就会让关闭面板时看到的回答缺最后一段。
    agentChatScheduler.flush();
    // 打开前记录正在查看的页面/文件，关闭时恢复
    setWorkspaceFileInitialEdit(false);
    diffReturnRef.current = { workspaceFile, selectedId };
    setDiffPanelOpen(true);
    setActiveView("wiki");
    setWorkspaceFile(null);
  }

  function closeDiffPanel() {
    setDiffPanelOpen(false);
    const saved = diffReturnRef.current;
    setWorkspaceFile(saved.workspaceFile);
    setSelectedId(saved.selectedId);
  }

  // 面板开着时的新导航（树点击 / wiki 链接 / 命令面板）优先接管阅读器：直接关面板，
  // 并作废打开面板时记的"关闭回旧页"预约，否则用户会被拽回已经离开的旧页。
  function leaveDiffPanelForNavigation() {
    diffReturnRef.current = { workspaceFile: null, selectedId: "" };
    setDiffPanelOpen(false);
  }

  return (
    <main className="app-shell">
      <ZoomController
        zoomInLabel={t("zoom.in")}
        zoomOutLabel={t("zoom.out")}
        resetLabel={t("zoom.reset")}
      />
      <header className="app-titlebar">
        <div className="titlebar-brand">
          <strong>CellWiki</strong>
          {currentKb && (
            <div className="titlebar-kb" ref={kbMenuRef}>
              <button
                type="button"
                className="titlebar-kb-button"
                data-testid="titlebar-kb-switcher"
                aria-haspopup="menu"
                aria-expanded={kbMenuOpen}
                title={`${t("kb.switchLabel")}: ${currentKb.name}`}
                onClick={() => {
                  setKbSwitchError(null);
                  setKbMenuOpen((open) => !open);
                }}
              >
                <Database size={12} />
                <span>{currentKb.name}</span>
                <ChevronDown size={12} />
              </button>
              {kbMenuOpen && (
                <div className="titlebar-kb-menu" role="menu">
                  {kbSwitchError && (
                    <div className="titlebar-kb-error" role="alert">
                      <span>{kbSwitchError}</span>
                      {pendingDiffCount > 0 && (
                        <button
                          type="button"
                          className="inline-settings-jump"
                          onClick={() => {
                            setKbMenuOpen(false);
                            setKbSwitchError(null);
                            openDiffPanel();
                          }}
                        >
                          {t("diff.reviewAction")}
                        </button>
                      )}
                    </div>
                  )}
                  {kbList.map((kb) => (
                    <button
                      key={kb.name}
                      type="button"
                      role="menuitem"
                      className={kb.is_current ? "titlebar-kb-item active" : "titlebar-kb-item"}
                      disabled={kbSwitchingName !== null}
                      onClick={() => void quickSwitchKb(kb.name)}
                    >
                      <span>{kb.name}</span>
                      <small>{kb.total_pages} {t("explorer.pages")}</small>
                    </button>
                  ))}
                  <button
                    type="button"
                    role="menuitem"
                    className="titlebar-kb-manage"
                    onClick={() => {
                      setKbMenuOpen(false);
                      openSettings("workspace");
                    }}
                  >
                    {t("kb.manage")}
                  </button>
                </div>
              )}
            </div>
          )}
        </div>
        <div className="titlebar-status">
          <span className={apiOnline ? "connection online" : "connection"}><i />{apiOnline ? t("app.apiConnected") : t("app.localPreview")}</span>
          {isDesktopRuntime && <span>{t("app.desktop")}</span>}
          <button
            type="button"
            className={`titlebar-diff${diffPanelOpen ? " active" : ""}${pendingDiffCount > 0 ? " has-pending" : ""}`}
            data-testid="topbar-diff-button"
            onClick={() => (diffPanelOpen ? closeDiffPanel() : openDiffPanel())}
            title={t("explorer.pendingDiffsTitle")}
            aria-label={t("explorer.pendingDiffs")}
          >
            <GitPullRequest size={13} />
            <span>{t("explorer.pendingDiffs")}</span>
            {pendingDiffCount > 0 && (
              <b className="diff-badge" data-testid="topbar-diff-count">{pendingDiffCount}</b>
            )}
          </button>
          <button
            type="button"
            className={jobsDrawerOpen ? "titlebar-jobs active" : "titlebar-jobs"}
            data-testid="topbar-jobs-button"
            onClick={() => setJobsDrawerOpen((open) => !open)}
            title={t("nav.jobs")}
            aria-label={t("nav.jobs")}
          >
            <Layers size={13} />
            <span>{t("nav.jobs")}</span>
            {backgroundJobs.badgeCount > 0 && (
              <b className="jobs-badge" data-testid="jobs-badge-count">{backgroundJobs.badgeCount}</b>
            )}
          </button>
          <button
            className="titlebar-refresh"
            onClick={() => void refreshWorkspaceState()}
            disabled={refreshing}
            title={t("app.refresh")}
            aria-label={t("app.refresh")}
          >
            <RefreshCw size={13} className={refreshing ? "spinning" : undefined} />
          </button>
          <ThemeToggle lightLabel={t("theme.switchLight")} darkLabel={t("theme.switchDark")} />
        </div>
      </header>

      <div className="app-body">
        <nav className="icon-rail" aria-label={t("nav.workspace")}>
          <div className="rail-main">
            <button
              className={activeView === "wiki" ? "rail-button active" : "rail-button"}
              onClick={() => {
                if (diffPanelOpen) leaveDiffPanelForNavigation();
                if (activeView === "wiki" && !diffPanelOpen) {
                  handleToggleExplorer();
                } else {
                  setActiveView("wiki");
                  if (isNarrowViewport) setAgentOpen(false);
                  setExplorerOpen(true);
                }
              }}
              title={t("nav.wiki")}
              aria-label={t("nav.wiki")}
            ><PanelLeft size={19} /></button>
            <button
              className={agentOpen && activeView !== "settings" ? "rail-button active" : "rail-button"}
              onClick={() => {
                if (activeView === "settings") {
                  setActiveView("wiki");
                  openAgentPane();
                } else {
                  handleToggleAgent();
                }
              }}
              title={t("nav.agent")}
              aria-label={t("nav.agent")}
            ><MessageSquareText size={19} /></button>
            <button
              className={activeView === "search" ? "rail-button active" : "rail-button"}
              onClick={() => {
                if (diffPanelOpen) leaveDiffPanelForNavigation();
                setActiveView("search");
              }}
              title={t("nav.search")}
              aria-label={t("nav.search")}
            ><Search size={19} /></button>
          </div>
          <div className="rail-bottom">
            <span className={apiOnline ? "rail-health online" : "rail-health"} title={apiOnline ? t("runtime.online") : t("runtime.offline")} />
            <button
              className={activeView === "settings" ? "rail-button active" : "rail-button"}
              onClick={() => {
                if (activeView !== "settings") setSettingsSection("model");
                setActiveView(activeView === "settings" ? "wiki" : "settings");
              }}
              title={t("nav.settings")}
              aria-label={t("nav.settings")}
            ><Settings size={18} /></button>
          </div>
        </nav>

        {activeView === "settings" ? (
          <Suspense fallback={<div className="feature-state">{t("workspace.loading")}</div>}>
            <SettingsView
              initialSection={settingsSection}
              onClose={() => setActiveView("wiki")}
              onWorkspaceSwitched={handleWorkspaceSwitched}
            />
          </Suspense>
        ) : (
        <div className="workbench" ref={workbenchRef}>
          {isNarrowViewport && (explorerOpen || agentOpen) && (
            <div
              className="workbench-drawer-backdrop"
              data-testid="narrow-drawer-backdrop"
              onClick={() => {
                setExplorerOpen(false);
                setAgentOpen(false);
              }}
            />
          )}
          {explorerOpen && (
            <>
              <aside className="file-panel" ref={filePanelRef} style={{ width: leftWidth }}>
                  <>
                <div className="panel-toolbar">
                  <span>{t("explorer.title")}</span>
                </div>
                <div className="file-search">
                  <Search size={14} />
                  <input ref={filterRef} value={filter} onChange={(event) => setFilter(event.target.value)} placeholder={t("explorer.filter")} />
                  {filter && (
                    <button
                      type="button"
                      className="file-search-clear"
                      onClick={() => setFilter("")}
                      title={t("explorer.clearFilter")}
                      aria-label={t("explorer.clearFilter")}
                    >
                      <X size={12} />
                    </button>
                  )}
                </div>

                <div className="file-tree-scroll">
                  <div className="tree-label">{t("explorer.workspace")}</div>
                  <div className="workspace-browser-section">
                    <WorkspaceFileBrowser
                      filter={filter}
                      selectedPath={workspaceSelectedPath}
                      onOpenFile={openWorkspaceFile}
                      refreshSignal={treeRefreshSignal}
                    />
                  </div>
                </div>

                <div className="file-panel-footer">
                  <span>{pages.length} {t("explorer.pages")}</span>
                </div>
                            </>
              </aside>

              <div className="resize-handle" onMouseDown={(event) => beginResize("left", event)} role="separator" aria-label={t("explorer.resize")} />
            </>
          )}

          <section className="reader-panel">
            <div className="reader-toolbar">
              <div className="breadcrumb-path" title={contextPath}>
                <button
                  type="button"
                  className={explorerOpen ? "reader-pane-toggle active" : "reader-pane-toggle"}
                  onClick={handleToggleExplorer}
                  title={t("reader.toggleExplorer")}
                  aria-label={t("reader.toggleExplorer")}
                  aria-pressed={explorerOpen}
                >
                  <PanelLeft size={14} />
                </button>
                <Library size={14} />
                {contextPath.split("/").map((part, index, parts) => (
                  <span
                    key={`${part}-${index}`}
                    className={index === parts.length - 1 ? "breadcrumb-leaf" : "breadcrumb-ancestor"}
                    title={part}
                  >
                    <span className="breadcrumb-part-text">{part}</span>
                    {index < parts.length - 1 && <ChevronRight size={12} />}
                  </span>
                ))}
              </div>
              <div className="reader-toolbar-actions">
                {!diffPanelOpen && activeView !== "search" && !workspaceFile && selectedId && selectedPath.startsWith("wiki/") && (
                  <button
                    type="button"
                    className="reader-edit-button"
                    onClick={() => {
                      setWorkspaceFileInitialEdit(true);
                      setWorkspaceFile({
                        name: selectedPath.split("/").pop() ?? selectedPath,
                        path: selectedPath,
                        kind: "file",
                        type: "md",
                        size: null,
                      });
                    }}
                    title={t("viewer.edit")}
                  >
                    <Pencil size={12} /> {t("viewer.edit")}
                  </button>
                )}
                {!diffPanelOpen && activeView === "wiki" && !workspaceFile && Boolean(selectedId) && (
                  <span className="published-state"><i />{t("reader.published")}</span>
                )}
                <button
                  type="button"
                  className={agentOpen ? "reader-pane-toggle active" : "reader-pane-toggle"}
                  onClick={handleToggleAgent}
                  title={t("reader.toggleAgent")}
                  aria-label={t("reader.toggleAgent")}
                  aria-pressed={agentOpen}
                >
                  <PanelRight size={14} />
                </button>
              </div>
            </div>

            <div className="reader-scroll">
              {workspaceQuery.isLoading ? (
                <div className="feature-state">{t("workspace.loading")}</div>
              ) : workspaceQuery.isError ? (
                <div className="feature-state error">{t("workspace.offline")}</div>
              ) : diffPanelOpen ? (
                <DiffBrowser
                  onExit={closeDiffPanel}
                  onCountChange={setPendingDiffCount}
                  onResolved={() => { void refreshWorkspaceState(); }}
                />
              ) : activeView === "search" ? (
                <SearchWorkspace
                  onOpen={openSearchResult}
                  query={searchQuery}
                  onQueryChange={setSearchQuery}
                />
              ) : workspaceFile ? (
                <div className="workspace-file-preview">
                  <div className="workspace-file-preview-bar">
                    <button onClick={() => { setWorkspaceFileInitialEdit(false); setWorkspaceFile(null); }} title={t("viewer.backToWiki")}><X size={13} /> {t("viewer.back")}</button>
                  </div>
                  <WorkspaceFileViewer
                    entry={workspaceFile}
                    refreshSignal={treeRefreshSignal}
                    initialEditing={workspaceFileInitialEdit}
                    onCancelEdit={() => { setWorkspaceFileInitialEdit(false); setWorkspaceFile(null); }}
                    onOpenDiffs={openDiffPanel}
                    onStagedEdit={(diffId) => {
                      setWorkspaceFileInitialEdit(false);
                      if (workspaceFile.path.startsWith("wiki/")) {
                        setWorkspaceFile(null);
                        setWikiLinkNotice({
                          text: diffId ? `${t("viewer.editSubmitted")} (${diffId})` : t("viewer.editSubmitted"),
                          showDiffAction: true,
                        });
                      }
                      void refreshWorkspaceState();
                    }}
                    onWikiLink={(pageId) => { setWorkspaceFileInitialEdit(false); void openWikiTarget(pageId); }}
                  />
                </div>
              ) : !selectedId ? (
                <div className="feature-state onboarding-empty">
                  <Library size={28} />
                  <strong>{t("reader.emptyTitle")}</strong>
                  <span>{hasEnabledModel ? t("reader.emptyBodyReady") : t("reader.emptyBody")}</span>
                  <div className="onboarding-actions">
                    {hasEnabledModel ? (
                      <button
                        type="button"
                        className="primary"
                        onClick={openAgentPane}
                      >
                        <MessageSquareText size={14} />{t("reader.emptyStartChat")}
                      </button>
                    ) : (
                      <button type="button" className="primary" onClick={() => openSettings("model")}>
                        <Settings size={14} />{t("reader.emptyConfigureModel")}
                      </button>
                    )}
                    <button type="button" onClick={() => openSettings("workspace")}>
                      <Database size={14} />{t("reader.emptySwitchKb")}
                    </button>
                  </div>
                </div>
              ) : pageSwitching ? (
                <div className="feature-state">{t("reader.pageLoading")}</div>
              ) : pageQuery.isError ? (
                <div className="feature-state error">{t("reader.pageError")}</div>
              ) : (
                <article className="wiki-document">
                  {wikiLinkNotice && (
                    <div className="wiki-link-notice" role="status">
                      <span>{wikiLinkNotice.text}</span>
                      <div className="wiki-link-notice-actions">
                        {wikiLinkNotice.showDiffAction && (
                          <button
                            type="button"
                            className="inline-settings-jump"
                            onClick={() => {
                              setWikiLinkNotice(null);
                              openDiffPanel();
                            }}
                          >
                            {t("diff.reviewAction")}
                          </button>
                        )}
                        <button type="button" className="wiki-link-notice-close" onClick={() => setWikiLinkNotice(null)} aria-label={t("diff.close")}><X size={13} /></button>
                      </div>
                    </div>
                  )}
                  <PageProperties frontmatter={detail.frontmatter} label={t("reader.properties")} />
                  {!bodyOwnsTitle && <h1>{selectedTitle}</h1>}
                  <MarkdownReader
                    markdown={detail.markdown}
                    title={selectedTitle}
                    onWikiLink={(pageId) => { void openWikiTarget(pageId); }}
                    onAskSelection={(text) => {
                      openAgentForSelection(text);
                    }}
                    onCheckEvidence={(text) => {
                      openAgentForSelection(text, t("selection.evidencePrompt"));
                    }}
                    onProposeRevision={(text) => {
                      openAgentForSelection(text, t("selection.revisePrompt"));
                    }}
                  />
                </article>
              )}
            </div>
          </section>

          {agentOpen && (
            <>
              <div className="resize-handle" onMouseDown={(event) => beginResize("right", event)} role="separator" aria-label={t("chat.resize")} />

              <aside className="agent-panel" ref={agentPanelRef} style={{ width: rightWidth }}>
                <div className="agent-toolbar">
                  <div className="agent-title"><strong>CewiPilot</strong><small>{t("chat.subtitle")}</small></div>
                  <div className="agent-toolbar-actions">
                    <button className="icon-button" disabled={attachmentUploadBusy} onClick={startNewChat} title={t("chat.new")} aria-label={t("chat.new")}><CirclePlus size={16} /></button>
                  </div>
                </div>
                <ThreadList
                  currentThreadId={activeThreadId}
                  onDelete={deleteAgentThread}
                  onSelect={(thread) => {
                    // 零 run 会话没有 latest_run_id；恢复线索回落到该线程的 localStorage 键。
                    // 点当前会话时 activeThreadId 值不变、effect 不会重跑，滞留的线索会被
                    // 下一次切换（典型是紧接着点 `+`）消费掉，把用户弹回旧会话，因此只在
                    // 真的换会话时武装它。
                    threadRestorePrefRef.current = thread.threadId === activeThreadId
                      ? null
                      : thread.latestRunId;
                    if (thread.threadId !== activeThreadId) {
                      setSelectedText("");
                      useUiStore.getState().setSelectedModel(null);
                    }
                    setActiveThreadId(thread.threadId);
                  }}
                />
                {/* 引用页与附件已在底部输入框 chip 中展示，顶部仅保留划词引用块避免重复占位 */}
                {selectedText && (
                  <div className="agent-context">
                    <div className="agent-context-selection">
                      <blockquote>{selectedText}</blockquote>
                      <button
                        type="button"
                        className="agent-context-clear"
                        onClick={() => setSelectedText("")}
                        title={t("chat.clearReference")}
                        aria-label={t("chat.clearReference")}
                      >
                        <X size={12} />
                      </button>
                    </div>
                  </div>
                )}

            <div className="chat-area">
              <ChatTimeline messages={messages} onJump={jumpToMessage} scrollRef={chatScrollRef} />
              <div className="chat-scroll" ref={chatScrollRef} onScroll={handleChatScroll}>
              <div className="chat-day">{t("chat.session")}</div>
              {messages.map((message, index) => (
                <AgentTranscriptMessage
                  key={`${message.role}-${message.runId ?? "message"}-${index}`}
                  message={message}
                  anchorIndex={index}
                  reasoningTitle={t("chat.reasoning")}
                  reasoningLiveLabel={t("chat.reasoningLive")}
                  runActions={runActionsFor(message.runId ?? null)}
                  onQuestionAnswered={(runId) => { void resumeAfterAnswer(runId); }}
                  onJobWaitDetached={(runId) => {
                    setAgentActivity(t("chat.resuming"));
                    if (!agentEventSourceRef.current) {
                      setAgentBusy(true);
                      void subscribeToAgentRun(runId);
                    }
                  }}
                  onStopWaitingJob={() => { void cancelActiveAgentRun(); }}
                  onOpenJobs={() => setJobsDrawerOpen(true)}
                  onOpenDiffs={openDiffPanel}
                  liveJobsById={liveJobsById}
                />
              ))}
              {orphanRunActions.length > 0 && orphanActionRunId && (
                <AgentRunFootnote
                  runId={orphanActionRunId}
                  status={retryableAgentRunId === orphanActionRunId ? "failed" : "unfinished"}
                  runActions={orphanRunActions}
                />
              )}
              {agentBusy && <div className="agent-thinking"><i /><i /><i /><span>{agentActivity || t("chat.reasoningLive")}</span></div>}
              {waitingOnQuestion && (
                <div className="composer-waiting-hint">{t("chat.waitingForConfirmation")}</div>
              )}
              {waitingOnQuestion
                && !messages.some((message) => message.role === "agent" && message.runId === activeAgentRunId)
                && <QuestionCard runId={activeAgentRunId} onAnswered={(runId) => { void resumeAfterAnswer(runId); }} />}
              </div>
            </div>

            <div className="composer-wrap">
              {pendingDiffCount > 0 && (
                <div className="composer-diff-banner" role="status" data-testid="composer-pending-diff-banner">
                  <GitPullRequest size={13} />
                  <span>{t("diff.composerBanner").replace("{count}", String(pendingDiffCount))}</span>
                  {!diffPanelOpen && (
                    <button type="button" className="inline-settings-jump" onClick={openDiffPanel}>
                      {t("diff.reviewAction")}
                    </button>
                  )}
                </div>
              )}
              <div className="chat-compose">
                {(composerPageRef || activeAttachments.length > 0) && (
                  <div className="composer-reference-row">
                    {composerPageRef && (
                      <span className="composer-chip page-chip">
                        <FileText size={12} />
                        <span>{composerPageRef.title}</span>
                        <button type="button" onClick={() => setComposerPageRef(null)} aria-label={t("chat.clearReference")}><X size={11} /></button>
                      </span>
                    )}
                    {activeAttachments.map((attachment) => (
                      <span className="composer-chip attachment-chip" key={attachment.attachment_id}>
                        <Upload size={12} />
                        <span>{attachment.original_name}</span>
                        <button type="button" onClick={() => void removeComposerAttachment(attachment.attachment_id)} aria-label={t("chat.clearReference")}><X size={11} /></button>
                      </span>
                    ))}
                  </div>
                )}
                <textarea
                  value={draft}
                  onChange={(event) => setDraft(event.target.value)}
                  onKeyDown={(event) => {
                    if (
                      event.key === "Backspace"
                      && !draft
                      && event.currentTarget.selectionStart === 0
                      && event.currentTarget.selectionEnd === 0
                      && (composerPageRef || activeAttachmentIds.length > 0)
                    ) {
                      event.preventDefault();
                      removeLastComposerReference();
                      return;
                    }
                    if (event.key === "Enter" && !event.shiftKey) {
                      event.preventDefault();
                      void sendMessage();
                    }
                  }}
                  placeholder={t("chat.composerPlaceholder")}
                  rows={3}
                />
                <div className="compose-actions">
                  <div className="compose-left">
                    <button
                      type="button"
                      className="compose-tool-button"
                      onClick={() => attachmentRef.current?.click()}
                      title={t("chat.addAttachment")}
                      aria-label={t("chat.addAttachment")}
                    >
                      <CirclePlus size={14} />
                    </button>
                    {activeAttachments.length > 0 && (
                      <span>
                        {language === "en" && activeAttachments.length === 1
                          ? "1 attachment attached"
                          : t("chat.attachmentsAttached").replace("{count}", String(activeAttachments.length))}
                      </span>
                    )}
                  </div>
                  <ContextUsage threadId={activeThreadId} />
                  <ModelSwitcher onOpenSettings={() => openSettings("model")} />
                  {composerAction.kind === "stop" && (
                    // 运行中把发送键**原位**换成停止键：同一个位置、同一个尺寸，只换
                    // 语义色与图标。中断入口必须在注意力焦点上，且要能被读屏与自动化
                    // 按 role+name 找到——实测标题栏那颗 13px 方块两者都做不到（像素
                    // 点击 4 次偏 3 次），所以它已经删了。Esc 是同一动作的键盘入口。
                    <button
                      type="button"
                      className="stop-run"
                      onClick={() => void cancelActiveAgentRun()}
                      title={t("chat.cancelHint")}
                      aria-label={t("chat.cancel")}
                    >
                      <Square size={15} />
                    </button>
                  )}
                  {composerAction.kind === "resume" && (
                    // 中断态且输入框空着：同一个槽位换成「继续」。沿用发送键的强调色
                    // 而不是停止键的危险色——它是"接着走"，不是"危险操作"。用户一旦
                    // 打字，composerActionFor 会把槽位让回发送键。
                    <button
                      type="button"
                      onClick={() => void resumeUnfinishedAgentRun()}
                      title={t("chat.resume")}
                      aria-label={t("chat.resume")}
                    >
                      <Play size={15} />
                    </button>
                  )}
                  {composerAction.kind === "send" && (
                    <button onClick={() => void sendMessage()} disabled={composerAction.disabled} aria-label={t("chat.send")}><Send size={15} /></button>
                  )}
                </div>
                <input
                  ref={attachmentRef}
                  type="file"
                  accept=".pdf,.md,.txt"
                  multiple
                  hidden
                 onChange={(event) => {
                    queueAgentAttachmentUpload(event.currentTarget.files);
                    event.currentTarget.value = "";
                  }}
                />
              </div>
            </div>
          </aside>
            </>
          )}
        </div>
        )}
      </div>
      <CommandPalette onOpen={openSearchResult} />
      {jobsDrawerOpen && (
        <div
          className="jobs-drawer-backdrop"
          onClick={(event) => {
            if (event.target === event.currentTarget) setJobsDrawerOpen(false);
          }}
        >
          <BackgroundJobsPanel
            onClose={() => setJobsDrawerOpen(false)}
            onOpenSettings={() => openSettings("literature")}
            rawSources={rawPdfSources}
            jobs={backgroundJobs.jobs}
            loading={backgroundJobs.loading}
            error={backgroundJobs.error}
            onRefresh={backgroundJobs.refresh}
            onJobUpdated={backgroundJobs.upsertJob}
          />
        </div>
      )}
    </main>
  );
}

/** 从完整事件日志重建单个 run 的聊天内容（剔除同 run 的旧 agent 消息，避免重复追加）。 */
/**
 * Where a replay of ``runId`` belongs in the transcript.
 *
 * 首选该 run 已落库的回答行所在位置。超时/失败的 run 在 ``agent_messages`` 里只有提问
 * 行、没有 assistant 行（实测 2026-09-23 两条 timeout run 就是这样），所以原位只能退到
 * 它自己那条提问行的后面——两者都找不到时才落到末尾（直播中的新 run 正是这一种）。
 */
export function runReplayAnchor(base: ChatMessage[], runId: string): number {
  const durableIndex = base.findIndex(
    (message) => message.role === "agent" && message.runId === runId,
  );
  if (durableIndex >= 0) return durableIndex;
  for (let index = base.length - 1; index >= 0; index -= 1) {
    if (base[index].role === "user" && base[index].runId === runId) return index + 1;
  }
  return base.length;
}

export function rebuildAgentTranscript(
  base: ChatMessage[],
  runId: string,
  events: AgentEvent[],
  labels: AgentRunReducerLabels,
): ChatMessage[] {
  const durable = base.filter((message) => message.role === "agent" && message.runId === runId);
  const anchor = runReplayAnchor(base, runId);
  const stripped = base.filter(
    (message) => !(message.role === "agent" && message.runId === runId),
  );
  const at = Math.min(anchor, stripped.length);
  // 折叠历史 run 时必须在**原位**放一个空壳：reducer 找不到该 run 的消息就把新消息
  // 追加到末尾——直播正好等于末尾，但回放第 N 轮会把它的回答整条挪到最后，历史就
  // 成了"提问全在顶上、回答全在底下"（2026-09-23 实测）。空壳让 reducer 原地更新。
  const seed = [
    ...stripped.slice(0, at),
    { role: "agent", text: "", runId } as ChatMessage,
    ...stripped.slice(at),
  ];
  let transcript = events.reduce(
    (next, event) => reduceAgentRunMessages(next, event, labels),
    seed,
  );
  const answer = durable.map((message) => message.text).find((text) => text.trim().length > 0) ?? "";
  const rebuilt = transcript.filter(
    (message) => message.role === "agent" && message.runId === runId,
  );
  const hasVisible = rebuilt.some(
    (message) => message.text.trim().length > 0 || (message.timeline?.length ?? 0) > 0,
  );
  // 该 run 没有任何可见事件：空壳收掉，别在气泡里留一块空白；持久化的回答（若有）
  // 放回**原位**——放末尾会把历史回答挪到整个转录的最后一条（2026-09-23 实测）。
  if (!hasVisible) {
    const withoutRun = transcript.filter(
      (message) => !(message.role === "agent" && message.runId === runId),
    );
    if (!answer) return withoutRun;
    const insertAt = Math.min(at, withoutRun.length);
    return [
      ...withoutRun.slice(0, insertAt),
      { ...(durable[0] ?? { role: "agent" as const, text: "" }), runId, text: answer },
      ...withoutRun.slice(insertAt),
    ];
  }
  // 事件日志不承载回答（无 final_response / message_delta）时，回放不能把
  // /messages 里已持久化的回答抹掉；回放有回答时仍以回放为准，避免重复文本。
  if (!answer) return transcript;
  const index = transcript.findIndex((message) => message.role === "agent" && message.runId === runId);
  if (index < 0) return transcript;
  const current = transcript[index];
  if (current.text.trim()) return transcript;
  // 气泡在有时间线节点时只渲染时间线，回答必须同时成为其中的 text 节点。
  const timeline = current.timeline?.some((node) => node.kind === "text")
    ? current.timeline
    : [...(current.timeline ?? []), { kind: "text", text: answer } as AgentTimelineNode];
  return [
    ...transcript.slice(0, index),
    { ...current, text: answer, timeline },
    ...transcript.slice(index + 1),
  ];
}
function findNestedString(value: unknown, key: string): string | null {
  if (Array.isArray(value)) {
    for (const item of value) {
      const found = findNestedString(item, key);
      if (found) return found;
    }
  } else if (value && typeof value === "object") {
    const record = value as Record<string, unknown>;
    if (typeof record[key] === "string") return record[key];
    for (const item of Object.values(record)) {
      const found = findNestedString(item, key);
      if (found) return found;
    }
  }
  return null;
}

export function agentRequestFailure(error: unknown, offlineMessage: string) {
  if (error instanceof ProductApiError) {
    return {
      text: error.message,
      meta: `AGENT REQUEST FAILED · HTTP ${error.status}`,
      code: error.code ?? null,
    };
  }
  return { text: offlineMessage, meta: "RUNTIME OFFLINE", code: null };
}

function legacyTerminalEvent(run: AgentRun, sequence: number): AgentEvent {
  return {
    event_id: `legacy-terminal-${run.run_id}-${run.status}`,
    run_id: run.run_id,
    thread_id: run.thread_id,
    sequence,
    type: "run_status",
    message: run.error_message ?? `Run ${run.status}.`,
    data: {
      status: run.status,
      terminal: true,
      error_type: run.error_type ?? null,
      error_message: run.error_message ?? null,
      retryable: run.retryable,
      finished_at: run.finished_at ?? null,
    },
    created_at: run.finished_at ?? new Date().toISOString(),
  };
}

export function formatPropertyValue(value: unknown): string {
  if (value === null || value === undefined) return "null";
  if (typeof value === "string" || typeof value === "number" || typeof value === "boolean") {
    return String(value);
  }
  if (Array.isArray(value)) {
    const hasObject = value.some((item) => item !== null && typeof item === "object");
    return value.map((item) => formatPropertyValue(item)).join(hasObject ? " | " : ", ");
  }
  if (typeof value === "object") {
    const entries = Object.entries(value as Record<string, unknown>);
    if (entries.length === 0) return "{}";
    return entries
      .map(([k, v]) => `${k}: ${formatPropertyValue(v)}`)
      .join(", ");
  }
  return String(value);
}

/** 页头元数据按 Obsidian 的 Properties 表展示：键/值两列，可折叠，不再另设来源台账。 */
function PageProperties({ frontmatter, label }: { frontmatter: Record<string, unknown>; label: string }) {
  const entries = Object.entries(frontmatter);
  if (entries.length === 0) return null;
  return (
    <details className="doc-properties">
      <summary><List size={13} />{label}</summary>
      <div className="doc-properties-table">
        {entries.map(([key, value]) => (
          <div className="doc-property-row" key={key}>
            <span className="doc-property-key">
              <i>{Array.isArray(value) ? "L" : typeof value === "number" ? "N" : value !== null && typeof value === "object" ? "O" : "T"}</i>
              {key}
            </span>
            <span className="doc-property-value">{formatPropertyValue(value)}</span>
          </div>
        ))}
      </div>
    </details>
  );
}


