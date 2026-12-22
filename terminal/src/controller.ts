import { randomBytes } from "node:crypto";
import {
  readFile,
  rm,
  stat as statFile,
  writeFile,
} from "node:fs/promises";
import { tmpdir } from "node:os";
import { extname, join, resolve as resolvePath } from "node:path";

import { DaemonClient, DaemonRequestError } from "./api/client";
import {
  findModelChoice,
  flattenModelChoices,
  modelChoiceMatches,
  type ModelChoice,
} from "./api/model-choices";
import type {
  AgentEvent,
  AgentRun,
  AppSettings,
  BackgroundJob,
  BackgroundJobStatus,
  ContextUsage,
  ConverterTestResult,
  DeleteThreadResult,
  MemoryEntryDetail,
  MemoryOverview,
  MemoryViewContent,
  MessageRecord,
  ModelCatalog,
  ModelSelection,
  Pdf2MdEnvStatus,
  PendingDiffSummary,
  PendingQuestion,
  SettingsScope,
  ThreadAttachment,
  ThreadRecord,
  VlmModelRef,
  WorkspaceEditResult,
  WorkspaceSearchHit,
  KnowledgeBaseListResponse,
  KnowledgeBaseSwitchResponse,
  WorkspaceTreeEntry,
} from "./api/types";
import { parseCommand } from "./commands";
import { redactSecrets } from "./redact";
import { parseDiffFiles } from "./render/diff";
import {
  resolveTheme,
  themeChoices,
  type Theme,
} from "./theme/themes";
import {
  createThemeStore,
  initialThemeId,
  type ThemeStore,
} from "./theme/store";
import {
  DaemonVersionMismatch,
  ensureDaemon,
  readControlToken,
  restartDaemon,
  workspaceStateDir,
} from "./daemon/discovery";
import { runExternalEditor } from "./workspace/editor";
import { listWorkspaceFiles } from "./workspace/files";
import {
  buildSettingsUpdateBody,
  EDITABLE_SETTING_KEYS,
  GLOBAL_ONLY_SETTING_KEYS,
  type EditableSettingKey,
} from "./settings/update-body";

export { EDITABLE_SETTING_KEYS } from "./settings/update-body";
export type { EditableSettingKey } from "./settings/update-body";

export const DEFAULT_CONTEXT_MAX_TOKEN_PRESETS: readonly number[] = [
  200_000,
  400_000,
  512_000,
  1_000_000,
];

const CONTEXT_PRESET_LABELS: Record<number, string> = {
  200_000: "200K",
  400_000: "400K",
  512_000: "512K",
  1_000_000: "1M",
};

export function formatContextPresetLabel(value: number): string {
  const known = CONTEXT_PRESET_LABELS[value];
  if (known) {
    return known;
  }
  if (!Number.isFinite(value) || value <= 0) {
    return String(value);
  }
  const units: ReadonlyArray<{ size: number; suffix: string }> = [
    { size: 1_024 * 1_024, suffix: "M" },
    { size: 1_024, suffix: "K" },
  ];
  for (const { size, suffix } of units) {
    if (value >= size) {
      const scaled = value / size;
      if (Number.isInteger(scaled)) {
        return `${scaled}${suffix}`;
      }
      return String(value);
    }
  }
  return String(value);
}

export interface ClientLike {
  listThreads(): Promise<ThreadRecord[]>;
  createThread(): Promise<string>;
  deleteThread(threadId: string): Promise<DeleteThreadResult>;
  listMessages(threadId: string): Promise<MessageRecord[]>;
  startRun(
    threadId: string,
    message: string,
    requestId: string,
    model?: ModelSelection | null,
    attachmentIds?: string[],
  ): Promise<AgentRun>;
  uploadAttachment(
    threadId: string,
    filePath: string,
  ): Promise<ThreadAttachment[]>;
  listAttachments(threadId: string): Promise<ThreadAttachment[]>;
  deleteAttachment(
    threadId: string,
    attachmentId: string,
  ): Promise<{ deleted: boolean }>;
  getRun(runId: string): Promise<AgentRun>;
  listRuns(limit?: number): Promise<AgentRun[]>;
  listEvents(runId: string, after?: number): Promise<AgentEvent[]>;
  getQuestion(runId: string): Promise<PendingQuestion | null>;
  answerQuestion(
    runId: string,
    answers: string | string[] | null,
    timedOut?: boolean,
  ): Promise<AgentRun>;
  cancelRun(runId: string): Promise<AgentRun>;
  retryRun(runId: string): Promise<AgentRun>;
  resumeRun(runId: string): Promise<AgentRun>;
  detachJobWait(runId: string): Promise<AgentRun>;
  listJobs(options?: {
    status?: BackgroundJobStatus | string;
    sourceId?: string;
    limit?: number;
  }): Promise<BackgroundJob[]>;
  getJob(jobId: string): Promise<BackgroundJob>;
  startPdf2MdJob(sourceId: string, resume?: boolean): Promise<BackgroundJob>;
  retryJob(jobId: string): Promise<BackgroundJob>;
  publishPartialJob(jobId: string): Promise<BackgroundJob>;
  cancelJob(jobId: string): Promise<BackgroundJob>;
  pendingDiffPatch(diffId: string): Promise<string>;
  listPendingDiffs(): Promise<PendingDiffSummary[]>;
  getPendingDiff(diffId: string): Promise<PendingDiffSummary | null>;
  acceptPendingDiff(diffId: string): Promise<unknown>;
  rejectPendingDiff(diffId: string): Promise<unknown>;
  listModelProviders(): Promise<ModelCatalog>;
  setDefaultModel?(
    selection: ModelSelection | null,
    scope?: SettingsScope,
  ): Promise<ModelCatalog>;
  getSettings(): Promise<AppSettings>;
  updateSettings(
    body: Record<string, unknown>,
  ): Promise<AppSettings & { restart_required?: boolean }>;
  testPdf2MdConverter(overrides?: {
    python_path?: string;
    pipeline_path?: string;
    retry_path?: string;
  }): Promise<ConverterTestResult>;
  getPdf2MdEnvStatus?(): Promise<Pdf2MdEnvStatus>;
  contextUsage(threadId: string): Promise<ContextUsage>;
  listMemory(): Promise<MemoryOverview>;
  readMemoryView(fileName: string): Promise<MemoryViewContent>;
  readMemoryEntry(memoryId: string): Promise<MemoryEntryDetail>;
  deleteMemory(memoryId: string): Promise<{ deleted: string }>;
  listKnowledgeBases?(): Promise<KnowledgeBaseListResponse>;
  switchKnowledgeBase?(target: { name?: string; path?: string }): Promise<KnowledgeBaseSwitchResponse>;
  workspaceTree(): Promise<WorkspaceTreeEntry[]>;
  workspaceFile(path: string): Promise<string>;
  workspaceEdit(path: string, content: string): Promise<WorkspaceEditResult>;
  searchWorkspace(query: string, limit?: number): Promise<WorkspaceSearchHit[]>;
  streamEvents(
    runId: string,
    after?: number,
    signal?: AbortSignal,
  ): AsyncGenerator<AgentEvent>;
}

export interface ToolState {
  id: string;
  name: string;
  summary: string;
  status: "running" | "completed" | "failed";
  result?: string;
}

export type Gate =
  | { kind: "diff"; runId: string; diffId: string; patch: string }
  | { kind: "question"; runId: string; question: PendingQuestion };

export type Tone =
  | "user"
  | "assistant"
  | "tool"
  | "error"
  | "dim"
  | "success"
  | "warning";

export interface TranscriptLine {
  id: number;
  text: string;
  tone?: Tone;
}

export type PickerState =
  | { kind: "resume"; query: string; index: number }
  | { kind: "theme"; index: number; originalThemeId: string }
  | { kind: "model"; query: string; index: number }
  | { kind: "context-preset"; index: number; scope?: SettingsScope }
  | {
      kind: "diff";
      diffId: string;
      runId: string;
      title?: string;
      patch: string;
      fileIndex: number;
      scrollOffset: number;
    };

export type ModelPickerItem =
  | { kind: "default" }
  | { kind: "model"; choice: ModelChoice };

export interface TuiState {
  workspace: string;
  activeKb?: string | null;
  connected: boolean;
  connecting: boolean;
  modelLabel: string;
  threadId: string | null;
  threadTitle: string;
  stagedAttachments: ThreadAttachment[];
  threads: ThreadRecord[];
  runId: string | null;
  lastRunId: string | null;
  runStatus: string;
  waitingJobId: string | null;
  waitingJobStatus: string;
  cursor: number;
  streaming: string;
  reasoning: string;
  tools: ToolState[];
  toolHistory: ToolState[];
  verbose: boolean;
  gate: Gate | null;
  picker: PickerState | null;
  themeId: string;
  theme: Theme;
  modelSelection: ModelSelection | null;
  welcome: boolean;
  pendingDeleteThreadId: string | null;
  pendingDiffId: string | null;
  pendingDiffRunId: string | null;
  settings?: AppSettings | null;
  pendingSettingsChange?: {
    key: EditableSettingKey;
    value: unknown;
    scope?: SettingsScope;
  } | null;
  memory?: MemoryOverview | null;
  pendingMemoryDeleteId?: string | null;
  queue: string[];
  transcript: TranscriptLine[];
  contextLabel: string;
  contextDetail: string;
  usageLabel: string;
  error: string | null;
  versionMismatch: DaemonVersionMismatch | null;
  exitRequested: boolean;
}

export interface ControllerOptions {
  clientFactory?: () => Promise<ClientLike>;
  restart?: () => Promise<void>;
  sleep?: (ms: number) => Promise<void>;
  themeStore?: ThemeStore;
  env?: NodeJS.ProcessEnv;
  editor?: (filePath: string, env: NodeJS.ProcessEnv) => Promise<number>;
}

const TERMINAL_STATUSES = new Set([
  "succeeded",
  "failed",
  "cancelled",
  "unfinished",
  "rejected",
]);
const RECONNECT_ATTEMPTS = 5;
// 串行门禁认这些状态为"活跃 run"（daemon 侧 _ensure_single_active_run 的同集），
// 其中 unfinished 会一直挡着新 run，直到续跑、重试或放弃。
const BLOCKING_RUN_STATUSES = new Set([
  "queued",
  "running",
  "retrying",
  "cancelling",
  "waiting_confirmation",
  "waiting_job",
  "unfinished",
]);
// The runtime writes a run's terminal status before publishing its pending
// diff, so a settled run can briefly report no diff; poll a bounded window.
const DIFF_PUBLISH_ATTEMPTS = 6;
const DIFF_PUBLISH_POLL_MS = 600;

export class TuiController {
  workspace: string;
  state: TuiState;

  private client: ClientLike | null = null;
  private readonly listeners = new Set<() => void>();
  private readonly options: ControllerOptions;
  private readonly sleep: (ms: number) => Promise<void>;
  private runTask: Promise<void> | null = null;
  private driverRunning = false;
  private streamMode: "sse" | "poll" = "sse";
  private nextLineId = 1;
  private abortController: AbortController | null = null;
  private fileCache: string[] | null = null;
  private workspaceTreeCache: WorkspaceTreeEntry[] | null = null;
  private lastSearchHits: WorkspaceSearchHit[] = [];
  private modelCatalog: ModelCatalog | null = null;
  private reasoningBuffer = "";
  private reasoningTimer: ReturnType<typeof setTimeout> | null = null;
  private titleRefreshTimer: ReturnType<typeof setTimeout> | null = null;
  private lastContextRefreshAt = 0;
  private pendingCursor = 0;
  private readonly env: NodeJS.ProcessEnv;
  private readonly themeStore: ThemeStore;

  constructor(workspace: string, options: ControllerOptions = {}) {
    this.workspace = workspace;
    this.options = options;
    this.env = options.env ?? process.env;
    this.themeStore = options.themeStore ?? createThemeStore();
    this.sleep =
      options.sleep ?? ((ms) => new Promise((resolve) => setTimeout(resolve, ms)));
    const themeId = initialThemeId(this.themeStore, this.env);
    this.state = {
      workspace,
      connected: false,
      connecting: false,
      modelLabel: "unknown",
      threadId: null,
      threadTitle: "",
      stagedAttachments: [],
      threads: [],
      runId: null,
      lastRunId: null,
      runStatus: "idle",
      waitingJobId: null,
      waitingJobStatus: "",
      cursor: 0,
      streaming: "",
      reasoning: "",
      tools: [],
      toolHistory: [],
      verbose: false,
      gate: null,
      picker: null,
      themeId,
      theme: resolveTheme(themeId, this.env),
      modelSelection: null,
      welcome: true,
      pendingDeleteThreadId: null,
      pendingDiffId: null,
      pendingDiffRunId: null,
      settings: null,
      pendingSettingsChange: null,
      memory: null,
      pendingMemoryDeleteId: null,
      queue: [],
      transcript: [],
      contextLabel: "",
      contextDetail: "",
      usageLabel: "",
      error: null,
      versionMismatch: null,
      exitRequested: false,
    };
  }

  subscribe = (listener: () => void): (() => void) => {
    this.listeners.add(listener);
    return () => this.listeners.delete(listener);
  };

  getSnapshot = (): TuiState => this.state;

  async connect(): Promise<void> {
    this.update({ connecting: true, error: null });
    try {
      this.client = await this.createClient();
      const threads = visibleThreads(await this.client.listThreads());
      // Entering the TUI starts a new conversation; /resume opens an existing one.
      this.update({
        connected: true,
        connecting: false,
        threads,
        threadId: null,
        threadTitle: "",
        stagedAttachments: [],
        welcome: true,
        pendingDeleteThreadId: null,
        versionMismatch: null,
      });
      await this.refreshModel();
      await this.refreshContext();
      const pending = await this.fetchPendingDiffs();
      const newest = pending[0];
      if (newest) {
        this.update({
          pendingDiffId: newest.diff_id,
          pendingDiffRunId: newest.run_id ?? null,
        });
        this.commit(
          `pending diff ${newest.diff_id} - /diff to review`,
          "warning",
        );
      }
    } catch (error) {
      if (error instanceof DaemonVersionMismatch) {
        this.update({ connecting: false, versionMismatch: error });
        return;
      }
      this.update({
        connecting: false,
        connected: false,
        error: error instanceof Error ? error.message : String(error),
      });
    }
  }

  async restart(): Promise<void> {
    this.update({ connecting: true, error: null });
    try {
      if (this.options.restart) {
        await this.options.restart();
      } else {
        await restartDaemon(this.workspace);
      }
      this.update({ versionMismatch: null });
      await this.connect();
    } catch (error) {
      this.update({
        connecting: false,
        error: error instanceof Error ? error.message : String(error),
      });
    }
  }

  async submit(raw: string): Promise<void> {
    const text = raw.trim();
    if (!text) {
      return;
    }
    const diffPicker =
      this.state.picker?.kind === "diff" ? this.state.picker : null;
    if (diffPicker && (text === "1" || text === "2")) {
      const gate = this.state.gate;
      this.update({
        gate:
          gate?.kind === "diff" && gate.diffId === diffPicker.diffId
            ? gate
            : {
                kind: "diff",
                runId: diffPicker.runId,
                diffId: diffPicker.diffId,
                patch: diffPicker.patch,
              },
        picker: null,
      });
      await this.handleGateInput(text);
      return;
    }
    if (this.state.gate) {
      const commandName = parseCommand(text)?.name;
      if (commandName === "/edit" || commandName === "/memory") {
        await this.handleCommand(text);
        return;
      }
      await this.handleGateInput(text);
      return;
    }
    if (text.startsWith("/")) {
      await this.handleCommand(text);
      return;
    }
    if (this.runActive()) {
      this.update({ queue: [...this.state.queue, text] });
      return;
    }
    await this.startMessage(text);
  }

  withdrawQueued(): string | null {
    const queue = [...this.state.queue];
    const message = queue.pop() ?? null;
    this.update({ queue });
    return message;
  }

  toggleVerbose(): void {
    this.update({ verbose: !this.state.verbose });
  }

  async openResumePicker(): Promise<void> {
    if (this.runActive()) {
      this.commit("a run is active; finish or interrupt it first", "warning");
      return;
    }
    let threads: ThreadRecord[];
    try {
      threads = visibleThreads(await this.requireClient().listThreads());
    } catch (error) {
      this.reportError(error);
      return;
    }
    if (threads.length === 0) {
      this.commit("no conversations in this knowledge base", "dim");
      return;
    }
    this.update({ threads, picker: { kind: "resume", query: "", index: 0 } });
  }

