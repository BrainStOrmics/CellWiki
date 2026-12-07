import { describe, expect, it } from "vitest";
import type { AgentEvent, AgentTimelineNode, ChatMessage } from "../../types";
import { reduceAgentRunMessages } from "./agent-run-reducer";

const labels = {
  failed: "failed",
  cancelled: "cancelled",
  unfinished: "unfinished",
  errorTypes: {
    input: "localized:input",
    authentication: "localized:authentication",
    permission: "localized:permission",
    rate_limit: "localized:rate_limit",
    timeout: "localized:timeout",
    budget: "localized:budget",
    structured_output: "localized:structured_output",
    approval: "localized:approval",
    conflict: "localized:conflict",
    system: "localized:system",
  },
  maintenance: {
    lint: "localized:maintenance-lint",
    accept: "localized:maintenance-accept",
    auto_accept: "localized:maintenance-auto-accept",
    reject: "localized:maintenance-reject",
    unfinished: "localized:maintenance-unfinished",
    failed: "localized:maintenance-failed",
  },
};

function event(
  sequence: number,
  type: AgentEvent["type"],
  data: Record<string, unknown> = {},
  message = "",
): AgentEvent {
  return {
    event_id: `event_${sequence}`,
    run_id: "run_1",
    thread_id: "thread_1",
    sequence,
    type,
    message,
    data,
    created_at: "2026-07-29T00:00:00Z",
  };
}

