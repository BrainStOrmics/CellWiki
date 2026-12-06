import { mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

import { describe, expect, it } from "vitest";

import { DaemonRequestError } from "../src/api/client";
import { TuiController, type ControllerOptions } from "../src/controller";
import { FakeClient } from "./fake-client";

const noSleep = async (): Promise<void> => undefined;

function controllerFor(
  client: FakeClient,
  options: ControllerOptions = {},
): TuiController {
  const workspace = mkdtempSync(join(tmpdir(), "cellwiki-settings-"));
  return new TuiController(workspace, {
    clientFactory: async () => client,
    sleep: noSleep,
    ...options,
  });
}

function transcript(controller: TuiController): string {
  return controller.state.transcript.map((line) => line.text).join("\n");
}

async function connected(
  client: FakeClient,
  options: ControllerOptions = {},
): Promise<TuiController> {
  const controller = controllerFor(client, options);
  await controller.connect();
  return controller;
}

describe("/settings", () => {
  it("shows the current settings with a masked key", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/settings");

    const output = transcript(controller);
    expect(output).toContain("model: gpt-5");
    expect(output).toContain("protocol: chat_completions");
    expect(output).toContain("context window: 512000");
    expect(output).toContain("log level: INFO");
    expect(output).toContain("app language: zh-CN");
    expect(output).toContain("memory: disabled");
    expect(output).toContain("auto-accept pending diffs: disabled");
    expect(output).toContain("external research: disabled");
    expect(output).toContain("vlm model: none");
    expect(output).toContain("pdf2md converter: disabled");
    expect(output).toContain("research: unpaywall_email=(unset)");
    expect(output).toContain("api key: configured (sk-...abcd, env)");
    expect(output).toContain(
      "edit with /settings [--workspace] <key> <value>, /settings --workspace reset <key>, or /settings test-converter; editable: log_level, app_language, agent_context_max_tokens, auto_accept_pending_diffs, agent_memory_enabled, ui_theme, ui_editor, enable_external_research, vlm_model, converters.pdf2md.enabled",
    );
    expect(output).not.toContain("sk-real");
    expect(controller.state.settings).toMatchObject({ openai_model: "gpt-5" });
  });

  it("reports an unconfigured key without inventing a hint", async () => {
    const client = new FakeClient([], {
      settings: {
        openai_api_key_configured: false,
        openai_api_key_hint: "",
      },
    });
    const controller = await connected(client);

    await controller.submit("/settings");

    expect(transcript(controller)).toContain("api key: not configured");
  });

  it("refuses to open while a run is active", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);
    controller.state = { ...controller.state, runId: "run_active" };

    await controller.submit("/settings");

    expect(transcript(controller)).toContain(
      "a run is active; finish or interrupt it first",
    );
    expect(client.settingsGetCalls).toBe(0);
  });

  it("updates log_level with a scoped partial body", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/settings log_level DEBUG");

    expect(client.settingsUpdates).toHaveLength(1);
    expect(client.settingsUpdates[0]).toEqual({
      scope: "global",
      log_level: "DEBUG",
    });
    expect(transcript(controller)).toContain("updated log_level = DEBUG");
    expect(controller.state.settings).toMatchObject({ log_level: "DEBUG" });
  });

  it("supports workspace overrides, resets, and blocks global-only keys in workspace scope", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/settings --workspace app_language en");
    expect(client.settingsUpdates).toHaveLength(0);
    expect(transcript(controller)).toContain("global-only");

    await controller.submit("/settings --workspace agent_memory_enabled true");
    expect(client.settingsUpdates[0]).toEqual({
      scope: "workspace",
      agent_memory_enabled: true,
    });

    await controller.submit("/settings --workspace reset agent_memory_enabled");
    expect(client.settingsUpdates[1]).toEqual({
      scope: "workspace",
      reset_keys: ["agent_memory_enabled"],
    });
  });

  it("warns when a change requires a restart", async () => {
    const client = new FakeClient([], { updateSettingsRestartRequired: true });
    const controller = await connected(client);

    await controller.submit("/settings log_level DEBUG");

    expect(transcript(controller)).toContain(
      "restart required for some changes to take effect",
    );
  });

  it("requires /settings confirm before enabling auto-accept", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/settings auto_accept_pending_diffs true");

    expect(client.settingsUpdates).toHaveLength(0);
    expect(controller.state.pendingSettingsChange).toEqual({
      key: "auto_accept_pending_diffs",
      value: true,
      scope: "global",
    });
    expect(transcript(controller)).toContain(
      "enabling global auto-accept lets the system accept published diffs for succeeded/unfinished runs",
    );

    await controller.submit("/settings confirm");

    expect(client.settingsUpdates).toHaveLength(1);
    expect(client.settingsUpdates[0]).toEqual({
      scope: "global",
      auto_accept_pending_diffs: true,
    });
    expect(controller.state.pendingSettingsChange).toBeNull();
    expect(transcript(controller)).toContain(
      "updated auto_accept_pending_diffs = true",
    );
  });

  it("clears a pending auto-accept change on cancel", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/settings auto_accept_pending_diffs true");
    await controller.submit("/settings cancel");

    expect(controller.state.pendingSettingsChange).toBeNull();
    expect(client.settingsUpdates).toHaveLength(0);
    expect(transcript(controller)).toContain("settings change cancelled");

    await controller.submit("/settings confirm");
    expect(transcript(controller)).toContain("no pending settings change");
  });

  it("keeps the pending change when confirm fails", async () => {
    const client = new FakeClient([], {
      updateSettingsError: new Error("daemon unavailable"),
    });
    const controller = await connected(client);

    await controller.submit("/settings auto_accept_pending_diffs true");
    await controller.submit("/settings confirm");

    expect(controller.state.pendingSettingsChange).toEqual({
      key: "auto_accept_pending_diffs",
      value: true,
      scope: "global",
    });
    expect(transcript(controller)).toContain("daemon unavailable");
  });

  it("rejects read-only keys and invalid values without calling the API", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/settings openai_model gpt-6");
    await controller.submit("/settings log_level");
    await controller.submit("/settings agent_context_max_tokens 123");
    await controller.submit("/settings auto_accept_pending_diffs yes");

    const output = transcript(controller);
    expect(output).toContain("unknown or read-only setting: openai_model");
    expect(output).toContain(
      "invalid log_level: value must be a non-empty string",
    );
    expect(output).toContain(
      "context window must be one of: 200K, 400K, 512K, 1M; run /settings agent_context_max_tokens to choose",
    );
    expect(output).toContain(
      "invalid auto_accept_pending_diffs: expected true or false",
    );
    expect(client.settingsUpdates).toHaveLength(0);
  });

  it("reports a 409 when a run blocks the update", async () => {
    const client = new FakeClient([], {
      updateSettingsError: new DaemonRequestError(
        "daemon request failed (409): run active",
        409,
      ),
    });
    const controller = await connected(client);

    await controller.submit("/settings log_level DEBUG");

    expect(transcript(controller)).toContain(
      "cannot update settings while a run is active",
    );
  });

  it("surfaces a 422 validation message", async () => {
    const client = new FakeClient([], {
      updateSettingsError: new DaemonRequestError(
        "daemon request failed (422): model name is required",
        422,
      ),
    });
    const controller = await connected(client);

    await controller.submit("/settings log_level DEBUG");

    const output = transcript(controller);
    expect(output).toContain("settings validation failed:");
    expect(output).toContain("model name is required");
  });

  it("updates vlm_model, converters.pdf2md.*, research.*, and enable_external_research", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/settings vlm_model openai/gpt-4o");
    await controller.submit("/settings vlm_model none");
    await controller.submit("/settings converters.pdf2md.enabled true");
    await controller.submit('/settings converters.pdf2md.python_path "/opt/venv/bin/python"');
    await controller.submit("/settings converters.pdf2md.pipeline_path /opt/pdf2md/pipeline.py");
    await controller.submit("/settings converters.pdf2md.retry_path /opt/pdf2md/retry_failures.py");
    await controller.submit("/settings converters.pdf2md.filter_size_kb 45");
    await controller.submit("/settings converters.pdf2md.offline true");
    await controller.submit("/settings converters.pdf2md.timeout_seconds 2400");
    await controller.submit("/settings research.unpaywall_email researcher@lab.org");
    await controller.submit("/settings research.semantic_scholar_api_key_env S2_API_KEY");
    await controller.submit("/settings research.default_max_results 25");
    await controller.submit("/settings --workspace enable_external_research true");

    expect(client.settingsUpdates).toEqual([
      {
        scope: "global",
        vlm_model: { provider_id: "openai", model_id: "gpt-4o" },
      },
      { scope: "global", vlm_model: null },
      { scope: "global", converters: { pdf2md: { enabled: true } } },
      {
        scope: "global",
        converters: { pdf2md: { python_path: "/opt/venv/bin/python" } },
      },
      {
        scope: "global",
        converters: { pdf2md: { pipeline_path: "/opt/pdf2md/pipeline.py" } },
      },
      {
        scope: "global",
        converters: {
          pdf2md: { retry_path: "/opt/pdf2md/retry_failures.py" },
        },
      },
      { scope: "global", converters: { pdf2md: { filter_size_kb: 45 } } },
      { scope: "global", converters: { pdf2md: { offline: true } } },
      { scope: "global", converters: { pdf2md: { timeout_seconds: 2400 } } },
      { scope: "global", research: { unpaywall_email: "researcher@lab.org" } },
      { scope: "global", research: { semantic_scholar_api_key_env: "S2_API_KEY" } },
      { scope: "global", research: { default_max_results: 25 } },
      { scope: "workspace", enable_external_research: true },
    ]);
    const output = transcript(controller);
    expect(output).toContain("updated vlm_model = openai/gpt-4o");
    expect(output).toContain("updated vlm_model = none");
    expect(output).toContain(
      "updated enable_external_research = true (workspace)",
    );
  });

  it("rejects global-only pdf2md, vlm_model, and research keys with --workspace", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/settings --workspace vlm_model openai/gpt-4o");
    await controller.submit("/settings --workspace converters.pdf2md.enabled true");
    await controller.submit("/settings --workspace research.unpaywall_email a@b.com");
    await controller.submit("/settings --workspace reset vlm_model");

    expect(client.settingsUpdates).toHaveLength(0);
    const output = transcript(controller);
    expect(output).toContain("vlm_model is global-only");
    expect(output).toContain("converters.pdf2md.enabled is global-only");
    expect(output).toContain("research.unpaywall_email is global-only");
  });

  it("validates new setting values before calling the API", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/settings vlm_model invalid-no-slash");
    await controller.submit("/settings converters.pdf2md.filter_size_kb -5");
    await controller.submit("/settings converters.pdf2md.timeout_seconds 3");
    await controller.submit("/settings research.unpaywall_email not-an-email");
    await controller.submit("/settings research.semantic_scholar_api_key_env 123BAD");
    await controller.submit("/settings research.default_max_results 500");

    expect(client.settingsUpdates).toHaveLength(0);
    const output = transcript(controller);
    expect(output).toContain("invalid vlm_model: expected provider/model or none");
    expect(output).toContain("invalid converters.pdf2md.filter_size_kb");
    expect(output).toContain("invalid converters.pdf2md.timeout_seconds");
    expect(output).toContain("invalid research.unpaywall_email");
    expect(output).toContain("invalid research.semantic_scholar_api_key_env");
    expect(output).toContain("invalid research.default_max_results");
  });

  it("runs /settings test-converter and formats pass and fail checks clearly", async () => {
    const passingClient = new FakeClient([]);
    const passingController = await connected(passingClient);

    await passingController.submit("/settings test-converter");

    expect(passingClient.converterTestCalls).toBe(1);
    const passOutput = transcript(passingController);
    expect(passOutput).toContain("pdf2md converter test: PASS (enabled)");
    expect(passOutput).toContain("[PASS] python: /usr/bin/python3");
    expect(passOutput).toContain("[PASS] pipeline: /opt/pdf2md/pipeline.py");
    expect(passOutput).toContain(
      "[PASS] retry (inferred): /opt/pdf2md/retry_failures.py",
    );

    const failingClient = new FakeClient([], {
      converterTestResult: {
        ok: false,
        enabled: false,
        python_path: "/missing/python",
        pipeline_path: "/opt/pdf2md/pipeline.py",
        retry_path: "/opt/pdf2md/retry_failures.py",
        retry_inferred: true,
        checks: {
          python: {
            ok: false,
            path: "/missing/python",
            error: "python executable not found: /missing/python",
          },
          pipeline: {
            ok: true,
            path: "/opt/pdf2md/pipeline.py",
            error: null,
          },
          retry: {
            ok: false,
            path: "/opt/pdf2md/retry_failures.py",
            inferred: true,
            error: "inferred retry script not found",
          },
        },
        errors: ["python executable not found: /missing/python"],
        warnings: ["sibling retry_failures.py not found"],
        message: "python executable not found: /missing/python",
      },
    });
    const failingController = await connected(failingClient);

    await failingController.submit("/settings test-converter");

    const failOutput = transcript(failingController);
    expect(failOutput).toContain("pdf2md converter test: FAIL (disabled)");
    expect(failOutput).toContain("[FAIL] python: /missing/python");
    expect(failOutput).toContain("[PASS] pipeline: /opt/pdf2md/pipeline.py");
    expect(failOutput).toContain("warning: sibling retry_failures.py not found");
  });
});