  openThemePicker(): void {
    const choices = this.themeChoices();
    const index = Math.max(
      0,
      choices.findIndex((theme) => theme.id === this.state.themeId),
    );
    this.update({
      picker: { kind: "theme", index, originalThemeId: this.state.themeId },
    });
  }

  themeChoices(): Theme[] {
    return themeChoices(this.env);
  }

  async openContextPresetPicker(scope: SettingsScope = "global"): Promise<void> {
    const settings = await this.ensureSettings();
    if (!settings) {
      return;
    }
    const presets = this.contextPresetValues();
    const current = settings.agent_context_max_tokens;
    const currentIndex =
      typeof current === "number" ? presets.indexOf(current) : -1;
    this.update({
      picker: {
        kind: "context-preset",
        index: currentIndex >= 0 ? currentIndex : 0,
        scope,
      },
    });
  }

  private contextPresetValues(): readonly number[] {
    const presets = this.state.settings?.agent_context_max_token_presets;
    return Array.isArray(presets) && presets.length > 0
      ? presets
      : DEFAULT_CONTEXT_MAX_TOKEN_PRESETS;
  }

  private async ensureSettings(): Promise<AppSettings | null> {
    if (this.state.settings) {
      return this.state.settings;
    }
    try {
      const settings = await this.requireClient().getSettings();
      this.update({ settings });
      return settings;
    } catch (error) {
      this.reportError(error);
      return null;
    }
  }

  async openModelPicker(): Promise<void> {
    try {
      this.modelCatalog = await this.requireClient().listModelProviders();
    } catch (error) {
      this.reportError(error);
      return;
    }
    this.update({ modelLabel: this.formatCurrentModelLabel() });
    const items = this.modelPickerItems("");
    this.update({
      picker: {
        kind: "model",
        query: "",
        index: this.currentModelPickerIndex(items),
      },
    });
  }

  async openDiffViewer(diffId?: string, runId?: string): Promise<void> {
    const gate = this.state.gate;
    let targetDiffId =
      diffId?.trim() ||
      (gate?.kind === "diff" ? gate.diffId : this.state.pendingDiffId) ||
      "";
    let targetRunId =
      runId?.trim() ||
      (gate?.kind === "diff" && gate.diffId === targetDiffId
        ? gate.runId
        : this.state.pendingDiffRunId ?? this.state.runId ?? "");

    if (!targetDiffId) {
      const pending = await this.fetchPendingDiffs();
      const newest = pending[0];
      if (!newest) {
        this.commit("no pending diff", "dim");
        return;
      }
      targetDiffId = newest.diff_id;
      targetRunId = newest.run_id ?? targetRunId;
    }

    const freshPatch = await this.requireClient().pendingDiffPatch(targetDiffId);
    const safePatch = redactSecrets(freshPatch);
    const title = this.state.threadTitle.trim();
    this.update({
      pendingDiffId: targetDiffId,
      pendingDiffRunId: targetRunId || null,
      runStatus: "waiting_approval",
      gate: {
        kind: "diff",
        runId: targetRunId,
        diffId: targetDiffId,
        patch: freshPatch,
      },
      picker: {
        kind: "diff",
        diffId: targetDiffId,
        runId: targetRunId,
        ...(title ? { title } : {}),
        patch: safePatch,
        fileIndex: 0,
        scrollOffset: 0,
      },
    });
  }

  modelPickerItems(query: string): ModelPickerItem[] {
    const normalized = query.trim().toLowerCase();
    const items: ModelPickerItem[] = [];
    if (
      !normalized ||
      "use catalog default".includes(normalized) ||
      "default".includes(normalized)
    ) {
      items.push({ kind: "default" });
    }
    for (const choice of this.modelChoices()) {
      if (modelChoiceMatches(choice, normalized)) {
        items.push({ kind: "model", choice });
      }
    }
    return items;
  }

  modelChoices(): ModelChoice[] {
    return flattenModelChoices(this.modelCatalog ?? {});
  }

  private currentModelPickerIndex(items: ModelPickerItem[]): number {
    const selection = this.state.modelSelection;
    if (!selection?.model_id) {
      return 0;
    }
    const index = items.findIndex(
      (item) =>
        item.kind === "model" &&
        item.choice.modelId === selection.model_id &&
        item.choice.providerId === selection.provider_id,
    );
    return index >= 0 ? index : 0;
  }

  private async applyModelById(modelId: string): Promise<void> {
    let argument = modelId.trim();
    let persistScope: SettingsScope | null = null;
    if (argument.startsWith("--default ")) {
      persistScope = "global";
      argument = argument.slice("--default ".length).trim();
    } else if (argument.startsWith("set-default ")) {
      persistScope = "global";
      argument = argument.slice("set-default ".length).trim();
    } else if (argument.startsWith("--workspace-default ")) {
      persistScope = "workspace";
      argument = argument.slice("--workspace-default ".length).trim();
    }

    if (argument.toLowerCase() === "default") {
      if (persistScope === "workspace") {
        await this.persistDefaultModel(null, "workspace");
        return;
      }
      this.setModelSelection(null);
      return;
    }
    if (!this.modelCatalog) {
      try {
        this.modelCatalog = await this.requireClient().listModelProviders();
      } catch (error) {
        this.reportError(error);
        return;
      }
    }
    const choices = this.modelChoices();
    if (choices.length === 0) {
      this.commit("no enabled models in the catalog", "warning");
      return;
    }
    const match = findModelChoice(choices, argument);
    if (!match) {
      this.commit(
        `unknown model: ${argument} (${choices.length} enabled model(s); run /model to pick)`,
        "warning",
      );
      return;
    }
    if (persistScope) {
      await this.persistDefaultModel(match.selection, persistScope);
      return;
    }
    this.setModelSelection(match.selection);
  }

  private async persistDefaultModel(
    selection: ModelSelection | null,
    scope: SettingsScope,
  ): Promise<void> {
    const client = this.requireClient();
    if (!client.setDefaultModel) {
      this.commit("daemon client does not support setting default model", "warning");
      return;
    }
    try {
      this.modelCatalog = await client.setDefaultModel(selection, scope);
      this.update({
        modelSelection: null,
        modelLabel: this.formatCurrentModelLabel(null),
      });
      if (selection?.provider_id && selection.model_id) {
        this.commit(
          `saved ${scope} default model: ${selection.provider_id}/${selection.model_id}`,
          "success",
        );
      } else {
        this.commit(`cleared ${scope} default model override`, "success");
      }
    } catch (error) {
      this.reportError(error);
    }
  }

  private setModelSelection(selection: ModelSelection | null): void {
    this.update({
      modelSelection: selection,
      modelLabel: this.formatCurrentModelLabel(selection),
    });
    this.commit(`model: ${this.state.modelLabel}`, "dim");
  }

  private formatCurrentModelLabel(
    selection: ModelSelection | null = this.state.modelSelection,
  ): string {
    if (selection?.model_id) {
      const prefix = selection.provider_id ? `${selection.provider_id}/` : "";
      return `${prefix}${selection.model_id} (session)`;
    }
    return this.modelCatalog
      ? formatModelLabel(this.modelCatalog)
      : this.state.modelLabel;
  }

  closePicker(): void {
    const picker = this.state.picker;
    if (!picker) {
      return;
    }
    if (picker.kind === "context-preset") {
      this.update({ picker: null });
      return;
    }
    if (picker.kind === "theme") {
      this.previewTheme(picker.originalThemeId);
    }
    this.update({ picker: null });
  }

  setPickerQuery(query: string): void {
    const picker = this.state.picker;
    if (!picker || picker.kind === "diff") {
      return;
    }
    if (picker.kind !== "resume" && picker.kind !== "model") {
      return;
    }
    this.update({ picker: { ...picker, query, index: 0 } });
  }

  movePicker(delta: number): void {
    const picker = this.state.picker;
    if (!picker) {
      return;
    }
    if (picker.kind === "context-preset") {
      const count = this.contextPresetValues().length;
      const index = (picker.index + delta + count) % count;
      this.update({ picker: { ...picker, index } });
      return;
    }
    if (picker.kind === "theme") {
      const choices = this.themeChoices();
      const count = choices.length;
      const index = (picker.index + delta + count) % count;
      this.update({ picker: { ...picker, index } });
      const choice = choices[index];
      if (choice) {
        this.previewTheme(choice.id);
      }
      return;
    }
    if (picker.kind === "model") {
      const count = this.modelPickerItems(picker.query).length;
      if (count === 0) {
        this.update({ picker: { ...picker, index: 0 } });
        return;
      }
      const index = (picker.index + delta + count) % count;
      this.update({ picker: { ...picker, index } });
      return;
    }
    if (picker.kind !== "resume") {
      return;
    }
    const count = filterThreads(this.state.threads, picker.query).length;
    if (count === 0) {
      this.update({ picker: { ...picker, index: 0 } });
      return;
    }
    const index = (picker.index + delta + count) % count;
    this.update({ picker: { ...picker, index } });
  }

  moveDiffFile(delta: number): void {
    const picker = this.state.picker;
    if (picker?.kind !== "diff" || !Number.isFinite(delta)) {
      return;
    }
    const count = parseDiffFiles(picker.patch).length;
    if (count === 0) {
      return;
    }
    const fileIndex =
      (picker.fileIndex + Math.trunc(delta) + count) % count;
    this.update({
      picker: { ...picker, fileIndex, scrollOffset: 0 },
    });
  }

  scrollDiffViewer(delta: number, maxOffset?: number): void {
    const picker = this.state.picker;
    if (picker?.kind !== "diff" || !Number.isFinite(delta)) {
      return;
    }
    const upperBound =
      maxOffset === undefined
        ? Number.POSITIVE_INFINITY
        : Math.max(0, Math.trunc(maxOffset));
    const scrollOffset = Math.min(
      upperBound,
      Math.max(0, picker.scrollOffset + Math.trunc(delta)),
    );
    this.update({ picker: { ...picker, scrollOffset } });
  }

  async confirmPicker(): Promise<void> {
    const picker = this.state.picker;
    if (!picker) {
      return;
    }
    if (picker.kind === "context-preset") {
      const presets = this.contextPresetValues();
      const value = presets[picker.index] ?? presets[0];
      const scope = picker.scope ?? "global";
      this.update({ picker: null });
      if (value === undefined) {
        return;
      }
      await this.sendSettingsUpdate(
        { key: "agent_context_max_tokens", value, scope },
        formatContextPresetLabel(value),
      );
      return;
    }
    if (picker.kind === "theme") {
      const choices = this.themeChoices();
      const choice = choices[picker.index] ?? choices[0];
      if (choice) {
        this.previewTheme(choice.id);
        this.themeStore.save(choice.id);
      }
      this.update({ picker: null });
      return;
    }
    if (picker.kind === "model") {
      const items = this.modelPickerItems(picker.query);
      const item = items[picker.index] ?? items[0];
      this.update({ picker: null });
      if (!item) {
        return;
      }
      this.setModelSelection(item.kind === "model" ? item.choice.selection : null);
      return;
    }
    if (picker.kind !== "resume") {
      return;
    }
    const threads = filterThreads(this.state.threads, picker.query);
    const thread = threads[picker.index] ?? threads[0];
    this.update({ picker: null });
    if (thread) {
      await this.switchThread(thread);
    }
  }

  private previewTheme(themeId: string): void {
    this.update({ themeId, theme: resolveTheme(themeId, this.env) });
  }

  mentionCandidates(query: string): string[] {
    this.fileCache ??= listWorkspaceFiles(this.workspace);
    const normalized = query.toLowerCase();
    return this.fileCache
      .filter((file) => file.toLowerCase().includes(normalized))
      .slice(0, 8);
  }

  async escape(): Promise<void> {
    if (this.state.picker) {
      this.closePicker();
      return;
    }
    const gate = this.state.gate;
    if (gate) {
      if (gate.kind === "diff") {
        this.update({ gate: null });
        this.commit("approval deferred - /diff to review", "warning");
        return;
      }
      try {
        await this.requireClient().answerQuestion(gate.runId, null, true);
      } catch (error) {
        this.reportError(error);
      }
      this.update({ gate: null });
      this.startDriver(gate.runId);
      return;
    }
    if (this.state.runId) {
      try {
        await this.requireClient().cancelRun(this.state.runId);
        this.commit(`interrupting ${this.state.runId}...`, "warning");
      } catch (error) {
        this.reportError(error);
      }
    }
  }

  requestExit(): void {
    this.clearTitleRefreshTimer();
    this.update({ exitRequested: true });
  }

  private clearTitleRefreshTimer(): void {
    if (this.titleRefreshTimer) {
      clearTimeout(this.titleRefreshTimer);
      this.titleRefreshTimer = null;
    }
  }

  private scheduleTitleRefresh(threadId: string | null): void {
    this.clearTitleRefreshTimer();
    if (!threadId) {
      return;
    }
    const timer = setTimeout(() => {
      this.titleRefreshTimer = null;
      if (this.state.threadId === threadId && !this.state.exitRequested) {
        void this.refreshThreads();
      }
    }, 2_500);
    if (typeof (timer as { unref?: () => void }).unref === "function") {
      (timer as { unref: () => void }).unref();
    }
    this.titleRefreshTimer = timer;
  }

  async waitIdle(timeoutMs = 10_000): Promise<boolean> {
    const deadline = Date.now() + timeoutMs;
    while (Date.now() < deadline) {
      const busy = this.driverRunning || this.state.queue.length > 0;
      if (!busy) {
        return true;
      }
      await this.sleep(10);
    }
    return false;
  }

  private async createClient(): Promise<ClientLike> {
    if (this.options.clientFactory) {
      return this.options.clientFactory();
    }
    const coordinates = await ensureDaemon(this.workspace);
    const token = readControlToken(workspaceStateDir(coordinates.workspace));
    if (!token) {
      throw new Error("the CellWiki daemon control token is missing");
    }
    return new DaemonClient(`http://127.0.0.1:${coordinates.port}`, token);
  }

  private requireClient(): ClientLike {
    if (!this.client) {
      throw new Error("not connected to the CellWiki daemon");
    }
    return this.client;
  }

  private runActive(): boolean {
    return this.state.runId !== null;
  }

  private update(patch: Partial<TuiState>): void {
    this.state = { ...this.state, ...patch };
    for (const listener of this.listeners) {
      listener();
    }
  }

  private commit(text: string, tone?: Tone): void {
    const line: TranscriptLine = { id: this.nextLineId++, text, tone };
    this.update({ transcript: [...this.state.transcript, line] });
  }

  private reportError(error: unknown): void {
    const message = error instanceof Error ? error.message : String(error);
    this.update({ error: message });
    this.commit(message, "error");
  }

  private async refreshModel(): Promise<void> {
    try {
      this.modelCatalog = await this.requireClient().listModelProviders();
      this.update({ modelLabel: this.formatCurrentModelLabel() });
    } catch {
      // model display is best effort
    }
  }

  private async refreshContext(): Promise<void> {
    const threadId = this.state.threadId;
    if (!threadId) {
      this.update({ contextLabel: "", contextDetail: "" });
      return;
    }
    try {
      const usage = await this.requireClient().contextUsage(threadId);
      this.update({
        contextLabel: formatContextLabel(usage),
        contextDetail: formatContextDetail(usage),
      });
    } catch {
      this.update({ contextLabel: "", contextDetail: "" });
    }
  }

  private async startMessage(message: string): Promise<void> {
    this.flushReasoning();
    try {
      const client = this.requireClient();
      let threadId = this.state.threadId;
      if (!threadId) {
        threadId = await client.createThread();
        this.update({ threadId, threadTitle: "" });
      }
      this.update({ welcome: false, pendingDeleteThreadId: null });
      this.commit(message, "user");
      const attachmentIds = this.state.stagedAttachments.map(
        (attachment) => attachment.attachment_id,
      );
      const run = await client.startRun(
        threadId,
        message,
        `tui_${Date.now()}_${Math.random().toString(16).slice(2)}`,
        this.state.modelSelection,
        attachmentIds,
      );
      this.update({
        runId: run.run_id,
        lastRunId: run.run_id,
        runStatus: "running",
        waitingJobId: null,
        waitingJobStatus: "",
        cursor: 0,
        streaming: "",
        reasoning: "",
        tools: [],
        error: null,
        ...(attachmentIds.length > 0 ? { stagedAttachments: [] } : {}),
      });
      this.startDriver(run.run_id);
    } catch (error) {
      if (error instanceof DaemonRequestError && error.status === 409) {
        const match = /run_[A-Za-z0-9_]+/.exec(error.message);
        this.reportError(
          match
            ? `${error.message} (active run ${match[0]}; /continue to resume, /cancel to abandon)`
            : error,
        );
        return;
      }
      this.reportError(error);
    }
  }