describe("reduceAgentRunMessages", () => {
  it("accumulates reasoning deltas into reasoning without touching the answer", () => {
    const first = reduceAgentRunMessages([], event(1, "reasoning_delta", {}, "思考"), labels);
    const second = reduceAgentRunMessages(first, event(2, "reasoning_delta", {}, "过程"), labels);
    expect(second[0].reasoning).toBe("思考过程");
    expect(second[0].text).toBe("");
    expect(second[0].process).toBeUndefined();
  });

  it("is idempotent for replayed process events", () => {
    const started = event(1, "tool_started", { activity_code: "reading_page" }, "Reading page");
    const once = reduceAgentRunMessages([], started, labels);
    const twice = reduceAgentRunMessages(once, started, labels);
    expect(twice[0].process).toHaveLength(1);
  });

  it("renders a run's error once, however often the event is fed", () => {
    // "error" 在 processEventTypes 里，所以 appendProcessEventNode 已经追加了一个带
    // step、按 event_id 去重的 danger 节点。error 分支曾经再追加一个同标签节点，于是
    // 桌面端每个失败 run 的错误条都成对出现，重放时还越喂越多（实测交接问题 G）。
    const failure = event(1, "error", { error_type: "timeout" }, "Provider timed out");
    const dangerLabels = (messages: ChatMessage[]) => (messages[0].timeline ?? [])
      .flatMap((node) => (node.kind === "status" && node.tone === "danger" ? [node.label] : []));

    const once = reduceAgentRunMessages([], failure, labels);
    expect(dangerLabels(once)).toEqual(["localized:timeout"]);
    expect(dangerLabels(reduceAgentRunMessages(once, failure, labels)))
      .toEqual(["localized:timeout"]);

    // 去重不许把错误信息一起去掉：text 是"没有时间线节点"时的唯一落点。
    expect(once[0].text).toBe("localized:timeout");
    expect(once[0].meta).toBe("failed · timeout");
  });

  it("renders every error classification in the user's language", () => {
    // 实测交接问题 E：失败 run 的唯一可见文本曾经是 provider 的原始英文报错。十个码
    // 与后端 domain/runs.py 的 AgentErrorType 一一对应，漏一个就回落成原文。
    const codes = [
      "input",
      "authentication",
      "permission",
      "rate_limit",
      "timeout",
      "budget",
      "structured_output",
      "approval",
      "conflict",
      "system",
    ];
    for (const code of codes) {
      const raw = `Error code: 500 - run_1 - {'error': {'message': '${code}'}}`;
      const [message] = reduceAgentRunMessages(
        [],
        event(1, "error", { error_type: code }, raw),
        labels,
      );
      const node = message.timeline?.find((entry) => entry.kind === "status");
      const label = node?.kind === "status" ? node.label : undefined;

      expect(label, code).toBe(`localized:${code}`);
      expect(message.text, code).toBe(`localized:${code}`);
      // 原始报错与 run 标识都不进用户可见文本。
      expect(message.text, code).not.toContain("Error code");
      expect(label, code).not.toContain("run_1");
    }
  });

  it("localizes the terminal run_status of a failed run too", () => {
    const [message] = reduceAgentRunMessages(
      [],
      event(1, "run_status", {
        status: "failed",
        terminal: true,
        error_type: "rate_limit",
        error_message: "Error code: 429 - rate limited",
      }, "Run failed."),
      labels,
    );
    expect(message.text).toBe("localized:rate_limit");
    expect(message.text).not.toContain("429");
  });

  it("把终态事件的时间记成这条回答的定局时刻", () => {
    const streaming = reduceAgentRunMessages([], event(1, "message_delta", {}, "答"), labels);
    const settled = reduceAgentRunMessages(
      streaming,
      event(2, "run_status", { status: "succeeded", terminal: true }, "Run completed."),
      labels,
    );
    expect(settled[0].at).toBe("2026-07-29T00:00:00Z");
  });

  it("续跑救活同一个 run 时，保留第一次定局的时间", () => {
    const streaming = reduceAgentRunMessages([], event(1, "message_delta", {}, "答"), labels);
    const failed = reduceAgentRunMessages(
      streaming,
      {
        ...event(2, "run_status", { status: "failed", terminal: true }, "Run failed."),
        created_at: "2026-07-29T00:05:00Z",
      },
      labels,
    );
    const revived = reduceAgentRunMessages(
      failed,
      {
        ...event(3, "run_status", { status: "succeeded", terminal: true }, "Run completed."),
        created_at: "2026-07-29T00:09:00Z",
      },
      labels,
    );
    expect(revived[0].at).toBe("2026-07-29T00:05:00Z");
  });

  it("drops the failure label once a retry of the same run succeeds", () => {
    // 真机实测：第一次失败后点「重试」，run 与气泡都是同一个；succeeded 只改了状态与
    // 正文，error 事件盖的 meta 留在成功答案底下，看着像又失败了一次。
    const failed = reduceAgentRunMessages(
      [],
      event(1, "error", { error_type: "system" }, "Error code: 500"),
      labels,
    );
    expect(failed[0].meta).toBe("failed · system");

    const [revived] = reduceAgentRunMessages(
      failed,
      event(2, "run_status", { status: "succeeded", terminal: true }, "Run completed."),
      labels,
    );
    expect(revived.runStatus).toBe("succeeded");
    expect(revived.meta).toBeUndefined();
  });

  it("falls back to the raw text for a classification this build does not know", () => {
    const [message] = reduceAgentRunMessages(
      [],
      event(1, "error", { error_type: "quantum_flux" }, "Error code: 500 - unknown"),
      labels,
    );
    expect(message.text).toBe("Error code: 500 - unknown");
  });

  it("settles every running step on a failed terminal event and preserves the error", () => {
    const started = reduceAgentRunMessages(
      [],
      event(1, "tool_started", {}, "Reading page"),
      labels,
    );
    const failed = reduceAgentRunMessages(
      started,
      event(2, "run_status", {
        status: "failed",
        terminal: true,
        error_message: "Provider timed out",
      }),
      labels,
    );
    expect(failed[0].text).toBe("Provider timed out");
    expect(failed[0].streaming).toBe(false);
    expect(failed[0].process?.[0].phase).toBe("failed");
  });

  it("reuses the existing streaming bubble when cancellation arrives", () => {
    const messages: ChatMessage[] = [{
      role: "agent",
      text: "",
      runId: "run_1",
      streaming: true,
    }];
    const cancelled = reduceAgentRunMessages(
      messages,
      event(2, "run_status", { status: "cancelled", terminal: true }, "Cancelled safely"),
      labels,
    );
    expect(cancelled).toHaveLength(1);
    expect(cancelled[0].text).toBe("Cancelled safely");
    expect(cancelled[0].streaming).toBe(false);
    expect(cancelled[0].runStatus).toBe("cancelled");
  });

  it("settles the bubble on unfinished and keeps it closed for late progress events", () => {
    const started = reduceAgentRunMessages(
      [],
      event(1, "tool_started", { tool_name: "write_file", tool_call_id: "w1" }, "write_file started."),
      labels,
    );
    expect(started[0].streaming).toBe(true);

    const paused = reduceAgentRunMessages(
      started,
      event(2, "run_status", { status: "unfinished", terminal: true }, "Run paused: budget"),
      labels,
    );
    expect(paused[0].streaming).toBe(false);
    expect(paused[0].runStatus).toBe("unfinished");
    expect(paused[0].process?.[0].phase).toBe("completed");

    // 系统维护事件在终态之后才落库：不得把已结算的气泡重新点亮成"还在跑"。
    const late = reduceAgentRunMessages(
      paused,
      event(3, "progress", { kind: "maintenance", verdict: "unfinished" }, "Workspace maintenance applied."),
      labels,
    );
    expect(late[0].streaming).toBe(false);
    expect(late[0].runStatus).toBe("unfinished");
    expect(late).toHaveLength(1);
    expect(late[0].process).toHaveLength(2);
  });

  it("localizes a maintenance receipt per verdict with a success tone", () => {
    const [message] = reduceAgentRunMessages(
      [],
      event(1, "progress", { kind: "maintenance", verdict: "lint" }, "Workspace maintenance applied."),
      labels,
    );
    const node = (message.timeline ?? [])[0] as Extract<AgentTimelineNode, { kind: "status" }>;
    expect(node.label).toBe("localized:maintenance-lint");
    expect(node.tone).toBe("success");
  });

  it("marks a system-decided acceptance as auto-accepted", () => {
    const [message] = reduceAgentRunMessages(
      [],
      event(1, "progress", { kind: "maintenance", verdict: "accept", auto: true }, "Workspace maintenance applied."),
      labels,
    );
    const node = (message.timeline ?? [])[0] as Extract<AgentTimelineNode, { kind: "status" }>;
    expect(node.label).toBe("localized:maintenance-auto-accept");
    expect(node.tone).toBe("success");
  });

  it("keeps the manual receipt when the auto flag is absent or unrelated to accept", () => {
    const [manual] = reduceAgentRunMessages(
      [],
      event(1, "progress", { kind: "maintenance", verdict: "accept" }, "Workspace maintenance applied."),
      labels,
    );
    expect(
      ((manual.timeline ?? [])[0] as Extract<AgentTimelineNode, { kind: "status" }>).label,
    ).toBe("localized:maintenance-accept");

    const [rejected] = reduceAgentRunMessages(
      [],
      event(1, "progress", { kind: "maintenance", verdict: "reject", auto: true }, "Workspace maintenance applied."),
      labels,
    );
    expect(
      ((rejected.timeline ?? [])[0] as Extract<AgentTimelineNode, { kind: "status" }>).label,
    ).toBe("localized:maintenance-reject");
  });

  it("keeps a failed maintenance receipt visible as a warning", () => {
    const [message] = reduceAgentRunMessages(
      [],
      event(1, "progress", { kind: "maintenance_failed", verdict: "accept" }, "Workspace maintenance failed; will retry on next run start."),
      labels,
    );
    const node = (message.timeline ?? [])[0] as Extract<AgentTimelineNode, { kind: "status" }>;
    expect(node.label).toBe("localized:maintenance-failed");
    expect(node.tone).toBe("warning");
  });

  it("falls back to the raw receipt text for a verdict this build does not know", () => {
    const [message] = reduceAgentRunMessages(
      [],
      event(1, "progress", { kind: "maintenance", verdict: "quantum" }, "Workspace maintenance applied."),
      labels,
    );
    const node = (message.timeline ?? [])[0] as Extract<AgentTimelineNode, { kind: "status" }>;
    expect(node.label).toBe("Workspace maintenance applied.");
  });

  it("downgrades legacy high-confidence answers without verification fields", () => {
    const result = reduceAgentRunMessages(
      [],
      event(2, "final_response", {
        answer: "Legacy answer",
        confidence: "high",
        citations: [],
      }),
      labels,
    );
    expect(result[0].verificationLevel).toBe("unvalidated");
    expect(result[0].confidence).toBe("low");
  });
});

