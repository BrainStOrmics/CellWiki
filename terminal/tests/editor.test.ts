import { describe, expect, it } from "vitest";

import {
  parseEditorCommand,
  resolveEditorCommand,
} from "../src/workspace/editor";

describe("workspace editor command", () => {
  it("parses bare and quoted commands without a shell", () => {
    expect(parseEditorCommand("code --wait")).toEqual({
      command: "code",
      args: ["--wait"],
    });
    expect(parseEditorCommand("'nano' '-w'")).toEqual({
      command: "nano",
      args: ["-w"],
    });
    expect(
      parseEditorCommand(
        '"C:\\Program Files\\Microsoft VS Code\\bin\\code" --wait',
      ),
    ).toEqual({
      command: "C:\\Program Files\\Microsoft VS Code\\bin\\code",
      args: ["--wait"],
    });
  });

  it("prefers $VISUAL over $EDITOR", () => {
    expect(
      resolveEditorCommand({
        VISUAL: "visual-editor --wait",
        EDITOR: "fallback-editor",
      }),
    ).toEqual({ command: "visual-editor", args: ["--wait"] });
    expect(resolveEditorCommand({ EDITOR: "fallback-editor" })).toEqual({
      command: "fallback-editor",
      args: [],
    });
  });

  it("falls back to notepad on Windows and errors elsewhere", () => {
    if (process.platform === "win32") {
      expect(resolveEditorCommand({})).toEqual({
        command: "notepad",
        args: [],
      });
      return;
    }
    expect(() => resolveEditorCommand({})).toThrow(
      "no $VISUAL/$EDITOR configured",
    );
  });
});