  private startDriver(runId: string): void {
    this.driverRunning = true;
    this.runTask = this.driveRun(runId).finally(() => {
      this.driverRunning = false;
    });
  }

  private async driveRun(runId: string): Promise<void> {
    if (!runId) {
      this.reportError(new Error("run id is missing"));
      return;
    }
    while (true) {
      const gateOpened = await this.driveOnce(runId);
      if (gateOpened) {
        return;
      }
      let run: AgentRun;
      try {
        run = await this.requireClient().getRun(runId);
      } catch (error) {
        this.reportError(error);
        return;
      }
      if (await this.openGateFromRun(run)) {
        return;
      }
      if (run.status === "waiting_job") {
        const waitingJobId = run.waiting_job_id ?? this.state.waitingJobId;
        this.update({
          runStatus: "waiting_job",
          waitingJobId,
          ...(waitingJobId && !this.state.waitingJobStatus
            ? { waitingJobStatus: formatWaitingJobLabel(waitingJobId, "", "") }
            : {}),
        });
      }
      if (TERMINAL_STATUSES.has(run.status)) {
        await this.completeRun(run);
        return;
      }
      await this.sleep(250);
    }
  }

  private async driveOnce(runId: string): Promise<boolean> {
    if (this.streamMode === "poll") {
      return this.pollOnce(runId);
    }
    const cursor = this.state.cursor;
    this.abortController = new AbortController();
    try {
      for await (const event of this.requireClient().streamEvents(
        runId,
        cursor,
        this.abortController.signal,
      )) {
        if (await this.applyEvent(event)) {
          return true;
        }
      }
    } catch (error) {
      if (error instanceof DaemonRequestError && error.status === 404) {
        this.reportError(error);
        return false;
      }
      this.commit("stream lost; reconnecting...", "warning");
      if (!(await this.reconnect())) {
        this.streamMode = "poll";
        this.commit("SSE unavailable; falling back to polling", "dim");
      }
    } finally {
      this.flushReasoning();
      this.abortController = null;
    }
    return false;
  }

  private async pollOnce(runId: string): Promise<boolean> {
    const client = this.requireClient();
    let run: AgentRun;
    try {
      run = await client.getRun(runId);
      const events = await client.listEvents(runId, this.state.cursor);
      for (const event of events) {
        if (await this.applyEvent(event)) {
          return true;
        }
      }
    } catch (error) {
      this.reportError(error);
      return false;
    } finally {
      this.flushReasoning();
    }
    if (!TERMINAL_STATUSES.has(run.status)) {
      await this.sleep(500);
    }
    return false;
  }

  private async reconnect(): Promise<boolean> {
    for (let attempt = 0; attempt < RECONNECT_ATTEMPTS; attempt += 1) {
      await this.sleep(Math.min(500 * 2 ** attempt, 4_000));
      try {
        this.client = await this.createClient();
        this.commit("reconnected", "success");
        return true;
      } catch {
        // keep retrying within the bound
      }
    }
    this.commit("reconnect failed", "error");
    return false;
  }

  private async applyEvent(event: AgentEvent): Promise<boolean> {
    const message = event.message ?? "";
    const data = event.data ?? {};
    if (event.type === "reasoning_delta") {
      this.pendingCursor = Math.max(this.pendingCursor, event.sequence);
      if (message) {
        this.reasoningBuffer += message;
        this.scheduleReasoningFlush();
      }
      return false;
    }
    this.flushReasoning();
    this.update({ cursor: Math.max(this.state.cursor, event.sequence) });
    switch (event.type) {
      case "message_delta":
        this.update({ streaming: this.state.streaming + message });
        return false;
      case "final_response": {
        const answer =
          message || this.state.streaming || "";
        if (answer) {
          this.commit(answer, "assistant");
        }
        this.update({ streaming: "", reasoning: "" });
        return false;
      }
      case "tool_started": {
        const id = String(data.tool_call_id ?? event.sequence);
        const name = String(data.tool_name ?? "tool");
        this.update({
          tools: [
            ...this.state.tools,
            { id, name, summary: message || name, status: "running" },
          ],
        });
        return false;
      }
      case "tool_completed":
      case "tool_failed": {
        const id = String(data.tool_call_id ?? event.sequence);
        const tools = this.state.tools.filter((tool) => tool.id !== id);
        const failed = event.type === "tool_failed";
        const completed: ToolState = {
          id,
          name: String(data.tool_name ?? "tool"),
          summary: message || "tool finished",
          status: failed ? "failed" : "completed",
          result: message,
        };
        this.update({
          tools,
          toolHistory: [...this.state.toolHistory, completed].slice(-20),
        });
        this.commit(
          `${failed ? "x" : "+"} ${message || "tool finished"}`,
          failed ? "error" : "tool",
        );
        return false;
      }
      case "job_wait_started": {
        const interrupt =
          data.interrupt && typeof data.interrupt === "object"
            ? (data.interrupt as Record<string, unknown>)
            : null;
        const jobId = String(data.job_id ?? interrupt?.job_id ?? "").trim();
        const sourceId = String(data.source_id ?? interrupt?.source_id ?? "").trim();
        const stage = String(data.stage ?? interrupt?.stage ?? "queued").trim();
        const waitingLabel = formatWaitingJobLabel(jobId, sourceId, stage);
        this.update({
          runStatus: "waiting_job",
          waitingJobId: jobId || this.state.waitingJobId,
          waitingJobStatus: waitingLabel,
        });
        this.commit(
          `... waiting for background job ${waitingLabel} (/detach to continue in background)`,
          "dim",
        );
        return false;
      }
      case "background_job_updated": {
        const update = parseBackgroundJobEvent(data, event, this.state.waitingJobId);
        if (update.jobId || update.summaryLabel) {
          this.update({
            ...(update.jobId ? { waitingJobId: update.jobId } : {}),
            ...(update.summaryLabel ? { waitingJobStatus: update.summaryLabel } : {}),
          });
        }
        this.commit(update.timelineLine, update.tone);
        return false;
      }
      case "run_status": {
        const status = String(data.status ?? "");
        if (status) {
          if (status === "waiting_job") {
            const waitingJobId =
              String(data.waiting_job_id ?? data.job_id ?? "").trim() ||
              this.state.waitingJobId;
            const sourceId = String(data.source_id ?? "").trim();
            const stage = String(data.stage ?? "").trim();
            this.update({
              runStatus: status,
              waitingJobId,
              ...(waitingJobId && !this.state.waitingJobStatus
                ? {
                    waitingJobStatus: formatWaitingJobLabel(
                      waitingJobId,
                      sourceId,
                      stage,
                    ),
                  }
                : {}),
            });
          } else {
            this.update({
              runStatus: status,
              waitingJobId: null,
              waitingJobStatus: "",
            });
          }
        }
        if (status === "waiting_confirmation") {
          const question = await this.requireClient().getQuestion(event.run_id);
          if (question) {
            this.update({
              gate: { kind: "question", runId: event.run_id, question },
            });
            return true;
          }
        }
        if (status === "waiting_approval") {
          const run = await this.requireClient().getRun(event.run_id);
          if (run.pending_diff_id) {
            await this.openDiffGate(event.run_id, run.pending_diff_id);
            return true;
          }
        }
        return false;
      }
      case "usage_updated": {
        const cumulative = (data.cumulative ?? {}) as Record<string, unknown>;
        const input = Number(cumulative.input_tokens ?? 0);
        const output = Number(cumulative.output_tokens ?? 0);
        if (input || output) {
          this.update({ usageLabel: `tokens ${input}/${output}` });
        }
        const now = Date.now();
        if (now - this.lastContextRefreshAt >= 2_000) {
          this.lastContextRefreshAt = now;
          void this.refreshContext();
        }
        return false;
      }
      case "context_compaction_started":
        this.commit("... compacting context", "dim");
        return false;
      case "context_compaction_completed":
        this.commit(`... ${formatCompactionEvent(data)}`, "dim");
        void this.refreshContext();
        return false;
      case "progress":
        this.commit(`... ${message || "working"}`, "dim");
        return false;
      case "error":
        this.commit(`error: ${formatProviderError(message)}`, "error");
        return false;
      default:
        return false;
    }
  }

  private scheduleReasoningFlush(): void {
    if (this.reasoningTimer) {
      return;
    }
    this.reasoningTimer = setTimeout(() => {
      this.reasoningTimer = null;
      this.flushReasoning();
    }, 100);
  }

  private flushReasoning(): void {
    if (this.reasoningTimer) {
      clearTimeout(this.reasoningTimer);
      this.reasoningTimer = null;
    }
    const cursor = Math.max(this.state.cursor, this.pendingCursor);
    this.pendingCursor = 0;
    if (!this.reasoningBuffer) {
      if (cursor !== this.state.cursor) {
        this.update({ cursor });
      }
      return;
    }
    const message = this.reasoningBuffer;
    this.reasoningBuffer = "";
    const reasoning = `${this.state.reasoning}${message}`;
    this.update({
      reasoning: reasoning.length > 4_000 ? reasoning.slice(-4_000) : reasoning,
      ...(cursor !== this.state.cursor ? { cursor } : {}),
    });
  }

  private async openGateFromRun(run: AgentRun): Promise<boolean> {
    if (run.status === "waiting_confirmation") {
      const question = await this.requireClient().getQuestion(run.run_id);
      if (question) {
        this.update({
          gate: { kind: "question", runId: run.run_id, question },
        });
        return true;
      }
    }
    if (run.status === "waiting_approval" && run.pending_diff_id) {
      await this.openDiffGate(run.run_id, run.pending_diff_id);
      return true;
    }
    return false;
  }

  private async openDiffGate(runId: string, diffId: string): Promise<void> {
    const patch = await this.requireClient().pendingDiffPatch(diffId);
    this.update({
      pendingDiffId: diffId,
      pendingDiffRunId: runId || this.state.pendingDiffRunId,
      runStatus: "waiting_approval",
      gate: { kind: "diff", runId, diffId, patch },
    });
  }

  private async completeRun(run: AgentRun): Promise<void> {
    this.flushReasoning();
    this.update({
      runId: null,
      runStatus: run.status,
      waitingJobId: null,
      waitingJobStatus: "",
      gate: null,
      pendingDiffId: run.pending_diff_id ?? null,
      pendingDiffRunId: run.pending_diff_id ? run.run_id : null,
      streaming: "",
      reasoning: "",
      tools: [],
    });
    this.commit(formatRunSummary(run), run.status === "failed" ? "error" : "dim");
    await this.refreshContext();
    await this.refreshThreads();
    this.scheduleTitleRefresh(this.state.threadId);
    this.update({ usageLabel: "" });
    await this.afterRunSettled(run, true);
  }

  private async refreshThreads(): Promise<void> {
    const threadId = this.state.threadId;
    if (!threadId) {
      return;
    }
    try {
      const threads = visibleThreads(await this.requireClient().listThreads());
      const current = threads.find((thread) => thread.thread_id === threadId);
      this.update({
        threads,
        threadTitle: current?.title ?? this.state.threadTitle,
      });
    } catch {
      // thread title refresh is best effort
    }
  }

  private async fetchPendingDiffs(): Promise<PendingDiffSummary[]> {
    try {
      const diffs = await this.requireClient().listPendingDiffs();
      return diffs.filter(
        (diff) => diff.status === undefined || diff.status === "pending",
      );
    } catch {
      return [];
    }
  }

  /**
   * One diff's authoritative state. `undefined` means the daemon could not be
   * reached, so callers keep the optimistic fallback; `null` means the diff
   * does not exist (404).
   */
  private async fetchPendingDiff(
    diffId: string,
  ): Promise<PendingDiffSummary | null | undefined> {
    try {
      return await this.requireClient().getPendingDiff(diffId);
    } catch {
      return undefined;
    }
  }

  private async afterRunSettled(
    run: AgentRun,
    awaitPublish = false,
  ): Promise<void> {
    await this.afterDiffSettled(
      run.run_id,
      run.pending_diff_id ?? null,
      awaitPublish,
    );
  }

  private async afterDiffSettled(
    runId: string | null,
    pendingDiffId: string | null = null,
    awaitPublish = false,
  ): Promise<void> {
    const attempts = awaitPublish ? DIFF_PUBLISH_ATTEMPTS : 1;
    let match: PendingDiffSummary | null = null;
    for (let attempt = 0; attempt < attempts; attempt += 1) {
      const pending = await this.fetchPendingDiffs();
      match = this.matchPendingDiff(pending, runId);
      if (!match && pendingDiffId && attempt === 0) {
        // The run record keeps pending_diff_id after the diff is resolved, so
        // the fallback must verify the diff's real state before opening a gate.
        const record = await this.fetchPendingDiff(pendingDiffId);
        if (
          record === undefined ||
          (record !== null &&
            (record.status === undefined || record.status === "pending"))
        ) {
          match = {
            diff_id: pendingDiffId,
            run_id: runId ?? undefined,
            status: "pending",
          };
        }
      }
      if (match) {
        break;
      }
      if (attempt < attempts - 1) {
        await this.sleep(DIFF_PUBLISH_POLL_MS);
      }
    }
    if (match) {
      const gateRunId = match.run_id ?? runId ?? "";
      this.update({
        pendingDiffId: match.diff_id,
        pendingDiffRunId: gateRunId || null,
      });
      await this.openDiffGate(gateRunId, match.diff_id);
      return;
    }
    this.update({ pendingDiffId: null, pendingDiffRunId: null });
    if (this.state.queue.length > 0) {
      const [next, ...rest] = this.state.queue;
      this.update({ queue: rest });
      if (next !== undefined) {
        await this.startMessage(next);
      }
    }
  }

  private matchPendingDiff(
    pending: PendingDiffSummary[],
    runId: string | null,
  ): PendingDiffSummary | null {
    if (runId) {
      return pending.find((diff) => diff.run_id === runId) ?? pending[0] ?? null;
    }
    return pending[0] ?? null;
  }

  /**
   * 审批门里的补丁是开门那一刻的快照。同一个审批单元会在提问挂起与续跑之间被
   * 就地刷新（同一 diff_id 追加提交），门里的预览于是可能落后于真正要判的内容
   * （2026-10-19 实测：门显示 2 文件 +21，daemon 里已是 3 文件 +31）。展示与
   * 判定前都重取一次；取不到时退回缓存，不拿网络抖动挡用户。
   */
  private async refreshDiffPatch(diffId: string, cached: string): Promise<string> {
    let patch: string;
    try {
      patch = await this.requireClient().pendingDiffPatch(diffId);
    } catch {
      return cached;
    }
    if (patch !== cached) {
      const gate = this.state.gate;
      if (gate?.kind === "diff" && gate.diffId === diffId) {
        this.update({ gate: { ...gate, patch } });
      }
    }
    return patch;
  }

  private async handleGateInput(text: string): Promise<void> {
    const gate = this.state.gate;
    if (!gate) {
      return;
    }
    if (gate.kind === "diff") {
      if (text === "1" || text === "2") {
        const fresh = await this.refreshDiffPatch(gate.diffId, gate.patch);
        if (fresh !== gate.patch) {
          // 门开着的时候审批单元被就地刷新过：先让人看到新内容，不替他做判定。
          this.commit(
            "the approval unit changed since this gate opened - review the refreshed diff, then confirm again",
            "warning",
          );
          return;
        }
        try {
          if (text === "1") {
            await this.requireClient().acceptPendingDiff(gate.diffId);
            this.commit(`accepted ${gate.diffId}`, "success");
          } else {
            await this.requireClient().rejectPendingDiff(gate.diffId);
            this.commit(`rejected ${gate.diffId}`, "warning");
          }
        } catch (error) {
          this.reportError(error);
        }
        this.update({
          gate: null,
          pendingDiffId: null,
          pendingDiffRunId: null,
        });
        await this.finishDiffDecision(gate.runId);
        return;
      }
      if (text === "3") {
        const fresh = await this.refreshDiffPatch(gate.diffId, gate.patch);
        const title = this.state.threadTitle.trim();
        this.update({
          picker: {
            kind: "diff",
            diffId: gate.diffId,
            runId: gate.runId,
            ...(title ? { title } : {}),
            patch: redactSecrets(fresh),
            fileIndex: 0,
            scrollOffset: 0,
          },
        });
        return;
      }
      this.commit("choose 1 accept, 2 reject, 3 view diff, or Esc later", "dim");
      return;
    }
    const options = gate.question.options ?? [];
    let answer = text;
    if (/^\d+$/.test(text)) {
      const index = Number(text) - 1;
      const option = options[index];
      if (option?.label) {
        answer = option.label;
      }
    }
    try {
      await this.requireClient().answerQuestion(gate.runId, answer);
    } catch (error) {
      this.reportError(error);
    }
    this.update({ gate: null });
    this.startDriver(gate.runId);
  }

