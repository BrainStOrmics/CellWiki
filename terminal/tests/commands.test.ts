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
    expect(filterCommands("/det")).toEqual(["/detach"]);
    expect(filterCommands("/jo")).toEqual(["/jobs"]);
    expect(filterCommands("/th")).toEqual(["/theme"]);
    expect(filterCommands("/tr")).toEqual(["/tree"]);
    expect(filterCommands("/sea")).toEqual(["/search"]);
    expect(filterCommands("/op")).toEqual(["/open"]);
    expect(filterCommands("/ed")).toEqual(["/edit"]);
    expect(filterCommands("/mem")).toEqual(["/memory"]);
  });

  it("recognizes known commands", () => {
    expect(isKnownCommand("/attach")).toBe(true);
    expect(isKnownCommand("/attachments")).toBe(true);
    expect(isKnownCommand("/context")).toBe(true);
    expect(isKnownCommand("/settings")).toBe(true);
    expect(isKnownCommand("/memory")).toBe(true);
    expect(isKnownCommand("/delete")).toBe(true);
    expect(isKnownCommand("/theme")).toBe(true);
    expect(isKnownCommand("/tree")).toBe(true);
    expect(isKnownCommand("/search")).toBe(true);
    expect(isKnownCommand("/open")).toBe(true);
    expect(isKnownCommand("/edit")).toBe(true);
    expect(isKnownCommand("/jobs")).toBe(true);
    expect(isKnownCommand("/detach")).toBe(true);
    expect(isKnownCommand("/kb")).toBe(true);
    expect(isKnownCommand("/nope")).toBe(false);
  });
});
