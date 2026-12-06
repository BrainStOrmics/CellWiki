import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

import { afterEach, describe, expect, it, vi } from "vitest";

import { DaemonClient, DaemonRequestError } from "../src/api/client";

const tempDirs: string[] = [];

afterEach(() => {
  vi.unstubAllGlobals();
  for (const dir of tempDirs.splice(0)) {
    rmSync(dir, { recursive: true, force: true });
  }
});

function tempFile(name: string, contents: string): string {
  const dir = mkdtempSync(join(tmpdir(), "cellwiki-client-"));
  tempDirs.push(dir);
  const path = join(dir, name);
  writeFileSync(path, contents);
  return path;
}

describe("DaemonClient", () => {
  it("unwraps the pending-diff envelope", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(
        async () =>
          new Response(
            JSON.stringify({ pending_diffs: [{ diff_id: "diff_1" }] }),
            { status: 200, headers: { "content-type": "application/json" } },
          ),
      ),
    );
    const client = new DaemonClient("http://127.0.0.1:1", "token");
    await expect(client.listPendingDiffs()).resolves.toEqual([
      { diff_id: "diff_1" },
    ]);
  });

  it("extracts the patch from the pending-diff envelope", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(
        async () =>
          new Response(
            JSON.stringify({
              diff_id: "diff_1",
              patch: "diff --git a/x b/x\n+new\n",
            }),
            { status: 200 },
          ),
      ),
    );
    const client = new DaemonClient("http://127.0.0.1:1", "token");
    await expect(client.pendingDiffPatch("diff_1")).resolves.toBe(
      "diff --git a/x b/x\n+new\n",
    );
  });

  it("reads one pending diff and treats a missing one as absent", async () => {
    const fetchMock = vi.fn(async (input: unknown) => {
      if (String(input).includes("/api/pending-diffs/diff_1")) {
        return new Response(
          JSON.stringify({ diff_id: "diff_1", status: "accepted" }),
          { status: 200, headers: { "content-type": "application/json" } },
        );
      }
      return new Response(JSON.stringify({ detail: "not found" }), {
        status: 404,
        headers: { "content-type": "application/json" },
      });
    });
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");
    await expect(client.getPendingDiff("diff_1")).resolves.toMatchObject({
      diff_id: "diff_1",
      status: "accepted",
    });
    await expect(client.getPendingDiff("diff_missing")).resolves.toBeNull();
  });

  it("sends the session model selection when starting a run", async () => {
    const fetchMock = vi.fn(
      async () =>
        new Response(
          JSON.stringify({
            run_id: "run_1",
            thread_id: "thread_1",
            status: "running",
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        ),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");
    await client.startRun("thread_1", "hi", "req_1", {
      provider_id: "deepseek",
      model_id: "deepseek-flash",
    });
    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(JSON.parse(String(call[1].body))).toMatchObject({
      thread_id: "thread_1",
      message: "hi",
      request_id: "req_1",
      model: { provider_id: "deepseek", model_id: "deepseek-flash" },
    });
  });

  it("sends attachment ids when starting a run", async () => {
    const fetchMock = vi.fn(
      async () =>
        new Response(
          JSON.stringify({
            run_id: "run_1",
            thread_id: "thread_1",
            status: "running",
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        ),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");
    await client.startRun("thread_1", "hi", "req_1", null, [
      "att_1",
      "att_2",
    ]);
    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(JSON.parse(String(call[1].body))).toMatchObject({
      thread_id: "thread_1",
      message: "hi",
      request_id: "req_1",
      attachment_ids: ["att_1", "att_2"],
    });
  });

  it("omits the model field without a session override", async () => {
    const fetchMock = vi.fn(
      async () =>
        new Response(
          JSON.stringify({
            run_id: "run_1",
            thread_id: "thread_1",
            status: "running",
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        ),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");
    await client.startRun("thread_1", "hi", "req_1", null, []);
    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(JSON.parse(String(call[1].body))).not.toHaveProperty("model");
    expect(JSON.parse(String(call[1].body))).not.toHaveProperty(
      "attachment_ids",
    );
  });

  it("uploads one file as multipart form data", async () => {
    const filePath = tempFile("note.txt", "attachment body");
    const record = {
      attachment_id: "att_1",
      thread_id: "thread/1",
      original_name: "note.txt",
      est_tokens: 4,
    };
    const fetchMock = vi.fn(
      async () =>
        new Response(JSON.stringify([record]), {
          status: 201,
          headers: { "content-type": "application/json" },
        }),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(client.uploadAttachment("thread/1", filePath)).resolves.toEqual([
      record,
    ]);

    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(call[0]).toBe(
      "http://127.0.0.1:1/api/agent/threads/thread%2F1/attachments",
    );
    expect(call[1].method).toBe("POST");
    const headers = new Headers(call[1].headers);
    expect(headers.get("authorization")).toBe("Bearer token");
    expect(headers.has("content-type")).toBe(false);
    const form = call[1].body as FormData;
    expect(form).toBeInstanceOf(FormData);
    const file = form.get("files") as Blob & { name?: string };
    expect(file.name).toBe("note.txt");
    await expect(file.text()).resolves.toBe("attachment body");
  });

  it("lists and deletes thread attachments", async () => {
    const record = {
      attachment_id: "att/1",
      thread_id: "thread 1",
      original_name: "note.txt",
    };
    const fetchMock = vi.fn(
      async (_input: unknown, init?: RequestInit) =>
        init?.method === "GET"
          ? new Response(JSON.stringify([record]), {
              status: 200,
              headers: { "content-type": "application/json" },
            })
          : new Response(JSON.stringify({ deleted: true }), {
              status: 200,
              headers: { "content-type": "application/json" },
            }),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(client.listAttachments("thread 1")).resolves.toEqual([record]);
    await expect(
      client.deleteAttachment("thread 1", "att/1"),
    ).resolves.toEqual({ deleted: true });

    const calls = fetchMock.mock.calls as unknown as Array<
      [string, RequestInit]
    >;
    expect(calls[0]?.[0]).toBe(
      "http://127.0.0.1:1/api/agent/threads/thread%201/attachments",
    );
    expect(calls[0]?.[1].method).toBe("GET");
    expect(calls[1]?.[0]).toBe(
      "http://127.0.0.1:1/api/agent/threads/thread%201/attachments/att%2F1",
    );
    expect(calls[1]?.[1].method).toBe("DELETE");
  });

  it("deletes a conversation and parses the result", async () => {
    const result = { thread_id: "thread/1", deleted_runs: 3 };
    const fetchMock = vi.fn(
      async () =>
        new Response(JSON.stringify(result), {
          status: 200,
          headers: { "content-type": "application/json" },
        }),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(client.deleteThread("thread/1")).resolves.toEqual(result);

    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(call[0]).toBe(
      "http://127.0.0.1:1/api/agent/threads/thread%2F1",
    );
    expect(call[1].method).toBe("DELETE");
  });

  it("lists workspace tree entries", async () => {
    const entries = [
      {
        name: "wiki",
        path: "wiki",
        kind: "dir",
        type: "dir",
        size: null,
      },
      {
        name: "alpha.md",
        path: "wiki/alpha.md",
        kind: "file",
        type: "md",
        size: 42,
      },
    ];
    const fetchMock = vi.fn(
      async () =>
        new Response(JSON.stringify(entries), {
          status: 200,
          headers: { "content-type": "application/json" },
        }),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(client.workspaceTree()).resolves.toEqual(entries);

    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(call[0]).toBe("http://127.0.0.1:1/api/workspace/tree");
    expect(call[1].method).toBe("GET");
    expect(new Headers(call[1].headers).get("authorization")).toBe(
      "Bearer token",
    );
  });

  it("reads a workspace text file", async () => {
    const fetchMock = vi.fn(
      async () =>
        new Response("# Alpha\nFOXP3 marker\n", {
          status: 200,
          headers: { "content-type": "text/plain; charset=utf-8" },
        }),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(
      client.workspaceFile("wiki/cell_types/alpha.md"),
    ).resolves.toBe("# Alpha\nFOXP3 marker\n");

    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(call[0]).toBe(
      "http://127.0.0.1:1/api/workspace/file?path=wiki%2Fcell_types%2Falpha.md",
    );
    expect(new Headers(call[1].headers).get("authorization")).toBe(
      "Bearer token",
    );
  });

  it("rejects PDF and binary workspace files as terminal text", async () => {
    for (const contentType of [
      "application/pdf",
      "application/octet-stream",
    ]) {
      vi.stubGlobal(
        "fetch",
        vi.fn(
          async () =>
            new Response("binary", {
              status: 200,
              headers: { "content-type": contentType },
            }),
        ),
      );
      const client = new DaemonClient("http://127.0.0.1:1", "token");
      await expect(client.workspaceFile("raw/source.bin")).rejects.toMatchObject(
        {
          name: "DaemonRequestError",
          status: 422,
          message:
            "binary or PDF file cannot be opened as plain text in terminal",
        } satisfies Partial<DaemonRequestError>,
      );
    }
  });

  it("submits a workspace edit and parses its result", async () => {
    const fetchMock = vi.fn(
      async () =>
        new Response(
          JSON.stringify({
            run_id: "run_edit",
            status: "waiting_approval",
            pending_diff_id: "diff_edit",
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        ),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(
      client.workspaceEdit("wiki/alpha.md", "# Updated\n"),
    ).resolves.toEqual({
      run_id: "run_edit",
      status: "waiting_approval",
      pending_diff_id: "diff_edit",
    });

    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(call[0]).toBe("http://127.0.0.1:1/api/workspace/edit");
    expect(call[1].method).toBe("POST");
    expect(new Headers(call[1].headers).get("authorization")).toBe(
      "Bearer token",
    );
    expect(new Headers(call[1].headers).get("content-type")).toBe(
      "application/json",
    );
    expect(JSON.parse(String(call[1].body))).toEqual({
      path: "wiki/alpha.md",
      content: "# Updated\n",
    });
  });

  it("searches the workspace with an encoded query and limit", async () => {
    const hits = [
      {
        document_id: "alpha",
        type: "page",
        title: "Alpha Cell",
        snippet: "FOXP3 marker",
        score: 12,
        page_id: "alpha",
      },
    ];
    const fetchMock = vi.fn(
      async () =>
        new Response(JSON.stringify(hits), {
          status: 200,
          headers: { "content-type": "application/json" },
        }),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(client.searchWorkspace("FOXP3 marker", 25)).resolves.toEqual(
      hits,
    );

    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(call[0]).toBe(
      "http://127.0.0.1:1/api/search?q=FOXP3%20marker&limit=25",
    );
    expect(call[1].method).toBe("GET");
  });

  it("reads workspace settings", async () => {
    const settings = {
      openai_model: "gpt-5",
      agent_context_max_tokens: 512_000,
      agent_context_max_token_presets: [200_000, 512_000],
      log_level: "INFO",
    };
    const fetchMock = vi.fn(
      async () =>
        new Response(JSON.stringify(settings), {
          status: 200,
          headers: { "content-type": "application/json" },
        }),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(client.getSettings()).resolves.toEqual(settings);

    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(call[0]).toBe("http://127.0.0.1:1/api/settings");
    expect(call[1].method).toBe("GET");
  });

  it("posts a full settings update body as JSON", async () => {
    const body = {
      openai_base_url: "",
      openai_model: "gpt-5",
      openai_api_protocol: null,
      log_level: "DEBUG",
      app_language: "zh-CN",
      agent_context_max_tokens: 512_000,
      openai_api_key: null,
      clear_openai_api_key: false,
    };
    const fetchMock = vi.fn(
      async () =>
        new Response(
          JSON.stringify({
            ...body,
            agent_context_max_token_presets: [200_000, 512_000],
            restart_required: true,
          }),
          {
            status: 200,
            headers: { "content-type": "application/json" },
          },
        ),
    );
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(client.updateSettings(body)).resolves.toMatchObject({
      log_level: "DEBUG",
      restart_required: true,
    });

    const call = fetchMock.mock.calls[0] as unknown as [string, RequestInit];
    expect(call[0]).toBe("http://127.0.0.1:1/api/settings");
    expect(call[1].method).toBe("POST");
    expect(new Headers(call[1].headers).get("content-type")).toBe(
      "application/json",
    );
    expect(JSON.parse(String(call[1].body))).toEqual(body);
  });

  it("calls the memory endpoints with encoded identifiers", async () => {
    const overview = {
      entries: [
        {
          memory_id: "mem/1",
          kind: "fact",
          topic_family: "immunology",
          title: "Alpha",
          file_name: "memory/fact/mem_1.md",
          origin_thread_id: "thread_1",
          origin_run_id: "run_1",
          source_refs: ["wiki/a.md"],
          user_edited: false,
          auto_update: false,
          updated_at: "2026-11-21T10:00:00Z",
        },
      ],
      count: 1,
      views: [
        {
          file_name: "memory_summary.md",
          read_only: true,
          exists: true,
          updated_at: "2026-11-21T11:00:00Z",
        },
        {
          file_name: "MEMORY.md",
          read_only: true,
          exists: false,
          updated_at: null,
        },
      ],
      status: {
        enabled: true,
        auto_extract: true,
        min_idle_hours: 4,
        debounce_minutes: 10,
        daily_extractions: 24,
        pending_candidates: 1,
        jobs_pending: 0,
        jobs_leased: 0,
        jobs_failed: 0,
        next_job_at: null,
        last_job_status: "succeeded",
        last_job_error: null,
        last_job_updated_at: "2026-11-21T11:00:00Z",
        last_consolidated_at: "2026-11-21T11:00:00Z",
      },
    };
    const view = {
      file_name: "memory summary.md",
      read_only: true,
      exists: true,
      updated_at: "2026-11-21T11:00:00Z",
      content: "# Summary",
    };
    const detail = { ...overview.entries[0], body: "Entry body" };
    const fetchMock = vi.fn(async (input: unknown, init?: RequestInit) => {
      const url = String(input);
      let payload: unknown = overview;
      if (url.includes("/api/memory/views/")) {
        payload = view;
      } else if (url.includes("/api/memory/mem%2F1")) {
        payload = init?.method === "DELETE" ? { deleted: "mem/1" } : detail;
      }
      return new Response(JSON.stringify(payload), {
        status: 200,
        headers: { "content-type": "application/json" },
      });
    });
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(client.listMemory()).resolves.toEqual(overview);
    await expect(client.readMemoryView("memory summary.md")).resolves.toEqual(
      view,
    );
    await expect(client.readMemoryEntry("mem/1")).resolves.toEqual(detail);
    await expect(client.deleteMemory("mem/1")).resolves.toEqual({
      deleted: "mem/1",
    });

    const calls = fetchMock.mock.calls as unknown as Array<[string, RequestInit]>;
    expect(calls.map(([url, init]) => [init.method, url])).toEqual([
      ["GET", "http://127.0.0.1:1/api/memory"],
      [
        "GET",
        "http://127.0.0.1:1/api/memory/views/memory%20summary.md",
      ],
      ["GET", "http://127.0.0.1:1/api/memory/mem%2F1"],
      ["DELETE", "http://127.0.0.1:1/api/memory/mem%2F1"],
    ]);
    expect(new Headers(calls[0]![1].headers).get("authorization")).toBe(
      "Bearer token",
    );
  });

  it("calls background job, detach-job-wait, and test-converter endpoints", async () => {
    const job = {
      job_id: "job/1",
      kind: "pdf2md" as const,
      status: "running" as const,
      source_id: "paper_1",
      stage: "panels",
      progress: {
        stage: "panels",
        stage_index: 3,
        stage_total: 8,
        panels_done: 2,
        panels_total: 5,
        failed_panels: [],
        message: "working",
        percent: 40,
      },
    };
    const converterResult = {
      ok: true,
      enabled: true,
      python_path: "/usr/bin/python3",
      pipeline_path: "/opt/pipeline.py",
      retry_path: "/opt/retry_failures.py",
      retry_inferred: true,
      checks: {
        python: { ok: true, path: "/usr/bin/python3", error: null },
        pipeline: { ok: true, path: "/opt/pipeline.py", error: null },
        retry: {
          ok: true,
          path: "/opt/retry_failures.py",
          inferred: true,
          error: null,
        },
      },
      errors: [],
      warnings: [],
      message: "pdf2md converter paths are valid",
    };
    const detachedRun = {
      run_id: "run/1",
      thread_id: "thread_1",
      status: "running",
      waiting_job_id: null,
    };

    const fetchMock = vi.fn(async (input: unknown) => {
      const url = String(input);
      if (url.includes("/api/jobs?")) {
        return new Response(JSON.stringify({ jobs: [job], count: 1 }), {
          status: 200,
          headers: { "content-type": "application/json" },
        });
      }
      if (url.includes("/detach-job-wait")) {
        return new Response(JSON.stringify(detachedRun), {
          status: 202,
          headers: { "content-type": "application/json" },
        });
      }
      if (url.includes("/api/settings/test-converter")) {
        return new Response(JSON.stringify(converterResult), {
          status: 200,
          headers: { "content-type": "application/json" },
        });
      }
      return new Response(JSON.stringify(job), {
        status: 200,
        headers: { "content-type": "application/json" },
      });
    });
    vi.stubGlobal("fetch", fetchMock);
    const client = new DaemonClient("http://127.0.0.1:1", "token");

    await expect(
      client.listJobs({ status: "running", sourceId: "paper_1", limit: 10 }),
    ).resolves.toEqual([job]);
    await expect(client.getJob("job/1")).resolves.toEqual(job);
    await expect(client.startPdf2MdJob("paper_1", true)).resolves.toEqual(job);
    await expect(client.retryJob("job/1")).resolves.toEqual(job);
    await expect(client.publishPartialJob("job/1")).resolves.toEqual(job);
    await expect(client.cancelJob("job/1")).resolves.toEqual(job);
    await expect(client.detachJobWait("run/1")).resolves.toEqual(detachedRun);
    await expect(client.testPdf2MdConverter()).resolves.toEqual(converterResult);

    const calls = fetchMock.mock.calls as unknown as Array<[string, RequestInit]>;
    expect(calls.map(([url, init]) => [init.method, url])).toEqual([
      [
        "GET",
        "http://127.0.0.1:1/api/jobs?status=running&source_id=paper_1&limit=10",
      ],
      ["GET", "http://127.0.0.1:1/api/jobs/job%2F1"],
      ["POST", "http://127.0.0.1:1/api/jobs/pdf2md"],
      ["POST", "http://127.0.0.1:1/api/jobs/job%2F1/retry"],
      ["POST", "http://127.0.0.1:1/api/jobs/job%2F1/publish-partial"],
      ["POST", "http://127.0.0.1:1/api/jobs/job%2F1/cancel"],
      ["POST", "http://127.0.0.1:1/api/agent/runs/run%2F1/detach-job-wait"],
      ["POST", "http://127.0.0.1:1/api/settings/test-converter"],
    ]);
    expect(JSON.parse(String(calls[2]![1].body))).toEqual({
      source_id: "paper_1",
      resume: true,
    });
  });

});
