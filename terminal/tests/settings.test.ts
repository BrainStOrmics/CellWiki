import { describe, expect, it } from "vitest";

import type { AppSettings } from "../src/api/types";
import { EDITABLE_SETTING_KEYS } from "../src/controller";
import { buildSettingsUpdateBody } from "../src/settings/update-body";

const current: AppSettings = {
  openai_base_url: "https://api.example.test/v1",
  openai_model: "gpt-5",
  openai_api_protocol: "responses",
  openai_max_input_tokens: 128_000,
  agent_context_max_tokens: 512_000,
  agent_context_max_token_presets: [200_000, 400_000, 512_000, 1_000_000],
  openai_api_key_configured: true,
  openai_api_key_hint: "sk-...wxyz",
  secret_storage: "env",
  log_level: "INFO",
  app_language: "zh-CN",
  agent_memory_enabled: true,
  agent_memory_generate: false,
  agent_memory_use: true,
  agent_memory_auto_extract: true,
  agent_memory_debounce_minutes: 15,
  agent_memory_min_idle_hours: 6,
  agent_memory_max_age_days: 45,
  agent_memory_max_threads_per_scan: 7,
  agent_memory_extract_concurrency: 3,
  agent_memory_daily_extractions: 30,
  auto_accept_pending_diffs: false,
};

describe("buildSettingsUpdateBody", () => {
  it("keeps unmodified fields, applies changes, and never sends a key", () => {
    const body = buildSettingsUpdateBody(current, { log_level: "DEBUG" });

    expect(body).toMatchObject({
      openai_base_url: "https://api.example.test/v1",
      openai_model: "gpt-5",
      openai_api_protocol: "responses",
      log_level: "DEBUG",
      app_language: "zh-CN",
      agent_context_max_tokens: 512_000,
      agent_memory_enabled: true,
      agent_memory_generate: false,
      agent_memory_use: true,
      agent_memory_auto_extract: true,
      agent_memory_debounce_minutes: 15,
      agent_memory_min_idle_hours: 6,
      agent_memory_max_age_days: 45,
      agent_memory_max_threads_per_scan: 7,
      agent_memory_extract_concurrency: 3,
      agent_memory_daily_extractions: 30,
      auto_accept_pending_diffs: false,
    });
    expect(body.openai_api_key).toBeNull();
    expect(body.clear_openai_api_key).toBe(false);
    expect(JSON.stringify(body)).not.toContain("sk-...wxyz");
    expect(Object.hasOwn(body, "openai_max_input_tokens")).toBe(false);
  });

  it("applies backend defaults for missing fields", () => {
    const body = buildSettingsUpdateBody(
      {
        openai_model: "gpt-5",
        agent_context_max_token_presets: [200_000, 512_000],
      },
      {},
    );

    expect(body).toMatchObject({
      openai_base_url: "",
      openai_api_protocol: null,
      log_level: "INFO",
      app_language: "zh-CN",
      agent_context_max_tokens: 512_000,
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
    });
  });

  it("refuses to build a body without a configured model", () => {
    expect(() =>
      buildSettingsUpdateBody({ ...current, openai_model: "" }, {}),
    ).toThrow("cannot update settings: no model configured");
  });

  it("exposes only the four editable keys", () => {
    expect(EDITABLE_SETTING_KEYS).toEqual([
      "log_level",
      "app_language",
      "agent_context_max_tokens",
      "auto_accept_pending_diffs",
    ]);
  });
});