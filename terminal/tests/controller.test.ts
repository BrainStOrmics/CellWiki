import { existsSync, mkdirSync, mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { describe, expect, it } from "vitest";

import { DaemonRequestError } from "../src/api/client";
import type {
  AgentRun,
  WorkspaceSearchHit,
  WorkspaceTreeEntry,
} from "../src/api/types";
import {
  filterThreads,
  formatCompactionEvent,
  formatContextDetail,
  formatContextLabel,
  formatContextPresetLabel,
  formatRunSummary,
  TuiController,
  type ControllerOptions,
} from "../src/controller";
import { DaemonVersionMismatch } from "../src/daemon/discovery";
import { FakeClient } from "./fake-client";

const noSleep = async (): Promise<void> => undefined;

describe("context compaction labels", () => {
  it("uses the server-resolved fallback window and threshold", () => {
    const usage = {
      thread_id: "thread_1",
      used_tokens: 158_000,
      model_input_tokens: 65_536,
      input_window_source: "fallback" as const,
      effective_context_limit: 65_536,
      compaction_threshold: 32_536,
      retained_tokens: 8_536,
    };

    expect(formatContextLabel(usage)).toBe("ctx 158k/65.5k");
    expect(formatContextDetail(usage)).toBe(
      "158k / 65.5k · compact 32.5k · fallback 65.5k · retain 8.5k",
    );
  });

  it("shows pre/post tokens and the safe boundary type", () => {
    expect(
      formatCompactionEvent({
        pre_tokens: 240_644,
        post_tokens: 18_200,
        boundary_type: "assistant_group",
      }),
    ).toBe("context compacted 240.6k -> 18.2k (assistant group)");
  });
});

function controllerFor(
  client: FakeClient,
  options: ControllerOptions = {},
): TuiController {
  const workspace = mkdtempSync(join(tmpdir(), "cellwiki-tui-"));
  return new TuiController(workspace, {
    clientFactory: async () => client,
    sleep: noSleep,
    ...options,
  });
}

async function waitFor(
  predicate: () => boolean,
  timeoutMs = 2_000,
): Promise<void> {
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    if (predicate()) {
      return;
    }
    await new Promise((resolve) => setTimeout(resolve, 1));
  }
  throw new Error("timed out waiting for the TUI condition");
}

describe("formatContextPresetLabel", () => {
  it("labels the server presets", () => {
    expect(formatContextPresetLabel(200_000)).toBe("200K");
    expect(formatContextPresetLabel(400_000)).toBe("400K");
    expect(formatContextPresetLabel(512_000)).toBe("512K");
    expect(formatContextPresetLabel(1_000_000)).toBe("1M");
  });

  it("falls back to the raw value for non-standard input", () => {
    expect(formatContextPresetLabel(300_000)).toBe("300000");
  });
});

