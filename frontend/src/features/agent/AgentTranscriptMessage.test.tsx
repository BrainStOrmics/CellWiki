import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { AgentTranscriptMessage, type AgentRunAction } from "./AgentTranscriptMessage";
import { reduceAgentRunMessages } from "./agent-run-reducer";
import { LanguageProvider } from "../../i18n";
import type { AgentProcessStep, AgentTimelineNode, ChatMessage } from "../../types";

vi.mock("../../lib/product-api", () => ({
  getJson: vi.fn((path: string) => Promise.resolve(
    String(path).endsWith("/question") ? pendingQuestion() : { spans: [] },
  )),
  postJson: vi.fn(),
  getText: vi.fn(() => Promise.resolve("# Full file\nline 2\nline 3")),
}));

function pendingQuestion() {
  return {
    question_id: "q_1",
    run_id: "run_1",
    thread_id: "thread_1",
    tool_call_id: null,
    question: "确认收录这篇论文吗？",
    options: [
      { label: "确认，开始 ingest", description: "写入 raw/ 并登记来源", recommended: true },
      { label: "先不处理" },
    ],
    required: false,
    status: "pending",
    answers: null,
    created_at: "2026-08-27T00:00:00Z",
    answered_at: null,
  };
}

afterEach(cleanup);

const labels = {
  reasoningTitle: "think",
  reasoningLiveLabel: "思考中…",
};

/** 时间口径当天只给 HH:MM，夹具必须用"今天"造，断言才不随运行日期漂移。 */
function todayAt(hours: number, minutes: number): string {
  const date = new Date();
  date.setHours(hours, minutes, 0, 0);
  return date.toISOString();
}

function todayKey(): string {
  const now = new Date();
  const pad = (value: number) => String(value).padStart(2, "0");
  return `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`;
}

function renderMessage(
  message: ChatMessage,
  runActions?: AgentRunAction[],
  anchorIndex?: number,
) {
  return render(
    <LanguageProvider initialLanguage="zh-CN">
      <AgentTranscriptMessage
        {...labels}
        message={message}
        runActions={runActions}
        onQuestionAnswered={vi.fn()}
        anchorIndex={anchorIndex}
      />
    </LanguageProvider>,
  );
}

function toolStep(node: { phase?: "running" | "completed" | "failed"; message: string; toolName: string; toolCallId: string; data?: Record<string, unknown> }): AgentProcessStep {
  return {
    event_id: `e_${node.toolCallId}`,
    run_id: "run_1",
    thread_id: "thread_1",
    sequence: 1,
    type: "tool_completed",
    message: node.message,
    data: {
      tool_name: node.toolName,
      tool_call_id: node.toolCallId,
      label_args: { pattern: "cell" },
      ...node.data,
    },
    created_at: "2026-08-27T00:00:00Z",
    phase: node.phase ?? "completed",
  };
}

function toolNode(overrides: Partial<Extract<AgentTimelineNode, { kind: "tool" }>> & { toolCallId: string }): Extract<AgentTimelineNode, { kind: "tool" }> {
  const toolName = overrides.toolName ?? "grep";
  return {
    kind: "tool",
    phase: overrides.phase ?? "completed",
    toolName,
    summary: overrides.summary ?? `${toolName} → 2 matches`,
    step: toolStep({
      message: overrides.summary ?? `${toolName} → 2 matches`,
      toolName,
      toolCallId: overrides.toolCallId,
      data: {
        args_display: overrides.argsDisplay,
        result_preview: overrides.resultPreview,
      },
    }),
    argsDisplay: overrides.argsDisplay,
    resultPreview: overrides.resultPreview,
  };
}

