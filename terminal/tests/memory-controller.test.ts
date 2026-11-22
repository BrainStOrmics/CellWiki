import { mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

import { describe, expect, it } from "vitest";

import type {
  MemoryEntryRecord,
  MemoryOverview,
} from "../src/api/types";
import { TuiController, type ControllerOptions } from "../src/controller";
import { FakeClient } from "./fake-client";

const noSleep = async (): Promise<void> => undefined;

const alpha: MemoryEntryRecord = {
  memory_id: "mem_1",
  kind: "fact",
  topic_family: "immunology",
  title: "Alpha",
  file_name: "memory/fact/mem_1.md",
  origin_thread_id: "thread_1",
  origin_run_id: "run_1",
  source_refs: ["wiki/alpha.md"],
  user_edited: true,
  auto_update: false,
  updated_at: "2026-11-21T10:00:00Z",
};

const beta: MemoryEntryRecord = {
  memory_id: "mem_2",
  kind: "preference",
  topic_family: "workflow",
  title: "Beta",
  file_name: "memory/preference/mem_2.md",
  origin_thread_id: "thread_2",
  origin_run_id: "run_2",
  source_refs: ["wiki/beta.md"],
  user_edited: false,
  auto_update: true,
  updated_at: "2026-11-20T09:00:00Z",
};

function memoryOverview(
  entries: MemoryEntryRecord[] = [alpha, beta],
): MemoryOverview {
  return {
    entries,
    count: entries.length,
    views: [
      {
        file_name: "memory_summary.md",
        read_only: true,
        exists: true,
        updated_at: "2026-11-21T11:00:00Z",
      },
      {
        file_name: "MEMORY.md",
        read_only: true,
        exists: false,
        updated_at: null,
      },
    ],
    status: {
      enabled: true,
      auto_extract: true,
      min_idle_hours: 4,
      debounce_minutes: 10,
      daily_extractions: 24,
      pending_candidates: 3,
      jobs_pending: 1,
      jobs_leased: 1,
      jobs_failed: 2,
      next_job_at: "2026-11-22T12:00:00Z",
      last_job_status: "failed",
      last_job_error: "timeout",
      last_job_updated_at: "2026-11-22T11:00:00Z",
      last_consolidated_at: "2026-11-21T12:00:00Z",
    },
  };
}

function controllerFor(
  client: FakeClient,
  options: ControllerOptions = {},
): TuiController {
  const workspace = mkdtempSync(join(tmpdir(), "cellwiki-memory-"));
  return new TuiController(workspace, {
    clientFactory: async () => client,
    sleep: noSleep,
    ...options,
  });
}

function transcript(controller: TuiController): string {
  return controller.state.transcript.map((line) => line.text).join("\n");
}

async function connected(client: FakeClient): Promise<TuiController> {
  const controller = controllerFor(client);
  await controller.connect();
  return controller;
}

describe("/memory", () => {
  it("renders the overview with views, counters, and numbered entries", async () => {
    const client = new FakeClient([], { memory: memoryOverview() });
    const controller = await connected(client);

    await controller.submit("/memory");

    const output = transcript(controller);
    expect(client.memoryListCalls).toBe(1);
    expect(output).toContain("enabled: true");
    expect(output).toContain("pending candidates: 3");
    expect(output).toContain("jobs pending/leased/failed: 1/1/2");
    expect(output).toContain(
      "memory_summary.md: exists=true, updated_at=2026-11-21T11:00:00Z",
    );
    expect(output).toContain("MEMORY.md: exists=false, updated_at=never");
    expect(output).toContain(
      "1. [fact] Alpha - 2026-11-21T10:00:00Z [user-edited]",
    );
    expect(output).toContain("2. [preference] Beta - 2026-11-20T09:00:00Z");
    expect(output).toContain(
      "/memory view <n|summary|index> \u00b7 /memory delete <n|memory_id>",
    );
    expect(controller.state.memory?.count).toBe(2);
  });

  it("reports an empty memory list", async () => {
    const client = new FakeClient([], { memory: memoryOverview([]) });
    const controller = await connected(client);

    await controller.submit("/memory list");

    expect(transcript(controller)).toContain("no memory entries");
  });

  it("maps summary and index views to their fixed file names", async () => {
    const client = new FakeClient([], {
      memory: memoryOverview(),
      memoryViewContents: {
        "memory_summary.md": "# Summary\nFOXP3 summary",
        "MEMORY.md": "# Index\n- Alpha",
      },
    });
    const controller = await connected(client);

    await controller.submit("/memory view summary");
    await controller.submit("/memory view INDEX");

    expect(client.memoryViewCalls).toEqual([
      "memory_summary.md",
      "MEMORY.md",
    ]);
    const output = transcript(controller);
    expect(output).toContain("memory_summary.md");
    expect(output).toContain("FOXP3 summary");
    expect(output).toContain("MEMORY.md");
    expect(output).toContain("- Alpha");
  });

  it("loads an entry by number and redacts secrets from its body", async () => {
    const client = new FakeClient([], {
      memory: memoryOverview(),
      memoryBodies: {
        mem_1: "api_key: sk-test-secret\nFOXP3 marker",
      },
    });
    const controller = await connected(client);

    await controller.submit("/memory view 1");

    expect(client.memoryListCalls).toBe(1);
    expect(client.memoryEntryCalls).toEqual(["mem_1"]);
    const output = transcript(controller);
    expect(output).toContain("memory mem_1 - Alpha");
    expect(output).toContain("FOXP3 marker");
    expect(output).toContain("api_key: <redacted>");
    expect(output).not.toContain("sk-test-secret");
  });

  it("requires confirmation before deleting an entry", async () => {
    const client = new FakeClient([], { memory: memoryOverview() });
    const controller = await connected(client);

    await controller.submit("/memory delete 1");

    expect(controller.state.pendingMemoryDeleteId).toBe("mem_1");
    expect(client.deletedMemory).toEqual([]);
    expect(transcript(controller)).toContain(
      "confirm deletion of memory mem_1 (Alpha): run /memory confirm to delete, or /memory cancel to abort",
    );

    await controller.submit("/memory confirm");

    expect(client.deletedMemory).toEqual(["mem_1"]);
    expect(controller.state.pendingMemoryDeleteId).toBeNull();
    expect(controller.state.memory?.entries.map((entry) => entry.memory_id)).toEqual([
      "mem_2",
    ]);
    expect(controller.state.memory?.count).toBe(1);
    expect(transcript(controller)).toContain("deleted memory mem_1");
  });

  it("cancels a pending deletion without calling the daemon", async () => {
    const client = new FakeClient([], { memory: memoryOverview() });
    const controller = await connected(client);

    await controller.submit("/memory delete mem_2");
    await controller.submit("/memory cancel");

    expect(controller.state.pendingMemoryDeleteId).toBeNull();
    expect(client.deletedMemory).toEqual([]);
    expect(transcript(controller)).toContain("memory deletion cancelled");
  });

  it("clears a pending deletion on /new", async () => {
    const client = new FakeClient([], { memory: memoryOverview() });
    const controller = await connected(client);

    await controller.submit("/memory delete 1");
    await controller.submit("/new");

    expect(controller.state.pendingMemoryDeleteId).toBeNull();
    expect(client.deletedMemory).toEqual([]);
  });

  it("explains a missing view file and a missing entry", async () => {
    const client = new FakeClient([], { memory: memoryOverview() });
    const controller = await connected(client);

    await controller.submit("/memory view summary");
    expect(transcript(controller)).toContain(
      "memory_summary.md has not been generated yet",
    );

    await controller.submit("/memory list");
    client.memory!.entries = [];
    await controller.submit("/memory view 1");

    expect(transcript(controller)).toContain("memory entry no longer exists");
  });

  it("shows the status fields", async () => {
    const client = new FakeClient([], { memory: memoryOverview() });
    const controller = await connected(client);

    await controller.submit("/memory status");

    const output = transcript(controller);
    expect(client.memoryListCalls).toBe(1);
    expect(output).toContain("enabled: true");
    expect(output).toContain("auto_extract: true");
    expect(output).toContain("pending_candidates: 3");
    expect(output).toContain("jobs_pending: 1");
    expect(output).toContain("jobs_leased: 1");
    expect(output).toContain("jobs_failed: 2");
    expect(output).toContain("last_job_status: failed");
    expect(output).toContain("last_job_error: timeout");
    expect(output).toContain("last_consolidated_at: 2026-11-21T12:00:00Z");
  });

  it("rejects every memory subcommand while a run is active", async () => {
    const commands = [
      "/memory",
      "/memory list",
      "/memory view summary",
      "/memory view 1",
      "/memory delete 1",
      "/memory confirm",
      "/memory cancel",
      "/memory status",
    ];
    for (const command of commands) {
      const client = new FakeClient([], { memory: memoryOverview() });
      const controller = await connected(client);
      controller.state = { ...controller.state, runId: "run_active" };

      await controller.submit(command);

      const output = transcript(controller);
      expect(output, command).toContain(
        "a run is active; finish or interrupt it first",
      );
      expect(client.memoryListCalls, command).toBe(0);
      expect(client.memoryViewCalls, command).toEqual([]);
      expect(client.memoryEntryCalls, command).toEqual([]);
      expect(client.deletedMemory, command).toEqual([]);
    }
  });

  it("rejects every memory subcommand while an approval gate is open", async () => {
    const commands = [
      "/memory",
      "/memory list",
      "/memory view summary",
      "/memory view 1",
      "/memory delete 1",
      "/memory confirm",
      "/memory cancel",
      "/memory status",
    ];
    for (const command of commands) {
      const client = new FakeClient([], { memory: memoryOverview() });
      const controller = await connected(client);
      controller.state = {
        ...controller.state,
        gate: {
          kind: "question",
          runId: "run_1",
          question: { run_id: "run_1", question: "Continue?" },
        },
      };

      await controller.submit(command);

      const output = transcript(controller);
      expect(output, command).toContain(
        "a run is active; finish or interrupt it first",
      );
      expect(client.memoryListCalls, command).toBe(0);
      expect(client.memoryViewCalls, command).toEqual([]);
      expect(client.memoryEntryCalls, command).toEqual([]);
      expect(client.deletedMemory, command).toEqual([]);
    }
  });
});
