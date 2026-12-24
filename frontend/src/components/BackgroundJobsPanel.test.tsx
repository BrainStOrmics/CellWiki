import { act, cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { LanguageProvider } from "../i18n";
import { BackgroundJobsPanel } from "./BackgroundJobsPanel";
import { JobWaitCard } from "../features/agent/JobWaitCard";
import type { BackgroundJob } from "../types";

const { productFetch, sseListeners } = vi.hoisted(() => ({
  productFetch: vi.fn(),
  sseListeners: new Map<string, Set<(event: MessageEvent<string>) => void>>(),
}));

vi.mock("../runtime", () => ({
  apiUrl: (path: string) => `http://127.0.0.1:8000${path}`,
  productFetch,
}));

class MockEventSource {
  url: string;
  onerror: (() => void) | null = null;
  constructor(url: string) {
    this.url = url;
  }
  addEventListener(type: string, listener: (event: MessageEvent<string>) => void) {
    const bucket = sseListeners.get(type) ?? new Set();
    bucket.add(listener);
    sseListeners.set(type, bucket);
  }
  close() {
    // noop
  }
}

function makeJob(overrides: Partial<BackgroundJob> = {}): BackgroundJob {
  return {
    job_id: "job_100",
    kind: "pdf2md",
    status: "running",
    source_id: "pmid_99999",
    thread_id: "thread_1",
    run_id: "run_1",
    stage: "descriptions",
    progress: {
      stage: "descriptions",
      stage_index: 4,
      stage_total: 8,
      panels_done: 3,
      panels_total: 8,
      failed_panels: [],
      message: "Describing figure panels",
      percent: 50,
    },
    manifest_path: null,
    result: {},
    error_message: null,
    resume: false,
    params: {},
    created_at: "2026-12-06T12:00:00Z",
    updated_at: "2026-12-06T12:01:00Z",
    started_at: "2026-12-06T12:00:05Z",
    finished_at: null,
    ...overrides,
  };
}

describe("BackgroundJobsPanel", () => {
  beforeEach(() => {
    sseListeners.clear();
    productFetch.mockReset();
    vi.stubGlobal("EventSource", MockEventSource);
  });

  afterEach(() => {
    cleanup();
    vi.unstubAllGlobals();
  });

  it("loads jobs, receives SSE updates, and triggers retry/publish-partial/cancel/start actions", async () => {
    const partialJob = makeJob({
      job_id: "job_partial",
      status: "partial_failed",
      source_id: "pmid_partial",
      stage: "descriptions",
      progress: {
        stage: "descriptions",
        stage_index: 4,
        stage_total: 8,
        panels_done: 5,
        panels_total: 6,
        failed_panels: ["fig2_b"],
        message: "1 panel failed",
        percent: 82,
      },
      error_message: "VLM timeout on fig2_b",
    });
    const queuedJob = makeJob({
      job_id: "job_queued",
      status: "queued",
      source_id: "pmid_queued",
      stage: "queued",
      progress: {
        stage: "queued",
        stage_index: 0,
        stage_total: 8,
        panels_done: 0,
        panels_total: 0,
        failed_panels: [],
        message: "",
        percent: 0,
      },
    });

    productFetch.mockImplementation((path: string, init?: { method?: string; body?: string }) => {
      if (path === "/api/settings") {
        return Promise.resolve({ ok: true, json: async () => ({ app_language: "zh-CN" }) });
      }
      if (path.startsWith("/api/jobs?")) {
        return Promise.resolve({
          ok: true,
          json: async () => ({ jobs: [partialJob, queuedJob], count: 2 }),
        });
      }
      if (path === "/api/jobs/job_partial/publish-partial" && init?.method === "POST") {
        return Promise.resolve({
          ok: true,
          json: async () => ({ ...partialJob, status: "succeeded", progress: { ...partialJob.progress, percent: 100 } }),
        });
      }
      if (path === "/api/jobs/job_partial/retry" && init?.method === "POST") {
        return Promise.resolve({
          ok: true,
          json: async () => ({ ...partialJob, status: "queued", stage: "queued" }),
        });
      }
      if (path === "/api/jobs/job_queued/cancel" && init?.method === "POST") {
        return Promise.resolve({
          ok: true,
          json: async () => ({ ...queuedJob, status: "cancelled" }),
        });
      }
      if (path === "/api/jobs/pdf2md" && init?.method === "POST") {
        return Promise.resolve({
          ok: true,
          json: async () => makeJob({ job_id: "job_new", status: "queued", source_id: "pmid_new", stage: "queued" }),
        });
      }
      return Promise.resolve({ ok: true, json: async () => ({}) });
    });

    render(
      <LanguageProvider>
        <BackgroundJobsPanel />
      </LanguageProvider>,
    );

    await waitFor(() => expect(screen.getByTestId("job-card-job_partial")).toBeInTheDocument());
    expect(screen.getByTestId("job-panels-job_partial")).toHaveTextContent("5 / 6");
    expect(screen.getByTestId("job-failed-panels-job_partial")).toHaveTextContent("fig2_b");
    expect(screen.getByTestId("job-error-job_partial")).toHaveTextContent("VLM timeout on fig2_b");
    expect(screen.getByTestId("job-card-job_queued")).toHaveTextContent("串行队列排队中");

    // Cancel queued job
    fireEvent.click(screen.getByTestId("job-cancel-job_queued"));
    await waitFor(() => expect(productFetch).toHaveBeenCalledWith(
      "/api/jobs/job_queued/cancel",
      expect.objectContaining({ method: "POST" }),
    ));

    // Retry partial_failed job
    fireEvent.click(screen.getByTestId("job-retry-job_partial"));
    await waitFor(() => expect(productFetch).toHaveBeenCalledWith(
      "/api/jobs/job_partial/retry",
      expect.objectContaining({ method: "POST" }),
    ));

    // Emit SSE update putting job_partial back to partial_failed so we can test publish-partial
    act(() => {
      const listeners = sseListeners.get("background_job_updated");
      listeners?.forEach((listener) => listener({
        data: JSON.stringify({
          type: "background_job_updated",
          job_id: "job_partial",
          kind: "pdf2md",
          status: "partial_failed",
          source_id: "pmid_partial",
          stage: "descriptions",
          progress: { ...partialJob.progress, panels_done: 6, panels_total: 7 },
          job: { ...partialJob, progress: { ...partialJob.progress, panels_done: 6, panels_total: 7 } },
        }),
      } as MessageEvent<string>));
    });
    await waitFor(() => expect(screen.getByTestId("job-panels-job_partial")).toHaveTextContent("6 / 7"));

    fireEvent.click(screen.getByTestId("job-publish-partial-job_partial"));
    await waitFor(() => expect(productFetch).toHaveBeenCalledWith(
      "/api/jobs/job_partial/publish-partial",
      expect.objectContaining({ method: "POST" }),
    ));

    // Start new pdf2md job via form
    fireEvent.change(screen.getByTestId("pdf2md-source-id-input"), { target: { value: "pmid_new" } });
    fireEvent.click(screen.getByTestId("pdf2md-resume-checkbox"));
    fireEvent.click(screen.getByTestId("pdf2md-submit-btn"));

    await waitFor(() => expect(productFetch).toHaveBeenCalledWith(
      "/api/jobs/pdf2md",
      expect.objectContaining({
        method: "POST",
        body: JSON.stringify({ source_id: "pmid_new", resume: true }),
      }),
    ));
    await waitFor(() => expect(screen.getByTestId("job-card-job_new")).toBeInTheDocument());
  });

  it("renders pdf2md_setup jobs without pdf2md stage pipeline or publish-partial", async () => {
    const setupJob = makeJob({
      job_id: "job_setup",
      kind: "pdf2md_setup",
      status: "running",
      source_id: null,
      stage: "install_deps",
      progress: {
        stage: "install_deps",
        stage_index: 3,
        stage_total: 5,
        panels_done: 0,
        panels_total: 0,
        failed_panels: [],
        message: "Installing pdf2md dependencies (CPU)",
        percent: 45,
      },
    });
    productFetch.mockImplementation((path: string) => {
      if (path === "/api/settings") {
        return Promise.resolve({ ok: true, json: async () => ({ app_language: "zh-CN" }) });
      }
      if (path.startsWith("/api/jobs")) {
        return Promise.resolve({ ok: true, json: async () => ({ jobs: [setupJob], count: 1 }) });
      }
      return Promise.resolve({ ok: true, json: async () => ({}) });
    });

    render(
      <LanguageProvider>
        <BackgroundJobsPanel />
      </LanguageProvider>,
    );

    await waitFor(() => expect(screen.getByTestId("job-card-job_setup")).toBeInTheDocument());
    expect(screen.getByTestId("job-card-job_setup")).toHaveTextContent("PDF2MD 环境安装");
    expect(screen.queryByTestId("job-publish-partial-job_setup")).not.toBeInTheDocument();
  });
});

describe("JobWaitCard (WAITING_JOB detach flow)", () => {
  afterEach(cleanup);

  it("renders live stage and panel progress and detaches to background via POST /detach-job-wait", async () => {
    productFetch.mockReset();
    productFetch.mockImplementation((path: string, init?: { method?: string }) => {
      if (path === "/api/settings") {
        return Promise.resolve({ ok: true, json: async () => ({ app_language: "zh-CN" }) });
      }
      if (path === "/api/agent/runs/run_wait_1/detach-job-wait" && init?.method === "POST") {
        return Promise.resolve({
          ok: true,
          json: async () => ({ run_id: "run_wait_1", status: "running", waiting_job_id: null }),
        });
      }
      return Promise.resolve({ ok: true, json: async () => ({}) });
    });

    const onDetached = vi.fn();
    const onStop = vi.fn();
    render(
      <LanguageProvider>
        <JobWaitCard
          runId="run_wait_1"
          waitingJob={{
            job_id: "job_wait_1",
            source_id: "pmid_777",
            stage: "panels",
            progress: {
              stage: "panels",
              stage_index: 3,
              stage_total: 8,
              panels_done: 2,
              panels_total: 5,
              failed_panels: [],
              message: "Cropping panels",
              percent: 38,
            },
          }}
          onDetached={onDetached}
          onStop={onStop}
        />
      </LanguageProvider>,
    );

    expect(screen.getByTestId("job-wait-card")).toBeInTheDocument();
    expect(screen.getByTestId("job-wait-panels")).toHaveTextContent("2 / 5");

    fireEvent.click(screen.getByTestId("detach-job-wait-btn"));
    await waitFor(() => expect(productFetch).toHaveBeenCalledWith(
      "/api/agent/runs/run_wait_1/detach-job-wait",
      expect.objectContaining({ method: "POST" }),
    ));
    await waitFor(() => expect(onDetached).toHaveBeenCalledWith("run_wait_1"));

    fireEvent.click(screen.getByTestId("stop-waiting-job-btn"));
    expect(onStop).toHaveBeenCalledTimes(1);
  });

  it("closes BackgroundJobsPanel when Escape is pressed", () => {
    const onClose = vi.fn();
    render(
      <LanguageProvider initialLanguage="zh-CN">
        <BackgroundJobsPanel jobs={[]} loading={false} error={null} onClose={onClose} />
      </LanguageProvider>,
    );
    fireEvent.keyDown(window, { key: "Escape" });
    expect(onClose).toHaveBeenCalledTimes(1);
  });
});
