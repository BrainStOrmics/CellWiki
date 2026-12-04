import { describe, expect, it } from "vitest";

import type { AppSettings } from "../src/api/types";
import { EDITABLE_SETTING_KEYS } from "../src/controller";
import { buildSettingsUpdateBody } from "../src/settings/update-body";

const current: AppSettings = {
  agent_context_max_tokens: 512_000,
  agent_context_max_token_presets: [200_000, 400_000, 512_000, 1_000_000],
  log_level: "INFO",
  app_language: "zh-CN",
  agent_memory_enabled: true,
  auto_accept_pending_diffs: false,
};

describe("buildSettingsUpdateBody", () => {
  it("builds a scoped partial update without legacy openai_* or secret fields", () => {
    const body = buildSettingsUpdateBody(current, { log_level: "DEBUG" });

    expect(body).toEqual({
      scope: "global",
      log_level: "DEBUG",
    });
    expect(Object.hasOwn(body, "openai_api_key")).toBe(false);
    expect(Object.hasOwn(body, "openai_model")).toBe(false);
  });

  it("supports workspace scope and reset_keys", () => {
    const body = buildSettingsUpdateBody(
      current,
      { auto_accept_pending_diffs: true },
      { scope: "workspace", resetKeys: ["log_level"] },
    );

    expect(body).toEqual({
      scope: "workspace",
      auto_accept_pending_diffs: true,
      reset_keys: ["log_level"],
    });
  });

  it("works even when no model is configured yet", () => {
    expect(buildSettingsUpdateBody(null, { app_language: "en" })).toEqual({
      scope: "global",
      app_language: "en",
    });
  });

  it("exposes the editable unified settings keys", () => {
    expect(EDITABLE_SETTING_KEYS).toEqual([
      "log_level",
      "app_language",
      "agent_context_max_tokens",
      "auto_accept_pending_diffs",
      "agent_memory_enabled",
      "ui_theme",
      "ui_editor",
    ]);
  });
});
