import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { describe, expect, it } from "vitest";
import { DaemonRequestError } from "../src/api/client";
import {
  filterThreads,
  formatRunSummary,
  TuiController,
  visibleThreads,
} from "../src/controller";
import { buildEditorSpawn, runExternalEditor } from "../src/workspace/editor";
import { FakeClient } from "./fake-client";

describe("UAT TUI regression fixes", () => {
  it("wraps .cmd/.bat editors with cmd.exe /d /s /c on win32 and executes cleanly on Windows", async () => {
    const spec = buildEditorSpawn(
      { command: "C:\\Tools With Space\\code.cmd", args: ["--wait"] },
      "C:\\Temp\\note file.md",
      { ComSpec: "C:\\Windows\\System32\\cmd.exe" },
      "win32",
    );
    expect(spec.command).toBe("C:\\Windows\\System32\\cmd.exe");
    expect(spec.windowsVerbatimArguments).toBe(true);
    expect(spec.args.slice(0, 3)).toEqual(["/d", "/s", "/c"]);
    expect(spec.args[3]).toMatch(/^".*"$/);

    if (process.platform === "win32") {
      const dir = mkdtempSync(join(tmpdir(), "cellwiki-cmd-ed-"));
      try {
        const script = join(dir, "append note.cmd");
        const target = join(dir, "target file.md");
        writeFileSync(script, "@echo off\r\necho added>> \"%~1\"\r\nexit /b 0\r\n", "utf8");
        writeFileSync(target, "initial\n", "utf8");
        const code = await runExternalEditor(target, {
          ...process.env,
          EDITOR: `"${script}"`,
        });
        expect(code).toBe(0);
        expect(readFileSync(target, "utf8")).toContain("added");
      } finally {
        rmSync(dir, { recursive: true, force: true });
      }
    }
  });

  it("surfaces launch errors from runExternalEditor instead of silently returning 1", async () => {
    await expect(
      runExternalEditor("note.md", {
        ...process.env,
        EDITOR: "definitely_nonexistent_cellwiki_editor_binary_xyz",
      }),
    ).rejects.toThrow(/failed to launch editor/i);
  });

  it("shows active user provider catalog metadata in /settings", async () => {
    const client = new FakeClient([], {
      settings: {
        openai_model: "qwen3.6-plus",
        openai_base_url: "",
        openai_api_protocol: "chat_completions",
        openai_api_key_configured: false,
        openai_api_key_hint: "",
      },
    });
    client.listModelProviders = async () => ({
      default_selection: { provider_id: "dashscope", model_id: "deepseek-v4" },
      providers: [
        {
          id: "dashscope",
          name: "Aliyun",
          base_url: "https://dashscope.aliyuncs.com/compatible-mode/v1",
          protocol: "responses",
          enabled: true,
          api_key_configured: true,
          api_key_hint: "••••9876",
          source: "user",
          models: [{ id: "deepseek-v4", enabled: true }],
        },
      ],
    });
    const ctrl = new TuiController("/tmp/ws", { clientFactory: async () => client });
    await ctrl.connect();
    await ctrl.submit("/settings");
    const texts = ctrl.state.transcript.map((l) => l.text);
    expect(texts).toContain("model: dashscope/deepseek-v4");
    expect(texts).toContain("base url: https://dashscope.aliyuncs.com/compatible-mode/v1");
    expect(texts).toContain("protocol: responses");
    expect(texts).toContain("api key: configured (••••9876, provider catalog)");
  });

  it("prints accurate disabling copy for /settings auto_accept_pending_diffs false", async () => {
    const client = new FakeClient([]);
    const ctrl = new TuiController("/tmp/ws", { clientFactory: async () => client });
    await ctrl.connect();
    await ctrl.submit("/settings auto_accept_pending_diffs false");
    const last = ctrl.state.transcript.at(-1)?.text ?? "";
    expect(last).toContain("disabling global auto-accept");
    expect(last).not.toContain("enabling");
  });

  it("refreshes /memory status from server and formats empty last_job_error as none", async () => {
    let calls = 0;
    const client = new FakeClient([]);
    client.listMemory = async () => {
      calls += 1;
      return {
        entries: [],
        count: 0,
        views: [],
        status: {
          enabled: true,
          auto_extract: true,
          min_idle_hours: 1,
          debounce_minutes: 10,
          daily_extractions: 0,
          pending_candidates: calls === 1 ? 1 : 0,
          jobs_pending: 0,
          jobs_leased: 0,
          jobs_failed: 0,
          next_job_at: null,
          last_job_status: calls === 1 ? "leased" : "succeeded",
          last_job_error: "",
          last_job_updated_at: null,
          last_consolidated_at: null,
        },
      };
    };
    const ctrl = new TuiController("/tmp/ws", { clientFactory: async () => client });
    await ctrl.connect();
    await ctrl.submit("/memory list");
    await ctrl.submit("/memory status");
    expect(calls).toBe(2);
    const texts = ctrl.state.transcript.map((l) => l.text);
    expect(texts).toContain("last_job_status: succeeded");
    expect(texts).toContain("last_job_error: none");
  });

  it("prints friendly not-found for 422 path does not exist in /open", async () => {
    const client = new FakeClient([]);
    client.workspaceFile = async () => {
      throw new DaemonRequestError("daemon request failed (422): path does not exist", 422);
    };
    const ctrl = new TuiController("/tmp/ws", { clientFactory: async () => client });
    await ctrl.connect();
    await ctrl.submit("/open wiki/missing.md");
    expect(ctrl.state.transcript.at(-1)?.text).toBe("knowledge base file not found: wiki/missing.md");
  });

  it("hides internal thread_workspace_edits from visibleThreads and filterThreads", () => {
    const raw = [
      { thread_id: "thread_workspace_edits", title: "workspace edit: index.md" },
      { thread_id: "t_user", title: "Real chat" },
    ];
    expect(visibleThreads(raw).map((t) => t.thread_id)).toEqual(["t_user"]);
    expect(filterThreads(raw, "").map((t) => t.thread_id)).toEqual(["t_user"]);
  });

  it("formats cancelled /cancel response accurately and updates local runStatus", async () => {
    const client = new FakeClient([]);
    client.cancelRun = async (runId) => ({
      run_id: runId,
      thread_id: "t1",
      status: "cancelled",
      error_message: "Unfinished run cancelled by the user. Note: 1 uncommitted workspace file(s) remain on disk: a.md.",
    });
    const ctrl = new TuiController("/tmp/ws", { clientFactory: async () => client });
    await ctrl.connect();
    ctrl.state = { ...ctrl.state, lastRunId: "run_u1", runStatus: "unfinished" };
    await ctrl.submit("/cancel run_u1");
    const texts = ctrl.state.transcript.map((l) => l.text);
    expect(texts).toContain("cancelled run_u1");
    expect(texts.some((t) => t.includes("a.md"))).toBe(true);
    expect(ctrl.state.runStatus).toBe("cancelled");
  });

  it("omits 0s duration and formats minute durations cleanly in formatRunSummary", () => {
    expect(formatRunSummary({ run_id: "r0", thread_id: "t0", status: "cancelled", usage: { elapsed_seconds: 0 } })).not.toContain(" in ");
    expect(formatRunSummary({ run_id: "r1", thread_id: "t1", status: "succeeded", usage: { elapsed_seconds: 125 } })).toContain("done in 2m 5s");
    expect(formatRunSummary({ run_id: "r2", thread_id: "t2", status: "succeeded", usage: { elapsed_seconds: 120 } })).toContain("done in 2m ·");
  });
});
