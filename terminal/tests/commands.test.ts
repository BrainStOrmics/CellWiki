import { describe, expect, it } from "vitest";

import { filterCommands, isKnownCommand, parseCommand } from "../src/commands";

describe("commands", () => {
  it("parses a command and its argument", () => {
    expect(parseCommand("/resume 2")).toEqual({ name: "/resume", argument: "2" });
    expect(parseCommand("/status")).toEqual({ name: "/status", argument: "" });
    expect(parseCommand("hello")).toBeNull();
  });

  it("filters slash completions", () => {
    expect(filterCommands("/re")).toEqual(["/resume", "/retry"]);
    expect(filterCommands("/")).toContain("/model");
    expect(filterCommands("/att")).toEqual(["/attach", "/attachments"]);
    expect(filterCommands("/del")).toEqual(["/delete"]);
    expect(filterCommands("/th")).toEqual(["/theme"]);
  });

  it("recognizes known commands", () => {
    expect(isKnownCommand("/attach")).toBe(true);
    expect(isKnownCommand("/attachments")).toBe(true);
    expect(isKnownCommand("/context")).toBe(true);
    expect(isKnownCommand("/delete")).toBe(true);
    expect(isKnownCommand("/theme")).toBe(true);
    expect(isKnownCommand("/nope")).toBe(false);
  });
});