  private async finishDiffDecision(runId: string): Promise<void> {
    if (!runId) {
      await this.afterDiffSettled(null);
      return;
    }
    let run: AgentRun | null = null;
    try {
      run = await this.requireClient().getRun(runId);
    } catch (error) {
      this.reportError(error);
    }
    if (run && typeof run.status === "string") {
      if (TERMINAL_STATUSES.has(run.status)) {
        this.update({ runStatus: run.status });
        await this.afterRunSettled(run);
        return;
      }
      this.startDriver(runId);
      return;
    }
    await this.afterDiffSettled(null);
  }

  private async handleCommand(text: string): Promise<void> {
    const parsed = parseCommand(text);
    if (!parsed) {
      return;
    }
    switch (parsed.name) {
      case "/help":
        for (const line of HELP_LINES) {
          this.commit(line, "dim");
        }
        return;
      case "/new":
        if (this.runActive()) {
          this.commit("a run is active; finish or interrupt it first", "warning");
          return;
        }
        this.clearTitleRefreshTimer();
        this.update({
          threadId: null,
          threadTitle: "",
          stagedAttachments: [],
          contextLabel: "",
          contextDetail: "",
          transcript: [],
          runId: null,
          lastRunId: null,
          runStatus: "idle",
          waitingJobId: null,
          waitingJobStatus: "",
          gate: null,
          streaming: "",
          reasoning: "",
          tools: [],
          usageLabel: "",
          queue: [],
          pendingDeleteThreadId: null,
          pendingMemoryDeleteId: null,
          welcome: true,
        });
        return;
      case "/attach":
        await this.attachFile(parsed.argument);
        return;
      case "/attachments":
        await this.manageAttachments(parsed.argument);
        return;
      case "/tree":
        await this.showWorkspaceTree(parsed.argument);
        return;
      case "/search":
        await this.runWorkspaceSearch(parsed.argument);
        return;
      case "/open":
        await this.openWorkspaceFile(parsed.argument);
        return;
      case "/edit":
        await this.editWorkspaceFile(parsed.argument);
        return;
      case "/delete":
        await this.deleteConversation(parsed.argument);
        return;
      case "/resume":
        await this.resumeSession(parsed.argument);
        return;
      case "/theme":
        this.openThemePicker();
        return;
      case "/clear":
        this.update({ transcript: [], welcome: true });
        return;
      case "/status":
        await this.printStatus();
        return;
      case "/continue":
        await this.recoverRun(true);
        return;
      case "/detach":
        await this.detachJobWait(parsed.argument);
        return;
      case "/retry":
        await this.recoverRun(false);
        return;
      case "/cancel":
        await this.cancelBlockingRun(parsed.argument);
        return;
      case "/jobs":
        await this.handleJobs(parsed.argument);
        return;
      case "/diff":
        if (
          parsed.argument.toLowerCase() === "full" ||
          parsed.argument.toLowerCase() === "view"
        ) {
          await this.openDiffViewer();
        } else if (this.state.pendingDiffId) {
          await this.openDiffGate(
            this.state.pendingDiffRunId ?? this.state.runId ?? "",
            this.state.pendingDiffId,
          );
        } else {
          const pending = await this.fetchPendingDiffs();
          const newest = pending[0];
          if (newest) {
            await this.openDiffGate(newest.run_id ?? "", newest.diff_id);
          } else {
            this.commit("no pending diff", "dim");
          }
        }
        return;
      case "/kb":
        await this.handleKbCommand(parsed.argument);
        return;
      case "/model":
        if (parsed.argument) {
          await this.applyModelById(parsed.argument);
        } else {
          await this.openModelPicker();
        }
        return;
      case "/context": {
        await this.refreshContext();
        this.commit(`context: ${this.state.contextDetail || "unknown"}`, "dim");
        return;
      }
      case "/settings":
        await this.handleSettings(parsed.argument);
        return;
      case "/memory":
        await this.handleMemory(parsed.argument);
        return;
      case "/quit":
        this.requestExit();
        return;
      default:
        this.commit(`unknown command: ${parsed.name}; /help for the list`, "warning");
    }
  }

  private async handleSettings(argument: string): Promise<void> {
    let trimmed = argument.trim();
    if (!trimmed) {
      await this.showSettings();
      return;
    }
    let scope: SettingsScope = "global";
    const firstSpace = trimmed.indexOf(" ");
    const firstToken = firstSpace < 0 ? trimmed : trimmed.slice(0, firstSpace);
    const restAfterFirst =
      firstSpace < 0 ? "" : trimmed.slice(firstSpace + 1).trim();
    if (
      firstToken.toLowerCase() === "--workspace" ||
      firstToken.toLowerCase() === "workspace" ||
      firstToken.toLowerCase() === "--kb" ||
      firstToken.toLowerCase() === "kb"
    ) {
      scope = "workspace";
      trimmed = restAfterFirst;
    } else if (
      firstToken.toLowerCase() === "--global" ||
      firstToken.toLowerCase() === "global"
    ) {
      scope = "global";
      trimmed = restAfterFirst;
    }
    if (!trimmed) {
      await this.showSettings();
      return;
    }
    const spaceIndex = trimmed.indexOf(" ");
    const key = spaceIndex < 0 ? trimmed : trimmed.slice(0, spaceIndex);
    const value = spaceIndex < 0 ? "" : trimmed.slice(spaceIndex + 1).trim();
    if (key.toLowerCase() === "confirm") {
      await this.confirmSettingsChange();
      return;
    }
    if (key.toLowerCase() === "cancel") {
      this.cancelSettingsChange();
      return;
    }
    if (key.toLowerCase() === "test-converter") {
      await this.runConverterTest();
      return;
    }
    if (key.toLowerCase() === "reset") {
      if (!value) {
        this.commit("usage: /settings --kb reset <key>", "warning");
        return;
      }
      if (!(EDITABLE_SETTING_KEYS as readonly string[]).includes(value)) {
        this.commit(`unknown or read-only setting: ${value}`, "warning");
        return;
      }
      const editableResetKey = value as EditableSettingKey;
      if (scope === "workspace" && GLOBAL_ONLY_SETTING_KEYS.has(editableResetKey)) {
        this.commit(
          `${editableResetKey} is global-only and cannot be overridden per knowledge base`,
          "warning",
        );
        return;
      }
      await this.sendSettingsReset(editableResetKey, scope);
      return;
    }
    if (!(EDITABLE_SETTING_KEYS as readonly string[]).includes(key)) {
      this.commit(`unknown or read-only setting: ${key}`, "warning");
      return;
    }
    const editableKey = key as EditableSettingKey;
    if (scope === "workspace" && GLOBAL_ONLY_SETTING_KEYS.has(editableKey)) {
      this.commit(
        `${editableKey} is global-only and cannot be overridden per knowledge base`,
        "warning",
      );
      return;
    }
    if (editableKey === "agent_context_max_tokens") {
      await this.handleContextPresetSetting(value, scope);
      return;
    }
    const parsed = this.parseSettingValue(editableKey, value);
    if (!parsed.ok) {
      this.commit(parsed.message, "warning");
      return;
    }
    if (editableKey === "auto_accept_pending_diffs") {
      this.update({
        pendingSettingsChange: { key: editableKey, value: parsed.value, scope },
      });
      this.commit(
        parsed.value === true
          ? `enabling ${scope} auto-accept lets the system accept published diffs for succeeded/unfinished runs; run /settings confirm to apply, or /settings cancel to abort`
          : `disabling ${scope} auto-accept returns future published diffs to manual review; run /settings confirm to apply, or /settings cancel to abort`,
        "warning",
      );
      return;
    }
    await this.sendSettingsUpdate({ key: editableKey, value: parsed.value, scope });
  }

  private async handleContextPresetSetting(
    value: string,
    scope: SettingsScope = "global",
  ): Promise<void> {
    if (!value) {
      await this.openContextPresetPicker(scope);
      return;
    }
    const settings = await this.ensureSettings();
    if (!settings) {
      return;
    }
    const presets = this.contextPresetValues();
    const tokens = /^\d+$/.test(value) ? Number(value) : Number.NaN;
    if (!Number.isSafeInteger(tokens) || !presets.includes(tokens)) {
      this.commit(this.contextPresetWarning(presets), "warning");
      return;
    }
    await this.sendSettingsUpdate({
      key: "agent_context_max_tokens",
      value: tokens,
      scope,
    });
  }

  private contextPresetWarning(presets: readonly number[]): string {
    const labels = presets.map(formatContextPresetLabel).join(", ");
    return `context window must be one of: ${labels}; run /settings agent_context_max_tokens to choose`;
  }

  private formatSourceTag(settings: AppSettings, key: string): string {
    const source = settings.sources?.[key];
    return source ? ` [${source}]` : "";
  }

  private async showSettings(): Promise<void> {
    if (this.runActive() || this.state.gate) {
      this.commit("a run is active; finish or interrupt it first", "warning");
      return;
    }
    let settings: AppSettings;
    try {
      settings = await this.requireClient().getSettings();
    } catch (error) {
      this.reportError(error);
      return;
    }
    this.update({ settings });
    try {
      this.modelCatalog = await this.requireClient().listModelProviders();
    } catch {
      // fall back to cached catalog
    }
    const selection =
      this.state.modelSelection ?? this.modelCatalog?.default_selection ?? null;
    const activeProvider = selection?.provider_id
      ? (this.modelCatalog?.providers ?? []).find(
          (provider) => provider.id === selection.provider_id,
        )
      : undefined;
    const useCatalogProvider = Boolean(
      activeProvider &&
        (activeProvider.source === "user" ||
          activeProvider.base_url !== undefined ||
          activeProvider.protocol !== undefined ||
          activeProvider.api_key_hint !== undefined),
    );
    const sessionSuffix = this.state.modelSelection?.model_id ? " (session)" : "";
    const modelDisplay = useCatalogProvider && selection?.model_id
      ? `${selection.provider_id}/${selection.model_id}${sessionSuffix}`
      : settings.default_model || settings.openai_model || "not configured";
    const baseUrlDisplay = useCatalogProvider
      ? activeProvider?.base_url || "(default)"
      : settings.openai_base_url || "(default)";
    const protocolDisplay = useCatalogProvider
      ? activeProvider?.protocol || "(default)"
      : settings.openai_api_protocol ?? "(default)";
    const keyLine = useCatalogProvider
      ? activeProvider?.api_key_configured
        ? `api key: configured (${activeProvider.api_key_hint ?? ""}, ${activeProvider.secret_source ?? "provider catalog"})`
        : "api key: not configured (provider catalog)"
      : settings.openai_api_key_configured
        ? `api key: configured (${settings.openai_api_key_hint ?? ""}, ${settings.secret_storage ?? "unknown"})`
        : "api key: not configured";
    if (settings.paths?.global_settings) {
      this.commit(`global config: ${settings.paths.global_settings}`, "dim");
    }
    if (settings.paths?.workspace_settings) {
      this.commit(`knowledge base config: ${settings.paths.workspace_settings}`, "dim");
    }
    this.commit(
      `model: ${modelDisplay}${this.formatSourceTag(settings, "default_model")}`,
      "dim",
    );
    this.commit(`base url: ${baseUrlDisplay}`, "dim");
    this.commit(`protocol: ${protocolDisplay}`, "dim");
    this.commit(
      `context window: ${settings.agent_context_max_tokens ?? "unknown"}${this.formatSourceTag(settings, "agent.context_max_tokens")}`,
      "dim",
    );
    this.commit(
      `log level: ${settings.log_level ?? "unknown"}${this.formatSourceTag(settings, "log_level")}`,
      "dim",
    );
    this.commit(
      `app language: ${settings.app_language ?? "unknown"}${this.formatSourceTag(settings, "ui.language")}`,
      "dim",
    );
    if (settings.ui_theme) {
      this.commit(
        `theme: ${settings.ui_theme}${this.formatSourceTag(settings, "ui.theme")}`,
        "dim",
      );
    }
    this.commit(
      `memory: ${settings.agent_memory_enabled ? "enabled" : "disabled"}${this.formatSourceTag(settings, "memory.enabled")}`,
      "dim",
    );
    this.commit(
      `auto-accept pending diffs: ${settings.auto_accept_pending_diffs ? "enabled" : "disabled"}${this.formatSourceTag(settings, "auto_accept_pending_diffs")}`,
      "dim",
    );
    this.commit(
      `external research: ${settings.enable_external_research ? "enabled" : "disabled"}${this.formatSourceTag(settings, "enable_external_research")}`,
      "dim",
    );
    const vlmLabel = settings.vlm_model
      ? `${settings.vlm_model.provider_id}/${settings.vlm_model.model_id}`
      : "none";
    this.commit(
      `vlm model: ${vlmLabel}${this.formatSourceTag(settings, "vlm_model")}`,
      "dim",
    );
    if (settings.converters?.pdf2md) {
      const pdf2md = settings.converters.pdf2md;
      this.commit(
        `pdf2md converter: ${pdf2md.enabled ? "enabled" : "disabled"} (filter=${pdf2md.filter_size_kb}KB, offline=${pdf2md.offline}, mirror=${Boolean(pdf2md.use_hf_mirror)}, timeout=${pdf2md.timeout_seconds}s)${this.formatSourceTag(settings, "converters.pdf2md.enabled")}`,
        "dim",
      );
      this.commit(
        `pdf2md paths: python=${pdf2md.python_path || "(auto)"}, pipeline=${pdf2md.pipeline_path || "(bundled)"}, retry=${pdf2md.retry_path || "(auto)"}`,
        "dim",
      );
      try {
        const client = this.requireClient();
        if (typeof client.getPdf2MdEnvStatus === "function") {
          const envStatus = await client.getPdf2MdEnvStatus();
          const sizeMb = (envStatus.disk_usage_bytes / (1024 * 1024)).toFixed(1);
          const resolvedTag = `python=${envStatus.resolved.python_source}, pipeline=${envStatus.resolved.pipeline_source}`;
          this.commit(
            `pdf2md managed env: ${envStatus.state} (${resolvedTag}, disk=${sizeMb}MB)`,
            envStatus.state === "ready" ? "success" : "dim",
          );
          if (envStatus.state === "not_installed" && envStatus.resolved.python_source === "none") {
            this.commit(
              "hint: run `cellwiki converter install` (or `--mirror`) in shell to install the isolated pdf2md environment",
              "dim",
            );
          }
        }
      } catch {
        // Optional managed env inspection; omit cleanly on mock or older daemons.
      }
    }
    if (settings.research) {
      const research = settings.research;
      this.commit(
        `research: unpaywall_email=${research.unpaywall_email || "(unset)"}, semantic_scholar_api_key_env=${research.semantic_scholar_api_key_env || "(unset)"}, default_max_results=${research.default_max_results}`,
        "dim",
      );
    }
    this.commit(keyLine, "dim");
    this.commit(
      `edit with /settings [--kb] <key> <value>, /settings --kb reset <key>, or /settings test-converter; editable: ${EDITABLE_SETTING_KEYS.join(", ")}`,
      "dim",
    );
  }

  private async runConverterTest(): Promise<void> {
    let result: ConverterTestResult;
    try {
      result = await this.requireClient().testPdf2MdConverter();
    } catch (error) {
      this.reportError(error);
      return;
    }
    const headerStatus = result.ok ? "PASS" : "FAIL";
    this.commit(
      `pdf2md converter test: ${headerStatus} (${result.enabled ? "enabled" : "disabled"}) - ${result.message}`,
      result.ok ? "success" : "error",
    );
    const checkEntries: Array<{
      name: string;
      check: ConverterTestResult["checks"]["python"];
      allowWarn?: boolean;
    }> = [
      { name: "python", check: result.checks.python },
      { name: "pipeline", check: result.checks.pipeline },
      {
        name: result.checks.retry.inferred ? "retry (inferred)" : "retry",
        check: result.checks.retry,
        allowWarn: Boolean(result.checks.retry.inferred && result.ok),
      },
    ];
    for (const { name, check, allowWarn } of checkEntries) {
      const badge = check.ok ? "PASS" : allowWarn ? "WARN" : "FAIL";
      const pathText = check.path || "(unset)";
      const suffix = check.error ? ` - ${check.error}` : "";
      this.commit(
        `  [${badge}] ${name}: ${pathText}${suffix}`,
        check.ok ? "success" : allowWarn ? "warning" : "error",
      );
    }
    for (const warning of result.warnings ?? []) {
      this.commit(`  warning: ${warning}`, "warning");
    }
  }

