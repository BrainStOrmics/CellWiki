import { describe, expect, it } from "vitest";
import { agentEventTypes } from "./AppShell";
import { reduceAgentRunMessages, type AgentRunReducerLabels } from "../features/agent/agent-run-reducer";
import type { AgentEvent, AgentEventType, ChatMessage } from "../types";

const labels: AgentRunReducerLabels = {
  failed: "FAILED",
  cancelled: "CANCELLED",
  unfinished: "UNFINISHED",
  errorTypes: {},
  maintenance: {},
};

/**
 * Compile-time drift lock: `Record<AgentEventType, true>` stops building the
 * moment the union in types.ts gains a member, which is exactly when the SSE
 * listener list tends to be forgotten.
 */
const EVENT_TYPE_CONTRACT: Record<AgentEventType, true> = {
  run_status: true,
  message_delta: true,
  reasoning_delta: true,
  final_response: true,
  tool_started: true,
  tool_completed: true,
  tool_failed: true,
  subagent_started: true,
  subagent_completed: true,
  progress: true,
  context_compaction_started: true,
  context_compaction_completed: true,
  task_confirmation_required: true,
  job_wait_started: true,
  background_job_updated: true,
  review_required: true,
  changeset_ready: true,
  verification: true,
  usage_updated: true,
  error: true,
};

function event(
  type: AgentEventType,
  data: Record<string, unknown> = {},
  message = "",
): AgentEvent {
  return {
    event_id: `e-${type}`,
    run_id: "run_1",
    thread_id: "thread_1",
    sequence: 1,
    type,
    message,
    data,
    created_at: "",
  };
}

describe("SSE 订阅表与事件合同", () => {
  it("覆盖 AgentEventType 的每一个成员（漏一个 = 直播静默丢事件）", () => {
    expect([...agentEventTypes].sort()).toEqual(Object.keys(EVENT_TYPE_CONTRACT).sort());
  });

  it("登记了 task_confirmation_required：提问卡不再只靠随后的 run_status", () => {
    expect(agentEventTypes).toContain("task_confirmation_required");
  });

});

describe("提问卡在直播与回放两条路径", () => {
  it("task_confirmation_required 把该 run 的消息标成等待用户回答", () => {
    const base: ChatMessage[] = [{ role: "user", text: "help" }];

    const reduced = reduceAgentRunMessages(
      base,
      event("task_confirmation_required", { interrupt: { question: "which page?" } }),
      labels,
    );

    expect(reduced).toHaveLength(2);
    expect(reduced[1]).toMatchObject({
      role: "agent",
      runId: "run_1",
      runStatus: "waiting_confirmation",
    });
  });

  it("已经存在的 agent 消息就地标记，不追加第二条气泡", () => {
    const base: ChatMessage[] = [
      { role: "user", text: "help" },
      { role: "agent", text: "thinking", runId: "run_1", streaming: true },
    ];

    const reduced = reduceAgentRunMessages(base, event("task_confirmation_required"), labels);

    expect(reduced).toHaveLength(2);
    expect(reduced[1]).toMatchObject({ runStatus: "waiting_confirmation", streaming: false });
  });

  it("答题后的非终态 run_status 清掉等待标记，提示行不再挂到 run 结束", () => {
    // 实测 2026-09-12：后端答题后先发 RUN_STATUS(running)（"Answer received.
    // Resuming the run."），reducer 只认终态，于是"请先回答上方问题"一直显示。
    const base: ChatMessage[] = [
      { role: "user", text: "help" },
      { role: "agent", text: "", runId: "run_1", runStatus: "waiting_confirmation", streaming: false },
    ];

    const reduced = reduceAgentRunMessages(
      base,
      event("run_status", { status: "running" }, "Answer received. Resuming the run."),
      labels,
    );

    expect(reduced).toHaveLength(2);
    expect(reduced[1].runStatus).toBe("running");
  });

  it("非终态 run_status 不替不存在的 run 新起气泡", () => {
    const base: ChatMessage[] = [{ role: "user", text: "help" }];

    const reduced = reduceAgentRunMessages(
      base,
      event("run_status", { status: "running" }),
      labels,
    );

    expect(reduced).toEqual(base);
  });
});

describe("未知事件类型 fail-open", () => {
  it("不认识的类型原样忽略，不抛错也不改转录", () => {
    const base: ChatMessage[] = [
      { role: "user", text: "help" },
      { role: "agent", text: "partial answer", runId: "run_1" },
    ];
    const future = event("some_future_type" as AgentEventType, { anything: 1 });

    const reduced = reduceAgentRunMessages(base, future, labels);

    expect(reduced).toEqual(base);
  });

  it("未知类型之后，后续已知事件仍然继续被处理（不中断流）", () => {
    const base: ChatMessage[] = [{ role: "user", text: "help" }];

    const afterUnknown = reduceAgentRunMessages(
      base,
      event("some_future_type" as AgentEventType),
      labels,
    );
    const afterDelta = reduceAgentRunMessages(
      afterUnknown,
      event("message_delta", {}, "still streaming"),
      labels,
    );

    expect(afterDelta).toHaveLength(2);
    expect(afterDelta[1]).toMatchObject({ role: "agent", text: "still streaming" });
  });
});

