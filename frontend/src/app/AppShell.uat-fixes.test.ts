import { describe, expect, it } from "vitest";
import { formatPropertyValue, resolveInitialViewFromUrl } from "./AppShell";
import { translate } from "../i18n";

describe("UAT frontend regression fixes", () => {
  it("formats YAML object arrays and nested objects without [object Object]", () => {
    const refs = [
      { paper_id: "huo_2023", evidence_tier: 1 },
      { paper_id: "zheng_2021", evidence_tier: 1 },
    ];
    const rendered = formatPropertyValue(refs);
    expect(rendered).not.toContain("[object Object]");
    expect(rendered).toContain("paper_id: huo_2023");
    expect(rendered).toContain("paper_id: zheng_2021");
    expect(rendered).toContain(" | ");

    expect(formatPropertyValue(["S100B", "VEGFA"])).toBe("S100B, VEGFA");
    expect(formatPropertyValue({ nested: { key: "val" } })).toBe("nested: key: val");
    expect(formatPropertyValue({})).toBe("{}");
    expect(formatPropertyValue(null)).toBe("null");
  });

  it("translates immediately for the target language and removes stale/inaccurate copy", () => {
    expect(translate("en", "settings.savedRestart")).not.toContain("with this provider");
    expect(translate("zh-CN", "settings.savedRestart")).not.toContain("新的模型配置");
    expect(translate("zh-CN", "memory.empty")).not.toContain("立即合并");
    expect(translate("en", "memory.empty")).not.toContain("consolidate pending candidates now");
    expect(translate("zh-CN", "chat.error.timeout")).toContain("重试");
    expect(translate("en", "chat.error.timeout")).toContain("retry");
    expect(translate("zh-CN", "settings.providerModelWindowFallbackHint")).toContain("256K");
    expect(translate("en", "settings.providerModelWindowFallbackHint")).toContain("256K");
  });

  it("forces wiki view when deep-linking directly to a page, file, or diff without ?view=", () => {
    expect(resolveInitialViewFromUrl({ view: null, page: "microglia", file: null, diff: false, query: "" })).toBe("wiki");
    expect(resolveInitialViewFromUrl({ view: null, page: null, file: "wiki/microglia.md", diff: false, query: "" })).toBe("wiki");
    expect(resolveInitialViewFromUrl({ view: null, page: null, file: null, diff: true, query: "" })).toBe("wiki");
    expect(resolveInitialViewFromUrl({ view: "search", page: null, file: null, diff: false, query: "FOXP3" })).toBe("search");
    expect(resolveInitialViewFromUrl({ view: null, page: null, file: null, diff: false, query: "" })).toBeNull();
  });
});