  private parseSettingValue(
    key: EditableSettingKey,
    raw: string,
  ):
    | { ok: true; value: string | number | boolean | VlmModelRef | null }
    | { ok: false; message: string } {
    switch (key) {
      case "auto_accept_pending_diffs":
      case "agent_memory_enabled":
      case "enable_external_research":
      case "converters.pdf2md.enabled":
      case "converters.pdf2md.offline":
      case "converters.pdf2md.use_hf_mirror": {
        const normalized = raw.toLowerCase();
        if (normalized === "true") {
          return { ok: true, value: true };
        }
        if (normalized === "false") {
          return { ok: true, value: false };
        }
        return {
          ok: false,
          message: `invalid ${key}: expected true or false`,
        };
      }
      case "vlm_model": {
        const cleaned = raw.trim();
        if (!cleaned) {
          return {
            ok: false,
            message: "invalid vlm_model: expected provider/model or none",
          };
        }
        if (cleaned.toLowerCase() === "none") {
          return { ok: true, value: null };
        }
        const slash = cleaned.indexOf("/");
        if (slash <= 0 || slash === cleaned.length - 1) {
          return {
            ok: false,
            message: "invalid vlm_model: expected provider/model or none",
          };
        }
        const providerId = cleaned.slice(0, slash).trim();
        const modelId = cleaned.slice(slash + 1).trim();
        if (!providerId || !modelId || /\s/.test(providerId)) {
          return {
            ok: false,
            message: "invalid vlm_model: expected provider/model or none",
          };
        }
        return {
          ok: true,
          value: { provider_id: providerId, model_id: modelId },
        };
      }
      case "converters.pdf2md.python_path":
      case "converters.pdf2md.pipeline_path":
      case "converters.pdf2md.retry_path": {
        return { ok: true, value: stripSurroundingQuotes(raw) };
      }
      case "converters.pdf2md.filter_size_kb": {
        const parsed = /^\d+$/.test(raw) ? Number(raw) : Number.NaN;
        if (!Number.isSafeInteger(parsed) || parsed < 0 || parsed > 100_000) {
          return {
            ok: false,
            message:
              "invalid converters.pdf2md.filter_size_kb: expected integer between 0 and 100000",
          };
        }
        return { ok: true, value: parsed };
      }
      case "converters.pdf2md.timeout_seconds": {
        const parsed = /^\d+$/.test(raw) ? Number(raw) : Number.NaN;
        if (!Number.isSafeInteger(parsed) || parsed < 10 || parsed > 86_400) {
          return {
            ok: false,
            message:
              "invalid converters.pdf2md.timeout_seconds: expected integer between 10 and 86400",
          };
        }
        return { ok: true, value: parsed };
      }
      case "research.unpaywall_email": {
        const cleaned = raw.trim();
        if (!cleaned || cleaned.toLowerCase() === "none") {
          return { ok: true, value: "" };
        }
        const atIndex = cleaned.indexOf("@");
        const local = atIndex >= 0 ? cleaned.slice(0, atIndex) : "";
        const domain = atIndex >= 0 ? cleaned.slice(atIndex + 1) : "";
        if (
          /\s/.test(cleaned) ||
          !local ||
          !domain ||
          !domain.includes(".")
        ) {
          return {
            ok: false,
            message:
              "invalid research.unpaywall_email: expected valid email address or none",
          };
        }
        return { ok: true, value: cleaned };
      }
      case "research.semantic_scholar_api_key_env": {
        const cleaned = raw.trim();
        if (!cleaned || cleaned.toLowerCase() === "none") {
          return { ok: true, value: null };
        }
        if (!/^[A-Za-z_][A-Za-z0-9_]*$/.test(cleaned)) {
          return {
            ok: false,
            message:
              "invalid research.semantic_scholar_api_key_env: expected environment variable name or none",
          };
        }
        return { ok: true, value: cleaned };
      }
      case "research.default_max_results": {
        const parsed = /^\d+$/.test(raw) ? Number(raw) : Number.NaN;
        if (!Number.isSafeInteger(parsed) || parsed < 1 || parsed > 100) {
          return {
            ok: false,
            message:
              "invalid research.default_max_results: expected integer between 1 and 100",
          };
        }
        return { ok: true, value: parsed };
      }
      case "log_level":
      case "app_language":
      case "ui_theme": {
        if (raw.length === 0) {
          return {
            ok: false,
            message: `invalid ${key}: value must be a non-empty string`,
          };
        }
        return { ok: true, value: raw };
      }
      case "ui_editor": {
        return { ok: true, value: raw };
      }
      default:
        return {
          ok: false,
          message: `unknown or read-only setting: ${String(key)}`,
        };
    }
  }

  private async sendSettingsReset(
    key: EditableSettingKey,
    scope: SettingsScope,
  ): Promise<boolean> {
    try {
      const body = buildSettingsUpdateBody(this.state.settings, {}, {
        scope,
        resetKeys: [key],
      });
      const result = await this.requireClient().updateSettings(body);
      this.update({ settings: result });
      this.commit(`reset ${scope} override for ${key}`, "success");
      return true;
    } catch (error) {
      if (error instanceof DaemonRequestError && error.status === 422) {
        this.commit(`settings validation failed: ${error.message}`, "warning");
        return false;
      }
      this.reportError(error);
      return false;
    }
  }

  private async sendSettingsUpdate(
    change: {
      key: EditableSettingKey;
      value: unknown;
      scope?: SettingsScope;
    },
    valueLabel?: string,
  ): Promise<boolean> {
    const scope = change.scope ?? "global";
    try {
      let current = this.state.settings ?? null;
      if (!current) {
        current = await this.requireClient().getSettings();
        this.update({ settings: current });
      }
      const body = buildSettingsUpdateBody(
        current,
        { [change.key]: change.value },
        { scope },
      );
      const result = await this.requireClient().updateSettings(body);
      this.update({ settings: result });
      const scopeTag = scope === "workspace" ? " (knowledge base)" : "";
      this.commit(
        `updated ${change.key} = ${valueLabel ?? this.formatSettingValue(change.value)}${scopeTag}`,
        "success",
      );
      if (result.restart_required) {
        this.commit(
          "restart required for some changes to take effect",
          "warning",
        );
      }
      return true;
    } catch (error) {
      if (error instanceof DaemonRequestError && error.status === 409) {
        this.commit(
          "cannot update settings while a run is active",
          "warning",
        );
        return false;
      }
      if (error instanceof DaemonRequestError && error.status === 422) {
        this.commit(
          `settings validation failed: ${error.message}`,
          "warning",
        );
        return false;
      }
      this.reportError(error);
      return false;
    }
  }

  private async confirmSettingsChange(): Promise<void> {
    const pending = this.state.pendingSettingsChange;
    if (!pending) {
      this.commit("no pending settings change", "dim");
      return;
    }
    const updated = await this.sendSettingsUpdate(pending);
    if (updated) {
      this.update({ pendingSettingsChange: null });
    }
  }

  private cancelSettingsChange(): void {
    this.update({ pendingSettingsChange: null });
    this.commit("settings change cancelled", "dim");
  }

  private formatSettingValue(value: unknown): string {
    if (value === null) {
      return "none";
    }
    if (typeof value === "boolean") {
      return value ? "true" : "false";
    }
    if (
      typeof value === "object" &&
      "provider_id" in value &&
      "model_id" in value
    ) {
      const ref = value as VlmModelRef;
      return `${ref.provider_id}/${ref.model_id}`;
    }
    return String(value);
  }

  private async handleMemory(argument: string): Promise<void> {
    if (this.runActive() || this.state.gate) {
      this.commit("a run is active; finish or interrupt it first", "warning");
      return;
    }
    const trimmed = argument.trim();
    const spaceIndex = trimmed.indexOf(" ");
    const subcommand =
      spaceIndex < 0 ? trimmed.toLowerCase() : trimmed.slice(0, spaceIndex).toLowerCase();
    const rest = spaceIndex < 0 ? "" : trimmed.slice(spaceIndex + 1).trim();
    if (!subcommand || subcommand === "list") {
      await this.showMemoryOverview();
      return;
    }
    switch (subcommand) {
      case "view":
        await this.viewMemory(rest);
        return;
      case "delete":
        await this.prepareMemoryDelete(rest);
        return;
      case "confirm":
        await this.confirmMemoryDelete();
        return;
      case "cancel":
        this.cancelMemoryDelete();
        return;
      case "status":
        await this.showMemoryStatus();
        return;
      default:
        this.commit(
          "usage: /memory [list|view|delete|confirm|cancel|status]",
          "warning",
        );
    }
  }

  private async showMemoryOverview(): Promise<void> {
    let memory: MemoryOverview;
    try {
      memory = await this.loadMemory();
    } catch (error) {
      this.reportError(error);
      return;
    }
    this.commit(`enabled: ${memory.status.enabled}`, "dim");
    this.commit(`pending candidates: ${memory.status.pending_candidates}`, "dim");
    this.commit(
      `jobs pending/leased/failed: ${memory.status.jobs_pending}/${memory.status.jobs_leased}/${memory.status.jobs_failed}`,
      "dim",
    );
    for (const view of memory.views) {
      this.commit(
        `${view.file_name}: exists=${view.exists}, updated_at=${view.updated_at ?? "never"}`,
        "dim",
      );
    }
    if (memory.entries.length === 0) {
      this.commit("no memory entries", "dim");
    } else {
      memory.entries.forEach((entry, index) => {
        const edited = entry.user_edited ? " [user-edited]" : "";
        this.commit(
          `${index + 1}. [${entry.kind}] ${entry.title} - ${entry.updated_at}${edited}`,
        );
      });
    }
    this.commit(
      "/memory view <n|summary|index> \u00b7 /memory delete <n|memory_id>",
      "dim",
    );
  }

  private async viewMemory(argument: string): Promise<void> {
    const target = argument.trim();
    if (!target) {
      this.commit("usage: /memory view <n|summary|index>", "warning");
      return;
    }
    const normalized = target.toLowerCase();
    if (normalized === "summary" || normalized === "memory_summary.md") {
      await this.showMemoryFile("memory_summary.md");
      return;
    }
    if (normalized === "index" || normalized === "memory.md") {
      await this.showMemoryFile("MEMORY.md");
      return;
    }
    const index = memoryOrdinal(target);
    if (index === null) {
      this.commit("usage: /memory view <n|summary|index>", "warning");
      return;
    }
    let memory: MemoryOverview;
    try {
      memory = await this.ensureMemory();
    } catch (error) {
      this.reportError(error);
      return;
    }
    const entry = memory.entries[index - 1];
    if (!entry) {
      this.commit("memory entry number out of range", "warning");
      return;
    }
    try {
      const detail = await this.requireClient().readMemoryEntry(entry.memory_id);
      this.commit(
        redactSecrets(`memory ${detail.memory_id} - ${detail.title}`),
        "dim",
      );
      this.commit(redactSecrets(detail.body));
    } catch (error) {
      if (this.isNotFound(error)) {
        this.commit("memory entry no longer exists", "warning");
        return;
      }
      this.reportError(error);
    }
  }

  private async showMemoryFile(fileName: string): Promise<void> {
    try {
      const view = await this.requireClient().readMemoryView(fileName);
      this.commit(redactSecrets(view.file_name), "dim");
      this.commit(redactSecrets(view.content));
    } catch (error) {
      if (this.isNotFound(error)) {
        this.commit(`${fileName} has not been generated yet`, "dim");
        return;
      }
      this.reportError(error);
    }
  }

  private async prepareMemoryDelete(argument: string): Promise<void> {
    const target = argument.trim();
    if (!target) {
      this.commit("usage: /memory delete <n|memory_id>", "warning");
      return;
    }
    let memory: MemoryOverview;
    try {
      memory = await this.ensureMemory();
    } catch (error) {
      this.reportError(error);
      return;
    }
    const index = memoryOrdinal(target);
    const entry =
      index === null
        ? memory.entries.find((candidate) => candidate.memory_id === target)
        : memory.entries[index - 1];
    if (!entry) {
      this.commit(`unknown memory entry: ${target}`, "warning");
      return;
    }
    this.update({ pendingMemoryDeleteId: entry.memory_id });
    this.commit(
      `confirm deletion of memory ${entry.memory_id} (${entry.title}): run /memory confirm to delete, or /memory cancel to abort`,
      "warning",
    );
  }

  private async confirmMemoryDelete(): Promise<void> {
    const memoryId = this.state.pendingMemoryDeleteId;
    if (!memoryId) {
      this.commit("no pending memory deletion", "dim");
      return;
    }
    try {
      await this.requireClient().deleteMemory(memoryId);
      const memory = this.state.memory;
      if (memory) {
        const entries = memory.entries.filter(
          (entry) => entry.memory_id !== memoryId,
        );
        this.update({
          memory: { ...memory, entries, count: entries.length },
          pendingMemoryDeleteId: null,
        });
      } else {
        this.update({ pendingMemoryDeleteId: null });
      }
      this.commit(`deleted memory ${memoryId}`, "success");
    } catch (error) {
      if (this.isNotFound(error)) {
        this.update({ pendingMemoryDeleteId: null });
        this.commit("memory entry no longer exists", "warning");
        return;
      }
      this.reportError(error);
    }
  }

  private cancelMemoryDelete(): void {
    this.update({ pendingMemoryDeleteId: null });
    this.commit("memory deletion cancelled", "dim");
  }

  private async showMemoryStatus(): Promise<void> {
    let memory: MemoryOverview;
    try {
      memory = await this.loadMemory();
    } catch (error) {
      this.reportError(error);
      return;
    }
    const status = memory.status;
    this.commit(`enabled: ${status.enabled}`, "dim");
    this.commit(`auto_extract: ${status.auto_extract}`, "dim");
    this.commit(`pending_candidates: ${status.pending_candidates}`, "dim");
    this.commit(`jobs_pending: ${status.jobs_pending}`, "dim");
    this.commit(`jobs_leased: ${status.jobs_leased}`, "dim");
    this.commit(`jobs_failed: ${status.jobs_failed}`, "dim");
    this.commit(`last_job_status: ${status.last_job_status?.trim() || "none"}`, "dim");
    this.commit(`last_job_error: ${status.last_job_error?.trim() || "none"}`, "dim");
    this.commit(
      `last_consolidated_at: ${status.last_consolidated_at?.trim() || "never"}`,
      "dim",
    );
  }

  private async loadMemory(): Promise<MemoryOverview> {
    const memory = await this.requireClient().listMemory();
    this.update({ memory });
    return memory;
  }

  private async ensureMemory(): Promise<MemoryOverview> {
    return this.state.memory ?? (await this.loadMemory());
  }

  private isNotFound(error: unknown): boolean {
    return error instanceof DaemonRequestError && error.status === 404;
  }

  private async showWorkspaceTree(argument: string): Promise<void> {
    const prefix = normalizeWorkspacePath(argument);
    let entries: WorkspaceTreeEntry[];
    try {
      entries = await this.requireClient().workspaceTree();
    } catch (error) {
      this.reportError(error);
      return;
    }
    entries = entries.map((entry) => ({ ...entry }));
    this.workspaceTreeCache = entries;
    this.mergeWorkspaceFileCache(entries);

    const matching = prefix
      ? entries.filter((entry) => {
          const path = normalizeWorkspacePath(entry.path).toLowerCase();
          const normalizedPrefix = prefix.toLowerCase();
          return (
            path === normalizedPrefix ||
            path.startsWith(`${normalizedPrefix}/`)
          );
        })
      : entries;
    if (matching.length === 0) {
      if (prefix) {
        this.commit(`no knowledge base files matching: ${prefix}`, "warning");
      } else {
        this.commit("knowledge base tree is empty", "dim");
      }
      return;
    }

    const ordered = [...matching].sort((left, right) =>
      left.path.localeCompare(right.path, undefined, { sensitivity: "base" }),
    );
    this.commit(
      prefix ? `knowledge base tree matching: ${prefix}` : "knowledge base tree:",
      "dim",
    );
    for (const entry of ordered) {
      this.commit(
        formatWorkspaceTreeEntry(entry),
        entry.kind === "dir" ? "dim" : undefined,
      );
    }
    this.commit("use /open <path> to view a file", "dim");
  }

  private async runWorkspaceSearch(argument: string): Promise<void> {
    const query = stripSurroundingQuotes(argument).trim();
    if (!query) {
      this.commit("usage: /search <query>", "warning");
      return;
    }

    let hits: WorkspaceSearchHit[];
    try {
      hits = await this.requireClient().searchWorkspace(query);
    } catch (error) {
      this.reportError(error);
      return;
    }
    this.lastSearchHits = hits.map((hit) => ({ ...hit }));
    if (hits.length === 0) {
      this.commit(`no results for: ${query}`, "dim");
      return;
    }

    this.commit(`search results for: ${query}`, "dim");
    hits.forEach((hit, index) => {
      this.commit(
        formatWorkspaceSearchHit(index, hit, this.searchHitPath(hit)),
      );
    });
    this.commit(
      "use /open <number|path> to view a search result or workspace file",
      "dim",
    );
  }

