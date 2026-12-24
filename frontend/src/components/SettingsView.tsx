import { useEffect, useState } from "react";
import { useQueryClient } from "@tanstack/react-query";
import {
  Activity,
  ArrowLeft,
  BookOpen,
  Bot,
  BrainCircuit,
  CheckCircle2,
  Eye,
  FileScan,
  FolderOpen,
  FlaskConical,
  Languages,
  LoaderCircle,
  Palette,
  RotateCcw,
  Save,
  Server,
  ShieldCheck,
  SlidersHorizontal,
  Wrench,
  XCircle,
} from "lucide-react";
import { translate, useI18n } from "../i18n";
import { isDesktopRuntime, openLogsDirectory, productFetch, restartBackend, runtimeConfig } from "../runtime";
import {
  getPdf2MdEnvStatus,
  installPdf2MdEnv,
  testPdf2MdConverter,
  uninstallPdf2MdEnv,
} from "../lib/jobs-api";
import { useUiStore } from "../stores/ui-store";
import { ProviderManager } from "./ProviderManager";
import { MemoryPanel } from "./MemoryPanel";
import type {
  AppSettings,
  ConfigSource,
  ConverterTestResult,
  ModelProviderCatalog,
  Pdf2MdEnvStatus,
  VlmModelRef,
} from "../types";

export type SettingsSection = "model" | "literature" | "interface" | "runtime" | "workspace" | "memory";

type SettingsDraft = {
  log_level: AppSettings["log_level"];
  app_language: AppSettings["app_language"];
  ui_theme: string;
  enable_external_research: boolean;
  agent_memory_enabled: boolean;
  agent_memory_generate: boolean;
  agent_memory_use: boolean;
  agent_memory_auto_extract: boolean;
  agent_memory_debounce_minutes: number;
  agent_memory_min_idle_hours: number;
  agent_memory_max_age_days: number;
  agent_memory_max_threads_per_scan: number;
  agent_memory_extract_concurrency: number;
  agent_memory_daily_extractions: number;
  agent_context_max_tokens: number;
  auto_accept_pending_diffs: boolean;
  vlm_model: string;
  pdf2md_enabled: boolean;
  pdf2md_python_path: string;
  pdf2md_pipeline_path: string;
  pdf2md_retry_path: string;
  pdf2md_filter_size_kb: number;
  pdf2md_offline: boolean;
  pdf2md_use_hf_mirror: boolean;
  pdf2md_timeout_seconds: number;
  research_unpaywall_email: string;
  research_semantic_scholar_api_key_env: string;
  research_default_max_results: number;
};

type KbOverrideDraft = {
  default_model: string;
  auto_accept_pending_diffs: boolean;
  agent_context_max_tokens: number;
  enable_external_research: boolean;
  agent_memory_enabled: boolean;
};

const emptyDraft: SettingsDraft = {
  log_level: "INFO",
  app_language: "en",
  ui_theme: "auto",
  enable_external_research: false,
  agent_memory_enabled: false,
  agent_memory_generate: true,
  agent_memory_use: true,
  agent_memory_auto_extract: true,
  agent_memory_debounce_minutes: 10,
  agent_memory_min_idle_hours: 4,
  agent_memory_max_age_days: 30,
  agent_memory_max_threads_per_scan: 5,
  agent_memory_extract_concurrency: 2,
  agent_memory_daily_extractions: 24,
  agent_context_max_tokens: 512000,
  auto_accept_pending_diffs: false,
  vlm_model: "",
  pdf2md_enabled: false,
  pdf2md_python_path: "",
  pdf2md_pipeline_path: "",
  pdf2md_retry_path: "",
  pdf2md_filter_size_kb: 30,
  pdf2md_offline: false,
  pdf2md_use_hf_mirror: false,
  pdf2md_timeout_seconds: 1800,
  research_unpaywall_email: "",
  research_semantic_scholar_api_key_env: "",
  research_default_max_results: 10,
};

const emptyKbDraft: KbOverrideDraft = {
  default_model: "",
  auto_accept_pending_diffs: false,
  agent_context_max_tokens: 512000,
  enable_external_research: false,
  agent_memory_enabled: false,
};

function formatContextWindow(value: number): string {
  return value >= 1_000_000
    ? `${value / 1_000_000}M`
    : `${Math.round(value / 1_000)}K`;
}

function formatVlmModelRef(ref: VlmModelRef | null | undefined): string {
  if (!ref?.provider_id || !ref?.model_id) return "";
  return `${ref.provider_id}/${ref.model_id}`;
}

function parseVlmModelValue(value: string): VlmModelRef | null {
  const trimmed = value.trim();
  if (!trimmed) return null;
  const slash = trimmed.indexOf("/");
  if (slash <= 0 || slash >= trimmed.length - 1) return null;
  return {
    provider_id: trimmed.slice(0, slash),
    model_id: trimmed.slice(slash + 1),
  };
}

function globalDraftFromSettings(settings: AppSettings): SettingsDraft {
  const globalLayer = settings.global;
  const pdf2md = globalLayer?.converters?.pdf2md ?? settings.converters?.pdf2md;
  const research = globalLayer?.research ?? settings.research;
  const vlmRef = globalLayer?.vlm_model !== undefined ? globalLayer.vlm_model : settings.vlm_model;

  return {
    log_level: globalLayer?.log_level ?? settings.log_level,
    app_language: (globalLayer?.ui?.language ?? settings.app_language) as AppSettings["app_language"],
    ui_theme: globalLayer?.ui?.theme ?? settings.ui_theme ?? "auto",
    enable_external_research: globalLayer?.enable_external_research ?? settings.enable_external_research,
    agent_memory_enabled: globalLayer?.memory?.enabled ?? settings.agent_memory_enabled ?? false,
    agent_memory_generate: globalLayer?.memory?.generate ?? settings.agent_memory_generate ?? true,
    agent_memory_use: globalLayer?.memory?.use ?? settings.agent_memory_use ?? true,
    agent_memory_auto_extract: globalLayer?.memory?.auto_extract ?? settings.agent_memory_auto_extract ?? true,
    agent_memory_debounce_minutes: globalLayer?.memory?.debounce_minutes ?? settings.agent_memory_debounce_minutes ?? 10,
    agent_memory_min_idle_hours: globalLayer?.memory?.min_idle_hours ?? settings.agent_memory_min_idle_hours ?? 4,
    agent_memory_max_age_days: globalLayer?.memory?.max_age_days ?? settings.agent_memory_max_age_days ?? 30,
    agent_memory_max_threads_per_scan: globalLayer?.memory?.max_threads_per_scan ?? settings.agent_memory_max_threads_per_scan ?? 5,
    agent_memory_extract_concurrency: globalLayer?.memory?.extract_concurrency ?? settings.agent_memory_extract_concurrency ?? 2,
    agent_memory_daily_extractions: globalLayer?.memory?.daily_extractions ?? settings.agent_memory_daily_extractions ?? 24,
    agent_context_max_tokens: globalLayer?.agent?.context_max_tokens ?? settings.agent_context_max_tokens,
    auto_accept_pending_diffs: globalLayer?.auto_accept_pending_diffs ?? settings.auto_accept_pending_diffs,
    vlm_model: formatVlmModelRef(vlmRef),
    pdf2md_enabled: pdf2md?.enabled ?? false,
    pdf2md_python_path: pdf2md?.python_path ?? "",
    pdf2md_pipeline_path: pdf2md?.pipeline_path ?? "",
    pdf2md_retry_path: pdf2md?.retry_path ?? "",
    pdf2md_filter_size_kb: pdf2md?.filter_size_kb ?? 30,
    pdf2md_offline: pdf2md?.offline ?? false,
    pdf2md_use_hf_mirror: pdf2md?.use_hf_mirror ?? false,
    pdf2md_timeout_seconds: pdf2md?.timeout_seconds ?? 1800,
    research_unpaywall_email: research?.unpaywall_email ?? "",
    research_semantic_scholar_api_key_env: research?.semantic_scholar_api_key_env ?? "",
    research_default_max_results: research?.default_max_results ?? 10,
  };
}

