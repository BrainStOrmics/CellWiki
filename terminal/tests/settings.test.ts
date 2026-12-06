import { describe, expect, it } from "vitest";

import type { AppSettings } from "../src/api/types";
import { EDITABLE_SETTING_KEYS } from "../src/controller";
import {
  buildSettingsUpdateBody,
  GLOBAL_ONLY_SETTING_KEYS,
} from "../src/settings/update-body";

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

  it("nests converters.pdf2md.* and research.* keys into structured patches", () => {
    const body = buildSettingsUpdateBody(current, {
      vlm_model: { provider_id: "openai", model_id: "gpt-4o" },
      enable_external_research: true,
      "converters.pdf2md.enabled": true,
      "converters.pdf2md.python_path": "/usr/bin/python3",
      "converters.pdf2md.filter_size_kb": 40,
      "research.unpaywall_email": "lab@example.org",
      "research.default_max_results": 20,
    });

    expect(body).toEqual({
      scope: "global",
      vlm_model: { provider_id: "openai", model_id: "gpt-4o" },
      enable_external_research: true,
      converters: {
        pdf2md: {
          enabled: true,
          python_path: "/usr/bin/python3",
          filter_size_kb: 40,
        },
      },
      research: {
        unpaywall_email: "lab@example.org",
        default_max_results: 20,
      },
    });
  });

  it("works even when no model is configured yet", () => {
    expect(buildSettingsUpdateBody(null, { app_language: "en" })).toEqual({
      scope: "global",
      app_language: "en",
    });
  });

  it("exposes the editable unified settings keys and marks global-only keys", () => {
    expect(EDITABLE_SETTING_KEYS).toEqual([
      "log_level",
      "app_language",
      "agent_context_max_tokens",
      "auto_accept_pending_diffs",
      "agent_memory_enabled",
      "ui_theme",
      "ui_editor",
      "enable_external_research",
      "vlm_model",
      "converters.pdf2md.enabled",
      "converters.pdf2md.python_path",
      "converters.pdf2md.pipeline_path",
      "converters.pdf2md.retry_path",
      "converters.pdf2md.filter_size_kb",
      "converters.pdf2md.offline",
      "converters.pdf2md.use_hf_mirror",
      "converters.pdf2md.timeout_seconds",
      "research.unpaywall_email",
      "research.semantic_scholar_api_key_env",
      "research.default_max_results",
    ]);
    expect(GLOBAL_ONLY_SETTING_KEYS.has("vlm_model")).toBe(true);
    expect(GLOBAL_ONLY_SETTING_KEYS.has("converters.pdf2md.enabled")).toBe(true);
    expect(GLOBAL_ONLY_SETTING_KEYS.has("research.unpaywall_email")).toBe(true);
    expect(GLOBAL_ONLY_SETTING_KEYS.has("enable_external_research")).toBe(false);
  });
});