describe("TuiController", () => {
  it("streams an answer into the transcript", async () => {
    const client = new FakeClient(
      [
        { run_id: "run_1", thread_id: "thread_1", status: "running" },
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "succeeded",
          usage: { input_tokens: 10, output_tokens: 5 },
        },
      ],
      {
        events: {
          run_1: [
            {
              run_id: "run_1",
              sequence: 1,
              type: "message_delta",
              message: "hello ",
            },
            {
              run_id: "run_1",
              sequence: 2,
              type: "final_response",
              message: "hello world",
            },
          ],
        },
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("hi");
    expect(await controller.waitIdle()).toBe(true);
    expect(controller.state.runStatus).toBe("succeeded");
    expect(controller.state.modelLabel).toBe("openai/gpt-5");
    expect(controller.state.contextLabel).toBe("ctx 12k");
    expect(
      controller.state.transcript.some((line) => line.text === "hello world"),
    ).toBe(true);
    expect(client.started).toEqual([["thread_new", "hi"]]);
  });

  it("coalesces reasoning deltas while preserving the final cursor", async () => {
    const reasoning = "r".repeat(240);
    const events = [
      ...Array.from({ length: 240 }, (_, index) => ({
        run_id: "run_1",
        sequence: index + 1,
        type: "reasoning_delta" as const,
        message: "r",
      })),
      {
        run_id: "run_1",
        sequence: 241,
        type: "final_response" as const,
        message: "done",
      },
    ];
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      { events: { run_1: events } },
    );
    const controller = controllerFor(client);
    await controller.connect();
    const snapshots: string[] = [];
    let updatesAfterSubmit = 0;
    const unsubscribe = controller.subscribe(() => {
      updatesAfterSubmit += 1;
      snapshots.push(controller.state.reasoning);
    });

    await controller.submit("hi");
    expect(await controller.waitIdle()).toBe(true);
    unsubscribe();

    expect(snapshots).toContain(reasoning);
    expect(controller.state.cursor).toBe(241);
    expect(updatesAfterSubmit).toBeLessThan(events.length / 2);
    expect(
      controller.state.transcript.some((line) => line.text === "done"),
    ).toBe(true);
  });

  it("starts a new conversation on connect", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        threads: [{ thread_id: "thread_1", title: "First" }],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    expect(controller.state.threadId).toBeNull();
    expect(controller.state.threadTitle).toBe("");
    expect(controller.state.welcome).toBe(true);
    expect(controller.state.threads).toHaveLength(1);
    await controller.submit("hello");
    expect(await controller.waitIdle()).toBe(true);
    expect(client.createdThreads).toBe(1);
    expect(client.started).toEqual([["thread_new", "hello"]]);
  });

  it("uploads a relative attachment path and stages it", async () => {
    const workspace = mkdtempSync(join(tmpdir(), "cellwiki-attach-"));
    const filePath = join(workspace, "notes with space.txt");
    writeFileSync(filePath, "attachment body");
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_new", status: "succeeded" },
    ]);
    const controller = new TuiController(workspace, {
      clientFactory: async () => client,
      sleep: noSleep,
    });
    await controller.connect();

    await controller.submit('/attach "notes with space.txt"');

    expect(client.createdThreads).toBe(1);
    expect(controller.state.threadId).toBe("thread_new");
    expect(client.uploadedAttachments).toEqual([["thread_new", filePath]]);
    expect(controller.state.stagedAttachments).toHaveLength(1);
    const attachment = controller.state.stagedAttachments[0]!;
    const transcript = controller.state.transcript
      .map((line) => line.text)
      .join("\n");
    expect(transcript).toContain(
      `attached notes with space.txt (${attachment.attachment_id}, ~12 tokens)`,
    );
    expect(transcript).toContain("promote_attachment");

    await controller.submit("/status");
    expect(
      controller.state.transcript.some(
        (line) => line.text === "attachments: 1 staged",
      ),
    ).toBe(true);
  });

  it("sends staged attachment ids and clears them after the run starts", async () => {
    const workspace = mkdtempSync(join(tmpdir(), "cellwiki-attach-"));
    writeFileSync(join(workspace, "paper.txt"), "paper");
    const client = new FakeClient(
      [
        { run_id: "run_1", thread_id: "thread_new", status: "running" },
        { run_id: "run_1", thread_id: "thread_new", status: "succeeded" },
      ],
      { events: { run_1: [] } },
    );
    const controller = new TuiController(workspace, {
      clientFactory: async () => client,
      sleep: noSleep,
    });
    await controller.connect();
    await controller.submit("/attach paper.txt");
    const attachmentId = controller.state.stagedAttachments[0]!.attachment_id;

    await controller.submit("read the paper");

    expect(client.startedAttachmentIds).toEqual([[attachmentId]]);
    expect(controller.state.stagedAttachments).toEqual([]);
    expect(await controller.waitIdle()).toBe(true);
  });

  it("keeps staged attachments when starting the run fails", async () => {
    class FailingStartClient extends FakeClient {
      override async startRun(): Promise<AgentRun> {
        throw new Error("start failed");
      }
    }

    const workspace = mkdtempSync(join(tmpdir(), "cellwiki-attach-"));
    writeFileSync(join(workspace, "paper.txt"), "paper");
    const client = new FailingStartClient([
      { run_id: "run_1", thread_id: "thread_new", status: "succeeded" },
    ]);
    const controller = new TuiController(workspace, {
      clientFactory: async () => client,
      sleep: noSleep,
    });
    await controller.connect();
    await controller.submit("/attach paper.txt");

    await controller.submit("send it");

    expect(controller.state.stagedAttachments).toHaveLength(1);
    expect(
      controller.state.transcript.some((line) => line.text === "start failed"),
    ).toBe(true);
  });

  it("lists and removes staged attachments by index", async () => {
    const workspace = mkdtempSync(join(tmpdir(), "cellwiki-attach-"));
    writeFileSync(join(workspace, "paper.txt"), "paper");
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_new", status: "succeeded" },
    ]);
    const controller = new TuiController(workspace, {
      clientFactory: async () => client,
      sleep: noSleep,
    });
    await controller.connect();
    await controller.submit("/attach paper.txt");
    const attachmentId = controller.state.stagedAttachments[0]!.attachment_id;
    client.attachmentLists.thread_new!.push({
      attachment_id: "att_sent",
      thread_id: "thread_new",
      original_name: "sent.txt",
      promoted_source_id: "src_1",
    });

    await controller.submit("/attachments");

    const transcript = controller.state.transcript
      .map((line) => line.text)
      .join("\n");
    expect(transcript).toContain(
      `1. paper.txt (${attachmentId}) [staged]`,
    );
    expect(transcript).toContain(
      "2. sent.txt (att_sent) [promoted: src_1]",
    );

    await controller.submit("/attachments remove 1");

    expect(client.deletedAttachments).toEqual([attachmentId]);
    expect(controller.state.stagedAttachments).toEqual([]);
    expect(
      controller.state.transcript.some((line) =>
        line.text.includes(`removed attachment paper.txt (${attachmentId})`),
      ),
    ).toBe(true);
  });

  it("deletes attachments by id and clears all staged attachments", async () => {
    const workspace = mkdtempSync(join(tmpdir(), "cellwiki-attach-"));
    writeFileSync(join(workspace, "one.txt"), "one");
    writeFileSync(join(workspace, "two.txt"), "two");
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_new", status: "succeeded" },
    ]);
    const controller = new TuiController(workspace, {
      clientFactory: async () => client,
      sleep: noSleep,
    });
    await controller.connect();
    await controller.submit("/attach one.txt");
    const firstId = controller.state.stagedAttachments[0]!.attachment_id;

    await controller.submit(`/attachments delete ${firstId}`);
    expect(client.deletedAttachments).toEqual([firstId]);
    expect(controller.state.stagedAttachments).toEqual([]);

    await controller.submit("/attach one.txt");
    await controller.submit("/attach two.txt");
    const stagedIds = controller.state.stagedAttachments.map(
      (attachment) => attachment.attachment_id,
    );
    await controller.submit("/attachments clear");

    expect(client.deletedAttachments.slice(1)).toEqual(stagedIds);
    expect(controller.state.stagedAttachments).toEqual([]);
  });

  it("reports a sent attachment conflict on delete", async () => {
    class SentAttachmentClient extends FakeClient {
      override async deleteAttachment(
        _threadId: string,
        attachmentId: string,
      ): Promise<{ deleted: boolean }> {
        throw new DaemonRequestError(
          `daemon request failed (409): attachment ${attachmentId} was already sent with a message`,
          409,
        );
      }
    }

    const workspace = mkdtempSync(join(tmpdir(), "cellwiki-attach-"));
    writeFileSync(join(workspace, "sent.txt"), "sent");
    const client = new SentAttachmentClient([
      { run_id: "run_1", thread_id: "thread_new", status: "succeeded" },
    ]);
    const controller = new TuiController(workspace, {
      clientFactory: async () => client,
      sleep: noSleep,
    });
    await controller.connect();
    await controller.submit("/attach sent.txt");

    await controller.submit("/attachments remove 1");

    expect(
      controller.state.transcript.some(
        (line) =>
          line.text.includes("already sent with a message") &&
          line.text.includes("cannot be deleted"),
      ),
    ).toBe(true);
    expect(controller.state.stagedAttachments).toHaveLength(1);
  });

  it("clears the transcript when starting a new conversation", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        events: {
          run_1: [
            {
              run_id: "run_1",
              sequence: 1,
              type: "final_response",
              message: "hello world",
            },
          ],
        },
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("hi");
    expect(await controller.waitIdle()).toBe(true);
    expect(controller.state.welcome).toBe(false);
    expect(controller.state.threadId).toBe("thread_new");
    expect(controller.state.transcript.length).toBeGreaterThan(1);

    await controller.submit("/new");
    expect(controller.state.threadId).toBeNull();
    expect(controller.state.threadTitle).toBe("");
    expect(controller.state.runStatus).toBe("idle");
    expect(controller.state.transcript).toEqual([]);
    expect(controller.state.welcome).toBe(true);
  });

  it("restores the welcome banner with /clear", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        events: {
          run_1: [
            {
              run_id: "run_1",
              sequence: 1,
              type: "final_response",
              message: "hello",
            },
          ],
        },
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("hi");
    expect(await controller.waitIdle()).toBe(true);
    expect(controller.state.welcome).toBe(false);

    await controller.submit("/clear");
    expect(controller.state.welcome).toBe(true);
    expect(controller.state.transcript).toEqual([]);
  });

  it("answers an inline question gate", async () => {
    const client = new FakeClient(
      [
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "waiting_confirmation",
        },
        { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
      ],
      {
        events: {
          run_1: [
            {
              run_id: "run_1",
              sequence: 1,
              type: "run_status",
              data: { status: "waiting_confirmation" },
            },
          ],
        },
        question: {
          run_id: "run_1",
          question: "Proceed?",
          options: [{ label: "Yes", recommended: true }],
          required: true,
        },
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("go");
    await waitFor(() => controller.state.gate?.kind === "question");
    await controller.submit("1");
    expect(await controller.waitIdle()).toBe(true);
    expect(client.answers).toEqual([["Yes", false]]);
  });

  it("defers, reopens, and accepts a pending diff", async () => {
    const client = new FakeClient(
      [
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "waiting_approval",
          pending_diff_id: "diff_1",
        },
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "succeeded",
          pending_diff_id: "diff_1",
        },
      ],
      {
        events: {
          run_1: [
            {
              run_id: "run_1",
              sequence: 1,
              type: "run_status",
              data: { status: "waiting_approval" },
            },
          ],
        },
        pendingDiffs: [
          { diff_id: "diff_1", run_id: "run_1", status: "pending" },
        ],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("edit");
    await waitFor(() => controller.state.gate?.kind === "diff");
    await controller.submit("3");
    expect(controller.state.picker?.kind).toBe("diff");
    expect(
      controller.state.transcript.some((line) => line.text.includes("diff --git")),
    ).toBe(false);
    await controller.escape();
    expect(controller.state.picker).toBeNull();
    expect(controller.state.gate?.kind).toBe("diff");
    await controller.escape();
    expect(controller.state.gate).toBeNull();
    expect(controller.state.pendingDiffId).toBe("diff_1");
    expect(client.accepted).toEqual([]);
    await controller.submit("/diff");
    await waitFor(() => controller.state.gate?.kind === "diff");
    await controller.submit("1");
    expect(await controller.waitIdle()).toBe(true);
    expect(client.accepted).toEqual(["diff_1"]);
    expect(controller.state.gate).toBeNull();
    expect(controller.state.pendingDiffId).toBeNull();
    expect(controller.state.runStatus).toBe("succeeded");
  });

  it("opens the full diff viewer and navigates files and scroll", async () => {
    const patch = [
      "diff --git a/one.md b/one.md",
      "--- a/one.md",
      "+++ b/one.md",
      "@@ -0,0 +1,3 @@",
      "+one",
      "+two",
      "+three",
      "diff --git a/two.md b/two.md",
      "--- a/two.md",
      "+++ b/two.md",
      "@@ -1 +1 @@",
      "-old",
      "+new",
      "",
    ].join("\n");
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        patch,
        pendingDiffs: [
          { diff_id: "diff_1", run_id: "run_1", status: "pending" },
        ],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/diff view");
    await waitFor(() => controller.state.picker?.kind === "diff");

    expect(controller.state.gate?.kind).toBe("diff");
    controller.scrollDiffViewer(2, 5);
    expect(controller.state.picker).toMatchObject({
      kind: "diff",
      fileIndex: 0,
      scrollOffset: 2,
    });
    controller.scrollDiffViewer(10, 3);
    expect(controller.state.picker).toMatchObject({ scrollOffset: 3 });
    controller.moveDiffFile(1);
    expect(controller.state.picker).toMatchObject({
      fileIndex: 1,
      scrollOffset: 0,
    });
    controller.moveDiffFile(1);
    expect(controller.state.picker).toMatchObject({ fileIndex: 0 });

    controller.scrollDiffViewer(1, 1);
    await controller.submit("2");
    expect(await controller.waitIdle()).toBe(true);
    expect(controller.state.picker).toBeNull();
    expect(client.rejected).toEqual(["diff_1"]);
  });

  it("redacts secrets in the full diff viewer patch", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        patch: [
          "diff --git a/config.env b/config.env",
          "--- a/config.env",
          "+++ b/config.env",
          "@@ -0,0 +1 @@",
          "+api_key=super-secret",
          "",
        ].join("\n"),
        pendingDiffs: [
          { diff_id: "diff_1", run_id: "run_1", status: "pending" },
        ],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.openDiffViewer();

    const picker = controller.state.picker;
    expect(picker?.kind).toBe("diff");
    if (picker?.kind !== "diff") {
      return;
    }
    expect(picker.patch).toContain("api_key=<redacted>");
    expect(picker.patch).not.toContain("super-secret");
  });

  it("refreshes a stale approval preview when the unit grew", async () => {
    const client = new FakeClient(
      [
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "succeeded",
          pending_diff_id: "diff_1",
        },
      ],
      {
        pendingDiffs: [{ diff_id: "diff_1", run_id: "run_1", status: "pending" }],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/diff");
    await waitFor(() => controller.state.gate?.kind === "diff");

    // daemon 把同一审批单元就地刷新了（提问挂起之后又落了提交），门里的缓存落后。
    client.patch =
      "diff --git a/notes/language.md b/notes/language.md\n+new file\n";
    await controller.submit("3");

    const picker = controller.state.picker;
    expect(
      picker?.kind === "diff" && picker.patch.includes("notes/language.md"),
    ).toBe(true);
    expect(
      controller.state.transcript.some((line) =>
        line.text.includes("notes/language.md"),
      ),
    ).toBe(false);
    const gate = controller.state.gate;
    expect(gate?.kind === "diff" && gate.patch.includes("notes/language.md")).toBe(
      true,
    );
  });

  it("asks again when the approval unit changed before a decision", async () => {
    const client = new FakeClient(
      [
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "succeeded",
          pending_diff_id: "diff_1",
        },
      ],
      {
        pendingDiffs: [{ diff_id: "diff_1", run_id: "run_1", status: "pending" }],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/diff");
    await waitFor(() => controller.state.gate?.kind === "diff");

    client.patch =
      "diff --git a/notes/language.md b/notes/language.md\n+new file\n";
    await controller.submit("1");

    expect(client.accepted).toEqual([]);
    expect(
      controller.state.transcript.some((line) =>
        line.text.includes("changed since this gate opened"),
      ),
    ).toBe(true);

    // 刷新后的内容已进缓存，第二次确认才真的判定。
    await controller.submit("1");
    expect(await controller.waitIdle()).toBe(true);
    expect(client.accepted).toEqual(["diff_1"]);
  });

  it("surfaces a pending diff published after a succeeded run", async () => {
    const client = new FakeClient(
      [
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "succeeded",
          pending_diff_id: "diff_1",
        },
      ],
      {
        events: { run_1: [] },
        pendingDiffs: [
          { diff_id: "diff_1", run_id: "run_1", status: "pending" },
        ],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("edit");
    await waitFor(() => controller.state.gate?.kind === "diff");
    expect(controller.state.pendingDiffId).toBe("diff_1");
  });

  it("advances through multiple pending diffs after accept", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        pendingDiffs: [
          { diff_id: "diff_1", run_id: "run_1", status: "pending" },
          { diff_id: "diff_2", run_id: "run_2", status: "pending" },
        ],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/diff");
    await waitFor(() => {
      const gate = controller.state.gate;
      return gate?.kind === "diff" && gate.diffId === "diff_1";
    });
    await controller.submit("1");
    await waitFor(() => {
      const gate = controller.state.gate;
      return gate?.kind === "diff" && gate.diffId === "diff_2";
    });
    await controller.submit("1");
    expect(await controller.waitIdle()).toBe(true);
    expect(client.accepted).toEqual(["diff_1", "diff_2"]);
    expect(controller.state.pendingDiffId).toBeNull();
  });

  it("does not reopen the gate when the run still references an accepted diff", async () => {
    const client = new FakeClient(
      [
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "succeeded",
          pending_diff_id: "diff_1",
        },
      ],
      {
        pendingDiffs: [
          { diff_id: "diff_1", run_id: "run_1", status: "accepted" },
        ],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("edit");
    expect(await controller.waitIdle()).toBe(true);
    expect(controller.state.gate).toBeNull();
    expect(controller.state.pendingDiffId).toBeNull();
  });

  it("opens the gate from the run reference when the pending list lags", async () => {
    const client = new FakeClient(
      [
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "succeeded",
          pending_diff_id: "diff_1",
        },
      ],
      {
        pendingDiffs: [
          { diff_id: "diff_1", run_id: "run_1", status: "pending" },
        ],
        pendingDiffListOverride: [],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("edit");
    await waitFor(() => controller.state.gate?.kind === "diff");
    expect(controller.state.pendingDiffId).toBe("diff_1");
  });

  it("waits for a late-published diff before opening the gate", async () => {
    const client = new FakeClient(
      [
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "succeeded",
          pending_diff_id: null,
        },
      ],
      {
        pendingDiffs: [
          { diff_id: "diff_1", run_id: "run_1", status: "pending" },
        ],
        // The runtime finalizes the run before publishing its diff: the list
        // stays empty for the first calls after the run settles.
        pendingDiffVisibleAfter: 3,
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("edit");
    await waitFor(() => controller.state.gate?.kind === "diff");
    expect(controller.state.pendingDiffId).toBe("diff_1");
  });

  it("queues messages while a run is active", async () => {
    const client = new FakeClient(
      [
        { run_id: "run_1", thread_id: "thread_1", status: "running" },
        { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
        { run_id: "run_2", thread_id: "thread_1", status: "running" },
        { run_id: "run_2", thread_id: "thread_1", status: "succeeded" },
      ],
      { events: { run_1: [], run_2: [] } },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("first");
    await controller.submit("second");
    expect(controller.state.queue).toEqual(["second"]);
    expect(await controller.waitIdle()).toBe(true);
    expect(client.started).toEqual([
      ["thread_new", "first"],
      ["thread_new", "second"],
    ]);
  });

  it("interrupts a run and resumes it with /continue", async () => {
    class HoldClient extends FakeClient {
      private stopped = false;

      override async getRun(runId: string): Promise<AgentRun> {
        return this.stopped
          ? { run_id: runId, thread_id: "thread_1", status: "unfinished" }
          : { run_id: runId, thread_id: "thread_1", status: "running" };
      }

      override async cancelRun(runId: string): Promise<AgentRun> {
        this.stopped = true;
        return super.cancelRun(runId);
      }
    }

    const client = new HoldClient([
      { run_id: "run_1", thread_id: "thread_1", status: "running" },
    ]);
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("long task");
    await waitFor(() => controller.state.runId === "run_1");
    await controller.escape();
    expect(client.cancelled).toEqual(["run_1"]);
    expect(await controller.waitIdle()).toBe(true);
    expect(controller.state.runStatus).toBe("unfinished");
    await controller.submit("/continue");
    expect(await controller.waitIdle()).toBe(true);
    expect(client.resumed).toEqual(["run_1"]);
  });

  it("reports a busy run from a 409", async () => {
    class BusyClient extends FakeClient {
      override async startRun(): Promise<AgentRun> {
        throw new DaemonRequestError(
          "daemon request failed (409): another agent run is active: run_busy",
          409,
        );
      }
    }

    const client = new BusyClient([
      { run_id: "run_busy", thread_id: "thread_1", status: "running" },
    ]);
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("hello");
    expect(
      controller.state.transcript.some((line) => line.text.includes("run_busy")),
    ).toBe(true);
  });

  it("reconnects after a stream failure", async () => {
    const client = new FakeClient(
      [
        { run_id: "run_1", thread_id: "thread_1", status: "running" },
        { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
      ],
      {
        events: {
          run_1: [
            {
              run_id: "run_1",
              sequence: 1,
              type: "message_delta",
              message: "ok",
            },
          ],
        },
        failStreamOnce: true,
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("hello");
    expect(await controller.waitIdle()).toBe(true);
    expect(client.streamCalls).toBeGreaterThanOrEqual(2);
    expect(
      controller.state.transcript.some((line) => line.text === "reconnected"),
    ).toBe(true);
  });

  it("switches threads with /resume", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        threads: [
          {
            thread_id: "thread_1",
            title: "First",
            latest_status: "succeeded",
          },
          {
            thread_id: "thread_2",
            title: "Second",
            latest_status: "unfinished",
          },
        ],
      },
    );
    client.messages.thread_2 = [
      { role: "assistant", content: "second thread answer" },
    ];
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/resume 2");
    expect(controller.state.threadId).toBe("thread_2");
    expect(
      controller.state.transcript.some(
        (line) => line.text === "second thread answer",
      ),
    ).toBe(true);
  });

  it("opens a resume picker and switches the selected session", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        threads: [
          {
            thread_id: "thread_1",
            title: "First",
            latest_status: "succeeded",
          },
          {
            thread_id: "thread_2",
            title: "Second",
            latest_status: "unfinished",
          },
        ],
      },
    );
    client.messages.thread_2 = [
      { role: "user", content: "second question" },
      { role: "assistant", content: "second thread answer" },
    ];
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/resume");
    expect(controller.state.picker).toEqual({
      kind: "resume",
      query: "",
      index: 0,
    });

    controller.setPickerQuery("second");
    expect(filterThreads(controller.state.threads, "second")).toHaveLength(1);
    await controller.confirmPicker();

    expect(controller.state.picker).toBeNull();
    expect(controller.state.threadId).toBe("thread_2");
    expect(controller.state.welcome).toBe(false);
    expect(
      controller.state.transcript.some(
        (line) => line.text === "second thread answer",
      ),
    ).toBe(true);
    expect(
      controller.state.transcript.find((line) => line.text === "second question")
        ?.tone,
    ).toBe("user");
  });

  it("closes the resume picker with escape", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        threads: [{ thread_id: "thread_1", title: "First" }],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/resume");
    expect(controller.state.picker).not.toBeNull();
    await controller.escape();
    expect(controller.state.picker).toBeNull();
  });

  it("reports when there is no active conversation to delete", async () => {
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
    ]);
    const controller = controllerFor(client);
    await controller.connect();

    await controller.submit("/delete");

    const line = controller.state.transcript.at(-1);
    expect(line).toMatchObject({
      text: "no active conversation to delete",
      tone: "dim",
    });
    expect(controller.state.pendingDeleteThreadId).toBeNull();
  });

  it("confirms deletion of the current conversation and resets it", async () => {
    const workspace = mkdtempSync(join(tmpdir(), "cellwiki-delete-"));
    const filePath = join(workspace, "paper.txt");
    writeFileSync(filePath, "paper");
    const client = new FakeClient(
      [
        { run_id: "run_1", thread_id: "thread_1", status: "running" },
        { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
      ],
      {
        threads: [{ thread_id: "thread_1", title: "First" }],
        events: {
          run_1: [
            {
              run_id: "run_1",
              sequence: 1,
              type: "final_response",
              message: "answer",
            },
          ],
        },
      },
    );
    const controller = new TuiController(workspace, {
      clientFactory: async () => client,
      sleep: noSleep,
    });
    await controller.connect();
    await controller.submit("/resume 1");
    await controller.submit("hello");
    expect(await controller.waitIdle()).toBe(true);
    await controller.submit("/attach paper.txt");
    expect(controller.state.stagedAttachments).toHaveLength(1);

    await controller.submit("/delete");

    expect(controller.state.pendingDeleteThreadId).toBe("thread_1");
    expect(
      controller.state.transcript.some(
        (line) =>
          line.tone === "warning" &&
          line.text ===
            "confirm permanent deletion of thread_1 (First): run /delete confirm to delete, or /delete cancel to abort",
      ),
    ).toBe(true);

    await controller.submit("/delete confirm");

    expect(client.deletedThreads).toEqual(["thread_1"]);
    expect(controller.state.threadId).toBeNull();
    expect(controller.state.threadTitle).toBe("");
    expect(controller.state.stagedAttachments).toEqual([]);
    expect(controller.state.contextLabel).toBe("");
    expect(controller.state.contextDetail).toBe("");
    expect(controller.state.runId).toBeNull();
    expect(controller.state.lastRunId).toBeNull();
    expect(controller.state.runStatus).toBe("idle");
    expect(controller.state.gate).toBeNull();
    expect(controller.state.streaming).toBe("");
    expect(controller.state.reasoning).toBe("");
    expect(controller.state.tools).toEqual([]);
    expect(controller.state.usageLabel).toBe("");
    expect(controller.state.queue).toEqual([]);
    expect(controller.state.welcome).toBe(true);
    expect(controller.state.threads).toEqual([]);
    expect(controller.state.pendingDeleteThreadId).toBeNull();
    expect(controller.state.transcript).toEqual([
      expect.objectContaining({
        text: "deleted conversation thread_1 (1 run(s))",
        tone: "success",
      }),
    ]);
  });

  it("deletes a historical conversation without changing the current one", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        threads: [
          { thread_id: "thread_1", title: "First" },
          { thread_id: "thread_2", title: "Second" },
        ],
      },
    );
    client.messages.thread_2 = [
      { role: "assistant", content: "keep this conversation" },
    ];
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/resume 2");

    await controller.submit("/delete 1");

    expect(controller.state.pendingDeleteThreadId).toBe("thread_1");
    expect(
      controller.state.transcript.some((line) =>
        line.text.includes(
          "confirm permanent deletion of thread_1 (First)",
        ),
      ),
    ).toBe(true);

    await controller.submit("/delete confirm");

    expect(client.deletedThreads).toEqual(["thread_1"]);
    expect(controller.state.threadId).toBe("thread_2");
    expect(controller.state.threadTitle).toBe("Second");
    expect(controller.state.welcome).toBe(false);
    expect(controller.state.threads.map((thread) => thread.thread_id)).toEqual([
      "thread_2",
    ]);
    expect(
      controller.state.transcript.some(
        (line) => line.text === "keep this conversation",
      ),
    ).toBe(true);
    expect(
      controller.state.transcript.some(
        (line) =>
          line.text === "deleted conversation thread_1 (1 run(s))" &&
          line.tone === "success",
      ),
    ).toBe(true);
  });

  it("cancels a pending conversation deletion", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      { threads: [{ thread_id: "thread_1", title: "First" }] },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/delete 1");
    expect(controller.state.pendingDeleteThreadId).toBe("thread_1");

    await controller.submit("/delete cancel");

    expect(controller.state.pendingDeleteThreadId).toBeNull();
    expect(client.deletedThreads).toEqual([]);
    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "thread deletion cancelled",
      tone: "dim",
    });
  });

  it("rejects conversation deletion while a run is active", async () => {
    class HoldClient extends FakeClient {
      private stopped = false;

      override async getRun(runId: string): Promise<AgentRun> {
        return this.stopped
          ? { run_id: runId, thread_id: "thread_1", status: "unfinished" }
          : { run_id: runId, thread_id: "thread_1", status: "running" };
      }

      override async cancelRun(runId: string): Promise<AgentRun> {
        this.stopped = true;
        return super.cancelRun(runId);
      }
    }

    const client = new HoldClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "running" }],
      { threads: [{ thread_id: "thread_1", title: "First" }] },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("long task");
    await waitFor(() => controller.state.runId === "run_1");

    await controller.submit("/delete");

    expect(controller.state.pendingDeleteThreadId).toBeNull();
    expect(client.deletedThreads).toEqual([]);
    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "a run is active; finish or interrupt it first",
      tone: "warning",
    });

    await controller.escape();
    expect(await controller.waitIdle()).toBe(true);
  });

  it("clears a pending deletion when the backend returns 409", async () => {
    class ConflictClient extends FakeClient {
      override async deleteThread(
        _threadId: string,
      ): Promise<{ thread_id: string; deleted_runs: number }> {
        throw new DaemonRequestError(
          "daemon request failed (409): conversation has an active run",
          409,
        );
      }
    }

    const client = new ConflictClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      { threads: [{ thread_id: "thread_1", title: "First" }] },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/delete 1");

    await controller.submit("/delete confirm");

    expect(controller.state.pendingDeleteThreadId).toBeNull();
    expect(controller.state.threads).toHaveLength(1);
    const text = controller.state.transcript
      .map((line) => line.text)
      .join("\n");
    expect(text).toContain("cannot delete conversation thread_1");
    expect(text).toContain("conversation has an active run");
  });

  it("previews and applies a theme from the picker", async () => {
    const saved: string[] = [];
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
    ]);
    const workspace = mkdtempSync(join(tmpdir(), "cellwiki-tui-"));
    const controller = new TuiController(workspace, {
      clientFactory: async () => client,
      sleep: noSleep,
      env: {},
      themeStore: {
        load: () => null,
        save: (themeId) => saved.push(themeId),
      },
    });
    await controller.connect();
    expect(controller.state.themeId).toBe("auto");

    await controller.submit("/theme");
    expect(controller.state.picker?.kind).toBe("theme");
    controller.movePicker(1);
    expect(controller.state.themeId).toBe("dark");
    await controller.confirmPicker();
    expect(saved).toEqual(["dark"]);
    expect(controller.state.picker).toBeNull();

    await controller.submit("/theme");
    controller.movePicker(1);
    expect(controller.state.themeId).toBe("light");
    await controller.escape();
    expect(controller.state.themeId).toBe("dark");
    expect(controller.state.picker).toBeNull();
  });

  it("opens the context preset picker at the current value", async () => {
    const client = new FakeClient([]);
    const controller = controllerFor(client);
    await controller.connect();

    await controller.submit("/settings agent_context_max_tokens");

    expect(client.settingsGetCalls).toBe(1);
    expect(controller.state.picker).toEqual({
      kind: "context-preset",
      index: 2,
    });
  });

  it("cycles through the context presets in both directions", async () => {
    const client = new FakeClient([]);
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/settings agent_context_max_tokens");

    controller.movePicker(1);
    expect(controller.state.picker).toEqual({
      kind: "context-preset",
      index: 3,
    });
    controller.movePicker(1);
    expect(controller.state.picker).toEqual({
      kind: "context-preset",
      index: 0,
    });
    controller.movePicker(-1);
    expect(controller.state.picker).toEqual({
      kind: "context-preset",
      index: 3,
    });
  });

  it("applies the selected context preset and preserves the settings body", async () => {
    const client = new FakeClient([], {
      settings: { agent_context_max_tokens: 200_000 },
      updateSettingsRestartRequired: true,
    });
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/settings agent_context_max_tokens");

    controller.movePicker(2);
    await controller.confirmPicker();

    expect(client.settingsUpdates).toHaveLength(1);
    expect(client.settingsUpdates[0]).toMatchObject({
      openai_model: "gpt-5",
      openai_base_url: "",
      log_level: "INFO",
      app_language: "zh-CN",
      agent_context_max_tokens: 512_000,
      openai_api_key: null,
      clear_openai_api_key: false,
    });
    expect(controller.state.settings).toMatchObject({
      agent_context_max_tokens: 512_000,
    });
    const output = controller.state.transcript
      .map((line) => line.text)
      .join("\n");
    expect(output).toContain("updated agent_context_max_tokens = 512K");
    expect(output).toContain(
      "restart required for some changes to take effect",
    );
  });

  it("closes the context preset picker without writing settings", async () => {
    const client = new FakeClient([]);
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/settings agent_context_max_tokens");

    controller.closePicker();

    expect(controller.state.picker).toBeNull();
    expect(client.settingsGetCalls).toBe(1);
    expect(client.settingsUpdates).toHaveLength(0);
  });

  it("rejects a non-preset context window before calling the API", async () => {
    const client = new FakeClient([]);
    const controller = controllerFor(client);
    await controller.connect();

    await controller.submit("/settings agent_context_max_tokens 65536");

    const output = controller.state.transcript
      .map((line) => line.text)
      .join("\n");
    expect(output).toContain(
      "context window must be one of: 200K, 400K, 512K, 1M; run /settings agent_context_max_tokens to choose",
    );
    expect(client.settingsUpdates).toHaveLength(0);
  });

  it("writes a valid context preset directly", async () => {
    const client = new FakeClient([]);
    const controller = controllerFor(client);
    await controller.connect();

    await controller.submit("/settings agent_context_max_tokens 400000");

    expect(client.settingsUpdates).toHaveLength(1);
    expect(client.settingsUpdates[0]).toMatchObject({
      openai_model: "gpt-5",
      agent_context_max_tokens: 400_000,
    });
  });

  it("picks a session model from the /model picker", async () => {
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
    ]);
    const controller = controllerFor(client);
    await controller.connect();
    expect(controller.state.modelLabel).toBe("openai/gpt-5");

    await controller.submit("/model");
    expect(controller.state.picker?.kind).toBe("model");
    expect(
      controller
        .modelPickerItems("")
        .map((item) =>
          item.kind === "default" ? "default" : item.choice.modelId,
        ),
    ).toEqual(["default", "gpt-5", "deepseek-flash"]);

    controller.movePicker(2);
    await controller.confirmPicker();
    expect(controller.state.modelSelection).toEqual({
      provider_id: "deepseek",
      model_id: "deepseek-flash",
    });
    expect(controller.state.modelLabel).toBe("deepseek/deepseek-flash (session)");

    await controller.submit("hi");
    expect(await controller.waitIdle()).toBe(true);
    expect(client.models[0]).toEqual({
      provider_id: "deepseek",
      model_id: "deepseek-flash",
    });
  });

  it("clears the session model override with the catalog default entry", async () => {
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
    ]);
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/model deepseek-flash");
    expect(controller.state.modelSelection).toEqual({
      provider_id: "deepseek",
      model_id: "deepseek-flash",
    });

    await controller.submit("/model");
    controller.setPickerQuery("default");
    await controller.confirmPicker();
    expect(controller.state.modelSelection).toBeNull();
    expect(controller.state.modelLabel).toBe("openai/gpt-5");
  });

  it("applies a model by id and rejects unknown ids", async () => {
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
    ]);
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/model deepseek-flash");
    expect(controller.state.modelSelection).toEqual({
      provider_id: "deepseek",
      model_id: "deepseek-flash",
    });

    await controller.submit("/model nope");
    expect(controller.state.modelSelection).toEqual({
      provider_id: "deepseek",
      model_id: "deepseek-flash",
    });
    expect(
      controller.state.transcript.some((line) =>
        line.text.includes("unknown model: nope"),
      ),
    ).toBe(true);

    await controller.submit("/model default");
    expect(controller.state.modelSelection).toBeNull();
  });

  it("reports the session model marker in /status", async () => {
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
    ]);
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/model deepseek-flash");
    await controller.submit("/status");
    expect(
      controller.state.transcript.some(
        (line) => line.text === "model: deepseek/deepseek-flash (session)",
      ),
    ).toBe(true);
  });

  it("formats a done summary with duration and clock", () => {
    const summary = formatRunSummary({
      run_id: "run_1",
      thread_id: "thread_1",
      status: "succeeded",
      usage: { elapsed_seconds: 2, input_tokens: 12, output_tokens: 34 },
    });
    expect(summary).toMatch(/^✻ done in 2s · \d{2}:\d{2} · tokens 12\/34$/);
  });

  it("retries a failed run with /retry", async () => {
    const client = new FakeClient([
      {
        run_id: "run_1",
        thread_id: "thread_1",
        status: "failed",
        retryable: true,
      },
      {
        run_id: "run_1",
        thread_id: "thread_1",
        status: "failed",
        retryable: true,
      },
    ]);
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("hello");
    expect(await controller.waitIdle()).toBe(true);
    expect(controller.state.runStatus).toBe("failed");
    await controller.submit("/retry");
    expect(await controller.waitIdle()).toBe(true);
    expect(client.retried).toEqual(["run_1"]);
  });

  it("shows the workspace-blocking run in /status", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        blockingRuns: [
          { run_id: "run_block", thread_id: "thread_other", status: "unfinished" },
        ],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/status");
    expect(
      controller.state.transcript.some((line) =>
        line.text.startsWith("blocking run: run_block (unfinished)"),
      ),
    ).toBe(true);
  });

  it("resumes the workspace-blocking run with /continue", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        blockingRuns: [
          { run_id: "run_block", thread_id: "thread_other", status: "unfinished" },
        ],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/continue");
    expect(client.resumed).toEqual(["run_block"]);
    expect(await controller.waitIdle()).toBe(true);
  });

  it("abandons the workspace-blocking run with /cancel", async () => {
    const client = new FakeClient(
      [{ run_id: "run_1", thread_id: "thread_1", status: "succeeded" }],
      {
        blockingRuns: [
          { run_id: "run_block", thread_id: "thread_other", status: "unfinished" },
        ],
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/cancel");
    expect(client.cancelled).toEqual(["run_block"]);
    expect(
      controller.state.transcript.some((line) =>
        line.text.includes("cancelling run_block"),
      ),
    ).toBe(true);
  });

  it("prompts and restarts on a daemon version mismatch", async () => {
    const coordinates = {
      schema_version: 1,
      pid: 1,
      port: 1,
      workspace: "/tmp/ws",
      package_version: "0.0.1",
      api_version: "old",
      started_at: "",
      log_path: "",
    };
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
    ]);
    let attempts = 0;
    let restarts = 0;
    const controller = new TuiController("/tmp/ws", {
      clientFactory: async () => {
        attempts += 1;
        if (attempts === 1) {
          throw new DaemonVersionMismatch(coordinates);
        }
        return client;
      },
      restart: async () => {
        restarts += 1;
      },
      sleep: noSleep,
    });
    await controller.connect();
    expect(controller.state.versionMismatch).not.toBeNull();
    await controller.restart();
    expect(restarts).toBe(1);
    expect(controller.state.connected).toBe(true);
    expect(controller.state.versionMismatch).toBeNull();
  });

  it("lists workspace files for @ completion", () => {
    const workspace = mkdtempSync(join(tmpdir(), "cellwiki-mention-"));
    mkdirSync(join(workspace, "wiki"));
    writeFileSync(join(workspace, "wiki", "foxp3.md"), "# FOXP3\n");
    writeFileSync(join(workspace, ".env"), "OPENAI_API_KEY=secret\n");
    const client = new FakeClient([
      { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
    ]);
    const controller = new TuiController(workspace, {
      clientFactory: async () => client,
      sleep: noSleep,
    });
    expect(controller.mentionCandidates("foxp3")).toContain("wiki/foxp3.md");
    expect(controller.mentionCandidates("")).not.toContain(".env");
  });

  it("browses and filters the workspace tree while refreshing @ candidates", async () => {
    const tree: WorkspaceTreeEntry[] = [
      {
        name: "raw",
        path: "raw",
        kind: "dir",
        type: "dir",
        size: null,
      },
      {
        name: "notes.txt",
        path: "raw/notes.txt",
        kind: "file",
        type: "txt",
        size: 12,
      },
      {
        name: "wiki",
        path: "wiki",
        kind: "dir",
        type: "dir",
        size: null,
      },
      {
        name: "cell_types",
        path: "wiki/cell_types",
        kind: "dir",
        type: "dir",
        size: null,
      },
      {
        name: "alpha.md",
        path: "wiki/cell_types/alpha.md",
        kind: "file",
        type: "md",
        size: 1_229,
      },
    ];
    const client = new FakeClient([], { workspaceTreeEntries: tree });
    const controller = controllerFor(client);
    await controller.connect();

    await controller.submit("/tree");

    const text = controller.state.transcript
      .map((line) => line.text)
      .join("\n");
    expect(client.workspaceTreeCalls).toBe(1);
    expect(text).toContain("workspace tree:");
    expect(text).toContain("wiki/");
    expect(text).toContain("wiki/cell_types/alpha.md");
    expect(text).toContain("[md]");
    expect(text).toContain("(1.2 KB)");
    expect(text).toContain("use /open <path> to view a file");
    expect(controller.mentionCandidates("")).toEqual([
      "raw/notes.txt",
      "wiki/cell_types/alpha.md",
    ]);
    expect(controller.mentionCandidates("alpha")).toEqual([
      "wiki/cell_types/alpha.md",
    ]);

    const beforeFilter = controller.state.transcript.length;
    await controller.submit("/tree wiki/cell_types");
    const filtered = controller.state.transcript
      .slice(beforeFilter)
      .map((line) => line.text)
      .join("\n");
    expect(filtered).toContain("wiki/cell_types/alpha.md");
    expect(filtered).not.toContain("raw/notes.txt");

    await controller.submit("/tree missing");
    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "no workspace files matching: missing",
      tone: "warning",
    });
  });

  it("searches the workspace and opens the first cached hit", async () => {
    const tree: WorkspaceTreeEntry[] = [
      {
        name: "cell_types",
        path: "wiki/cell_types",
        kind: "dir",
        type: "dir",
        size: null,
      },
      {
        name: "alpha.md",
        path: "wiki/cell_types/alpha.md",
        kind: "file",
        type: "md",
        size: 64,
      },
    ];
    const hit: WorkspaceSearchHit = {
      document_id: "alpha",
      type: "page",
      title: "Alpha Cell",
      snippet: "FOXP3 is a marker.\nMore detail.",
      score: 12,
      page_id: "cell_types/alpha",
    };
    const client = new FakeClient([], {
      workspaceTreeEntries: tree,
      workspaceSearchHits: [hit],
      workspaceFileContents: {
        "wiki/cell_types/alpha.md":
          "# Alpha\nFOXP3 marker\nOPENAI_API_KEY=sk-test-secret\n",
      },
    });
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("/tree");

    await controller.submit("/search");
    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "usage: /search <query>",
      tone: "warning",
    });

    await controller.submit("/search FOXP3");

    const searchText = controller.state.transcript
      .map((line) => line.text)
      .join("\n");
    expect(client.searchWorkspaceCalls).toEqual([
      { query: "FOXP3", limit: 20 },
    ]);
    expect(searchText).toContain("1. [page] Alpha Cell");
    expect(searchText).toContain("wiki/cell_types/alpha.md");
    expect(searchText).toContain("FOXP3 is a marker. More detail.");
    expect(searchText).toContain("use /open <number|path>");

    await controller.submit("/open 1");

    expect(client.workspaceFileCalls).toEqual(["wiki/cell_types/alpha.md"]);
    const openText = controller.state.transcript
      .map((line) => line.text)
      .join("\n");
    expect(openText).toContain(
      "─── wiki/cell_types/alpha.md (3 lines) ───",
    );
    expect(openText).toContain("# Alpha\nFOXP3 marker");
    expect(openText).toContain("OPENAI_API_KEY=<redacted>");
    expect(openText).not.toContain("sk-test-secret");
  });

  it("reports an empty workspace search", async () => {
    const client = new FakeClient([], { workspaceSearchHits: [] });
    const controller = controllerFor(client);
    await controller.connect();

    await controller.submit("/search absent");

    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "no results for: absent",
      tone: "dim",
    });
  });

  it("opens @ paths and explains PDF and file errors", async () => {
    const client = new FakeClient([], {
      workspaceFileContents: {
        "wiki/notes.txt": "# Notes\nbody\n",
      },
      workspaceFileErrors: {
        "wiki/archive.bin": new DaemonRequestError(
          "binary or PDF file cannot be opened as plain text in terminal",
          422,
        ),
      },
    });
    const controller = controllerFor(client);
    await controller.connect();

    await controller.submit("/open @wiki/notes.txt");

    const openText = controller.state.transcript
      .map((line) => line.text)
      .join("\n");
    expect(client.workspaceFileCalls).toEqual(["wiki/notes.txt"]);
    expect(openText).toContain("─── wiki/notes.txt (2 lines) ───");
    expect(openText).toContain("# Notes\nbody");

    await controller.submit("/open wiki/paper.pdf");
    expect(controller.state.transcript.at(-1)).toMatchObject({
      text:
        "PDF preview is not supported in TUI; open wiki/paper.pdf in desktop or external viewer",
      tone: "warning",
    });
    expect(client.workspaceFileCalls).toEqual(["wiki/notes.txt"]);

    await controller.submit("/open wiki/missing.md");
    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "workspace file not found: wiki/missing.md",
      tone: "warning",
    });

    await controller.submit("/open wiki/archive.bin");
    expect(controller.state.transcript.at(-1)).toMatchObject({
      text:
        "cannot open wiki/archive.bin: binary or PDF file cannot be opened as plain text in terminal",
      tone: "warning",
    });
  });

  it("validates /edit targets", async () => {
    const client = new FakeClient([], {
      workspaceFileContents: { "wiki/notes.md": "# Notes\n" },
    });
    const controller = controllerFor(client);
    await controller.connect();

    const cases: Array<[string, string]> = [
      ["/edit", "usage: /edit <path>"],
      [
        "/edit C:/notes.md",
        "only workspace-relative paths can be edited",
      ],
      [
        "/edit ../notes.md",
        "only workspace-relative paths can be edited",
      ],
      [
        "/edit .git/config.md",
        "only workspace-relative paths can be edited",
      ],
      [
        "/edit data/notes.md",
        "only workspace-relative paths can be edited",
      ],
      [
        "/edit wiki/notes.json",
        "only .md and .txt files can be edited in the TUI",
      ],
    ];

    for (const [command, message] of cases) {
      await controller.submit(command);
      expect(controller.state.transcript.at(-1)).toMatchObject({
        text: message,
        tone: "warning",
      });
    }
    expect(client.workspaceFileCalls).toEqual([]);
    expect(client.workspaceEdits).toEqual([]);
  });

  it("does not submit an unchanged /edit buffer", async () => {
    const client = new FakeClient([], {
      workspaceFileContents: { "wiki/NOTES.MD": "# Notes\n" },
    });
    let editorPath = "";
    const controller = controllerFor(client, {
      editor: async (filePath) => {
        editorPath = filePath;
        expect(filePath).toMatch(/cellwiki-edit-[0-9a-f]+\.md$/);
        expect(readFileSync(filePath, "utf8")).toBe("# Notes\n");
        return 0;
      },
    });
    await controller.connect();

    await controller.submit("/edit @wiki/NOTES.MD");

    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "no changes; nothing to submit",
      tone: "dim",
    });
    expect(client.workspaceFileCalls).toEqual(["wiki/NOTES.MD"]);
    expect(client.workspaceEdits).toEqual([]);
    expect(existsSync(editorPath)).toBe(false);
  });

  it("submits a changed /edit buffer and opens the diff gate", async () => {
    const client = new FakeClient([], {
      workspaceFileContents: { "wiki/notes.md": "# Notes\n" },
    });
    let editorPath = "";
    const controller = controllerFor(client, {
      editor: async (filePath) => {
        editorPath = filePath;
        writeFileSync(filePath, "# Updated\n");
        return 0;
      },
    });
    await controller.connect();

    await controller.submit('/edit "wiki/notes.md"');

    expect(client.workspaceEdits).toEqual([
      ["wiki/notes.md", "# Updated\n"],
    ]);
    expect(controller.state.pendingDiffId).toBe("diff_edit");
    expect(controller.state.pendingDiffRunId).toBe("run_edit");
    expect(controller.state.gate).toMatchObject({
      kind: "diff",
      runId: "run_edit",
      diffId: "diff_edit",
    });
    expect(
      controller.state.transcript.some(
        (line) =>
          line.text === "submitted edit for wiki/notes.md (run run_edit)" &&
          line.tone === "success",
      ),
    ).toBe(true);
    expect(existsSync(editorPath)).toBe(false);
  });

  it("warns when an edit publishes no pending diff", async () => {
    const client = new FakeClient([], {
      workspaceFileContents: { "wiki/notes.md": "# Notes\n" },
      workspaceEditResult: {
        run_id: "run_edit",
        status: "succeeded",
        pending_diff_id: null,
      },
    });
    const controller = controllerFor(client, {
      editor: async (filePath) => {
        writeFileSync(filePath, "# Updated\n");
        return 0;
      },
    });
    await controller.connect();

    await controller.submit("/edit wiki/notes.md");

    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "submitted edit for wiki/notes.md; no pending diff published",
      tone: "warning",
    });
    expect(controller.state.gate).toBeNull();
  });

  it("does not submit when the editor exits nonzero", async () => {
    const client = new FakeClient([], {
      workspaceFileContents: { "wiki/notes.md": "# Notes\n" },
    });
    const controller = controllerFor(client, {
      editor: async () => 3,
    });
    await controller.connect();

    await controller.submit("/edit wiki/notes.md");

    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "editor exited with code 3; no changes submitted",
      tone: "warning",
    });
    expect(client.workspaceEdits).toEqual([]);
  });

  it("refuses /edit while a run or gate is active", async () => {
    const client = new FakeClient([], {
      workspaceFileContents: { "wiki/notes.md": "# Notes\n" },
    });
    let editorCalls = 0;
    const controller = controllerFor(client, {
      editor: async () => {
        editorCalls += 1;
        return 0;
      },
    });
    await controller.connect();

    controller.state.runId = "run_1";
    await controller.submit("/edit wiki/notes.md");
    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "a run is active; finish or interrupt it first",
      tone: "warning",
    });

    controller.state.runId = null;
    controller.state.gate = {
      kind: "question",
      runId: "run_1",
      question: { run_id: "run_1", question: "continue?" },
    };
    await controller.submit("/edit wiki/notes.md");
    expect(controller.state.transcript.at(-1)).toMatchObject({
      text: "a run is active; finish or interrupt it first",
      tone: "warning",
    });
    expect(editorCalls).toBe(0);
    expect(client.workspaceEdits).toEqual([]);
  });

  it("reports workspace edit API conflicts without crashing", async () => {
    for (const [status, message] of [
      [409, "a run is active"],
      [422, "path or content is invalid"],
    ] as const) {
      const client = new FakeClient([], {
        workspaceFileContents: { "wiki/notes.md": "# Notes\n" },
        workspaceEditError: new DaemonRequestError(
          "daemon request failed",
          status,
        ),
      });
      const controller = controllerFor(client, {
        editor: async (filePath) => {
          writeFileSync(filePath, "# Updated\n");
          return 0;
        },
      });
      await controller.connect();

      await controller.submit("/edit wiki/notes.md");

      expect(controller.state.transcript.at(-1)?.tone).toBe("error");
      expect(controller.state.transcript.at(-1)?.text).toContain(message);
    }
  });

  it("formats provider SSE error payloads", async () => {
    const framed =
      "id:1\nevent:error\n:HTTP_STATUS/400\n" +
      'data:{"code":"Arrearage","message":"Access denied, please make sure ' +
      'your account is in good standing."}';
    const client = new FakeClient(
      [
        { run_id: "run_1", thread_id: "thread_1", status: "running" },
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "failed",
          error_message: framed,
        },
      ],
      {
        events: {
          run_1: [
            {
              run_id: "run_1",
              sequence: 1,
              type: "error",
              message: framed,
            },
          ],
        },
      },
    );
    const controller = controllerFor(client);
    await controller.connect();
    await controller.submit("hello");
    expect(await controller.waitIdle()).toBe(true);
    const text = controller.state.transcript
      .map((line) => line.text)
      .join("\n");
    expect(text).toContain(
      "Access denied, please make sure your account is in good standing. " +
        "(Arrearage)",
    );
    expect(text).not.toContain("event:error");
  });
});