  private async openWorkspaceFile(argument: string): Promise<void> {
    const requested = normalizeWorkspacePath(argument);
    if (!requested) {
      this.commit("usage: /open <path|search-number>", "warning");
      return;
    }

    let target = requested;
    if (/^[1-9]\d*$/.test(requested)) {
      const hit = this.lastSearchHits[Number(requested) - 1];
      if (hit) {
        target = this.searchHitPath(hit) || requested;
      }
    }

    if (target.toLowerCase().endsWith(".pdf")) {
      this.commit(
        `PDF preview is not supported in TUI; open ${target} in desktop or external viewer`,
        "warning",
      );
      return;
    }

    let content: string;
    try {
      content = await this.requireClient().workspaceFile(target);
    } catch (error) {
      if (error instanceof DaemonRequestError && error.status === 404) {
        this.commit(`knowledge base file not found: ${target}`, "warning");
        return;
      }
      if (error instanceof DaemonRequestError && error.status === 422) {
        const cleaned = error.message.replace(/^daemon request failed \(\d+\):\s*/i, "");
        if (/path does not exist|file not found/i.test(cleaned)) {
          this.commit(`knowledge base file not found: ${target}`, "warning");
          return;
        }
        this.commit(`cannot open ${target}: ${cleaned}`, "warning");
        return;
      }
      this.reportError(error);
      return;
    }

    this.commit(
      `─── ${target} (${countTextLines(content)} lines) ───`,
      "dim",
    );
    this.commit(redactSecrets(content) || "(empty file)");
  }

  private async editWorkspaceFile(argument: string): Promise<void> {
    if (!argument.trim()) {
      this.commit("usage: /edit <path>", "warning");
      return;
    }
    if (this.runActive() || this.state.gate) {
      this.commit("a run is active; finish or interrupt it first", "warning");
      return;
    }

    const target = normalizeEditPath(argument);
    if (!target) {
      this.commit(
        "only paths relative to the knowledge base can be edited",
        "warning",
      );
      return;
    }
    if (!/\.(?:md|txt)$/i.test(target)) {
      this.commit(
        "only .md and .txt files can be edited in the TUI",
        "warning",
      );
      return;
    }

    let original: string;
    try {
      original = await this.requireClient().workspaceFile(target);
    } catch (error) {
      this.reportError(error);
      return;
    }

    const extension = extname(target).toLowerCase();
    const tempPath = join(
      tmpdir(),
      `cellwiki-edit-${randomBytes(8).toString("hex")}${extension}`,
    );
    try {
      await writeFile(tempPath, original, "utf8");
      const editor = this.options.editor ?? runExternalEditor;
      const code = await editor(tempPath, this.env);
      if (code !== 0) {
        this.commit(
          `editor exited with code ${code}; no changes submitted`,
          "warning",
        );
        return;
      }

      const updated = await readFile(tempPath, "utf8");
      if (Buffer.from(original, "utf8").equals(Buffer.from(updated, "utf8"))) {
        this.commit("no changes; nothing to submit", "dim");
        return;
      }

      await this.submitWorkspaceEdit(target, updated);
    } catch (error) {
      this.reportError(error);
    } finally {
      await rm(tempPath, { force: true }).catch(() => undefined);
    }
  }

  private async submitWorkspaceEdit(
    path: string,
    content: string,
  ): Promise<void> {
    let result: WorkspaceEditResult;
    try {
      result = await this.requireClient().workspaceEdit(path, content);
    } catch (error) {
      if (error instanceof DaemonRequestError && error.status === 409) {
        this.reportError(
          new Error(
            "cannot submit edit: a run is active; finish or interrupt it first",
          ),
        );
        return;
      }
      if (error instanceof DaemonRequestError && error.status === 422) {
        this.reportError(
          new Error("cannot submit edit: path or content is invalid"),
        );
        return;
      }
      this.reportError(error);
      return;
    }

    this.update({
      pendingDiffId: result.pending_diff_id ?? null,
      pendingDiffRunId: result.pending_diff_id ? result.run_id : null,
    });
    if (result.pending_diff_id) {
      await this.openDiffGate(result.run_id, result.pending_diff_id);
      this.commit(
        `submitted edit for ${path} (run ${result.run_id})`,
        "success",
      );
      return;
    }
    this.commit(
      `submitted edit for ${path}; no pending diff published`,
      "warning",
    );
  }

  private mergeWorkspaceFileCache(entries: WorkspaceTreeEntry[]): void {
    const discovered = entries
      .filter((entry) => entry.kind === "file")
      .map((entry) => normalizeWorkspacePath(entry.path))
      .filter(Boolean)
      .sort((left, right) =>
        left.localeCompare(right, undefined, { sensitivity: "base" }),
      );
    const merged = new Set(this.fileCache ?? []);
    for (const path of discovered) {
      merged.add(path);
    }
    this.fileCache = [...merged].sort((left, right) =>
      left.localeCompare(right, undefined, { sensitivity: "base" }),
    );
  }

  private searchHitPath(hit: WorkspaceSearchHit): string {
    const pageId = normalizeWorkspacePath(hit.page_id ?? hit.document_id ?? "");
    if (!pageId) {
      return "";
    }
    const knownFiles = (this.workspaceTreeCache ?? [])
      .filter((entry) => entry.kind === "file")
      .map((entry) => normalizeWorkspacePath(entry.path));
    const direct = knownFiles.find((path) => path === pageId);
    if (direct) {
      return direct;
    }
    if (pageId.toLowerCase().endsWith(".md")) {
      return pageId;
    }

    const relative = pageId.startsWith("wiki/")
      ? `${pageId}.md`
      : `wiki/${pageId}.md`;
    const exact = knownFiles.find((path) => path === relative);
    if (exact) {
      return exact;
    }
    const suffix = `/${pageId}.md`;
    return (
      knownFiles.find(
        (path) => path.startsWith("wiki/") && path.endsWith(suffix),
      ) ?? relative
    );
  }

  private async attachFile(argument: string): Promise<void> {
    const cleaned = stripSurroundingQuotes(argument);
    if (!cleaned) {
      this.commit("usage: /attach <file-path>", "warning");
      return;
    }
    if (this.runActive()) {
      this.commit("a run is active; finish or interrupt it first", "warning");
      return;
    }

    const filePath = resolvePath(this.workspace, cleaned);
    let fileStat;
    try {
      fileStat = await statFile(filePath);
    } catch (error) {
      const code =
        error && typeof error === "object" && "code" in error
          ? String(error.code)
          : "";
      const message =
        code === "ENOENT"
          ? `attachment not found: ${filePath}`
          : `cannot inspect attachment ${filePath}: ${
              error instanceof Error ? error.message : String(error)
            }`;
      this.commit(message, "warning");
      return;
    }
    if (!fileStat.isFile()) {
      this.commit(`attachment is not a regular file: ${filePath}`, "warning");
      return;
    }

    try {
      const client = this.requireClient();
      let threadId = this.state.threadId;
      if (!threadId) {
        threadId = await client.createThread();
        this.update({ threadId, threadTitle: "" });
      }
      const uploaded = await client.uploadAttachment(threadId, filePath);
      if (uploaded.length === 0) {
        this.commit("attachment upload returned no records", "warning");
        return;
      }
      const knownIds = new Set(
        this.state.stagedAttachments.map(
          (attachment) => attachment.attachment_id,
        ),
      );
      const additions: ThreadAttachment[] = [];
      for (const attachment of uploaded) {
        if (!knownIds.has(attachment.attachment_id)) {
          knownIds.add(attachment.attachment_id);
          additions.push(attachment);
        }
      }
      if (additions.length > 0) {
        this.update({
          stagedAttachments: [...this.state.stagedAttachments, ...additions],
        });
      }
      for (const attachment of uploaded) {
        this.commit(formatAttachmentConfirmation(attachment), "success");
      }
      this.commit(
        "sending the next message will include it automatically; to promote it to a formal raw/<source_id>/ source, ask the Agent to call promote_attachment.",
        "dim",
      );
    } catch (error) {
      this.reportError(error);
    }
  }

  private async manageAttachments(argument: string): Promise<void> {
    const trimmed = argument.trim();
    if (!trimmed || trimmed.toLowerCase() === "list") {
      await this.showAttachments();
      return;
    }
    const match = /^(\S+)(?:\s+([\s\S]*))?$/.exec(trimmed);
    const subcommand = (match?.[1] ?? "").toLowerCase();
    const target = (match?.[2] ?? "").trim();
    if (subcommand === "remove" || subcommand === "delete") {
      await this.removeAttachment(target, subcommand);
      return;
    }
    if (subcommand === "clear") {
      await this.clearStagedAttachments();
      return;
    }
    this.commit(
      "usage: /attachments [list|remove <id|index>|delete <id|index>|clear]",
      "warning",
    );
  }

  private async deleteConversation(argument: string): Promise<void> {
    const normalized = argument.trim().toLowerCase();
    if (normalized === "cancel" || normalized === "no") {
      if (this.state.pendingDeleteThreadId) {
        this.update({ pendingDeleteThreadId: null });
        this.commit("thread deletion cancelled", "dim");
      } else {
        this.commit("no pending thread deletion", "dim");
      }
      return;
    }
    if (normalized === "confirm" || normalized === "yes") {
      await this.confirmDeleteConversation();
      return;
    }
    if (this.runActive()) {
      this.commit("a run is active; finish or interrupt it first", "warning");
      return;
    }

    if (!argument) {
      const threadId = this.state.threadId;
      if (!threadId) {
        this.commit("no active conversation to delete", "dim");
        return;
      }
      this.promptDeleteConversation(threadId, this.state.threadTitle);
      return;
    }

    let threads: ThreadRecord[];
    try {
      threads = visibleThreads(await this.requireClient().listThreads());
      this.update({ threads });
    } catch (error) {
      this.reportError(error);
      return;
    }

    if (/^[1-9]\d*$/.test(argument)) {
      const thread = threads[Number(argument) - 1];
      if (!thread) {
        this.commit("session number out of range", "warning");
        return;
      }
      this.promptDeleteConversation(thread.thread_id, thread.title ?? "");
      return;
    }

    const thread = threads.find(
      (candidate) => candidate.thread_id === argument,
    );
    this.promptDeleteConversation(argument, thread?.title ?? "");
  }

  private promptDeleteConversation(threadId: string, title: string): void {
    this.update({ pendingDeleteThreadId: threadId });
    const label = title ? ` (${title})` : "";
    this.commit(
      `confirm permanent deletion of ${threadId}${label}: run /delete confirm to delete, or /delete cancel to abort`,
      "warning",
    );
  }

  private async confirmDeleteConversation(): Promise<void> {
    const threadId = this.state.pendingDeleteThreadId;
    if (!threadId) {
      this.commit(
        "no pending thread deletion; run /delete [n|thread_id] first",
        "warning",
      );
      return;
    }
    if (this.runActive()) {
      this.commit("a run is active; finish or interrupt it first", "warning");
      return;
    }

    let result: DeleteThreadResult;
    try {
      result = await this.requireClient().deleteThread(threadId);
    } catch (error) {
      if (
        error instanceof DaemonRequestError &&
        (error.status === 409 || error.status === 404)
      ) {
        this.update({ pendingDeleteThreadId: null });
        this.reportError(
          new Error(`cannot delete conversation ${threadId}: ${error.message}`),
        );
      } else {
        this.reportError(error);
      }
      return;
    }

    const deletingCurrent = this.state.threadId === threadId;
    this.update({
      pendingDeleteThreadId: null,
      threads: this.state.threads.filter(
        (thread) => thread.thread_id !== threadId,
      ),
      ...(deletingCurrent
        ? {
            threadId: null,
            threadTitle: "",
            stagedAttachments: [],
            contextLabel: "",
            contextDetail: "",
            runId: null,
            lastRunId: null,
            runStatus: "idle",
            gate: null,
            streaming: "",
            reasoning: "",
            tools: [],
            usageLabel: "",
            queue: [],
            welcome: true,
            transcript: [],
          }
        : {}),
    });
    this.commit(
      `deleted conversation ${threadId} (${result.deleted_runs} run(s))`,
      "success",
    );
  }

  private async showAttachments(): Promise<void> {
    const staged = this.state.stagedAttachments;
    if (!this.state.threadId && staged.length === 0) {
      this.commit("no attachments in this conversation", "dim");
      return;
    }

    let listed: ThreadAttachment[] = [];
    if (this.state.threadId) {
      try {
        listed = await this.requireClient().listAttachments(
          this.state.threadId,
        );
      } catch {
        // keep the locally staged records available when listing fails
      }
    }
    const attachments = mergeAttachments(listed, staged);
    if (attachments.length === 0) {
      this.commit("no attachments in this conversation", "dim");
      return;
    }
    attachments.forEach((attachment, index) => {
      this.commit(
        `${index + 1}. ${attachment.original_name} (${attachment.attachment_id}) ${attachmentStatus(attachment, staged)}`,
        "dim",
      );
    });
  }

  private async removeAttachment(
    argument: string,
    subcommand: string,
  ): Promise<void> {
    if (!argument) {
      this.commit(`usage: /attachments ${subcommand} <id|index>`, "warning");
      return;
    }
    const threadId = this.state.threadId;
    if (!threadId) {
      this.commit("no attachments in this conversation", "dim");
      return;
    }

    let listed: ThreadAttachment[] = [];
    try {
      listed = await this.requireClient().listAttachments(threadId);
    } catch {
      // staged records are still enough for id and index matching
    }
    const target = findAttachmentTarget(
      argument,
      this.state.stagedAttachments,
      listed,
    );
    if (!target) {
      this.commit(`attachment not found: ${argument}`, "warning");
      return;
    }

    try {
      await this.requireClient().deleteAttachment(
        threadId,
        target.attachment_id,
      );
      this.update({
        stagedAttachments: this.state.stagedAttachments.filter(
          (attachment) => attachment.attachment_id !== target.attachment_id,
        ),
      });
      this.commit(
        `removed attachment ${target.original_name} (${target.attachment_id})`,
        "success",
      );
    } catch (error) {
      if (error instanceof DaemonRequestError && error.status === 409) {
        this.commit(
          `attachment ${target.original_name} (${target.attachment_id}) was already sent with a message and cannot be deleted`,
          "warning",
        );
        return;
      }
      this.reportError(error);
    }
  }

  private async clearStagedAttachments(): Promise<void> {
    const staged = [...this.state.stagedAttachments];
    if (staged.length === 0) {
      this.commit("no staged attachments", "dim");
      return;
    }
    const threadId = this.state.threadId;
    if (threadId) {
      for (const attachment of staged) {
        try {
          await this.requireClient().deleteAttachment(
            threadId,
            attachment.attachment_id,
          );
          this.commit(
            `removed attachment ${attachment.original_name} (${attachment.attachment_id})`,
            "success",
          );
        } catch (error) {
          if (error instanceof DaemonRequestError && error.status === 409) {
            this.commit(
              `attachment ${attachment.original_name} (${attachment.attachment_id}) was already sent with a message and cannot be deleted`,
              "warning",
            );
          } else {
            this.reportError(error);
          }
        }
      }
    }
    this.update({ stagedAttachments: [] });
  }

  private async resumeSession(argument: string): Promise<void> {
    if (this.runActive()) {
      this.commit("a run is active; finish or interrupt it first", "warning");
      return;
    }
    if (!argument) {
      await this.openResumePicker();
      return;
    }
    const threads = visibleThreads(await this.requireClient().listThreads());
    if (threads.length === 0) {
      this.commit("no conversations in this knowledge base", "dim");
      return;
    }
    const index = Number(argument) - 1;
    const thread = threads[index];
    if (!thread) {
      this.commit("session number out of range", "warning");
      return;
    }
    await this.switchThread(thread);
  }

  private async switchThread(thread: ThreadRecord): Promise<void> {
    this.clearTitleRefreshTimer();
    this.update({
      threadId: thread.thread_id,
      threadTitle: thread.title ?? "",
      stagedAttachments: [],
      transcript: [],
      picker: null,
      welcome: false,
      pendingDeleteThreadId: null,
      pendingMemoryDeleteId: null,
    });
    const messages = await this.requireClient().listMessages(thread.thread_id);
    for (const message of messages.slice(-20)) {
      if (message.role === "user" && message.content) {
        this.commit(message.content, "user");
      } else if (message.role === "assistant" && message.content) {
        this.commit(message.content, "assistant");
      }
    }
    await this.refreshContext();
  }

