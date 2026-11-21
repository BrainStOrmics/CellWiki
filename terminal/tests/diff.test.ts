import { describe, expect, it } from "vitest";

import { parseDiffFiles } from "../src/render/diff";

describe("parseDiffFiles", () => {
  it("splits files, counts changes, and orders scaffold last", () => {
    const patch = [
      "diff --git a/.gitignore b/.gitignore",
      "--- a/.gitignore",
      "+++ b/.gitignore",
      "@@ -0,0 +1 @@",
      "+data/runtime/",
      "diff --git a/wiki/alpha.md b/wiki/alpha.md",
      "--- a/wiki/alpha.md",
      "+++ b/wiki/alpha.md",
      "@@ -1,2 +1,3 @@",
      "-old",
      "+new",
      "+more",
      "",
    ].join("\n");

    expect(parseDiffFiles(patch)).toEqual([
      {
        path: "wiki/alpha.md",
        added: 2,
        removed: 1,
        isScaffold: false,
        lines: [
          "diff --git a/wiki/alpha.md b/wiki/alpha.md",
          "--- a/wiki/alpha.md",
          "+++ b/wiki/alpha.md",
          "@@ -1,2 +1,3 @@",
          "-old",
          "+new",
          "+more",
          "",
        ],
      },
      {
        path: ".gitignore",
        added: 1,
        removed: 0,
        isScaffold: true,
        lines: [
          "diff --git a/.gitignore b/.gitignore",
          "--- a/.gitignore",
          "+++ b/.gitignore",
          "@@ -0,0 +1 @@",
          "+data/runtime/",
        ],
      },
    ]);
  });

  it("falls back to a default block for a patch without git headers", () => {
    expect(parseDiffFiles("@@ -1 +1 @@\n-old\n+new")).toEqual([
      {
        path: "(patch)",
        added: 1,
        removed: 1,
        isScaffold: false,
        lines: ["@@ -1 +1 @@", "-old", "+new"],
      },
    ]);
  });
});
