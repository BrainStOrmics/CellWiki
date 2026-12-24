import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { LanguageProvider } from "../i18n";
import { useUiStore } from "../stores/ui-store";
import { SettingsView } from "./SettingsView";

const { productFetch } = vi.hoisted(() => ({
  productFetch: vi.fn((path: string, init?: { method?: string; body?: string }) => {
    if (path === "/api/settings") {
      return Promise.resolve({
        ok: true,
        json: async () => ({
          openai_base_url: "",
          openai_model: "test-model",
          openai_api_protocol: "chat_completions",
          openai_api_key_configured: false,
          log_level: "INFO",
          app_language: "zh-CN",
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
          auto_accept_pending_diffs: false,
          agent_context_max_tokens: init?.method === "POST" ? 1000000 : 512000,
          agent_context_max_token_presets: [200000, 400000, 512000, 1000000],
          fallback_model_input_tokens: 262144,
          vlm_model: { provider_id: "vision-provider", model_id: "qwen-vl-max" },
          converters: {
            pdf2md: {
              enabled: true,
              python_path: "C:\\Python311\\python.exe",
              pipeline_path: "D:\\tools\\pdf2md\\pipeline.py",
              retry_path: "",
              filter_size_kb: 30,
              offline: false,
              timeout_seconds: 1800,
            },
          },
          research: {
            unpaywall_email: "lab@example.edu",
            semantic_scholar_api_key_env: "S2_API_KEY",
            default_max_results: 15,
          },
          paths: {
            config_dir: "C:\\Users\\test\\.cellwiki",
            global_settings: "C:\\Users\\test\\.cellwiki\\settings.json",
            workspace_settings: "D:\\KB\\current\\.cellwiki\\settings.json",
            credentials: "C:\\Users\\test\\.cellwiki\\credentials.json",
            state: "C:\\Users\\test\\.cellwiki\\state.json",
          },
          sources: {
            auto_accept_pending_diffs: "default",
            "agent.context_max_tokens": "global",
            enable_external_research: "default",
            "memory.enabled": "default",
          },
          restart_required: false,
        }),
      });
    }
    if (path === "/api/model-providers") {
      return Promise.resolve({
        ok: true,
        json: async () => ({
          version: 1,
          default_selection: { provider_id: "vision-provider", model_id: "qwen-vl-max" },
          providers: [
            {
              id: "vision-provider",
              name: "Vision Provider",
              base_url: "https://api.example.com/v1",
              protocol: "chat_completions",
              enabled: true,
              models: [
                { id: "qwen-vl-max", display_name: "Qwen VL Max", enabled: true },
                { id: "gpt-4o", display_name: "GPT-4o", enabled: true },
              ],
              request_overrides: {},
              source: "user",
              api_key_configured: true,
            },
          ],
        }),
      });
    }
    if (path === "/api/converters/pdf2md/status") {
      return Promise.resolve({
        ok: true,
        json: async () => ({
          state: "ready",
          managed_venv_dir: "C:\\Users\\demo\\.cellwiki\\venvs\\pdf2md",
          managed_python_path: "C:\\Users\\demo\\.cellwiki\\venvs\\pdf2md\\Scripts\\python.exe",
          managed_models_dir: "C:\\Users\\demo\\.cellwiki\\models\\pdf2md",
          bundled_pipeline_path: "D:\\GitHub\\CellWiki\\src\\cellwiki\\converters\\pdf2md_bundle\\examples\\pipeline.py",
          uv_available: true,
          uv_path: "uv.exe",
          disk_usage_bytes: 2_500_000_000,
          device: "cpu",
          use_hf_mirror: false,
          models_downloaded: true,
          resolved: {
            python_path: "C:\\Python311\\python.exe",
            pipeline_path: "D:\\tools\\pdf2md\\pipeline.py",
            retry_path: "D:\\tools\\pdf2md\\retry_failures.py",
            python_source: "custom",
            pipeline_source: "custom",
            retry_source: "inferred",
          },
        }),
      });
    }
    if (path === "/api/converters/pdf2md/install" && init?.method === "POST") {
      return Promise.resolve({
        ok: true,
        json: async () => ({
          job_id: "job_setup_1",
          kind: "pdf2md_setup",
          status: "queued",
          stage: "queued",
          progress: { stage: "queued", stage_index: 0, stage_total: 5, panels_done: 0, panels_total: 0, failed_panels: [], message: "Queued", percent: 0 },
          result: {},
          resume: false,
          params: {},
          created_at: "2026-12-07T00:00:00Z",
          updated_at: "2026-12-07T00:00:00Z",
        }),
      });
    }
    if (path === "/api/converters/pdf2md/uninstall" && init?.method === "POST") {
      return Promise.resolve({
        ok: true,
        json: async () => ({
          uninstalled: true,
          freed_bytes: 2_500_000_000,
          status: {
            state: "not_installed",
            managed_venv_dir: "C:\\Users\\demo\\.cellwiki\\venvs\\pdf2md",
            managed_python_path: "C:\\Users\\demo\\.cellwiki\\venvs\\pdf2md\\Scripts\\python.exe",
            managed_models_dir: "C:\\Users\\demo\\.cellwiki\\models\\pdf2md",
            bundled_pipeline_path: "D:\\GitHub\\CellWiki\\src\\cellwiki\\converters\\pdf2md_bundle\\examples\\pipeline.py",
            uv_available: true,
            disk_usage_bytes: 0,
            resolved: {
              python_path: "",
              pipeline_path: "D:\\GitHub\\CellWiki\\src\\cellwiki\\converters\\pdf2md_bundle\\examples\\pipeline.py",
              retry_path: "",
              python_source: "none",
              pipeline_source: "bundled",
              retry_source: "bundled",
            },
          },
        }),
      });
    }
    if (path === "/api/settings/test-converter") {
      return Promise.resolve({
        ok: true,
        json: async () => ({
          ok: true,
          enabled: true,
          python_path: "C:\\Python311\\python.exe",
          pipeline_path: "D:\\tools\\pdf2md\\pipeline.py",
          retry_path: "D:\\tools\\pdf2md\\retry_failures.py",
          retry_inferred: true,
          checks: {
            python: { ok: true, path: "C:\\Python311\\python.exe", error: null },
            pipeline: { ok: true, path: "D:\\tools\\pdf2md\\pipeline.py", error: null },
            retry: { ok: true, path: "D:\\tools\\pdf2md\\retry_failures.py", inferred: true, error: null },
          },
          errors: [],
          warnings: [],
          message: "pdf2md converter paths are valid",
        }),
      });
    }
    if (path === "/api/workspace") {
      return Promise.resolve({
        ok: true,
        json: async () => ({ path: "D:\\KB\\current", git_ready: true, wiki_page_count: 3 }),
      });
    }
    if (path === "/api/kbs") {
      return Promise.resolve({
        ok: true,
        json: async () => ({
          active: "CellWiki-woAB",
          databases: [
            { name: "CellWiki-woAB", path: "D:\\KB\\current", description: "", is_current: true, total_pages: 3 },
            { name: "CellWiki-wAB", path: "D:\\KB\\next", description: "", is_current: false, total_pages: 12 },
          ],
        }),
      });
    }
    if (path === "/api/kbs/switch") {
      const parsed = init?.body ? JSON.parse(init.body) as { name?: string; path?: string } : {};
      return Promise.resolve({
        ok: true,
        json: async () => ({
          status: "switched",
          requires_restart: false,
          active: parsed.name ?? "new",
          path: parsed.path ?? "D:\\KB\\next",
          wiki_page_count: parsed.path ? 0 : 12,
        }),
      });
    }
    if (path.startsWith("/api/kbs/") && init?.method === "DELETE") {
      return Promise.resolve({
        ok: true,
        json: async () => ({ status: "removed", name: decodeURIComponent(path.slice("/api/kbs/".length)) }),
      });
    }
    if (path === "/health") return Promise.resolve({ ok: true });
    return Promise.resolve({ ok: true, json: async () => ({}) });
  }),
}));