describe("reduceAgentRunMessages timeline", () => {
  it("builds context, tool, narration and thinking nodes in arrival order", () => {
    const withContext = { ...labels, timelineContext: { label: "CONTEXT", detail: "wiki/index.md" } };
    const started = reduceAgentRunMessages([], event(1, "tool_started", { tool_name: "grep", tool_call_id: "c1" }, "grep · pattern=cell"), withContext);
    const completed = reduceAgentRunMessages(started, event(2, "tool_completed", { tool_name: "grep", tool_call_id: "c1" }, "grep → 2 matches"), withContext);
    const narrated = reduceAgentRunMessages(completed, event(3, "message_delta", {}, "找到了 2 处"), withContext);
    const thought = reduceAgentRunMessages(narrated, event(4, "reasoning_delta", {}, "再确认一下"), withContext);

    const nodes = thought[0].timeline ?? [];
    expect(nodes.map((node) => node.kind)).toEqual(["context", "tool", "text", "thinking"]);
    const tool = nodes[1];
    expect(tool.kind).toBe("tool");
    if (tool.kind === "tool") {
      expect(tool.toolName).toBe("grep");
      expect(tool.phase).toBe("completed");
      expect(tool.summary).toBe("grep → 2 matches");
    }
    const context = nodes[0];
    if (context.kind === "context") {
      expect(context.label).toBe("CONTEXT");
      expect(context.detail).toBe("wiki/index.md");
    }
  });

  it("passes bounded card projections through and preserves them on completion", () => {
    const argsDisplay = { command: "Get-ChildItem -Force", title: "Get-ChildItem -Force" };
    const resultPreview = { head: "Path\n----", tail: "wiki", total_chars: 20, total_lines: 3, truncated: true, kind: "text" };
    const started = reduceAgentRunMessages(
      [],
      event(1, "tool_started", { tool_name: "run_powershell", tool_call_id: "p1", args_display: argsDisplay }, "run_powershell started."),
      labels,
    );
    const startNode = (started[0].timeline ?? [])[0];
    if (startNode.kind === "tool") {
      expect(startNode.argsDisplay).toEqual(argsDisplay);
      expect(startNode.resultPreview).toBeUndefined();
    }
    const completed = reduceAgentRunMessages(
      started,
      event(2, "tool_completed", { tool_name: "run_powershell", tool_call_id: "p1", result_preview: resultPreview }, "run_powershell → Path"),
      labels,
    );
    const doneNode = (completed[0].timeline ?? [])[0];
    if (doneNode.kind === "tool") {
      expect(doneNode.phase).toBe("completed");
      expect(doneNode.argsDisplay).toEqual(argsDisplay);
      expect(doneNode.resultPreview).toEqual(resultPreview);
    }
  });

  it("merges adjacent text deltas and adjacent thinking deltas", () => {
    const one = reduceAgentRunMessages([], event(1, "message_delta", {}, "第一段 "), labels);
    const two = reduceAgentRunMessages(one, event(2, "message_delta", {}, "第二段"), labels);
    const textNodes = (two[0].timeline ?? []).filter((node) => node.kind === "text");
    expect(textNodes).toHaveLength(1);
    if (textNodes[0].kind === "text") expect(textNodes[0].text).toBe("第一段 第二段");

    const r1 = reduceAgentRunMessages([], event(3, "reasoning_delta", {}, "思考一"), labels);
    const r2 = reduceAgentRunMessages(r1, event(4, "reasoning_delta", {}, "思考二"), labels);
    const thoughtNodes = (r2[0].timeline ?? []).filter((node) => node.kind === "thinking");
    expect(thoughtNodes).toHaveLength(1);
    if (thoughtNodes[0].kind === "thinking") expect(thoughtNodes[0].text).toBe("思考一思考二");
  });

  it("maps review/verification events to status nodes with tone", () => {
    const reviewed = reduceAgentRunMessages([], event(1, "review_required", {}, "需要审核"), labels);
    const reviewNodes = reviewed[0].timeline ?? [];
    const reviewNode = reviewNodes[reviewNodes.length - 1];
    expect(reviewNode.kind).toBe("status");
    if (reviewNode.kind === "status") expect(reviewNode.tone).toBe("warning");

    const schemaBlocked = reduceAgentRunMessages(
      [],
      event(
        2,
        "review_required",
        {
          error_count: 2,
          issues: [
            { page_path: "wiki/cell_types/cd14.md", detail: "[Markers] Evidence '2' must be Tier 1 through Tier 5." },
            { page_path: "wiki/marker_genes/CD14.md", detail: "Frontmatter field 'last_updated' must be string." },
          ],
        },
        "Schema lint blocked pending diff.",
      ),
      labels,
    );
    const blockedNode = (schemaBlocked[0].timeline ?? []).at(-1);
    expect(blockedNode?.kind).toBe("status");
    if (blockedNode?.kind === "status") {
      expect(blockedNode.label).toBe("Schema lint blocked pending diff. (2)");
      expect(blockedNode.details).toEqual([
        "wiki/cell_types/cd14.md: [Markers] Evidence '2' must be Tier 1 through Tier 5.",
        "wiki/marker_genes/CD14.md: Frontmatter field 'last_updated' must be string.",
      ]);
    }

    const verified = reduceAgentRunMessages([], event(1, "verification", {}, "校验通过"), labels);
    const verifyNodes = verified[0].timeline ?? [];
    const verifyNode = verifyNodes[verifyNodes.length - 1];
    if (verifyNode.kind === "status") expect(verifyNode.tone).toBe("info");
  });

  it("maps context compaction events to localized status nodes", () => {
    const compactionLabels = {
      ...labels,
      compaction: {
        started: "正在压缩上下文…",
        completed: "上下文已压缩",
        skipped: "上下文未触发压缩",
      },
    };
    const started = reduceAgentRunMessages(
      [],
      event(1, "context_compaction_started", { mode: "local" }, "Compacting context."),
      compactionLabels,
    );
    const startNode = (started[0].timeline ?? []).at(-1);
    expect(startNode?.kind).toBe("status");
    if (startNode?.kind === "status") {
      expect(startNode.tone).toBe("info");
      expect(startNode.label).toBe("正在压缩上下文…");
    }

    const completed = reduceAgentRunMessages(
      started,
      event(2, "context_compaction_completed", { mode: "local", changed: true }, "Context compacted."),
      compactionLabels,
    );
    const completedNode = (completed[0].timeline ?? []).at(-1);
    expect(completedNode?.kind).toBe("status");
    if (completedNode?.kind === "status") {
      expect(completedNode.tone).toBe("success");
      expect(completedNode.label).toBe("上下文已压缩");
      // 压缩行是"文档图标 + 灰字"，不是按 tone 上色的状态点（对齐参考稿）
      expect(completedNode.glyph).toBe("document");
    }

    const skipped = reduceAgentRunMessages(
      started,
      event(3, "context_compaction_completed", { mode: "provider_native", changed: false }, "Context compaction not triggered."),
      compactionLabels,
    );
    const skippedNode = (skipped[0].timeline ?? []).at(-1);
    if (skippedNode?.kind === "status") {
      expect(skippedNode.tone).toBe("warning");
      expect(skippedNode.label).toBe("上下文未触发压缩");
    }
  });

  it("does not duplicate the answer when text nodes already streamed", () => {
    const narrated = reduceAgentRunMessages([], event(1, "message_delta", {}, "答案第一段"), labels);
    const finished = reduceAgentRunMessages(narrated, event(2, "final_response", { answer: "答案第一段" }, "答案第一段"), labels);
    const textNodes = (finished[0].timeline ?? []).filter((node) => node.kind === "text");
    expect(textNodes).toHaveLength(1);
  });

  it("seeds the answer text node when no text streamed before final_response", () => {
    const finished = reduceAgentRunMessages([], event(1, "final_response", { answer: "纯答案" }, "纯答案"), labels);
    const nodes = finished[0].timeline ?? [];
    expect(nodes.map((node) => node.kind)).toEqual(["text"]);
  });
});
