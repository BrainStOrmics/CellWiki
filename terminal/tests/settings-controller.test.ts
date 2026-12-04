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
    expect(output).toContain("api key: configured (sk-...abcd, env)");
    expect(output).toContain(
      "edit with /settings [--workspace] <key> <value> (or /settings --workspace reset <key>); editable: log_level, app_language, agent_context_max_tokens, auto_accept_pending_diffs, agent_memory_enabled, ui_theme, ui_editor",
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
});