/** 用量事件：event_id 必须可区分，否则回放去重会被测成假绿。 */
function usageEvent(eventId: string, inputTokens: number, outputTokens: number): AgentEvent {
  const usage = { input_tokens: inputTokens, output_tokens: outputTokens, elapsed_seconds: 1.5 };
  return {
    ...event("usage_updated", { segment: usage, cumulative: usage }),
    event_id: eventId,
  };
}

describe("usage_updated 只进诊断面板", () => {
  it("累积每段用量到 usageSegments，不动气泡的 text 与 timeline", () => {
    const base: ChatMessage[] = [
      { role: "user", text: "help" },
      { role: "agent", text: "answer", runId: "run_1", timeline: [{ kind: "text", text: "answer" }] },
    ];

    const reduced = reduceAgentRunMessages(base, usageEvent("u-1", 120, 30), labels);

    expect(reduced).toHaveLength(2);
    expect(reduced[1].text).toBe("answer");
    expect(reduced[1].timeline).toEqual([{ kind: "text", text: "answer" }]);
    expect(reduced[1].usageSegments).toHaveLength(1);
    expect(reduced[1].usageSegments?.[0].segment.input_tokens).toBe(120);
  });

  it("该 run 还没有气泡时不新建一条空气泡", () => {
    const base: ChatMessage[] = [{ role: "user", text: "help" }];

    const reduced = reduceAgentRunMessages(base, usageEvent("u-1", 120, 30), labels);

    expect(reduced).toEqual(base);
  });

  it("同一 event_id 回放两次不重复计数（首段 + 续跑段各记一次）", () => {
    const base: ChatMessage[] = [
      { role: "agent", text: "answer", runId: "run_1" },
    ];

    const once = reduceAgentRunMessages(base, usageEvent("u-1", 120, 30), labels);
    const replayed = reduceAgentRunMessages(once, usageEvent("u-1", 120, 30), labels);
    const secondSegment = reduceAgentRunMessages(replayed, usageEvent("u-2", 40, 10), labels);

    expect(replayed[0].usageSegments).toHaveLength(1);
    expect(secondSegment[0].usageSegments).toHaveLength(2);
    expect(secondSegment[0].usageSegments?.[1].segment.input_tokens).toBe(40);
  });

  it("缺 segment/cumulative 的畸形用量事件被忽略，不影响转录", () => {
    const base: ChatMessage[] = [
      { role: "agent", text: "answer", runId: "run_1" },
    ];

    const reduced = reduceAgentRunMessages(
      base,
      { ...event("usage_updated", {}), event_id: "u-bad" },
      labels,
    );

    expect(reduced).toEqual(base);
  });
});

describe("WAITING_JOB 挂起、进度转发与恢复", () => {
  it("job_wait_started 把消息标为 waiting_job 并记录任务信息", () => {
    const base: ChatMessage[] = [{ role: "user", text: "convert this pdf" }];

    const reduced = reduceAgentRunMessages(
      base,
      event("job_wait_started", { job_id: "job_1", source_id: "pmid_42", stage: "parse" }),
      labels,
    );

    expect(reduced).toHaveLength(2);
    expect(reduced[1]).toMatchObject({
      role: "agent",
      runId: "run_1",
      runStatus: "waiting_job",
      waitingJob: {
        job_id: "job_1",
        source_id: "pmid_42",
        stage: "parse",
      },
    });
  });

  it("background_job_updated 就地更新阶段与面板进度而不追加多余气泡", () => {
    const base: ChatMessage[] = [
      { role: "user", text: "convert this pdf" },
      {
        role: "agent",
        text: "",
        runId: "run_1",
        runStatus: "waiting_job",
        waitingJob: { job_id: "job_1", source_id: "pmid_42", stage: "parse" },
      },
    ];

    const reduced = reduceAgentRunMessages(
      base,
      event("background_job_updated", {
        job_id: "job_1",
        source_id: "pmid_42",
        status: "running",
        stage: "descriptions",
        progress: {
          stage: "descriptions",
          stage_index: 4,
          stage_total: 8,
          panels_done: 3,
          panels_total: 6,
          failed_panels: [],
          message: "Describing panel 3/6",
          percent: 55,
        },
      }),
      labels,
    );

    expect(reduced).toHaveLength(2);
    expect(reduced[1].waitingJob).toMatchObject({
      job_id: "job_1",
      stage: "descriptions",
      progress: { panels_done: 3, panels_total: 6, percent: 55 },
    });
  });

  it("分离或任务完成后 run_status(running) 清除 waiting_job 与等待卡片", () => {
    const base: ChatMessage[] = [
      {
        role: "agent",
        text: "",
        runId: "run_1",
        runStatus: "waiting_job",
        waitingJob: { job_id: "job_1", source_id: "pmid_42", stage: "descriptions" },
      },
    ];

    const reduced = reduceAgentRunMessages(
      base,
      event("run_status", { status: "running", detached: true }),
      labels,
    );

    expect(reduced[0].runStatus).toBe("running");
    expect(reduced[0].waitingJob).toBeNull();
  });
});