function kbDraftFromSettings(settings: AppSettings): KbOverrideDraft {
  const globalLayer = settings.global;
  const wsLayer = settings.workspace;
  return {
    default_model: wsLayer?.default_model ?? "",
    auto_accept_pending_diffs:
      wsLayer?.auto_accept_pending_diffs
      ?? globalLayer?.auto_accept_pending_diffs
      ?? settings.auto_accept_pending_diffs,
    agent_context_max_tokens:
      wsLayer?.agent?.context_max_tokens
      ?? globalLayer?.agent?.context_max_tokens
      ?? settings.agent_context_max_tokens,
    enable_external_research:
      wsLayer?.enable_external_research
      ?? globalLayer?.enable_external_research
      ?? settings.enable_external_research,
    agent_memory_enabled:
      wsLayer?.memory?.enabled
      ?? globalLayer?.memory?.enabled
      ?? settings.agent_memory_enabled
      ?? false,
  };
}

export function SettingsView({
  onClose,
  onWorkspaceSwitched,
  initialSection = "model",
}: {
  onClose: () => void;
  onWorkspaceSwitched?: () => void;
  initialSection?: SettingsSection;
}) {
  const { setLanguage, t } = useI18n();
  const queryClient = useQueryClient();
  const setThemeOverride = useUiStore((state) => state.setThemeOverride);
  const clearThemeOverride = useUiStore((state) => state.clearThemeOverride);
  const [section, setSection] = useState<SettingsSection>(initialSection);
  const [stored, setStored] = useState<AppSettings>();
  const [draft, setDraft] = useState<SettingsDraft>(emptyDraft);
  const [kbDraft, setKbDraft] = useState<KbOverrideDraft>(emptyKbDraft);
  const [kbDirtyKeys, setKbDirtyKeys] = useState<Set<keyof KbOverrideDraft>>(new Set());
  const [providerDirty, setProviderDirty] = useState(false);
  const [pendingNavAction, setPendingNavAction] = useState<
    null | { kind: "section"; section: SettingsSection } | { kind: "close" }
  >(null);
  const [pendingKbSwitchKey, setPendingKbSwitchKey] = useState<string | null>(null);
  const [catalog, setCatalog] = useState<ModelProviderCatalog>();
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [notice, setNotice] = useState<{ kind: "ok" | "error" | "restart"; text: string }>();
  const [runtime, setRuntime] = useState(() => runtimeConfig());
  const [workspacePath, setWorkspacePath] = useState("");
  const [workspaceSaving, setWorkspaceSaving] = useState(false);
  const [converterTesting, setConverterTesting] = useState(false);
  const [converterTestResult, setConverterTestResult] = useState<ConverterTestResult | null>(null);
  const [converterTestError, setConverterTestError] = useState<string | null>(null);
  const [envStatus, setEnvStatus] = useState<Pdf2MdEnvStatus | null>(null);
  const [envDevice, setEnvDevice] = useState<"cpu" | "cuda">("cpu");
  const [envInstalling, setEnvInstalling] = useState(false);
  const [envUninstalling, setEnvUninstalling] = useState(false);
  const [envActionError, setEnvActionError] = useState<string | null>(null);
  const [kbList, setKbList] = useState<Array<{ name: string; path: string; description: string; is_current: boolean; total_pages: number }>>([]);
  const [kbSwitching, setKbSwitching] = useState<string | null>(null);
  const [kbRemoving, setKbRemoving] = useState<string | null>(null);

  const contextPresets = stored?.agent_context_max_token_presets?.length
    ? stored.agent_context_max_token_presets
    : [200000, 400000, 512000, 1000000];
  const globalContextIndex = Math.max(0, contextPresets.indexOf(draft.agent_context_max_tokens));
  const kbContextIndex = Math.max(0, contextPresets.indexOf(kbDraft.agent_context_max_tokens));
  const globalDirty = stored !== undefined
    && JSON.stringify(draft) !== JSON.stringify(globalDraftFromSettings(stored));
  const anyDirty = globalDirty || kbDirtyKeys.size > 0 || providerDirty;

  useEffect(() => {
    setSection(initialSection);
    setNotice(undefined);
    setPendingNavAction(null);
  }, [initialSection]);

  function selectSection(next: SettingsSection) {
    if (next === section) return;
    if (section === "model" && providerDirty) {
      setPendingNavAction({ kind: "section", section: next });
      return;
    }
    setPendingNavAction(null);
    setSection(next);
    setNotice(undefined);
    setPendingKbSwitchKey(null);
  }

  function handleBackClick() {
    if (anyDirty) {
      setPendingNavAction({ kind: "close" });
      return;
    }
    onClose();
  }

  function confirmDiscardAndNavigate() {
    const action = pendingNavAction;
    setPendingNavAction(null);
    if (!action) return;
    setProviderDirty(false);
    if (action.kind === "close") {
      onClose();
      return;
    }
    setSection(action.section);
    setNotice(undefined);
    setPendingKbSwitchKey(null);
  }

  async function loadSettings() {
    setLoading(true);
    try {
      const response = await productFetch("/api/settings");
      if (!response.ok) throw new Error(t("settings.apiUnavailable"));
      const settings = await response.json() as AppSettings;
      setStored(settings);
      setDraft(globalDraftFromSettings(settings));
      setKbDraft(kbDraftFromSettings(settings));
      setKbDirtyKeys(new Set());
    } catch (error) {
      setNotice({ kind: "error", text: error instanceof Error ? error.message : t("settings.loadError") });
    } finally {
      setLoading(false);
    }
  }

  async function loadCatalog() {
    try {
      const response = await productFetch("/api/model-providers");
      if (response.ok) {
        setCatalog(await response.json() as ModelProviderCatalog);
      }
    } catch {
      // Optional for model override dropdown.
    }
  }

  async function loadPdf2MdEnvStatus(): Promise<Pdf2MdEnvStatus | null> {
    try {
      const status = await getPdf2MdEnvStatus();
      setEnvStatus(status);
      return status;
    } catch {
      return null;
    }
  }

  useEffect(() => {
    void loadSettings();
    void loadWorkspace();
    void loadCatalog();
    void loadPdf2MdEnvStatus();
    void productFetch("/health")
      .then((response) => setRuntime({ ...runtimeConfig(), ready: response.ok }))
      .catch(() => setRuntime({ ...runtimeConfig(), ready: false }));
  }, []);

  useEffect(() => {
    if (section !== "literature") return;
    void loadPdf2MdEnvStatus();
  }, [section]);

  useEffect(() => {
    if (envStatus?.state !== "installing") return;
    let cancelled = false;
    const timer = window.setInterval(() => {
      void getPdf2MdEnvStatus()
        .then((next) => {
          if (cancelled) return;
          setEnvStatus(next);
          if (next.state !== "installing") {
            setEnvInstalling(false);
            void loadSettings();
          }
        })
        .catch(() => {
          // Keep polling quietly while backend installs.
        });
    }, 1500);
    return () => {
      cancelled = true;
      window.clearInterval(timer);
    };
  }, [envStatus?.state]);

  function updateDraft(patch: Partial<SettingsDraft>) {
    setDraft((current) => ({ ...current, ...patch }));
    setNotice(undefined);
  }

  function updateKbDraft(patch: Partial<KbOverrideDraft>) {
    setKbDraft((current) => ({ ...current, ...patch }));
    setKbDirtyKeys((current) => {
      const next = new Set(current);
      for (const key of Object.keys(patch) as (keyof KbOverrideDraft)[]) {
        next.add(key);
      }
      return next;
    });
    setNotice(undefined);
  }

  function applyThemeToUi(themeValue: string | undefined) {
    const normalized = (themeValue ?? "auto").toLowerCase();
    if (normalized === "dark" || normalized.startsWith("dark-")) {
      setThemeOverride("dark");
    } else if (normalized === "light" || normalized.startsWith("light-")) {
      setThemeOverride("light");
    } else {
      clearThemeOverride();
    }
  }

  async function commitSettingsBody(body: Record<string, unknown>) {
    setSaving(true);
    setNotice(undefined);
    try {
      const response = await productFetch("/api/settings", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify(body),
      });
      const payload = await response.json().catch(() => null) as (AppSettings & { detail?: string }) | null;
      if (!response.ok || !payload) throw new Error(payload?.detail ?? t("settings.saveError"));
      const nextLang = payload.app_language;
      const tr = (key: Parameters<typeof t>[0]) => translate(nextLang, key);
      const keepGlobalDraft = body.scope === "workspace" && globalDirty;
      setStored(payload);
      if (!keepGlobalDraft) {
        setDraft(globalDraftFromSettings(payload));
        setLanguage(nextLang);
        applyThemeToUi(payload.ui_theme);
      }
      setKbDraft(kbDraftFromSettings(payload));
      setKbDirtyKeys(new Set());
      setPendingKbSwitchKey(null);
      setPendingNavAction(null);
      await Promise.all([
        queryClient.invalidateQueries({ queryKey: ["settings"] }),
        queryClient.invalidateQueries({ queryKey: ["model-providers"] }),
        queryClient.invalidateQueries({ queryKey: ["agent-context-usage"] }),
      ]);
      setNotice({
        kind: payload.restart_required ? "restart" : "ok",
        text: payload.restart_required ? tr("settings.savedRestart") : tr("settings.saved"),
      });
    } catch (error) {
      setNotice({ kind: "error", text: error instanceof Error ? error.message : t("settings.saveError") });
    } finally {
      setSaving(false);
    }
  }

  async function saveGlobalSettings() {
    await commitSettingsBody({
      scope: "global",
      log_level: draft.log_level,
      app_language: draft.app_language,
      ui_theme: draft.ui_theme,
      enable_external_research: draft.enable_external_research,
      agent_memory_enabled: draft.agent_memory_enabled,
      agent_memory_generate: draft.agent_memory_generate,
      agent_memory_use: draft.agent_memory_use,
      agent_memory_auto_extract: draft.agent_memory_auto_extract,
      agent_memory_debounce_minutes: draft.agent_memory_debounce_minutes,
      agent_memory_min_idle_hours: draft.agent_memory_min_idle_hours,
      agent_memory_max_age_days: draft.agent_memory_max_age_days,
      agent_memory_max_threads_per_scan: draft.agent_memory_max_threads_per_scan,
      agent_memory_extract_concurrency: draft.agent_memory_extract_concurrency,
      agent_memory_daily_extractions: draft.agent_memory_daily_extractions,
      agent_context_max_tokens: draft.agent_context_max_tokens,
      auto_accept_pending_diffs: draft.auto_accept_pending_diffs,
      vlm_model: parseVlmModelValue(draft.vlm_model),
      converters: {
        pdf2md: {
          enabled: draft.pdf2md_enabled,
          python_path: draft.pdf2md_python_path.trim(),
          pipeline_path: draft.pdf2md_pipeline_path.trim(),
          retry_path: draft.pdf2md_retry_path.trim(),
          filter_size_kb: draft.pdf2md_filter_size_kb,
          offline: draft.pdf2md_offline,
          use_hf_mirror: draft.pdf2md_use_hf_mirror,
          timeout_seconds: draft.pdf2md_timeout_seconds,
        },
      },
      research: {
        unpaywall_email: draft.research_unpaywall_email.trim(),
        semantic_scholar_api_key_env: draft.research_semantic_scholar_api_key_env.trim() || null,
        default_max_results: draft.research_default_max_results,
      },
    });
  }

  async function saveKbOverrides(explicitResetKeys: string[] = []) {
    const patch: Record<string, unknown> = { scope: "workspace" };
    const resets = [...explicitResetKeys];
    for (const key of kbDirtyKeys) {
      if (key === "default_model") {
        if (!kbDraft.default_model.trim()) {
          resets.push("default_model");
        } else {
          patch.default_model = kbDraft.default_model.trim();
        }
      } else {
        patch[key] = kbDraft[key];
      }
    }
    if (resets.length > 0) patch.reset_keys = resets;
    await commitSettingsBody(patch);
  }

  async function handleSave() {
    if (section === "workspace") {
      await saveKbOverrides();
    } else {
      await saveGlobalSettings();
    }
  }

  function renderKbOverrideControl(sourceKey: string, resetKey: string) {
    const src: ConfigSource | undefined = stored?.sources?.[sourceKey];
    const isKbOverride = src === "workspace";
    const label = isKbOverride
      ? t("settings.sourceWorkspace")
      : src === "env"
        ? t("settings.sourceEnv")
        : t("settings.sourceInherited");
    return (
      <span className="settings-source-controls">
        <em className={`settings-source-pill ${isKbOverride ? "workspace" : ""}`}>{label}</em>
        {isKbOverride && (
          <button
            type="button"
            className="settings-reset-btn"
            onClick={() => void saveKbOverrides([resetKey])}
            disabled={saving}
          >
            {t("settings.resetToGlobal")}
          </button>
        )}
      </span>
    );
  }

  async function loadWorkspace() {
    try {
      const response = await productFetch("/api/workspace");
      if (!response.ok) throw new Error(t("settings.workspaceLoadError"));
      const payload = await response.json() as { path?: string };
      setWorkspacePath(payload.path ?? "");
      const kbResp = await productFetch("/api/kbs").catch(() => null);
      if (kbResp && kbResp.ok) {
        const kbData = await kbResp.json() as { databases?: Array<{ name: string; path: string; description: string; is_current: boolean; total_pages: number }> };
        setKbList(kbData.databases ?? []);
      }
    } catch (error) {
      setNotice({ kind: "error", text: error instanceof Error ? error.message : t("settings.workspaceLoadError") });
    }
  }

  async function pickWorkspaceDirectory() {
    try {
      const { open } = await import("@tauri-apps/plugin-dialog");
      const selected = await open({ directory: true, multiple: false });
      if (typeof selected === "string" && selected) setWorkspacePath(selected);
    } catch (error) {
      setNotice({ kind: "error", text: error instanceof Error ? error.message : t("settings.workspaceError") });
    }
  }

  async function performKbSwitch(requestBody: Record<string, unknown>, fallbackLabel: string) {
    const switchKey = JSON.stringify(requestBody);
    if (globalDirty && pendingKbSwitchKey !== switchKey) {
      setPendingKbSwitchKey(switchKey);
      setNotice({ kind: "error", text: t("settings.unsavedGlobalBeforeKbSwitch") });
      return;
    }
    setPendingKbSwitchKey(null);
    setNotice(undefined);
    const response = await productFetch("/api/kbs/switch", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify(requestBody),
    });
    const payload = await response.json().catch(() => null) as { path?: string; active?: string; wiki_page_count?: number; detail?: string } | null;
    if (!response.ok || !payload) throw new Error(payload?.detail ?? t("settings.workspaceError"));
    if (payload.path) setWorkspacePath(payload.path);
    const uiState = useUiStore.getState();
    uiState.setComposerPageRef(null);
    uiState.setActiveThreadId(null);
    uiState.clearActiveAttachments();
    uiState.setSelectedText("");
    uiState.setSelectedModel(null);
    // Clear active page/thread state and bump switch generation BEFORE invalidating queries
    // so React Query never refetches the previous KB's page_id against the new KB (404).
    onWorkspaceSwitched?.();
    await Promise.all([
      loadWorkspace(),
      loadSettings(),
      loadCatalog(),
    ]);
    void Promise.all([
      queryClient.invalidateQueries({ queryKey: ["workspace"] }),
      queryClient.invalidateQueries({ queryKey: ["workspace-tree"] }),
      queryClient.invalidateQueries({ queryKey: ["agent-threads"] }),
      queryClient.invalidateQueries({ queryKey: ["settings"] }),
      queryClient.invalidateQueries({ queryKey: ["model-providers"] }),
      queryClient.invalidateQueries({ queryKey: ["agent-context-usage"] }),
    ]);
    setNotice({
      kind: "ok",
      text: `${t("settings.kbSwitched")} ${payload.active ?? payload.path ?? fallbackLabel} (${payload.wiki_page_count ?? 0} ${t("explorer.pages")})`,
    });
  }

  async function switchKnowledgeBase(name: string) {
    setKbSwitching(name);
    try {
      await performKbSwitch({ name }, name);
    } catch (error) {
      setNotice({ kind: "error", text: error instanceof Error ? error.message : t("settings.workspaceError") });
    } finally {
      setKbSwitching(null);
    }
  }

  async function openOrSwitchKbByPath() {
    const trimmed = workspacePath.trim();
    if (!trimmed) return;
    setWorkspaceSaving(true);
    try {
      await performKbSwitch({ path: trimmed, create_if_missing: true, auto_register: true }, trimmed);
    } catch (error) {
      setNotice({ kind: "error", text: error instanceof Error ? error.message : t("settings.workspaceError") });
    } finally {
      setWorkspaceSaving(false);
    }
  }

  async function removeKnowledgeBase(name: string) {
    setKbRemoving(name);
    setNotice(undefined);
    try {
      const response = await productFetch(`/api/kbs/${encodeURIComponent(name)}`, {
        method: "DELETE",
      });
      const payload = await response.json().catch(() => null) as { detail?: string } | null;
      if (!response.ok) throw new Error(payload?.detail ?? t("settings.workspaceError"));
      await loadWorkspace();
      setNotice({ kind: "ok", text: `${t("settings.kbRemoved")} ${name}` });
    } catch (error) {
      setNotice({ kind: "error", text: error instanceof Error ? error.message : t("settings.workspaceError") });
    } finally {
      setKbRemoving(null);
    }
  }

  async function handleTestConverter() {
    setConverterTesting(true);
    setConverterTestError(null);
    try {
      const result = await testPdf2MdConverter({
        python_path: draft.pdf2md_python_path.trim(),
        pipeline_path: draft.pdf2md_pipeline_path.trim(),
        retry_path: draft.pdf2md_retry_path.trim(),
      });
      setConverterTestResult(result);
    } catch (error) {
      setConverterTestResult(null);
      setConverterTestError(error instanceof Error ? error.message : t("settings.pdf2mdTestError"));
    } finally {
      setConverterTesting(false);
    }
  }

  function formatDiskBytes(bytes: number): string {
    if (!Number.isFinite(bytes) || bytes <= 0) return "0 MB";
    if (bytes >= 1024 * 1024 * 1024) {
      return `${(bytes / (1024 * 1024 * 1024)).toFixed(2)} GB`;
    }
    return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
  }

  async function handleInstallPdf2MdEnv() {
    setEnvInstalling(true);
    setEnvActionError(null);
    setNotice(undefined);
    try {
      const job = await installPdf2MdEnv({
        use_hf_mirror: draft.pdf2md_use_hf_mirror,
        device: envDevice,
        pre_download_models: true,
        auto_enable: true,
      });
      const latest = await loadPdf2MdEnvStatus();
      if (!latest) {
        setEnvStatus((prev) =>
          prev
            ? { ...prev, state: "installing", active_job_id: job.job_id, active_job: job }
            : prev,
        );
      } else if (latest.state !== "installing") {
        setEnvInstalling(false);
        await loadSettings();
      }
      if (job.status === "succeeded") {
        setEnvInstalling(false);
        await loadSettings();
      }
    } catch (error) {
      setEnvInstalling(false);
      setEnvActionError(
        error instanceof Error ? error.message : t("settings.pdf2mdInstallError"),
      );
    }
  }

  async function handleUninstallPdf2MdEnv() {
    setEnvUninstalling(true);
    setEnvActionError(null);
    setNotice(undefined);
    try {
      const result = await uninstallPdf2MdEnv();
      setEnvStatus(result.status);
      await loadSettings();
      setNotice({
        kind: "ok",
        text: t("settings.pdf2mdUninstallSuccess").replace(
          "{size}",
          formatDiskBytes(result.freed_bytes),
        ),
      });
    } catch (error) {
      setEnvActionError(
        error instanceof Error ? error.message : t("settings.pdf2mdUninstallError"),
      );
    } finally {
      setEnvUninstalling(false);
    }
  }

  const page = section === "model"
    ? { eyebrow: t("settings.providersEyebrow"), title: t("settings.modelTitle") }
    : section === "literature"
      ? { eyebrow: t("settings.literatureEyebrow"), title: t("settings.literatureTitle") }
    : section === "interface"
      ? { eyebrow: t("settings.interfaceEyebrow"), title: t("settings.interfaceTitle") }
      : section === "memory"
        ? { eyebrow: t("memory.title"), title: t("memory.title") }
      : section === "workspace"
        ? { eyebrow: t("settings.workspace"), title: t("settings.workspaceTitle") }
        : { eyebrow: t("settings.localServices"), title: t("settings.runtimeTitle") };

  const availableModels = (catalog?.providers ?? [])
    .filter((provider) => provider.enabled)
    .flatMap((provider) =>
      provider.models
        .filter((model) => model.enabled)
        .map((model) => ({
          value: `${provider.id}/${model.id}`,
          label: `${provider.name} / ${model.display_name || model.id}`,
        })),
    );

  const vlmOptions = availableModels.some((item) => item.value === draft.vlm_model)
    || !draft.vlm_model
    ? availableModels
    : [{ value: draft.vlm_model, label: draft.vlm_model }, ...availableModels];

  const kbModelOptions = availableModels.some((item) => item.value === kbDraft.default_model)
    || !kbDraft.default_model
    ? availableModels
    : [{ value: kbDraft.default_model, label: kbDraft.default_model }, ...availableModels];

  return (
    <section className="settings-workspace">
      <aside className="settings-nav">
        <div className="settings-nav-heading">
          <span>{t("settings.eyebrow")}</span>
          <h1>{t("settings.title")}</h1>
        </div>
        <nav>
          <button className={section === "model" ? "active" : ""} onClick={() => selectSection("model")}>
            <Bot size={15} /><span><b>{t("settings.model")}</b></span>
          </button>
          <button data-testid="settings-literature-nav" className={section === "literature" ? "active" : ""} onClick={() => selectSection("literature")}>
            <BookOpen size={15} /><span><b>{t("settings.literature")}</b></span>
          </button>
          <button className={section === "interface" ? "active" : ""} onClick={() => selectSection("interface")}>
            <Languages size={15} /><span><b>{t("settings.interface")}</b></span>
          </button>
          <button className={section === "runtime" ? "active" : ""} onClick={() => selectSection("runtime")}>
            <Activity size={15} /><span><b>{t("settings.runtime")}</b></span>
          </button>
          <button data-testid="settings-workspace-nav" className={section === "workspace" ? "active" : ""} onClick={() => selectSection("workspace")}>
            <FolderOpen size={15} /><span><b>{t("settings.workspace")}</b></span>
          </button>
          <button data-testid="settings-memory-nav" className={section === "memory" ? "active" : ""} onClick={() => selectSection("memory")}>
            <BrainCircuit size={15} /><span><b>{t("memory.title")}</b></span>
          </button>
        </nav>
        <button className="settings-back" onClick={handleBackClick}><ArrowLeft size={14} />{t("settings.back")}</button>
      </aside>

      <div className="settings-scroll">
        <header className="settings-page-header">
          <div><span>{page.eyebrow}</span><h2>{page.title}</h2></div>
          {section !== "model" && (
            <button className="settings-save" onClick={() => void handleSave()} disabled={saving || loading}>
              {saving ? <LoaderCircle className="spin" size={14} /> : <Save size={14} />}{t("settings.save")}
            </button>
          )}
        </header>

        {section !== "workspace" && stored?.paths?.global_settings && (
          <div className="settings-scope-bar" data-testid="settings-global-banner">
            <span className="settings-scope-note">{t("settings.scopeGlobalOnlyHint")}</span>
            <span className="settings-scope-path" title={stored.paths.global_settings}>
              <code>{stored.paths.global_settings}</code>
            </span>
          </div>
        )}

        {pendingNavAction && (
          <div className="settings-unsaved-bar" role="alert" data-testid="settings-unsaved-guard">
            <span>{t("settings.unsavedGuard")}</span>
            <div className="settings-unsaved-actions">
              <button type="button" className="danger-confirm" onClick={confirmDiscardAndNavigate}>
                {t("settings.discardAndLeave")}
              </button>
              <button type="button" onClick={() => setPendingNavAction(null)}>
                {t("settings.stayAndEdit")}
              </button>
            </div>
          </div>
        )}

        {notice && <div className={`settings-notice ${notice.kind}`}>{notice.kind === "error" ? <XCircle size={15} /> : notice.kind === "restart" ? <RotateCcw size={15} /> : <CheckCircle2 size={15} />}<span>{notice.text}</span></div>}

        {loading ? (
          <div className="settings-loading"><LoaderCircle className="spin" size={18} />{t("settings.loading")}</div>
        ) : section === "literature" ? (
          <div className="settings-content" data-testid="settings-literature-section">
            <section className="settings-card">
              <div className="settings-card-title">
                <Eye size={16} />
                <div><h3>{t("settings.vlmTitle")}</h3></div>
              </div>
              <label className="settings-field">
                <span>{t("settings.vlmModelField")}</span>
                <select
                  data-testid="vlm-model-select"
                  value={draft.vlm_model}
                  onChange={(event) => updateDraft({ vlm_model: event.target.value })}
                >
                  <option value="">{t("settings.vlmFallbackOption")}</option>
                  {vlmOptions.map((item) => (
                    <option key={item.value} value={item.value}>{item.label}</option>
                  ))}
                </select>
              </label>
              <p className="context-window-hint">{t("settings.vlmHint")}</p>
            </section>

            <section className="settings-card">
              <div className="settings-card-title">
                <FileScan size={16} />
                <div><h3>{t("settings.pdf2mdTitle")}</h3></div>
              </div>
              <label className="settings-toggle">
                <input
                  data-testid="pdf2md-enabled-toggle"
                  type="checkbox"
                  checked={draft.pdf2md_enabled}
                  onChange={(event) => updateDraft({ pdf2md_enabled: event.target.checked })}
                />
                <span><FileScan size={13} />{t("settings.pdf2mdEnabled")}</span>
              </label>

              <div className="pdf2md-env-box" data-testid="pdf2md-env-status">
                <div className="pdf2md-env-head">
                  <strong>{t("settings.pdf2mdEnvCardTitle")}</strong>
                  <div className="pdf2md-env-badges">
                    <span className={`pdf2md-env-pill state-${envStatus?.state ?? "not_installed"}`}>
                      {envStatus?.state === "ready"
                        ? t("settings.pdf2mdEnvReady")
                        : envStatus?.state === "installing" || envInstalling
                          ? t("settings.pdf2mdEnvInstalling")
                          : envStatus?.state === "broken"
                            ? t("settings.pdf2mdEnvBroken")
                            : t("settings.pdf2mdEnvNotInstalled")}
                    </span>
                    {envStatus && (envStatus.resolved.python_source === "managed" || envStatus.resolved.python_source === "custom") && (
                      <span className="pdf2md-env-source-tag">
                        {envStatus.resolved.python_source === "custom"
                          ? t("settings.pdf2mdEnvSourceCustom")
                          : t("settings.pdf2mdEnvSourceManaged")}
                      </span>
                    )}
                  </div>
                </div>

                {envStatus && envStatus.disk_usage_bytes > 0 && (
                  <div className="pdf2md-env-meta">
                    <span>
                      {t("settings.pdf2mdEnvDiskUsage").replace(
                        "{size}",
                        formatDiskBytes(envStatus.disk_usage_bytes),
                      )}
                    </span>
                    {envStatus.device && <span>{envStatus.device.toUpperCase()}</span>}
                  </div>
                )}

                {envStatus && !envStatus.uv_available && (
                  <p className="pdf2md-env-warn">{t("settings.pdf2mdEnvUvMissing")}</p>
                )}

                {(envStatus?.state === "installing" || envInstalling) && (
                  <div className="pdf2md-env-progress" data-testid="pdf2md-env-progress">
                    <div className="job-progress-wrap">
                      <div className="job-progress-bar">
                        <div
                          className="job-progress-fill"
                          style={{ width: `${envStatus?.active_job?.progress?.percent ?? 10}%` }}
                        />
                      </div>
                      <span className="job-progress-percent">
                        {envStatus?.active_job?.progress?.percent ?? 10}%
                      </span>
                    </div>
                    <small>
                      {envStatus?.active_job?.progress?.message || t("settings.pdf2mdInstallingBtn")}
                    </small>
                  </div>
                )}

                {envStatus?.error && (
                  <p className="pdf2md-env-error">{envStatus.error}</p>
                )}
                {envActionError && (
                  <p className="pdf2md-env-error">{envActionError}</p>
                )}

                <label className="settings-toggle">
                  <input
                    data-testid="pdf2md-mirror-toggle"
                    type="checkbox"
                    checked={draft.pdf2md_use_hf_mirror}
                    onChange={(event) => updateDraft({ pdf2md_use_hf_mirror: event.target.checked })}
                  />
                  <span>{t("settings.pdf2mdMirrorToggle")}</span>
                </label>

                <label className="settings-field">
                  <span>{t("settings.pdf2mdDeviceLabel")}</span>
                  <select
                    data-testid="pdf2md-device-select"
                    value={envDevice}
                    onChange={(event) => setEnvDevice(event.target.value === "cuda" ? "cuda" : "cpu")}
                    disabled={envInstalling || envStatus?.state === "installing"}
                  >
                    <option value="cpu">{t("settings.pdf2mdDeviceCpu")}</option>
                    <option value="cuda">{t("settings.pdf2mdDeviceCuda")}</option>
                  </select>
                </label>

                <div className="converter-test-actions">
                  <button
                    type="button"
                    data-testid="pdf2md-install-btn"
                    className="converter-test-btn primary"
                    disabled={
                      envInstalling
                      || envUninstalling
                      || envStatus?.state === "installing"
                      || envStatus?.uv_available === false
                    }
                    onClick={() => void handleInstallPdf2MdEnv()}
                  >
                    {(envInstalling || envStatus?.state === "installing")
                      ? <LoaderCircle className="spin" size={14} />
                      : <Wrench size={14} />}
                    {envInstalling || envStatus?.state === "installing"
                      ? t("settings.pdf2mdInstallingBtn")
                      : envStatus?.state === "ready" || envStatus?.state === "broken"
                        ? t("settings.pdf2mdReinstallBtn")
                        : t("settings.pdf2mdInstallBtn")}
                  </button>

                  <button
                    type="button"
                    data-testid="test-converter-btn"
                    className="converter-test-btn"
                    disabled={converterTesting}
                    onClick={() => void handleTestConverter()}
                  >
                    {converterTesting ? <LoaderCircle className="spin" size={14} /> : <Wrench size={14} />}
                    {converterTesting ? t("settings.pdf2mdTesting") : t("settings.pdf2mdTest")}
                  </button>

                  {(envStatus?.state === "ready" || envStatus?.state === "broken") && (
                    <button
                      type="button"
                      data-testid="pdf2md-uninstall-btn"
                      className="converter-test-btn danger"
                      disabled={envUninstalling || envInstalling}
                      onClick={() => void handleUninstallPdf2MdEnv()}
                    >
                      {envUninstalling ? <LoaderCircle className="spin" size={14} /> : <XCircle size={14} />}
                      {envUninstalling ? t("settings.pdf2mdUninstallingBtn") : t("settings.pdf2mdUninstallBtn")}
                    </button>
                  )}
                </div>
              </div>

              <details className="settings-advanced" data-testid="pdf2md-advanced-details">
                <summary>{t("settings.pdf2mdAdvancedTitle")}</summary>
                <label className="settings-field">
                  <span>{t("settings.pdf2mdPythonPath")}</span>
                  <input
                    data-testid="pdf2md-python-path"
                    type="text"
                    value={draft.pdf2md_python_path}
                    onChange={(event) => updateDraft({ pdf2md_python_path: event.target.value })}
                    placeholder="~/.cellwiki/venvs/pdf2md/Scripts/python.exe"
                  />
                </label>
                <label className="settings-field">
                  <span>{t("settings.pdf2mdPipelinePath")}</span>
                  <input
                    data-testid="pdf2md-pipeline-path"
                    type="text"
                    value={draft.pdf2md_pipeline_path}
                    onChange={(event) => updateDraft({ pdf2md_pipeline_path: event.target.value })}
                    placeholder="(bundled pipeline.py)"
                  />
                </label>
                <label className="settings-field">
                  <span>{t("settings.pdf2mdRetryPath")}</span>
                  <input
                    data-testid="pdf2md-retry-path"
                    type="text"
                    value={draft.pdf2md_retry_path}
                    onChange={(event) => updateDraft({ pdf2md_retry_path: event.target.value })}
                    placeholder={t("settings.pdf2mdRetryPlaceholder")}
                  />
                </label>
                <div className="settings-inline-grid">
                  <label className="settings-field">
                    <span>{t("settings.pdf2mdFilterSizeKb")}</span>
                    <input
                      data-testid="pdf2md-filter-size-kb"
                      type="number"
                      min={0}
                      max={100000}
                      value={draft.pdf2md_filter_size_kb}
                      onChange={(event) => updateDraft({ pdf2md_filter_size_kb: Number(event.target.value) })}
                    />
                  </label>
                  <label className="settings-field">
                    <span>{t("settings.pdf2mdTimeoutSeconds")}</span>
                    <input
                      data-testid="pdf2md-timeout-seconds"
                      type="number"
                      min={10}
                      max={86400}
                      value={draft.pdf2md_timeout_seconds}
                      onChange={(event) => updateDraft({ pdf2md_timeout_seconds: Number(event.target.value) })}
                    />
                  </label>
                </div>
                <label className="settings-toggle">
                  <input
                    data-testid="pdf2md-offline-toggle"
                    type="checkbox"
                    checked={draft.pdf2md_offline}
                    onChange={(event) => updateDraft({ pdf2md_offline: event.target.checked })}
                  />
                  <span>{t("settings.pdf2mdOffline")}</span>
                </label>
              </details>

              {converterTestError && (
                <div className="provider-test-result error" data-testid="converter-test-result">
                  <XCircle size={15} />
                  <span><b>{converterTestError}</b></span>
                </div>
              )}

              {converterTestResult && (
                <div
                  className={`converter-test-result ${converterTestResult.ok ? "ok" : "error"}`}
                  data-testid="converter-test-result"
                >
                  <div className="converter-test-summary">
                    {converterTestResult.ok ? <CheckCircle2 size={15} /> : <XCircle size={15} />}
                    <strong>{converterTestResult.message}</strong>
                  </div>
                  <ul className="converter-check-list">
                    {(["python", "pipeline", "retry"] as const).map((key) => {
                      const item = converterTestResult.checks[key];
                      const label = key === "python"
                        ? t("settings.pdf2mdCheckPython")
                        : key === "pipeline"
                          ? t("settings.pdf2mdCheckPipeline")
                          : t("settings.pdf2mdCheckRetry");
                      return (
                        <li key={key} className={`converter-check-item ${item.ok ? "ok" : "error"}`}>
                          {item.ok ? <CheckCircle2 size={13} /> : <XCircle size={13} />}
                          <span className="converter-check-label">{label}</span>
                          {item.inferred && (
                            <em className="converter-check-tag">{t("settings.pdf2mdCheckInferred")}</em>
                          )}
                          {item.path && <code>{item.path}</code>}
                          {item.error && <small className="converter-check-error">{item.error}</small>}
                        </li>
                      );
                    })}
                  </ul>
                  {converterTestResult.warnings.length > 0 && (
                    <div className="converter-test-warnings">
                      {converterTestResult.warnings.map((warning, index) => (
                        <small key={index}>{warning}</small>
                      ))}
                    </div>
                  )}
                </div>
              )}
            </section>

            <section className="settings-card">
              <div className="settings-card-title">
                <FlaskConical size={16} />
                <div><h3>{t("settings.researchTitle")}</h3></div>
              </div>
              <label className="settings-toggle">
                <input
                  data-testid="external-research-toggle"
                  type="checkbox"
                  checked={draft.enable_external_research}
                  onChange={(event) => updateDraft({ enable_external_research: event.target.checked })}
                />
                <span><FlaskConical size={13} />{t("settings.externalResearch")}</span>
              </label>
              <label className="settings-field">
                <span>{t("settings.researchUnpaywallEmail")}</span>
                <input
                  data-testid="research-unpaywall-email"
                  type="email"
                  value={draft.research_unpaywall_email}
                  onChange={(event) => updateDraft({ research_unpaywall_email: event.target.value })}
                  placeholder="researcher@example.edu"
                />
              </label>
              <div className="settings-inline-grid">
                <label className="settings-field">
                  <span>{t("settings.researchS2ApiKeyEnv")}</span>
                  <input
                    data-testid="research-s2-key-env"
                    type="text"
                    value={draft.research_semantic_scholar_api_key_env}
                    onChange={(event) => updateDraft({ research_semantic_scholar_api_key_env: event.target.value })}
                    placeholder="SEMANTIC_SCHOLAR_API_KEY"
                  />
                </label>
                <label className="settings-field">
                  <span>{t("settings.researchDefaultMaxResults")}</span>
                  <input
                    data-testid="research-default-max-results"
                    type="number"
                    min={1}
                    max={100}
                    value={draft.research_default_max_results}
                    onChange={(event) => updateDraft({ research_default_max_results: Number(event.target.value) })}
                  />
                </label>
              </div>
            </section>
          </div>
        ) : section === "memory" ? (
          <div className="settings-content">
            <section className="settings-card">
              <div className="settings-card-title">
                <BrainCircuit size={16} />
                <div><h3>{t("memory.title")}</h3></div>
              </div>
              <label className="settings-toggle">
                <input data-testid="memory-enabled-toggle" type="checkbox" checked={draft.agent_memory_enabled} onChange={(event) => updateDraft({ agent_memory_enabled: event.target.checked })} />
                <span><BrainCircuit size={13} />{t("memory.enabled")}</span>
              </label>
              <label className="settings-toggle">
                <input type="checkbox" checked={draft.agent_memory_auto_extract} onChange={(event) => updateDraft({ agent_memory_auto_extract: event.target.checked })} />
                <span>{t("memory.autoExtract")}</span>
              </label>
              <label className="settings-field">
                <span>{t("memory.minIdleHours")}</span>
                <input type="number" min={1} max={720} value={draft.agent_memory_min_idle_hours} onChange={(event) => updateDraft({ agent_memory_min_idle_hours: Number(event.target.value) })} />
              </label>
              <label className="settings-toggle">
                <input type="checkbox" checked={draft.agent_memory_use} onChange={(event) => updateDraft({ agent_memory_use: event.target.checked })} />
                <span>{t("memory.use")}</span>
              </label>
              <label className="settings-toggle">
                <input type="checkbox" checked={draft.agent_memory_generate} onChange={(event) => updateDraft({ agent_memory_generate: event.target.checked })} />
                <span>{t("memory.generate")}</span>
              </label>
              <details className="settings-advanced">
                <summary>{t("memory.advanced")}</summary>
                <label className="settings-field">
                  <span>{t("memory.debounce")}</span>
                  <input type="number" min={1} max={720} value={draft.agent_memory_debounce_minutes} onChange={(event) => updateDraft({ agent_memory_debounce_minutes: Number(event.target.value) })} />
                </label>
                <label className="settings-field">
                  <span>{t("memory.maxAgeDays")}</span>
                  <input type="number" min={1} max={3650} value={draft.agent_memory_max_age_days} onChange={(event) => updateDraft({ agent_memory_max_age_days: Number(event.target.value) })} />
                </label>
                <label className="settings-field">
                  <span>{t("memory.maxThreadsPerScan")}</span>
                  <input type="number" min={1} max={100} value={draft.agent_memory_max_threads_per_scan} onChange={(event) => updateDraft({ agent_memory_max_threads_per_scan: Number(event.target.value) })} />
                </label>
                <label className="settings-field">
                  <span>{t("memory.dailyLimit")}</span>
                  <input type="number" min={1} max={500} value={draft.agent_memory_daily_extractions} onChange={(event) => updateDraft({ agent_memory_daily_extractions: Number(event.target.value) })} />
                </label>
              </details>
            </section>
            <MemoryPanel />
          </div>
        ) : section === "workspace" ? (
          <div className="settings-content">
            <section className="settings-card workspace-card" data-testid="kb-manager-card">
              <div className="settings-card-title">
                <Server size={16} />
                <div><h3>{t("settings.workspaceTitle")}</h3></div>
              </div>
              <p className="context-window-hint">{t("settings.kbSwitchHint")}</p>
              <label className="settings-field">
                <span>{t("settings.workspacePath")}</span>
                <input
                  data-testid="workspace-path"
                  value={workspacePath}
                  disabled={workspaceSaving || kbSwitching !== null}
                  onChange={(event) => setWorkspacePath(event.target.value)}
                  placeholder="D:\KB\my-kb"
                />
              </label>
              <div className="workspace-actions">
                {isDesktopRuntime && (
                  <button className="workspace-browse" type="button" onClick={() => void pickWorkspaceDirectory()}>
                    {t("settings.workspaceBrowse")}
                  </button>
                )}
                <button
                  className="workspace-select"
                  type="button"
                  data-testid="kb-open-switch-btn"
                  onClick={() => void openOrSwitchKbByPath()}
                  disabled={workspaceSaving || !workspacePath.trim()}
                >
                  {workspaceSaving ? <LoaderCircle className="spin" size={14} /> : <FolderOpen size={14} />}
                  {t("settings.workspaceSelect")}
                </button>
              </div>
              {kbList.length > 0 && (
                <div className="kb-switcher-list" data-testid="kb-switcher-list">
                  {kbList.map((kb) => (
                    <div key={kb.name} className="kb-switcher-row">
                      <div>
                        <strong>{kb.name}</strong> {kb.is_current && <span>{t("settings.kbActive")}</span>}
                        <div className="kb-switcher-meta" title={kb.path}>{kb.total_pages} {t("explorer.pages")} · {kb.path}</div>
                      </div>
                      <div className="kb-row-actions">
                        <button
                          type="button"
                          className="kb-switch-btn"
                          disabled={kb.is_current || kbSwitching !== null || workspaceSaving}
                          onClick={() => void switchKnowledgeBase(kb.name)}
                        >
                          {kbSwitching === kb.name ? "..." : kb.is_current ? t("settings.kbCurrent") : t("settings.kbSwitch")}
                        </button>
                        {!kb.is_current && (
                          <button
                            type="button"
                            className="settings-reset-btn"
                            title={t("settings.kbRemoveHint")}
                            disabled={kbRemoving !== null || kbSwitching !== null}
                            onClick={() => void removeKnowledgeBase(kb.name)}
                          >
                            {kbRemoving === kb.name ? "..." : t("settings.kbRemove")}
                          </button>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </section>

            <section className="settings-card" data-testid="kb-overrides-card">
              <div className="settings-card-title">
                <SlidersHorizontal size={16} />
                <div><h3>{t("settings.kbOverridesTitle")}</h3></div>
              </div>
              <p className="context-window-hint">{t("settings.kbOverridesHint")}</p>
              {stored?.paths?.workspace_settings && (
                <div className="settings-scope-bar">
                  <span className="settings-scope-note">{t("settings.kbOverrideFilePath")}</span>
                  <span className="settings-scope-path" title={stored.paths.workspace_settings}>
                    <code>{stored.paths.workspace_settings}</code>
                  </span>
                </div>
              )}

              <div className="kb-override-list">
                <div className="kb-override-item">
                  <div className="kb-override-head">
                    <strong>{t("settings.workspaceDefaultModel")}</strong>
                    {renderKbOverrideControl("default_model", "default_model")}
                  </div>
                  <label className="settings-field">
                    <select
                      data-testid="workspace-default-model"
                      value={kbDraft.default_model}
                      onChange={(event) => updateKbDraft({ default_model: event.target.value })}
                    >
                      <option value="">{t("settings.workspaceDefaultModelInherit")}</option>
                      {kbModelOptions.map((item) => (
                        <option key={item.value} value={item.value}>{item.label}</option>
                      ))}
                    </select>
                  </label>
                </div>

                <div className="kb-override-item">
                  <div className="kb-override-head">
                    <strong>{t("settings.approvalTitle")}</strong>
                    {renderKbOverrideControl("auto_accept_pending_diffs", "auto_accept_pending_diffs")}
                  </div>
                  <label className="settings-toggle">
                    <input
                      data-testid="kb-override-auto-accept"
                      type="checkbox"
                      checked={kbDraft.auto_accept_pending_diffs}
                      onChange={(event) => updateKbDraft({ auto_accept_pending_diffs: event.target.checked })}
                    />
                    <span><ShieldCheck size={13} />{t("settings.autoAccept")}</span>
                  </label>
                </div>

                <div className="kb-override-item">
                  <div className="kb-override-head">
                    <strong>{t("settings.contextWindowTitle")}</strong>
                    {renderKbOverrideControl("agent.context_max_tokens", "agent_context_max_tokens")}
                  </div>
                  <div className="context-window-control">
                    <input
                      data-testid="kb-override-context-slider"
                      className="context-window-slider"
                      type="range"
                      min={0}
                      max={contextPresets.length - 1}
                      step={1}
                      value={kbContextIndex}
                      aria-label={t("settings.contextWindowTitle")}
                      onChange={(event) => {
                        const preset = contextPresets[Number(event.target.value)];
                        if (preset !== undefined) {
                          updateKbDraft({ agent_context_max_tokens: preset });
                        }
                      }}
                    />
                    <div className="context-window-ticks" aria-hidden="true">
                      {contextPresets.map((preset) => (
                        <span
                          key={preset}
                          className={preset === kbDraft.agent_context_max_tokens ? "active" : ""}
                        >
                          {formatContextWindow(preset)}
                        </span>
                      ))}
                    </div>
                  </div>
                  <div className="context-window-summary">
                    <span>{t("settings.contextWindowCurrent")}</span>
                    <strong>{formatContextWindow(kbDraft.agent_context_max_tokens)}</strong>
                  </div>
                </div>

                <div className="kb-override-item">
                  <div className="kb-override-head">
                    <strong>{t("settings.researchTitle")}</strong>
                    {renderKbOverrideControl("enable_external_research", "enable_external_research")}
                  </div>
                  <label className="settings-toggle">
                    <input
                      data-testid="kb-override-external-research"
                      type="checkbox"
                      checked={kbDraft.enable_external_research}
                      onChange={(event) => updateKbDraft({ enable_external_research: event.target.checked })}
                    />
                    <span><FlaskConical size={13} />{t("settings.externalResearch")}</span>
                  </label>
                </div>

                <div className="kb-override-item">
                  <div className="kb-override-head">
                    <strong>{t("memory.title")}</strong>
                    {renderKbOverrideControl("memory.enabled", "agent_memory_enabled")}
                  </div>
                  <label className="settings-toggle">
                    <input
                      data-testid="kb-override-memory-enabled"
                      type="checkbox"
                      checked={kbDraft.agent_memory_enabled}
                      onChange={(event) => updateKbDraft({ agent_memory_enabled: event.target.checked })}
                    />
                    <span><BrainCircuit size={13} />{t("memory.enabled")}</span>
                  </label>
                </div>
              </div>
            </section>
          </div>
        ) : section === "model" ? (
          <div className="settings-content">
            <section className="settings-card provider-catalog-card">
              <ProviderManager
                onNotice={setNotice}
                onDirtyChange={setProviderDirty}
                onCatalogChanged={() => {
                  void loadCatalog();
                  void loadSettings();
                }}
              />
            </section>
          </div>
        ) : section === "interface" ? (
          <div className="settings-content" data-testid="settings-interface-section">
            <section className="settings-card language-card">
              <div className="settings-card-title"><Languages size={16} /><div><h3>{t("settings.languageTitle")}</h3></div></div>
              <div className="language-options">
                <button className={draft.app_language === "zh-CN" ? "active" : ""} onClick={() => updateDraft({ app_language: "zh-CN" })}><span className="language-monogram">中</span><span><b>{t("settings.chinese")}</b></span><i /></button>
                <button className={draft.app_language === "en" ? "active" : ""} onClick={() => updateDraft({ app_language: "en" })}><span className="language-monogram">EN</span><span><b>{t("settings.english")}</b></span><i /></button>
              </div>
            </section>
            <section className="settings-card">
              <div className="settings-card-title"><Palette size={16} /><div><h3>{t("settings.themeTitle")}</h3></div></div>
              <label className="settings-field">
                <select aria-label={t("settings.themeTitle")} value={draft.ui_theme} onChange={(event) => updateDraft({ ui_theme: event.target.value })}>
                  <option value="auto">{t("settings.themeAuto")}</option>
                  <option value="light">{t("settings.themeLight")}</option>
                  <option value="dark">{t("settings.themeDark")}</option>
                </select>
              </label>
            </section>
          </div>
        ) : (
          <div className="settings-content">
            <section className="settings-card runtime-grid">
              <RuntimeStatus label={t("settings.runtimeApiLabel")} endpoint={runtime.productApiOrigin || "127.0.0.1"} online={runtime.ready} />
              <RuntimeStatus label={t("settings.runtimeModeLabel")} endpoint={runtime.mode} online={runtime.ready} />
            </section>
            <section className="settings-card context-window-card">
              <div className="settings-card-title">
                <Activity size={16} />
                <div><h3>{t("settings.contextWindowTitle")}</h3></div>
                <span className="provider-restart-badge">{t("settings.contextWindowRestartBadge")}</span>
              </div>
              <div className="context-window-control">
                <input
                  data-testid="context-window-slider"
                  className="context-window-slider"
                  type="range"
                  min={0}
                  max={contextPresets.length - 1}
                  step={1}
                  value={globalContextIndex}
                  aria-label={t("settings.contextWindowTitle")}
                  onChange={(event) => {
                    const preset = contextPresets[Number(event.target.value)];
                    if (preset !== undefined) {
                      updateDraft({ agent_context_max_tokens: preset });
                    }
                  }}
                />
                <div className="context-window-ticks" aria-hidden="true">
                  {contextPresets.map((preset) => (
                    <span
                      key={preset}
                      className={preset === draft.agent_context_max_tokens ? "active" : ""}
                    >
                      {formatContextWindow(preset)}
                    </span>
                  ))}
                </div>
              </div>
              <div className="context-window-summary">
                <span>{t("settings.contextWindowCurrent")}</span>
                <strong>{formatContextWindow(draft.agent_context_max_tokens)}</strong>
              </div>
              <p className="context-window-hint">{t("settings.contextWindowHint")}</p>
            </section>
            <section className="settings-card">
              <div className="settings-card-title">
                <ShieldCheck size={16} />
                <div><h3>{t("settings.approvalTitle")}</h3></div>
              </div>
              <label className="settings-toggle">
                <input
                  data-testid="auto-accept-toggle"
                  type="checkbox"
                  checked={draft.auto_accept_pending_diffs}
                  onChange={(event) => updateDraft({ auto_accept_pending_diffs: event.target.checked })}
                />
                <span><ShieldCheck size={13} />{t("settings.autoAccept")}</span>
              </label>
            </section>
            <section className="settings-card">
              <div className="settings-card-title">
                <Activity size={16} />
                <div><h3>{t("settings.logging")}</h3></div>
              </div>
              <label className="settings-field"><span>{t("settings.logLevel")}</span><select value={draft.log_level} onChange={(event) => updateDraft({ log_level: event.target.value as AppSettings["log_level"] })}>{["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"].map((level) => <option key={level}>{level}</option>)}</select></label>
            </section>
            {isDesktopRuntime ? (
              <section className="settings-card runtime-actions">
                <button onClick={() => void restartBackend().then(setRuntime).catch((error) => setNotice({ kind: "error", text: String(error) }))}><RotateCcw size={14} />{t("settings.restartBackend")}</button>
                <button onClick={() => void openLogsDirectory().catch((error) => setNotice({ kind: "error", text: String(error) }))}><FolderOpen size={14} />{t("settings.openLogs")}</button>
                {runtime.logsDir && <small>{runtime.logsDir}</small>}
              </section>
            ) : (
              <section className="settings-card">
                <p className="context-window-hint">{t("settings.runtimeWebHint")}</p>
              </section>
            )}
          </div>
        )}
      </div>
    </section>
  );
}

function RuntimeStatus({ label, endpoint, online }: { label: string; endpoint: string; online: boolean }) {
  const { t } = useI18n();
  return <div className="runtime-status"><span className={online ? "online" : "offline"}><i />{online ? t("runtime.online") : t("runtime.offline")}</span><h3>{label}</h3><p>{endpoint}</p></div>;
}