  private async recoverRun(resume: boolean): Promise<void> {
    // 当前会话没有 run 可恢复时，退回到"挡着工作区的那条 run"：串行门禁是
    // 工作区级的，用户换了会话也照样被它挡住，只报"no run to recover"等于把
    // 出路藏起来（2026-10-19 实测：409 让看 /status，而 /status 当时不显示它）。
    const runId =
      this.state.runId ?? this.state.lastRunId ?? (await this.blockingRunId());
    if (!runId) {
      this.commit("no run to recover", "dim");
      return;
    }
    if (this.runActive()) {
      this.commit("a run is already active", "warning");
      return;
    }
    const run = await this.requireClient().getRun(runId);
    if (resume && run.status === "unfinished") {
      await this.requireClient().resumeRun(runId);
      this.update({ runId, runStatus: "running" });
      this.startDriver(runId);
      return;
    }
    if (!resume && run.retryable) {
      await this.requireClient().retryRun(runId);
      this.update({ runId, runStatus: "retrying" });
      this.startDriver(runId);
      return;
    }
    this.commit(
      `run ${runId} is ${run.status}; nothing to ${resume ? "resume" : "retry"}`,
      "dim",
    );
  }

  private async printStatus(): Promise<void> {
    await this.refreshContext();
    await this.refreshThreads();
    this.commit(`knowledge base: ${this.state.workspace}`, "dim");
    this.commit(
      `thread: ${this.state.threadTitle || this.state.threadId || "(new)"}`,
      "dim",
    );
    this.commit(`model: ${this.state.modelLabel}`, "dim");
    this.commit(
      `run: ${this.state.runStatus}${this.state.runId ? ` (${this.state.runId})` : ""}`,
      "dim",
    );
    if (this.state.contextLabel) {
      this.commit(`context: ${this.state.contextLabel}`, "dim");
    }
    if (this.state.stagedAttachments.length > 0) {
      this.commit(
        `attachments: ${this.state.stagedAttachments.length} staged`,
        "dim",
      );
    }
    if (this.state.pendingDiffId) {
      this.commit(`pending diff: ${this.state.pendingDiffId} (/diff)`, "dim");
    }
    if (this.state.waitingJobId) {
      this.commit(
        `waiting job: ${this.state.waitingJobStatus || this.state.waitingJobId} (/detach to continue in background)`,
        "dim",
      );
    }
    const blocking = await this.blockingRun();
    if (blocking) {
      if (blocking.status === "waiting_job") {
        this.commit(
          `blocking run: ${blocking.run_id} (waiting_job${blocking.waiting_job_id ? `, job ${blocking.waiting_job_id}` : ""}) - /detach to continue without waiting, /cancel to abandon`,
          "warning",
        );
      } else {
        this.commit(
          `blocking run: ${blocking.run_id} (${blocking.status}) - /continue to resume, /cancel to abandon`,
          "warning",
        );
      }
    }
  }

  /** 串行门禁的权威判定在 daemon；这里只读取"谁挡着"，用于展示与给出路。 */
  private async blockingRun(): Promise<AgentRun | null> {
    try {
      const runs = await this.requireClient().listRuns(20);
      return (
        runs.find((run) => BLOCKING_RUN_STATUSES.has(run.status ?? "")) ?? null
      );
    } catch {
      return null;
    }
  }

  private async blockingRunId(): Promise<string | null> {
    return (await this.blockingRun())?.run_id ?? null;
  }

  /** `/cancel [run_id]`：放弃挡着工作区的 run（没给 id 时取当前会话或工作区那条）。 */
  private async cancelBlockingRun(argument: string): Promise<void> {
    const target =
      argument.trim() || this.state.runId || (await this.blockingRunId());
    if (!target) {
      this.commit("no run to cancel", "dim");
      return;
    }
    try {
      const run = await this.requireClient().cancelRun(target);
      if (run.status === "cancelled") {
        this.commit(`cancelled ${target}`, "warning");
        if (run.error_message && /uncommitted workspace file/i.test(run.error_message)) {
          this.commit(run.error_message, "warning");
        }
        const patch: Partial<TuiState> = {};
        if (this.state.runId === target) {
          patch.runId = null;
          patch.gate = null;
          patch.runStatus = "cancelled";
          patch.waitingJobId = null;
          patch.waitingJobStatus = "";
        } else if (this.state.lastRunId === target) {
          patch.runStatus = "cancelled";
          patch.waitingJobId = null;
          patch.waitingJobStatus = "";
        }
        if (Object.keys(patch).length > 0) {
          this.update(patch);
        }
        await this.refreshThreads();
      } else {
        this.commit(`cancelling ${target} (${run.status})`, "warning");
      }
    } catch (error) {
      this.reportError(error);
    }
  }

  private async handleKbCommand(argument: string): Promise<void> {
    if (!this.client?.listKnowledgeBases || !this.client?.switchKnowledgeBase) {
      this.commit("KB switching is not supported by this daemon client", "warning");
      return;
    }
    const arg = argument.trim();
    if (!arg || arg === "list") {
      try {
        const listing = await this.client.listKnowledgeBases();
        if (listing.databases.length === 0) {
          this.commit("No registered knowledge bases (use `cellwiki kb register <name> <path>`)", "dim");
          return;
        }
        this.commit(`Knowledge bases (${listing.databases.length}) — current: ${listing.current_workspace ?? this.workspace}`, "dim");
        for (const db of listing.databases) {
          const mark = db.is_current ? "*" : db.is_active ? "+" : " ";
          this.commit(
            ` ${mark} ${db.name} (${db.total_pages} pages${db.git_head ? `, @${db.git_head}` : ""}) — ${db.path}`,
            db.is_current ? "success" : "dim",
          );
        }
        this.commit("Use `/kb <name>` to switch immediately without restart.", "dim");
      } catch (error) {
        this.reportError(error);
      }
      return;
    }

    if (this.runActive() || this.state.pendingDiffId) {
      this.commit("Cannot switch knowledge base while a run is active or a diff awaits review.", "warning");
      return;
    }

    const targetName = arg.startsWith("use ") ? arg.slice(4).trim() : arg;
    try {
      const target = targetName.startsWith("/") || /^[A-Za-z]:[\\/]/.test(targetName)
        ? { path: targetName }
        : { name: targetName };
      const switched = await this.client.switchKnowledgeBase(target);
      this.workspace = switched.path;
      const threads = await this.client.listThreads().catch(() => []);
      this.update({
        workspace: switched.path,
        activeKb: switched.active ?? targetName,
        threads,
        threadId: null,
        threadTitle: "",
        stagedAttachments: [],
        pendingDiffId: null,
        pendingDiffRunId: null,
      });
      this.commit(
        `Switched knowledge base -> ${switched.active ?? switched.path} (${switched.wiki_page_count} pages, no restart)`,
        "success",
      );
    } catch (error) {
      this.reportError(error);
    }
  }

  private async detachJobWait(argument: string): Promise<void> {
    const requested = argument.trim();
    let targetRunId = requested;
    if (!targetRunId) {
      if (this.state.runId && this.state.runStatus === "waiting_job") {
        targetRunId = this.state.runId;
      } else {
        const blocking = await this.blockingRun();
        if (blocking?.status === "waiting_job") {
          targetRunId = blocking.run_id;
        }
      }
    }
    if (!targetRunId) {
      if (this.state.runId) {
        this.commit(
          `run ${this.state.runId} is ${this.state.runStatus}, not waiting on a background job`,
          "warning",
        );
      } else {
        this.commit("no run is waiting on a background job", "dim");
      }
      return;
    }

    let resumed: AgentRun;
    try {
      resumed = await this.requireClient().detachJobWait(targetRunId);
    } catch (error) {
      if (error instanceof DaemonRequestError && error.status === 409) {
        this.commit(`cannot detach ${targetRunId}: ${error.message}`, "warning");
        return;
      }
      if (this.isNotFound(error)) {
        this.commit(`run not found: ${targetRunId}`, "warning");
        return;
      }
      this.reportError(error);
      return;
    }

    const nextStatus = resumed.status || "running";
    this.commit(
      `detached job wait for ${resumed.run_id}; background job continues in background`,
      "success",
    );
    const shouldStartDriver =
      !this.driverRunning || this.state.runId !== resumed.run_id;
    this.update({
      runId: resumed.run_id,
      lastRunId: resumed.run_id,
      runStatus: nextStatus,
      waitingJobId: null,
      waitingJobStatus: "",
    });
    if (shouldStartDriver) {
      this.startDriver(resumed.run_id);
    }
  }

  private async handleJobs(argument: string): Promise<void> {
    const trimmed = argument.trim();
    const spaceIndex = trimmed.indexOf(" ");
    const subcommand =
      spaceIndex < 0
        ? trimmed.toLowerCase()
        : trimmed.slice(0, spaceIndex).toLowerCase();
    const rest = spaceIndex < 0 ? "" : trimmed.slice(spaceIndex + 1).trim();

    if (!subcommand || subcommand === "list") {
      await this.listBackgroundJobs();
      return;
    }
    switch (subcommand) {
      case "status":
        await this.showBackgroundJobStatus(rest);
        return;
      case "convert":
        await this.startPdf2MdConversionJob(rest);
        return;
      case "retry":
        await this.retryBackgroundJob(rest);
        return;
      case "publish":
        await this.publishPartialBackgroundJob(rest);
        return;
      case "cancel":
        await this.cancelBackgroundJob(rest);
        return;
      default:
        this.commit(
          "usage: /jobs [list|status <job_id>|convert <source_id> [--resume]|retry <job_id>|publish <job_id>|cancel <job_id>]",
          "warning",
        );
    }
  }

  private async listBackgroundJobs(): Promise<void> {
    let jobs: BackgroundJob[];
    try {
      jobs = await this.requireClient().listJobs();
    } catch (error) {
      this.reportError(error);
      return;
    }
    if (jobs.length === 0) {
      this.commit("no background jobs", "dim");
      return;
    }
    this.commit(`background jobs (${jobs.length}):`, "dim");
    for (const job of jobs) {
      this.commit(formatBackgroundJobSummary(job), jobStatusTone(job.status));
    }
    this.commit(
      "use /jobs status <job_id> · /jobs convert <source_id> [--resume] · /jobs retry|publish|cancel <job_id>",
      "dim",
    );
  }

  private async showBackgroundJobStatus(argument: string): Promise<void> {
    const jobId = argument.trim();
    if (!jobId) {
      this.commit("usage: /jobs status <job_id>", "warning");
      return;
    }
    let job: BackgroundJob;
    try {
      job = await this.requireClient().getJob(jobId);
    } catch (error) {
      if (this.isNotFound(error)) {
        this.commit(`background job not found: ${jobId}`, "warning");
        return;
      }
      this.reportError(error);
      return;
    }
    for (const line of formatBackgroundJobDetails(job)) {
      this.commit(line.text, line.tone);
    }
  }

  private async startPdf2MdConversionJob(argument: string): Promise<void> {
    const tokens = argument
      .trim()
      .split(/\s+/)
      .filter(Boolean);
    let sourceId = "";
    let resume = false;
    for (const token of tokens) {
      if (token === "--resume") {
        resume = true;
      } else if (token.startsWith("-")) {
        this.commit("usage: /jobs convert <source_id> [--resume]", "warning");
        return;
      } else if (!sourceId) {
        sourceId = token;
      } else {
        this.commit("usage: /jobs convert <source_id> [--resume]", "warning");
        return;
      }
    }
    if (!sourceId) {
      this.commit("usage: /jobs convert <source_id> [--resume]", "warning");
      return;
    }
    try {
      const job = await this.requireClient().startPdf2MdJob(sourceId, resume);
      this.commit(
        `started pdf2md job ${job.job_id} for ${sourceId}${resume ? " (resume)" : ""} [${job.status}, stage=${job.progress?.stage || job.stage}]`,
        "success",
      );
    } catch (error) {
      this.reportError(error);
    }
  }

  private async retryBackgroundJob(argument: string): Promise<void> {
    const jobId = argument.trim();
    if (!jobId) {
      this.commit("usage: /jobs retry <job_id>", "warning");
      return;
    }
    try {
      const job = await this.requireClient().retryJob(jobId);
      this.commit(
        `retried job ${job.job_id} [${job.status}, stage=${job.progress?.stage || job.stage}]`,
        "success",
      );
    } catch (error) {
      if (this.isNotFound(error)) {
        this.commit(`background job not found: ${jobId}`, "warning");
        return;
      }
      this.reportError(error);
    }
  }

  private async publishPartialBackgroundJob(argument: string): Promise<void> {
    const jobId = argument.trim();
    if (!jobId) {
      this.commit("usage: /jobs publish <job_id>", "warning");
      return;
    }
    try {
      const job = await this.requireClient().publishPartialJob(jobId);
      this.commit(
        `published partial job ${job.job_id}${job.source_id ? ` (${job.source_id})` : ""} [${job.status}]`,
        "success",
      );
    } catch (error) {
      if (this.isNotFound(error)) {
        this.commit(`background job not found: ${jobId}`, "warning");
        return;
      }
      this.reportError(error);
    }
  }

  private async cancelBackgroundJob(argument: string): Promise<void> {
    const jobId = argument.trim();
    if (!jobId) {
      this.commit("usage: /jobs cancel <job_id>", "warning");
      return;
    }
    try {
      const job = await this.requireClient().cancelJob(jobId);
      this.commit(`cancelled job ${job.job_id} [${job.status}]`, "warning");
    } catch (error) {
      if (this.isNotFound(error)) {
        this.commit(`background job not found: ${jobId}`, "warning");
        return;
      }
      this.reportError(error);
    }
  }
}

const HELP_LINES = [
  "/help            show this help",
  "/kb [name]       list or seamlessly switch active knowledge base",
  "/new             start a new conversation",
  "/attach <path>   stage a file for the next message",
  "/attachments     list, remove, or clear staged files",
  "/tree [path]     browse knowledge base files",
  "/search <query>  full-text search the knowledge base",
  "/open <path>     view a knowledge base file or search result number",
  "/edit <path>     edit a local md/txt copy with $VISUAL/$EDITOR",
  "/delete [n|id]   permanently delete a conversation",
  "/resume [n]      choose a conversation (or switch by number)",
  "/theme           choose a color theme",
  "/clear           clear the transcript view",
  "/status          knowledge base, model, run and context status",
  "/continue        resume an unfinished run",
  "/detach [id]     detach a run waiting on a background job",
  "/retry           retry a failed run",
  "/cancel [id]     abandon the run blocking this knowledge base",
  "/diff            reopen the pending diff approval",
  "/jobs [list|status|convert|retry|publish|cancel]  manage background jobs",
  "/model [id]      choose a model for this session",
  "/context         show context usage",
  "/settings [key value|test-converter|confirm|cancel]  view or edit settings",
  "/memory [list|view|delete|confirm|cancel|status]  inspect knowledge base memory",
  "/quit            leave the TUI (the daemon keeps running)",
  "↑/↓             scroll the conversation (fullscreen)",
  "PgUp/PgDn       scroll half a page (fullscreen)",
  "Ctrl+P/Ctrl+N   previous/next input history",
  "Ctrl+U          withdraw the queued message",
  "Esc              interrupt the active run / defer a decision",
  "Enter            send; while a run is active, queue the message",
];

export function formatModelLabel(catalog: ModelCatalog): string {
  const selection = catalog.default_selection;
  if (!selection?.model_id) {
    return "legacy .env";
  }
  return selection.provider_id
    ? `${selection.provider_id}/${selection.model_id}`
    : selection.model_id;
}

export function formatContextLabel(usage: ContextUsage): string {
  const used = usage.used_tokens ?? 0;
  if (used <= 0) {
    return "";
  }
  const cap = usage.effective_context_limit;
  return cap && cap > 0
    ? `ctx ${formatShortTokens(used)}/${formatShortTokens(cap)}`
    : `ctx ${formatShortTokens(used)}`;
}

export function formatContextDetail(usage: ContextUsage): string {
  const parts: string[] = [];
  const used = usage.used_tokens ?? 0;
  const cap = usage.effective_context_limit;
  parts.push(
    cap && cap > 0
      ? `${formatShortTokens(used)} / ${formatShortTokens(cap)}`
      : formatShortTokens(used),
  );
  if (usage.compaction_threshold) {
    parts.push(`compact ${formatShortTokens(usage.compaction_threshold)}`);
  }
  if (usage.input_window_source === "fallback") {
    parts.push(`fallback ${formatShortTokens(usage.model_input_tokens ?? cap ?? 0)}`);
  }
  if (usage.retained_tokens) {
    parts.push(`retain ${formatShortTokens(usage.retained_tokens)}`);
  }
  return parts.join(" · ");
}