vi.mock("../runtime", () => ({
  isDesktopRuntime: false,
  productFetch,
  openLogsDirectory: vi.fn(),
  restartBackend: vi.fn(),
  runtimeConfig: () => ({ productApiOrigin: "http://127.0.0.1:8000", mode: "development", logsDir: "logs", ready: true }),
}));

function renderSettings(options?: {
  onWorkspaceSwitched?: () => void;
  onClose?: () => void;
  initialSection?: "model" | "literature" | "interface" | "runtime" | "workspace" | "memory";
}) {
  const queryClient = new QueryClient({ defaultOptions: { queries: { retry: false } } });
  return {
    queryClient,
    ...render(
      <QueryClientProvider client={queryClient}>
        <LanguageProvider initialLanguage="zh-CN">
          <SettingsView
            initialSection={options?.initialSection}
            onClose={options?.onClose ?? vi.fn()}
            onWorkspaceSwitched={options?.onWorkspaceSwitched}
          />
        </LanguageProvider>
      </QueryClientProvider>,
    ),
  };
}

afterEach(() => {
  cleanup();
  productFetch.mockClear();
});

describe("SettingsView knowledge base & unified settings", () => {
  it("opens and hot-switches a KB folder via /api/kbs/switch without restart", async () => {
    const onWorkspaceSwitched = vi.fn();
    renderSettings({ onWorkspaceSwitched });

    fireEvent.click(screen.getByTestId("settings-workspace-nav"));
    await waitFor(() => expect(screen.getByTestId("workspace-path")).toHaveValue("D:\\KB\\current"));

    fireEvent.change(screen.getByTestId("workspace-path"), { target: { value: "D:\\KB\\new" } });
    fireEvent.click(screen.getByTestId("kb-open-switch-btn"));

    await waitFor(() => expect(productFetch).toHaveBeenCalledWith(
      "/api/kbs/switch",
      expect.objectContaining({
        method: "POST",
        body: JSON.stringify({ path: "D:\\KB\\new", create_if_missing: true, auto_register: true }),
      }),
    ));
    expect(onWorkspaceSwitched).toHaveBeenCalledTimes(1);
  });

  it("removes a non-current KB from the saved list via DELETE /api/kbs/{name}", async () => {
    renderSettings();

    fireEvent.click(screen.getByTestId("settings-workspace-nav"));
    await waitFor(() => expect(screen.getByRole("button", { name: "移出列表" })).toBeInTheDocument());

    fireEvent.click(screen.getByRole("button", { name: "移出列表" }));

    await waitFor(() => expect(productFetch).toHaveBeenCalledWith(
      "/api/kbs/CellWiki-wAB",
      expect.objectContaining({ method: "DELETE" }),
    ));
  });

  it("saves global context-window and auto-accept defaults from the runtime section", async () => {
    renderSettings();

    fireEvent.click(screen.getByRole("button", { name: "运行环境" }));
    await waitFor(() => expect(screen.getByTestId("context-window-slider")).toHaveValue("2"));
    expect(screen.getAllByText("512K").length).toBeGreaterThan(0);

    fireEvent.change(screen.getByTestId("context-window-slider"), { target: { value: "3" } });
    fireEvent.click(screen.getByTestId("auto-accept-toggle"));
    fireEvent.click(screen.getByRole("button", { name: /保存设置/ }));

    await waitFor(() => {
      const saveCall = productFetch.mock.calls.find(
        ([callPath, init]) => callPath === "/api/settings" && init?.method === "POST",
      );
      expect(saveCall).toBeTruthy();
      const body = JSON.parse(String(saveCall?.[1]?.body)) as Record<string, unknown>;
      expect(body.scope).toBe("global");
      expect(body.agent_context_max_tokens).toBe(1000000);
      expect(body.auto_accept_pending_diffs).toBe(true);
    });
  });

  it("saves concentrated per-KB overrides from the Knowledge base tab without leaking global-only fields", async () => {
    renderSettings();

    fireEvent.click(screen.getByTestId("settings-workspace-nav"));
    await waitFor(() => expect(screen.getByTestId("kb-overrides-card")).toBeInTheDocument());

    fireEvent.change(screen.getByTestId("workspace-default-model"), {
      target: { value: "vision-provider/gpt-4o" },
    });
    fireEvent.click(screen.getByTestId("kb-override-auto-accept"));
    fireEvent.click(screen.getByTestId("kb-override-external-research"));
    fireEvent.click(screen.getByRole("button", { name: /保存设置/ }));

    await waitFor(() => {
      const saveCall = productFetch.mock.calls.find(
        ([callPath, init]) => callPath === "/api/settings" && init?.method === "POST",
      );
      expect(saveCall).toBeTruthy();
      const body = JSON.parse(String(saveCall?.[1]?.body)) as Record<string, unknown>;
      expect(body.scope).toBe("workspace");
      expect(body.default_model).toBe("vision-provider/gpt-4o");
      expect(body.auto_accept_pending_diffs).toBe(true);
      expect(body.enable_external_research).toBe(true);
      expect(body).not.toHaveProperty("vlm_model");
      expect(body).not.toHaveProperty("converters");
      expect(body).not.toHaveProperty("research");
    });
  });

  it("always saves global UI settings on the Interface tab even after editing KB overrides, and has no duplicate research toggle", async () => {
    renderSettings();

    // First touch a KB override, then switch to Interface and change language.
    fireEvent.click(screen.getByTestId("settings-workspace-nav"));
    await waitFor(() => expect(screen.getByTestId("kb-override-auto-accept")).toBeInTheDocument());
    fireEvent.click(screen.getByTestId("kb-override-auto-accept"));

    fireEvent.click(screen.getByRole("button", { name: "界面" }));
    await waitFor(() => expect(screen.getByTestId("settings-interface-section")).toBeInTheDocument());
    expect(screen.queryByText("实验性 Agent 能力")).not.toBeInTheDocument();

    fireEvent.click(screen.getByRole("button", { name: /English/ }));
    fireEvent.click(screen.getByRole("button", { name: /保存设置/ }));

    await waitFor(() => {
      const saveCall = productFetch.mock.calls.find(
        ([callPath, init]) => callPath === "/api/settings" && init?.method === "POST",
      );
      expect(saveCall).toBeTruthy();
      const body = JSON.parse(String(saveCall?.[1]?.body)) as Record<string, unknown>;
      expect(body.scope).toBe("global");
      expect(body.app_language).toBe("en");
    });
  });

  it("renders global Literature & PDF Conversion settings, tests converter, and saves payload", async () => {
    renderSettings();

    fireEvent.click(screen.getByTestId("settings-literature-nav"));
    await waitFor(() => expect(screen.getByTestId("vlm-model-select")).toHaveValue("vision-provider/qwen-vl-max"));
    expect(screen.getByTestId("pdf2md-enabled-toggle")).toBeChecked();
    expect(screen.getByTestId("pdf2md-python-path")).toHaveValue("C:\\Python311\\python.exe");
    expect(screen.getByTestId("research-unpaywall-email")).toHaveValue("lab@example.edu");
    expect(screen.getByTestId("research-default-max-results")).toHaveValue(15);

    fireEvent.click(screen.getByTestId("test-converter-btn"));
    await waitFor(() => expect(screen.getByTestId("converter-test-result")).toHaveTextContent("pdf2md converter paths are valid"));
    expect(productFetch).toHaveBeenCalledWith(
      "/api/settings/test-converter",
      expect.objectContaining({ method: "POST" }),
    );

    fireEvent.change(screen.getByTestId("vlm-model-select"), { target: { value: "" } });
    fireEvent.change(screen.getByTestId("research-unpaywall-email"), { target: { value: "pi@lab.org" } });
    fireEvent.click(screen.getByRole("button", { name: /保存设置/ }));

    await waitFor(() => {
      const saveCall = productFetch.mock.calls.find(
        ([callPath, init]) => callPath === "/api/settings" && init?.method === "POST" && init.body?.includes("pi@lab.org"),
      );
      expect(saveCall).toBeTruthy();
      const body = JSON.parse(String(saveCall?.[1]?.body)) as Record<string, unknown>;
      expect(body.scope).toBe("global");
      expect(body.vlm_model).toBeNull();
      expect(body.converters).toMatchObject({
        pdf2md: {
          enabled: true,
          python_path: "C:\\Python311\\python.exe",
        },
      });
      expect(body.research).toMatchObject({
        unpaywall_email: "pi@lab.org",
        default_max_results: 15,
      });
    });
  });

  it("displays managed pdf2md env card and triggers install and uninstall actions", async () => {
    renderSettings();

    fireEvent.click(screen.getByTestId("settings-literature-nav"));
    await waitFor(() => expect(screen.getByTestId("pdf2md-env-status")).toHaveTextContent("已就绪"));
    expect(screen.getByTestId("pdf2md-env-status")).toHaveTextContent("2.33 GB");

    fireEvent.click(screen.getByTestId("pdf2md-mirror-toggle"));
    fireEvent.change(screen.getByTestId("pdf2md-device-select"), { target: { value: "cuda" } });
    fireEvent.click(screen.getByTestId("pdf2md-install-btn"));

    await waitFor(() => expect(productFetch).toHaveBeenCalledWith(
      "/api/converters/pdf2md/install",
      expect.objectContaining({
        method: "POST",
        body: JSON.stringify({
          use_hf_mirror: true,
          device: "cuda",
          pre_download_models: true,
          auto_enable: true,
        }),
      }),
    ));

    fireEvent.click(screen.getByTestId("pdf2md-uninstall-btn"));
    await waitFor(() => expect(productFetch).toHaveBeenCalledWith(
      "/api/converters/pdf2md/uninstall",
      expect.objectContaining({ method: "POST" }),
    ));
  });

  it("refreshes settings, invalidates queries, clears UI store, and notifies AppShell on KB hot-switch", async () => {
    const onWorkspaceSwitched = vi.fn();
    useUiStore.setState({
      activeThreadId: "thread_old",
      composerPageRef: { page_id: "old_cell", title: "Old Cell" },
      activeAttachmentIds: ["att_1"],
      selectedText: "stale quote",
      selectedModel: { provider_id: "p1", model_id: "m1" },
    });
    const { queryClient } = renderSettings({ onWorkspaceSwitched });
    const invalidateSpy = vi.spyOn(queryClient, "invalidateQueries");

    fireEvent.click(screen.getByTestId("settings-workspace-nav"));
    await waitFor(() => expect(screen.getByRole("button", { name: "切换" })).toBeInTheDocument());
    productFetch.mockClear();

    fireEvent.click(screen.getByRole("button", { name: "切换" }));

    await waitFor(() => expect(invalidateSpy).toHaveBeenCalledWith({ queryKey: ["settings"] }));
    expect(onWorkspaceSwitched).toHaveBeenCalledTimes(1);
    expect(productFetch).toHaveBeenCalledWith(
      "/api/kbs/switch",
      expect.objectContaining({ method: "POST", body: JSON.stringify({ name: "CellWiki-wAB" }) }),
    );
    expect(productFetch).toHaveBeenCalledWith("/api/settings");
    expect(productFetch).toHaveBeenCalledWith("/api/workspace");
    expect(invalidateSpy).toHaveBeenCalledWith({ queryKey: ["workspace"] });
    expect(invalidateSpy).toHaveBeenCalledWith({ queryKey: ["agent-threads"] });
    expect(invalidateSpy).toHaveBeenCalledWith({ queryKey: ["settings"] });
    expect(useUiStore.getState().activeThreadId).toBeNull();
    expect(useUiStore.getState().composerPageRef).toBeNull();
    expect(useUiStore.getState().activeAttachmentIds).toEqual([]);
    expect(useUiStore.getState().selectedText).toBe("");
    expect(useUiStore.getState().selectedModel).toBeNull();
  });

  it("warns inline before discarding unsaved edits on Back", async () => {
    const onClose = vi.fn();
    renderSettings({ initialSection: "interface", onClose });
    await waitFor(() => expect(screen.getByTestId("settings-interface-section")).toBeInTheDocument());

    fireEvent.change(screen.getByLabelText("外观主题"), { target: { value: "dark" } });
    fireEvent.click(screen.getByRole("button", { name: /返回/ }));

    expect(onClose).not.toHaveBeenCalled();
    expect(screen.getByTestId("settings-unsaved-guard")).toBeInTheDocument();

    fireEvent.click(screen.getByRole("button", { name: "继续编辑" }));
    expect(screen.queryByTestId("settings-unsaved-guard")).not.toBeInTheDocument();

    fireEvent.click(screen.getByRole("button", { name: /返回/ }));
    fireEvent.click(screen.getByRole("button", { name: "放弃更改" }));
    expect(onClose).toHaveBeenCalledTimes(1);
  });
});