describe("AgentTranscriptMessage", () => {
  it("renders context, thinking, tool and text nodes as a flat timeline in order", () => {
    const timeline: AgentTimelineNode[] = [
      { kind: "context", label: "上下文注入", detail: "wiki/index.md" },
      { kind: "thinking", text: "先读取文件" },
      toolNode({ toolCallId: "c1", summary: "grep → 2 matches" }),
      { kind: "text", text: "找到了 2 处" },
    ];
    renderMessage({ role: "agent", text: "", timeline, streaming: true });

    expect(screen.getByText(/上下文注入 · wiki\/index.md/)).toBeInTheDocument();
    expect(screen.getByText("Grep", { selector: ".at-kind" })).toBeInTheDocument();
    expect(screen.getByText("找到了 2 处")).toBeInTheDocument();
  });

  it("no longer renders citation chips or missing-evidence blocks", () => {
    renderMessage({
      role: "agent",
      text: "answer",
      citations: [{ page_id: "wiki/x" }],
      missingEvidence: ["gap-a"],
      validationIssues: [{ code: "missing_citation", message: "issue-1" }],
    });

    expect(screen.queryByText("wiki/x")).not.toBeInTheDocument();
    expect(screen.queryByText("gap-a")).not.toBeInTheDocument();
    expect(screen.queryByText("issue-1")).not.toBeInTheDocument();
    expect(screen.getByText("answer")).toBeInTheDocument();
  });

  it("streams a live thinking block as dim text, with no disclosure widget", () => {
    const { container } = renderMessage({
      role: "agent",
      text: "",
      timeline: [{ kind: "thinking", text: "第一段思考内容\n第二段思考内容" }],
      streaming: true,
    });

    expect(screen.getByText("思考中…", { selector: ".agent-think-label" })).toBeInTheDocument();
    expect(container.querySelector(".agent-think-stream")?.textContent).toContain("第二段思考内容");
    // 直播形态不是折叠件：没有 <details>，也就没有"点开才看得见"这一步。
    expect(container.querySelector("details.agent-think")).toBeNull();
  });

  it("caps the live stream to the newest lines so a long thought cannot flood the panel", () => {
    const text = Array.from({ length: 20 }, (_, index) => `第${index + 1}行思考`).join("\n");
    const { container } = renderMessage({
      role: "agent",
      text: "",
      timeline: [{ kind: "thinking", text }],
      streaming: true,
    });

    const stream = container.querySelector(".agent-think-stream")?.textContent ?? "";
    expect(stream).toContain("第20行思考");
    expect(stream).not.toContain("第14行思考");
    expect(stream.split("\n")).toHaveLength(6);
  });

  it("shows the first line as preview and full text after expanding when settled", () => {
    renderMessage({
      role: "agent",
      text: "done",
      timeline: [{ kind: "thinking", text: "第一段思考内容\n第二段思考内容" }, { kind: "text", text: "done" }],
      streaming: false,
    });
    expect(screen.getByText("第一段思考内容", { selector: ".agent-think-preview" })).toBeInTheDocument();
    const summary = document.querySelector(".agent-think summary") as HTMLElement;
    fireEvent.click(summary);
    expect((document.querySelector(".agent-think") as HTMLDetailsElement).open).toBe(true);
    expect(document.querySelector(".agent-think-body")?.textContent).toContain("第二段思考内容");
  });

  it("stops labeling a finished thinking block as live once a later node arrives", () => {
    const { container } = renderMessage({
      role: "agent",
      text: "",
      timeline: [
        { kind: "thinking", text: "第一段思考内容\n第二段思考内容" },
        toolNode({ toolCallId: "c1" }),
      ],
      streaming: true,
    });
    expect(screen.queryByText("思考中…")).not.toBeInTheDocument();
    expect(container.querySelector(".agent-think-stream")).toBeNull();
    expect(screen.getByText("第一段思考内容", { selector: ".agent-think-preview" })).toBeInTheDocument();
  });

  it("keeps the trailing thinking block live while the run streams", () => {
    const { container } = renderMessage({
      role: "agent",
      text: "",
      timeline: [
        toolNode({ toolCallId: "c1" }),
        { kind: "thinking", text: "第一段思考内容\n第二段思考内容" },
      ],
      streaming: true,
    });
    expect(screen.getByText("思考中…")).toBeInTheDocument();
    expect(container.querySelector(".agent-think-stream")?.textContent).toContain("第二段思考内容");
  });

  it("truncates a long thinking preview line", () => {
    const long = "x".repeat(150);
    renderMessage({ role: "agent", text: "", timeline: [{ kind: "thinking", text: long }] });
    const preview = screen.getByText(/…$/, { selector: ".agent-think-preview" });
    expect(preview.textContent?.length).toBeLessThanOrEqual(101);
  });

  it("renders persisted answer text for legacy messages that only carry process steps", () => {
    renderMessage({
      role: "agent",
      text: "古老答案文本",
      process: [toolStep({ message: "grep → 2 matches", toolName: "grep", toolCallId: "c1" })],
    });

    expect(screen.getByText("Grep", { selector: ".at-kind" })).toBeInTheDocument();
    expect(screen.getByText("古老答案文本")).toBeInTheDocument();
  });

  it("renders the thinking block for a restored history message that carries reasoning", () => {
    // 历史 run 的思考随消息落库，恢复出来的消息没有 timeline，只能从字段重建节点。
    renderMessage({
      role: "agent",
      text: "历史答案",
      reasoning: "第一段思考内容\n第二段思考内容",
      process: [toolStep({ message: "grep → 2 matches", toolName: "grep", toolCallId: "c1" })],
    });

    expect(
      screen.getByText("第一段思考内容", { selector: ".agent-think-preview" }),
    ).toBeInTheDocument();
    expect(screen.getByText("历史答案")).toBeInTheDocument();
  });

  it("expands a legacy tool card to its safe detail on click", () => {
    const timeline: AgentTimelineNode[] = [toolNode({ toolCallId: "c1", summary: "grep → 2 matches" })];
    const { container } = renderMessage({ role: "agent", text: "", timeline });
    expect(container.querySelector(".at-card-body")).toBeNull();
    fireEvent.click(container.querySelector(".at-card-head") as HTMLButtonElement);
    const detail = container.querySelector(".at-detail");
    expect(detail).not.toBeNull();
    expect(detail?.textContent).toContain("pattern");
  });

  it("renders a Pwsh card with the full command and output preview", () => {
    const timeline: AgentTimelineNode[] = [toolNode({
      toolCallId: "p1",
      toolName: "run_powershell",
      summary: "run_powershell started.",
      argsDisplay: { command: "Get-Location; Get-ChildItem -Force", title: "Get-Location; Get-ChildItem -Force" },
      resultPreview: { head: "Path\n----\nD:\\GitHub\\CellWiki", tail: "", total_chars: 30, total_lines: 3, truncated: false, kind: "text" },
    })];
    const { container } = renderMessage({ role: "agent", text: "", timeline });
    expect(screen.getByText("Pwsh", { selector: ".at-kind" })).toBeInTheDocument();
    expect(screen.getByText("Get-Location; Get-ChildItem -Force", { selector: ".at-label" })).toBeInTheDocument();
    fireEvent.click(container.querySelector(".at-card-head") as HTMLButtonElement);
    const body = container.querySelector(".at-card-body");
    expect(body?.textContent).toContain("Get-ChildItem -Force");
    expect(body?.textContent).toContain("D:\\GitHub\\CellWiki");
    expect(container.querySelector(".at-copy")).not.toBeNull();
  });

  it("renders a Read card with line numbers, rest-lines loader, and copy", async () => {
    const timeline: AgentTimelineNode[] = [toolNode({
      toolCallId: "r1",
      toolName: "read_file",
      summary: "read_file → wiki/a.md",
      argsDisplay: { path: "wiki/a.md", title: "a.md" },
      resultPreview: {
        head: "# CellWiki Domain Context\n\n本文档定义术语",
        tail: "10. 系统维护文件",
        total_chars: 5_000,
        total_lines: 61,
        truncated: true,
        kind: "text",
      },
    })];
    const { container } = renderMessage({ role: "agent", text: "", timeline });
    expect(screen.getByText("Read", { selector: ".at-kind" })).toBeInTheDocument();
    fireEvent.click(container.querySelector(".at-card-head") as HTMLButtonElement);
    expect(container.querySelectorAll(".at-code-no").length).toBeGreaterThan(0);
    fireEvent.click(screen.getByText("其余 57 行"));
    // Prism tokenizes the text, so assert on the rendered code block content.
    await vi.waitFor(() => {
      const blocks = [...container.querySelectorAll(".at-code")];
      expect(blocks.some((block) => block.textContent?.includes("# Full file"))).toBe(true);
    });
    expect(screen.getByText("wiki/a.md", { selector: ".at-file-path" })).toBeInTheDocument();
  });

  it("marks failed and running tool cards", () => {
    const { container } = renderMessage({
      role: "agent",
      text: "",
      timeline: [
        toolNode({ toolCallId: "f1", toolName: "grep", phase: "failed", summary: "grep → error: bad path" }),
        toolNode({ toolCallId: "g1", toolName: "glob", phase: "running", summary: "glob started." }),
      ],
    });
    expect(container.querySelector(".agent-timeline-card.failed")).not.toBeNull();
    expect(container.querySelector(".agent-timeline-card.running")).not.toBeNull();
  });

  it("mounts the question card only while its run awaits the user's answer", async () => {
    renderMessage({ role: "agent", text: "answer", runId: "run_1", runStatus: "waiting_confirmation" });
    expect(await screen.findByTestId("question-card")).toBeInTheDocument();
    expect(screen.getByText("确认，开始 ingest")).toBeInTheDocument();
  });

  it("folds paired tool steps and puts the run's reasoning first on restore", () => {
    // 恢复路径（没有 timeline，只有 process）过去给 started/completed 各出一行：
    // 一条 run 115 次调用渲染成 230 行，思考块被顶到看不见的地方（2026-09-23 实测）。
    const steps = [
      toolStep({ toolCallId: "c1", toolName: "read_file", phase: "running", message: "read_file · a.md" }),
      toolStep({ toolCallId: "c1", toolName: "read_file", message: "read_file → 12 行" }),
      toolStep({ toolCallId: "c2", toolName: "grep", phase: "running", message: "grep · pattern" }),
      toolStep({ toolCallId: "c2", toolName: "grep", message: "grep → 3 命中" }),
    ];

    const { container } = renderMessage({
      role: "agent",
      text: "答案",
      reasoning: "先看看这两个文件",
      process: steps,
    });

    expect(container.querySelectorAll(".agent-timeline-card")).toHaveLength(2);
    const rows = [...container.querySelectorAll(".agent-think, .agent-timeline-card")];
    expect(rows[0]).toHaveClass("agent-think");
    // 折叠保留完成态与结果预览
    expect(container.querySelectorAll(".agent-timeline-card.completed")).toHaveLength(2);
  });

  it("carries the transcript index as the timeline jump anchor", () => {
    const { container } = renderMessage({ role: "user", text: "第一问" }, undefined, 3);
    expect(container.querySelector('[data-chat-index="3"]')).not.toBeNull();
  });

  it("does not mount a question card for a settled run", async () => {
    renderMessage({ role: "agent", text: "answer", runId: "run_1", runStatus: "succeeded" });
    await new Promise((resolve) => window.setTimeout(resolve, 0));
    expect(screen.queryByTestId("question-card")).toBeNull();
  });

  it("renders a failed run's error exactly once, in the user's language", () => {
    // 端到端复现实测交接问题 G 与 E：测试者在无障碍树里看到每个失败 run 的错误条成对
    // 出现（[31]/[32]、[44]/[45]、[57]/[58] 三连复现），而那条错误是 provider 的原始
    // 英文报错。用真实 reducer 产出消息，锁住的就是"事件 → 时间线 → DOM"整条链。
    const [message] = reduceAgentRunMessages([], {
      event_id: "e_err",
      run_id: "run_1",
      thread_id: "thread_1",
      sequence: 1,
      type: "error",
      message: "Error code: 500 - {'error': {'message': 'upstream failure'}}",
      data: { error_type: "timeout" },
      created_at: "2026-09-07T00:00:00Z",
    }, {
      failed: "failed",
      cancelled: "cancelled",
      unfinished: "unfinished",
      errorTypes: { timeout: "模型响应超时，进度已保留，可以继续这次运行" },
      maintenance: {},
    });

    renderMessage({ ...message, streaming: false });

    expect(screen.getAllByText("模型响应超时，进度已保留，可以继续这次运行")).toHaveLength(1);
    // 原始报错不再冒泡到界面：它留在 step.message 与诊断面板里，两处都在出口脱敏过。
    expect(screen.queryByText(/Error code: 500/)).toBeNull();
  });

  it("renders the agent answer as document flow, with no author row and no bubble", () => {
    const { container } = renderMessage({ role: "agent", text: "答案正文" });

    expect(screen.getByText("答案正文")).toBeInTheDocument();
    expect(container.querySelector(".message.agent .message-body")).not.toBeNull();
    expect(container.querySelector(".message-author")).toBeNull();
    expect(container.querySelector(".message-bubble")).toBeNull();
  });

  it("keeps the user's message a right-aligned block and nothing else", () => {
    const { container } = renderMessage({ role: "user", text: "请给我诊断表" });

    expect(container.querySelector(".message.user .message-body")).not.toBeNull();
    // 对齐就是身份：作者行删了，"你"那个标签也不需要了。
    expect(container.querySelector(".message-author")).toBeNull();
  });

  it("把提问时刻放在用户那一块下面", () => {
    const { container } = renderMessage({ role: "user", text: "现在几点了", at: todayAt(14, 32) });

    const time = container.querySelector(".message.user .message-time");
    expect(time?.textContent).toBe("14:32");
    expect(time?.getAttribute("title")).toBe(`${todayKey()} 14:32`);
  });

  it("把最终回复时刻放进 run 的脚注（流式期间不出）", () => {
    const settled = renderMessage({
      role: "agent",
      text: "答案",
      runId: "run_1",
      runStatus: "succeeded",
      at: todayAt(14, 35),
    });

    const time = settled.container.querySelector("[data-testid='agent-footnote'] .footnote-time");
    expect(time?.textContent).toBe("14:35");

    // 还在流式输出：脚注整体不渲染，时间也不该提前出现
    const live = renderMessage({
      role: "agent",
      text: "答案",
      runId: "run_1",
      runStatus: "running",
      streaming: true,
    });
    expect(live.container.querySelector(".footnote-time")).toBeNull();
  });

  it("puts the run's exits in its footnote, each clickable exactly once", () => {
    const onRetry = vi.fn();
    const onAbandon = vi.fn();
    renderMessage(
      { role: "agent", text: "答案", runId: "run_1", runStatus: "unfinished" },
      [
        { kind: "retry", onAct: onRetry },
        { kind: "abandon", onAct: onAbandon },
      ],
    );

    // 状态词只说结果；完整那句说明仍由时间线的 status 节点独家承担。
    expect(screen.getByTestId("agent-footnote").textContent).toContain("已中断");
    fireEvent.click(screen.getByRole("button", { name: "重试" }));
    fireEvent.click(screen.getByRole("button", { name: "放弃" }));
    expect(onRetry).toHaveBeenCalledTimes(1);
    expect(onAbandon).toHaveBeenCalledTimes(1);
  });

  it("shows a settled run's status word and no exits it was not given", () => {
    renderMessage({ role: "agent", text: "答案", runId: "run_1", runStatus: "succeeded" });

    const footnote = screen.getByTestId("agent-footnote");
    expect(footnote.textContent).toContain("已完成");
    expect(footnote.querySelector(".footnote-action")).toBeNull();
  });

  it("holds the footnote back while the run is still streaming", () => {
    renderMessage({
      role: "agent",
      text: "答",
      runId: "run_1",
      runStatus: "running",
      streaming: true,
    });

    expect(screen.queryByTestId("agent-footnote")).toBeNull();
  });

  it("renders schema gate violation details under warning status nodes", () => {
    const timeline: AgentTimelineNode[] = [{
      kind: "status",
      tone: "warning",
      label: "Schema lint blocked pending diff. (2)",
      details: [
        "wiki/cell_types/cd14.md: [Markers] Evidence '2' must be Tier 1 through Tier 5.",
        "wiki/marker_genes/CD14.md: Frontmatter field 'last_updated' must be string.",
      ],
    }];
    const { container } = renderMessage({ role: "agent", text: "", timeline });
    expect(screen.getByText("Schema lint blocked pending diff. (2)")).toBeInTheDocument();
    const items = [...container.querySelectorAll(".agent-timeline-details li")].map((el) => el.textContent);
    expect(items).toEqual([
      "wiki/cell_types/cd14.md: [Markers] Evidence '2' must be Tier 1 through Tier 5.",
      "wiki/marker_genes/CD14.md: Frontmatter field 'last_updated' must be string.",
    ]);
  });
});