export function formatCompactionEvent(data: Record<string, unknown>): string {
  const pre = Number(data.pre_tokens ?? data.estimated_tokens ?? 0);
  const post = Number(data.post_tokens ?? 0);
  const boundary = String(data.boundary_type ?? "");
  if (pre > 0 && post > 0) {
    const label = boundary ? ` (${boundary.replaceAll("_", " ")})` : "";
    return `context compacted ${formatShortTokens(pre)} -> ${formatShortTokens(post)}${label}`;
  }
  return "context compaction finished";
}

function formatShortTokens(value: number): string {
  if (!Number.isFinite(value) || value <= 0) {
    return "0";
  }
  if (value < 1_000) {
    return String(Math.round(value));
  }
  const thousands = value / 1_000;
  return `${Number.isInteger(thousands) ? thousands : thousands.toFixed(1)}k`;
}

export function formatRunDuration(elapsed: number | undefined): string {
  if (typeof elapsed !== "number" || !Number.isFinite(elapsed) || elapsed <= 0) {
    return "";
  }
  const totalSeconds = Math.max(1, Math.round(elapsed));
  if (totalSeconds < 60) {
    return ` in ${totalSeconds}s`;
  }
  const minutes = Math.floor(totalSeconds / 60);
  const seconds = totalSeconds % 60;
  return seconds > 0 ? ` in ${minutes}m ${seconds}s` : ` in ${minutes}m`;
}

export function formatRunSummary(run: AgentRun): string {
  const parts: string[] = [];
  const duration = formatRunDuration(run.usage?.elapsed_seconds);
  if (run.status === "succeeded") {
    parts.push(`✻ done${duration}`);
  } else {
    parts.push(`✻ ${run.status}${duration}`);
  }
  parts.push(formatClock(new Date()));
  const input = run.usage?.input_tokens ?? 0;
  const output = run.usage?.output_tokens ?? 0;
  if (input || output) {
    parts.push(`tokens ${input}/${output}`);
  }
  if (run.error_message) {
    parts.push(formatProviderError(run.error_message));
  }
  return parts.join(" · ");
}

export function formatClock(date: Date): string {
  const hours = String(date.getHours()).padStart(2, "0");
  const minutes = String(date.getMinutes()).padStart(2, "0");
  return `${hours}:${minutes}`;
}

const INTERNAL_THREAD_IDS = new Set(["thread_workspace_edits"]);

export function visibleThreads(threads: ThreadRecord[]): ThreadRecord[] {
  return threads.filter((thread) => !INTERNAL_THREAD_IDS.has(thread.thread_id));
}

export function filterThreads(
  threads: ThreadRecord[],
  query: string,
): ThreadRecord[] {
  const visible = visibleThreads(threads);
  const normalized = query.trim().toLowerCase();
  if (!normalized) {
    return visible;
  }
  return visible.filter((thread) =>
    `${thread.title ?? ""} ${thread.thread_id} ${thread.latest_status ?? ""}`
      .toLowerCase()
      .includes(normalized),
  );
}

function stripSurroundingQuotes(value: string): string {
  const trimmed = value.trim();
  if (trimmed.length < 2) {
    return trimmed;
  }
  const first = trimmed[0];
  const last = trimmed[trimmed.length - 1];
  if ((first === '"' && last === '"') || (first === "'" && last === "'")) {
    return trimmed.slice(1, -1);
  }
  return trimmed;
}

function normalizeWorkspacePath(value: string): string {
  let normalized = stripSurroundingQuotes(value).trim().replaceAll("\\", "/");
  if (normalized.startsWith("@")) {
    normalized = stripSurroundingQuotes(normalized.slice(1)).trim();
  }
  while (normalized.startsWith("./")) {
    normalized = normalized.slice(2);
  }
  return normalized.replace(/^\/+|\/+$/g, "");
}

function normalizeEditPath(value: string): string | null {
  let candidate = stripSurroundingQuotes(value).trim();
  if (candidate.startsWith("@")) {
    candidate = stripSurroundingQuotes(candidate.slice(1)).trim();
  }
  if (!candidate) {
    return null;
  }

  const normalized = candidate.replaceAll("\\", "/");
  if (
    normalized.startsWith("/") ||
    /^[A-Za-z]:\//.test(normalized)
  ) {
    return null;
  }

  const segments = normalized.split("/").filter((segment) => segment);
  if (segments.some((segment) => segment === "..")) {
    return null;
  }
  if (segments.some((segment) => segment.toLowerCase() === ".git")) {
    return null;
  }
  if (segments[0]?.toLowerCase() === "data") {
    return null;
  }
  return segments.filter((segment) => segment !== ".").join("/") || null;
}

function formatWorkspaceTreeEntry(entry: WorkspaceTreeEntry): string {
  const path = normalizeWorkspacePath(entry.path);
  if (entry.kind === "dir") {
    return `  ${path}/  [dir]`;
  }
  const type = entry.type.trim();
  const details = [
    type ? `[${type}]` : "",
    typeof entry.size === "number"
      ? `(${formatAttachmentBytes(entry.size)})`
      : "",
  ].filter(Boolean);
  return `  ${path}${details.length > 0 ? `  ${details.join(" ")}` : ""}`;
}

function formatWorkspaceSearchHit(
  index: number,
  hit: WorkspaceSearchHit,
  path: string,
): string {
  const type = hit.type.trim() || "result";
  const title = hit.title.trim() || hit.document_id;
  const location = path || hit.document_id;
  const snippet = formatSearchSnippet(hit.snippet);
  return `${index + 1}. [${type}] ${title} | ${location}${
    snippet ? ` | ${snippet}` : ""
  }`;
}

function formatSearchSnippet(value: string): string {
  const collapsed = redactSecrets(value).replace(/\s+/g, " ").trim();
  return collapsed.length > 180
    ? `${collapsed.slice(0, 177)}...`
    : collapsed;
}

function countTextLines(value: string): number {
  if (!value) {
    return 0;
  }
  const lines = value.replaceAll("\r\n", "\n").split("\n");
  if (lines.at(-1) === "") {
    lines.pop();
  }
  return lines.length;
}

function mergeAttachments(
  listed: ThreadAttachment[],
  staged: ThreadAttachment[],
): ThreadAttachment[] {
  const merged: ThreadAttachment[] = [];
  const seen = new Set<string>();
  for (const attachment of [...listed, ...staged]) {
    if (!seen.has(attachment.attachment_id)) {
      seen.add(attachment.attachment_id);
      merged.push(attachment);
    }
  }
  return merged;
}

function attachmentStatus(
  attachment: ThreadAttachment,
  staged: ThreadAttachment[],
): string {
  if (
    staged.some(
      (candidate) => candidate.attachment_id === attachment.attachment_id,
    )
  ) {
    return "[staged]";
  }
  if (attachment.promoted_source_id) {
    return `[promoted: ${attachment.promoted_source_id}]`;
  }
  return "[sent]";
}

function findAttachmentTarget(
  argument: string,
  staged: ThreadAttachment[],
  listed: ThreadAttachment[],
): ThreadAttachment | null {
  const normalized = argument.trim();
  const direct = [...staged, ...listed].find(
    (attachment) => attachment.attachment_id === normalized,
  );
  if (direct) {
    return direct;
  }
  if (!/^\d+$/.test(normalized)) {
    return null;
  }
  const index = Number(normalized) - 1;
  return staged[index] ?? listed[index] ?? null;
}

function formatAttachmentConfirmation(attachment: ThreadAttachment): string {
  const details = [attachment.attachment_id];
  if (
    typeof attachment.est_tokens === "number" &&
    attachment.est_tokens > 0
  ) {
    details.push(`~${attachment.est_tokens} tokens`);
  } else if (typeof attachment.size_bytes === "number") {
    details.push(formatAttachmentBytes(attachment.size_bytes));
  }
  return `attached ${attachment.original_name} (${details.join(", ")})`;
}

function formatAttachmentBytes(bytes: number): string {
  if (!Number.isFinite(bytes) || bytes < 0) {
    return "unknown size";
  }
  if (bytes < 1_024) {
    return `${bytes} B`;
  }
  const units = ["KB", "MB", "GB"];
  let value = bytes / 1_024;
  let unit = units[0]!;
  for (let index = 1; index < units.length && value >= 1_024; index += 1) {
    value /= 1_024;
    unit = units[index]!;
  }
  return `${value >= 10 ? value.toFixed(0) : value.toFixed(1)} ${unit}`;
}

export function formatProviderError(message: string): string {
  const text = (message ?? "").trim();
  if (!text) {
    return "";
  }
  const dataMatch = /(?:^|\n)data:\s*(\{[\s\S]*\})\s*$/.exec(text);
  if (dataMatch?.[1]) {
    try {
      const payload = JSON.parse(dataMatch[1]) as Record<string, unknown>;
      const code = typeof payload.code === "string" ? payload.code : "";
      const detail = typeof payload.message === "string" ? payload.message : "";
      if (detail) {
        return truncate(code ? `${detail} (${code})` : detail);
      }
    } catch {
      // fall through to the framing-stripping path
    }
  }
  const lines = text
    .split("\n")
    .map((line) => line.trim())
    .filter(
      (line) =>
        line &&
        !line.startsWith("id:") &&
        !line.startsWith("event:") &&
        !line.startsWith(":HTTP_STATUS") &&
        !line.startsWith("data:"),
    );
  const collapsed = lines.join(" ").replace(/\s+/g, " ").trim();
  return truncate(collapsed || text);
}

function truncate(value: string, limit = 300): string {
  return value.length > limit ? `${value.slice(0, limit)}…` : value;
}

function memoryOrdinal(value: string): number | null {
  if (!/^\d+$/.test(value)) {
    return null;
  }
  const parsed = Number(value);
  return Number.isSafeInteger(parsed) && parsed > 0 ? parsed : null;
}

function formatWaitingJobLabel(
  jobId: string,
  sourceId: string,
  stage: string,
): string {
  const parts: string[] = [];
  if (jobId) {
    parts.push(jobId);
  }
  if (sourceId) {
    parts.push(`source=${sourceId}`);
  }
  if (stage) {
    parts.push(`stage=${stage}`);
  }
  return parts.join(" ") || "background job";
}

function jobStatusTone(status: BackgroundJobStatus | string): Tone | undefined {
  switch (status) {
    case "succeeded":
      return "success";
    case "failed":
      return "error";
    case "partial_failed":
    case "cancelled":
      return "warning";
    default:
      return "dim";
  }
}

export function formatBackgroundJobSummary(job: BackgroundJob): string {
  const progress = job.progress;
  const stage = progress?.stage || job.stage || "queued";
  const panelsDone = progress?.panels_done ?? 0;
  const panelsTotal = progress?.panels_total ?? 0;
  const failedPanels = progress?.failed_panels ?? [];
  const percent = progress?.percent ?? 0;
  const parts: string[] = [`${job.job_id} [${job.kind}] ${job.status}`];
  if (job.source_id) {
    parts.push(`source=${job.source_id}`);
  }
  parts.push(`stage=${stage}`);
  if (job.kind === "pdf2md" || panelsTotal > 0 || panelsDone > 0) {
    parts.push(`panels=${panelsDone}/${panelsTotal}`);
  }
  if (failedPanels.length > 0) {
    parts.push(`failed_panels=${failedPanels.length}`);
  }
  if (percent > 0 && job.status === "running") {
    parts.push(`${percent}%`);
  }
  if (job.error_message) {
    parts.push(`error: ${truncate(redactSecrets(job.error_message), 140)}`);
  }
  return parts.join(" · ");
}

export function formatBackgroundJobDetails(
  job: BackgroundJob,
): Array<{ text: string; tone?: Tone }> {
  const progress = job.progress;
  const stage = progress?.stage || job.stage || "queued";
  const stageIndex = progress?.stage_index ?? 0;
  const stageTotal = progress?.stage_total ?? 0;
  const panelsDone = progress?.panels_done ?? 0;
  const panelsTotal = progress?.panels_total ?? 0;
  const failedPanels = progress?.failed_panels ?? [];
  const percent = progress?.percent ?? 0;
  const lines: Array<{ text: string; tone?: Tone }> = [
    {
      text: `job: ${job.job_id} (${job.kind}) [${job.status}]`,
      tone: jobStatusTone(job.status),
    },
  ];
  if (job.source_id) {
    lines.push({ text: `source: ${job.source_id}`, tone: "dim" });
  }
  const stageDetail =
    stageTotal > 0
      ? `${stage} (${stageIndex}/${stageTotal}, ${percent}%)`
      : `${stage} (${percent}%)`;
  lines.push({ text: `stage: ${stageDetail}`, tone: "dim" });
  if (job.kind === "pdf2md" || panelsTotal > 0 || panelsDone > 0) {
    lines.push({
      text: `panels: ${panelsDone}/${panelsTotal}`,
      tone: "dim",
    });
    lines.push({
      text: `failed_panels: ${failedPanels.length > 0 ? failedPanels.join(", ") : "none"}`,
      tone: failedPanels.length > 0 ? "warning" : "dim",
    });
  }
  if (progress?.message) {
    lines.push({
      text: `message: ${redactSecrets(progress.message)}`,
      tone: "dim",
    });
  }
  if (job.run_id) {
    lines.push({ text: `run: ${job.run_id}`, tone: "dim" });
  }
  if (job.manifest_path) {
    lines.push({ text: `manifest: ${job.manifest_path}`, tone: "dim" });
  }
  if (job.error_message) {
    lines.push({
      text: `error: ${redactSecrets(job.error_message)}`,
      tone: "error",
    });
  }
  if (job.status === "partial_failed") {
    lines.push({
      text: `next: /jobs retry ${job.job_id} to retry failed panels, or /jobs publish ${job.job_id} to publish partial output`,
      tone: "dim",
    });
  }
  return lines;
}

function parseBackgroundJobEvent(
  data: Record<string, unknown>,
  event: AgentEvent,
  fallbackJobId: string | null,
): {
  jobId: string;
  summaryLabel: string;
  timelineLine: string;
  tone: Tone;
} {
  const jobObj =
    data.job && typeof data.job === "object"
      ? (data.job as Record<string, unknown>)
      : null;
  const jobId = String(
    data.job_id ?? jobObj?.job_id ?? fallbackJobId ?? "",
  ).trim();
  const status = String(data.status ?? jobObj?.status ?? "").trim();
  const sourceId = String(data.source_id ?? jobObj?.source_id ?? "").trim();
  const progress =
    data.progress && typeof data.progress === "object"
      ? (data.progress as Record<string, unknown>)
      : jobObj?.progress && typeof jobObj.progress === "object"
        ? (jobObj.progress as Record<string, unknown>)
        : null;
  const stage = String(
    progress?.stage ?? data.stage ?? jobObj?.stage ?? "",
  ).trim();
  const panelsDone =
    typeof progress?.panels_done === "number" ? progress.panels_done : 0;
  const panelsTotal =
    typeof progress?.panels_total === "number" ? progress.panels_total : 0;
  const failedPanels = Array.isArray(progress?.failed_panels)
    ? progress.failed_panels.map((item) => String(item))
    : [];
  const percent =
    typeof progress?.percent === "number"
      ? progress.percent
      : typeof event.progress === "number"
        ? event.progress
        : null;
  const errorMessage = String(
    data.error_message ?? jobObj?.error_message ?? "",
  ).trim();

  const labelParts: string[] = [];
  if (jobId) {
    labelParts.push(jobId);
  }
  if (sourceId) {
    labelParts.push(`source=${sourceId}`);
  }
  if (status) {
    labelParts.push(status);
  }
  if (stage) {
    labelParts.push(`stage=${stage}`);
  }
  if (panelsTotal > 0 || panelsDone > 0) {
    labelParts.push(`panels=${panelsDone}/${panelsTotal}`);
  }
  if (failedPanels.length > 0) {
    labelParts.push(`failed_panels=${failedPanels.length}`);
  }
  if (percent !== null && percent > 0 && status === "running") {
    labelParts.push(`${percent}%`);
  }

  const summaryLabel = labelParts.join(" ");
  const lineParts = [`... job ${summaryLabel || event.message || "updated"}`];
  if (errorMessage) {
    lineParts.push(`error: ${truncate(redactSecrets(errorMessage), 140)}`);
  }
  const tone: Tone =
    status === "failed"
      ? "error"
      : status === "partial_failed" || status === "cancelled"
        ? "warning"
        : status === "succeeded"
          ? "success"
          : "dim";

  return {
    jobId,
    summaryLabel,
    timelineLine: lineParts.join(" · "),
    tone,
  };
}
